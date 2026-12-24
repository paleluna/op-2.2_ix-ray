#!/usr/bin/env python3
"""Rebase staged PDA exact candidate onto exact previous holder nil-guard delta, no source changes."""
from pathlib import Path
import argparse,json,hashlib,re,sys
from stage_pda_addon_lifecycle import FILES,HOLDER,cpp_edits,patch_bytes,req,sha
p=argparse.ArgumentParser();p.add_argument('--repo',required=True,type=Path);p.add_argument('--previous',required=True,type=Path);p.add_argument('--pda',required=True,type=Path);p.add_argument('--output',required=True,type=Path);a=p.parse_args();src=a.repo/'.local/ixray-source';req(not a.output.exists(),'fresh stage only');sys.path.insert(0,str(a.repo/'tools'));from verify_native_patch_chain import apply_delta
old={x:(src/x).read_bytes() for x in FILES};m=json.loads((a.previous/'NATIVE_START_STOP_MENU_NULL.json').read_text());patch=(a.previous/'op22-native-start-stop-menu-null.patch').read_bytes();req(sha(patch)==m['patch_sha256'],'previous patch SHA mismatch');record=next(x for x in m['files'] if x['file']==HOLDER);sections={s.splitlines()[0].decode():s for s in re.split(rb'(?m)^--- a/',patch)[1:]};oldsha=sha(old[HOLDER]);req(oldsha in (record['before_sha256'],record['after_sha256']),'holder source unrelated drift');
if oldsha==record['before_sha256']:old[HOLDER]=apply_delta(old[HOLDER],sections[HOLDER]);
req(sha(old[HOLDER])==record['after_sha256']=='593a3cd91f01ceb017ea32b99e04d2afa7ad48a5f78e4274b47e941a9a28cf05','exact previous holder SHA')
prior=json.loads((a.pda/'NATIVE_PDA_ADDON_LIFECYCLE.json').read_text());pins={r['file']:r for r in prior['files']};req(all(sha(b)==pins[x]['before_sha256'] for x,b in old.items() if x!=HOLDER),'unrelated source drift')
new=cpp_edits(old);delta,recs=patch_bytes(old,new);sections={s.splitlines()[0].decode():s for s in re.split(rb'(?m)^--- a/',delta)[1:]};req(all(apply_delta(old[x],sections[x])==new[x] for x in new),'exact replay mismatch');req(all(sha(b)==pins[x]['after_sha256'] for x,b in new.items() if x!=HOLDER),'nonholder after drift')
a.output.mkdir(parents=True);(a.output/'op22-native-pda-addon-lifecycle.patch').write_bytes(delta);obj=dict(prior,patch_sha256=sha(delta),files=recs,requires_previous_patch_sha256=m['patch_sha256'],validation='Rebased on exact previous holder null patch after SHA; all other source before/after hashes unchanged from prior PDA candidate. Exact sequential replay verified. Native build/runtime pending.');(a.output/'NATIVE_PDA_ADDON_LIFECYCLE.json').write_text(json.dumps(obj,indent=2),encoding='ascii')
for rel,b in new.items():
 q=a.output/'candidate-native'/rel;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(b)
for name in ('op22-gamedata-pda-addon-lifecycle.patch','GAMEDATA_PDA_ADDON_LIFECYCLE.json'):(a.output/name).write_bytes((a.pda/name).read_bytes())
print(json.dumps(obj,indent=2))
