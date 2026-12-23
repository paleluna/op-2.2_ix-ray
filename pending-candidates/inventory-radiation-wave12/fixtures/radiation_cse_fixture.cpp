// Isolated exact CSE methods against minimal packet/base stand-ins, NOT IX link/runtime.
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstring>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>
#include "legacy_exo_fixture_bytes.h"
using u8=std::uint8_t; using u16=std::uint16_t; using u32=std::uint32_t;
using shared_str=std::string;
constexpr unsigned M_SPAWN_FLAG_A=1u<<9;
constexpr unsigned CLSID_OBJECT_W_BINOCULAR=1;
#define R_ASSERT2(x,msg) do {if(!(x))throw std::runtime_error(msg);}while(0)
struct Flags { unsigned flags=M_SPAWN_FLAG_A; bool test(unsigned mask)const{return (flags&mask)!=0;} };
struct PropItemVec {};
struct Settings {
 bool line_exist(const shared_str& sec,const char* key)const{return std::string(key)=="inventory_radiation" && (sec=="fixture_positive"||sec=="fixture_negative");}
 float r_float(const shared_str& sec,const char* key)const {
   if(std::string(key)=="inv_weight")return 16.f;
   if(sec=="fixture_positive")return .025f;
   if(sec=="fixture_negative")return -.002f;
   throw std::runtime_error("unexpected config key");
 }
} settings;
#define READ_IF_EXISTS(ltx,method,section,name,default_value) ((ltx)->line_exist((section),(name))?(ltx)->method((section),(name)):(default_value))
Settings* pSettings=&settings;
struct NET_Packet {
    struct Buffer {u8 data[16384]{};u32 count=0;} B;
    void* inistream=nullptr;u32 pos=0;
    u32 r_tell()const{return pos;}u32 r_elapsed()const{return B.count-pos;}bool r_eof()const{return pos>=B.count;}
    void w_u8(u8 b){R_ASSERT2(B.count<sizeof B.data,"write overflow");B.data[B.count++]=b;}
    u8 r_u8(){R_ASSERT2(pos<B.count,"read overflow");return B.data[pos++];}
    void w_u32(u32 n){for(unsigned i=0;i<4;i++)w_u8(u8(n>>(i*8)));}
    u32 r_u32(){u32 n=0;for(unsigned i=0;i<4;i++)n|=u32(r_u8())<<(i*8);return n;}
    u16 r_u16(){u16 n=r_u8();return u16(n|(u16(r_u8())<<8));}
    void w_float(float f){u32 n;std::memcpy(&n,&f,4);w_u32(n);}
    float r_float(){u32 n=r_u32();float f;std::memcpy(&f,&n,4);return f;}
    void w_stringZ(const shared_str& s){for(char c:s)w_u8(static_cast<u8>(c));w_u8(0);}
    void r_stringZ(shared_str& s){s.clear();for(;;){u8 c=r_u8();if(!c)break;s.push_back(char(c));}}
    void w_float_q8(float f,float min,float max){R_ASSERT2(f>=min&&f<=max,"q8 bounds");w_u8(u8(std::floor((f-min)/(max-min)*255.f+0.5f)));}
    void r_float_q8(float& f,float min,float max){f=(float(r_u8())/255.0001f)*(max-min)+min;}
};
struct Parent {
    u16 m_wVersion=137;Flags s_flags;unsigned m_tClassID=0;shared_str s_name;
    std::vector<u8> prefix{0x71,0xff,0xaf,0x33,0x20};
    explicit Parent(const char* item):s_name(item){}
    void STATE_Write(NET_Packet& p){for(u8 c:prefix)p.w_u8(c);}
    void STATE_Read(NET_Packet& p,u16){for(u8 c:prefix)R_ASSERT2(p.r_u8()==c,"parent prefix");}
};
struct InventoryBase {
    float m_fMass=16.f,m_fCondition=1.f; std::vector<shared_str> m_upgrades;
    virtual u16 version() const=0;
    virtual ~InventoryBase()=default;
    void STATE_Write(NET_Packet& p){p.w_float(m_fCondition);p.w_u32(static_cast<u32>(m_upgrades.size()));for(auto& u:m_upgrades)p.w_stringZ(u);}
    void STATE_Read(NET_Packet& p,u16){if(version()>52)m_fCondition=p.r_float();if(version()>123){u32 count=p.r_u32();m_upgrades.clear();for(u32 i=0;i<count;i++){shared_str s;p.r_stringZ(s);m_upgrades.push_back(s);}}}
};
class CSE_ALifeItem:public Parent,public InventoryBase {
    using inherited1=Parent;using inherited2=InventoryBase;
public:
    bool m_has_runtime_mass=false; float m_inventory_radiation=0.f;
    explicit CSE_ALifeItem(const char* s):Parent(s){}
    u16 version()const override{return m_wVersion;}
    virtual void STATE_Write(NET_Packet&);virtual void STATE_Read(NET_Packet&,u16);
    virtual void UPDATE_Write(NET_Packet& p){p.w_u8(0);p.w_float_q8(m_fCondition,0,1);}
    virtual void UPDATE_Read(NET_Packet& p){R_ASSERT2(p.r_u8()==0,"base UPDATE");p.r_float_q8(m_fCondition,0,1);}
    virtual void FillProps(const char*,PropItemVec&){}
};
using CSE_ALifeItemCustomOutfit=CSE_ALifeItem;
class CSE_ALifeItemExoOutfit:public CSE_ALifeItemCustomOutfit {
    using inherited=CSE_ALifeItemCustomOutfit;
public:
    shared_str m_battery_section;float m_battery_charge=0.f;bool m_legacy_ix_no_battery=false;
    explicit CSE_ALifeItemExoOutfit(const char*);
    void STATE_Write(NET_Packet&)override;void STATE_Read(NET_Packet&,u16)override;
    void UPDATE_Write(NET_Packet&)override;void UPDATE_Read(NET_Packet&)override;
    void FillProps(const char*,PropItemVec&)override;
};

