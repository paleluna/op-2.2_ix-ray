#!/usr/bin/env python3
"""Observe actual game inventory flag getter in NPC AI; restore exact dev hashes."""
from pathlib import Path
import argparse,json
from ini_string_runtime_probe import atomic,sha,ROOT
BACKUP=ROOT/'.local/addon-state-probe'
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',required=True,type=Path);g=p.add_mutually_exclusive_group(required=True);g.add_argument('--apply',action='store_true');g.add_argument('--restore',action='store_true');a=p.parse_args();dev=a.game_root.resolve(strict=True)
 if not dev.name.casefold().endswith(' dev') or not (dev/'bin_ixray_addonstate').is_dir():raise ValueError('dev only')
 path=(dev/'gamedata/scripts/ai/rx_utils.script').resolve(strict=True);assert path.is_relative_to(dev/'gamedata');cur=path.read_bytes();old=BACKUP/path.name;meta=BACKUP/'hashes.json'
 if a.restore:
  m=json.loads(meta.read_text(encoding='utf-8'));b=old.read_bytes();assert sha(b)==m['before'] and sha(cur) in (m['after'],m['before']);atomic(path,b);assert path.read_bytes()==b;print('Addon state probe restored, hash verified');return
 assert not (dev/'_appdata_ixray_/op22_addon_state_probe.log').exists();nl=b'\r\n' if b'\r\n' in cur else b'\n';anchor=b'\tlocal flag = wpn:get_addon_state()'+nl;assert cur.count(anchor)==1
 block=br"""
    if __op22_addon_count < 20 then
        __op22_addon_count=__op22_addon_count+1
        assert(type(flag)=="number" and flag>=0 and flag<=255)
        local f=assert(io.open("_appdata_ixray_/op22_addon_state_probe.log","a")); f:write("NPC item flag returned: "..wpn:section().." flag="..tostring(flag).."\n"); f:close()
    end
"""
 new=b'local __op22_addon_count=0'+nl+cur.replace(anchor,anchor+block.replace(b'\n',nl),1);BACKUP.mkdir(parents=True,exist_ok=True);assert not old.exists() or old.read_bytes()==cur;old.write_bytes(cur);meta.write_text(json.dumps({'before':sha(cur),'after':sha(new)},indent=2)+'\n',encoding='utf-8');atomic(path,new);print('Addon state probe installed')
if __name__=='__main__':main()
