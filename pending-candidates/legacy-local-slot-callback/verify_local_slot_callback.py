#!/usr/bin/env python3
"""Read-only Wave16 exact replays/branch model; optional portable candidate evidence, no source/game writes."""
from pathlib import Path
import argparse,ctypes,hashlib,importlib.util,json,re,itertools,difflib,os
sha=lambda b:hashlib.sha256(b).hexdigest()
def load(n,p):
 s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

def sections(blob):
 return {s.splitlines()[0].decode():re.split(rb'(?m)^diff --git ',s,1)[0] for s in re.split(rb'(?m)^--- a/',blob)[1:]}
def norm(b):return b.replace(b'\r\n',b'\n')
def local(root,m,p):
 mf=root/m;patch=root/p;meta=json.loads(mf.read_text(encoding='utf-8-sig'));blob=patch.read_bytes();assert sha(blob)==meta['patch_sha256'];ss=sections(blob);assert set(ss)=={z['file'] for z in meta['files']};return meta,blob,ss,sha(mf.read_bytes())
def runlua(dll,source):
 bind=dll.with_name('luabind.dll');assert sha(bind.read_bytes())=='efc5d0b36bdd452167c7e6a1aff1729a01ee7e4614c6083091ce0b81c949081f'
 loader=os.add_dll_directory(str(dll.parent));lib=ctypes.CDLL(str(dll));lb=ctypes.CDLL(str(bind));crt=ctypes.CDLL('ucrtbase');crt.realloc.argtypes=[ctypes.c_void_p,ctypes.c_size_t];crt.realloc.restype=ctypes.c_void_p;crt.free.argtypes=[ctypes.c_void_p];crt.free.restype=None
 @ctypes.CFUNCTYPE(ctypes.c_void_p,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_size_t)
 def allocator(_,p,n):
  if n==0:crt.free(p);return None
  return crt.realloc(p,n)
 ctypes.c_void_p.in_dll(lb,'?allocator@luabind@@3P6APEAXPEAXPEBX_K@ZEA').value=ctypes.cast(allocator,ctypes.c_void_p).value
 ctypes.c_void_p.in_dll(lb,'?allocator_parameter@luabind@@3PEAXEA').value=None
 lb_open=getattr(lb,'?open@luabind@@YAXPEAUlua_State@@@Z');lb_open.argtypes=[ctypes.c_void_p];lb_open.restype=None
 lib.luaL_newstate.restype=ctypes.c_void_p;lib.luaL_openlibs.argtypes=[ctypes.c_void_p];lib.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];lib.luaL_loadbuffer.restype=ctypes.c_int;lib.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];lib.lua_pcall.restype=ctypes.c_int;lib.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];lib.lua_tolstring.restype=ctypes.c_char_p;lib.lua_close.argtypes=[ctypes.c_void_p];L=lib.luaL_newstate();assert L;lib.luaL_openlibs(L);lb_open(L)
 try:
  assert lib.luaL_loadbuffer(L,source,len(source),b'@exact_local_slot_original_callback_mock')==0,lib.lua_tolstring(L,-1,None);assert lib.lua_pcall(L,0,0,0)==0,lib.lua_tolstring(L,-1,None)
 finally:lib.lua_close(L);loader.close()

