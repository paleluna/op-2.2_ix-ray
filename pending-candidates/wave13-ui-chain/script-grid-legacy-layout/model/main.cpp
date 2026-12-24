
#ifdef NDEBUG
#undef NDEBUG
#endif
#include <cassert>
#include <cstdio>
#include <cstring>
#include <cmath>
#include <string>
#include <vector>
#include <algorithm>
#include <functional>
#include <set>
#include <cstdarg>
using u32=unsigned;
#define R_ASSERT2(x,msg) assert(x)
#define R_ASSERT(x) assert(x)
template<class T>using xr_vector=std::vector<T>;
#define xr_delete(x) do{delete x;x=nullptr;}while(0)
void Msg(const char*,...){}
int xr_strcmp(const char*a,const char*b){return strcmp(a,b);}
namespace GameObject{enum{eOp22CellFocusReceive=80,eOp22CellFocusLost,eOp22CellSelected,eOp22CellDblClick};}
enum{LUA_TFUNCTION=6,LUA_TNIL=0,LUA_TTABLE=5,LUA_TSTRING=4};
struct Ivector2{int x=0,y=0;Ivector2&set(int a,int b){x=a;y=b;return *this;}};
struct Fvector2{float x=0,y=0;Fvector2&set(float a,float b){x=a;y=b;return *this;}};
struct CInventoryItem{std::string sec;bool helper=false;u32 m_boxCurr=7;bool is_helper_item(){return helper;}};struct CGameObject{CInventoryItem*i;CInventoryItem*cast_inventory_item(){return i;}};
struct CScriptGameObject{CGameObject o;CGameObject&object(){return o;}};
struct CUICellItem;struct CUIDragDropListEx;
void Op22TrackScriptGridCell(CUICellItem*);void Op22UntrackScriptGridCell(CUICellItem*);void Op22InvalidateScriptGridInventoryItem(CInventoryItem*);
namespace luabind{
 struct object{int type=LUA_TNIL;std::function<void(CUICellItem*)> f;std::vector<std::string> strings;std::string str;
 struct iterator{const object*p;size_t i;bool operator!=(const iterator&o)const{return i!=o.i;}iterator&operator++(){++i;return *this;}object operator*()const{object r;r.type=LUA_TSTRING;r.str=p->strings[i];return r;}};
 iterator begin()const{return {this,0};}iterator end()const{return {this,strings.size()};}};
 int get_type(const object&o){return o.type;}template<class T>T object_cast(const object&o){return o.str.c_str();}
 template<class T>T call_function(const object&fn,const object&,CUICellItem* cell){fn.f(cell);if constexpr(!std::is_void_v<T>)return true;}
}
struct CUIWindow{static std::set<const CUIWindow*> live;std::string window_name;void SetWindowName(const char*n){window_name=n;}CUIWindow(){live.insert(this);}virtual~CUIWindow(){live.erase(this);}virtual CUICellItem*ui_cast_cell_item(){return nullptr;}static bool IsAliveWindow(const CUIWindow*w){return live.count(w)>0;}};
std::set<const CUIWindow*> CUIWindow::live;
int destroys=0,creates=0;
struct CUICellItem:CUIWindow{static CUICellItem*m_mouse_selected_item;CUIDragDropListEx*owner=nullptr;bool m_selected=false,m_select_armament=false,mark=false,m_op22_force_condition=false,m_op22_script_owned=false,autoDelete=false;void*m_pData=nullptr;std::string section="display",guid="test";Ivector2 m_grid_size{1,1};int ExtraGridWidth=0;bool stretched=false;float atlas_uv_width=100.f;void SetStretchTexture(bool v){stretched=v;}     void Op22AdjustScriptCellGeometry(const Ivector2& size)
    {
        if(size.x<1||size.y<1)return;
        m_grid_size=size;
        ExtraGridWidth=0;
        SetStretchTexture(true);
    }std::vector<CUICellItem*> m_childs; struct Text{void Show(bool){};void SetText(const char*){}};Text*m_text=nullptr;std::string countText;void SetText(const char*p){countText=p?p:"";} virtual bool IsHelper(){return false;}virtual void UpdateItemText(){};void SetOwnerList(CUIDragDropListEx*p){owner=p;}CUICellItem*PopChild(CUICellItem*needed);
 ~CUICellItem()override{if(m_op22_script_owned)Op22UntrackScriptGridCell(this);++destroys;for(auto*c:m_childs)delete c;}CUICellItem*ui_cast_cell_item()override{return this;}CUIDragDropListEx*OwnerList(){return owner;}bool IsOwnerListValid(){return owner!=nullptr;}
 Ivector2 GetGridSize()const{return {m_grid_size.x+ExtraGridWidth,m_grid_size.y};}void SetAutoDelete(bool v){autoDelete=v;}void Mark(bool active){mark=active;}u32 ChildsCount(){return m_childs.size();}CUICellItem*Child(u32 i){return m_childs[i];}};
