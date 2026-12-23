// OP22 script-owned grids use real native cells and separate display-only section cells.
// This candidate restores charger/container/core-list APIs. Storage-specific weapon/outfit
// attachment factory parity is explicitly outside this candidate; no fake implementation.
#include "ui/UIDragDropListEx.h"
#include "ui/UICellItem.h"
#include "ui/UICellItemFactory.h"
#include "ui/UIInventoryUtilities.h"
#include "ui/UIHelperGame.h"
#include "../xrUI/Widgets/UIItemStateDisplay.h"
#include "../xrUI/Widgets/UI3dStatic.h"
#include "GameObject.h"
#include "script_game_object.h"
#include "game_object_space.h"
#include "inventory_item.h"
#include <luabind/adopt_policy.hpp>
#include <algorithm>
#include <cmath>

namespace
{
// Only real cells created by this scripted bridge are tracked. Never dereference
// inventory data during destruction; invalidate by pointer identity before native item teardown.
xr_vector<CUICellItem*>& Op22LiveScriptGridCells()
{
    static xr_vector<CUICellItem*> cells;
    return cells;
}
}
void Op22TrackScriptGridCell(CUICellItem* cell)
{
    if(cell&&!cell->m_op22_script_owned){cell->m_op22_script_owned=true;Op22LiveScriptGridCells().push_back(cell);}
}
void Op22UntrackScriptGridCell(CUICellItem* cell)
{
    if(!cell||!cell->m_op22_script_owned)return;
    auto& cells=Op22LiveScriptGridCells();auto it=std::find(cells.begin(),cells.end(),cell);
    if(it!=cells.end())cells.erase(it);
    cell->m_op22_script_owned=false;
}
void Op22InvalidateScriptGridInventoryItem(CInventoryItem* item)
{
    if(!item)return;
    for(auto* cell:Op22LiveScriptGridCells())
        if(cell&&cell->m_pData==item)cell->m_pData=nullptr;
}

