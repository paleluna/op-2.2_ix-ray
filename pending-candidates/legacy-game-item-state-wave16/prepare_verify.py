"""Offline exact legacy fictional game item-state enum/query and active Lua consumer model. No native build, engine/game launch, or source/live edits."""
from pathlib import Path
import sys,hashlib,json,re,difflib,subprocess,importlib.util,ctypes
R,D=map(Path,sys.argv[1:]);S=R/'.local/ixray-source';O=Path(__file__).resolve().parent;H=lambda b:hashlib.sha256(b).hexdigest();hf=lambda p:H(p.read_bytes());jb=lambda j:(json.dumps(j,indent=2,ensure_ascii=True)+'\n').encode();REL='src/xrGame/script_game_object_script.cpp';BASE='ebfe2458295a73b4e3e1c011576a5f621f629ce4';BEFORE='d20c9a676c902794ec53ccf63d79d2560b6c9b5492ee824c3e95c364b6476d7f';STAGE='cabceded9bef81c475e265330c5130777c0e9cee2821f368831b522ac77e9a25';LUA='09fd13282c381f5b9afae3debb986474656d466006c80591e9da251f0ddcc47c'
def req(c,msg):
 if not c:raise AssertionError(msg)
def put(p,b):
 if p.exists():req(p.read_bytes()==b,'different existing output '+p.name)
 else:p.write_bytes(b)
 req(p.read_bytes()==b,'write mismatch')
req(D.name.casefold().endswith(' dev') and subprocess.check_output(['git','-C',str(S),'rev-parse','HEAD']).decode().strip()==BASE,'wrong DEV/source base');orig=(S/REL).read_bytes();req(H(orig)==BEFORE and orig.count(b'\r\n')==orig.count(b'\n'),'exact Wave16 source preimage mismatch');
# Independent original evidence: original client and CSE registrations differ. Only client API is restored.
pseudo=D/'bin_decompiled/modules/xrGame.dll/pseudocode.c';ranges=[(891487,891508),(892329,892365),(1053291,1053341),(1257042,1257049),(1259780,1259805)];parts={a:[] for a,b in ranges};hh=hashlib.sha256()
with pseudo.open('rb') as f:
 for i,l in enumerate(f,1):
  hh.update(l)
  for a,b in ranges:
   if a<=i<=b:parts[a].append(l.decode('utf-8','replace'))
old={k:int(v,0) for k,v in re.findall(r'local_\w+ = "(e\w+)";\s*local_\w+ = (0x[0-9a-f]+|\d+);',''.join(parts[1053291]))};legacy={'eIdle':0,'eFire':1,'eFire2':2,'eReload':3,'eShowing':4,'eHiding':5,'eHidden':6,'eMisfire':7,'eMagEmpty':8,'eSwitch':9,'eDetachScope':10,'eAttachScope':11,'eDetachGL':12,'eAttachGL':13,'eProcessScope':16,'eProcessGL':17};req(old==legacy,'original enum values differ');req('class_base(local_688,"EWeaponStates")' in ''.join(parts[1053291]),'original enum registration absent');req('FUN_1805dc910' in ''.join(parts[891487]) and '"get_weapon_state"' in ''.join(parts[891487]),'original client registration mismatch');body=''.join(parts[892329]);req('get_weapon_state] for non-CWeapon object!' in body and 'uVar1 = 0;' in body and 'local_18 + 0x448' in body and 'return uVar1;' in body,'original client getter contract mismatch');req('param_1 + 0x201' in ''.join(parts[1257042]) and '"get_weapon_state"' in ''.join(parts[1259780]),'separate CSE getter not recognized')
# Derive exact current numeric states from actual logical enum definitions, not historical raw equality.
hud=(S/'src/xrGame/HudItem.h').read_text(encoding='latin1');weap=(S/'src/xrGame/Weapon.h').read_text(encoding='latin1');h=re.search(r'enum\s+EHudStates[^\{]*\{([^}]+)\}',hud,re.S);w=re.search(r'enum\s+EWeaponStates\s*:\s*u8\s*\{([^}]+)\}',weap,re.S);req(h and w,'native state enums absent')
def enum_members(s,ctx=None):
 out=dict(ctx or {});v=-1
 for ent in re.sub(r'//[^\n]*','',s).split(','):
  x=ent.strip()
  if not x:continue
  m=re.fullmatch(r'(e\w+)(?:\s*=\s*(.+))?',x);req(m,'unparsed native state '+x)
  name,expr=m.groups()
  if expr:
   if expr.isdecimal():v=int(expr)
   elif expr in out:v=out[expr]
   else:
    add=re.fullmatch(r'(e\w+)\s*\+\s*(\d+)',expr);req(add and add[1] in out,'unsupported enum expression');v=out[add[1]]+int(add[2])
  else:v+=1
  out[name]=v
 return out
