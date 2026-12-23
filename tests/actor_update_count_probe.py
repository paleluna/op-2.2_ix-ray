#!/usr/bin/env python3
"""Count actual completed actor update calls without changing their execution."""
from pathlib import Path
import argparse,json
from iterate_level_runtime_probe import atomic,sha,ROOT
BACKUP=ROOT/'.local/actor-update-count-probe'
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',required=True,type=Path);p.add_argument('--tag',required=True);g=p.add_mutually_exclusive_group(required=True);g.add_argument('--apply',action='store_true');g.add_argument('--restore',action='store_true');a=p.parse_args();dev=a.game_root.resolve(strict=True)
 if not dev.name.casefold().endswith(' dev') or not (dev/'bin_ixray_addonquery').is_dir() or not all(c.isascii() and (c.isalnum() or c in '-_') for c in a.tag):raise ValueError('dev and safe tag only')
 path=(dev/'gamedata/scripts/binders/bind_actor.script').resolve(strict=True);assert path.is_relative_to(dev/'gamedata');cur=path.read_bytes();base=BACKUP/a.tag;old=base/'bind_actor.script';meta=base/'hashes.json'
 if a.restore:
  m=json.loads(meta.read_text(encoding='utf-8'));b=old.read_bytes();assert sha(b)==m['before'] and sha(cur) in (m['after'],m['before']);atomic(path,b);assert path.read_bytes()==b;print('Actor probe restored, hash verified');return
 logfile=f'_appdata_ixray_/op22_{a.tag}.probe';assert not (dev/logfile).exists();nl=b'\r\n' if b'\r\n' in cur else b'\n';anchor=b'\tamk.oau_watchdog = 0'+nl+b'\tamk.oau_reason=""'+nl+b'end';assert cur.count(anchor)==1
 block=(f'''
    __op22_completed_updates=__op22_completed_updates+1
    local n=__op22_completed_updates
    if n==1 or n==10 or n==100 or n==500 or n%1000==0 then
        local f=assert(io.open("{logfile}","a")); f:write("completed actor updates="..n.." time="..tostring(time_global()).."\\n"); f:close()
    end
''').encode().replace(b'\n',nl);new=b'local __op22_completed_updates=0'+nl+cur.replace(anchor,anchor[:-3]+block+b'end',1);base.mkdir(parents=True,exist_ok=True);assert not old.exists();old.write_bytes(cur);meta.write_text(json.dumps({'before':sha(cur),'after':sha(new)},indent=2)+'\n',encoding='utf-8');atomic(path,new);print('Actor completed-update probe installed')
if __name__=='__main__':main()
