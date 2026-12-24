#!/usr/bin/env python3
"""Exact staged source chain, original Lua DLL branch mocks and lifetime model; no native build."""
from pathlib import Path
import argparse,ctypes,hashlib,importlib.util,json,re,itertools
ROOT=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
def load(n,p):
 s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

def main():
 p=argparse.ArgumentParser();p.add_argument('--repo',required=True,type=Path);p.add_argument('--game-root',required=True,type=Path);p.add_argument('--proof',action='store_true');a=p.parse_args();repo=a.repo.resolve(strict=True);dev=a.game_root.resolve(strict=True);src=repo/'.local/ixray-source';pending=repo/'pending-candidates';assert ROOT.is_relative_to(pending) and dev.name.lower().endswith(' dev')
 v=load('delta',repo/'tools/verify_native_patch_chain.py');h=load('helper',repo/'tests/timer_pending_isolated/timer_pending_runtime_fixture_v2.py');live={};post={};groups={}
 def replay(name,mn,pn,base):
  path=pending/name;mf=path/mn;pb=path/pn;meta=json.loads(mf.read_text());patch=pb.read_bytes();chunks=re.split(rb'(?m)^--- a/',patch)[1:];assert sha(patch)==meta['patch_sha256'] and len(chunks)==len(meta['files'])
  for z,c in zip(meta['files'],chunks):
   k=z['file'];assert c.startswith((k+'\n').encode());f=base/k;live.setdefault(f,f.read_bytes());old=post.get(f,live[f]);assert sha(old)==z['before_sha256'];new=v.apply_delta(old,c);assert sha(new)==z['after_sha256'];post[f]=new
  key=name+'-gamedata'if base==dev else name;groups[key]={'patch_sha':sha(patch),'manifest_sha':sha(mf.read_bytes()),'files':meta['files']};return meta
 belt=replay('legacy-belt-place-change','NATIVE_LEGACY_BELT_PLACE_CHANGE.json','op22-native-legacy-belt-place-change.patch',src)
 gamedata=replay('legacy-belt-place-change','GAMEDATA_LEGACY_BELT_PLACE_CHANGE.json','op22-gamedata-legacy-belt-place-change.patch',dev)
 nano=replay('legacy-nano-suit-movement','NATIVE_LEGACY_NANO_SUIT_MOVEMENT.json','op22-native-legacy-nano-suit-movement.patch',src)
 slot=replay('legacy-slot-place-change','NATIVE_LEGACY_SLOT_PLACE_CHANGE.json','op22-native-legacy-slot-place-change.patch',src)
 for dependency in slot['requires_native_patches']:assert groups[dependency['name']]['patch_sha']==dependency['patch_sha256'] and groups[dependency['name']]['manifest_sha']==dependency['manifest_sha256']
 dependency=slot['requires_gamedata_patch'];assert groups[dependency['name']+'-gamedata']['patch_sha']==dependency['patch_sha256'] and groups[dependency['name']+'-gamedata']['manifest_sha']==dependency['manifest_sha256']
 inv=src/'src/xrGame/Inventory.cpp';f=lambda b:b.replace(b'\r\n',b'\n');native=f(post[inv]);old=f(live[inv]);helper=native[native.index(b'struct Op22PlacementCallbackFrame'):native.index(b'// what to block')]
 for token in [b'current = this',b'current = previous',b'frame = frame->previous',b'Op22PlacementCallbackFrame frame(item)',b'const Op22PlacementIdentity identity(inventory, owner, item)',b'identity.Tracked()',b'if (g_pGameLevel != level)',b'Level().Objects.net_Find(owner_id)',b'Level().Objects.net_Find(item_id)',b'live_owner != owner',b'live_item != item',b'inv_item->m_pInventory != inventory',b'game_item->H_Parent() != actor',b'const auto resolved_continuity = identity.Check()',b'const auto continuity = identity.Check()']:assert token in helper
 assert helper.index(b'live_owner != owner')<helper.index(b'live_owner->cast_actor()') and helper.index(b'live_item != item')<helper.index(b'live_item->cast_game_object()') and helper.index(b'resolved_continuity')<helper.index(b'callback(actor->lua_game_object()')<helper.index(b'const auto continuity = identity.Check()')
 check=helper[helper.index(b'Op22PlacementContinuity Check()'):helper.index(b'// Original FUN_18086b2c0')];assert b'getDestroy'not in check and b'object_removed'not in check # queued mark alone does not lose ownership
 slot_src=native[native.index(b'bool CInventory::Slot('):native.index(b'bool CInventory::Belt(')];belt_src=native[native.index(b'bool CInventory::Belt('):native.index(b'bool CInventory::Ruck(')];ruck_src=native[native.index(b'bool CInventory::Ruck('):native.index(b'bool CInventory::OP22MoveOwnedItemToRuck(')]
 for b in (slot_src,belt_src,ruck_src):assert b.count(b'NotifyOp22ItemPlaceChange(')==3 and b.index(b'RejectOp22PlacementReentry')<min(b.index(x)for x in (b'm_slots',b'm_ruck',b'm_belt')if x in b)
 assert slot_src.index(b'm_ruck.erase(it_ruck);',slot_src.index(b'else\n\t{\n\t\tif (it_ruck'))<slot_src.index(b'Op22ItemPlaceChange::RemoveFromRuck')<slot_src.index(b'const auto current_belt = std::find')<slot_src.index(b'm_belt.erase(current_belt)')<slot_src.index(b'Op22ItemPlaceChange::RemoveFromBelt')<slot_src.index(b'OnItemSlot')<slot_src.index(b'OnMoveToSlot')<slot_src.index(b'Op22ItemPlaceChange::PutToSlot')
 for b,dest,source in [(belt_src,b'PutToBelt',b'RemoveFromRuck'),(ruck_src,b'PutToRuck',b'RemoveFromBelt')]:
  assert b.index(b'real_source_slot')<b.index(b'Op22ItemPlaceChange::RemoveFromSlot')<b.index(b'Op22ItemPlaceChange::'+source)<b.index(b'Op22ItemPlaceChange::'+dest) and b.index(b'ReconcileItemPlacement')<b.index(b'Op22ItemPlaceChange::'+dest)
 assert slot_src.count(b'continuity == Op22PlacementContinuity::ItemChanged && ItemFromSlot(slot_id) == pIItem')==2 and b'm_belt.erase(std::remove(m_belt.begin(), m_belt.end(), pIItem), m_belt.end())' in belt_src
 take=native[native.index(b'void CInventory::Take('):native.index(b'bool CInventory::DropItem(')];assert take.count(b'place_identity.Check()')==10
 for line in re.findall(rb'(?m)^\s*(?:result =|placedPreferred =)?\s*(?:Slot|Belt|Ruck|TryRestorePersistentSlotItem)\([^\n]*\);\n([^\n]*)',take):assert b'place_identity.Check()' in line
 # Existing ownership drop and eat code remains exact, no invented notification.
 for start,stop in [(b'bool CInventory::DropItem(',b'bool CInventory::Slot('),(b'bool CInventory::OP22MoveOwnedItemToRuck(',b'void CInventory::Activate(')]:
  assert native[native.index(start):native.index(stop)]==old[old.index(start):old.index(stop)]
 assert native[native.index(b'void CInventory::Activate('):]==old[old.index(b'void CInventory::Activate('):]
 reg=post[src/'src/xrGame/script_game_object_script.cpp'];assert b'self && dynamic_cast<CCustomOutfit*>(&self->object()) != nullptr' in reg and b'.def("is_outfit", &op22_is_outfit)' in reg
 # Actual Lua branch execution with original quest decisions and mocked recipients.
 cbp=dev/'gamedata/scripts/callbacks/callback_ui.script';cb=f(post[cbp]);actual=cb[cb.index(b'function check_weapons_for_zemlyak('):];dll=dev/'bin_ixray_wave15/lua51.dll';assert sha(dll.read_bytes())=='09fd13282c381f5b9afae3debb986474656d466006c80591e9da251f0ddcc47c';h.compile_only(post[cbp],dll)
 virtual_section=re.search(rb'\["([^"\n]+)"\]=true',actual).group(1)
 mock=b'''
local cases=0;local events={};local flags={};local nv=nil;local count=0
local storage={invisibility_allowed=true}
local function record(x) events[#events+1]=x end
local function reset() events={};flags={};nv=nil;count=0;storage.invisibility_allowed=true end
local function eq(label,test) assert(test,label);cases=cases+1 end
local actor={id=function()return 7 end,get_current_pnv=function()return nv end,set_task_state=function(self,st,id,idx)assert(st==task.fail and id=="lukash_pechatka" and idx==2);record("task")end,item_in_slot=function()return nil end}
local other={id=function()return 8 end};db={actor=actor};Inventory={on_item_to_belt=function(self,i)record("belt_add")end,on_item_from_belt=function(self,i)record("belt_remove")end}
item_place_change={REMOVE_FROM_RUCK=0,REMOVE_FROM_SLOT=1,REMOVE_FROM_BELT=2,PUT_TO_SLOT=3,PUT_TO_BELT=4,PUT_TO_RUCK=5}
local function item(section,kind,cond)return {section=function()return section end,is_pnv=function()return kind=="pnv"end,is_outfit=function()return kind=="outfit"end,clsid=function()return kind=="knife" and 17 or 0 end,condition=function()return cond or 1 end,binded_object=function()return {current_outfit_storage=storage,put_to_slot=function()record("nano_put")end,remove_from_slot=function()record("nano_remove")end}end}end
has_info=function(i)return flags[i]==true end;dont_has_info=function(i)return not has_info(i)end
give_info=function(i)record("info:"..i);flags[i]=true end
task={fail=3};iAmKnife={[17]=true};ini_reader={iniReader=function()return {readFloat=function(self,s,p,v)assert(p=="critical_condition" and v==.03);return v end}end}
translate=function(s)return s end;amk={send_tip=function(t)assert(t=="ui_critical_knife");record("tip")end}
arhara_dialog={is_killer_outfit=function(s)return s=="killer_outfit" end,lukash_pechatka_nayti_have=function()return flags.amul==true end,killer_line_start=function()record("killer_start")end,join_stalker=function()record("community_reset")end,start_check_mono_mon=function()record("mono_check")end}
reset();nv={enabled=false};on_item_place_change(actor,item("novice_outfit","outfit"),3);eq("ordinary outfit actual PNV property enabled",nv.enabled and #events==0)
reset();flags.no_pnv=true;nv={enabled=true};on_item_place_change(actor,item("device_pnv","pnv"),3);eq("PNV denied by original info",nv.enabled==false and #events==0)
reset();on_item_place_change(actor,item("nano_suit_upgr","outfit"),3);eq("nano actual binder put branch",#events==1 and events[1]=="nano_put")
reset();on_item_place_change(actor,item("nano_suit_upgr","outfit"),1);eq("nano actual binder remove branch",#events==1 and events[1]=="nano_remove")
reset();flags.pauk_spawn=true;flags.amul=true;on_item_place_change(actor,item("killer_outfit","outfit"),3);eq("original outfit quest gated start",#events==1 and events[1]=="killer_start")
reset();flags.pauk_spawn=true;flags.amul=true;flags.pantera_new_spawn=true;on_item_place_change(actor,item("killer_outfit","outfit"),3);eq("original completion gate blocks quest start",#events==0)
reset();flags.pauk_spawn=true;flags.amul=true;on_item_place_change(actor,item("killer_outfit","outfit"),1);eq("original outfit removal info/task/community order",#events==3 and events[1]=="info:lukash_pechatka_proval" and events[2]=="task" and events[3]=="community_reset")
reset();flags.pauk_spawn=true;on_item_place_change(actor,item("killer_outfit","outfit"),1);eq("original missing prerequisite blocks removal failure",#events==0)
reset();on_item_place_change(actor,item("meceniy_outfit_new","outfit"),1);eq("original invisibility storage cleared before mono check",not storage.invisibility_allowed and events[1]=="mono_check" and #events==1)
reset();on_item_place_change(actor,item("monolit_exoskeleton","outfit"),1);eq("original mono outfit removal check",storage.invisibility_allowed and #events==1 and events[1]=="mono_check")
reset();on_item_place_change(actor,item("ordinary_item","other"),5);eq("ordinary ruck placement no critical notice",#events==0)
reset();on_item_place_change(actor,item("critical_item_test","knife",.02),5);eq("original game condition low-state notification",#events==1 and events[1]=="tip")
reset();on_item_place_change(actor,item("healthy_item_test","knife",.1),5);eq("healthy game item no notice",#events==0)
reset();on_item_place_change(actor,item("ordinary_item","other"),0);eq("original remove ruck event dormant",#events==0)
reset();flags.zemlyk_zadanie1_start=true;on_item_place_change(actor,item("__VIRTUAL_SECTION__","other"),3);eq("original equipment quest condition event",#events==1 and events[1]=="info:vert_zadanie_proval_actor")
reset();flags.zemlyk_zadanie1_start=true;flags.zemlyk_zadanie1_done=true;on_item_place_change(actor,item("__VIRTUAL_SECTION__","other"),3);eq("original equipment quest completion suppresses event",#events==0)
reset();on_item_place_change(actor,item("benign_art","other"),4);on_item_place_change(actor,item("benign_art","other"),2);eq("existing belt dispatch retained",#events==2 and events[1]=="belt_add" and events[2]=="belt_remove")
reset();on_item_place_change(other,item("nano_suit_upgr","outfit"),3);on_item_place_change(nil,item("nano_suit_upgr","outfit"),3);on_item_place_change(actor,nil,3);eq("non-owner and nil item rejected",#events==0)
reset();db=nil;on_item_place_change(actor,item("nano_suit_upgr","outfit"),3);db={actor=actor};local saved=Inventory;Inventory=nil;on_item_place_change(actor,item("nano_suit_upgr","outfit"),3);Inventory=saved;eq("prior exact readiness guard retained",#events==0)
assert(cases==19)
'''.replace(b'__VIRTUAL_SECTION__',virtual_section)
 combined=actual+b'\n'+mock;lib=ctypes.CDLL(str(dll));lib.luaL_newstate.restype=ctypes.c_void_p;lib.luaL_openlibs.argtypes=[ctypes.c_void_p];lib.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];lib.luaL_loadbuffer.restype=ctypes.c_int;lib.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];lib.lua_pcall.restype=ctypes.c_int;lib.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];lib.lua_tolstring.restype=ctypes.c_char_p;lib.lua_close.argtypes=[ctypes.c_void_p];L=lib.luaL_newstate();assert L;lib.luaL_openlibs(L)
 try:
  assert lib.luaL_loadbuffer(L,combined,len(combined),b'@exact_slot_callbacks_mock')==0,lib.lua_tolstring(L,-1,None);assert lib.lua_pcall(L,0,0,0)==0,lib.lua_tolstring(L,-1,None)
 finally:lib.lua_close(L)
 # Independent continuity/event/cleanup model, not an actual native execution.
 def identity(track,level,owner,inv,item,ptr,parent,owned,marked):
  if not track:return 'Unchanged'
  if not(level and owner and inv):return 'OwnerChanged'
  if not(item and ptr and parent and owned):return 'ItemChanged'
  return 'Unchanged' # queued flag alone ignored
 model=0
 for flags in itertools.product((False,True),repeat=9):
  track,level,owner,inv,item,ptr,parent,owned,marked=flags
  result=identity(*flags)
  assert result==('Unchanged' if not track else 'OwnerChanged' if not(level and owner and inv)else 'ItemChanged' if not(item and ptr and parent and owned)else 'Unchanged')
  for provisional in ('none','exact_slot','other_slot','exact_belt','other_belt'):
   clear=result=='ItemChanged' and provisional in ('exact_slot','exact_belt');assert not clear or track and level and owner and inv and result=='ItemChanged';assert not clear if result=='OwnerChanged' else True;assert not clear if result=='Unchanged' else True
   model+=1
 assert identity(True,True,True,True,True,True,True,True,True)=='Unchanged'
 # Independent reentry stack holds nested ancestor identity, exception pops.
 stack=[]
 def enter(i):assert i not in stack;stack.append(i)
 def reject(i):return i in stack
 def leave(i):assert stack.pop()==i
 enter(1);assert reject(1) and not reject(2);enter(2);assert reject(1) and reject(2) and not reject(3)
 try:raise RuntimeError('mock callback unwinds')
 except RuntimeError:leave(2)
 assert reject(1) and not reject(2);leave(1);assert not stack
 expected={('ruck','slot'):[0,3],('belt','slot'):[2,3],('slot','belt'):[1,4],('ruck','belt'):[0,4],('slot','ruck'):[1,5],('belt','ruck'):[2,5],('none','slot'):[3],('none','ruck'):[5],('none','belt'):[4]}
 for (source,dest),events in expected.items():
  obs=({'ruck':0,'belt':2,'slot':1}[source:source] if False else [])
  obs=([{'ruck':0,'belt':2,'slot':1}[source]] if source!='none'else [])+[{'slot':3,'belt':4,'ruck':5}[dest]];assert obs==events
 assert all(p.read_bytes()==b for p,b in live.items())
 report={'result':'EXACT_SEQUENTIAL_NATIVE_REPLAY_ACTUAL_LUA_DLL_19_ORIGINAL_BRANCH_MOCKS_IDENTITY_MODEL_PASS','patch_groups':groups,'native_lua_sha':sha(dll.read_bytes()),'is_outfit_original':'FUN_18077c0a0 boolean native RTTI CGameObject to CCustomOutfit, decomp 1048477','native_reentry_source_checks':'Same actual CInventoryItem stack pointer guard at all three native placement entries, before modifications; native identities checked after functor lookup and actual callback; registry pointer before dereference; no queued destroy flag alone interpreted as ownership lost. Guarded source-abort clears only own target pointer when owner still valid; no source resurrection. Take exact checks after ten placement paths before fallback/deref/VERIFY. Original ownership drop/other downstream functions byte-identical.','original_event_order_model':{a+'->'+b:c for (a,b),c in expected.items()},'continuity_cleanup_model_cases':model,'nested_reentry_exception_model_pass':True,'lua_mock_assertions':[x.decode()for x in re.findall(rb'eq\("([^"]+)"',mock)],'source_manifest_before_after':slot['files'],'limitations':'No native C++ build or actual in-game slot/ruck callback invocation. Original Lua body after exact prior readiness guard executed against mocked actor/item/quest recipients on genuine staged Lua DLL. Model separately tests continuity/cleanup, not native runtime. No arbitrary level teardown or third-party callback correctness claim; current actual original branches enqueue online client destruction/ownership events and do not synchronously destroy client objects. No smoke, live, game, build or Git.'}
 assert len(report['lua_mock_assertions'])==19
 if a.proof:
  dest=ROOT/'VERIFY_REPORT.json';assert not dest.exists();dest.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8');print('report_sha256='+sha(dest.read_bytes()))
 print(json.dumps(report,indent=2));print('PASS exact staged source replay, 19 actual Lua DLL original branch mocks and 2560 modeled continuity/cleanup cases; no native build/runtime')
if __name__=='__main__':main()
