#!/usr/bin/env python3
"""Temporary diffMSec signed-value and boundary probe in the actual horrortime call."""
from pathlib import Path
import argparse,hashlib,json,os,tempfile
ROOT=Path(__file__).resolve().parents[1];BACKUP=ROOT/'.local/time-diffmsec-probe';REL=Path('gamedata/scripts/horrortime.script')
def sha(b):return hashlib.sha256(b).hexdigest()
def atomic(path,data):
    with tempfile.NamedTemporaryFile(dir=path.parent,prefix='op22-ms-probe-',suffix='.tmp',delete=False) as f:tmp=Path(f.name);f.write(data)
    try:os.replace(tmp,path)
    finally:
        if tmp.exists():tmp.unlink()
def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--game-root',required=True,type=Path);g=ap.add_mutually_exclusive_group(required=True);g.add_argument('--apply',action='store_true');g.add_argument('--restore',action='store_true');a=ap.parse_args();dev=a.game_root.resolve(strict=True)
    if not dev.name.casefold().endswith(' dev') or not (dev/'bin_ixray_diffmsec').is_dir():raise ValueError('dev only')
    # The script may be in a subdirectory; require one exact basename.
    candidates=list((dev/'gamedata/scripts').rglob('horrortime.script'));assert len(candidates)==1;p=candidates[0].resolve(strict=True);assert p.is_relative_to(dev/'gamedata')
    cur=p.read_bytes();old=BACKUP/'horrortime.script';meta=BACKUP/'hashes.json'
    if a.restore:
        m=json.loads(meta.read_text(encoding='utf-8'));b=old.read_bytes();assert sha(b)==m['before_sha256'] and sha(cur)==m['probe_sha256'];atomic(p,b);assert p.read_bytes()==b;print('diffMSec probe restored; original SHA256 verified');return
    if (dev/'_appdata_ixray_/op22_diffmsec_probe.log').exists():raise FileExistsError('Existing probe output')
    nl=b'\r\n' if b'\r\n' in cur else b'\n';anchor=b'\t\tTimer:start_game_ms("HT_timer", st:diffMSec(lc), "horrortime.run_HT()")'+nl;assert cur.count(anchor)==1
    block=nl.join([b'\t\tif not __op22_ms_probe_done then',b'\t\t\t__op22_ms_probe_done = true',b'\t\t\tlocal x, y = game.CTime(), game.CTime()',b'\t\t\tx:set(2012,2,29,23,59,59,999)',b'\t\t\ty:set(2012,3,1,0,0,0,0)',b'\t\t\tassert(y:diffMSec(x) == 1 and x:diffMSec(y) == -1 and x:diffMSec(x) == 0, "OP22 DIFFMSEC_PROBE boundary")',b'\t\t\tx:set(2012,3,1,0,0,1,234)',b'\t\t\tassert(x:diffMSec(y) == 1234 and y:diffMSec(x) == -1234, "OP22 DIFFMSEC_PROBE signed interval")',b'\t\t\tlocal f = assert(io.open("_appdata_ixray_/op22_diffmsec_probe.log", "w"))',b'\t\t\tf:write("PASS +1,-1,0,+1234,-1234; live interval="..tostring(st:diffMSec(lc)).."\\n")',b'\t\t\tf:close()',b'\t\tend'])+nl
    # Probe-only local flag at module scope, no permanent changes.
    new=b'local __op22_ms_probe_done = false'+nl+cur.replace(anchor,block+anchor,1);BACKUP.mkdir(parents=True,exist_ok=True)
    if old.exists() and old.read_bytes()!=cur:raise ValueError('Original backup differs')
    old.write_bytes(cur);meta.write_text(json.dumps({'file':p.relative_to(dev).as_posix(),'before_sha256':sha(cur),'probe_sha256':sha(new)},indent=2)+'\n',encoding='utf-8');atomic(p,new);print('diffMSec probe installed temporarily')
if __name__=='__main__':main()
