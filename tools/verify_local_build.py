#!/usr/bin/env python3
"""Validate built IX-Ray executables and their matching PDBs, without deploying them."""
from pathlib import Path
import argparse, hashlib, json, re, struct, uuid
from read_pdb_ids import inspect
ROOT=Path(__file__).resolve().parents[1]
LOCAL=ROOT/'.local'

def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def pdb_id(p):
    # Read MSF7 directory and stream #1 only, not the entire (potentially large) PDB.
    with p.open('rb') as f:
        h=f.read(56)
        if not h.startswith(b'Microsoft C/C++ MSF 7.00\r\n\x1aDS'):raise ValueError('not MSF7')
        bs,_,nblocks,dirs,_,blockmap=struct.unpack_from('<6I',h,32)
        if bs not in (512,1024,2048,4096,8192,16384) or nblocks*bs>p.stat().st_size or dirs>p.stat().st_size:raise ValueError('bad PDB directory')
        f.seek(blockmap*bs);n=(dirs+bs-1)//bs;blocks=struct.unpack('<'+str(n)+'I',f.read(n*4))
        def read_blocks(ids,size):
            data=[]
            for k in ids:
                if k>=nblocks:raise ValueError('bad PDB block')
                f.seek(k*bs);data.append(f.read(bs))
            return b''.join(data)[:size]
        d=read_blocks(blocks,dirs);count=struct.unpack_from('<I',d,0)[0]
        if not 2<=count<=100000:raise ValueError('bad stream count')
        sizes=struct.unpack_from('<'+str(count)+'I',d,4);pos=4+count*4
        for i,size in enumerate(sizes):
            if size==0xffffffff:continue
            n=(size+bs-1)//bs;ids=struct.unpack_from('<'+str(n)+'I',d,pos);pos+=n*4
            if i==1:
                info=read_blocks(ids,size);age=struct.unpack_from('<I',info,8)[0];guid=str(uuid.UUID(bytes_le=info[12:28]));return guid,age
    raise ValueError('missing PDB info stream')

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--status-name',default='baseline-build-status.json')
    parser.add_argument('--report-name',default='verified-baseline.json')
    parser.add_argument('--include-r1',action='store_true',help='Also verify the newly built R1 renderer PE/PDB identity')
    args=parser.parse_args()
    for name in (args.status_name,args.report_name):
        if not re.fullmatch(r'[A-Za-z0-9_-]+\.json',name):raise ValueError('Specify a report basename only')
    status=json.loads((LOCAL/'reports/build'/args.status_name).read_text(encoding='utf-8-sig'))
    if status['status']!='success':raise RuntimeError('Baseline did not finish successfully: '+status['status'])
    directory=LOCAL/'build'/status['preset']/'bin'/status['configuration'];records=[]
    modules=('xrEngine.exe','xrGame.dll','xrScripts.dll','xrCore.dll','xrEngineCore.dll','xrUI.dll','xrRender_R2.dll')
    if args.include_r1: modules+=('xrRender_R1.dll',)
    for name in modules:
        binary=directory/name
        if not binary.is_file():raise FileNotFoundError(name)
        cv=inspect(binary)['codeview'];matches=[]
        if not cv:raise ValueError(f'No CodeView identity: {name}')
        for entry in cv:
            pdb=directory/entry['pdb_name']
            if not pdb.is_file():raise FileNotFoundError(entry['pdb_name'])
            guid,age=pdb_id(pdb)
            if guid.lower()!=entry['guid'].lower() or age!=entry['age']:raise ValueError(f'PDB mismatch: {pdb.name}')
            matches.append({'name':pdb.name,'guid':guid,'age':age,'sha256':sha(pdb),'bytes':pdb.stat().st_size})
        records.append({'binary':name,'sha256':sha(binary),'bytes':binary.stat().st_size,'matching_pdbs':matches})
    result={'build':status,'directory':directory.relative_to(ROOT).as_posix(),'verified_module_pdb_pairs':records,'file_counts':{ext:len(list(directory.glob('*.'+ext))) for ext in ('exe','dll','pdb')},'scope':'Compiled binary/PDB pairs only. No game files copied and no runtime test on these binaries yet.'}
    out=LOCAL/'reports/build'/args.report_name;out.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps(result,indent=2))
if __name__=='__main__':main()