actual=enum_members(w[1],enum_members(h[1]));shared=['eIdle','eFire','eFire2','eReload','eShowing','eHiding','eHidden','eMisfire','eSwitch'];mapping={actual[n]:legacy[n] for n in shared};req(mapping=={0:0,10:1,11:2,12:3,1:4,2:5,3:6,13:7,14:9},'native common-state mapping changed');req('GetState\t' in hud and 'return\t\tm_hud_item_state' in hud,'actual native state getter changed');
# Enumerate every actual live literal call (not a comment). Only active battery binder equality consumes query.
live=[];state_enum_uses=[];binder=D/'gamedata/scripts/binders/binder_minigan.script';b=binder.read_bytes();req(b'local state=active_item:get_weapon_state()' in b and b'if state==EWeaponStates.eFire then' in b and b'--log(EWeaponStates_str[state]' in b,'actual binder shape changed');
for p in (D/'gamedata/scripts').rglob('*.script'):
 for i,l in enumerate(p.read_bytes().splitlines(),1):
  if l.lstrip().startswith(b'--'):continue
  if re.search(rb'\bget_weapon_state\s*\(',l):live.append([p.relative_to(D).as_posix(),i,l.decode('cp1251','replace').strip()])
  if re.search(rb'\bEWeaponStates\b',l):state_enum_uses.append([p.relative_to(D).as_posix(),i])
req(len(live)==1 and live[0][:2]==['gamedata/scripts/binders/binder_minigan.script',77],'more or different live getter consumers; hold candidate');req(not any(re.search(rb'\bEWeaponStates_str\s*\[\s*state\s*\]',l) for l in b.splitlines() if not l.lstrip().startswith(b'--')),'exhaustive state lookup active; hold');
config_refs=[]
for p in (D/'gamedata/configs/weapons').rglob('*.ltx'):
 for i,l in enumerate(p.read_bytes().splitlines(),1):
  if b'binder_minigan.init' in l and not l.lstrip().startswith(b';'):config_refs.append([p.relative_to(D).as_posix(),i,hf(p)])
req(len(config_refs)>=4 and any('w_m134.ltx' in x[0] for x in config_refs) and any('w_m_134.ltx' in x[0] for x in config_refs),'active binder config refs missing')
# Confirm actual missing global/legacy getter and separate state binder callback in all current source.
native_missing={'EWeaponStates_lua_global':[],'get_weapon_state_literal':[],'on_state_change_script_callback':[]}
for p in (S/'src').rglob('*'):
 if p.suffix.lower() not in {'.cpp','.h','.hpp','.inl'} or not p.is_file():continue
 data=p.read_bytes()
 for k,z in [('EWeaponStates_lua_global',b'"EWeaponStates"'),('get_weapon_state_literal',b'"get_weapon_state"'),('on_state_change_script_callback',b'"on_state_change"')]:
  if z in data:native_missing[k].append(p.relative_to(S).as_posix())
req(not any(native_missing.values()),'native state enum/query/callback already changed; hold')
# One exact source file and four anchors. Same logical current names, distinct exact legacy numeric enum.
nl=b'\r\n';replace=[]
def edit(old,new):
 global orig,post
 req(post.count(old)==1,'exact source edit anchor mismatch');post=post.replace(old,new,1);replace.append((old,new))
