#!/usr/bin/env python3
"""Stage actual legacy owner suitable API + exact configured selection callback; no source writes."""
from pathlib import Path
import argparse,hashlib,json,difflib,re,subprocess,sys
p=argparse.ArgumentParser();p.add_argument('--repo',required=True,type=Path);p.add_argument('--out',required=True,type=Path);a=p.parse_args()
repo=a.repo.resolve(strict=True);src=repo/'.local/ixray-source';out=a.out.resolve()
assert out.is_relative_to(repo/'pending-candidates')and not out.is_relative_to(src.resolve())
sys.path.insert(0,str(repo/'tools'));from verify_native_patch_chain import apply_delta,BASE
sha=lambda b:hashlib.sha256(b).hexdigest()
assert subprocess.check_output(['git','-C',str(src),'rev-parse','HEAD']).decode().strip()==BASE
base='src/xrGame/ui/'
files={
 base+'UIInventoryWnd.h':'abd191a83bf19bca8b00bdacfd60ffa67fcac84e2a0f6f5204ae4bf4727bf4ab',
 base+'uiinventorywnd2.cpp':'de171ee4dc7cd0c24e3cef30333528f70f6d42f5c6f20e03b8c1571df36d9612',
 base+'UIActorMenu_script.cpp':'08a1f39633576f1ddd82759730792e216687a5bab084f12ff16815312462077b',
 base+'UIActorMenuBase_callbacks.cpp':'15805f9397ffe3137914a1d3ed6a2e64461d7f9c4e845a1b8c166449b9fdcf69'}
before={k:(src/k).read_bytes()for k in files};assert all(sha(before[k])==v for k,v in files.items())
def replace(b,old,new):
 nl=b'\r\n'if b'\r\n'in b else b'\n';old=old.replace(b'\r\n',b'\n').replace(b'\n',nl);new=new.replace(b'\r\n',b'\n').replace(b'\n',nl)
 assert b.count(old)==1,old
 return b.replace(old,new,1)
