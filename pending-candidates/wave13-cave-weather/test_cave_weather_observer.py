from pathlib import Path
import ctypes,sys
p=Path(sys.argv[1]);dll=ctypes.CDLL(str(Path(sys.argv[2]).resolve(strict=True)));dll.luaL_newstate.restype=ctypes.c_void_p;dll.luaL_openlibs.argtypes=[ctypes.c_void_p];dll.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];dll.luaL_loadbuffer.restype=ctypes.c_int;dll.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];dll.lua_pcall.restype=ctypes.c_int;dll.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];dll.lua_tolstring.restype=ctypes.c_char_p;dll.lua_close.argtypes=[ctypes.c_void_p]
pre=b'''
local name, weather, owner, ps, ns, time = "l01_escape", "cloudy_dark_rain", "cloudy_dark_rain", 25200,28800,27600
local fx,blow,horror,idol,torch_on,hud=false,-1,0,false,false,true
local rows={}
function normal(a) return hud end
function emit(s) rows[#rows+1]=s end
function device() return { frame=12 } end
local actor={object=function(_,s) assert(s=="device_torch"); return {torch_enabled=function() return torch_on end} end,item_in_belt=function(_,s) assert(s=="af_idol_monolita");return idol end}
function get_value(k,default) if k=="blowout" then return blow elseif k=="HT_state" then return horror else error("unexpected storage read") end end
level={name=function()return name end,get_weather_game_time=function()return time end,get_weather=function()return weather end,is_wfx_playing=function()return fx end,get_wfx_time=function()return 20 end,get_weather_keyframe_cycle=function()if not fx then return owner end end,get_past_weather=function()return "past" end,get_next_weather=function()return "next" end,get_past_wdesc_execution_time=function()return ps end,get_next_wdesc_execution_time=function()return ns end}
'''
post=b'''
local function has(i,s) assert(rows[i] and rows[i]:find(s,1,true),tostring(rows[i]).." missing "..s) end
hud=false;cave_weather_observe(actor,0);assert(#rows==0);hud=true;cave_weather_observe(actor,1000);has(1,"OUTDOOR_OBSERVED");cave_weather_observe(actor,2000);assert(#rows==1);cave_weather_observe(actor,6000);has(2,"stable_5s");name="peshera";weather="indoor";owner="indoor";ps=23400;ns=43200;cave_weather_observe(actor,7000);has(3,"INDOOR_AUTHORED_MATCH");has(3,"flashlight_enabled=false");torch_on=true;cave_weather_observe(actor,8000);has(4,"flashlight_enabled=true");owner="NPP_ugrnd";cave_weather_observe(actor,9000);has(5,"INDOOR_REVIEW");cave_weather_observe(actor,15000);has(6,"stable_5s");fx=true;cave_weather_observe(actor,16000);has(7,"SPECIAL_STATE_OBSERVED");has(7,"wfx=true");fx=false;blow=2;cave_weather_observe(actor,17000);has(8,"SPECIAL_STATE_OBSERVED");blow=-1;horror=2;cave_weather_observe(actor,18000);has(9,"SPECIAL_STATE_OBSERVED");horror=0;idol=true;cave_weather_observe(actor,19000);has(10,"SPECIAL_STATE_OBSERVED");idol=false;owner="indoor";ps=79200;ns=0;time=86399;cave_weather_observe(actor,20000);has(11,"INDOOR_AUTHORED_MATCH");time=0;ps=0;ns=10800;cave_weather_observe(actor,21000);has(12,"INDOOR_AUTHORED_MATCH");level.get_weather=function()error("synthetic read failure")end;cave_weather_observe(actor,22000);has(13,"WEATHER_OBSERVER_ERROR");cave_weather_observe(actor,23000);assert(#rows==13)
'''
b=pre+p.read_bytes()+b'\n'+post;L=dll.luaL_newstate();dll.luaL_openlibs(L)
try:
 rc=dll.luaL_loadbuffer(L,b,len(b),b'@cave_weather_test');assert rc==0,dll.lua_tolstring(L,-1,None);rc=dll.lua_pcall(L,0,0,0);assert rc==0,dll.lua_tolstring(L,-1,None)
finally:dll.lua_close(L)
print('PASS: actual Lua 5.1 VM, 13 bounded evidence rows and all gates, no engine runtime/input')
