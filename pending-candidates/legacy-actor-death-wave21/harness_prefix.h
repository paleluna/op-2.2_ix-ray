// Exact candidate KillEntity body is appended by verifier; engine/Lua/packet services modeled.
#include <cassert>
#include <cstdio>
#include <cstdint>
#include <cstdlib>
using u16=uint16_t;
namespace ALife { using _OBJECT_ID=u16; }
namespace GameObject { enum { eActorBeforeDeath }; }
constexpr int GE_DIE=6;
struct NET_Packet { u16 killer=0; unsigned code=99; void w_u16(u16 x){killer=x;} void w_u32(unsigned x){code=x;} };
struct Config { bool section=true, line=true, enabled=true; bool section_exist(const char*){return section;} bool line_exist(const char*,const char*){return line;} bool r_bool(const char*,const char*){return enabled;} } config;
Config* pSettings=&config;
struct CEntity;
CEntity* Actor();
struct Callback { bool valid=false; int calls=0; u16 killer=0; explicit operator bool() const { return valid; } void operator()(u16 k){if(valid){++calls;killer=k;}} };
bool godmode=false; int skip_calls=0; bool isGodMode(){return godmode;}
namespace luabind {template<typename T>struct functor { void operator()(CEntity*,int){++skip_calls;} };}
struct Script { template<class T> bool functor(int,T&){return true;} }; struct AI { Script script; Script& script_engine(){return script;} } ai_obj; AI& ai(){return ai_obj;}
#define R_ASSERT2(x,y) do{if (!(x))std::abort();}while(0)
int net_flags(bool,bool,bool,bool){return 1;}
int marker_count=0; void Msg(const char*,unsigned,unsigned){++marker_count;}
CEntity* actor=nullptr;
struct CEntity {
 u16 id=0,m_killer_id=65535; bool sp=true,server=true,destroy=false,already=false; int deaths=0,detaches=0,events=0,event_gen=0,death_times=0,m_onSkipKillActor=0,detach_action=0; Callback cb; NET_Packet last;
 u16 ID(){return id;} bool IsGameTypeSingle(){return sp;} void RegisterPlayerDeath(){++deaths;} void use_HolderEx(void*,bool){++detaches;if(detach_action==1)cb.valid=true;if(detach_action==2)cb.valid=false;if(detach_action==3)KillEntity(42,true);if(detach_action==4)m_killer_id=42;}
 Callback& callback(int){return cb;} bool AlreadyDie(){return already;} bool getDestroy(){return destroy;} bool OnServer(){return server;} void set_death_time(){++death_times;already=true;} void u_EventGen(NET_Packet&,int type,u16 dest){if(type!=GE_DIE||dest!=id)std::abort();++event_gen;}
 void u_EventSend(NET_Packet& p,int){++events;last=p;} void KillEntity(u16,bool=false);
};
CEntity* Actor(){return actor;}
