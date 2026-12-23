// Isolated logic fixture for exact client net candidate methods.
// Uses minimal stand-ins, NOT actual IX headers/engine link or game execution.
#include <cstdint>
#include <cmath>
#include <algorithm>
#include <vector>
#include <string>
#include <map>
#include <sstream>
#include <stdexcept>
#include <iostream>
using u8=std::uint8_t; using u16=std::uint16_t;
using shared_str=std::string; using RStringVec=std::vector<shared_str>;
#define R_ASSERT2(x,msg) do{if(!(x))throw std::runtime_error(msg);}while(0)
#define R_ASSERT3(x,msg,section) R_ASSERT2(x,msg)
#define Msg(...) do{}while(0)
struct Config {
    std::map<std::string,std::string> props;
    bool line_exist(const char*,const char* key) {return props.count(key)!=0;}
    const char* r_string(const char*,const char* key) {return props.at(key).c_str();}
    float r_float(const char*,const char* key) {return std::stof(props.at(key));}
} settings;
Config* pSettings=&settings;
#define READ_IF_EXISTS(config,method,section,key,def) ((config)->line_exist(section,key)?(config)->method(section,key):(def))
void _SequenceToList(RStringVec& dst,const char* in) {
    dst.clear(); std::istringstream s(in); std::string part;
    while(std::getline(s,part,',')) {
        auto i=part.find_first_not_of(" \t"); if(i==std::string::npos) continue;
        auto j=part.find_last_not_of(" \t"); dst.push_back(part.substr(i,j-i+1));
    }
}
struct NET_Packet {
    std::vector<u8> data;
    size_t cursor=0;
    size_t r_elapsed() const{return data.size()-cursor;}
    void w_float_q8(float f,float min,float max) {
        R_ASSERT2(f>=min&&f<=max,"q8 bounds");
        data.push_back(u8(std::floor((f-min)/(max-min)*255.f+0.5f)));
    }
    void r_float_q8(float& f,float min,float max) {
        R_ASSERT2(r_elapsed()>0,"q8 underflow");
        f=(float(data[cursor++])/255.0001f)*(max-min)+min;
    }
};
struct CSE_Abstract { virtual ~CSE_Abstract()=default; };
struct CSE_ALifeItemExoOutfit : CSE_Abstract {
    shared_str m_battery_section; float m_battery_charge=0.f;
};
struct Registry {
    std::map<u16,CSE_Abstract*> items;
    CSE_Abstract* object(u16 id,bool no_assert) const {
        R_ASSERT2(no_assert,"registry lookup must not assert");
        auto it=items.find(id);return it==items.end()?nullptr:it->second;
    }
};
struct Sim { Registry registry; const Registry& objects()const{return registry;} };
struct Ai { Sim* current=nullptr; const Sim* get_alife()const{return current;} } mock_ai;
Ai& ai(){return mock_ai;}
class CCustomOutfit {
public:
    bool base_spawn=true, base_loaded=false;
    float condition=1.f; u16 object_id=42;
    virtual ~CCustomOutfit()=default;
    virtual void Load(const char*) {base_loaded=true;}
    virtual bool net_Spawn(CSE_Abstract*){return base_spawn;}
    virtual void net_Export(NET_Packet& p){p.w_float_q8(condition,0,1);}
    virtual void net_Import(NET_Packet& p){p.r_float_q8(condition,0,1);}
    u16 ID() const{return object_id;}
    const char* Name()const{return "fixture";}
};
class CExoOutfit final: public CCustomOutfit {
    using inherited=CCustomOutfit;
public:
    void Load(const char*) override;
    bool net_Spawn(CSE_Abstract*) override;
    void net_Export(NET_Packet&) override;
    void net_Import(NET_Packet&) override;
    bool HasBatterySections() const{return !m_battery_sections.empty();}
    bool AcceptsBatterySection(const shared_str&) const;
    bool HasInstalledBattery()const{return m_battery_section.size()!=0;}
    const shared_str& BatterySection()const{return m_battery_section;}
    float BatteryCharge()const{return m_battery_charge;}
    // Public only in the isolated stand-in to inspect all actual results.
    RStringVec m_battery_sections;
    shared_str m_battery_section;
    float m_battery_charge=0.f,m_discharge_moving=0.f,m_discharge_sprint=0.f,m_discharge_jump=0.f;
    void SyncBatteryStateToServer()const;
};
#include "methods_from_candidate.inc"
void check(bool b,const char* m){if(!b)throw std::runtime_error(m);}
bool qclose(float a,float b){return std::fabs(a-b)<=1.f/255.f;}
template<class F> void rejects(F f,const char* m){
    try{f();}catch(const std::runtime_error&){return;} throw std::runtime_error(m);
}
int main(){
    try{
        CExoOutfit no_cfg;
        no_cfg.Load("no_cfg");
        check(no_cfg.base_loaded && !no_cfg.HasBatterySections() &&
            !no_cfg.HasInstalledBattery() && no_cfg.BatteryCharge()==0.f &&
            no_cfg.m_discharge_moving==0.f && no_cfg.m_discharge_sprint==0.f && no_cfg.m_discharge_jump==0.f,"default config");
        settings.props={{"batteries","acumm, akkumulytor"},{"discharge_moving","0.00000075"},{"discharge_sprint","0.00000128"},{"discharge_jump","0.00045"}};
        CExoOutfit src,dst;
        src.Load("exo_military_outfit");dst.Load("exo_military_outfit");
        check(src.base_loaded && src.HasBatterySections() && src.AcceptsBatterySection("acumm") &&
            src.AcceptsBatterySection("akkumulytor") && !src.AcceptsBatterySection("ekza_akkumul") &&
            src.m_discharge_moving==0.00000075f && src.m_discharge_sprint==0.00000128f &&
            src.m_discharge_jump==0.00045f,"actual cave config");
        CSE_Abstract ordinary;
        rejects([&]{src.net_Spawn(&ordinary);},"wrong typed CSE accepted");
        check(no_cfg.net_Spawn(&ordinary) && !no_cfg.HasInstalledBattery(),"unsupported cfg base spawn");
        src.base_spawn=false;
        check(!src.net_Spawn(&ordinary),"base spawn failure ignored");
        src.base_spawn=true;
        CSE_ALifeItemExoOutfit server;
        server.m_battery_section="akkumulytor";
        for(float charge:{0.f,0.371f,1.f}){
            server.m_battery_charge=charge;
            check(src.net_Spawn(&server) && src.HasInstalledBattery() && src.BatterySection()=="akkumulytor" &&
                src.BatteryCharge()==charge,"typed STATE restore including empty charge");
            check(dst.net_Spawn(&server),"dst STATE restore");
            src.condition=0.612f;
            NET_Packet base,net;
            src.CCustomOutfit::net_Export(base);
            src.net_Export(net);
            check(net.data.size()==base.data.size()+1 &&
                std::equal(base.data.begin(),base.data.end(),net.data.begin()),"exact one-byte client delta");
            dst.net_Import(net);
            check(net.r_elapsed()==0 && qclose(dst.condition,src.condition) &&
                qclose(dst.BatteryCharge(),charge) && dst.BatterySection()=="akkumulytor","client import unchanged section and exact q8");
        }
        // Current charge sync uses actual persistent typed ID lookup, not a
        // new server object or stale pointer. State copying proved separately.
        Sim sim;
        sim.registry.items.emplace(src.ID(),&server);
        mock_ai.current=&sim;
        src.m_battery_charge=0.31f; src.m_battery_section="acumm";
        src.SyncBatteryStateToServer();
        check(server.m_battery_charge==0.31f && server.m_battery_section=="acumm","persistent sync");
        sim.registry.items[src.ID()]=&ordinary;
        src.SyncBatteryStateToServer();
        sim.registry.items.clear(); src.SyncBatteryStateToServer();
        mock_ai.current=nullptr;src.SyncBatteryStateToServer();
        NET_Packet malformed; src.CCustomOutfit::net_Export(malformed);
        rejects([&]{dst.net_Import(malformed);},"missing charge accepted");
        settings.props["batteries"]="";
        rejects([&]{src.Load("bad");},"specified empty battery support accepted");
        std::cout<<"EXO_CLIENT_NET_LOGIC PASS: configured rates/list, base failure, typed spawn, installed zero, exact UPDATE byte, persistent ID sync, absent/malformed cases\n";
    }catch(const std::exception& e){std::cerr<<"EXO_CLIENT_NET_LOGIC FAIL "<<e.what()<<'\n';return 1;}
}
