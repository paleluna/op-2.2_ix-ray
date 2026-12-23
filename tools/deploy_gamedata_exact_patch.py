#!/usr/bin/env python3
"""Deploy/revert an exact hash-guarded gamedata patch in DEV only; no save files touched."""
import argparse,hashlib,json,pathlib,re,subprocess
from deploy_patchset import atomic_write,sha,ROOT
from verify_native_patch_chain import apply_delta

def require(ok,message):
 if not ok: raise ValueError(message)

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',required=True,type=pathlib.Path);p.add_argument('--patch',required=True);p.add_argument('--manifest',required=True);g=p.add_mutually_exclusive_group(required=True);g.add_argument('--verify',action='store_true');g.add_argument('--apply',action='store_true');g.add_argument('--revert',action='store_true');a=p.parse_args();dev=a.game_root.resolve(strict=True);require(dev.name.casefold().endswith(' dev') and (dev/'gamedata').is_dir(),'DEV only');require(re.fullmatch(r'op22-gamedata-[a-z0-9-]+[.]patch',a.patch) and re.fullmatch(r'GAMEDATA_[A-Z0-9_]+[.]json',a.manifest),'unsupported patch or manifest name');patch=(ROOT/'patches'/a.patch).resolve(strict=True);manifest=(ROOT/'patches'/a.manifest).resolve(strict=True);require(patch.is_relative_to(ROOT/'patches') and manifest.is_relative_to(ROOT/'patches'),'unsafe patch path');m=json.loads(manifest.read_text(encoding='utf-8'));diff=patch.read_bytes();require(sha(diff)==m['patch_sha256'],'patch hash mismatch');backup=ROOT/'.local/gamedata-patch-backup'/m['patch_sha256'];sections={s.splitlines()[0].decode():re.split(rb'(?m)^diff --git ',s,1)[0] for s in re.split(rb'(?m)^--- a/',diff)[1:]};plan=[]
 for rec in m['files']:
  rel=rec['file'];rp=pathlib.Path(rel);require(not rp.is_absolute() and '..' not in rp.parts,'unsafe relative target');target=(dev/rp).resolve(strict=True);require(target.is_relative_to((dev/'gamedata').resolve()),'target escaped gamedata');before=rec['before_sha256'];after=rec['after_sha256'];cur=target.read_bytes();state=sha(cur);require(state in (before,after),'foreign file changes: '+rel);bak=backup/rp
  if state==before:
   new=apply_delta(cur,sections[rel]);require(sha(new)==after,'patch replay mismatch: '+rel);orig=cur
  else:
   require(bak.is_file(),'missing backup for already-applied file: '+rel);orig=bak.read_bytes();require(sha(orig)==before,'backup hash mismatch');new=cur
  if bak.exists():require(sha(bak.read_bytes())==before,'foreign backup: '+rel)
  plan.append((target,bak,cur,orig,new,rec))
 if a.apply or a.revert:
  # User must stop the DEV process before applying shared gamedata changes.
  active=subprocess.check_output(['tasklist','/FI','IMAGENAME eq xrEngine.exe','/FO','CSV','/NH']).decode(errors='replace');require('xrEngine.exe' not in active,'Stop the game before changing gamedata')
  if a.apply:
   for target,bak,cur,orig,new,rec in plan:
    if not bak.exists():bak.parent.mkdir(parents=True,exist_ok=True);atomic_write(bak,orig);require(bak.read_bytes()==orig,'backup verify failed')
  written=[]
  try:
   for target,bak,cur,orig,new,rec in plan:
    want=new if a.apply else orig
    if cur==want:continue
    require(target.read_bytes()==cur,'concurrent change: '+rec['file']);atomic_write(target,want);written.append((target,cur,want));require(target.read_bytes()==want,'write verify failed')
  except BaseException:
   for target,cur,want in reversed(written):
    if target.read_bytes()==want:atomic_write(target,cur)
   raise
 print(json.dumps({'operation':'apply' if a.apply else 'revert' if a.revert else 'verify','patch_sha256':m['patch_sha256'],'files':[{'file':rec['file'],'sha256':sha(target.read_bytes())} for target,bak,cur,orig,new,rec in plan]},indent=2))

if __name__=='__main__':main()
