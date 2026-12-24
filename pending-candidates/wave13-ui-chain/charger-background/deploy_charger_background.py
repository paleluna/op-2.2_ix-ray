#!/usr/bin/env python3
"""Guarded new descriptor deployment/rollback after actual isolated proof. No source or DDS edits."""
from pathlib import Path
import argparse,hashlib,json,subprocess
ROOT=Path(__file__).resolve().parent
MAN_SHA='dbe014fa7de829a52b4865267911527d1eeb03ef6ca342067d24fe33c619051c'
REL='gamedata/configs/ui/textures_descr/op22_charger_background.xml'; AFTER='535a3de6ef76aa2bd22bf32a7678a598dcba33eaa886449ab5ee567c04916c11'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument('--game-root',type=Path,required=True);g=p.add_mutually_exclusive_group(required=True);g.add_argument('--verify',action='store_true');g.add_argument('--apply',action='store_true');g.add_argument('--revert',action='store_true');a=p.parse_args();dev=a.game_root.resolve(strict=True);assert dev.name.lower().endswith(' dev');manifest=(ROOT/'CHARGER_BACKGROUND.json').read_bytes();assert sha(manifest)==MAN_SHA;m=json.loads(manifest);payload=(ROOT/'op22_charger_background.xml').read_bytes();assert m['file']==REL and m['before_sha256'] is None and m['after_sha256']==sha(payload)==AFTER
 parent=(dev/REL).parent.resolve(strict=True);assert parent.is_relative_to((dev/'gamedata').resolve(strict=True)) and parent==(dev/'gamedata/configs/ui/textures_descr').resolve(strict=True)
 target=parent/'op22_charger_background.xml';assert not target.is_symlink() and (not target.exists() or target.is_file() and target.resolve(strict=True)==target)
 assert sha((dev/'gamedata/textures/ui/ui_inventory2.dds').read_bytes())==m['dev_dds_exact_sha256']
 if target.exists():assert target.read_bytes()==payload,'foreign descriptor bytes; refuse overwrite/removal'
 # Check active legacy and new textures_descr definitions, excluding target itself.
 for f in (dev/'gamedata/configs/ui').rglob('*.xml'):
  if f.resolve()==target:continue
  b=f.read_bytes();assert not any((f'id="{i["id"]}"'.encode() in b or f"id='{i['id']}'".encode() in b) for i in m['descriptor']),'atlas ID collision '+str(f)
 if a.apply or a.revert:
  active=subprocess.check_output(['tasklist','/FI','IMAGENAME eq xrEngine.exe','/FO','CSV','/NH']).decode(errors='replace');assert 'xrEngine.exe' not in active,'Stop DEV runtime before atlas deployment'
 if a.apply and not target.exists():
  # Exclusive creation; no preexisting file/asset overwritten. Rollback only exact known postimage.
  with target.open('xb') as f:f.write(payload);f.flush()
  assert target.read_bytes()==payload
 if a.revert and target.exists():
  assert target.read_bytes()==payload and target.resolve(strict=True)==target;target.unlink();assert not target.exists()
 print(json.dumps({'operation':'apply' if a.apply else 'revert' if a.revert else 'verify','file':REL,'state':'after_exact' if target.exists() else 'before_absent','sha256':sha(target.read_bytes()) if target.exists() else None,'original_dds_sha256':m['dev_dds_exact_sha256']},indent=2))
if __name__=='__main__':main()