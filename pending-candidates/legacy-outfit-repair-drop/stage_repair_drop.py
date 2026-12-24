#!/usr/bin/env python3
"""Stage narrow original legacy outfit repair drop bridge; exact byte replay, no live writes."""
from pathlib import Path
import argparse,hashlib,json,difflib,re,subprocess,sys
p=argparse.ArgumentParser();p.add_argument('--repo',required=True,type=Path);p.add_argument('--game-root',required=True,type=Path);p.add_argument('--out',required=True,type=Path);a=p.parse_args()
repo=a.repo.resolve(strict=True);src=repo/'.local/ixray-source';dev=a.game_root.resolve(strict=True);out=a.out.resolve()
assert out.is_relative_to(repo/'pending-candidates') and not out.is_relative_to(src.resolve()) and dev.name.lower().endswith(' dev')
sys.path.insert(0,str(repo/'tools'));from verify_native_patch_chain import apply_delta,BASE
sha=lambda x:hashlib.sha256(x).hexdigest()
assert subprocess.check_output(['git','-C',str(src),'rev-parse','HEAD']).decode().strip()==BASE
native='src/xrGame/ui/UIActorMenuBase_callbacks.cpp';np=src/native;nb=np.read_bytes()
assert sha(nb)=='d3ac0c57b6dad0e50fe34a1dbafbf0f4161c18f5dd7c68b1631584c693c53d04'
nl=b'\r\n' if b'\r\n'in nb else b'\n'
def swap(b,old,new,nl):
 old=old.replace(b'\n',nl);new=new.replace(b'\n',nl);assert b.count(old)==1
 return b.replace(old,new,1)
na=swap(nb,b'#include "../ExoOutfit.h"\n',b'#include "../ExoOutfit.h"\n#include "../Actor.h"\n#include "UIInventoryWnd.h"\n',nl)
anchor=b'    // OP original FUN_180aac490/180aacf20: a real accepted battery dropped\n'
body=(out/'native_branch.cpp.txt').read_bytes().replace(b'\r\n',b'\n')
na=swap(na,anchor,body+b'\n'+anchor,nl)
assert body.count(b'functor<void>')==1 and body.count(b'return true;')==1
script='gamedata/scripts/repair_check.script';sp=dev/script;sb=sp.read_bytes()
EXPECTED_SCRIPT='74474937cb88cfdda2231f39a0dd4a0678b7bee6d52c3ab4581c098acc90b866';assert sha(sb)==EXPECTED_SCRIPT
sl=b'\r\n'if b'\r\n'in sb else b'\n'
snippet=(out/'repair_outfit_drop_bridge.lua').read_bytes().replace(b'\r\n',b'\n')
assert b'function op22_repair_outfit_drop(' not in sb
sa=sb+sl+snippet.replace(b'\n',sl)
assert sa[:len(sb)]==sb
def diff(rel,b,c):
 d=b''.join(difflib.diff_bytes(difflib.unified_diff,b.splitlines(keepends=True),c.splitlines(keepends=True),('a/'+rel).encode(),('b/'+rel).encode(),lineterm=b'\n'))
 assert apply_delta(b,re.split(rb'(?m)^--- a/',d)[1])==c
 return d
nd=diff(native,nb,na);sd=diff(script,sb,sa)
status='REVIEW_ONLY_NOT_COMPILED_OR_RUNTIME_VERIFIED'
native_manifest={'patch_sha256':sha(nd),'files':[{'file':native,'before_sha256':sha(nb),'after_sha256':sha(na)}],'scope':'Legacy singleplayer mmInventory actual actor-owned outfit repair kit drop onto actual cell under cursor; native true consumes even original denial, no generic move, unchanged unrelated drops; existing safe deferred regroup if stack representative changes. Requires paired Lua bridge.', 'status':status,'source_commit':BASE}
script_manifest={'patch_sha256':sha(sd),'files':[{'file':script,'before_sha256':sha(sb),'after_sha256':sha(sa)}],'scope':'Only append actual actor/CSE identity and queued-release duplicate guard for original nonweapon outfit repair routine. Original repair/condition/enemy/notification/release semantics unchanged. Paired native branch only.', 'status':status,'requires_native_patch_sha256':sha(nd)}
for name,v in [('op22-native-legacy-outfit-repair-drop.patch',nd),('op22-gamedata-legacy-outfit-repair-drop.patch',sd),('NATIVE_LEGACY_OUTFIT_REPAIR_DROP.json',json.dumps(native_manifest,indent=2).encode()+b'\n'),('GAMEDATA_LEGACY_OUTFIT_REPAIR_DROP.json',json.dumps(script_manifest,indent=2).encode()+b'\n')]:
 f=out/name
 if f.exists():assert f.read_bytes()==v
 else:f.write_bytes(v)
assert np.read_bytes()==nb and sp.read_bytes()==sb
print(json.dumps({'native':native_manifest,'gamedata':script_manifest},indent=2));print('STAGED review only; exact replay PASS; live source unchanged')