post=orig;edit(b'#include "Inventory.h"'+nl,b'#include "Inventory.h"'+nl+b'#include "Weapon.h"'+nl+b'#include <array>'+nl+b'#include <atomic>'+nl)
em='enum class Op22LegacyWeaponState : u32\n{\n'+''.join('\t'+k+' = '+str(v)+',\n' for k,v in legacy.items())+'};\n\n';helper='''// OP-2.2 original Lua keeps its own logical weapon-state numbering.
// This query is read-only. Current-only states have no equivalent original value.
static u32 op22_get_weapon_state(const CScriptGameObject* item)
{
    const auto* weapon = item ? item->object().cast_weapon() : nullptr;
    if (!weapon)
    {
        ai().script_engine().script_log(ScriptStorage::eLuaMessageTypeError, "call [get_weapon_state] for non-CWeapon object!");
        return 0;
    }
    const u8 state = weapon->GetState();
    switch (state)
    {
'''+''.join('    case CWeapon::'+n+': return static_cast<u32>(Op22LegacyWeaponState::'+n+');\n' for n in shared)+'''    default:
        // 255 is explicitly unmapped, outside the original enum, never a fake legacy transition.
        static std::array<std::atomic_bool, 256> warned{};
        if (!warned[state].exchange(true, std::memory_order_relaxed))
            Msg("~ [OP22] get_weapon_state: IX state %u has no exact legacy mapping", static_cast<u32>(state));
        return 255;
    }
}

''';anchor=b'static void SetActorMovementRestriction(CScriptGameObject* self, u32 mask)';edit(anchor,(em+helper).encode().replace(b'\n',nl)+anchor)
anchor=b'         class_<enum_exporter<CActorCondition::EActorMovementRestrictions>>("EActorMovementRestrictions")';enum_export='''        class_<enum_exporter<Op22LegacyWeaponState>>("EWeaponStates")
            .enum_("legacy_weapon_states")
            [
'''+',\n'.join('                value("'+k+'", int(Op22LegacyWeaponState::'+k+'))' for k in legacy)+'''\n            ],

''';# Actual spaces may differ; anchor exact leading spaces from source.
anchor=b'        class_<enum_exporter<CActorCondition::EActorMovementRestrictions>>("EActorMovementRestrictions")';edit(anchor,enum_export.encode().replace(b'\n',nl)+anchor)
anchor=b'.def("is_pnv", &op22_is_pnv))';edit(anchor,b'.def("is_pnv", &op22_is_pnv).def("get_weapon_state", &op22_get_weapon_state))');rev=post
for a,z in reversed(replace):req(rev.count(z)==1,'reverse anchor mismatch');rev=rev.replace(z,a,1)
req(rev==orig,'unrelated original source bytes changed');patch=b'diff --git a/'+REL.encode()+b' b/'+REL.encode()+b'\n'+b''.join(difflib.diff_bytes(difflib.unified_diff,orig.splitlines(True),post.splitlines(True),fromfile=('a/'+REL).encode(),tofile=('b/'+REL).encode(),n=3));sp=importlib.util.spec_from_file_location('delta',R/'tools/verify_native_patch_chain.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);req(m.apply_delta(orig,patch.split(b'--- a/',1)[1])==post,'exact source patch replay mismatch')
# Real current Lua DLL, isolated synthetic model of enum init / sole equality branch; no game objects, input, or combat simulation.
stage=R/'docs/WAVE16_BUILD_STAGE.json';dll=D/'bin_ixray_wave16/lua51.dll';req(hf(stage)==STAGE and hf(dll)==LUA,'actual verified Wave16 Lua DLL differs');table=re.search(rb'local EWeaponStates_str=\{.*?\n\}',b,re.S);req(table,'original binder state lookup table missing');lua='EWeaponStates={'+','.join(k+'='+str(v) for k,v in legacy.items())+'}\n'+table[0].decode('ascii')+'\nlocal map={'+','.join('['+str(k)+']='+str(v) for k,v in mapping.items())+'}\nlocal function query(s) return map[s] or 255 end\nlocal known=0; for raw=0,255 do local v=query(raw); assert((v==EWeaponStates.eFire)==(raw==10)); if map[raw]~=nil then known=known+1; assert(EWeaponStates_str[v]~=nil) else assert(v==255) end end\nassert(known==9); local count=0; for k,v in pairs(EWeaponStates_str) do count=count+1 end; assert(count==16); assert(EWeaponStates_str[1]=="eFire" and EWeaponStates_str[4]=="eShowing" and EWeaponStates_str[6]=="eHidden")\n';l=ctypes.CDLL(str(dll));l.luaL_newstate.restype=ctypes.c_void_p;l.luaL_openlibs.argtypes=[ctypes.c_void_p];l.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];l.luaL_loadbuffer.restype=ctypes.c_int;l.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];l.lua_pcall.restype=ctypes.c_int;l.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];l.lua_tolstring.restype=ctypes.c_char_p;l.lua_close.argtypes=[ctypes.c_void_p];state=l.luaL_newstate()
try:
 l.luaL_openlibs(state);bb=lua.encode();rc=l.luaL_loadbuffer(state,bb,len(bb),b'@legacy_item_state_readonly_model');req(rc==0,repr(l.lua_tolstring(state,-1,None)));rc=l.lua_pcall(state,0,0,0);req(rc==0,repr(l.lua_tolstring(state,-1,None)))
