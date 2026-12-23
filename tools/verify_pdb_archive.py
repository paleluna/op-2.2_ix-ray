#!/usr/bin/env python3
"""Verify the official RelWithDebInfo artifact ZIP and PDB GUID/age against local PE records."""
from pathlib import Path
import argparse,hashlib,json,math,struct,uuid,zipfile,sys
ROOT=Path(__file__).resolve().parents[1]
ARCHIVE_SHA="ae7681f9de9364ad89e2c7d81a846b7e5460ac6272bd916f4d4345330fb40083"
def sha_file(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
def pdb_identity(b):
 if not b.startswith(b'Microsoft C/C++ MSF 7.00\r\n\x1aDS'):
  raise ValueError('unsupported PDB format, expected MSF7')
 bs,_,nblocks,dirs,_,blockmap=struct.unpack_from('<6I',b,32)
 if bs not in (512,1024,2048,4096,8192,16384) or nblocks*bs>len(b) or dirs>len(b):
  raise ValueError('invalid PDB superblock')
 n=(dirs+bs-1)//bs
 dblocks=struct.unpack_from('<'+str(n)+'I',b,blockmap*bs)
 def blocks(ids,size):
  if any(k>=nblocks for k in ids):raise ValueError('bad PDB block index')
  return b''.join(b[k*bs:(k+1)*bs] for k in ids)[:size]
 d=blocks(dblocks,dirs);count=struct.unpack_from('<I',d,0)[0]
 if count<2 or count>100000:raise ValueError('bad PDB stream count')
 sizes=struct.unpack_from('<'+str(count)+'I',d,4);pos=4+count*4
 for i,size in enumerate(sizes):
  if size==0xffffffff:continue
  num=(size+bs-1)//bs;ids=struct.unpack_from('<'+str(num)+'I',d,pos);pos+=num*4
  if i==1:
   info=blocks(ids,size);version,signature,age=struct.unpack_from('<III',info,0);guid=uuid.UUID(bytes_le=info[12:28]);return str(guid),age
 raise ValueError('missing PDB info stream')
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('artifact',type=Path);ap.add_argument('--extract',action='store_true',help='Only copy verified matching PDBs into repo .local/symbols')
 args=ap.parse_args();z=args.artifact.resolve()
 expected=ARCHIVE_SHA
 if sha_file(z)!=expected:raise ValueError('Archive SHA256 does not match official RelWithDebInfo artifact')
 records=json.loads((ROOT/'docs'/'PDB_IDENTIFIERS.json').read_text(encoding='utf-8'))['modules'];out=[];dst=ROOT/'.local'/'symbols'
 with zipfile.ZipFile(z) as f:
  for mod in records:
   for cv in mod['codeview']:
    matches=[n for n in f.namelist() if Path(n.replace('\\','/')).name.lower()==cv['pdb_name'].lower()]
    for n in matches:
     b=f.read(n);guid,age=pdb_identity(b);ok=(guid.lower()==cv['guid'].lower() and age==cv['age'])
     out.append({'module':mod['module'],'pdb_name':cv['pdb_name'],'guid':guid,'age':age,'matches_current_pe':ok})
     if ok and args.extract:
      dst.mkdir(parents=True,exist_ok=True);target=(dst/cv['pdb_name']).resolve()
      assert target.is_relative_to(dst.resolve())
      if target.exists() and target.read_bytes()!=b:raise RuntimeError('Different existing PDB; not overwritten')
      target.write_bytes(b)
 print(json.dumps(out,indent=2));assert len(out)==sum(len(x['codeview']) for x in records) and all(x['matches_current_pe'] for x in out),'PDBs missing or mismatch; do not use for current build'
if __name__=='__main__':main()

