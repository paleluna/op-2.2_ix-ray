#!/usr/bin/env python3
"""Stage OP22 scripted list/native section-cell core. No storage attachment parity claim."""
from pathlib import Path
import argparse,difflib,hashlib,json,sys,subprocess
from stage_native_control_guards import rep,req,sha
ROOT='src/xrGame/'
H=ROOT+'ScriptXMLInit.h';CPP=ROOT+'ScriptXMLInit.cpp';E=ROOT+'game_object_space.h';ES=ROOT+'script_game_object_script.cpp';IH=ROOT+'ui/UICellItem.h';IC=ROOT+'ui/UICellItem.cpp';DL=ROOT+'ui/UIDragDropListEx.cpp';DLH=ROOT+'ui/UIDragDropListEx.h';INV=ROOT+'inventory_item_script.cpp';LIFE=ROOT+'inventory_item.cpp'
FILES=[H,CPP,E,ES,IH,IC,DLH,DL,INV,LIFE]
def edits(old,core):
    out={}
    out[H]=rep(old[H],b'class CUIWindow;',b'class CUIWindow;\nclass CUIOp22ScriptDragDropList;','script grid forward declaration')
    out[H]=rep(out[H],b'\tCUIProgressBar*\t\tInitProgressBar(const char* path, CUIWindow* parent);',b'\tCUIProgressBar*\t\tInitProgressBar(const char* path, CUIWindow* parent);\n\tCUIOp22ScriptDragDropList* InitDragDropListEx(const char* path, CUIWindow* parent);','script XML factory declaration')
    b=rep(old[CPP],b'using namespace luabind;',b'using namespace luabind;\n\n'+core,'script grid and section cells with real native ownership')
    b=rep(b,b'void CScriptXmlInit::ParseFile(const char* xml_file)',b'''CUIOp22ScriptDragDropList* CScriptXmlInit::InitDragDropListEx(const char* path, CUIWindow* parent)
{
    R_ASSERT2(parent,"OP22 script grid requires a real UI owner");
    auto* list=new CUIOp22ScriptDragDropList();
    CUIXmlInitGame::InitDragDropListEx(m_xml,path,0,list);
    _attach_child(list,parent);
    return list;
}

void CScriptXmlInit::ParseFile(const char* xml_file)''','actual native XML initializer')
    # Real script types: only borrowed list-owned cell pointer on getters, adopted only at ownership transfer.
    b=rep(b,b'class_<CScriptXmlInit>\t\t\t("CScriptXmlInit")',b'''class_<CUICellItem,CUIStatic>("CUICellItem")
        .def("GetCellSection", &ScriptSectionName)
        .def("GetInventoryItem", &ScriptInventory)
        .def("GetCellCondition", &ScriptCondition)
        .def("SetCellCondition", &SetScriptCondition)
        .def("SetCellId", &SetScriptGuid)
        .def("GetCellId", &ScriptGuid)
        .def("ChildsCount", &ScriptChildren)
        .def("SetChildsCount", &SetScriptChildren)
        .def("ForceConditionHide", &HideScriptCondition)
        .def("SetMask", &SetScriptMask)
        .def("SetSelected", &ScriptSelectCell)
        .def("SetFocused", &ScriptFocusCell),
        class_<CUIOp22ScriptDragDropList,CUIWindow>("CUIDragDropListEx")
        .def("SetItem", &CUIOp22ScriptDragDropList::AddObjectDefault)
        .def("SetItem", &CUIOp22ScriptDragDropList::AddObject)
        .def("SetItem", &CUIOp22ScriptDragDropList::AddCell, adopt<2>())
        .def("RemoveItem", &CUIOp22ScriptDragDropList::RemoveCell, adopt<result>())
        .def("GetItemIdx", &CUIOp22ScriptDragDropList::ItemAtIndex)
        .def("GetItemPos", &CUIOp22ScriptDragDropList::ItemPos)
        .def("GetCellAt", &CUIOp22ScriptDragDropList::CellAt)
        .def("GetCellByCellId", &CUIOp22ScriptDragDropList::CellByGuid)
        .def("GetSelectedCell", &CUIOp22ScriptDragDropList::Selected)
        .def("HasFreeSpace", &CUIOp22ScriptDragDropList::HasRoom)
        .def("ClearAll", &CUIOp22ScriptDragDropList::ClearCells)
        .def("ClearAllSuitables", &CUIOp22ScriptDragDropList::ClearSuitable)
        .def("ClearAllHighLighted", &CUIOp22ScriptDragDropList::ClearVisual)
        .def("SetSuitableBySection", &CUIOp22ScriptDragDropList::Suitable)
        .def("SetSuitableBySection", &CUIOp22ScriptDragDropList::SuitableTable)
        .def("set_callback", &CUIOp22ScriptDragDropList::SetCallback)
        .def("set_callback", &CUIOp22ScriptDragDropList::ClearCallback),
        class_<CScriptXmlInit>("CScriptXmlInit")''','actual native classes and Lua ownership policies')
    b=rep(b,b'\t\t.def("InitProgressBar",\t\t\t&CScriptXmlInit::InitProgressBar)',b'\t\t.def("InitProgressBar",\t\t\t&CScriptXmlInit::InitProgressBar)\n\t\t.def("InitDragDropListEx", &CScriptXmlInit::InitDragDropListEx)','native XML Lua export')
    # Add actual synthetic item factories to original module; no weapon/outfit attachment stubs.
    b=rep(b,b'\t\t.def("InitArrow",\t\t\t\t&CScriptXmlInit::InitArrow)\n\t];',b'''\t\t.def("InitArrow",\t\t\t\t&CScriptXmlInit::InitArrow)
\t];
    module(L,"create_cell_helper")
    [
        def("item_section", &CreateSection, adopt<result>()),
        def("item_section_condition", &CreateSectionCondition, adopt<result>())
    ];''','actual section-only factory module')
    out[CPP]=b
    out[E]=rep(old[E],b'\t\teDummy = u32(-1),',b'''\t\t// OP22 UI-local list callbacks; append to avoid collisions with native weapon/action IDs.
        eOp22CellFocusReceive,
        eOp22CellFocusLost,
        eOp22CellSelected,
        eOp22CellDblClick,
\t\teDummy = u32(-1),''','safe appended callback IDs')
    out[ES]=rep(old[ES],b'value("map_location_added",\t\t\tint(GameObject::eMapLocationAdded))',b'''value("cell_focus_receive", int(GameObject::eOp22CellFocusReceive)),
                value("cell_focus_lost", int(GameObject::eOp22CellFocusLost)),
                value("cell_selected", int(GameObject::eOp22CellSelected)),
                value("cell_dbl_click", int(GameObject::eOp22CellDblClick)),
                value("map_location_added",\t\t\tint(GameObject::eMapLocationAdded))''','actual callback namespace exports')
    out[IH]=rep(old[IH],b'\t\t\t\tbool\t\tm_with_custom_mark;',b'\t\t\t\tbool\t\tm_with_custom_mark;\n    bool m_op22_force_condition = false; // original script SetItem(object,true) condition indicator flag\n    bool m_op22_script_owned = false; // actual scripted live inventory pointers are invalidated on item teardown','per-cell native force condition flag')
    out[IH]=rep(out[IH],b'class CUIDragItem final: public CUIWindow',b'void Op22TrackScriptGridCell(CUICellItem* cell);\nvoid Op22UntrackScriptGridCell(CUICellItem* cell);\nvoid Op22InvalidateScriptGridInventoryItem(CInventoryItem* item);\n\nclass CUIDragItem final: public CUIWindow','native lifetime hooks scoped to tracked real script cells')
    out[IC]=rep(old[IC],b'if (!itm->IsUsingCondition())',b'if (!itm->IsUsingCondition() && !m_op22_force_condition)','force condition display only explicit scripted real item flag')
    out[IC]=rep(out[IC],b'CUICellItem::~CUICellItem()\n{',b'CUICellItem::~CUICellItem()\n{\n    if(m_op22_script_owned)Op22UntrackScriptGridCell(this);','untrack exact native cell before destructor')
    out[LIFE]=rep(old[LIFE],b'CInventoryItem::~CInventoryItem()\n{',b'void Op22InvalidateScriptGridInventoryItem(CInventoryItem* item);\n\nCInventoryItem::~CInventoryItem()\n{\n    Op22InvalidateScriptGridInventoryItem(this); // clears only tracked scripted display pointers; no UI callbacks','invalidate before actual native inventory teardown')
    oldblock=b'''    const PIItem iitem = static_cast<PIItem>(itm->m_pData);
    itm->SetScaleFactor(iitem->m_3d_static_scale);
    itm->SetIconOffset(iitem->IconOffset);
    Fvector fRot = iitem->m_3d_static_rotate;
    if (GetVerticalPlacement())
        fRot.x += deg2rad(90.f);
    itm->SetXYZ(fRot);'''
    newblock=b'''    // Original OP script section cells have native icon metadata but no live inventory object.
    // Never dereference a nonexistent inventory object; ordinary live cells retain their exact path.
    if (const PIItem iitem = static_cast<PIItem>(itm->m_pData))
    {
        itm->SetScaleFactor(iitem->m_3d_static_scale);
        itm->SetIconOffset(iitem->IconOffset);
        Fvector fRot = iitem->m_3d_static_rotate;
        if (GetVerticalPlacement())
            fRot.x += deg2rad(90.f);
        itm->SetXYZ(fRot);
    }'''
    out[DLH]=rep(old[DLH],b'\t\t\t\t\tbool\tCanSetItem\t\t\t(CUICellItem* itm);',b'\t\t\t\t\tbool\tCanSetItem\t\t\t(CUICellItem* itm);\n    bool Op22HasFreeCell(const Ivector2& size);\n    Ivector2 Op22CellPosition(CUICellItem* item);\n    bool Op22TryGroup(CUICellItem* item);','exact friend-only native grid accessors')
    out[DL]=rep(old[DL],oldblock,newblock,'native section-only cell placement without fake inventory pointer')
    out[DL]=rep(out[DL],b'bool CUIDragDropListEx::CanSetItem(CUICellItem* itm){',b'''bool CUIDragDropListEx::Op22HasFreeCell(const Ivector2& size)
{
    return m_container->HasFreeSpace(size);
}
Ivector2 CUIDragDropListEx::Op22CellPosition(CUICellItem* item)
{
    return m_container->GetItemPos(item);
}
bool CUIDragDropListEx::Op22TryGroup(CUICellItem* item)
{
    return m_container->AddSimilar(item);
}

bool CUIDragDropListEx::CanSetItem(CUICellItem* itm){''','actual native grid accessors through friend-owning base')
    b=rep(old[INV],b'#include "inventory_item.h"',b'#include "inventory_item.h"\n#include "GameObject.h"\n#include "script_game_object.h"','real inventory script object bridge includes')
    out[INV]=rep(b,b'.def("NameItem", &CInventoryItem::NameItem)',b'''.def("GetGameObject", +[](CInventoryItem* item)->CScriptGameObject* {
                CGameObject* obj=item?item->cast_game_object():nullptr;
                return obj&&!obj->object_removed()?obj->lua_game_object():nullptr;
            })
            .def("NameItem", &CInventoryItem::NameItem)''','actual borrowed live inventory game object')
    return out