k=base+'UIInventoryWnd.h';b=before[k]
b=replace(b,b'class CUIInventoryWnd: public CUIActorMenuBase\n',b'// Original OP ui_windows_types registration (verified PE enum constants).\nenum class EOp22UIWindowType : int { Unknown=-1, Inventory=0, Trade=1, CarBody=2 };\n\nclass CUIInventoryWnd: public CUIActorMenuBase\n')
b=replace(b,b'\tvirtual void\t\t\t\tUpdateActor\t\t\t\t\t();\nprotected:',b'\tvirtual void\t\t\t\tUpdateActor\t\t\t\t\t();\n\n    int GetUIWindowType() const { return static_cast<int>(EOp22UIWindowType::Inventory); }\n    bool Op22SelectionSuitabilityActive();\n    void ClearAllSuitables();\n    void SetSuitableBySection(const char* section);\nprotected:\n    std::array<CUIDragDropListEx*, 12> Op22SuitableLists();\n    void InvalidateDerivedCellRefsForList(CUIDragDropListEx* list) override;\n    void InvalidateDerivedCellRefsForCell(CUICellItem* cell) override;')
after={k:b}
k=base+'uiinventorywnd2.cpp';b=before[k]
b=replace(b,b'#include "UIInventoryWnd.h"\n',b'#include "UIInventoryWnd.h"\n#include "../InventoryWeaponSlotLayout.h"\n#include "../script_game_object.h"\n#include "../ai_space.h"\n#include "../../xrScripts/script_engine.h"\n')
old=b'void CUIInventoryWnd::SetCurrentItem(CUICellItem* itm)\n{\n\tm_pCurrentCellItem\t\t\t\t= itm;\n\tm_ItemInfo->InitItem\t\t\t(CurrentItem(), nullptr, CurrentIItem() ? CurrentIItem()->Cost() : u32(-1));\n\tTryHidePropertiesBox();\n}'
body=(out/'owner_suitability.cpp.txt').read_bytes().replace(b'\r\n',b'\n').rstrip(b'\n')
b=replace(b,old,body);after[k]=b
k=base+'UIActorMenu_script.cpp';b=before[k]
b=replace(b,b'#include "UIActorMenu.h"\n',b'#include "UIActorMenu.h"\n#include "UIInventoryWnd.h"\n')
b=replace(b,b'void CUIActorMenu::script_register(lua_State *L)\n',b'static void Op22SuitableSectionTable(CUIInventoryWnd* owner, const luabind::object& table)\n{\n    if (!owner || luabind::get_type(table) != LUA_TTABLE)\n        return;\n    for (luabind::object::iterator it=table.begin(), end=table.end(); it!=end; ++it)\n    {\n        const luabind::object value=*it;\n        if (luabind::get_type(value)==LUA_TSTRING)\n            owner->SetSuitableBySection(luabind::object_cast<const char*>(value));\n    }\n}\n\nvoid CUIActorMenu::script_register(lua_State *L)\n')
anchor=b'\t\t\tclass_< CUIActorMenu, CUIDialogWnd, CUIWndCallback>("CUIActorMenu")\n'
r=b'        class_<enum_exporter<EOp22UIWindowType>>("ui_windows_types")\n            .enum_("ui_windows_types")\n            [\n                value("WT_UNKNOWN", static_cast<int>(EOp22UIWindowType::Unknown)),\n                value("WT_INVENTORY", static_cast<int>(EOp22UIWindowType::Inventory)),\n                value("WT_TRADE", static_cast<int>(EOp22UIWindowType::Trade)),\n                value("WT_CARBODY", static_cast<int>(EOp22UIWindowType::CarBody))\n            ],\n        class_<CUIInventoryWnd, CUIDialogWnd>("CUIInventoryWnd")\n            .def("GetUIWindowType", &CUIInventoryWnd::GetUIWindowType)\n            .def("ClearAllSuitables", &CUIInventoryWnd::ClearAllSuitables)\n            .def("SetSuitableBySection", &CUIInventoryWnd::SetSuitableBySection)\n            .def("SetSuitableBySection", &Op22SuitableSectionTable),\n\n'
b=replace(b,anchor,r+anchor);after[k]=b
k=base+'UIActorMenuBase_callbacks.cpp';b=before[k]
# Narrow legacy-only suitability guard, preserve original focus/tooltip/current signals.
b=replace(b,b'bool CUIActorMenuBase::OnItemFocusedUpdate(CUICellItem* itm)\n{\n',b'bool CUIActorMenuBase::OnItemFocusedUpdate(CUICellItem* itm)\n{\n    auto* legacy = dynamic_cast<CUIInventoryWnd*>(this);\n    const bool op22_selection = legacy && legacy->Op22SelectionSuitabilityActive();\n')
b=replace(b,b'\t\telse if (m_highlight_clear)\n\t\t{\n\t\t\tset_highlight_item(itm);\n\t\t}',b'\t\telse if (m_highlight_clear && !op22_selection)\n\t\t{\n\t\t\tset_highlight_item(itm);\n\t\t}')
b=replace(b,b'\tInfoCurItem( nullptr );\n\tclear_highlight_lists();\n\n\tif (m_isItemFocusLost)',b'\tInfoCurItem( nullptr );\n    auto* legacy = dynamic_cast<CUIInventoryWnd*>(this);\n    if (!legacy || !legacy->Op22SelectionSuitabilityActive())\n        clear_highlight_lists();\n\n\tif (m_isItemFocusLost)')
b=replace(b,b'\t\tif (m_currMenuMode != mmTrade)\n\t\t{\n\t\t\tset_highlight_item( itm );\n\t\t}',b'\t\tauto* legacy = dynamic_cast<CUIInventoryWnd*>(this);\n\t\tif (m_currMenuMode != mmTrade && (!legacy || !legacy->Op22SelectionSuitabilityActive()))\n\t\t{\n\t\t\tset_highlight_item( itm );\n\t\t}')
after[k]=b
patches=[];rows=[]
for k in files:
 old=before[k];new=after[k];d=b''.join(difflib.diff_bytes(difflib.unified_diff,old.splitlines(keepends=True),new.splitlines(keepends=True),('a/'+k).encode(),('b/'+k).encode(),lineterm=b'\n'))
 assert apply_delta(old,re.split(rb'(?m)^--- a/',d)[1])==new;patches.append(d);rows.append({'file':k,'before_sha256':sha(old),'after_sha256':sha(new)})
patch=b''.join(patches)
manifest={'patch_sha256':sha(patch),'files':rows,'source_commit':BASE,'status':'REVIEW_ONLY_NOT_COMPILED_OR_RUNTIME_VERIFIED','scope':'Original configured on_cell_after_select using actual legacy CUIInventoryWnd owner and actual CUICellItem on changed selection pointer, native matching OR processed, owner list clear and additive section string/table overload. Original actual 12 owner lists only (bag, belt, 10 shifted slot indices; not quick references), valid real actor-owned inventory cell only. Legacy-only suitability hover suppression and selected-cell invalidation cleanup; actual stock focus/tooltips/signals and modern menus unchanged. Original Lua callback unchanged. Slot14 runtime not claimed.'}
for name,value in [('op22-native-legacy-selection-suitable.patch',patch),('NATIVE_LEGACY_SELECTION_SUITABLE.json',json.dumps(manifest,indent=2).encode()+b'\n')]:
 path=out/name
 if path.exists():assert path.read_bytes()==value
 else:path.write_bytes(value)
assert all((src/k).read_bytes()==v for k,v in before.items())
print(json.dumps(manifest,indent=2));print('STAGED review only exact replay PASS; no source/build/game.')



