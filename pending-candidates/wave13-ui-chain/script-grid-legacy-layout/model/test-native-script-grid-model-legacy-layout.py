#!/usr/bin/env python3
"""Independent exact candidate scripted-grid ownership/event model. Not native engine compile."""
from pathlib import Path
import argparse,hashlib,json
p=argparse.ArgumentParser();p.add_argument('--candidate',type=Path,required=True);p.add_argument('--output',type=Path,required=True);p.add_argument('--guard',type=Path,required=True);p.add_argument('--layout',type=Path,required=True);p.add_argument('--game-root',type=Path,required=True);a=p.parse_args();m=json.loads((a.candidate/'NATIVE_SCRIPT_GRID_CORE.json').read_text());rel='src/xrGame/ScriptXMLInit.cpp';b=(a.candidate/'candidate'/rel).read_bytes();assert hashlib.sha256(b).hexdigest()==next(x['after_sha256'] for x in m['files'] if x['file']==rel);s=b.decode('latin1').replace('\r\n','\n')
layout_manifest=json.loads((a.layout/'NATIVE_SCRIPT_GRID_LEGACY_LAYOUT.json').read_text()); layout_cpp=(a.layout/'candidate'/rel).read_bytes();assert hashlib.sha256(layout_cpp).hexdigest()==next(x['after_sha256'] for x in layout_manifest['files'] if x['file']==rel);s=layout_cpp.decode('latin1').replace('\r\n','\n')
header_rel='src/xrGame/ui/UICellItem.h';header=(a.layout/'candidate'/header_rel).read_bytes();assert hashlib.sha256(header).hexdigest()==next(x['after_sha256'] for x in layout_manifest['files'] if x['file']==header_rel);header=header.decode('latin1').replace('\r\n','\n');start_geo=header.index('    void Op22AdjustScriptCellGeometry');end_geo=header.index('\n    }',start_geo)+len('\n    }');geometry=header[start_geo:end_geo];assert 'm_grid_size=size;' in geometry and 'SetStretchTexture(true);' in geometry and 'SetTextureRect' not in geometry
start=s.index('class CUIOp22ScriptDragDropList final');end=s.index('\nnamespace\n{\nvoid ScriptSelectCell',start);body=s[start:end]
import xml.etree.ElementTree as ET
for name in ('charger_viewer.xml','charger_viewer_16.xml','charger_viewer_21.xml'):
 root=ET.parse(a.game_root/'gamedata/configs/ui'/name).getroot(); rows={x.attrib.get('window_name'):x.attrib for x in root.iter() if x.attrib.get('window_name') in ('ddw_what','ddw_than','ddt_what','ddt_than')};assert set(rows)=={'ddw_what','ddw_than','ddt_what','ddt_than'};assert rows['ddw_what']['cols_num']==rows['ddw_what']['rows_num']==rows['ddw_what']['adjust_cells']=='1' and rows['ddw_what']['show_condition_bar']=='0';assert all(rows[n]['show_condition_bar']=='1' and rows[n]['adjust_cells']=='0' for n in ('ddw_than','ddt_what','ddt_than'))
print('actual three charger XML layouts pinned: ddw_what 1x1 adjust=1 condition=0; others condition=1 adjust=0')
life=s[s.index("namespace\n{\n// Only real cells created by this scripted bridge"):s.index("namespace\n{\nclass CUIOp22SectionCell")]; inv=(a.candidate/"candidate/src/xrGame/inventory_item.cpp").read_text(encoding="latin1"); assert inv.index("Op22InvalidateScriptGridInventoryItem(this)")<inv.index("delete_data(m_net_updateData)",inv.index("CInventoryItem::~CInventoryItem()"))
guard_recs=json.loads((a.guard/'NATIVE_SCRIPT_GRID_TOMBSTONE_GUARD.json').read_text());guard_rel='src/xrGame/ui/UICellCustomItems.cpp';g=(a.guard/'candidate'/guard_rel).read_bytes();assert hashlib.sha256(g).hexdigest()==guard_recs['files'][0]['after_sha256'];g=g.decode('latin1').replace('\r\n','\n')
helper=g[g.index('bool CUIInventoryCellItem::IsHelper ()'):g.index('void CUIInventoryCellItem::SetIsHelper')]
invtext=g[g.index('void CUIInventoryCellItem::UpdateItemText()'):g.index('CUIAmmoCellItem::CUIAmmoCellItem')]
ammo=g[g.index('u32 CUIAmmoCellItem::CalculateAmmoCount()'):g.index('void CUIAmmoCellItem::UpdateItemText()')]
cell=(a.candidate/'candidate/src/xrGame/ui/UICellItem.cpp').read_text(encoding='latin1');pop=cell[cell.index('CUICellItem* CUICellItem::PopChild'):cell.index('bool CUICellItem::HasChild')]
assert 'if(m_op22_script_owned && !object()) return true;' in helper and 'UpdateItemText' in pop and 'IsHelper()' in ammo
base=r'''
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
struct CUICellItem:CUIWindow{static CUICellItem*m_mouse_selected_item;CUIDragDropListEx*owner=nullptr;bool m_selected=false,m_select_armament=false,mark=false,m_op22_force_condition=false,m_op22_script_owned=false,autoDelete=false;void*m_pData=nullptr;std::string section="display",guid="test";Ivector2 m_grid_size{1,1};int ExtraGridWidth=0;bool stretched=false;float atlas_uv_width=100.f;void SetStretchTexture(bool v){stretched=v;} /*INSERT_GEOMETRY*/std::vector<CUICellItem*> m_childs; struct Text{void Show(bool){};void SetText(const char*){}};Text*m_text=nullptr;std::string countText;void SetText(const char*p){countText=p?p:"";} virtual bool IsHelper(){return false;}virtual void UpdateItemText(){};void SetOwnerList(CUIDragDropListEx*p){owner=p;}CUICellItem*PopChild(CUICellItem*needed);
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
'''
# Access the exact protected native event handlers in this MODEL only; no production code changed.
body=body.replace('protected:\n    void OnItemSelected','public:\n    void OnItemSelected')
tests=r'''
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
'''
base=base.replace('/*INSERT_GEOMETRY*/',geometry)
a.output.mkdir(parents=True,exist_ok=False);(a.output/'main.cpp').write_text(base+helper+invtext+ammo+pop+life+body+'\n'+tests,encoding='utf-8');(a.output/'CMakeLists.txt').write_text('cmake_minimum_required(VERSION 3.20)\nproject(op22_script_grid_model LANGUAGES CXX)\nadd_executable(op22_script_grid_model main.cpp)\nset_property(TARGET op22_script_grid_model PROPERTY CXX_STANDARD 17)\n',encoding='ascii');print('exact staged native script list extracted')
