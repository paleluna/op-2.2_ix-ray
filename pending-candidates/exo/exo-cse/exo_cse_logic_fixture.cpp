// Isolated logic/unit harness. Compiles exact staged CSE method bodies against
// deliberately minimal interface stand-ins. NOT a full IX compile or runtime.
#include <cstdint>
#include <cstring>
#include <cmath>
#include <vector>
#include <string>
#include <stdexcept>
#include <iostream>
#include <algorithm>
#include <type_traits>
#include "legacy_exo_fixture_bytes.h"
using u32=std::uint32_t; using u16=std::uint16_t; using u8=std::uint8_t;
using shared_str=std::string;
struct PropItemVec {};
#define R_ASSERT2(x,msg) do { if(!(x)) throw std::runtime_error(msg); } while(0)
struct NET_Packet {
    struct Buffer { u8 data[16384]{}; u32 count=0; } B;
    void* inistream=nullptr;
    u32 pos=0;
    u32 r_tell() { return pos; }
    u32 r_elapsed() { return B.count-pos; }
    bool r_eof() { return pos>=B.count; }
    void w_u8(u8 b) { R_ASSERT2(B.count<sizeof B.data,"packet overflow"); B.data[B.count++]=b; }
    u8 r_u8() { R_ASSERT2(pos<B.count,"packet underflow"); return B.data[pos++]; }
    void w_stringZ(const shared_str& s) { for(unsigned char c:s) w_u8(c); w_u8(0); }
    void r_stringZ(shared_str& s) { s.clear(); for(;;) { const u8 c=r_u8(); if(!c)break; s.push_back(char(c)); } }
    void w_float_q8(float f,float min,float max) {
        R_ASSERT2(f>=min && f<=max,"q8 bounds");
        w_u8(u8(std::floor((f-min)/(max-min)*255.f+0.5f)));
    }
    void r_float_q8(float& f,float min,float max) { f=(float(r_u8())/255.0001f)*(max-min)+min; }
};
struct CSE_ALifeItemCustomOutfit {
    u16 m_wVersion=135;
    float condition=1.f;
    std::vector<u8> base_state{0x71,0xff,0xaf,0x33,0x20};
    explicit CSE_ALifeItemCustomOutfit(const char*) {}
    virtual ~CSE_ALifeItemCustomOutfit()=default;
    virtual void STATE_Write(NET_Packet& p) { for(u8 b:base_state) p.w_u8(b); }
    virtual void STATE_Read(NET_Packet& p,u16) {
        for(u8 expected:base_state) R_ASSERT2(p.r_u8()==expected,"base state prefix");
    }
    virtual void UPDATE_Write(NET_Packet& p) { p.w_u8(0); p.w_float_q8(condition,0,1); }
    virtual void UPDATE_Read(NET_Packet& p) {
        R_ASSERT2(p.r_u8()==0,"base update mask");
        p.r_float_q8(condition,0,1);
    }
    virtual void FillProps(const char*,PropItemVec&) {}
};
// Mirrors declarations in exact native patch; definitions below extracted
// from that patch's staged candidate, not reimplemented for this harness.
class CSE_ALifeItemExoOutfit : public CSE_ALifeItemCustomOutfit {
    using inherited=CSE_ALifeItemCustomOutfit;
public:
    shared_str m_battery_section;
    float m_battery_charge=0.f;
    explicit CSE_ALifeItemExoOutfit(const char*);
    virtual ~CSE_ALifeItemExoOutfit()=default;
    void STATE_Write(NET_Packet&) override;
    void STATE_Read(NET_Packet&,u16) override;
    void UPDATE_Write(NET_Packet&) override;
    void UPDATE_Read(NET_Packet&) override;
    void FillProps(const char*,PropItemVec&) override;
};
#include "methods_from_candidate.inc"
static void check(bool b,const char* m) { if(!b)throw std::runtime_error(m); }
static bool qclose(float a,float b) {return std::fabs(a-b)<=1.f/255.f;}
template<class F> void rejects(F f,const char* m) {
    try {f();}catch(const std::runtime_error&){return;}
    throw std::runtime_error(m);
}
template<unsigned long long N> NET_Packet packet(const unsigned char(&a)[N]) {
    NET_Packet p; for(auto v:a)p.w_u8(v); return p;
}
int main() {
    static_assert(std::is_base_of_v<CSE_ALifeItemCustomOutfit,CSE_ALifeItemExoOutfit>);
    try {
        // Original v118 state/update are separate packet chunks.
        CSE_ALifeItemExoOutfit old("outfit_lethalspeed_exo_m2");
        old.m_wVersion=118;
        old.base_state.assign(std::begin(op22_old_exo_state),std::end(op22_old_exo_state));
        auto oldstate=packet(op22_old_exo_state);
        old.STATE_Read(oldstate,60);
        check(oldstate.r_eof() && old.m_battery_section.empty() && old.m_battery_charge==0.f,"legacy STATE");
        auto oldupdate=packet(op22_old_exo_update); oldupdate.pos=2;
        old.UPDATE_Read(oldupdate);
        check(oldupdate.r_eof() && qclose(old.condition,1.f) && old.m_battery_charge==0.f,"legacy UPDATE");
        oldupdate.w_u8(125); oldupdate.pos=2;
        old.UPDATE_Read(oldupdate);
        check(oldupdate.r_eof() && qclose(old.m_battery_charge,125.f/255.f),"legacy optional q8");
        // Current STATE writes inherited prefix followed precisely by NUL+q8.
        for(u16 version: {u16(124),u16(135)}) {
            for(float q: {0.f,0.371f,1.f}) {
                CSE_ALifeItemExoOutfit src("exo_military_outfit"), dst("exo_military_outfit");
                src.m_wVersion=dst.m_wVersion=version;
                src.m_battery_section="akkumulytor"; src.m_battery_charge=q;
                NET_Packet base, p;
                src.CSE_ALifeItemCustomOutfit::STATE_Write(base);
                p.w_u8(0); p.w_u8(0); // size header/OP m_netpk convention
                src.STATE_Write(p);
                check(std::equal(base.B.data,base.B.data+base.B.count,p.B.data+2),"prefix unchanged");
                check(p.B.count==2+base.B.count+src.m_battery_section.size()+2,"exact state field length");
                const u16 stateSize=u16(p.B.count);
                p.w_u8(0xa5); // next record must not be consumed
                p.pos=2; dst.STATE_Read(p,stateSize);
                check(dst.m_battery_section==src.m_battery_section && qclose(dst.m_battery_charge,q),"q8 state roundtrip");
                check(p.r_tell()==stateSize && p.r_u8()==0xa5,"state cursor(boundary)");
                NET_Packet baseUp, up; src.condition=0.612f;
                src.CSE_ALifeItemCustomOutfit::UPDATE_Write(baseUp);
                src.UPDATE_Write(up);
                check(up.B.count==baseUp.B.count+1 &&
                      std::equal(baseUp.B.data,baseUp.B.data+baseUp.B.count,up.B.data),"exact UPDATE tail protocol");
                dst.UPDATE_Read(up);
                check(up.r_eof() && qclose(dst.m_battery_charge,q) && qclose(dst.condition,src.condition),"UPDATE independent outfit condition");
            }
        }
        CSE_ALifeItemExoOutfit src("exo_military_outfit"),dst("exo_military_outfit");
        NET_Packet empty; src.STATE_Write(empty); dst.STATE_Read(empty,u16(empty.B.count+2));
        check(dst.m_battery_section.empty() && dst.m_battery_charge==0.f && empty.r_eof(),"empty current battery");
        // Earlier IX development format (same 135, missing tail): reject.
        NET_Packet obsolete; src.CSE_ALifeItemCustomOutfit::STATE_Write(obsolete);
        rejects([&]{dst.STATE_Read(obsolete,u16(obsolete.B.count+2));},"obsolete base-only current state accepted");
        NET_Packet noCharge; src.CSE_ALifeItemCustomOutfit::STATE_Write(noCharge); noCharge.w_u8(0);
        rejects([&]{dst.STATE_Read(noCharge,u16(noCharge.B.count+2));},"state missing q8 accepted");
        // Next entity bytes cannot be mistaken for this state's string terminator.
        NET_Packet crossing; src.CSE_ALifeItemCustomOutfit::STATE_Write(crossing);
        crossing.w_u8('a'); crossing.w_u8('b'); crossing.w_u8('c');
        u16 bound=u16(crossing.B.count+2);
        crossing.w_u8(0); crossing.w_u8(200);
        rejects([&]{dst.STATE_Read(crossing,bound);},"state string crossed entity bound");
        NET_Packet brokenSize; src.CSE_ALifeItemCustomOutfit::STATE_Write(brokenSize);
        rejects([&]{dst.STATE_Read(brokenSize,2);},"state base longer than size");
        NET_Packet obsoleteUp; src.CSE_ALifeItemCustomOutfit::UPDATE_Write(obsoleteUp);
        rejects([&]{dst.UPDATE_Read(obsoleteUp);},"current UPDATE missing q8 accepted");
        std::cout<<"EXO_CSE_LOGIC PASS: original v118 no tail, optional legacy UPDATE, current 124/135 roundtrip 0/middle/1, empty state, base condition, exact cursor, malformed/obsolete rejection\n";
    }catch(const std::exception& e){std::cerr<<"EXO_CSE_LOGIC FAIL: "<<e.what()<<'\n';return 1;}
}