namespace
{
class CUIOp22SectionCell final : public CUICellItem
{
    shared_str section;
    shared_str guid;
    float condition;
    bool showCondition;
    bool hideCondition = false;
    unsigned virtualChildren = 0;
    CUIStatic* mask = nullptr;
public:
    CUIOp22SectionCell(const char* name, float value, bool show) : CUICellItem(nullptr), section(name),
        condition(std::clamp(value,0.f,1.f)), showCondition(show)
    {
        const auto icon=InventoryUtilities::GetInventoryIconParams(name);
        m_grid_size.set(iFloor(icon.inv_grid_width),iFloor(icon.inv_grid_height));
        SetShader(InventoryUtilities::GetEquipmentIconsShader(icon.icons_texture));
        Frect uv;
        uv.lt.set(icon.inv_grid_x*INV_GRID_WIDTH(icon.scaleIcon),icon.inv_grid_y*INV_GRID_HEIGHT(icon.scaleIcon));
        uv.rb.set(uv.lt.x+icon.inv_grid_width*INV_GRID_WIDTH(icon.scaleIcon),uv.lt.y+icon.inv_grid_height*INV_GRID_HEIGHT(icon.scaleIcon));
        SetTextureRect(uv);
        TextureOn();SetStretchTexture(true);
        SetVisual(nullptr); // Section-only representation is not a spawned inventory object.
        if(m_pConditionState)m_pConditionState->Show(false);
    }
    const char* Section()const{return section.c_str();}
    const char* Guid()const{return guid.c_str();}
    void SetGuid(const char* v){guid=v;}
    float Condition()const{return condition;}
    void SetCondition(float v){condition=std::clamp(v,0.f,1.f);showCondition=true;}
    void HideCondition(){hideCondition=true;}
    unsigned VirtualChildren()const{return virtualChildren;}
    void SetVirtualChildren(unsigned v){virtualChildren=v;UpdateItemText();}
    void SetMaskTexture(const char* v)
    {
        if(mask){DetachChild(mask);mask=nullptr;}
        if(!v||!*v)return;
        mask=new CUIStatic();mask->SetAutoDelete(true);mask->SetWndPos(Fvector2().set(0,0));
        mask->SetWndSize(GetWndSize());mask->InitTexture(v,nullptr);mask->SetStretchTexture(true);AttachChild(mask);
    }
    void UpdateItemText()override
    {
        string32 text={};
        if(virtualChildren)xr_sprintf(text,"x%u",virtualChildren+1);
        if(m_text){m_text->Show(virtualChildren!=0);m_text->SetText(virtualChildren?text:nullptr);UpdateItemTextAnchor();}
        else SetText(virtualChildren?text:nullptr);
    }
    void Update()override
    {
        if(!IsOwnerListValid())return;
        CUICellItem::Update();
        if(mask)mask->SetWndSize(GetWndSize());
        if(!m_pConditionState)return;
        const bool visible=showCondition&&!hideCondition&&OwnerList()->GetConditionProgBarVisibility();
        m_pConditionState->Show(visible);
        if(!visible)return;
        if(m_condition_use_anchor)
            m_pConditionState->SetWndPos(InventoryUtilities::CalcInvCellAnchorPos(GetWndSize(),m_pConditionState->GetWndSize(),
                static_cast<CInventoryItem::EInvCellAnchor>(m_condition_anchor),m_condition_anchor_inset));
        else m_pConditionState->SetWndPos(Fvector2().set(1.f,GetHeight()-m_pConditionState->GetHeight()-2.f));
        m_pConditionState->SetGradientPosition(condition);m_pConditionState->SetState(condition);
    }
};
CUICellItem* CreateSectionCell(const char* name,float condition,bool show)
{
    if(!name||!*name||!pSettings->section_exist(name))return nullptr;
    const auto icon=InventoryUtilities::GetInventoryIconParams(name);
    if(icon.inv_grid_width<1.f||icon.inv_grid_height<1.f)return nullptr;
    return new CUIOp22SectionCell(name,condition,show);
}
CUICellItem* CreateSection(const char* name){return CreateSectionCell(name,1.f,false);}
CUICellItem* CreateSectionCondition(const char* name,float value){return CreateSectionCell(name,value,true);}
CUIOp22SectionCell* ScriptSection(CUICellItem* cell)
{
    return cell&&CUIWindow::IsAliveWindow(cell)?dynamic_cast<CUIOp22SectionCell*>(cell):nullptr;
}
CInventoryItem* ScriptInventory(CUICellItem* cell)
{
    return cell&&CUIWindow::IsAliveWindow(cell)?static_cast<CInventoryItem*>(cell->m_pData):nullptr;
}
const char* ScriptSectionName(CUICellItem* cell)
{
    if(auto* s=ScriptSection(cell))return s->Section();
    if(auto* item=ScriptInventory(cell))return item->m_section_id.c_str();
    return nullptr;
}
float ScriptCondition(CUICellItem* cell)
{
    if(auto* s=ScriptSection(cell))return s->Condition();
    if(auto* item=ScriptInventory(cell))return item->GetCondition();
    return 0.f;
}
void SetScriptCondition(CUICellItem* cell,float v){if(auto* s=ScriptSection(cell))s->SetCondition(v);}
void SetScriptGuid(CUICellItem* cell,const char* guid){if(auto* s=ScriptSection(cell))s->SetGuid(guid);}
const char* ScriptGuid(CUICellItem* cell){if(auto* s=ScriptSection(cell))return s->Guid();return nullptr;}
void SetScriptChildren(CUICellItem* cell,unsigned count){if(auto* s=ScriptSection(cell))s->SetVirtualChildren(count);}
unsigned ScriptChildren(CUICellItem* cell){if(auto* s=ScriptSection(cell))return s->VirtualChildren();return cell&&CUIWindow::IsAliveWindow(cell)?cell->ChildsCount():0;}
void HideScriptCondition(CUICellItem* cell){if(auto* s=ScriptSection(cell))s->HideCondition();}
void SetScriptMask(CUICellItem* cell,const char* texture){if(auto* s=ScriptSection(cell))s->SetMaskTexture(texture);}
}

