
#ifdef NDEBUG
#undef NDEBUG
#endif
#include <cassert>
#include <cstdio>
#include <cstdint>
#include <cstring>
using u16=uint16_t;
enum{GEG_OP22_PLAYER_ITEM_USE_ONLY=72};
static bool single=true;
bool IsGameTypeSingle(){return single;}
struct NET_Packet{u16 type=0,recipient=0,payload=0;void w_u16(u16 id){payload=id;}void r_u16(u16&id){id=payload;}};
struct Inventory{};
struct CInventoryItem;
struct CGameObject;
struct CObject{bool destroyed=false;CObject*parent=nullptr;CGameObject*game=nullptr;bool getDestroy(){return destroyed;}CObject*H_Parent(){return parent;}CGameObject*cast_game_object(){return game;}};
struct CGameObject:CObject{CInventoryItem*item=nullptr;u16 id=90;u16 ID(){return id;}CInventoryItem*cast_inventory_item(){return item;}CGameObject*lua_game_object(){return this;}static int sent;static NET_Packet last;static void u_EventGen(NET_Packet&p,u16 type,u16 recipient){p.type=type;p.recipient=recipient;}static void u_EventSend(NET_Packet&p){last=p;++sent;}};
int CGameObject::sent=0;NET_Packet CGameObject::last;
struct CInventoryItem{bool only=false,useful=true;u16 owner=1;CGameObject obj;Inventory*m_pInventory=nullptr;float mass=2.f,condition=.61f;int portions=3;bool Op22UseOnly(){return only;}u16 parent_id(){return owner;}CGameObject&object(){return obj;}bool Useful(){return useful;}};using PIItem=CInventoryItem*;
struct GameObject{enum{eUseObject};};
struct LevelType{struct{CObject*found=nullptr;CObject*net_Find(u16 id){return (id==90)?found:nullptr;}}Objects;}level;
LevelType&Level(){return level;}
struct Actor:CObject{bool alive=true;Inventory inv;int calls=0;CGameObject*called=nullptr;bool g_Alive(){return alive;}Inventory&inventory(){return inv;}struct Fun{Actor*actor;void operator()(CGameObject*x){++actor->calls;actor->called=x;}};Fun callback(int id){assert(id==GameObject::eUseObject);return {this};}
 void Event(NET_Packet P){u16 id=0;switch(P.type){
    case GEG_OP22_PLAYER_ITEM_USE_ONLY:
    {
        P.r_u16(id);
        if(!IsGameTypeSingle() || !g_Alive()) break;
        CObject* obj=Level().Objects.net_Find(id);
        if(!obj || obj->getDestroy() || obj->H_Parent()!=this) break;
        CGameObject* game_object=obj->cast_game_object();
        CInventoryItem* item=game_object?game_object->cast_inventory_item():nullptr;
        if(!item || !item->Op22UseOnly() || item->m_pInventory!=&inventory()) break;
        // Original OP CActor::OnEvent case 0x35 invoked actor callback.use_object only;
        // unlike eat, no UseBy, condition/portion decrement, removal, or inventory move.
        callback(GameObject::eUseObject)(game_object->lua_game_object());
        break;
    }

 default:break;}}};
struct Server{struct Client{u16 ID=5;}client,*SV_Client=&client;int sent=0;NET_Packet received;int net_flags(bool a,bool b){assert(a&&b);return 3;}void SendTo(u16 id,NET_Packet P,int flags){assert(id==5&&flags==3);++sent;received=P;}
 void Event(NET_Packet P){switch(P.type){
        case GEG_OP22_PLAYER_ITEM_USE_ONLY:
        {
            // Single-player only; the destination actor revalidates exact item ownership.
            if(IsGameTypeSingle() && SV_Client)
                SendTo(SV_Client->ID, P, net_flags(true, true));
        }
        break;

 default:break;}}};
