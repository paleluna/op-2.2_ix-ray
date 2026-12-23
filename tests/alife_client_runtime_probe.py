#!/usr/bin/env python3
"""Verify original alife.object(client game_object) overload with live actor; dev only."""
from pathlib import Path
import argparse,json
from ini_string_runtime_probe import atomic,sha,ROOT
BACKUP=ROOT/'.local/alife-client-runtime-probe'
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',required=True,type=Path);g=p.add_mutually_exclusive_group(required=True);g.add_argument('--apply',action='store_true');g.add_argument('--restore',action='store_true');a=p.parse_args();dev=a.game_root.resolve(strict=True)
 if not dev.name.casefold().endswith(' dev') or not (dev/'bin_ixray_alifeclient').is_dir():raise ValueError('dev only')
 path=(dev/'gamedata/scripts/binders/bind_actor.script').resolve(strict=True);assert path.is_relative_to(dev/'gamedata');cur=path.read_bytes();old=BACKUP/path.name;meta=BACKUP/'hashes.json'
 if a.restore:
  m=json.loads(meta.read_text(encoding='utf-8'));b=old.read_bytes();assert sha(b)==m['before'] and sha(cur) in (m['after'],m['before']);atomic(path,b);assert path.read_bytes()==b;print('A-Life client probe restored, hash verified');return
 assert not (dev/'_appdata_ixray_/op22_alife_client_probe.log').exists();nl=b'\r\n' if b'\r\n' in cur else b'\n';anchor=b'\t\tself:first_update(delta)'+nl;assert cur.count(anchor)==1
 block=br"""
        local by_client=assert(alife():object(db.actor));local by_id=assert(alife():object(db.actor:id()))
        assert(by_client.id==by_id.id and by_client.id==db.actor:id(),"alife.object client overload differs from ID lookup")
        local f=assert(io.open("_appdata_ixray_/op22_alife_client_probe.log","a")); f:write("actual actor server ID matched: "..by_client.id.."\n"); f:close()
"""
 new=cur.replace(anchor,anchor+block.replace(b'\n',nl),1);BACKUP.mkdir(parents=True,exist_ok=True);assert not old.exists() or old.read_bytes()==cur;old.write_bytes(cur);meta.write_text(json.dumps({'before':sha(cur),'after':sha(new)},indent=2)+'\n',encoding='utf-8');atomic(path,new);print('A-Life client probe installed')
if __name__=='__main__':main()
