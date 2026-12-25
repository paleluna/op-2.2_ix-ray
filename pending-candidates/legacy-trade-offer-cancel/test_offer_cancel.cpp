#include <algorithm>
#include <vector>
#include <cassert>
#include <cstdio>
using u16=unsigned short;
constexpr int NO_ACTIVE_SLOT=0,mmTrade=1,mmInventory=2;
struct CInventory;
struct Item {u16 parent=1,slot=1;int place=1; CInventory* m_pInventory=nullptr; int parent_id()const{return parent;}u16 CurrSlot()const{return slot;} };
using PIItem=Item*;
struct CInventory {
  std::vector<PIItem> m_all,m_belt,m_ruck,slots=std::vector<PIItem>(16,nullptr);
  int writes=0;bool InSlot(PIItem i){return i->place==1;}bool InBelt(PIItem i){return i->place==2;}bool InRuck(PIItem i){return i->place==3;}
  u16 LastSlot()const{return 15;}PIItem ItemFromSlot(u16 s){return slots[s];}
};
struct CInventoryOwner {CInventory inv;int money=510;u16 object_id(){return 1;} CInventory& inventory(){return inv;}};
struct CUIDragDropListEx;
struct CUICellItem {void* m_pData; CUIDragDropListEx* owner=nullptr;CUIDragDropListEx* OwnerList(){return owner;}};
struct Drag {CUIDragDropListEx* back;CUIDragDropListEx* BackList(){return back;}};
struct CUIDragDropListEx {
 static Drag* m_drag_item;std::vector<CUICellItem*> cells;bool grow=true;CUICellItem* swapCell=nullptr; CUICellItem* badCell=nullptr;int removed=0,inserted=0;
 bool IsAutoGrow(){return grow;}int GetDragItemPosition(){return 7;}
 void SetItem(CUICellItem* c){cells.push_back(c);c->owner=this;++inserted;}void SetItem(CUICellItem* c,int xy){assert(xy==7);SetItem(c);}
 CUICellItem* RemoveItem(CUICellItem* c,bool force){assert(!force);++removed;auto p=std::find(cells.begin(),cells.end(),c);assert(p!=cells.end());if(badCell){cells.erase(p);badCell->owner=nullptr;return badCell;}if(swapCell){std::swap(swapCell->m_pData,c->m_pData);auto q=std::find(cells.begin(),cells.end(),swapCell);assert(q!=cells.end());cells.erase(q);swapCell->owner=nullptr;return swapCell;}cells.erase(p);c->owner=nullptr;return c;}
};
Drag* CUIDragDropListEx::m_drag_item=nullptr;
bool FindItemInList(CUIDragDropListEx*l,PIItem i,CUICellItem*&out){for(auto*c:l->cells)if(c->m_pData==i){out=c;return true;}return false;}
struct Settings {bool present=true,value=true;bool line_exist(const char*,const char*){return present;}bool r_bool(const char*,const char*){return value;}} setting;
Settings* pSettings=&setting;
bool single=true;bool IsGameTypeSingle(){return single;}
struct CUIActorMenuBase {virtual ~CUIActorMenuBase()=default;int m_currMenuMode=mmTrade;CUIDragDropListEx offer,bag,other;CInventoryOwner owner;bool ownerExists=true,partner=true,invbox=false,move=true;int stock=0,prices=0,colors=0;bool red=false;
 CUIDragDropListEx* GetTradeActorList(){return &offer;} CUIDragDropListEx* GetTradeActorBagList(){return &bag;} CInventoryOwner* GetInventoryOwner(){return ownerExists?&owner:nullptr;}
 bool GetPartner(){return partner;}bool GetInvBox(){return invbox;}bool CanMoveToPartner(PIItem){return move;} void ColorizeItem(CUICellItem* c,bool b){assert(c->owner==&bag);++colors;red=b;}void UpdatePrices(){++prices;}
 bool ToBag(CUICellItem*,bool);
};
struct CUITradeWnd:CUIActorMenuBase{};
#include "body.inc"
struct Context {CUITradeWnd w;Item i;CUICellItem c{&i};Context(int place=1){setting.present=setting.value=true;pSettings=&setting;single=true;CUIDragDropListEx::m_drag_item=nullptr;i.place=place;i.m_pInventory=&w.owner.inv;w.owner.inv.m_all.push_back(&i);if(place==1)w.owner.inv.slots[1]=&i;if(place==2)w.owner.inv.m_belt.push_back(&i);if(place==3)w.owner.inv.m_ruck.push_back(&i);w.offer.SetItem(&c);}};
int main(){int cases=0;
 for(int place:{1,2,3})for(bool drag:{false,true}){Context x(place);Drag d{&x.w.bag};if(drag)CUIDragDropListEx::m_drag_item=&d;int before=x.w.owner.money;assert(x.w.ToBag(&x.c,drag));assert(x.w.offer.cells.empty()&&x.w.bag.cells.size()==1&&x.w.bag.cells[0]->m_pData==&x.i&&x.i.place==place&&x.i.parent==1&&x.w.owner.money==before&&x.w.owner.inv.writes==0&&x.w.prices==1&&x.w.colors==1&&x.w.stock==0);cases++;}
 for(int c=0;c<11;c++){Context x;switch(c){case 0:x.i.parent=2;break;case 1:x.i.m_pInventory=nullptr;break;case 2:x.w.owner.inv.m_all.clear();break;case 3:x.w.owner.inv.slots[1]=nullptr;break;case 4:x.i.slot=0;break;case 5:x.i.slot=16;break;case 6:x.w.ownerExists=false;break;case 7:x.w.partner=false;break;case 8:x.w.invbox=true;break;case 9:x.w.bag.grow=false;break;case 10:x.w.offer.cells.clear();break;}assert(!x.w.ToBag(&x.c,false));assert(x.w.offer.removed==0&&x.w.bag.cells.empty()&&x.w.prices==0&&x.w.stock==0);cases++;}
 {Context x(3);x.w.owner.inv.m_ruck.clear();assert(!x.w.ToBag(&x.c,false));cases++;}
 {Context x(2);x.w.owner.inv.m_belt.clear();assert(!x.w.ToBag(&x.c,false));cases++;}
 {Context x;CUICellItem duplicate{&x.i};x.w.bag.SetItem(&duplicate);assert(!x.w.ToBag(&x.c,false)&&x.w.offer.removed==0);cases++;}
 {Context x;Drag d{&x.w.other};CUIDragDropListEx::m_drag_item=&d;assert(!x.w.ToBag(&x.c,true)&&x.w.offer.removed==0);cases++;}
 {Context x;assert(!x.w.ToBag(&x.c,true)&&x.w.offer.removed==0);cases++;}
 for(int c=0;c<6;c++){Context x;switch(c){case 0:setting.present=false;break;case 1:setting.value=false;break;case 2:pSettings=nullptr;break;case 3:single=false;break;case 4:x.w.m_currMenuMode=mmInventory;break;case 5:x.c.owner=&x.w.other;break;}assert(!x.w.ToBag(&x.c,false)&&x.w.stock==1&&x.w.offer.removed==0);cases++;}
 {Context x;CUIActorMenuBase modern;assert(!modern.ToBag(&x.c,false)&&modern.stock==1);cases++;}
 {Context x;Item child;child.place=3;child.m_pInventory=&x.w.owner.inv;x.w.owner.inv.m_all.push_back(&child);x.w.owner.inv.m_ruck.push_back(&child);CUICellItem cc{&child};x.w.offer.SetItem(&cc);x.w.offer.swapCell=&cc;assert(x.w.ToBag(&x.c,false));assert(x.w.offer.cells.size()==1&&x.w.offer.cells[0]->m_pData==&child&&x.w.bag.cells.size()==1&&x.w.bag.cells[0]->m_pData==&x.i&&x.i.place==1&&child.place==3);cases++;}
 {Context x;x.w.move=false;assert(x.w.ToBag(&x.c,false)&&x.w.red&&x.w.prices==1);cases++;}
 printf("PASS %d actual extracted compatibility branch model cases; no inventory/money writes\n",cases);
}