def main():
    p=argparse.ArgumentParser();p.add_argument('--repo',required=True,type=Path);p.add_argument('--core',required=True,type=Path);p.add_argument('--output',required=True,type=Path);a=p.parse_args();src=a.repo/'.local/ixray-source';req(not a.output.exists(),'fresh stage only'); old={x:(src/x).read_bytes() for x in FILES};core=a.core.read_bytes().replace(b'\xef\xbb\xbf',b'').replace(b'\r\n',b'\n');new=edits(old,core);sys.path.insert(0,str(a.repo/'tools'));from verify_native_patch_chain import apply_delta
    delta=b'';recs=[];a.output.mkdir(parents=True)
    for rel,b in new.items():
        d=b''.join(difflib.diff_bytes(difflib.unified_diff,old[rel].splitlines(True),b.splitlines(True),fromfile=('a/'+rel).encode(),tofile=('b/'+rel).encode()));req(d and apply_delta(old[rel],d)==b,'exact replay '+rel);delta+=d;recs.append({'file':rel,'before_sha256':sha(old[rel]),'after_sha256':sha(b)})
        q=a.output/'candidate'/rel;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(b)
    patch=a.output/'op22-native-script-grid-core.patch';patch.write_bytes(delta);obj={'source_commit':subprocess.check_output(['git','-C',str(src),'rev-parse','HEAD']).decode().strip(),'patch_sha256':sha(delta),'files':recs,'scope':'Charger/container/core scripted list and section-only item display bridge. Real native XML list, live inventory cell ownership and removal, true original condition-force flag, actual four Lua callbacks, no generic drag bypass. Storage-specific weapon/outfit attachments not restored; not deploy until complete compile and actual runtime.','validation':'Exact replay and git apply --check only; native build/runtime pending.'};(a.output/'NATIVE_SCRIPT_GRID_CORE.json').write_text(json.dumps(obj,indent=2),encoding='ascii');subprocess.run(['git','-C',str(src),'apply','--check','--verbose',str(patch)],check=True);print(json.dumps(obj,indent=2))
if __name__=='__main__':main()
