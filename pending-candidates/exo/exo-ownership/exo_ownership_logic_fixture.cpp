// Isolated virtual game equipment ownership logic test; exact staged methods
// with minimal mock engine APIs, NOT real IX link/build/gameplay.
#include <cstdint>
#include <cmath>
#include <vector>
#include <string>
#include <map>
#include <algorithm>
#include <stdexcept>
#include <iostream>
using u16=std::uint16_t; using u32=std::uint32_t;
using shared_str=std::string;
#define Msg(...) do{}while(0)
struct Fvector { float x=1,y=2,z=3; };
struct CGameObject {
    virtual ~CGameObject()=default;
    bool alive=true,local=true,removed=false;
    u16 id=42; shared_str sect;
    CGameObject* parent_ptr=nullptr;
    unsigned destroys=0;
    bool Local()const{return local;}
    bool getDestroy()const{return !alive;}
    bool object_removed()const{return removed;}
    virtual void DestroyObject(){if(!removed){removed=true;++destroys;}}
    const shared_str& cNameSect()const{return sect;}
    u16 ID()const{return id;}
    CGameObject* H_Parent()const{return parent_ptr;}
    Fvector Position()const{return {};}
    struct Location {u32 level_vertex_id()const{return 17;}};
    Location ai_location()const{return {};}
};
CGameObject mock_actor;
CGameObject* current_actor=&mock_actor;
CGameObject* Actor(){return current_actor;}
bool g_pGameLevel=true;
struct CInventoryItem {
    CGameObject* obj=nullptr;
    float charge=0.f;
    CGameObject* cast_game_object(){return obj;}
    float GetCondition()const{return charge;}
};
struct Config {
    std::map<std::string,float> weights{{"acumm",1.25f},{"akkumulytor",2.f},{"ekza_akkumul",3.f}};
    bool section_exist(const char* s){return s&&weights.count(s)!=0;}
    float r_float(const char* s,const char* key){
        if(std::string(key)!="inv_weight")throw std::runtime_error("wrong config key");
        return weights.at(s);
    }
} config;
Config* pSettings=&config;
struct HUD_SOUND_ITEM {
    unsigned stop=0,play=0;
    static void StopSound(HUD_SOUND_ITEM& s){++s.stop;}
    static void PlaySound(HUD_SOUND_ITEM& s,const Fvector&,const CGameObject*,bool hud){
        if(!hud)throw std::runtime_error("not HUD");
        ++s.play;
    }
};
struct CSE_ALifeInventoryItem {float m_fCondition=0.f;};
struct NET_Packet {
    std::string section; float charge=-1.f;u16 parent=0xffff;u32 vertex=0;
};
struct CSE_Abstract {
    CSE_ALifeInventoryItem item;
    bool typed=true; std::string section;u16 parent=0xffff;u32 vertex=0;
    CSE_ALifeInventoryItem* cast_inventory_item(){return typed?&item:nullptr;}
    void Spawn_Write(NET_Packet& p,bool local){
        if(!local)throw std::runtime_error("not local");
        p.section=section;p.charge=item.m_fCondition;p.parent=parent;p.vertex=vertex;
    }
};
unsigned temp_creates=0,temp_destroys=0;
void F_entity_Destroy(CSE_Abstract*& p){delete p;p=nullptr;++temp_destroys;}
bool net_flags(bool guaranteed){return guaranteed;}
struct TestLevel {
    std::vector<NET_Packet> spawned;
    bool next_typed=true;
    CSE_Abstract* spawn_item(const char* s,const Fvector&,u32 vertex,u16 parent,bool return_item){
        if(!return_item)throw std::runtime_error("not detached");
        ++temp_creates;
        auto* p=new CSE_Abstract;
        p->typed=next_typed;next_typed=true;p->section=s;p->vertex=vertex;p->parent=parent;
        return p;
    }
    void Send(const NET_Packet& p,bool guaranteed){
        if(!guaranteed)throw std::runtime_error("not reliable");
        spawned.push_back(p);
    }
} level;
TestLevel& Level(){return level;}
class CExoOutfit final: public CGameObject {
public:
    shared_str m_battery_section;
    float m_battery_charge=0.f,weight=16.f;
    std::vector<shared_str> accepted{"acumm","akkumulytor"};
    HUD_SOUND_ITEM m_snd_accum_attach,m_snd_accum_detach;
    unsigned syncs=0;
    std::string synced_section;
    float synced_charge=0.f;
    bool HasInstalledBattery()const{return !m_battery_section.empty();}
    bool AcceptsBatterySection(const shared_str& s)const{
        return std::find(accepted.begin(),accepted.end(),s)!=accepted.end();
    }
    float Weight()const{return weight;}
    void setWeight(float v){weight=v;}
    void SyncBatteryStateToServer()const{
        auto* self=const_cast<CExoOutfit*>(this);++self->syncs;self->synced_section=m_battery_section;
        self->synced_charge=m_battery_charge;
    }
    void PlayBatterySound(HUD_SOUND_ITEM&)const;
    bool DischargeBattery(bool);
    bool AttachBatteryItem(CInventoryItem*);
    bool SetBatteryCharge(const char*,float);
    void UpdateBatteryCharge(float);
};
#include "ownership_methods_from_candidate.inc"
void check(bool b,const char* m){if(!b)throw std::runtime_error(m);}
bool close(float a,float b){return std::fabs(a-b)<0.00001f;}
int main(){
    try{
        mock_actor.id=1;
        CGameObject bag_owner;bag_owner.id=17;
        CExoOutfit exo;exo.parent_ptr=&bag_owner;
        CGameObject a,b,wrong;
        a.sect="acumm";b.sect="akkumulytor";wrong.sect="ekza_akkumul";
        CInventoryItem ca{&a,0.42f},cb{&b,0.81f},cw{&wrong,0.9f};
        check(exo.AttachBatteryItem(&ca) && a.destroys==1 && a.object_removed() &&
            exo.m_battery_section=="acumm" && close(exo.m_battery_charge,0.42f) &&
            close(exo.Weight(),17.25f) && level.spawned.empty(),"physical install");
        check(!exo.AttachBatteryItem(&ca) && a.destroys==1 && level.spawned.empty(),"same pending item cannot duplicate");
        check(!exo.AttachBatteryItem(&cw) && !wrong.object_removed() && level.spawned.empty() &&
            exo.m_battery_section=="acumm","wrong physical allowlist does not eject installed");
        check(exo.AttachBatteryItem(&cb) && b.destroys==1 &&
            level.spawned.size()==1 && level.spawned[0].section=="acumm" &&
            close(level.spawned[0].charge,0.42f) && level.spawned[0].parent==17 &&
            level.spawned[0].vertex==17 && close(exo.Weight(),18.f),"replace real battery exactly once");
        check(exo.DischargeBattery(true) && level.spawned.size()==2 &&
            level.spawned[1].section=="akkumulytor" && close(level.spawned[1].charge,0.81f)
            && !exo.HasInstalledBattery() && exo.m_battery_charge==0.f &&
            close(exo.Weight(),16.f) && temp_creates==temp_destroys,"true discharge inverse");
        check(exo.DischargeBattery(true)&&level.spawned.size()==2,"true empty discharge does not spawn");
        // Script transfer checks config existence, not physical allowlist.
        check(exo.SetBatteryCharge("ekza_akkumul",0.31f)&&exo.m_battery_section=="ekza_akkumul" &&
            close(exo.Weight(),16.f) && close(exo.synced_charge,0.31f),"configured script setter bypasses physical allowlist, no weight add");
        exo.UpdateBatteryCharge(2.f);check(close(exo.m_battery_charge,1.f),"delta clamps top");
        exo.UpdateBatteryCharge(-2.f);check(exo.HasInstalledBattery() && close(exo.m_battery_charge,0.f),"installed depleted");
        check(!exo.SetBatteryCharge("not_configured",0.5f) && exo.HasInstalledBattery() &&
            level.spawned.size()==2,"bad set preserves battery");
        check(!exo.SetBatteryCharge(nullptr,0.5f) && exo.HasInstalledBattery(),"nil setter cannot invent item");
        current_actor=nullptr;
        check(!exo.DischargeBattery(true) && exo.HasInstalledBattery() && level.spawned.size()==2,"no actor preserves battery");
        current_actor=&mock_actor;
        level.next_typed=false;
        check(!exo.DischargeBattery(true)&&exo.HasInstalledBattery()&&temp_creates==temp_destroys &&
            level.spawned.size()==2,"wrong detached type leaves installed state");
        check(exo.DischargeBattery(false)&&!exo.HasInstalledBattery()&&close(exo.Weight(),16.f) &&
            level.spawned.size()==2&&exo.synced_section.empty()&&exo.synced_charge==0.f,"storage false clears state no spawn or weight change");
        // Physical false discharge leaves weight as observed in original (storage path).
        CExoOutfit exo2; CGameObject c;c.sect="acumm"; CInventoryItem cc{&c,0.5f};
        check(exo2.AttachBatteryItem(&cc)&&close(exo2.Weight(),17.25f)&&
            exo2.DischargeBattery(false)&&close(exo2.Weight(),17.25f)&&level.spawned.size()==2,"original false-discharge weight behavior");
        // Parent absent -> actor fallback for normal true eject.
        CExoOutfit exo3;
        check(exo3.SetBatteryCharge("acumm",0.55f)&&exo3.DischargeBattery(true)&&
            level.spawned.size()==3&&level.spawned.back().parent==mock_actor.ID()&&
            close(level.spawned.back().charge,0.55f),"actor fallback");
        check(temp_creates==temp_destroys,"all detached entities freed");
        std::cout<<"EXO_OWNERSHIP_LOGIC PASS: physical consumption/replace/eject, no duplicate, storage false, script config-vs-allowlist, charge clamp, error preservation, parent fallback, sound/sync hooks\n";
    }catch(const std::exception& e){std::cerr<<"EXO_OWNERSHIP_LOGIC FAIL "<<e.what()<<'\n';return 1;}
}
