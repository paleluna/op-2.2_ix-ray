
// Actual setter/exposure excerpts with stand-in registry/inventory/condition; no IX link.
#include <cmath>
#include <cstdint>
#include <iostream>
#include <limits>
#include <map>
#include <stdexcept>
#include <vector>
using u16=std::uint16_t;
#define Msg(...) do{}while(0)
struct CSE_Abstract{virtual ~CSE_Abstract()=default;};
struct CSE_ALifeItem:CSE_Abstract{float m_inventory_radiation=0.f;};
struct Registry{std::map<u16,CSE_Abstract*>entries;CSE_Abstract* object(u16 id,bool noassert)const{if(!noassert)throw std::runtime_error("asserting registry");auto p=entries.find(id);return p==entries.end()?nullptr:p->second;}};
struct Sim{Registry registry;const Registry& objects()const{return registry;}};
struct Ai{Sim*sim=nullptr;const Sim*get_alife()const{return sim;}} mock_ai;Ai&ai(){return mock_ai;}
bool sp=true;bool IsGameTypeSingle(){return sp;}
struct Obj{u16 id=42;const char*Name()const{return "fixture";}};
struct CInventoryItem{float m_inventory_radiation=0.f;Obj go;Obj&object(){return go;}u16 object_id()const{return go.id;}float InventoryRadiation()const{return m_inventory_radiation;}void SetInventoryRadiation(float);};
using PIItem=CInventoryItem*;
struct Inventory{std::vector<PIItem>m_all;};
struct Condition{std::vector<float>calls;void ChangeRadiation(float n){calls.push_back(n);}};
struct Actor{Inventory inv;Condition cond;Inventory&inventory(){return inv;}Condition&conditions(){return cond;}void apply_exposure(float);};
#include "radiation_client_methods.inc"
void check(bool b,const char*msg){if(!b)throw std::runtime_error(msg);}
int main(){try{
 Sim sim;mock_ai.sim=&sim;CSE_ALifeItem persisted;CSE_Abstract wrong;CInventoryItem positive,negative,zero,foreign;
 positive.go.id=1;negative.go.id=2;zero.go.id=3;foreign.go.id=7;sim.registry.entries[1]=&persisted;sim.registry.entries[7]=&wrong;
 positive.SetInventoryRadiation(.09f);check(positive.InventoryRadiation()==.09f&&persisted.m_inventory_radiation==.09f,"positive actual CSE sync");
 positive.SetInventoryRadiation(-.025f);check(positive.InventoryRadiation()==-.025f&&persisted.m_inventory_radiation==-.025f,"negative not clamped");
 positive.SetInventoryRadiation(std::numeric_limits<float>::quiet_NaN());check(positive.InventoryRadiation()==-.025f&&persisted.m_inventory_radiation==-.025f,"NaN rejected");
 positive.SetInventoryRadiation(.025f);negative.SetInventoryRadiation(-.002f);foreign.SetInventoryRadiation(.9f);zero.SetInventoryRadiation(0);
 Actor actor;actor.inv.m_all={&positive,&negative,&zero,nullptr};actor.apply_exposure(.15f);
 check(actor.cond.calls.size()==2&&actor.cond.calls[0]==.025f*.15f&&actor.cond.calls[1]==-.002f*.15f,"exact signed exposure each owned item; zero/foreign excluded");
 positive.SetInventoryRadiation(0.f);actor.inv.m_all.erase(actor.inv.m_all.begin()+1);actor.cond.calls.clear();actor.apply_exposure(.25f);check(actor.cond.calls.empty()&&persisted.m_inventory_radiation==0.f,"zero/remove immediately excludes item");
 sp=false;positive.SetInventoryRadiation(.4f);actor.apply_exposure(1.f);check(actor.cond.calls.empty()&&persisted.m_inventory_radiation==0.f,"MP no SP persistence/exposure");
 std::cout<<"RADIATION_CLIENT_LOGIC PASS: signed setter, typed same-callback CSE sync, nonfinite reject, owned-only signed exposure, zero/remove, SP-only exposure\n";
}catch(const std::exception&e){std::cerr<<"RADIATION_CLIENT_LOGIC FAIL "<<e.what()<<'\n';return 1;}}
