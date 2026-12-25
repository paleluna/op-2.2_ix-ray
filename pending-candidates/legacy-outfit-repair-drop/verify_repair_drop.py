#!/usr/bin/env python3
"""Replay exact native/Lua repair drop patch and execute extracted original outfit routine with actual Lua DLL mocks. No game/full engine build/live writes."""
from pathlib import Path
import argparse,ctypes,hashlib,importlib.util,json,re
ROOT=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
def load(n,p):
 s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--repo',type=Path,required=True);ap.add_argument('--game-root',type=Path,required=True);ap.add_argument('--proof',action='store_true');a=ap.parse_args();r=a.repo.resolve(strict=True);d=a.game_root.resolve(strict=True)
 assert ROOT.is_relative_to(r/'pending-candidates') and d.name.lower().endswith(' dev')
 v=load('delta',r/'tools/verify_native_patch_chain.py')
 h=load('helper',r/'tests/timer_pending_isolated/timer_pending_runtime_fixture_v2.py')
 def replay(name,file,root):
  m=json.loads((ROOT/name).read_text(encoding='utf-8'));meta=m['files'][0];p=(ROOT/file).read_bytes();old=(root/meta['file']).read_bytes()
  assert sha(p)==m['patch_sha256'] and sha(old)==meta['before_sha256'];new=v.apply_delta(old,re.split(rb'(?m)^--- a/',p)[1]);assert sha(new)==meta['after_sha256'];return old,new,m
 nb,na,nm=replay('NATIVE_LEGACY_OUTFIT_REPAIR_DROP.json','op22-native-legacy-outfit-repair-drop.patch',r/'.local/ixray-source')
 sb,sa,sm=replay('GAMEDATA_LEGACY_OUTFIT_REPAIR_DROP.json','op22-gamedata-legacy-outfit-repair-drop.patch',d)
 assert sm['requires_native_patch_sha256']==nm['patch_sha256'] and sa.startswith(sb)
 native=(ROOT/'native_branch.cpp.txt').read_bytes().replace(b'\r\n',b'\n').strip()
 source=na.replace(b'\r\n',b'\n')
 assert source.count(native)==1 and source.index(native)>source.index(b'if ( !AllowItemDrops(t_old, t_new) )') and source.index(native)<source.index(b'if (old_owner == new_owner)')
 assert native.count(b'return true;')==1 and b'GetItemAtPos(GetUICursor().GetCursorPosition())' in native and b'GetItemIdx' not in native and b'm_currMenuMode == mmInventory' in native and b'dynamic_cast<CUIInventoryWnd*>(this)' in native and b'kit_object->H_Parent() == actor && outfit->H_Parent() == actor' in native and b'op22_repair_outfit_drop' in native
 # Exact current delegate contract: true ends drag before default movement.
 drag=(r/'.local/ixray-source/src/xrGame/ui/UIDragDropListEx.cpp').read_bytes().replace(b'\r\n',b'\n')
 s=drag[drag.index(b'void CUIDragDropListEx::OnItemDrop('):drag.index(b'void CUIDragDropListEx::OnItemDBClick(')]
 assert re.search(rb'if \(m_f_item_drop && m_f_item_drop\(itm\)\)\s*\{\s*DestroyDragItem\(\);\s*return;\s*\}',s) and s.index(b'DestroyDragItem();')<s.index(b'old_owner->RemoveItem(itm')
 # Verify exact original actual callback dispatch and native Lua syntax.
 cb=(d/'gamedata/scripts/callbacks/callback_ui.script').read_bytes()
 assert b'repair_check.repair_repkit(dragged_item, focused_item)' in cb and b'ownerWnd:GetUIWindowType() == ui_windows_types.WT_INVENTORY' in cb
 dll=d/'bin_ixray_wave14/lua51.dll';h.compile_only(sa,dll)
 raw=sb.replace(b'\r\n',b'\n')
 # Execute exact original nonweapon outfit closure + exact original get()/repair_repkit() in actual DLL.
 params=[]
 for k in (b'rep_cond_armor',b'rep_percent',b'cond_ok'):
  m=re.search(rb'(?m)^local '+k+rb'\s*=\s*([^\r\n\t]+)',raw);assert m
  # preserve original value; strip only trailing comment.
  params.append(b'local '+k+b'='+m.group(1).split(b'--')[0].strip()+b'\n')
 block=raw[raw.index(b'\t["repair_item_outfit"] = {'):raw.index(b'\t["repair_item_xo"]= {')]
 get=re.search(rb'(?ms)^function get\(value\)\n.*?^end\n',raw).group(0)
 original=re.search(rb'(?ms)^function repair_repkit\(repkit, repobj\)\n.*?^end\n',raw).group(0)
 appended=sa[len(sb):].replace(b'\r\n',b'\n')
 test=(ROOT/'mock_outfit_repair.lua').read_bytes()
 combined=b''.join(params)+b'local repkits={\n'+block+b'}\n'+get+original+appended+b'\n'+test
 lua=ctypes.CDLL(str(dll));lua.luaL_newstate.restype=ctypes.c_void_p;lua.luaL_openlibs.argtypes=[ctypes.c_void_p];lua.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];lua.luaL_loadbuffer.restype=ctypes.c_int;lua.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];lua.lua_pcall.restype=ctypes.c_int;lua.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];lua.lua_tolstring.restype=ctypes.c_char_p;lua.lua_close.argtypes=[ctypes.c_void_p]
 L=lua.luaL_newstate();assert L;lua.luaL_openlibs(L)
 try:
  assert lua.luaL_loadbuffer(L,combined,len(combined),b'@exact_outfit_repair_mock')==0,lua.lua_tolstring(L,-1,None)
  assert lua.lua_pcall(L,0,0,0)==0,lua.lua_tolstring(L,-1,None)
 finally:lua.lua_close(L)
 checks=[x.decode('ascii') for x in re.findall(rb'check\("([^"]+)"',test)];assert len(checks)==15
 report={'result':'EXACT_NATIVE_PATCH_REPLAY_AND_ACTUAL_LUA_DLL_OUTFIT_ROUTINE_MOCK_PASS','native_patch_sha':nm['patch_sha256'],'gamedata_patch_sha':sm['patch_sha256'],'native_before':nm['files'][0]['before_sha256'],'native_after':nm['files'][0]['after_sha256'],'gamedata_before':sm['files'][0]['before_sha256'],'gamedata_after':sm['files'][0]['after_sha256'],'original_callback_ui_sha':sha(cb),'native_lua_dll_sha':sha(dll.read_bytes()),'extracted_original_outfit_block_sha':sha(block),'extracted_original_repair_repkit_sha':sha(original),'extracted_original_get_sha':sha(get),'mock_sha':sha(test),'native_delegate_contract':'True consumes and destroys drag marker without generic RemoveItem/SetItem; exact branch precedes current generic transfer, uses actual hovered cell, actual actor native inventory and parent, only legacy singleplayer mmInventory. No global OnItemDropped adaptation.','mock_assertions':checks,'limitations':'Actual native Lua DLL full candidate syntax and executed exact extracted original nonweapon outfit logic with mocks, not a physical game or full native C++ build. No live changes. Native type and exact replay reviewed; actual native build/physical drop/visual/ownership testing pending.'}
 if a.proof:(ROOT/'VERIFY_REPORT.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
 print(json.dumps(report,indent=2));print('PASS exact native replay and actual native Lua DLL mock; no game/build/live writes')
if __name__=='__main__':main()

