#!/usr/bin/env python3
"""Copy a verified build to a NEW dev-only bin directory, never overwrite bin_ixray."""
from pathlib import Path
import argparse,hashlib,json,re,shutil
ROOT=Path(__file__).resolve().parents[1]

def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--game-root',required=True,type=Path);ap.add_argument('--execute',action='store_true');ap.add_argument('--bin-name',default='bin_ixray_local');ap.add_argument('--verification-report',default='verified-baseline.json');ap.add_argument('--stage-report',default='local-build-stage.json');a=ap.parse_args()
    if not re.fullmatch(r'bin_ixray_[A-Za-z0-9_]+',a.bin_name):raise ValueError('Separate new dev bin required')
    for name in (a.verification_report,a.stage_report):
        if not re.fullmatch(r'[A-Za-z0-9_-]+\.json',name):raise ValueError('Specify report basename only')
    dev=a.game_root.resolve(strict=True)
    if not dev.name.casefold().endswith(' dev') or not (dev/'bin_ixray').is_dir() or not (dev/'gamedata').is_dir():raise ValueError('Specify separate dev game')
    rep=json.loads((ROOT/'.local/reports/build'/a.verification_report).read_text(encoding='utf-8-sig'))
    source=(ROOT/rep['directory']).resolve(strict=True)
    if not source.is_relative_to(ROOT/'.local/build'):raise ValueError('Unexpected build directory')
    for mod in rep['verified_module_pdb_pairs']:
        if sha(source/mod['binary'])!=mod['sha256']:raise ValueError('Build binary changed: '+mod['binary'])
        for p in mod['matching_pdbs']:
            if sha(source/p['name'])!=p['sha256']:raise ValueError('PDB changed: '+p['name'])
    target=dev/a.bin_name
    if target.exists():raise FileExistsError('Refusing to overwrite an existing local test bin; verify or select a fresh directory manually')
    files=sorted(p for p in source.iterdir() if p.is_file());names={p.name for p in files};old_files={p.name for p in (dev/'bin_ixray').iterdir() if p.is_file()}
    if old_files-names:raise ValueError('New build missing files from existing runtime: '+str(sorted(old_files-names)))
    if not a.execute:print(f'Would stage {len(files)} files in {a.bin_name}; existing bin_ixray unchanged');return
    target.mkdir();records=[]
    for p in files:
        d=target/p.name;h=sha(p);shutil.copy2(p,d)
        if sha(d)!=h:raise IOError('Staging hash mismatch: '+p.name)
        records.append({'name':p.name,'size':p.stat().st_size,'sha256':h})
    result={'build_directory':rep['directory'],'target':'dev/'+a.bin_name,'file_count':len(records),'files':records,'existing_bin_unchanged':True}
    report=ROOT/'.local/reports/runtime'/a.stage_report;report.parent.mkdir(parents=True,exist_ok=True);report.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(f'Staged and hash-verified {len(records)} files; existing bin_ixray unchanged')
if __name__=='__main__':main()
