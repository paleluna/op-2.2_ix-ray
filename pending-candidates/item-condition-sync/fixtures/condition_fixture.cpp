// Actual extracted SyncOp22ItemCondition, ChangeCondition and actor/parent net_Export branch against minimal stand-ins. Not an IX binary link.
#include <cmath>
#include <cstdint>
#include <iostream>
#include <limits>
#include <map>
#include <stdexcept>
#include <string>
#include <vector>
using u16=std::uint16_t;
const int GE_SYNC_ALIFEITEM=10;
int net_flags(bool){return 0;}
bool sp=true;bool IsGameTypeSingle(){return sp;}
void clamp(float& x,float lo,float hi){if(x<lo)x=lo;else if(x>hi)x=hi;}
struct CSE_Abstract{virtual ~CSE_Abstract()=default;};
struct CSE_ALifeItem:CSE_Abstract{float m_fCondition=1;std::string s_name="akkumulytor";};
struct Registry{std::map<u16,CSE_Abstract*>entries;CSE_Abstract* object(u16 id,bool noassert)const{if(!noassert)throw std::runtime_error("unsafe registry lookup");auto p=entries.find(id);return p==entries.end()?nullptr:p->second;}};
struct Sim{Registry registry;const Registry& objects()const{return registry;}};
struct Ai{Sim*sim=nullptr;const Sim*get_alife()const{return sim;}} mock_ai;Ai&ai(){return mock_ai;}
struct NET_Packet{std::vector<unsigned>bytes;float condition=0;void w_u8(unsigned v){bytes.push_back(v);}void w_float(float f){condition=f;}};
struct CGameObject{u16 id=42;bool parent=true;std::string section="akkumulytor";std::vector<float>queued;const std::string&cNameSect()const{return section;}bool H_Parent()const{return parent;}u16 ID()const{return id;}void u_EventGen(NET_Packet&,int type,u16 dest){if(type!=GE_SYNC_ALIFEITEM||dest!=id)throw std::runtime_error("wrong event");}void u_EventSend(NET_Packet& p,int){queued.push_back(p.condition);}};
struct Actor{u16 ID()const{return 0;}}a;Actor*g_actor=&a;
struct CInventoryItem{float m_fCondition=1;CGameObject go;u16 parent=0;CGameObject&object()const{return const_cast<CGameObject&>(go);}u16 object_id()const{return go.ID();}u16 parent_id()const{return parent;}float GetCondition()const{return m_fCondition;}CGameObject*cast_game_object(){return &go;}void ChangeCondition(float);void net_Export(NET_Packet&);};
#include "condition_methods.inc"
void check(bool b,const char* m){if(!b)throw std::runtime_error(m);}
int main(){try{
 Sim sim;mock_ai.sim=&sim;CSE_ALifeItem server;CInventoryItem client;sim.registry.entries[42]=&server;
 client.ChangeCondition(.61f-client.GetCondition());check(std::fabs(client.GetCondition()-.61f)<1e-6&&server.m_fCondition==client.GetCondition(),"script setter delta immediate same-callback CSE sync");
 NET_Packet p;client.net_Export(p);check(p.bytes.size()==1&&p.bytes[0]==0&&client.go.queued.empty(),"SP actor export no stale event");
 client.ChangeCondition(-.2f);check(std::fabs(server.m_fCondition-.41f)<1e-6,"ordinary damage delta sync unchanged");
 client.ChangeCondition(-10.f);check(server.m_fCondition==0&&client.GetCondition()==0,"lower clamp preserved");client.ChangeCondition(10.f);check(server.m_fCondition==1&&client.GetCondition()==1,"upper clamp preserved");
 client.m_fCondition=.5f;NET_Packet p2;client.net_Export(p2);check(server.m_fCondition==.5f&&client.go.queued.empty(),"ordinary native direct assignment still captured by SP actor export");
 client.go.section="wrong_section";client.ChangeCondition(.1f);check(server.m_fCondition==.5f,"typed ID/section mismatch cannot write other object");client.go.section="akkumulytor";
 sp=false;client.ChangeCondition(-.1f);NET_Packet mp;client.net_Export(mp);check(client.go.queued.size()==1&&server.m_fCondition==.5f&&client.go.queued[0]==client.GetCondition(),"MP previous actor-export event retained");
 sp=true;sim.registry.entries.clear();client.ChangeCondition(-.1f);NET_Packet missing;client.net_Export(missing);check(client.go.queued.size()==2&&server.m_fCondition==.5f,"missing registered object preserves existing fallback");
 sim.registry.entries[42]=&server;client.ChangeCondition(std::numeric_limits<float>::quiet_NaN());check(server.m_fCondition==.5f,"invalid nonfinite condition not copied to CSE");
 std::cout<<"ITEM_CONDITION_SYNC_LOGIC PASS: exact script delta, same-tick typed SP CSE, ordinary damage/clamp, no stale actor export, existing MP/missing fallback, mismatch/nonfinite guard\n";
}catch(const std::exception&e){std::cerr<<"ITEM_CONDITION_SYNC_LOGIC FAIL "<<e.what()<<'\n';return 1;}}
