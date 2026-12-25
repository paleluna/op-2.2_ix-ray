#!/usr/bin/env python3
"""Read-only full pinned native replay including one pending combined V4 group. No source/canonical writes."""
from pathlib import Path
import hashlib,json,re,runpy,subprocess
R=Path(__file__).resolve().parents[2];Q=Path(__file__).resolve().parent;SRC=R/'.local/ixray-source';h=lambda b:hashlib.sha256(b).hexdigest();fh=lambda p:h(p.read_bytes());j=lambda p:json.loads(p.read_bytes())
def replay():
 m=j(Q/'manifest.pending.json');assert m['status'].startswith('HOLD_');old=R/m['prior_patch_inventory']['path'];inv=j(old);assert len(inv)==415 and fh(old)==m['prior_patch_inventory']['sha256'];inventory=lambda:{p.relative_to(R/'patches').as_posix():fh(p) for p in (R/'patches').rglob('*') if p.is_file()};assert inventory()==inv and fh(R/'MANIFEST.json')==m['root_manifest_sha256'] and fh(R/'tools/verify_native_patch_chain.py')==m['prior_order_sha256'];c=runpy.run_path(str(R/'tools/verify_native_patch_chain.py'));BASE=c['BASE'];ORDER=c['ORDER'];delta=c['apply_delta'];assert len(ORDER)==126 and subprocess.check_output(['git','-C',str(SRC),'rev-parse','HEAD']).decode().strip()==BASE;tree=subprocess.check_output(['git','-C',str(SRC),'ls-tree','-r','--name-only','-z',BASE]).decode('utf-8').split('\0');paths={}
 for rel in filter(None,tree):paths.setdefault(rel.casefold(),[]).append(rel)
 state={};steps=[];resolved={}
 groups=[(R/f'patches/op22-native-{key}.patch',R/f'patches/NATIVE_{ident}.json') for key,ident in ORDER]+[(R/m['native']['exact_candidate_patch'],R/m['native']['pending_manifest'])];assert fh(groups[-1][0])==m['native']['patch_sha256'] and fh(groups[-1][1])==m['native']['sha256']
 for pp,mp in groups:
  n=j(mp);diff=pp.read_bytes();assert h(diff)==n['patch_sha256'] and n['source_commit']==BASE;parsed=re.sub(rb'(?m)^--- /dev/null\r?\n\+\+\+ b/([^\r\n]+)\r?\n',lambda x:b'--- a/'+x[1]+b'\n+++ b/'+x[1]+b'\n',diff);sections={x.splitlines()[0].decode():re.split(rb'(?m)^diff --git ',x,maxsplit=1)[0] for x in re.split(rb'(?m)^--- a/',parsed)[1:]}
  for f in n.get('files',[n]):
   raw=f['file'];fold=raw.casefold();matches=paths.get(fold,[]);assert len(matches)<=1;rel=resolved.setdefault(fold,matches[0] if matches else raw)
   if rel not in state:
    if f['before_sha256'] is None:assert not matches;state[rel]=b''
    else:
     assert len(matches)==1;b=subprocess.check_output(['git','-C',str(SRC),'show',BASE+':'+rel]);candidate=[b,b.replace(b'\r\n',b'\n'),b.replace(b'\r\n',b'\n').replace(b'\n',b'\r\n')];state[rel]=next(v for v in candidate if h(v)==f['before_sha256'])
   assert state[rel]==b'' if f['before_sha256'] is None else h(state[rel])==f['before_sha256'];state[rel]=delta(state[rel],sections[raw]);assert h(state[rel])==f['after_sha256'];steps.append({'patch':pp.name,'file':raw,'canonical_git_file':rel,'before_sha256':f['before_sha256'],'after_sha256':f['after_sha256']})
  if pp==groups[-2][0]:assert len(steps)==385 and len(state)==206
 assert len(groups)==127 and len(state)==207 and len(steps)==391
 for rel,b in state.items():
  actual=(SRC/rel).read_bytes()
  if rel.casefold()=="src/xrgame/ui/uimainingamewnd.cpp":
   assert h(actual)=="b8c076a491bde6ce6cd27f4d787b459031065da7e47ac4a9e48f89224c96a017" and h(b)=="fbdc177ef6d3fea07b19ede184248207ea01fca49d087b6e29cca1e12beb4563"
  else:assert actual==b,rel
 assert inventory()==inv and fh(R/'MANIFEST.json')==m['root_manifest_sha256'] and fh(R/'tools/verify_native_patch_chain.py')==m['prior_order_sha256'];return {'status':'HOLD_READONLY_PROSPECTIVE_NATIVE_REPLAY_VERIFIED_NO_CANONICAL_WRITES','source_commit':BASE,'native_groups':127,'unique_paths':207,'operations':391,'prior_groups':126,'prior_operations':385,'prior_patch_files':415,'current_V3_source_exact_and_V4_virtual_only':True,'steps':steps}
if __name__=='__main__':print(json.dumps(replay(),ensure_ascii=True,indent=2))
