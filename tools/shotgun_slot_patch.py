#!/usr/bin/env python3
"""Map confirmed OP shotgun slot 13 to IX physical slot 14; no new game mechanic."""
from pathlib import Path
import argparse,difflib,hashlib,json
from nsafe_alias_patch import atomic
ROOT=Path(__file__).resolve().parents[1];LOCAL=ROOT/'.local/shotgun-slot';PATCH=ROOT/'patches/op22-shotgun-slot.patch';META=ROOT/'patches/SHOTGUN_SLOT.json'
OLD=b'slots={NO_ACT_SLOT=0,KNIFE=1,PISTOL=2,RIFLE=3,BOLT=6,OUTFIT=7,PDA=8,DETECTOR_ARTS=9}'
NEW=OLD[:-1]+b',SHOTGUN=14}'
FILES={'gamedata/scripts/op22_compat.script':(OLD,NEW,1)}
for rel,count in [('repair_check.script',11),('xr_effects.script',1),('inventory.script',1),('binders/bind_monster.script',1),('ui/ui_storage_viewer.script',1)]:
 FILES['gamedata/scripts/'+rel]=(b'inventory_slots.SHOTGUN',b'op22_compat.slots.SHOTGUN',count)
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',required=True,type=Path);g=p.add_mutually_exclusive_group(required=True);g.add_argument('--prepare',action='store_true');g.add_argument('--apply',action='store_true');g.add_argument('--restore',action='store_true');a=p.parse_args();dev=a.game_root.resolve(strict=True)
 if not dev.name.casefold().endswith(' dev') or not (dev/'bin_ixray_storyassign').is_dir():raise ValueError('dev only')
 diffs=[];records=[];changes=[]
 for rel,(old,new,count) in FILES.items():
  path=(dev/rel).resolve(strict=True);assert path.is_relative_to(dev/'gamedata');cur=path.read_bytes();before=LOCAL/'before'/rel;after=LOCAL/'after'/rel
  if a.prepare:
   assert cur.count(old)==count;result=cur.replace(old,new);atomic(before,cur);atomic(after,result);diffs.append(b''.join(difflib.diff_bytes(difflib.unified_diff,cur.splitlines(keepends=True),result.splitlines(keepends=True),fromfile=('a/'+rel).encode(),tofile=('b/'+rel).encode())));records.append({'file':rel,'before_sha256':sha(cur),'after_sha256':sha(result),'replacements':count})
  else:
   m=json.loads(META.read_text(encoding='utf-8'));record=next(x for x in m['files'] if x['file']==rel);b=before.read_bytes();n=after.read_bytes();assert sha(b)==record['before_sha256'] and sha(n)==record['after_sha256'] and sha(PATCH.read_bytes())==m['patch_sha256'];assert cur in (b,n);changes.append((path,n if a.apply else b))
 if a.prepare:
  diff=b''.join(diffs);PATCH.write_bytes(diff);META.write_text(json.dumps({'files':records,'patch_sha256':sha(diff),'source_evidence':'OP original inventory_slots.SHOTGUN=13; system.ltx slot_persistent_14 comment shotgun and 53 weapon configs slot=13. IX inventory_item.cpp loads slot+1. Runtime numeric slot 14; IX names this POWER_BANK_SLOT, so actual equip, UI and activation still require validation. No RUCK sentinel or global alias.'},indent=2)+'\n',encoding='utf-8',newline='\n');print('Prepared patch; dev unchanged');return
 for path,target in changes:
  if path.read_bytes()!=target:atomic(path,target)
  assert path.read_bytes()==target
 print('Verified slot-related files', 'applied' if a.apply else 'restored')
if __name__=='__main__':main()
