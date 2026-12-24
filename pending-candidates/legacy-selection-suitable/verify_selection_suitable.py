#!/usr/bin/env python3
"""Verify original PE owner-selection contract, exact native patch replay and actual Lua DLL nonweapon original callback mock; no native build/game/live writes."""
from pathlib import Path
import argparse,ctypes,hashlib,importlib.util,json,re,struct,xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
def load(n,p):
 s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--repo',type=Path,required=True);ap.add_argument('--game-root',type=Path,required=True);ap.add_argument('--original',type=Path,required=True);ap.add_argument('--proof',action='store_true');a=ap.parse_args();r=a.repo.resolve(strict=True);d=a.game_root.resolve(strict=True);o=a.original.resolve(strict=True)
 assert ROOT.is_relative_to(r/'pending-candidates')and d.name.lower().endswith(' dev')and not o.is_relative_to(d)and o.name=='OP-2.2'
 v=load('delta',r/'tools/verify_native_patch_chain.py');h=load('helper',r/'tests/timer_pending_isolated/timer_pending_runtime_fixture_v2.py')
 mf=ROOT/'NATIVE_LEGACY_SELECTION_SUITABLE.json';m=json.loads(mf.read_text(encoding='utf-8'));patch=(ROOT/'op22-native-legacy-selection-suitable.patch').read_bytes();assert sha(patch)==m['patch_sha256']
 chunks=re.split(rb'(?m)^--- a/',patch)[1:];assert len(chunks)==len(m['files'])==4
 old={};new={}
 for z,c in zip(m['files'],chunks):
  k=z['file'];assert c.startswith(k.encode()+b'\n')or c.startswith(k.encode()+b'\r\n')
  b=(r/'.local/ixray-source'/k).read_bytes();assert sha(b)==z['before_sha256'];n=v.apply_delta(b,c);assert sha(n)==z['after_sha256'];old[k]=b;new[k]=n
 base='src/xrGame/ui/';owner=new[base+'uiinventorywnd2.cpp'].replace(b'\r\n',b'\n')
 assert b'const bool op22_changed=m_pCurrentCellItem!=itm && Op22SelectionSuitabilityActive();' in owner
 assert owner.index(b'm_pCurrentCellItem\t\t\t\t= itm;')<owner.index(b'TryHidePropertiesBox();')<owner.index(b'if (!op22_changed)')<owner.index(b'set_highlight_item(itm);')<owner.index(b'callback(this, itm, processed);')
 assert owner.count(b'callback(this, itm, processed);')==1 and b'GetInventoryOwner()->cast_actor()'in owner and b'item->m_pInventory!=GetInventory()'in owner and b'game_object->H_Parent()!=actor'in owner and b'!itm->IsOwnerListValid()'in owner
 assert b'if (list)\n            list->clear_select_armament();'in owner and b'if (list)\n            for (u32 i=0; i<list->ItemsCount(); ++i)'in owner
 assert b'GetActorList(), GetBeltList(), m_pInvList[OUTFIT_SLOT]'in owner and b'OP22_LEGACY_SHOTGUN_SLOT'in owner and b'm_pQuickSlot'not in owner
 assert owner.count(b'if (!CurrentItem() && Op22SelectionSuitabilityActive())')==2
 reg=new[base+'UIActorMenu_script.cpp'].replace(b'\r\n',b'\n')
 assert b'class_<CUIInventoryWnd, CUIDialogWnd>("CUIInventoryWnd")'in reg and b'.def("SetSuitableBySection", &CUIInventoryWnd::SetSuitableBySection)'in reg and b'.def("SetSuitableBySection", &Op22SuitableSectionTable)'in reg and b'luabind::get_type(value)==LUA_TSTRING'in reg
 header=new[base+'UIInventoryWnd.h'];assert b'Unknown=-1, Inventory=0, Trade=1, CarBody=2'in header
 # Existing actual native exported cell -> inventory -> game object.
 existing=(r/'.local/ixray-source/src/xrGame/ScriptXMLInit.cpp').read_bytes();assert b'.def("GetInventoryItem", &ScriptInventory)'in existing
 assert b'.def("GetGameObject"'in (r/'.local/ixray-source/src/xrGame/inventory_item_script.cpp').read_bytes()
 # Current native reset notification precedes real destruction and virtual base invalidation
 inv=(r/'.local/ixray-source/src/xrGame/ui/UIInventoryInvalidation.cpp').read_bytes();assert b'list.m_f_content_reset(&list)'in inv
 bas=(r/'.local/ixray-source/src/xrGame/ui/UIActorMenuBase.cpp').read_bytes();assert b'm_pCurrentCellItem = nullptr;'in bas and b'InvalidateDerivedCellRefsForList(list);'in bas and b'InvalidateDerivedCellRefsForCell(cell);'in bas
 callback_file=d/'gamedata/scripts/callbacks/callback_ui.script';cb=callback_file.read_bytes();assert sha(cb)=='ac8a12e801966b5534a0c60b961410141295b55f6c7823c1a18870f92360aa8c'
 dll=d/'bin_ixray_wave15/lua51.dll';assert h.hashfile(dll)=='09fd13282c381f5b9afae3debb986474656d466006c80591e9da251f0ddcc47c';h.compile_only(cb,dll)
 # Exact original PE member pointers, registration names, enum immediates.
 pefile=o/'bin/xrGame.dll';b=pefile.read_bytes();assert b==(d/'bin/xrGame.dll').read_bytes()
 u16=lambda i:struct.unpack_from('<H',b,i)[0];u32=lambda i:struct.unpack_from('<I',b,i)[0];u64=lambda i:struct.unpack_from('<Q',b,i)[0]
 pe=u32(0x3c);n=u16(pe+6);opt=pe+24;baseaddr=u64(opt+24);off=opt+u16(pe+20);sections=[]
 for i in range(n):
  k=off+40*i;name=b[k:k+8].split(b'\0')[0].decode('ascii');vs,va,rs,rp=struct.unpack_from('<IIII',b,k+8);sections.append((name,va,max(vs,rs),rp))
 def pos(addr):
  for name,va,size,rp in sections:
   if va<=addr-baseaddr<va+size:return rp+addr-baseaddr-va
  raise ValueError(hex(addr))
 def lea(addr,expected):
  i=pos(addr);assert b[i:i+2]==b'\x48\x8d' and b[i+2]&0xc7==5
  actual=addr+7+struct.unpack_from('<i',b,i+3)[0];assert actual==expected;return actual
 def cstr(addr):return b[pos(addr):pos(addr)+80].split(b'\0')[0].decode('ascii')
 # Exact legacy owner offsets 0x98 for registered member pointer adjustment.
 for instr,target,stack in ((0x180b22154,0x1805eff40,0xfc0),(0x180b2216e,0x1805f0070,0xfd0)):
  lea(instr,target);i=pos(instr)+7
  assert b[i:i+4]==bytes.fromhex('48 89 84 24')and u32(i+4)==stack and b[i+8:i+12]==bytes.fromhex('c7 84 24')+bytes([((stack+8)&255)]) and u32(i+15)==0x98
 # Exact stack-to-stack member pointer copies to two setter registrations.
 for instr,src_stack,dst_stack in ((0x180b22e5b-4,0xfc0,0x1c90),(0x180b22e6c-4,0xfd0,0x1c80)):
  i=pos(instr);assert u32(i+4)==dst_stack
 for instr,target,name in ((0x180b253c3,0x180c49e40,'ClearAllSuitables'),(0x180b25456,0x180c49d48,'SetSuitableBySection'),(0x180b25498,0x180c49d48,'SetSuitableBySection')):
  lea(instr,target);assert cstr(target)==name
 lea(0x180b2538e,0x1805efe40)
 enums={}
 for a0,target,name,expected in ((0x180b2401b,0x180c4a190,'WT_UNKNOWN',-1),(0x180b24035,0x180c4a180,'WT_CARBODY',2),(0x180b2404f,0x180c4a170,'WT_TRADE',1),(0x180b24069,0x180c4a160,'WT_INVENTORY',0)):
  lea(a0,target);assert cstr(target)==name
  i=pos(a0)+7+8;assert b[i:i+3]==bytes.fromhex('c7 84 24');val=struct.unpack_from('<i',b,i+7)[0];assert val==expected;enums[name]=val
 # Read actual decompile blocks only, no copying original binary/source into repo.
 pseud=d/'bin_decompiled/modules/xrGame.dll/pseudocode.c';text=pseud.read_text(encoding='utf-8',errors='replace')
 def block(addr):
  q=text.index('/* FUNCTION FUN_'+addr);return text[q:text.index('/* FUNCTION ',q+12)]
 select=block('180aac0b0');init=block('180aa8580');clear=block('1805efe40');string=block('1805f0070');table=block('1805eff40');match=block('180b55c00');clearcell=block('180b55ac0');processed=block('18051e3a0')
 assert '*(longlong *)(param_1 + 0x2fc8) != param_2' in select and select.index('FUN_1805efe40(param_1 + 0x98)')<select.index('FUN_18051e3a0(local_68,*local_130)')<select.index('"on_cell_after_select"') and 'FUN_180aab5a0(param_1)'in select
 actual_lists=re.findall(r'FUN_180(?:b061b0|b054b0)\(local_5f8,"(dragdrop_\w+)",0,param_1\[0x2[ef][0-9a-f]\]\);',init)
 assert init.count('FUN_18002c1e0(param_1 + 0x14,')==12 and 'dragdrop_quick' in init and len(actual_lists)==12
 assert 'FUN_180b55ac0(local_10)'in clear and 'FUN_180b55c00(*local_78,param_2)'in string and 'FUN_1805f0070(param_1,*local_98)'in table and '+ 0x26c) = 1'in match and '+ 0x26c) = 0'in clearcell and 'FUN_180b53970(param_2,param_1[1])'in processed
 # Actual projected Wave15 _16 owner memberships: old source or exact resulting UI.
 xmlpath=d/'gamedata/configs/ui/inventory_new_16.xml';xml=xmlpath.read_bytes()
 if sha(xml)=='e070d64a2971b88698598b1c5f560d807daa0c30e509d812592d291eb62da402':
  p=(r/'patches/op22-gamedata-shotgun-slot14-ui.patch').read_bytes();assert sha(p)=='4031034b6c3dfea60e5ecacc5e08ddc9be02ec17c38e012420561ffe1d6ee186'
  xml=v.apply_delta(xml,re.split(rb'(?m)^--- a/',p)[1])
 assert sha(xml)=='d1ebaa9a2dbe9c2b9784cba768f78d1507fce76ba70c0b5c455a4d29aec09250'
 slots=[i+1 for i,z in enumerate(ET.fromstring(xml).find('inventory_slot_wnd').findall('slot'))if z.find('slot_dragdrop')is not None];assert slots==[1,2,3,5,7,9,12,13,14,15]
 # Execute actual unchanged original active selected callback, with only
 # simulated nonweapon test objects/owner for this standalone Lua proof.
 raw=cb.replace(b'\r\n',b'\n')
 sk=re.search(rb'(?ms)^local skat_sections=\{\n.*?^\}\n',raw).group(0);up=re.search(rb'(?ms)^local skat_upgrades=\{\n.*?^\}\n',raw).group(0)
 body=re.search(rb'(?ms)^function on_cell_after_select\(ownerWnd,selectedItem,processed\)\n.*?(?=^local convertMoveTypeToText)',raw).group(0)
 test=(ROOT/'mock_selection_nonweapon.lua').read_bytes()
 combined=b'local bombs={};local detonators={};local skip_sections={}\n'+sk+up+body+b'\n'+test
 lua=ctypes.CDLL(str(dll));lua.luaL_newstate.restype=ctypes.c_void_p;lua.luaL_openlibs.argtypes=[ctypes.c_void_p];lua.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];lua.luaL_loadbuffer.restype=ctypes.c_int;lua.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];lua.lua_pcall.restype=ctypes.c_int;lua.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];lua.lua_tolstring.restype=ctypes.c_char_p;lua.lua_close.argtypes=[ctypes.c_void_p]
 L=lua.luaL_newstate();assert L;lua.luaL_openlibs(L)
 try:
  assert lua.luaL_loadbuffer(L,combined,len(combined),b'@actual_selection_callback_mock')==0,lua.lua_tolstring(L,-1,None)
  assert lua.lua_pcall(L,0,0,0)==0,lua.lua_tolstring(L,-1,None)
 finally:lua.lua_close(L)
 checks=[s.decode('ascii')for s in re.findall(rb'check\("([^"]+)"',test)];assert len(checks)==8
 result={'result':'EXACT_NATIVE_SELECTION_OWNER_REPLAY_ORIGINAL_PE_CONTRACT_AND_ACTUAL_LUA_NONWEAPON_MOCK_PASS','native_patch_sha':m['patch_sha256'],'native_manifest_sha':h.hashfile(mf),'native_files':m['files'],'actual_original_pe_sha256':sha(b),'original_decompile_sha256':h.hashfile(pseud),'selection_source':'FUN_180aac0b0 changed real pointer, owner clear + native list OR then actual configured callback owner/cell/processed','owner_contract':{'registration':'Owner clear -> FUN_1805efe40; exact section -> FUN_1805f0070; table string values -> FUN_1805eff40; original member-pointer registration PE addresses verified with offset 0x98.','enum_values':enums,'original_owner_lists':actual_lists,'projected_wave15_16_slot_indices':slots,'projected_wave15_16_xml_sha256':sha(xml),'quick_reference_excluded':True,'missing_slot':'Native owner loops test nonnull before dereference; no GetSlotList fallback.'},'lifetime':'Current actual native list reset notifies owner before destruction; base invalidation clears selected pointer before derived callbacks. Candidate derived override clears actual owner suitability without callback if pointer removed. No retained cell pointer beyond native existing selection and no Lua object adoption; callback synchronous, real actual owner/cell. Original callback unchanged and only uses owner methods synchronously. Constructor no actor/current unchanged pointer; base destructor virtual resolution not derived.','actual_original_callback_ui_sha256':sha(cb),'actual_extracted_callback_sha256':sha(body),'native_lua_dll_sha256':h.hashfile(dll),'mock_sha256':sha(test),'mock_checks':checks,'limitations':'Native source exact replay + static type/lifetime review, original raw PE registration and decompile, actual Wave15 Lua DLL compile/mocked original nonweapon callback. Native C++ candidate not built or physical UI tested. Projected final _16 slot14 list not claimed actual runtime; absent slots skipped. No production deploy.'}
 if a.proof:(ROOT/'VERIFY_REPORT.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
 print(json.dumps(result,indent=2));print('PASS exact native replay + original PE selection contract + actual Lua DLL mock; no game/build/edit.')
if __name__=='__main__':main()