class CUIOp22ScriptDragDropList final : public CUIDragDropListEx
{
    struct Callback {luabind::object fn, context;bool active=false;};
    Callback focusIn,focusOut,selected,dblClick;
    CUICellItem* focused=nullptr;
    Callback* Event(int event)
    {
        switch(event){
        case GameObject::eOp22CellFocusReceive:return &focusIn;
        case GameObject::eOp22CellFocusLost:return &focusOut;
        case GameObject::eOp22CellSelected:return &selected;
        case GameObject::eOp22CellDblClick:return &dblClick;
        default:return nullptr;}
    }
    void Call(Callback& cb,CUICellItem* cell)
    {
        if(!cb.active)return;
        // Copy both refs: callback can clear itself or close its owning menu.
        auto fn=cb.fn;auto context=cb.context;
        luabind::call_function<void>(fn,context,cell);
    }
    bool Valid(CUICellItem* cell)const
    {
        return cell&&CUIWindow::IsAliveWindow(cell)&&cell->OwnerList()==this&&cell->IsOwnerListValid();
    }
    bool Usable(CUICellItem* cell)const
    {
        return Valid(cell)&&(!cell->m_op22_script_owned||cell->m_pData!=nullptr);
    }
    void PruneInvalidatedCells()
    {
        // Item teardown may occur inside a Lua mouse callback; don't destroy the
        // cell from that destructor. Next list Update runs outside that callback.
        for(u32 i=0;i<ItemsCount();)
        {
            auto* root=GetItemIdx(i);
            for(u32 j=0;j<root->ChildsCount();)
            {
                auto* child=root->Child(j);
                if(child->m_op22_script_owned&&!child->m_pData)
                {
                    auto* detached=RemoveCell(child);R_ASSERT(detached);xr_delete(detached);
                }
                else ++j;
            }
            if(root->m_op22_script_owned&&!root->m_pData)
            {
                auto* detached=RemoveCell(root);R_ASSERT(detached);
                const bool removedRoot=detached==root;xr_delete(detached);
                if(removedRoot)continue;
            }
            ++i;
        }
    }
    void AddOwned(CUICellItem* cell)
    {
        R_ASSERT2(cell,"OP22 script grid received no cell");
        if(!CUIWindow::IsAliveWindow(cell)||cell->OwnerList())
        {
            R_ASSERT2(false,"OP22 script grid received already owned/invalid cell");return;
        }
        cell->SetAutoDelete(false);
        if(Op22TryGroup(cell))return;
        Ivector2 size=cell->GetGridSize();if(GetVerticalPlacement())std::swap(size.x,size.y);
        if(size.x<1||size.y<1||size.x>CellsCapacity().x||(!IsAutoGrow()&&!Op22HasFreeCell(cell->GetGridSize())))
        {
            xr_delete(cell);R_ASSERT2(false,"OP22 script grid has no space for item");return;
        }
        cell->SetAutoDelete(false); // Native container owns explicitly, never AutoDelete.
        CUIDragDropListEx::SetItem(cell);
    }
public:
    ~CUIOp22ScriptDragDropList()override
    {
        focusIn={};focusOut={};selected={};dblClick={};focused=nullptr;
        ClearAll(true);
    }
    void SetCallback(int event, const luabind::object& fn, const luabind::object& context)
    {
        if(auto* cb=Event(event))
        {
            if(luabind::get_type(fn)==LUA_TFUNCTION){cb->fn=fn;cb->context=context;cb->active=true;}
            else *cb={};
        }
    }
    void ClearCallback(int event,const luabind::object& fn)
    {
        if(auto* cb=Event(event))
        {
            if(luabind::get_type(fn)==LUA_TNIL)*cb={};
            else Msg("! OP22 grid callback requires explicit context");
        }
    }
    void AddObject(CScriptGameObject* object,bool forceCondition)
    {
        R_ASSERT2(object,"OP22 script grid received no game object");
        CInventoryItem* item=object->object().cast_inventory_item();R_ASSERT2(item,"OP22 script grid received noninventory object");
        for(u32 i=0;i<ItemsCount();++i)
        {
            auto* old=GetItemIdx(i);if(old->m_pData==item)return;
            for(u32 j=0;j<old->ChildsCount();++j)if(old->Child(j)->m_pData==item)return;
        }
        auto* cell=create_cell_item(item);if(!cell)return;
        cell->m_op22_force_condition=forceCondition;
        Op22TrackScriptGridCell(cell);
        AddOwned(cell);
    }
    void AddObjectDefault(CScriptGameObject* object){AddObject(object,false);}
    void AddCell(CUICellItem* cell){AddOwned(cell);}
    CUICellItem* RemoveCell(CUICellItem* cell)
    {
        if(!Valid(cell))return nullptr;
        auto* out=CUIDragDropListEx::RemoveItem(cell,false);
        if(out==focused)focused=nullptr;
        if(out==m_selected_item)m_selected_item=nullptr;
        if(CUICellItem::m_mouse_selected_item==out)CUICellItem::m_mouse_selected_item=nullptr;
        return out; // Lua receives ownership; scripts inspect or reinsert it.
    }
    CUICellItem* ItemAtIndex(unsigned idx){auto* cell=idx<ItemsCount()?GetItemIdx(idx):nullptr;return Usable(cell)?cell:nullptr;}
    bool HasRoom(){return Op22HasFreeCell(Ivector2().set(1,1));}
    Fvector2 ItemPos(CUICellItem* cell)
    {
        if(!Valid(cell))return Fvector2().set(-1,-1);
        auto pos=Op22CellPosition(cell);return Fvector2().set(float(pos.x),float(pos.y));
    }
    CUICellItem* CellAt(Fvector2 pos)
    {
        if(!std::isfinite(pos.x)||!std::isfinite(pos.y)||pos.x<0||pos.y<0||pos.x>=CellsCapacity().x||pos.y>=CellsCapacity().y)return nullptr;
        auto* cell=GetCellAt(Ivector2().set(int(pos.x),int(pos.y))).m_item;return Usable(cell)?cell:nullptr;
    }
    CUICellItem* CellByGuid(const char* guid)
    {
        if(!guid||!*guid)return nullptr;
        for(u32 i=0;i<ItemsCount();++i){auto* cell=GetItemIdx(i);const char* id=ScriptGuid(cell);if(Usable(cell)&&id&&!xr_strcmp(id,guid))return cell;}
        return nullptr;
    }
    CUICellItem* Selected(){return Usable(m_selected_item)?m_selected_item:nullptr;}
    void Select(CUICellItem* cell,bool active)
    {
        if(!Valid(cell))return;
        if(active){if(Valid(m_selected_item)&&m_selected_item!=cell)m_selected_item->m_selected=false;cell->m_selected=true;m_selected_item=cell;}
        else{cell->m_selected=false;if(m_selected_item==cell)m_selected_item=nullptr;}
    }
    void Focus(CUICellItem* cell,bool active)
    {
        if(!Valid(cell))return;
        if(active){if(Valid(focused)&&focused!=cell)focused->Mark(false);cell->Mark(true);focused=cell;}
        else{cell->Mark(false);if(focused==cell)focused=nullptr;}
    }
    void ClearVisual()
    {
        for(u32 i=0;i<ItemsCount();++i){auto* cell=GetItemIdx(i);cell->m_selected=false;cell->Mark(false);cell->m_select_armament=false;}
        focused=nullptr;m_selected_item=nullptr;
    }
    void ClearSuitable(){for(u32 i=0;i<ItemsCount();++i)GetItemIdx(i)->m_select_armament=false;}
    bool Suitable(const char* section)
    {
        bool found=false;if(!section)return false;
        for(u32 i=0;i<ItemsCount();++i){auto* cell=GetItemIdx(i);const char* name=ScriptSectionName(cell);if(name&&!xr_strcmp(name,section)){cell->m_select_armament=true;found=true;}}
        return found;
    }
    void SuitableTable(const luabind::object& table)
    {
        if(luabind::get_type(table)!=LUA_TTABLE)return;
        for(luabind::object::iterator it=table.begin(),end=table.end();it!=end;++it){const luabind::object value=*it;if(luabind::get_type(value)==LUA_TSTRING)Suitable(luabind::object_cast<const char*>(value));}
    }
    void ClearCells(){focused=nullptr;ClearAll(true);}
    void Update()override{PruneInvalidatedCells();CUIDragDropListEx::Update();}
protected:
    void OnItemSelected(CUIWindow* w,void*)override
    {
        CUICellItem* cell=w?w->ui_cast_cell_item():nullptr;
        if(!Usable(cell))return;
        if(selected.active)Call(selected,cell);else Select(cell,true);
    }
    void OnItemFocusReceived(CUIWindow* w,void*)override{auto* cell=w?w->ui_cast_cell_item():nullptr;if(Usable(cell))Call(focusIn,cell);}
    void OnItemFocusLost(CUIWindow* w,void*)override{auto* cell=w?w->ui_cast_cell_item():nullptr;if(Usable(cell))Call(focusOut,cell);}
    void OnItemStartDragging(CUIWindow* w,void* data)override{OnItemSelected(w,data);}
    void OnItemDrop(CUIWindow*,void*)override{} // OP script double-click owns all inventory transfers; no generic bypass.
    void OnItemDBClick(CUIWindow* w,void* data)override
    {
        auto* cell=w?w->ui_cast_cell_item():nullptr;if(!Usable(cell))return;
        OnItemSelected(w,data);if(!Usable(cell))return;
        if(dblClick.active){auto fn=dblClick.fn;auto context=dblClick.context;luabind::call_function<bool>(fn,context,cell);}
        // Do not access cell after callback: it may have been detached/released.
    }
};

namespace
{
void ScriptSelectCell(CUICellItem* cell,bool active){if(cell&&CUIWindow::IsAliveWindow(cell)){if(auto* list=dynamic_cast<CUIOp22ScriptDragDropList*>(cell->OwnerList()))list->Select(cell,active);else cell->m_selected=active;}}
void ScriptFocusCell(CUICellItem* cell,bool active){if(cell&&CUIWindow::IsAliveWindow(cell)){if(auto* list=dynamic_cast<CUIOp22ScriptDragDropList*>(cell->OwnerList()))list->Focus(cell,active);else cell->Mark(active);}}
}