#include "cse_radiation_methods.inc"
void check(bool b,const char* m){if(!b)throw std::runtime_error(m);}
bool qclose(float a,float b){return std::fabs(a-b)<=1.f/255.f;}
template<class F>void rejects(F f,const char* m){try{f();}catch(const std::runtime_error&){return;}throw std::runtime_error(m);}
template<size_t N>NET_Packet bytes(const unsigned char(&a)[N]){NET_Packet p;for(auto v:a)p.w_u8(v);return p;}
NET_Packet legacy_state(CSE_ALifeItem& source,u16 version){
 NET_Packet p;source.Parent::STATE_Write(p);p.w_float(source.m_fCondition);
 if(version>123){p.w_u32(static_cast<u32>(source.m_upgrades.size()));for(const auto& u:source.m_upgrades)p.w_stringZ(u);}
 if(version>=136){p.w_u8(source.m_has_runtime_mass?1:0);p.w_float(source.m_fMass);}return p;
}
int main(){try{
 CSE_ALifeItemExoOutfit legacy("outfit_lethalspeed_exo_m2");legacy.m_wVersion=118;legacy.m_inventory_radiation=999.f;
 legacy.prefix.assign(std::begin(op22_old_exo_state),std::end(op22_old_exo_state)-4);
 auto op=bytes(op22_old_exo_state);legacy.STATE_Read(op,60);
 check(op.r_eof()&&!legacy.m_has_runtime_mass&&legacy.m_fMass==16.f&&legacy.m_inventory_radiation==0.f&&legacy.m_battery_section.empty(),"v118 exact real STATE defaults");
 for(auto ver:{118,135,136}){
  CSE_ALifeItem src("fixture_positive");src.m_fCondition=.5f;src.m_upgrades={"prior_upgrade"};src.m_has_runtime_mass=true;src.m_fMass=21.f;
  auto p=legacy_state(src,static_cast<u16>(ver)); NET_Packet copy=p;CSE_ALifeItem dst("fixture_positive");dst.m_wVersion=static_cast<u16>(ver);dst.m_inventory_radiation=-7.f;
  dst.STATE_Read(copy,static_cast<u16>(copy.B.count+2));
  check(copy.r_eof()&&dst.m_inventory_radiation==.025f&&dst.m_has_runtime_mass==(ver>=136)&&dst.m_fMass==(ver>=136?21.f:16.f),"old item state signed config reset and cursor");
  if(ver>=135){CSE_ALifeItemExoOutfit exo("fixture_negative");exo.m_wVersion=static_cast<u16>(ver);exo.m_inventory_radiation=999.f;
   if(ver>=136){p.w_stringZ("akkumulytor");p.w_float_q8(.47f,0,1);}
   exo.STATE_Read(p,static_cast<u16>(p.B.count+2));
   check(p.r_eof()&&exo.m_inventory_radiation==-.002f&&exo.m_has_runtime_mass==(ver>=136)&&exo.m_legacy_ix_no_battery==(ver==135),"old Exo subclass state not consumed by new tail");
   if(ver>=136)check(exo.m_battery_section=="akkumulytor"&&qclose(exo.m_battery_charge,.47f),"v136 exact battery tail and charge");
  }
 }
 for(float rad:{-.025f,0.f,.09f})for(bool override_mass:{false,true}){
  CSE_ALifeItemExoOutfit a("fixture_positive"),b("fixture_negative");a.m_fCondition=.75f;a.m_upgrades={"x","y"};a.m_fMass=19.25f;a.m_has_runtime_mass=override_mass;a.m_inventory_radiation=rad;a.m_battery_section="akkumulytor";a.m_battery_charge=.371f;
  NET_Packet p,base;a.CSE_ALifeItem::STATE_Write(base);p.w_u8(0);p.w_u8(0);a.STATE_Write(p);
  auto prior=legacy_state(a,136);check(base.B.count==prior.B.count+4&&std::equal(base.B.data,base.B.data+prior.B.count,prior.B.data),"v137 append exactly f32 after v136 base bytes");
  prior.w_float(rad);check(std::equal(base.B.data,base.B.data+base.B.count,prior.B.data),"exact signed f32 bytes");
  const u16 sz=static_cast<u16>(p.B.count);p.w_u8(0xa5);p.pos=2;b.STATE_Read(p,sz);
  check(p.r_tell()==sz&&p.r_u8()==0xa5&&b.m_inventory_radiation==rad&&b.m_has_runtime_mass==override_mass&&b.m_fMass==(override_mass?19.25f:16.f)&&b.m_upgrades==a.m_upgrades&&b.m_battery_section==a.m_battery_section&&qclose(b.m_battery_charge,a.m_battery_charge),"v137 exact mass/radiation/upgrades/Exo state and cursor");
  NET_Packet u;a.UPDATE_Write(u);b.UPDATE_Read(u);check(u.r_eof()&&qclose(b.m_fCondition,a.m_fCondition)&&qclose(b.m_battery_charge,a.m_battery_charge)&&b.m_inventory_radiation==rad,"UPDATE unchanged, signed radiation persists");
 }
 CSE_ALifeItem a("fixture_positive"),b("fixture_positive");auto missing=legacy_state(a,136);rejects([&]{b.STATE_Read(missing,static_cast<u16>(missing.B.count+2));},"missing radiation accepted");
 auto truncated=legacy_state(a,136);truncated.w_u8(0);truncated.w_u8(0);truncated.w_u8(0);rejects([&]{b.STATE_Read(truncated,static_cast<u16>(truncated.B.count+2));},"partial radiation accepted");
 for(float bad:{std::numeric_limits<float>::quiet_NaN(),std::numeric_limits<float>::infinity(),-std::numeric_limits<float>::infinity()}){
  auto p=legacy_state(a,136);p.w_float(bad);rejects([&]{b.STATE_Read(p,static_cast<u16>(p.B.count+2));},"nonfinite radiation accepted");
 }
 std::cout<<"RADIATION_CSE_LOGIC PASS: exact actual v118 Exo fixture, v118/v135/v136 signed defaults, v136 Exo battery tail, v137 signed f32 and mass/charge/update cursor, malformed/nonfinite rejection\n";
}catch(const std::exception& e){std::cerr<<"RADIATION_CSE_LOGIC FAIL "<<e.what()<<'\n';return 1;}}