CUICellItem*CUICellItem::m_mouse_selected_item=nullptr;
using string32=char[32];template<size_t N,typename...T>int xr_sprintf(char(&b)[N],const char*fmt,T...args){return std::snprintf(b,N,fmt,args...);}struct EngineSettings{std::string GetInventoryItemCountPrefix(){return "x";}};EngineSettings EngineExternal(){return {};}
namespace detail{struct is_helper_pred{bool operator()(CUICellItem*c){return c->IsHelper();}};}
struct CUIInventoryCellItem:CUICellItem{CInventoryItem*object(){return static_cast<CInventoryItem*>(m_pData);}bool IsHelper()override;void UpdateItemText()override;};
struct CUIAmmoCellItem:CUIInventoryCellItem{u32 CalculateAmmoCount();void UpdateItemText()override{countText=std::to_string(CalculateAmmoCount());}};
CUICellItem*create_cell_item(CInventoryItem*i){++creates;auto*c=i->sec=="ammo"?static_cast<CUIInventoryCellItem*>(new CUIAmmoCellItem):new CUIInventoryCellItem;c->m_pData=i;c->section=i->sec;return c;}
const char* ScriptGuid(CUICellItem*c){return c->guid.c_str();}const char*ScriptSectionName(CUICellItem*c){return c->section.c_str();}
struct GridCell{CUICellItem*m_item;};
struct CUIDragDropListEx:CUIWindow{
 std::vector<CUICellItem*>cells;CUICellItem*m_selected_item=nullptr;Ivector2 capacity{4,1};bool grow=false,vertical=false,group=false,condition_visible=false;void SetConditionProgBarVisibility(bool v){condition_visible=v;}
 virtual~CUIDragDropListEx()=default;virtual void Update(){for(auto*c:cells){assert(!c->m_op22_script_owned||c->m_pData);for(auto*d:c->m_childs)assert(!d->m_op22_script_owned||d->m_pData);}}
 virtual void OnItemSelected(CUIWindow*,void*){}virtual void OnItemFocusReceived(CUIWindow*,void*){}virtual void OnItemFocusLost(CUIWindow*,void*){}virtual void OnItemStartDragging(CUIWindow*,void*){}virtual void OnItemDrop(CUIWindow*,void*){}virtual void OnItemDBClick(CUIWindow*,void*){}
 bool GetVerticalPlacement(){return vertical;}Ivector2 CellsCapacity(){return capacity;}bool IsAutoGrow(){return grow;}bool Op22HasFreeCell(Ivector2 s){if(vertical)std::swap(s.x,s.y);return int(cells.size())+s.x<=capacity.x && s.y<=capacity.y;}
 bool Op22TryGroup(CUICellItem*c){if(!group||!c->m_pData)return false;for(auto*old:cells)if(old->section==c->section){old->m_childs.push_back(c);old->UpdateItemText();c->owner=this;return true;}return false;}
 Ivector2 Op22CellPosition(CUICellItem*c){auto i=std::find(cells.begin(),cells.end(),c);return {i==cells.end()?-1:int(i-cells.begin()),0};}
 void SetItem(CUICellItem*c){assert(!c->autoDelete&&!c->owner);if(Op22TryGroup(c))return;assert(grow||Op22HasFreeCell(c->GetGridSize()));cells.push_back(c);c->owner=this;}
 CUICellItem*RemoveItem(CUICellItem*c,bool force){assert(c->owner==this);auto i=std::find(cells.begin(),cells.end(),c);if(i!=cells.end()){if(!force&&!c->m_childs.empty())return c->PopChild(nullptr);cells.erase(i);}else{for(auto*r:cells){auto j=std::find(r->m_childs.begin(),r->m_childs.end(),c);if(j!=r->m_childs.end())return r->PopChild(c);}}c->owner=nullptr;return c;}
 u32 ItemsCount(){return cells.size();}CUICellItem*GetItemIdx(u32 i){return cells.at(i);}GridCell GetCellAt(Ivector2 p){return {p.y==0&&p.x>=0&&p.x<int(cells.size())?cells[p.x]:nullptr};}
 void ClearAll(bool destroy){assert(destroy);for(auto*c:cells)delete c;cells.clear();m_selected_item=nullptr;}
};
bool CUIInventoryCellItem::IsHelper ()
{
    // Script-grid item teardown may invalidate several siblings before native PopChild's
    // virtual item text recompute. Tombstones count as hidden helpers until next prune.
    if(m_op22_script_owned && !object()) return true;
	return object()->is_helper_item();
}

