#!/usr/bin/env python3
"""Exact staged patch replay and actual native Lua DLL mocks, no game/build/live writes."""
from pathlib import Path
import argparse,ctypes,hashlib,importlib.util,json,re
ROOT=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
def load(n,p):
 s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

def main():
 p=argparse.ArgumentParser();p.add_argument('--repo',required=True,type=Path);p.add_argument('--game-root',required=True,type=Path);p.add_argument('--proof',action='store_true');a=p.parse_args();repo=a.repo.resolve(strict=True);dev=a.game_root.resolve(strict=True);assert ROOT.is_relative_to(repo/'pending-candidates') and dev.name.lower().endswith(' dev')
 v=load('delta',repo/'tools/verify_native_patch_chain.py');h=load('helpers',repo/'tests/timer_pending_isolated/timer_pending_runtime_fixture_v2.py')
 changed={}
 def replay(mn,pn,base):
  m=json.loads((ROOT/mn).read_text());patch=(ROOT/pn).read_bytes();chunks=re.split(rb'(?m)^--- a/',patch)[1:];assert sha(patch)==m['patch_sha256'] and len(chunks)==len(m['files'])
  for meta,chunk in zip(m['files'],chunks):
   path=meta['file'];assert chunk.startswith((path+'\n').encode());before=(base/path).read_bytes();assert sha(before)==meta['before_sha256'];after=v.apply_delta(before,chunk);assert sha(after)==meta['after_sha256'];changed[path]=(before,after)
  return m
 n=replay('NATIVE_LEGACY_BELT_PLACE_CHANGE.json','op22-native-legacy-belt-place-change.patch',repo/'.local/ixray-source');lm=replay('GAMEDATA_LEGACY_BELT_PLACE_CHANGE.json','op22-gamedata-legacy-belt-place-change.patch',dev);assert lm['requires_native_patch_sha256']==n['patch_sha256']
 source=changed['src/xrGame/Inventory.cpp'][1].replace(b'\r\n',b'\n');helper=source[source.index(b'static void NotifyOp22BeltPlaceChange'):source.index(b'// what to block')]
 for token in [b'IsGameTypeSingle()',b'item->m_pInventory != inventory',b'&actor->inventory() != inventory',b'!actor->Local()',b'!game_item->Local()',b'game_item->H_Parent() != actor',b'"maingame_ui", "on_item_place_change"',b'luabind::functor<void>',b'callback(actor->lua_game_object(), game_item->lua_game_object(), int(change))']:assert token in helper
 slot=source[source.index(b'bool CInventory::Slot('):source.index(b'bool CInventory::Belt(')];belt=source[source.index(b'bool CInventory::Belt('):source.index(b'bool CInventory::Ruck(')];ruck=source[source.index(b'bool CInventory::Ruck('):source.index(b'bool CInventory::OP22MoveOwnedItemToRuck(')]
 assert slot.count(b'NotifyOp22BeltPlaceChange(')==1 and re.search(rb'm_belt\.erase\(it_belt\);\s*NotifyOp22BeltPlaceChange\(.*?Op22ItemPlaceChange::RemoveFromBelt\);',slot) and slot.index(b'NotifyOp22BeltPlaceChange(')<slot.index(b'm_pOwner->OnItemSlot(')
 assert ruck.count(b'NotifyOp22BeltPlaceChange(')==1 and re.search(rb'm_belt\.erase\(it\);\s*NotifyOp22BeltPlaceChange\(.*?Op22ItemPlaceChange::RemoveFromBelt\);',ruck) and ruck.index(b'NotifyOp22BeltPlaceChange(')<ruck.index(b'm_pOwner->OnItemRuck(')
 assert belt.count(b'NotifyOp22BeltPlaceChange(')==1 and belt.index(b'already_in_belt')<belt.index(b'm_belt.insert')<belt.index(b'OnMoveToBelt')<belt.index(b'processing_activate()')<belt.index(b'ReconcileItemPlacement')<belt.index(b'if (!already_in_belt')<belt.index(b'NotifyOp22BeltPlaceChange(')
 assert source.count(b'NotifyOp22BeltPlaceChange(')==4 and b'CurrPlace() == eItemPlaceBelt' in belt and b'std::find(m_belt.begin(), m_belt.end(), pIItem) != m_belt.end()' in belt and (b'Op22ItemPlaceChange::PutToSlot' not in source and b'Op22ItemPlaceChange::RemoveFromSlot' not in source and b'Op22ItemPlaceChange::PutToRuck' not in source)
 enum=changed['src/xrServerEntities/inventory_space.h'][1];reg=changed['src/xrGame/InventoryOwner_script.cpp'][1];names=['RemoveFromRuck','RemoveFromSlot','RemoveFromBelt','PutToSlot','PutToBelt','PutToRuck'];oldnames=['REMOVE_FROM_RUCK','REMOVE_FROM_SLOT','REMOVE_FROM_BELT','PUT_TO_SLOT','PUT_TO_BELT','PUT_TO_RUCK'];assert b'class_<op22_item_place_change_tag>("item_place_change")' in reg
 for i,(name,oldname) in enumerate(zip(names,oldnames)):
  assert (name+' = '+str(i)).encode() in enum and ('luabind::value("'+oldname+'", int(Op22ItemPlaceChange::'+name+'))').encode() in reg
 # Actual Lua package syntax and exact unmodified belt behavior with only lifecycle guard.
 cb_before,cb_after=changed['gamedata/scripts/callbacks/callback_ui.script'];f=lambda b:b.replace(b'\r\n',b'\n');cb=f(cb_after);oldcb=f(cb_before)
 method=b'function on_item_place_change(owner,item,moveType)';idx=cb.index(method);actual=cb[idx:];orig=oldcb[oldcb.index(method):];assert actual.replace(b'    -- Native inventory attachment during load can precede script readiness.\n\tif not owner or not item or not db or not db.actor or not _G.Inventory then\n',b'\tif not owner then\n',1)==orig
 invp=dev/'gamedata/scripts/inventory.script';inventory=f(invp.read_bytes());to=re.search(rb'(?ms)^function CInventory:on_item_to_belt\(item\)\n.*?^end\n',inventory).group(0);frm=re.search(rb'(?ms)^function CInventory:on_item_from_belt\(item\)\n.*?^end\n',inventory).group(0)
 dll=dev/'bin_ixray_wave15/lua51.dll';assert sha(dll.read_bytes())=='09fd13282c381f5b9afae3debb986474656d466006c80591e9da251f0ddcc47c';h.compile_only(cb_after,dll)
 mock=b'''
local cases=0
local function mock_item(s,is_art) return {section=function()return s end,is_artefact=function()return is_art end} end
local actor={id=function()return 7 end}
local other={id=function()return 8 end}
local calls=0
local art=mock_item("af_gnilec",true)
local special=mock_item("af_idol_monolita",true)
local plain=mock_item("bread",false)
item_place_change={REMOVE_FROM_RUCK=0,REMOVE_FROM_SLOT=1,REMOVE_FROM_BELT=2,PUT_TO_SLOT=3,PUT_TO_BELT=4,PUT_TO_RUCK=5}
level={set_weather=function(s,b) assert(s=="default" and b==true);calls=calls+1 end}
local function check(label,test) assert(test,label);cases=cases+1 end
local function reset() Inventory.need_update=false;calls=0 end
Inventory=setmetatable({},{__index=CInventory});db={actor=actor}
reset();on_item_place_change(actor,art,4);check("real benign artefact belt add updates",Inventory.need_update and calls==0)
reset();on_item_place_change(actor,art,2);check("real benign artefact belt removal updates",Inventory.need_update and calls==0)
reset();on_item_place_change(actor,plain,4);check("ordinary item add no art update",not Inventory.need_update and calls==0)
reset();on_item_place_change(actor,plain,2);check("ordinary item removal no art update",not Inventory.need_update and calls==0)
reset();on_item_place_change(actor,special,4);check("original special art weather authored",Inventory.need_update and calls==1)
reset();on_item_place_change(actor,special,2);check("special removal no weather override",Inventory.need_update and calls==0)
reset();on_item_place_change(other,art,4);on_item_place_change(other,art,2);check("other actual owner rejected",not Inventory.need_update and calls==0)
reset();on_item_place_change(nil,art,4);on_item_place_change(actor,nil,4);check("nil owner/item safe",not Inventory.need_update and calls==0)
reset();db=nil;on_item_place_change(actor,art,4);check("db absent initialization safe",not Inventory.need_update and calls==0)
db={};on_item_place_change(actor,art,4);check("actor absent initialization safe",not Inventory.need_update and calls==0)
db.actor=actor;local saved=Inventory;Inventory=nil;on_item_place_change(actor,art,4);Inventory=saved;check("inventory absent initialization safe",not Inventory.need_update and calls==0)
assert(cases==11)
'''
 combined=b'CInventory={}\n'+to+frm+actual+b'\n'+mock
 lib=ctypes.CDLL(str(dll));lib.luaL_newstate.restype=ctypes.c_void_p;lib.luaL_openlibs.argtypes=[ctypes.c_void_p];lib.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];lib.luaL_loadbuffer.restype=ctypes.c_int;lib.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];lib.lua_pcall.restype=ctypes.c_int;lib.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];lib.lua_tolstring.restype=ctypes.c_char_p;lib.lua_close.argtypes=[ctypes.c_void_p]
 L=lib.luaL_newstate();assert L;lib.luaL_openlibs(L)
 try:
  assert lib.luaL_loadbuffer(L,combined,len(combined),b'@exact_belt_place_change_mock')==0,lib.lua_tolstring(L,-1,None);assert lib.lua_pcall(L,0,0,0)==0,lib.lua_tolstring(L,-1,None)
 finally:lib.lua_close(L)
 deps=(dev/'gamedata/scripts/op22_compat.script').read_bytes();bind=(dev/'gamedata/scripts/binders/bind_actor.script').read_bytes();syscfg=(dev/'gamedata/configs/system.ltx').read_bytes()
 assert b'function bind_inventory_events(binder)' in deps and b'callback.on_item_take,binder.on_item_take,binder' in deps and b'callback.on_item_drop,binder.on_item_drop,binder' in deps and b'callback.item_to_belt' not in deps and b'callback.item_to_belt' not in bind
 assert re.search(rb'(?m)^on_item_place_change\s*=\s*callback_ui\.on_item_place_change\r?$',syscfg)
 for file,(before,after) in changed.items():assert ((dev if file.startswith('gamedata/')else repo/'.local/ixray-source')/file).read_bytes()==before
 labels=[m.decode()for m in re.findall(rb'check\("([^"]+)"',mock)];assert len(labels)==11
 report={'result':'EXACT_STAGED_PATCH_REPLAY_ACTUAL_LUA_DLL_BELT_BRANCH_MOCK_PASS','native_patch_sha':n['patch_sha256'],'gamedata_patch_sha':lm['patch_sha256'],'native_manifest_sha':sha((ROOT/'NATIVE_LEGACY_BELT_PLACE_CHANGE.json').read_bytes()),'gamedata_manifest_sha':sha((ROOT/'GAMEDATA_LEGACY_BELT_PLACE_CHANGE.json').read_bytes()),'native_lua_dll_sha':sha(dll.read_bytes()),'native_files':n['files'],'gamedata_files':lm['files'],'original_inventory_script_sha':sha(invp.read_bytes()),'original_callback_ui_sha':sha(cb_before),'active_op22_compat_sha':sha(deps),'active_bind_actor_sha':sha(bind),'active_system_sha':sha(syscfg),'extracted_original_put_belt_sha':sha(to),'extracted_original_remove_belt_sha':sha(frm),'mock_assertions':labels,'source_proof':'Only actual single-player real actor-owned item and true belt vector membership change; Slot/Ruck immediate after real erasure before stock destination callback, Belt after real native current placement and processing/reconciliation. No duplicate strict re-placement. Original configurable functor called with actual owner/item and exact enum 2/4. No Slot/Ruck notification path, no new ownership callback or script signal override. Lua guard only original actor/inventory readiness.','limitations':'Actual native Lua DLL full candidate syntax and exact original extracted Lua behavior executed with mocked item/actor/level; not a native C++ build or actual in-game belt notification. Original slot callback deferred until real nano-suit dependencies and quest state proven. No live/game/build/Git changes.'}
 if a.proof:
  dest=ROOT/'VERIFY_REPORT.json';assert not dest.exists();dest.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8');print('report_sha256='+sha(dest.read_bytes()))
 print(json.dumps(report,indent=2));print('PASS exact staged byte replay and actual Lua DLL 11 mock checks; native build/runtime pending')
if __name__=='__main__':main()
