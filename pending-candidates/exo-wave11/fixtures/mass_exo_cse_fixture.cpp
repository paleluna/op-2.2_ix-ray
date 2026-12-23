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
struct Settings { float r_float(const shared_str&,const char*)const{return 16.f;} } settings;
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
    u16 m_wVersion=136;Flags s_flags;unsigned m_tClassID=0;shared_str s_name;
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
    bool m_has_runtime_mass=false;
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
#include "cse_mass_exo_methods.inc"
void check(bool b,const char* m){if(!b)throw std::runtime_error(m);}
bool qclose(float a,float b){return std::fabs(a-b)<=1.f/255.f;}
template<class F>void rejects(F f,const char* m){try{f();}catch(const std::runtime_error&){return;}throw std::runtime_error(m);}
template<size_t N>NET_Packet bytes(const unsigned char(&a)[N]){NET_Packet p;for(auto v:a)p.w_u8(v);return p;}
int main(){try{
    CSE_ALifeItemExoOutfit legacy("outfit_lethalspeed_exo_m2");legacy.m_wVersion=118;
    legacy.prefix.assign(std::begin(op22_old_exo_state),std::end(op22_old_exo_state)-4);
    auto op=bytes(op22_old_exo_state);legacy.STATE_Read(op,60);
    check(op.r_eof()&&!legacy.m_has_runtime_mass&&legacy.m_fMass==16.f&&legacy.m_battery_section.empty()&&legacy.m_battery_charge==0.f,"v118 real STATE");
    auto oldup=bytes(op22_old_exo_update);oldup.pos=2;legacy.UPDATE_Read(oldup);check(oldup.r_eof()&&qclose(legacy.m_fCondition,1),"v118 real UPDATE");
    CSE_ALifeItem old("novice_outfit");old.m_wVersion=135;old.m_fCondition=.5f;old.m_upgrades={"fixture_up"};
    NET_Packet oldstate;old.Parent::STATE_Write(oldstate);old.InventoryBase::STATE_Write(oldstate);
    auto oldcopy=oldstate;CSE_ALifeItem restored("novice_outfit");restored.m_wVersion=135;restored.STATE_Read(oldcopy,u16(oldcopy.B.count+2));
    check(oldcopy.r_eof()&&restored.m_upgrades==old.m_upgrades&&!restored.m_has_runtime_mass&&restored.m_fMass==16,"v135 ordinary no extension");
    CSE_ALifeItemExoOutfit oldexo("exo_military_outfit");oldexo.m_wVersion=135;oldcopy=oldstate;
    oldexo.STATE_Read(oldcopy,u16(oldcopy.B.count+2));check(oldcopy.r_eof()&&oldexo.m_legacy_ix_no_battery&&!oldexo.m_has_runtime_mass&&oldexo.m_battery_section.empty(),"v135 generic exo exact zero-tail");
    NET_Packet oldexoup;old.UPDATE_Write(oldexoup);oldexo.UPDATE_Read(oldexoup);check(oldexoup.r_eof(),"v135 generic UPDATE");
    auto extraOld=oldstate;extraOld.w_u8(0);CSE_ALifeItemExoOutfit partial("exo_military_outfit");partial.m_wVersion=135;
    rejects([&]{partial.STATE_Read(extraOld,u16(extraOld.B.count+2));},"v135 partial tail incorrectly accepted");
    for(float q:{0.f,.371f,1.f})for(float mass:{0.f,17.25f,10000.f}){
        CSE_ALifeItemExoOutfit a("exo_military_outfit"),b("exo_military_outfit");
        a.m_has_runtime_mass=true;a.m_fMass=mass;a.m_fCondition=.612f;a.m_upgrades={"fixture_upgrade"};a.m_battery_section="akkumulytor";a.m_battery_charge=q;
        NET_Packet p,base;a.CSE_ALifeItem::STATE_Write(base);p.w_u8(0);p.w_u8(0);a.STATE_Write(p);
        check(std::equal(base.B.data,base.B.data+base.B.count,p.B.data+2),"canonical base prefix");
        check(p.B.count==2+base.B.count+a.m_battery_section.size()+2,"exact exo STATE length");
        u16 sz=static_cast<u16>(p.B.count);p.w_u8(0xa5);p.pos=2;b.STATE_Read(p,sz);
        check(p.r_tell()==sz&&p.r_u8()==0xa5&&b.m_has_runtime_mass&&b.m_fMass==mass&&b.m_upgrades==a.m_upgrades&&b.m_battery_section==a.m_battery_section&&qclose(b.m_battery_charge,q),"v136 mass+charge state exact cursor");
        NET_Packet u;a.UPDATE_Write(u);b.UPDATE_Read(u);check(u.r_eof()&&qclose(b.m_fCondition,a.m_fCondition)&&qclose(b.m_battery_charge,q),"v136 update separate condition");
    }
    CSE_ALifeItem ordinary("novice_outfit");ordinary.m_fMass=21.f;NET_Packet nooverride;ordinary.STATE_Write(nooverride);
    CSE_ALifeItem fresh("novice_outfit");fresh.STATE_Read(nooverride,u16(nooverride.B.count+2));check(nooverride.r_eof()&&!fresh.m_has_runtime_mass&&fresh.m_fMass==16.f,"nonoverride config mass retained");
    CSE_ALifeItemExoOutfit missing("exo_military_outfit");NET_Packet stateonly;ordinary.STATE_Write(stateonly);
    rejects([&]{missing.STATE_Read(stateonly,u16(stateonly.B.count+2));},"current missing battery tail accepted");
    NET_Packet malformed;ordinary.Parent::STATE_Write(malformed);ordinary.InventoryBase::STATE_Write(malformed);malformed.w_u8(2);malformed.w_float(1);
    rejects([&]{fresh.STATE_Read(malformed,u16(malformed.B.count+2));},"invalid override flag");
    NET_Packet nan;ordinary.Parent::STATE_Write(nan);ordinary.InventoryBase::STATE_Write(nan);nan.w_u8(1);nan.w_float(std::numeric_limits<float>::quiet_NaN());
    rejects([&]{fresh.STATE_Read(nan,u16(nan.B.count+2));},"nonfinite mass accepted");
    NET_Packet cross;ordinary.STATE_Write(cross);cross.w_u8('x');cross.w_u8('y');u16 end=u16(cross.B.count+2);cross.w_u8(0);cross.w_u8(2);
    rejects([&]{missing.STATE_Read(cross,end);},"battery string crossed declared STATE boundary");
    std::cout<<"EXO_MASS_CSE_LOGIC PASS: exact v118 prefix, v135 ordinary/generic Exo read, v136 runtime mass+upgrades+charge 0/middle/max, exact cursor, malformed rejection\n";
}catch(const std::exception& e){std::cerr<<"EXO_MASS_CSE_LOGIC FAIL "<<e.what()<<'\n';return 1;}}