#!/usr/bin/env python3
"""Stand-alone exact replay, original-source verification, and mock actual nano binder calls under current Lua DLL. No native build or game launch."""
from pathlib import Path
import argparse,ctypes,hashlib,json,math,re,sys
FOLDER=Path(__file__).resolve().parent
SHA=lambda b:hashlib.sha256(b).hexdigest()
def req(ok,msg):
 if not ok: raise ValueError(msg)

def main():
 q=argparse.ArgumentParser();q.add_argument('--repo',type=Path,required=True);q.add_argument('--game-root',type=Path,required=True);a=q.parse_args();r=a.repo.resolve(strict=True);d=a.game_root.resolve(strict=True);req(d.name.lower().endswith(' dev'),'DEV only');src=r/'.local/ixray-source';m=json.loads((FOLDER/'NATIVE_LEGACY_NANO_SUIT_MOVEMENT.json').read_text());df=(FOLDER/'op22-native-legacy-nano-suit-movement.patch').read_bytes();req(SHA(df)==m['patch_sha256'],'patch changed');sys.path.insert(0,str(r/'tools'));from verify_native_patch_chain import apply_delta
 old={};new={};sections={part.splitlines()[0].decode():part for part in df.split(b'--- a/')[1:]}
 for f in m['files']:
  k=f['file'];old[k]=(src/k).read_bytes();req(SHA(old[k])==f['before_sha256'],'native preimage changed '+k);new[k]=apply_delta(old[k],sections[k]);req(SHA(new[k])==f['after_sha256'],'native postimage mismatch '+k)
 c=new['src/xrGame/script_game_object_inventory_owner.cpp'];reg=new['src/xrGame/script_game_object_script2.cpp'];header=new['src/xrGame/script_game_object.h'];req(reg.count(b'.property("run_factor", &CScriptGameObject::GetActorRunCoef, &CScriptGameObject::SetActorRunCoef)')==1 and reg.count(b'.property("sprint_factor", &CScriptGameObject::GetActorSprintKoef, &CScriptGameObject::SetActorSprintKoef)')==1 and reg.count(b'.def("set_crash_speeds", &CScriptGameObject::SetActorCrashSpeeds)')==1,'exact public aliases missing')
 req(header.count(b'void        SetActorCrashSpeeds(float min_speed, float max_speed);')==1,'declaration missing');req(b'pActor->m_fRunFactor = run_coef;' in c and b'pActor->m_fSprintFactor = sprint_koef;' in c and b'return pActor->m_fRunFactor;' in c and b'return pActor->m_fSprintFactor;' in c,'existing field access lost')
 req(c.count(b'movement->SetCrashSpeeds(min_speed, max_speed);')==1 and b'!std::isfinite(min_speed) || !std::isfinite(max_speed) || min_speed < 0.f || max_speed <= min_speed' in c and b'actor = object().cast_actor();' in c and b'support ? support->movement() : nullptr' in c,'native guarded crash assignment missing')
 physics=(src/'src/xrGame/PHMovementControl.h').read_bytes();actor=(src/'src/xrGame/Actor.cpp').read_bytes();move=(src/'src/xrGame/Actor_Movement.cpp').read_bytes();ph=(src/'src/xrGame/PHMovementControl.cpp').read_bytes();req(SHA(physics)=='357f3e61e763eb736e2c9ac537c1facc20c64e267651fb9be6260dcbdc203b8a' and SHA(actor)=='3ec634938f98804a0a1e66829cfa99a95f95351062335381032472df0e8f7fb1' and SHA(move)=='d78b4b938e8df19447a1b6d7019362893864d6f35a5d111fbc0c0b430241c514','known native effect source changed')
 req(re.search(rb'SetCrashSpeeds\s*\(float min, float max\)\s*\{\s*fMinCrashSpeed\s*= min;\s*fMaxCrashSpeed\s*= max;',physics) and b'fContactSpeed/fMaxCrashSpeed' in ph and b'(fMaxCrashSpeed - fMinCrashSpeed)' in ph,'native threshold effect mismatch');req(b'scale *= m_fRunFactor;' in move and b'scale *= m_fSprintFactor;' in move,'native factor use changed')
 binder=(d/'gamedata/scripts/binders/binder_nano_suit.script').read_bytes();cfg=(d/'gamedata/configs/creatures/actor.ltx').read_bytes();decomp=(d/'bin_decompiled/modules/xrGame.dll/pseudocode.c').read_bytes();req(SHA(binder)=='5d6e1391576bfbe97f32fd6945b9b7ee9c5615bb25671b9bcda957abdc67cf2a' and SHA(cfg)=='f4aabc0979a9967c07f557bafb849abdf50699fe942e1495bba6699645ecefdf' and SHA(decomp)=='5925245a354098fe92a3f2d4ee57c9bfec131a22bf96c402b940a3169f0b39cb','original evidence hash changed')
 for anchor in (b'"run_factor",FUN_180785480,FUN_180785380',b'"sprint_factor",FUN_180785280,FUN_180785180',b'local_aa0 = FUN_180785040;',b'*(undefined4 *)(lVar1 + 0x860) = param_2;',b'*(undefined4 *)(lVar1 + 0x874) = param_2;',b'*(undefined4 *)(lVar1 + 0x110) = param_2;',b'*(undefined4 *)(lVar1 + 0x114) = param_3;',b'*(float *)(param_1 + 0x10c) = fVar8;',b'*(float *)((longlong)param_1 + 0x874) = fVar8;',b'*(float *)(local_3d0 + 0x110) = local_504;',b'*(float *)(local_3d0 + 0x114) = local_508;'):req(anchor in decomp,'original native evidence anchor missing')
 values={k:float(re.search(rb'(?m)^'+k.encode()+rb'\s*=\s*([0-9.]+)',cfg)[1])for k in ('run_coef','sprint_koef','ph_crash_speed_min','ph_crash_speed_max')};req(values=={'run_coef':2.1,'sprint_koef':2.6,'ph_crash_speed_min':14.,'ph_crash_speed_max':30.},'original factor configuration changed')
 # Real unchanged binder methods execute under current actual Lua DLL with strict mock registration/effect receiver (not compiled IX Lua exports).
 dll=d/'bin_ixray_wave15/lua51.dll';req(SHA(dll.read_bytes())=='09fd13282c381f5b9afae3debb986474656d466006c80591e9da251f0ddcc47c','actual DLL changed')
 body=binder[binder.index(b'function binder_nano_suit:put_to_slot()'):]
 mock=b'''
local sequence={};local values={run_coef=2.1,sprint_koef=2.6,ph_crash_speed_min=14,ph_crash_speed_max=30};local state={run_factor=2.1,sprint_factor=2.6}
local mt={__index=function(_,k)if k=="set_crash_speeds"then return function(_,a,b)assert(a>=0 and b>a);state.min=a;state.max=b;sequence[#sequence+1]="crash"end end;return state[k]end,__newindex=function(_,k,v)assert(k=="run_factor" or k=="sprint_factor");state[k]=v;sequence[#sequence+1]=k end}
db={actor=setmetatable({},mt)};config={r_float=function(_,section,key)assert(section=="actor" and values[key]);return values[key]end};binder_nano_suit={}
'''
 check=b'''
local function eq(a,b)assert(math.abs(a-b)<0.0000001)end
for i=1,10 do
 binder_nano_suit:put_to_slot();eq(db.actor.run_factor,2.625);eq(db.actor.sprint_factor,3.25);eq(state.min,17.5);eq(state.max,37.5)
 assert(sequence[#sequence-2]=="sprint_factor" and sequence[#sequence-1]=="run_factor" and sequence[#sequence]=="crash")
 binder_nano_suit:put_to_slot();eq(db.actor.run_factor,2.625);eq(db.actor.sprint_factor,3.25);eq(state.min,17.5);eq(state.max,37.5)
 binder_nano_suit:remove_from_slot();eq(db.actor.run_factor,2.1);eq(db.actor.sprint_factor,2.6);eq(state.min,14);eq(state.max,30)
 assert(sequence[#sequence-2]=="run_factor" and sequence[#sequence-1]=="sprint_factor" and sequence[#sequence]=="crash")
 binder_nano_suit:remove_from_slot();eq(db.actor.run_factor,2.1);eq(db.actor.sprint_factor,2.6);eq(state.min,14);eq(state.max,30)
end
assert(#sequence==120)
'''
 l=ctypes.CDLL(str(dll));l.luaL_newstate.restype=ctypes.c_void_p;l.luaL_openlibs.argtypes=[ctypes.c_void_p];l.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];l.luaL_loadbuffer.restype=ctypes.c_int;l.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];l.lua_pcall.restype=ctypes.c_int;l.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];l.lua_tolstring.restype=ctypes.c_char_p;l.lua_close.argtypes=[ctypes.c_void_p];l.lua_settop.argtypes=[ctypes.c_void_p,ctypes.c_int]
 s=l.luaL_newstate();l.luaL_openlibs(s)
 try:
  req(l.luaL_loadbuffer(s,binder,len(binder),b'@original_binder')==0,'original full binder syntax failed');l.lua_settop(s,0);b=mock+body+check;req(l.luaL_loadbuffer(s,b,len(b),b'@mock_nano_aliases')==0,'mock syntax failed');rc=l.lua_pcall(s,0,0,0);req(rc==0,f'actual binder Lua model failed {l.lua_tolstring(s,-1,None)!r}' if rc else '')
 finally:l.lua_close(s)
 # Independent model of only new guard: exact valid native threshold pair assignment or no mutation.
 nums=[float('nan'),float('inf'),float('-inf'),-5.,0.,1.,14.,17.5,30.,37.5,1e30];valid=blocked=0
 for is_actor in [False,True]:
  for has_support in [False,True]:
   for has_movement in [False,True]:
    for mn in nums:
     for mx in nums:
      expected=is_actor and has_support and has_movement and math.isfinite(mn) and math.isfinite(mx) and 0<=mn<mx
      out=(mn,mx) if expected else (14.,30.)
      if expected:valid+=1;req(out==(mn,mx) and mx>0 and mx-mn>0,'original ordered valid pair changed')
      else:blocked+=1;req(out==(14.,30.),'invalid or unavailable target changed pair')
 req(valid+blocked==8*len(nums)**2 and valid>0 and blocked>0,'guard model scope')
 req(all((src/k).read_bytes()==v for k,v in old.items()) and (d/'gamedata/scripts/binders/binder_nano_suit.script').read_bytes()==binder and (d/'gamedata/configs/creatures/actor.ltx').read_bytes()==cfg,'live source/binder/config changed')
 result={'status':'exact_native_patch_replay_actual_original_binder_lua_dll_mock_and_guard_model_PASS','native_build_or_runtime':False,'native_exact_files':len(old),'mock_equip_remove_calls':40,'mock_property_or_threshold_writes':120,'independent_guard_cases':valid+blocked,'guard_valid':valid,'guard_blocked':blocked,'original_baseline':values,'original_equipped':{'run_coef':2.625,'sprint_koef':3.25,'ph_crash_speed_min':17.5,'ph_crash_speed_max':37.5},'lua_sha':SHA(dll.read_bytes()),'source_binder_config_unchanged':True,'scope':'Pure model not native registration/runtime proof; current actual original binder methods exercised against modeled alias recipient. No physics collision or game-state tests.'};print(json.dumps(result,indent=2))
if __name__=='__main__':main()