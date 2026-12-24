#include <cstdlib>
#include <cstdio>
#include <optional>
#include <luabind/luabind.hpp>
#include <luabind/object.hpp>
extern "C" {
#include <lua.h>
#include <lauxlib.h>
#include <lualib.h>
}
void* __cdecl alloc(void*,const void* p,size_t n){if(!n){std::free(const_cast<void*>(p));return nullptr;}return std::realloc(const_cast<void*>(p),n);}
void Msg(const char*){}
struct Grid {
    struct Callback
    {
        std::optional<luabind::object> fn,context;
        bool active=false;
        void Clear()
        {
            // Default luabind::object has no valid Lua reference or state;
            // assigning it calls pushvalue() on an invalid reference. Destroy
            // the owned reference instead, including in the dialog destructor.
            active=false;fn.reset();context.reset();
        }
        void Set(const luabind::object& f,const luabind::object& c)
        {
            Clear();fn.emplace(f);context.emplace(c);active=true;
        }
    };
    Callback slot;
    Callback* Event(int event){return event==1?&slot:nullptr;}
    void SetCallback(int event, const luabind::object& fn, const luabind::object& context)
    {
        if(auto* cb=Event(event))
        {
            if(fn.is_valid()&&luabind::get_type(fn)==LUA_TFUNCTION)cb->Set(fn,context);
            else cb->Clear();
        }
    }
    void ClearCallback(int event,const luabind::object& fn)
    {
        if(auto* cb=Event(event))
        {
            if(!fn.is_valid()||luabind::get_type(fn)==LUA_TNIL)cb->Clear();
            else Msg("! OP22 grid callback requires explicit context");
        }
    }
    bool Call(int v){if(!slot.active)return false;auto fn=*slot.fn;auto context=*slot.context;return luabind::call_function<bool>(fn,context,v);}
    ~Grid(){slot.Clear();}
};
int main(){luabind::allocator=alloc;luabind::allocator_parameter=nullptr;lua_State* L=luaL_newstate();luaL_openlibs(L);luabind::open(L);
luabind::module(L)[luabind::class_<Grid>("Grid").def(luabind::constructor<>()).def("set_callback",&Grid::SetCallback).def("set_callback",&Grid::ClearCallback).def("call",&Grid::Call)];
const char* test=R"lua(
local g=Grid();local hits=0;local weak=setmetatable({},{__mode="v"});local ctx={a=42};weak[1]=ctx
local f=function(self,v)assert(self==weak[1] and self.a==42 and v==7);hits=hits+1;return true end;weak[2]=f
g:set_callback(1,f,ctx);f=nil;ctx=nil;collectgarbage();assert(weak[1] and weak[2] and g:call(7) and hits==1)
g:set_callback(1,nil);g:set_callback(1,nil);collectgarbage();collectgarbage();assert(not g:call(7) and weak[1]==nil and weak[2]==nil)
local ctx2={a=9};g:set_callback(1,function(self,v)assert(self.a==9 and v==5);g:set_callback(1,nil);hits=hits+1;return true end,ctx2);assert(g:call(5) and not g:call(5) and hits==2)
g:set_callback(1,function(self,v)return self==ctx2 and v==6 end,ctx2);assert(g:call(6));g:set_callback(1,123,ctx2);assert(not g:call(6))
g:set_callback(1,function(self,v)return self==ctx2 end,ctx2);g:set_callback(1,nil,ctx2);assert(not g:call(6))
local ctx3={a=8};weak[3]=ctx3;g:set_callback(1,function(self,v)return true end,ctx3);ctx3=nil;collectgarbage();assert(weak[3]);g=nil;collectgarbage();collectgarbage();assert(weak[3]==nil)
print("ACTUAL_LUABIND_CALLBACK_LIFETIME_PASS register/call/context/nil unregister/GC/reentrant clear/nonfunction/destructor")
)lua";
int ret=luaL_dostring(L,test);if(ret)std::fprintf(stderr,"Lua error: %s\n",lua_tostring(L,-1));lua_close(L);return ret?1:0;}
