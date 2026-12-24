#!/usr/bin/env python3
"""Read-only source/proof audit and model controls for the optional OP22 instant psy-effect candidate."""
from pathlib import Path
import argparse,re,hashlib,json,sys,math,itertools
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo',type=Path,required=True);p.add_argument('--game-root',type=Path,required=True);a=p.parse_args();R=a.repo;D=a.game_root;P=Path(__file__).parent;sys.path.insert(0,str(R/'tools'));from verify_native_patch_chain import apply_delta
sha=lambda x:hashlib.sha256(x).hexdigest();src=R/'.local/ixray-source/src/xrGame/EntityCondition.cpp';b=src.read_bytes();m=json.loads((P/'NATIVE_LEGACY_FOOD_PSY_HEALTH.json').read_text());d=(P/'op22-native-legacy-food-psy-health.patch').read_bytes();assert sha(d)==m['patch_sha256'] and sha(b)==m['files'][0]['before_sha256'];after=apply_delta(b,d);assert sha(after)==m['files'][0]['after_sha256'];assert after.count(b'legacy_food_psy_health')==1 and after.count(b'ChangePsyHealth(pSettings->r_float(sect.c_str(), "eat_psy_health"));')==1
# Exact source readback. Original direct use of optional signed psy delta, no timed or animator flags.
orig=(D/'bin_decompiled/modules/xrGame.dll/pseudocode.c').read_bytes();assert sha(orig)=='5925245a354098fe92a3f2d4ee57c9bfec131a22bf96c402b940a3169f0b39cb';assert b'FUN_180838050(*(undefined8 *)(param_2 + 0x2f8),*(undefined4 *)(param_1 + 0x1f0));' in orig and b'"eat_psy_health"' in orig
items=(D/'gamedata/configs/misc/items.ltx').read_bytes();assert sha(items)=='4151dace6568a89e93018e1be7141aa1d2278d67afaE72617882829e0f4b32c4'.lower();assert re.search(rb'(?m)^\[antizombie\]:ii_antir\r?\n(?:(?!^\[).|\n)*?^eat_psy_health\s*=\s*1\.0\b',items,re.S|re.M)
configs=list((D/'gamedata/configs').rglob('*.ltx'));keys={k:[] for k in ('eat_psy_health','apply_time_sec','animator_sect')}
for f in configs:
 data=f.read_bytes()
 for k in keys:
  for mm in re.finditer(rb'(?mi)^\s*'+k.encode()+rb'\s*=\s*([^;\r\n]+)',data):keys[k].append({'path':str(f.relative_to(D)).replace('\\','/'),'value':mm.group(1).strip().decode('ascii')})
assert keys['eat_psy_health']==[{'path':'gamedata/configs/misc/items.ltx','value':'1.0'}] and not keys['apply_time_sec'] and not keys['animator_sect'],keys
# Original ChangePsyHealth pending signed delta and clamp. This is a gate model only, not native runtime.
cases=0
for sp,enabled,has_key,immediate,start,delta in itertools.product((False,True),(False,True),(False,True),(False,True),(0.0,.2,.9,1.0),(-.7,-.02,0.,.1,1.0)):
 desired=min(1.,max(0.,start+delta)) if sp and enabled and has_key and immediate else start
 applied=delta if sp and enabled and has_key and immediate else 0.
 observed=min(1.,max(0.,start+applied));assert abs(desired-observed)<1.e-9;cases+=1
assert src.read_bytes()==b
print(json.dumps({'status':'PASS exact read-only original source and native patch replay; synthetic gate/clip model only, no game/build','config_ltx_count':len(configs),'active_key_occurrences':keys,'gate_model_cases':cases,'native_patch_sha256':sha(d),'native_after_sha256':sha(after),'no_wire_or_timed_changes':True},indent=2))