struct Owner{u16 id=1;u16 object_id(){return id;}};
struct Menu{Owner owner,*current=&owner;int clears=0,snd=0,normal=0;enum{eItemUse};Owner*GetInventoryOwner(){return current;}void PlaySnd(int item){assert(item==eItemUse);++snd;}void clear_highlight_lists(){++clears;}
 void SendEvent_Item_Eat(PIItem pItem,u16 recipient){
    if(pItem && pItem->Op22UseOnly())
    {
        if(!IsGameTypeSingle() || pItem->parent_id()!=recipient)
            return;
        NET_Packet event;
        CGameObject::u_EventGen(event, GEG_OP22_PLAYER_ITEM_USE_ONLY, recipient);
        event.w_u16(pItem->object().ID());
        CGameObject::u_EventSend(event);
        clear_highlight_lists();
        return;
    }

 ++normal;}
 bool TryUse(PIItem item){
    if (!item) return false;
    if (item->Op22UseOnly())
    {
        if (!IsGameTypeSingle() || !GetInventoryOwner() || item->parent_id() != GetInventoryOwner()->object_id() || !item->Useful())
            return false;
        SendEvent_Item_Eat(item, GetInventoryOwner()->object_id());
        PlaySnd(eItemUse);
        return true;
    }


 ++normal;return false;}
 const char*prop(PIItem item){const char* act_str=nullptr;const char*section_name="sample";
#define READ_IF_EXISTS(...) "stock_default_use_text"
act_str = item->Op22UseOnly() && IsGameTypeSingle() ? "st_use" : READ_IF_EXISTS(pSettings, r_string, section_name, "default_use_text", 0);
 return act_str;}
};
int main(){
 Actor actor;CInventoryItem item;item.only=true;item.m_pInventory=&actor.inv;item.obj.parent=&actor;item.obj.game=&item.obj;item.obj.item=&item;level.Objects.found=&item.obj;Menu menu;Server server;
 assert(menu.TryUse(&item));assert(menu.clears==1&&menu.snd==1&&menu.normal==0&&CGameObject::sent==1);auto p=CGameObject::last;assert(p.type==72&&p.recipient==1&&p.payload==90);
 server.Event(p);assert(server.sent==1&&server.received.payload==90&&server.received.type==72);actor.Event(server.received);assert(actor.calls==1&&actor.called==&item.obj&&item.mass==2.f&&item.condition==.61f&&item.portions==3&&item.obj.parent==&actor&&item.m_pInventory==&actor.inv);
 single=false;assert(!menu.TryUse(&item));menu.SendEvent_Item_Eat(&item,1);server.Event(p);actor.Event(p);assert(CGameObject::sent==1&&server.sent==1&&actor.calls==1);single=true;
 menu.current=nullptr;assert(!menu.TryUse(&item));menu.current=&menu.owner;item.owner=7;assert(!menu.TryUse(&item));menu.SendEvent_Item_Eat(&item,1);item.owner=1;item.useful=false;assert(!menu.TryUse(&item));item.useful=true;assert(!menu.TryUse(nullptr));
 server.SV_Client=nullptr;server.Event(p);assert(server.sent==1);server.SV_Client=&server.client;
 actor.alive=false;actor.Event(p);actor.alive=true;level.Objects.found=nullptr;actor.Event(p);level.Objects.found=&item.obj;item.obj.destroyed=true;actor.Event(p);item.obj.destroyed=false;item.obj.parent=nullptr;actor.Event(p);item.obj.parent=&actor;item.obj.game=nullptr;actor.Event(p);item.obj.game=&item.obj;item.obj.item=nullptr;actor.Event(p);item.obj.item=&item;item.only=false;actor.Event(p);item.only=true;item.m_pInventory=nullptr;actor.Event(p);item.m_pInventory=&actor.inv;assert(actor.calls==1);
 p.payload=89;actor.Event(p);assert(actor.calls==1);p.payload=90;actor.Event(p);assert(actor.calls==2);
 assert(std::strcmp(menu.prop(&item),"st_use")==0);item.only=false;assert(std::strcmp(menu.prop(&item),"stock_default_use_text")==0);assert(!menu.TryUse(&item)&&menu.normal==1);menu.SendEvent_Item_Eat(&item,1);assert(menu.normal==2&&CGameObject::sent==1);
 std::puts("PASS exact extracted actor/menu/server/native event 72 model: actual-owner/SP/lifetime/usefulness rejection, callback-only no consumption/movement, ordinary eat branch unchanged, repeated valid uses. MODEL ONLY.");
}