void CUIInventoryCellItem::UpdateItemText()
{
	const u32	helper_count	=  	(u32)std::count_if(m_childs.begin(), m_childs.end(), ::detail::is_helper_pred()) 
									+ (IsHelper() ? 1 : 0);

	const u32	count			=	ChildsCount() + 1 - helper_count;

    string32 tempStr;
    const char* finalText = nullptr;
    if (count > 1 || helper_count)
    {
        xr_sprintf(tempStr, "%s%d", EngineExternal().GetInventoryItemCountPrefix().c_str(), count);
        finalText = tempStr;
    }

    if (m_text)
	{
        m_text->Show(nullptr != finalText);
        m_text->SetText(finalText);
	}
	else
	{
		this->SetText(finalText);
	}
}

u32 CUIAmmoCellItem::CalculateAmmoCount()
{
	u32 total = IsHelper() ? 0 : object()->m_boxCurr;
	for (CUICellItem* child : m_childs)
	{
		if (!child->IsHelper())
		{
			total += ((CUIAmmoCellItem*)(child))->object()->m_boxCurr;
		}
	}

	return total;
}

CUICellItem* CUICellItem::PopChild(CUICellItem* needed)
{
	CUICellItem* itm	= m_childs.back();
	m_childs.pop_back	();
	
	if(needed)
	{	
	  if(itm!=needed)
		std::swap		(itm->m_pData, needed->m_pData);
	}else
	{
		std::swap		(itm->m_pData, m_pData);
	}
	UpdateItemText		();
	R_ASSERT			(itm->ChildsCount()==0);
	itm->SetOwnerList	(nullptr);
	return				itm;
}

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

class CUIOp22ScriptDragDropList final : public CUIDragDropListEx
{
    struct Callback {luabind::object fn, context;bool active=false;};
    Callback focusIn,focusOut,selected,dblClick;
    CUICellItem* focused=nullptr;
    bool adjustCells=false;
    Ivector2 AdjustedCellSize()
    {
        // Original raw adjusted grid fills the full physical container. IX
        // PlaceItemInCells swaps raw dimensions for vertical placement itself.
        Ivector2 size=CellsCapacity();
        if(GetVerticalPlacement())std::swap(size.x,size.y);
        return size;
    }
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
        // Original FUN_180b532a0 adjusted raw cell geometry to container
        // capacity and enabled texture stretching, preserving the full icon UV.
        if(adjustCells)cell->Op22AdjustScriptCellGeometry(AdjustedCellSize());
        Ivector2 size=cell->GetGridSize();if(GetVerticalPlacement())std::swap(size.x,size.y);
        if(size.x<1||size.y<1||size.x>CellsCapacity().x||(!IsAutoGrow()&&!Op22HasFreeCell(cell->GetGridSize())))
        {
            xr_delete(cell);R_ASSERT2(false,"OP22 script grid has no space for item");return;
        }
        cell->SetAutoDelete(false); // Native container owns explicitly, never AutoDelete.
        CUIDragDropListEx::SetItem(cell);
    }