finally:l.lua_close(state)
manifest={'source_commit':BASE,'patch_sha256':H(patch),'files':[{'file':REL,'before_sha256':H(orig),'after_sha256':H(post)}],'scope':'Original client Lua read-only get_weapon_state and exact EWeaponStates constants; shared logical IX states mapped explicitly, current-only unmapped sentinel 255+once/state diagnostic, original nonweapon return0/log. No state transition, server CSE alias, event dispatch, gameplay simulation or callback mutation.','status':'OFFLINE_ORIGINAL_EVIDENCE_EXACT_SOURCE_REPLAY_ACTUAL_LUA_MODEL_PASS_UNBUILT_NOT_RUNTIME_VERIFIED'};proof={'original_pseudocode_sha256':hh.hexdigest(),'original_client_registration':'FUN_1805d9830, lines891500–891501 -> FUN_1805dc910, client returns CWeapon state/nonweapon logs+0 (lines892330–892362)','original_separate_CSE_registration':'FUN_1809c24ec, original CSE getter byte +0x201 FUN_1809bd200, no live CSE call; not restored','original_enum_registration':'FUN_1807837d8, lines1053291–1053338','legacy_enum':legacy,'current_state_enum_source_sha':{n:hf(S/n) for n in ('src/xrGame/HudItem.h','src/xrGame/Weapon.h')},'current_native_all_named_states':actual,'exact_shared_mapping':{n:{'native':actual[n],'legacy':legacy[n]} for n in shared},'legacy_states_without_exact_native_equivalent':[n for n in legacy if n not in shared],'unmapped_native_result':255,'nonweapon_original_result':0,'active_getter_calls':live,'active_binder_sha':hf(binder),'active_config_refs':config_refs,'actual_legacy_enum_consumer_sites':state_enum_uses,'current_native_missing_literals':native_missing,'actual_wave16_lua_dll_sha':hf(dll),'offline_lua_model':{'legacy_top_level_table_entries':16,'shared_states_exact':9,'all_native_byte_inputs_tested':256,'active_fire_equality_only':True,'unknowns_never_map_to_legacy_fire':True,'no_live_game_objects_or_transitions':True},'separate_gap':'bind_fot and binder_detonator use same globals for on_state_change binder callbacks. Current source lacks literal on_state_change dispatch. Candidate only restores query and enum, not missing event callbacks or original attach/process states.'};put(O/'NATIVE_LEGACY_GAME_ITEM_STATE.json',jb(manifest));put(O/'op22-native-legacy-game-item-state.patch',patch);put(O/'OFFLINE_SOURCE_AND_LUA_EVIDENCE.json',jb(proof));put(O/'legacy_state_model.lua',lua.encode());req(hf(S/REL)==BEFORE,'live source changed');print(json.dumps({'status':manifest['status'],'before':H(orig),'after':H(post),'patch':H(patch),'manifest_sha':hf(O/'NATIVE_LEGACY_GAME_ITEM_STATE.json'),'proof_sha':hf(O/'OFFLINE_SOURCE_AND_LUA_EVIDENCE.json'),'model_sha':hf(O/'legacy_state_model.lua'),'actual_calls':len(live),'known_mapped_states':len(mapping),'all_unmapped':255},indent=2))
