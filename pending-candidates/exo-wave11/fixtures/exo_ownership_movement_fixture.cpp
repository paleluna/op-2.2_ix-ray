// Isolated virtual game equipment ownership logic test; exact staged methods
// with minimal mock engine APIs, NOT real IX link/build/gameplay.
#include <cstdint>
#include <cmath>
#include <cstring>
#include <limits>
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
struct CActor: CGameObject {struct Conditions {float power=1.f;void ChangePower(float v){power+=v;}} state;Conditions& conditions(){return state;}};
CActor mock_actor;
CActor* current_actor=&mock_actor;
CActor* Actor(){return current_actor;}
bool g_pGameLevel=true;
bool IsGameTypeSingle(){return true;}
int bag=0, foreign_bag=0;
namespace ACTOR_DEFS {constexpr u32 mcFall=1u<<8,mcLanding=1u<<9,mcLanding2=1u<<10;}
struct CInventoryItem {
    CGameObject* obj=nullptr;
    float charge=0.f;
    int* m_pInventory=&bag;
    bool helper=false;
    bool is_helper_item()const{return helper;}
    CGameObject* cast_game_object(){return obj;}
    float GetCondition()const{return charge;}
};
struct Config {
    std::map<std::string,float> weights{{"acumm",1.25f},{"akkumulytor",2.f},{"ekza_akkumul",3.f},{"world_zone",4.f},{"unknown_class",5.f},{"missing_cost",1.f},{"long_class",1.f},{"nan_mass",std::numeric_limits<float>::quiet_NaN()}};
    bool section_exist(const char* s){return s&&(weights.count(s)!=0||std::string(s)=="missing_weight");}
    bool line_exist(const char* section,const char* key){return section_exist(section)&&!(std::string(section)=="missing_weight"&&std::string(key)=="inv_weight")&&!(std::string(section)=="missing_cost"&&std::string(key)=="cost");}
    const char* r_string(const char* s,const char* key){if(std::string(key)!="class")throw std::runtime_error("wrong class key");return std::string(s)=="long_class"?"TOO_LONG_CLSID":"II_ATTCH";}
    int r_clsid(const char* s,const char*){return std::string(s)=="world_zone"?2:std::string(s)=="unknown_class"?3:1;}
    float r_float(const char* s,const char* key){
        if(std::string(key)!="inv_weight")throw std::runtime_error("wrong config key");
        return weights.at(s);
    }
} config;
Config* pSettings=&config;
size_t xr_strlen(const char* s){return std::strlen(s);}
struct Factory {bool IsNativeInventoryClass(int clsid) const{return clsid==1;}} factory;
const Factory& object_factory(){return factory;}
struct HUD_SOUND_ITEM {
    unsigned stop=0,play=0;
    static void StopSound(HUD_SOUND_ITEM& s){++s.stop;}
    static void PlaySound(HUD_SOUND_ITEM& s,const Fvector&,const CGameObject*,bool hud){
        if(!hud)throw std::runtime_error("not HUD");
        ++s.play;
    }
};
struct NET_Packet {
    std::string section; float charge=-1.f;u16 parent=0xffff;u32 vertex=0;
};
struct CSE_Abstract {
    virtual ~CSE_Abstract()=default;
    std::string section;u16 parent=0xffff;u32 vertex=0;
    virtual void Spawn_Write(NET_Packet&,bool){throw std::runtime_error("noninventory send attempted");}
};
struct CSE_ALifeItem:CSE_Abstract {
    float m_fCondition=0.f;
    void Spawn_Write(NET_Packet& p,bool local)override{
        if(!local)throw std::runtime_error("not local");
        p.section=section;p.charge=m_fCondition;p.parent=parent;p.vertex=vertex;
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
        CSE_Abstract* p=next_typed?static_cast<CSE_Abstract*>(new CSE_ALifeItem):new CSE_Abstract;
        next_typed=true;p->section=s;p->vertex=vertex;p->parent=parent;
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
    float m_battery_charge=0.f,fixture_mass=16.f;
    float m_discharge_moving=.1f,m_discharge_sprint=.05f,m_discharge_jump=.075f,condition=1.f;
    int* m_pInventory=&bag;
    bool is_helper_item()const{return false;}
    float GetCondition()const{return condition;}
    std::vector<shared_str> accepted{"acumm","akkumulytor"};
    HUD_SOUND_ITEM m_snd_accum_attach,m_snd_accum_detach;
    unsigned syncs=0;
    std::string synced_section;
    float synced_charge=0.f;
    bool HasInstalledBattery()const{return !m_battery_section.empty();}
    float BatteryChargeForFixture()const{return m_battery_charge;}
    bool AcceptsBatterySection(const shared_str& s)const{
        return std::find(accepted.begin(),accepted.end(),s)!=accepted.end();
    }
    float Weight()const{return fixture_mass;}
    void setWeight(float v){fixture_mass=v;}
    void SyncBatteryStateToServer()const{
        auto* self=const_cast<CExoOutfit*>(this);++self->syncs;self->synced_section=m_battery_section;
        self->synced_charge=m_battery_charge;
    }
    void PlayBatterySound(HUD_SOUND_ITEM&)const;
    bool DischargeBattery(bool);
    bool CanAttachBatteryItem(CInventoryItem*);
    bool AttachBatteryItem(CInventoryItem*);
    void DrainBatteryMoving(CActor&,u32);
    void DrainBatterySprint(u32);
    void DrainBatteryJump();
    bool BatteryAllowsPoweredMovement()const;
    bool SetBatteryCharge(const char*,float);
    void UpdateBatteryCharge(float);
};
#include "ownership_methods.inc"
#include "movement_methods.inc"
void check(bool b,const char* m){if(!b)throw std::runtime_error(m);}
bool close(float a,float b){return std::fabs(a-b)<0.00001f;}
int main(){
    try{
        mock_actor.id=17;
        CGameObject foreign_owner;foreign_owner.id=98;
        CExoOutfit exo;exo.parent_ptr=&mock_actor;
        CGameObject a,b,wrong;
        a.parent_ptr=b.parent_ptr=wrong.parent_ptr=&mock_actor;
        a.sect="acumm";b.sect="akkumulytor";wrong.sect="ekza_akkumul";
        CInventoryItem ca{&a,0.42f},cb{&b,0.81f},cw{&wrong,0.9f};
        CGameObject foreign;foreign.sect="acumm";foreign.parent_ptr=&foreign_owner;
        CInventoryItem cf{&foreign,.5f,&foreign_bag};
        check(!exo.CanAttachBatteryItem(&cf)&&!exo.AttachBatteryItem(&cf)&&!foreign.object_removed(),"foreign item cannot be consumed");
        cf.m_pInventory=&bag;foreign.parent_ptr=&mock_actor;cf.helper=true;
        check(!exo.CanAttachBatteryItem(&cf)&&!exo.AttachBatteryItem(&cf)&&!foreign.object_removed(),"helper cell cannot be consumed");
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
        CExoOutfit exo2; exo2.parent_ptr=&mock_actor; CGameObject c;c.sect="acumm";c.parent_ptr=&mock_actor; CInventoryItem cc{&c,0.5f};
        check(exo2.AttachBatteryItem(&cc)&&close(exo2.Weight(),17.25f)&&
            exo2.DischargeBattery(false)&&close(exo2.Weight(),17.25f)&&level.spawned.size()==2,"original false-discharge weight behavior");
        // Script setter keeps original section-only semantics, but ejection
        // preflight rejects non-item/missing fields/unknown class/nonfinite
        // before any detached creation, send, mass or state change.
        for (const char* bad : {"world_zone","unknown_class","missing_weight","missing_cost","long_class","nan_mass"}) {
            CExoOutfit guarded;guarded.parent_ptr=&mock_actor;
            check(guarded.SetBatteryCharge(bad,.4f),"valid config section may be scripted even if not materializable");
            const size_t count=level.spawned.size();const unsigned created=temp_creates,played=guarded.m_snd_accum_detach.play;
            check(!guarded.DischargeBattery(true)&&guarded.BatteryChargeForFixture()==.4f&&guarded.m_battery_section==bad&&guarded.Weight()==16.f&&level.spawned.size()==count&&temp_creates==created&&guarded.m_snd_accum_detach.play==played,"invalid ejection leaves all state untouched before detached creation");
            check(guarded.DischargeBattery(false)&&!guarded.HasInstalledBattery()&&level.spawned.size()==count,"script storage still clears no physical spawn");
        }
        // Parent absent -> actor fallback for normal true eject.
        CExoOutfit exo3;
        check(exo3.SetBatteryCharge("acumm",0.55f)&&exo3.DischargeBattery(true)&&
            level.spawned.size()==3&&level.spawned.back().parent==mock_actor.ID()&&
            close(level.spawned.back().charge,0.55f),"actor fallback");
        check(temp_creates==temp_destroys,"all detached entities freed");
        CExoOutfit movement; movement.parent_ptr=&mock_actor; movement.condition=.5f;
        check(movement.SetBatteryCharge("acumm",.8f),"moving battery");
        mock_actor.state.power=1.f;
        movement.DrainBatteryMoving(mock_actor,ACTOR_DEFS::mcFall);
        check(close(movement.m_battery_charge,.8f)&&close(mock_actor.state.power,1.f),"airborne move excludes drain");
        movement.DrainBatteryMoving(mock_actor,0);
        movement.DrainBatterySprint(0);
        movement.DrainBatteryJump();
        check(close(movement.m_battery_charge,.35f)&&close(movement.synced_charge,.35f),"exact per-control moving+sprint+jump, full direct state committed");
        movement.UpdateBatteryCharge(-1.f);check(movement.HasInstalledBattery()&&!movement.BatteryAllowsPoweredMovement()&&close(movement.synced_charge,0),"depleted remains installed");
        movement.DrainBatteryMoving(mock_actor,ACTOR_DEFS::mcLanding2);
        check(close(mock_actor.state.power,-79.f),"empty power fallback outside airborne mask");
        movement.condition=0.f;movement.DrainBatteryJump();check(movement.m_battery_charge==0.f,"broken-condition finite saturation");
        std::cout<<"EXO_OWNERSHIP_MOVEMENT_LOGIC PASS: exact methods, foreign/helper/non-materializable blocked, real attach/replace/eject/storage, one consumption, direct charge sync, movement mask/cadence/power\n";
    }catch(const std::exception& e){std::cerr<<"EXO_OWNERSHIP_LOGIC FAIL "<<e.what()<<'\n';return 1;}
}
