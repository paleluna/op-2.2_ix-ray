#!/usr/bin/env python3
"""Temporary INI table round-trip on actual offline entity and NPC caller; dev only."""
from pathlib import Path
import argparse,json
from ini_string_runtime_probe import atomic,sha,ROOT
BACKUP=ROOT/'.local/ini-table-probe'
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',required=True,type=Path);g=p.add_mutually_exclusive_group(required=True);g.add_argument('--apply',action='store_true');g.add_argument('--restore',action='store_true');a=p.parse_args();dev=a.game_root.resolve(strict=True)
 if not dev.name.casefold().endswith(' dev') or not (dev/'bin_ixray_initab').is_dir():raise ValueError('dev only')
 meta=BACKUP/'hashes.json'
 if a.restore:
  for rec in json.loads(meta.read_text(encoding='utf-8')):
   path=(dev/rec['file']).resolve(strict=True);assert path.is_relative_to(dev/'gamedata');old=(BACKUP/path.name).read_bytes();assert sha(old)==rec['before'];assert sha(path.read_bytes()) in (rec['after'],rec['before']);atomic(path,old);assert path.read_bytes()==old
  print('INI table probe restored, original hashes verified');return
 assert not (dev/'_appdata_ixray_/op22_ini_table_probe.log').exists();records=[];changes=[];BACKUP.mkdir(parents=True,exist_ok=True)
 for name in ('bind_actor.script','death_manager.script'):
  paths=list((dev/'gamedata/scripts').rglob(name));assert len(paths)==1;path=paths[0].resolve(strict=True);assert path.is_relative_to(dev/'gamedata');old=path.read_bytes();nl=b'\r\n' if b'\r\n' in old else b'\n'
  if name=='bind_actor.script':
   anchor=b'\t\tself:first_update(delta)'+nl
   block=br"""
        local sim=alife()
        local obj=assert(sim:create("bread",vector():set(164.18,0,68.96),42568,1179))
        obj=assert(sim:object(obj.id)); assert(not obj.online)
        obj:set_ini_lua_string("[first]\ntext=hello\nempty\n")
        local before=obj:get_ini_lua_table()
        assert(type(before)=="table" and before.first.text=="hello" and not before.first.empty)
        before.first.text="changed"
        assert(obj:get_ini_lua_table().first.text=="hello", "getter returned aliased table")
        before.test={number=2.5,yes=true,no=false,[12]="numkey",str="abc"}
        obj:set_ini_lua_table(before)
        local after=obj:get_ini_lua_table()
        assert(after.first.text=="changed" and after.test.number=="2.500000" and after.test.yes=="true" and after.test.no=="false" and after.test["12"]=="numkey", "table conversion mismatch")
        assert(after.test.str=="abc" and obj:spawn_ini():r_string("test","number")=="2.500000")
        obj:set_ini_lua_table({}); assert(next(obj:get_ini_lua_table())==nil)
        sim:release(obj)
        local f=assert(io.open("_appdata_ixray_/op22_ini_table_probe.log","a")); f:write("offline entity: fresh table, nil valueless, string numeric bool and numeric key, cache and clear verified\n"); f:close()
"""
  else:
   anchor=b'\t\tlocal data=sobject:get_ini_lua_table()'+nl
   block=br"""
        local f=assert(io.open("_appdata_ixray_/op22_ini_table_probe.log","a")); f:write("actual NPC INI getter: "..self.npc:name().." type="..type(data).."\n"); f:close()
"""
  assert old.count(anchor)==1,(name,old.count(anchor));new=old.replace(anchor,anchor+block.replace(b'\n',nl),1);backup=BACKUP/name;assert not backup.exists() or backup.read_bytes()==old;backup.write_bytes(old);records.append({'file':path.relative_to(dev).as_posix(),'before':sha(old),'after':sha(new)});changes.append((path,new))
 meta.write_text(json.dumps(records,indent=2)+'\n',encoding='utf-8')
 for path,b in changes:atomic(path,b)
 print('INI table probe installed')
if __name__=='__main__':main()
