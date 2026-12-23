// Exact native setter/upgrade method bodies plus the isolated spawn mass branch.
// Stand-in registry/inventory, not actual IX runtime.
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <limits>
#include <map>
#include <stdexcept>
using u16=std::uint16_t;
#define Msg(...) do{}while(0)
struct CSE_Abstract {virtual ~CSE_Abstract()=default;};
struct CSE_ALifeItem: CSE_Abstract {float m_fMass=16.f;bool m_has_runtime_mass=false;};
struct Registry {std::map<u16,CSE_Abstract*> entries;CSE_Abstract* object(u16 id,bool noassert)const{if(!noassert)throw std::runtime_error("registry query must be safe");auto k=entries.find(id);return k==entries.end()?nullptr:k->second;}};
struct Sim {Registry registry;const Registry& objects()const{return registry;}};
struct Ai {Sim* sim=nullptr;const Sim* get_alife()const{return sim;}} mock_ai;
Ai& ai(){return mock_ai;}
bool sp=true;bool IsGameTypeSingle(){return sp;}
struct ItemObject {u16 id=42;const char* Name()const{return "fixture";}};
struct Inventory {unsigned calculate=0,invalidate=0;void CalcTotalWeight(){calculate++;}void InvalidateState(){invalidate++;}};
struct CInventoryItem {
    float m_weight=16.f; bool m_has_runtime_mass=false;
    Inventory* m_pInventory=nullptr; ItemObject go; float upgrade_delta=2.5f;
    ItemObject& object(){return go;}u16 object_id()const{return go.id;}
    void setWeight(float);bool install_upgrade(const char*);
    bool install_upgrade_impl(const char*,bool test){if(!test)m_weight+=upgrade_delta;return true;}
    void net_Spawn_install_upgrades(){m_weight=18.5f;}
    void spawn_mass(CSE_Abstract* DC){
        m_has_runtime_mass=false;
        if(IsGameTypeSingle()){
            net_Spawn_install_upgrades();
            if(const auto* item=dynamic_cast<const CSE_ALifeItem*>(DC)){
                m_has_runtime_mass=item->m_has_runtime_mass;
                if(m_has_runtime_mass)m_weight=item->m_fMass;
            }
        }
    }
};
#include "client_mass_methods.inc"
void check(bool b,const char* m){if(!b)throw std::runtime_error(m);}
int main(){try{
    Sim sim;mock_ai.sim=&sim;CSE_ALifeItem item;CInventoryItem client;Inventory inv;client.m_pInventory=&inv;
    sim.registry.entries[42]=&item;
    client.setWeight(18.f);
    check(client.m_weight==18&&item.m_fMass==18&&item.m_has_runtime_mass&&client.m_has_runtime_mass&&inv.calculate==1&&inv.invalidate==1,"actual typed sync + immediate cached total");
    CInventoryItem restored;restored.spawn_mass(&item);check(restored.m_weight==18,"runtime override after upgrades, no drift");
    client.install_upgrade("fixture");check(client.m_weight==20.5f&&item.m_fMass==20.5f,"later upgrade sync");
    restored.spawn_mass(&item);check(restored.m_weight==20.5f,"later upgrade roundtrip once");
    item.m_has_runtime_mass=false;
    restored.spawn_mass(&item);check(restored.m_weight==18.5f&&!restored.m_has_runtime_mass,"normal IX upgrades not overwritten");
    restored.setWeight(-3.f);check(restored.m_weight==0&&item.m_fMass==0,"negative clamps");
    client.setWeight(20000.f);check(client.m_weight==10000&&item.m_fMass==10000,"upper clamps");
    client.setWeight(std::numeric_limits<float>::quiet_NaN());check(client.m_weight==10000&&item.m_fMass==10000,"nonfinite rejected before state change");
    sp=false;client.setWeight(12.f);check(client.m_weight==12&&item.m_fMass==10000,"MP vanilla setter unchanged");
    sp=true;sim.registry.entries.clear();client.setWeight(4.f);check(client.m_weight==4&&item.m_fMass==10000,"missing entry cannot touch another object");
    std::cout<<"CLIENT_MASS_LOGIC PASS: synchronous typed mass, actual clamp, cached total, overrides after upgrades, later upgrade roundtrip, MP unchanged, absent registry guard\n";
}catch(const std::exception& e){std::cerr<<"CLIENT_MASS_LOGIC FAIL "<<e.what()<<'\n';return 1;}}