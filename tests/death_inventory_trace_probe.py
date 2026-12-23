#!/usr/bin/env python3
"""Trace exact developmental NPC loot visitor before/after each relevant call, do not catch errors."""
from pathlib import Path
import argparse,json
from ini_string_runtime_probe import atomic,sha,ROOT
BACKUP=ROOT/'.local/death-inventory-trace'
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',required=True,type=Path);g=p.add_mutually_exclusive_group(required=True);g.add_argument('--apply',action='store_true');g.add_argument('--restore',action='store_true');a=p.parse_args();dev=a.game_root.resolve(strict=True)
 if not dev.name.casefold().endswith(' dev') or not (dev/'bin_ixray_packetinit').is_dir():raise ValueError('dev only')
 path=(dev/'gamedata/scripts/death_manager.script').resolve(strict=True);assert path.is_relative_to(dev/'gamedata');cur=path.read_bytes();old=BACKUP/path.name;meta=BACKUP/'hashes.json'
 if a.restore:
  m=json.loads(meta.read_text(encoding='utf-8'));b=old.read_bytes();assert sha(b)==m['before'] and sha(cur) in (m['after'],m['before']);atomic(path,b);assert path.read_bytes()==b;print('Death inventory trace restored, hash verified');return
 assert not (dev/'_appdata_ixray_/op22_death_inventory_trace2.log').exists();nl=b'\r\n' if b'\r\n' in cur else b'\n';start=cur.index(b'\top22_compat.each_item(self.npc,function(rel_item)');end=cur.index(nl+b'\tend)',start)+len(nl+b'\tend)');body=cur[start:end]
 head=br"""local function __op22_death_mark(s)
    local f=assert(io.open("_appdata_ixray_/op22_death_inventory_trace2.log","a")); f:write(s.."\n"); f:close()
end
"""
 def before(anchor,msg):
  nonlocal body
  a=anchor.encode();assert body.count(a)==1,(anchor,body.count(a));body=body.replace(a,b'\t\t__op22_death_mark('+msg.encode()+b')'+nl+a,1)
 def after(anchor,msg):
  nonlocal body
  a=anchor.encode();assert body.count(a)==1,(anchor,body.count(a));body=body.replace(a,a+nl+b'\t\t__op22_death_mark('+msg.encode()+b')',1)
 before('\t\tlocal se_obj=server_object(rel_item:id())','"visitor enter npc="..self.npc:name()')
 after('\t\tlocal section = rel_item:section()','"section="..section')
 before('\t\t\trelease(se_obj)','"before always_drop release "..section')
 after('\t\t\trelease(se_obj)','"after always_drop release "..section')
 before('\t\tif iAmWeapon[rel_item:clsid()]','"before condition/class "..section')
 after('\t\t\tcnd = rel_item:condition()','"after condition "..section')
 before('\t\tif iAmMagazinedWeapon[rel_item:clsid()]','"before item type branch "..section')
 before('\t\t\tlocal rp_ammo_sections=config:r_string(section, "ammo_class")','"before config read "..section')
 before('\t\t\t\tlocal rp_ammo_count=self:calc_ammo_count(rel_item,rp_ammo_section)','"before count calculation "..section')
 after('\t\t\t\tlocal rp_ammo_count=self:calc_ammo_count(rel_item,rp_ammo_section)','"after count calculation "..section')
 before('\t\t\tif rel_item:has_grenadelauncher() then','"before item flag "..section')
 before('\t\t\trel_item:full_unload_weapon(false)','"before virtual inventory operation "..section')
 after('\t\t\trel_item:full_unload_weapon(false)','"after virtual inventory operation "..section')
 before('\t\t\trelease(server_object(rel_item))','"before ammo release "..section')
 after('\t\t\trelease(server_object(rel_item))','"after ammo release "..section')
 new=head.replace(b'\n',nl)+cur[:start]+body+cur[end:];BACKUP.mkdir(parents=True,exist_ok=True);assert not old.exists() or old.read_bytes()==cur;old.write_bytes(cur);meta.write_text(json.dumps({'before':sha(cur),'after':sha(new)},indent=2)+'\n',encoding='utf-8');atomic(path,new);print('Death inventory trace installed')
if __name__=='__main__':main()