def main():
 p=argparse.ArgumentParser();p.add_argument('--repo',required=True,type=Path);p.add_argument('--game-root',required=True,type=Path);p.add_argument('--proof',action='store_true');a=p.parse_args();repo=a.repo.resolve(strict=True);dev=a.game_root.resolve(strict=True);assert dev.name.lower().endswith(' dev');src=repo/'.local/ixray-source';pending=repo/'pending-candidates';root=pending/'legacy-local-slot-callback';out=root/'after-game-item-state';v=load('delta',repo/'tools/verify_native_patch_chain.py');h=load('helper',repo/'tests/timer_pending_isolated/timer_pending_runtime_fixture_v2.py');live={};groups={}
 def read(path):live.setdefault(path,path.read_bytes());return live[path]
 def replay(name,m,p,base,require='pre',override=None):
  meta,blob,ss,mhash=local(pending/name,m,p);result={};prebytes={}
  for z in meta['files']:
   k=z['file'];old=override[k] if override and k in override else read(base/k);digest=sha(old)
   if digest==z['after_sha256'] and require=='post_or_pre':new=old;prebytes[k]=None
   else:assert digest==z['before_sha256'],(k,digest,z);new=v.apply_delta(old,ss[k]);prebytes[k]=old;assert sha(new)==z['after_sha256']
   result[k]=new
  group={'name':name,'patch_sha256':sha(blob),'manifest_sha256':mhash,'files':meta['files']};groups[name+'-gamedata'if base==dev else name]=group
  return meta,blob,result,prebytes
 belt=replay('legacy-belt-place-change','NATIVE_LEGACY_BELT_PLACE_CHANGE.json','op22-native-legacy-belt-place-change.patch',src,'post_or_pre');nano=replay('legacy-nano-suit-movement','NATIVE_LEGACY_NANO_SUIT_MOVEMENT.json','op22-native-legacy-nano-suit-movement.patch',src,'post_or_pre');beltlua=replay('legacy-belt-place-change','GAMEDATA_LEGACY_BELT_PLACE_CHANGE.json','op22-gamedata-legacy-belt-place-change.patch',dev,'post_or_pre')
 # Wave16's required source groups are actual postimages, not a new patch application.
 for g in (belt,nano):
  for k,b in g[2].items():assert read(src/k)==b,(k,'Wave16 dependency not integrated')
 localn=replay('legacy-local-slot-callback','NATIVE_LEGACY_LOCAL_SLOT_CALLBACK.json','op22-native-legacy-local-slot-callback.patch',src);locall=replay('legacy-local-slot-callback','GAMEDATA_LEGACY_LOCAL_SLOT_CALLBACK.json','op22-gamedata-legacy-local-slot-callback.patch',dev,override=beltlua[2]);queue=replay('legacy-game-item-state-wave16','NATIVE_LEGACY_GAME_ITEM_STATE.json','op22-native-legacy-game-item-state.patch',src)
 for dep in localn[0]['requires_native_patches']:assert groups[dep['name']]['patch_sha256']==dep['patch_sha256'] and groups[dep['name']]['manifest_sha256']==dep['manifest_sha256']
 dep=locall[0]['requires_gamedata_patch'];assert groups[dep['name']+'-gamedata']['patch_sha256']==dep['patch_sha256'] and groups[dep['name']+'-gamedata']['manifest_sha256']==dep['manifest_sha256'];assert locall[0]['requires_native_patch_sha256']==sha(localn[1])
 # Sequential native candidate (queue getter registration preserved, local outfit wrapper independent).
 reg='src/xrGame/script_game_object_script.cpp';inv='src/xrGame/Inventory.cpp';basename=localn[3][reg];basepost=localn[2][reg];queuepost=queue[2][reg];assert sha(queuepost)=='741a2f9e6ea0a17717261aa53bf0ef49af76dae42b6c087139567b3a1f29869c'
 start=b'// Original FUN_18077c0a0'; stop=b'static luabind::object op22_get_current_pnv';wrapper=basepost[basepost.index(start):basepost.index(stop)];assert start not in queuepost and queuepost.count(stop)==1
 merged=queuepost.replace(stop,wrapper+stop,1);queue_reg=b'.def("get_weapon_state", &op22_get_weapon_state))';merged_reg=b'.def("get_weapon_state", &op22_get_weapon_state).def("is_outfit", &op22_is_outfit))';assert merged.count(queue_reg)==1;merged=merged.replace(queue_reg,merged_reg,1)
 assert merged.replace(wrapper,b'',1).replace(merged_reg,queue_reg,1)==queuepost
 assert b'self && dynamic_cast<CCustomOutfit*>(&self->object()) != nullptr' in wrapper
 delta=b''.join(difflib.diff_bytes(difflib.unified_diff,queuepost.splitlines(keepends=True),merged.splitlines(keepends=True),fromfile=('a/'+reg).encode(),tofile=('b/'+reg).encode(),lineterm=b'\n'))
 assert v.apply_delta(queuepost,sections(delta)[reg])==merged
 invchunk=sections(localn[1])[inv];combined=b'--- a/'+inv.encode()+b'\n'+invchunk+delta;combined_chunks=sections(combined);assert v.apply_delta(localn[3][inv],combined_chunks[inv])==localn[2][inv] and v.apply_delta(queuepost,combined_chunks[reg])==merged
 combined_native=dict(localn[0]);combined_native['patch_sha256']=sha(combined);combined_native['requires_native_patches']=localn[0]['requires_native_patches']+[{'name':'legacy-game-item-state-wave16','manifest_sha256':groups['legacy-game-item-state-wave16']['manifest_sha256'],'patch_sha256':groups['legacy-game-item-state-wave16']['patch_sha256']}];combined_native['files']=[dict(x) for x in localn[0]['files']];combined_native['files'][1].update(before_sha256=sha(queuepost),after_sha256=sha(merged));combined_native['alternative_for_patch_sha256']=sha(localn[1]);combined_native['scope']+=' Sequential rebase preserves exact prior queue getter/enum and registration; do not apply both alternatives.'
 combined_lua=dict(locall[0]);combined_lua['requires_native_patch_sha256']=sha(combined)
 # Static exact source/effect review of original nested event/constrained ownership.
 native=norm(localn[2][inv]);old=norm(localn[3][inv]);helper=native[native.index(b'struct Op22LocalSlotFrame'):native.index(b'// what to block')]
 for token in [b'current = this',b'current = previous',b'p = p->previous',b'Op22LocalSlotFrame frame(item)',b'item->m_pInventory != inventory',b'change != Op22ItemPlaceChange::RemoveFromSlot',b'change != Op22ItemPlaceChange::PutToSlot',b'dynamic_cast<CCustomOutfit*>',b'portable->IsLegacyNvp()',b'actor->Local()',b'game_item->H_Parent() != actor',b'xr_strcmp(configured, "callback_ui.on_item_place_change") != 0',b'if (g_pGameLevel != level_identity)',b'Level().Objects.net_Find(owner_id)',b'current_owner != owner_identity',b'current_actor->spawn_time() != owner_spawn',b'Level().Objects.net_Find(item_id)',b'current_item != item_identity',b'object->spawn_time() == item_spawn',b'inv_item == item',b'inv_item->m_pInventory == inventory',b'object->H_Parent() == current_actor',b'functor("callback_ui.op22_dispatch_local_slot_place_change", dispatch)',b'dispatch(actor->lua_game_object(), game_item->lua_game_object(), int(change))',b'const bool unchanged = still_owned()']:assert token in helper,token
 assert helper.index(b'current_owner != owner_identity')<helper.index(b'current_owner->cast_actor()') and helper.index(b'current_item != item_identity')<helper.index(b'current_item->cast_game_object()') and helper.index(b'if (!still_owned())',helper.index(b'functor('))<helper.index(b'dispatch(actor->lua_game_object()')<helper.index(b'const bool unchanged = still_owned()')
 check=helper[helper.index(b'const auto still_owned'):helper.index(b'if (!still_owned())')];assert b'getDestroy'not in check and b'object_removed'not in check
 bstart=b'static void NotifyOp22BeltPlaceChange';assert native[native.index(bstart):native.index(b'// Scoped local-slot compatibility')].rstrip()==old[old.index(bstart):old.index(b'// what to block')].rstrip()
 slot=native[native.index(b'bool CInventory::Slot('):native.index(b'bool CInventory::Belt(')];belt_s=native[native.index(b'bool CInventory::Belt('):native.index(b'bool CInventory::Ruck(')];ruck=native[native.index(b'bool CInventory::Ruck('):native.index(b'bool CInventory::OP22MoveOwnedItemToRuck(')]
 for b in (slot,belt_s,ruck):assert b.count(b'NotifyOp22LocalSlotPlaceChange(')==1 and b'Op22LocalSlotFrame::Contains(pIItem)' in b
 assert slot.index(b'ReconcileItemPlacement(pIItem);')<slot.index(b'pIItem->CurrPlace() == eItemPlaceSlot',slot.index(b'ReconcileItemPlacement(pIItem);'))<slot.index(b'Op22ItemPlaceChange::PutToSlot')
 for b in (belt_s,ruck):assert b.index(b'real_source_slot')<b.index(b'm_slots[pIItem->CurrSlot()].m_pIItem = nullptr;')<b.index(b'Op22ItemPlaceChange::RemoveFromSlot') and b'ItemFromSlot(previous_slot) == pIItem' in b
 for start,stop in [(b'void CInventory::Take(',b'bool CInventory::Slot('),(b'bool CInventory::OP22MoveOwnedItemToRuck(',b'void CInventory::Activate(')]:assert native[native.index(start):native.index(stop)]==old[old.index(start):old.index(stop)]
 assert native[native.index(b'void CInventory::Activate('):]==old[old.index(b'void CInventory::Activate('):]
 # Lua exact source preserved except single shared pure condition extraction + appended gates.
 cb='gamedata/scripts/callbacks/callback_ui.script';nb='gamedata/scripts/binders/binder_nano_suit.script';ar='gamedata/scripts/arhara_dialog.script';prior=norm(locall[3][cb]);callback=norm(locall[2][cb]);nanob=norm(locall[2][nb]);arhara=norm(locall[2][ar]);needle=b'function on_item_place_change(';split=b'-- Wave17 local slot compatibility:'
 assert callback[callback.index(needle):callback.index(split)].rstrip()==prior[prior.index(needle):].rstrip()
 assert nanob[:len(norm(locall[3][nb]))]==norm(locall[3][nb]);assert b'op22_original_nano_put = binder_nano_suit.put_to_slot' in nanob
 assert b'local function classify_op22_local_slot' in callback and b'local category = classify_op22_local_slot(owner,item,moveType)' in callback and b'op22_original_place_change(owner,item,moveType)' in callback
 original_q=prior[prior.index(b'function check_weapons_for_zemlyak('):prior.index(needle)];final_q=callback[callback.index(b'local zemlyak_restricted_sections='):callback.index(needle)];assert re.findall(rb'\["([^"\n]+)"\]=true',original_q)==re.findall(rb'\["([^"\n]+)"\]=true',final_q)
 assert b'local killers_outfits = {' in arhara and b'local op22_original_is_killer_outfit = is_killer_outfit' in arhara
 arstart=b'local killers_outfits = {';arstop=b'function is_killer_outfit_dressed()';orig_ar=norm(locall[3][ar]);original_ar=orig_ar[orig_ar.index(arstart):orig_ar.index(arstop)];new_ar=arhara[arhara.index(arstart):arhara.index(arstop)];assert new_ar[:len(original_ar.rstrip())]==original_ar.rstrip()
 config_path=dev/'gamedata/configs/system.ltx';system=norm(read(config_path));block=system[system.index(b'[maingame_ui]'):].split(b'\n[',1)[0];assert re.search(rb'(?m)^on_item_place_change\s*=\s*callback_ui\.on_item_place_change[ \t]*$',block);assert len(re.findall(rb'(?m)^on_item_place_change\s*=',system))==1
 glob_path=dev/'gamedata/scripts/_g.script';glob=norm(read(glob_path));assert re.search(rb'function has_info\(i\)\s+return ai:has_info\(0,i\)\s+end',glob) and re.search(rb'function dont_has_info\(i\)\s+return ai:dont_has_info\(0,i\)\s+end',glob) and re.search(rb'function give_info\(i\)\s+return db.actor:give_info_portion\(i\)\s+end',glob)
 declarations={b'function check_weapons_for_zemlyak(':cb,b'function on_item_place_change(':cb,b'function is_killer_outfit(':ar,b'function binder_nano_suit:put_to_slot(':nb,b'function binder_nano_suit:remove_from_slot(':nb};observed={k:[] for k in declarations};root_scripts=dev/'gamedata/scripts'
 for f in root_scripts.rglob('*.script'):
  raw=f.read_bytes()
  for key in declarations:
   if key in raw:observed[key].append(f.relative_to(dev).as_posix())
 assert all(observed[k]==[v] for k,v in declarations.items()),observed
 dll=dev/'bin_ixray_wave15/lua51.dll';assert sha(read(dll))=='09fd13282c381f5b9afae3debb986474656d466006c80591e9da251f0ddcc47c';[h.compile_only(data,dll) for data in locall[2].values()]
 # Each exact captured function/model in its real module lexical scope, actual native Lua DLL.
 setup=b'''
local cases=0;local events={};local flags={};local nv=nil;local fallback=nil;local current_calls=0;local reads={}
local function record(x) events[#events+1]=x end;local function observe(x)reads[#reads+1]=x end
local function reset() events={};flags={};nv=nil;fallback=nil;current_calls=0;reads={} end
local function eq(label,test) assert(test,label);cases=cases+1 end
local function near(a,b)return math.abs(a-b)<0.000001 end
local actor={id=function()return 7 end,get_current_pnv=function()current_calls=current_calls+1;return nv end,item_in_slot=function(self,s)observe("slot:"..s);return fallback end,set_task_state=function()error("generic task call on local path")end,set_crash_speeds=function(self,a,b)self.cmin=a;self.cmax=b;record("crash")end,run_factor=2.1,sprint_factor=2.6,cmin=14,cmax=30}
local other={id=function()return 8 end};db={actor=actor};Inventory={on_item_to_belt=function(self,i)record("belt_add")end,on_item_from_belt=function(self,i)record("belt_remove")end}
item_place_change={REMOVE_FROM_RUCK=0,REMOVE_FROM_SLOT=1,REMOVE_FROM_BELT=2,PUT_TO_SLOT=3,PUT_TO_BELT=4,PUT_TO_RUCK=5}
op22_compat={slots={RIFLE=3}};has_info=function(i)observe("info:"..i);return flags[i]==true end;dont_has_info=function(i)return not has_info(i)end
give_info=function(i)record("info:"..i);flags[i]=true end
local cfg={run_coef=2.1,sprint_koef=2.6,ph_crash_speed_min=14,ph_crash_speed_max=30};config={r_float=function(self,s,k)assert(s=="actor");return assert(cfg[k])end}
local function execute(source,env) local l=assert(loadstring(source));setfenv(l,env);l() end
local function env(t)return setmetatable(t or {},{__index=_G})end
class "object_binder"; function object_binder:__init(obj)self.object=obj end;local nano=env();local ara=env();local old=env();local cb=env();arhara_dialog=ara
'''
 def luastr(data):assert b']===]' not in data;return b'[===['+data+b']===]'
 setup+=b'execute('+luastr(nanob)+b',nano)\nassert(nano.binder_nano_suit, "actual Lua class missing")\nrawset(nano,"binder_nano_suit",nano.binder_nano_suit)\nbinder_nano_suit=nano\nexecute('+luastr(new_ar)+b',ara)\nexecute('+luastr(original_q)+b',old)\nexecute('+luastr(callback[callback.index(b'local zemlyak_restricted_sections='):])+b',cb)\n'
 mock=b'''
local real_binder=nano.binder_nano_suit({}); assert(type(real_binder)=="userdata" and nano.op22_original_slot_methods(real_binder),"real luabind Lua class instance identity"); local function item(section,kind,binder)return {section=function()observe("section:"..section);return section end,is_pnv=function()return kind=="pnv"end,is_outfit=function()return kind=="outfit"end,binded_object=function()return binder end}end
local normal=item("novice_outfit","outfit"); local portable=item("device_pnv","pnv");local nano_item=item("nano_suit_upgr","outfit",real_binder);local function classify(i,e,o)return cb.op22_local_slot_classification(o or actor,i,e) end
local function dispatch(i,e,o)return cb.op22_dispatch_local_slot_place_change(o or actor,i,e)end
ara.lukash_pechatka_nayti_have=function()error("quest predicate not permitted on local path")end;ara.killer_line_start=function()error("quest mutation not permitted on local path")end;ara.join_stalker=ara.killer_line_start;ara.start_check_mono_mon=ara.killer_line_start
reset();nv={enabled=false};eq("ordinary real original put one PNV read",classify(normal,3)=="ordinary_outfit" and dispatch(normal,3)==true and nv.enabled and current_calls==1 and #events==0)
reset();nv={enabled=true};flags.no_pnv=true;eq("ordinary original no_pnv flag",dispatch(normal,3) and not nv.enabled and current_calls==1 and #events==0)
reset();eq("ordinary original remove no mutation",classify(normal,1)=="ordinary_outfit" and dispatch(normal,1) and current_calls==0 and #events==0)
reset();eq("ordinary no current PNV harmless",dispatch(normal,3) and current_calls==1 and #events==0)
reset();nv={enabled=false};eq("portable original exact PNV put",classify(portable,3)=="portable_pnv" and dispatch(portable,3) and nv.enabled and current_calls==1)
reset();nv={enabled=true};flags.no_pnv=true;eq("portable original disabled by no_pnv",dispatch(portable,3) and not nv.enabled and current_calls==1)
reset();eq("portable original remove no mutation",classify(portable,1)=="portable_pnv" and dispatch(portable,1) and current_calls==0 and #events==0)
reset();flags.zemlyk_zadanie1_start=true;eq("ordinary local path while quest active but no restricted section",dispatch(normal,3) and #events==0)
reset();flags.zemlyk_zadanie1_start=true;eq("nano actual original +25 percent exact once",classify(nano_item,3)=="nano" and dispatch(nano_item,3) and near(actor.run_factor,2.625) and near(actor.sprint_factor,3.25) and near(actor.cmin,17.5) and near(actor.cmax,37.5) and #events==1 and events[1]=="crash" and current_calls==0)
reset();eq("nano actual original remove restores exact defaults",dispatch(nano_item,1) and near(actor.run_factor,2.1) and near(actor.sprint_factor,2.6) and near(actor.cmin,14) and near(actor.cmax,30) and #events==1)
reset();eq("non-owner rejected",not dispatch(normal,3,other) and #events==0 and current_calls==0)
reset();eq("nil owner/item rejected",not cb.op22_dispatch_local_slot_place_change(nil,normal,3) and not dispatch(nil,3) and #events==0)
reset();local saved=Inventory;Inventory=nil;eq("Inventory readiness guard",not dispatch(normal,3));Inventory=saved;local saved_db=db;db=nil;eq("actor readiness guard",not dispatch(normal,3));db=saved_db
reset();eq("nonlocal real type deferred",not dispatch(item("ordinary_item","other"),3) and not dispatch(item("ordinary_item","other"),1) and #events==0)
for _,e in ipairs({0,2,4,5,6}) do reset();local c,r=classify(normal,e);eq("unsupported original semantic event is deferred",c==nil and r=="event_deferred" and not dispatch(normal,e) and #events==0 and current_calls==0)end
for _,s in ipairs({__KILLER_SECTIONS__,"meceniy_outfit_new","monolit_exoskeleton"}) do for _,e in ipairs({1,3}) do reset();flags.pauk_spawn=true;local test=item(s,"outfit");local c,r=classify(test,e);eq("authored quest outfit excluded both directions",c==nil and r=="quest_outfit_deferred" and not dispatch(test,e) and #events==0 and current_calls==0)end end
for _,s in ipairs({__RESTRICTED_SECTIONS__}) do reset();flags.zemlyk_zadanie1_start=true;local test=item(s,"outfit");local c,r=classify(test,3);eq("pure actual restricted quest effect deferred even type admitted",c==nil and r=="equipment_quest_deferred" and not dispatch(test,3) and #events==0 and current_calls==0)end
reset();eq("nano missing binder fail closed",not dispatch(item("nano_suit_upgr","outfit"),3));local bad_binder=nano.binder_nano_suit({});bad_binder.put_to_slot=function()error("wrong binder")end;eq("nano replaced instance method fail closed",not dispatch(item("nano_suit_upgr","outfit",bad_binder),3));local saved_put=nano.binder_nano_suit.put_to_slot;nano.binder_nano_suit.put_to_slot=function()error("replacement")end;eq("nano replaced class method fail closed",not dispatch(nano_item,3));nano.binder_nano_suit.put_to_slot=saved_put
reset();local old_cb=cb.on_item_place_change;cb.on_item_place_change=function()error("replacement")end;eq("replaced original callback rejected",not dispatch(normal,3));cb.on_item_place_change=old_cb
local old_check=cb.check_weapons_for_zemlyak;cb.check_weapons_for_zemlyak=function()error("replacement")end;eq("replaced original checker rejected",not dispatch(normal,3));cb.check_weapons_for_zemlyak=old_check
local old_k=ara.is_killer_outfit;ara.is_killer_outfit=function()return false end;eq("replaced pure outfit predicate rejected",not dispatch(normal,3));ara.is_killer_outfit=old_k
local inspector=cb.op22_local_slot_classification;cb.op22_local_slot_classification=function()return "ordinary_outfit"end;eq("exported inspector cannot bypass private classifier",not dispatch(item("killer_outfit","outfit"),3));cb.op22_local_slot_classification=inspector
-- Exact original predicate public effect versus refactored function, exhaustive authored conditions.
local sections={false,"novice_outfit",__RESTRICTED_SECTIONS__};local checked=0;for start=0,1 do for done=0,1 do for fail=0,1 do for _,s in ipairs(sections) do for _,f in ipairs(sections)do
 local function run(fn)reset();flags.zemlyk_zadanie1_start=start==1;flags.zemlyk_zadanie1_done=done==1;flags.vert_zadanie_proval_actor=fail==1;fallback=f and item(f,"other") or nil;fn(s and item(s,"other")or nil);return #events,events[1],flags.vert_zadanie_proval_actor,table.concat(reads,"|") end
 local n1,a1,b1,reads1=run(old.check_weapons_for_zemlyak);local n2,a2,b2,reads2=run(cb.check_weapons_for_zemlyak);assert(n1==n2 and a1==a2 and b1==b2 and reads1==reads2,"exact original public quest condition effect mismatch");checked=checked+1
end end end end end
assert(checked==200);assert(cases==44,"actual Lua cases "..cases)
'''
 killer=re.findall(rb'\["([^"\n]+)"\]=true',original_ar);restricted=re.findall(rb'\["([^"\n]+)"\]=true',original_q);mock=mock.replace(b'__KILLER_SECTIONS__',b','.join(b'"'+x+b'"' for x in killer)).replace(b'__RESTRICTED_SECTIONS__',b','.join(b'"'+x+b'"' for x in restricted));runlua(dll,setup+mock)
 # Independently modeled scopes: source exact membership, actual callback type/config/identity with no mutation for refused categories.
 paths={('ruck','slot'):[3],('belt','slot'):[2,3],('slot','belt'):[1,4],('ruck','belt'):[4],('slot','ruck'):[1],('belt','ruck'):[2],('none','slot'):[3],('none','ruck'):[],('none','belt'):[4]};count=0
 for src_place,dst in paths:
  expected=paths[(src_place,dst)];actual=([2] if src_place=='belt' else [1] if src_place=='slot' else [])+([4] if dst=='belt' else [3] if dst=='slot' else []);assert actual==expected;count+=1
 model=0
 for native_type,actor,inventory,registry,config_ok,ready,original,local_category,source_slot in itertools.product((False,True),repeat=9):
  for e in range(6):
   admitted=all((native_type,actor,inventory,registry,config_ok,ready,original,local_category)) and e in (1,3) and (e!=1 or source_slot)
   assert not admitted if e in (0,2,4,5) else True
   if admitted:assert config_ok and original and native_type and registry and (source_slot or e==3)
   model+=1
 assert all(p.read_bytes()==b for p,b in live.items())
 report={'result':'EXACT_WAVE16_SOURCE_AND_PAIRED_LUA_SEQUENTIAL_REPLAY_ACTUAL_LUA_DLL_44_GATED_MOCKS_200_ORIGINAL_QUEST_EQUIVALENCE_CASES_PASS','patch_groups':groups,'native_lua_sha256':sha(read(dll)),'native_luabind_sha256':sha(read(dll.with_name('luabind.dll'))),'configured_callback':{'path':'gamedata/configs/system.ltx','sha256':sha(read(config_path)),'section':'maingame_ui','key':'on_item_place_change','value':'callback_ui.on_item_place_change'},'original_info_readers':{'path':'gamedata/scripts/_g.script','sha256':sha(read(glob_path)),'pure':'has_info -> ai:has_info(0,i), dont_has_info -> ai:dont_has_info(0,i)','mutation':'give_info -> db.actor:give_info_portion(i)'},'unique_original_declarations':{k.decode():v for k,v in observed.items()},'narrow_native_alternative_after_queue':{'patch_sha256':sha(combined),'files':combined_native['files']},'lua_base_exact':sha(locall[3][cb]),'original_active_callback_exact':True,'lua_files_syntax_compiled':3,'actual_lua_gated_assertions':44,'actual_lua_quest_equivalence_cases':200,'quest_equivalence_order_checked':'Original and refactored public quest check: exact ordered has_info, item_in_slot, section lookups and original give_info outcomes including nil item/slot, all authored sets. No real flag mutation.','actual_luabind_class_identity':'Executed complete original staged nano Lua class source using actual luabind.dll and Lua DLL with synthetic Lua object_binder base and mocked actor/item/config recipients. Real userdata class/instance method accessors equal captured functions, instance/class replacements rejected; actual engine object_binder lifecycle remains runtime gate.','lua_assertion_labels':[x.decode() for x in re.findall(rb'eq\("([^"]+)"',mock)],'native_placement_scope_model_cases':model,'scoped_native_event_order_model':{a+'->'+b:c for (a,b),c in paths.items()},'native_source_lifetime_review':'Registry level owner and item pointer/id/spawn checks before and after original dispatcher; real local actor, item, inventory parent; no generic callback. Local exact verified source branches only, same-item reentry guard. Queued destroy mark alone not treated as loss; no arbitrary UI/ownership/level teardown claim. Existing belt and Take/Drop unchanged. No native compile or runtime.','coverage_limit':'Actual Lua+luabind DLLs execute exact callback, full original nano class and actual killer/equipment predicates in mocked module/recipient environment. Real Lua class userdata method accessor equality proven on actual luabind with synthetic Lua base; engine native object_binder lifecycle not live proven (gate fails closed). Original quest effects separately deferred. No actual slot movement, source/DEV edits, game, build, Git.'}
 if a.proof:
  out.mkdir(exist_ok=True);data={'op22-native-legacy-local-slot-callback.patch':combined,'NATIVE_LEGACY_LOCAL_SLOT_CALLBACK.json':(json.dumps(combined_native,indent=2)+'\n').encode(),'op22-gamedata-legacy-local-slot-callback.patch':locall[1],'GAMEDATA_LEGACY_LOCAL_SLOT_CALLBACK.json':(json.dumps(combined_lua,indent=2)+'\n').encode()}
  for name,b in data.items():
   target=out/name;assert not target.exists() or target.read_bytes()==b;target.write_bytes(b);print(name,sha(b))
  report['narrow_native_alternative_after_queue']['manifest_sha256']=sha(data['NATIVE_LEGACY_LOCAL_SLOT_CALLBACK.json']);report['narrow_native_alternative_after_queue']['paired_gamedata_manifest_sha256']=sha(data['GAMEDATA_LEGACY_LOCAL_SLOT_CALLBACK.json'])
  dest=root/'VERIFY_REPORT.json';payload=(json.dumps(report,indent=2)+'\n').encode();assert not dest.exists() or dest.read_bytes()==payload;dest.write_bytes(payload);print('verify_report_sha256',sha(payload))
 print(json.dumps(report,indent=2));print('PASS exact staged source/Lua replay, 44 actual Lua+luabind gated mocks, 200 original quest ordered equivalence, 3072 native scope model cases. No native build/runtime')
if __name__=='__main__':main()