public:
    void InitLegacyLayout(bool adjust,int condition,const char* name)
    {
        adjustCells=adjust;
        if(condition>=0)SetConditionProgBarVisibility(condition!=0);
        if(name&&*name)SetWindowName(name);
    }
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
    bool HasRoom(){return Op22HasFreeCell(adjustCells?AdjustedCellSize():Ivector2().set(1,1));}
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
public:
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


int main(){
 int initial=destroys;
 {CUIOp22ScriptDragDropList list;auto*synthetic=new CUICellItem;list.AddCell(synthetic);assert(synthetic->m_pData==nullptr&&synthetic->owner==&list&&list.ItemAtIndex(0)==synthetic&&list.ItemAtIndex(99)==nullptr);assert(list.ItemPos(synthetic).x==0&&list.CellAt({0,0})==synthetic&&list.CellAt({-1,0})==nullptr);
  list.Select(synthetic,true);list.Focus(synthetic,true);assert(list.Selected()==synthetic&&synthetic->mark);
  auto*detached=list.RemoveCell(synthetic);assert(detached==synthetic&&detached->owner==nullptr&&list.Selected()==nullptr&&list.ItemsCount()==0&&destroys==initial);list.AddCell(detached);assert(list.CellByGuid("test")==synthetic);
  CInventoryItem real{"real"};CScriptGameObject obj{{&real}};list.AddObject(&obj,true);assert(creates==1&&list.GetItemIdx(1)->m_op22_force_condition);list.AddObject(&obj,true);assert(creates==1);auto*realCell=list.GetItemIdx(1);
  luabind::object nil,fn;fn.type=LUA_TFUNCTION;int clicks=0;fn.f=[&](CUICellItem*c){assert(c==realCell);++clicks;list.Select(c,true);};list.SetCallback(GameObject::eOp22CellSelected,fn,nil);list.OnItemSelected(realCell,nullptr);assert(list.Selected()==realCell&&clicks==1);
  fn.f=[&](CUICellItem*c){assert(c==realCell);++clicks;auto*d=list.RemoveCell(c);assert(d==c&&d->owner==nullptr);delete d;};list.SetCallback(GameObject::eOp22CellDblClick,fn,nil);list.OnItemDBClick(realCell,nullptr);assert(clicks==3&&list.ItemsCount()==1&&list.Selected()==nullptr);list.ClearCallback(GameObject::eOp22CellDblClick,nil);
  list.ClearCells();assert(list.ItemsCount()==0);
 }
 assert(destroys==initial+2);
 {CUIOp22ScriptDragDropList list;list.capacity={1,1};list.group=true;CInventoryItem a{"same"},b{"same"};CScriptGameObject first{{&a}},second{{&b}};list.AddObject(&first,false);list.AddObject(&second,false);assert(list.ItemsCount()==1&&list.ItemAtIndex(0)->ChildsCount()==1);auto*r=list.RemoveCell(list.ItemAtIndex(0));assert(r&&r->owner==nullptr&&list.ItemsCount()==1);delete r;}
 {CUIOp22ScriptDragDropList list;list.group=true;CInventoryItem a{"same"},b{"same"};CScriptGameObject first{{&a}},second{{&b}};
  list.AddObject(&first,false);list.AddObject(&second,false);auto*root=list.ItemAtIndex(0);assert(root&&root->ChildsCount()==1&&root->m_op22_script_owned);
  Op22InvalidateScriptGridInventoryItem(&a);assert(root->m_pData==nullptr&&list.ItemAtIndex(0)==nullptr);list.Update();assert(list.ItemsCount()==1&&list.ItemAtIndex(0)->m_pData==&b&&list.ItemAtIndex(0)->ChildsCount()==0);
  auto*detached=list.RemoveCell(list.ItemAtIndex(0));assert(detached&&detached->m_pData==&b);Op22InvalidateScriptGridInventoryItem(&b);assert(detached->m_pData==nullptr);delete detached;assert(Op22LiveScriptGridCells().empty());}
 for(const char* type:{"same","ammo"}){
  // Root and two middle/nonlast siblings invalidated before a single native update;
  // PopChild calls the exact virtual count paths while other tombstones still exist.
  CInventoryItem a{type},b{type},c{type},d{type},e{type};CScriptGameObject A{{&a}},B{{&b}},C{{&c}},D{{&d}},E{{&e}};
  {CUIOp22ScriptDragDropList list;list.group=true;list.AddObject(&A,false);list.AddObject(&B,false);list.AddObject(&C,false);list.AddObject(&D,false);list.AddObject(&E,false);assert(list.ItemsCount()==1&&list.GetItemIdx(0)->ChildsCount()==4);
   Op22InvalidateScriptGridInventoryItem(&a);Op22InvalidateScriptGridInventoryItem(&b);Op22InvalidateScriptGridInventoryItem(&d);list.Update();auto*root=list.GetItemIdx(0);assert(root&&root->ChildsCount()==1);assert((root->m_pData==&c||root->m_pData==&e)&&root->Child(0)->m_pData!=root->m_pData);
   if(std::string(type)=="ammo")assert(static_cast<CUIAmmoCellItem*>(root)->CalculateAmmoCount()==14);
   else assert(root->countText=="x2");Op22InvalidateScriptGridInventoryItem(&c);Op22InvalidateScriptGridInventoryItem(&e);list.Update();assert(list.ItemsCount()==0&&Op22LiveScriptGridCells().empty());}
  {CUIOp22ScriptDragDropList list;list.group=true;list.AddObject(&A,false);list.AddObject(&B,false);list.AddObject(&C,false);Op22InvalidateScriptGridInventoryItem(&a);Op22InvalidateScriptGridInventoryItem(&b);Op22InvalidateScriptGridInventoryItem(&c);list.ClearCells();assert(list.ItemsCount()==0&&Op22LiveScriptGridCells().empty());}
 }
 std::puts("PASS native PopChild + exact IsHelper/UpdateItemText/CalculateAmmoCount: root and multiple nonlast tombstones, surviving count and all simultaneous invalidated, ClearAll before prune for generic/ammo stacks. MODEL ONLY.");
 {CUIOp22ScriptDragDropList charger;charger.capacity={1,1};charger.InitLegacyLayout(true,0,"ddw_what");assert(charger.HasRoom()&&!charger.condition_visible&&charger.window_name=="ddw_what");auto* cell=new CUICellItem;cell->m_grid_size={2,1};cell->atlas_uv_width=100.f;charger.AddCell(cell);assert(cell->GetGridSize().x==1&&cell->GetGridSize().y==1&&cell->stretched&&cell->atlas_uv_width==100.f&&charger.ItemsCount()==1&&!charger.HasRoom());auto* detached=charger.RemoveCell(cell);delete detached;assert(charger.HasRoom());}
 {CUIOp22ScriptDragDropList normal;normal.capacity={4,2};normal.SetConditionProgBarVisibility(true);normal.InitLegacyLayout(false,-1,"native_fallback");assert(normal.condition_visible&&normal.window_name=="native_fallback");auto* cell=new CUICellItem;cell->m_grid_size={2,1};normal.AddCell(cell);assert(cell->GetGridSize().x==2&&!cell->stretched&&cell->atlas_uv_width==100.f);normal.InitLegacyLayout(false,0,"explicit_hide");assert(!normal.condition_visible);normal.InitLegacyLayout(false,1,"explicit_show");assert(normal.condition_visible);}
 {CUIOp22ScriptDragDropList rotated;rotated.capacity={2,3};rotated.vertical=true;rotated.InitLegacyLayout(true,1,"vertical");auto*cell=new CUICellItem;cell->m_grid_size={1,1};rotated.AddCell(cell);assert(cell->GetGridSize().x==3&&cell->GetGridSize().y==2&&cell->stretched&&rotated.condition_visible&&!rotated.HasRoom());}
 std::puts("PASS exact original script-grid legacy layout model: actual 2x1 battery stretches full 100px UV into 1x1 ddw_what; no arbitrary grid enlargement; explicit hide/show condition and fallback, actual window names, unadjusted grid unchanged, vertical native physical capacity. MODEL ONLY.");
 std::puts("PASS exact scripted native list model: synthetic no live pointer, real force condition flag, grid positions/bounds, duplicate live prevention, grouped insertion in full grid, detached ownership/reinsert, callback selection and removal, external item invalidate + grouped root prune, detached pointer cleared before release. MODEL ONLY.");
}
