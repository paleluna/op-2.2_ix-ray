#!/usr/bin/env python3
"""Remove only confirmed unused missing anim_attack alias in wpn_aks74m_hud."""
from pathlib import Path
import argparse,difflib,hashlib,json,re,struct
from nsafe_alias_patch import atomic
ROOT=Path(__file__).resolve().parents[1];LOCAL=ROOT/'.local/hud-motion-config';PATCH=ROOT/'patches/op22-hud-motion-config.patch';META=ROOT/'patches/HUD_MOTION_CONFIG.json';REL='gamedata/configs/weapons/w_aks74m.ltx';OGF='gamedata/meshes/weapons/aks74/wpn_ak74m_hud.ogf'
def sha(b):return hashlib.sha256(b).hexdigest()
def chunks(b):
 i=0
 while i<len(b):
  assert i+8<=len(b);typ,size=struct.unpack_from('<II',b,i);i+=8;assert i+size<=len(b);yield typ,b[i:i+size];i+=size
 assert i==len(b)
def motions(b):
 data=next(v for k,v in chunks(b) if k==0xe);items=dict(chunks(data));n=struct.unpack('<I',items[0])[0];names=[v.split(b'\x00',1)[0].decode('ascii') for k,v in sorted(items.items()) if k];assert len(names)==n;return names
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',required=True,type=Path);g=p.add_mutually_exclusive_group(required=True);g.add_argument('--prepare',action='store_true');g.add_argument('--apply',action='store_true');g.add_argument('--restore',action='store_true');a=p.parse_args();dev=a.game_root.resolve(strict=True)
 if not dev.name.casefold().endswith(' dev') or not (dev/'bin_ixray_addonquery').is_dir():raise ValueError('dev only')
 path=(dev/REL).resolve(strict=True);model=(dev/OGF).resolve(strict=True);assert path.is_relative_to(dev/'gamedata') and model.is_relative_to(dev/'gamedata');cur=path.read_bytes();mb=model.read_bytes();before=LOCAL/'before'/REL;after=LOCAL/'after'/REL
 if a.prepare:
  names=motions(mb);section=re.search(rb'(?ms)^\[wpn_aks74m_hud\][ \t]*\r?\n(.*?)(?=^\[|\Z)',cur);assert section;aliases={m[1].decode():m[2].decode() for m in re.finditer(rb'(?mi)^\s*(anim_\w+)\s*=\s*([^;\s]+)',section[1])};missing={k:v for k,v in aliases.items() if v not in names};assert missing=={'anim_attack':'ak74_stick_noz'},missing
  match=re.search(rb'(?m)^anim_attack[ \t]*=[ \t]*ak74_stick_noz[ \t]*\r?$',section[1]);assert match;original=match[0];assert cur.count(original)==1
  new=cur.replace(original,b'; OP22 IX-Ray: absent optional knife alias; active HUD model contains no ak74_stick_noz; '+original,1);atomic(before,cur);atomic(after,new);diff=b''.join(difflib.diff_bytes(difflib.unified_diff,cur.splitlines(keepends=True),new.splitlines(keepends=True),fromfile=('a/'+REL).encode(),tofile=('b/'+REL).encode()));PATCH.write_bytes(diff);META.write_text(json.dumps({'file':REL,'model':OGF,'model_sha256':sha(mb),'model_motions':names,'all_aliases':aliases,'absent_aliases':missing,'before_sha256':sha(cur),'after_sha256':sha(new),'patch_sha256':sha(diff),'scope':'Single optional anim_attack alias absent from actual OGF; all other 26 aliases present. Modern eager motion parser asserts even though actual non-knife CWeaponMagazined does not use this alias. No replacement animation, no global assertion suppression, no OGF edit.'},indent=2)+'\n',encoding='utf-8',newline='\n');print('Verified',len(names),'OGF cycles and',len(aliases)-1,'valid aliases; only',missing,'commented');return
 m=json.loads(META.read_text(encoding='utf-8'));b=before.read_bytes();n=after.read_bytes();assert sha(mb)==m['model_sha256'] and sha(b)==m['before_sha256'] and sha(n)==m['after_sha256'] and sha(PATCH.read_bytes())==m['patch_sha256'];assert cur in (b,n);target=n if a.apply else b
 if target!=cur:atomic(path,target)
 assert path.read_bytes()==target;print('HUD motion config verified')
if __name__=='__main__':main()
