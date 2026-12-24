#!/usr/bin/env python3
"""Synthetic branch tests of isolated input controller in actual LuaJIT, not game runtime proof."""
from pathlib import Path
import ctypes as C,json,sys
p=Path(__file__).parent
controller=(p/'stationary_heal15_controller.lua').read_bytes()
pre=r'''
local records={};local actions={};local now=0;local scenario=SCENARIO
local alive_medkit=true;local actor={health=.06,radiation=0,psy_health=1}
local medkit={};function medkit:section()return "medkit"end;function medkit:clsid()return 22 end;function medkit:id()return 39451 end
local rat={range=27};function rat:id()return 38943 end;function rat:name()return "rat_weak1"end;function rat:position()return {x=self.range,y=0,z=0}end;function rat:relation()return 2 end;function rat:see()return scenario=="visible" and now>=2000 end;function rat:best_enemy()if scenario=="target" and now>=2000 then return actor end end
local function emit(s)records[#records+1]=s end
local function dist(a,b)return math.sqrt((a.x-b.x)^2+(a.y-b.y)^2+(a.z-b.z)^2)end
local seen={SEED_BASELINE=true};local captures={SEED_BASELINE=true};local route_valid={l01_escape=true}
local function snapshot(k,s)seen[k]=true;captures[k]=true;emit("MILESTONE label="..k)end
local function guard()return true end;local function gate()return true end;local function normal()return true end
function actor:id()return 0 end;function actor:alive()return true end;function actor:position()return {x=0,y=0,z=0}end
function actor:has_info(n)return n=="zvezdochet_talk_start" or n=="x_first_run" or n=="global_dialogs"end
function actor:enemy_see_actor()return false end;function actor:relation(o)return 2 end
function actor:iterate_inventory(f,d)if alive_medkit then f(d,medkit)end end
function time_global()return now end;function app_ready()return true end;function story_object()return nil end;function device()return {frame=now,precache_frame=0,is_paused=function()return false end}end
function key_state()return false end;function any_binded_key_for_action_pressed_c()return false end;function bind_to_dik(a,i)return a end;function dik_to_bind(d)return d end
local function press(d)actions[#actions+1]=d;if d==47 then alive_medkit=false end end
level={present=function()return true end,name=function()return "l01_escape"end,is_block_action=function()return false end,press_action=press,release_action=function()end}
DIK_keys={DIK_LBRACKET=47,DIK_F5=63,DIK_MOUSE_1=101,DIK_MOUSE_2=102,DIK_MOUSE_3=103};key_bindings={kUSE_MEDKIT=47,kQUICK_SAVE=63,kNOTBINDED=99}
clsid={obj_medkit=22};game={has_active_tutorial=function()return false end};game_object={enemy=2};db={actor=actor,zone_by_name={},creatures={rat},storage={[38943]={active_section="mob_home"}}}
amk_anoms={get_nearest_anomaly_for_pos=function()return 1,nil,nil,20 end,is_anomaly=function()return false end};u3_utils={can_save=function()return true end};function isAliveEntity()return true end
function server_object(id)if alive_medkit and id==39451 then return {parent_id=0,section_name=function()return "medkit"end}end end
local controller_tick,controller_stop
'''
post=r'''
for ms=0,45000,100 do
 now=ms
 if now>=1500 then rat.range=20 end
 if not alive_medkit and now>=5000 and scenario~="no_effect" then actor.health=.36 end
 if scenario=="damage" and now>=2000 then actor.health=.02 end
 controller_tick(actor)
end
local lines=table.concat(records,"\n");assert(actions[1]==47 and #actions>=1)
if scenario=="pass" then
 assert(#actions==2 and actions[2]==63);assert(lines:find("CONTROL_PASS",1,true));assert(lines:find("INTENDED_HEAL_NATIVE_CONSUMED",1,true));assert(lines:find("nearest_hostile=20.000",1,true));assert(lines:find("SEED_HEALED",1,true))
else
 assert(#actions==1 and not lines:find("CONTROL_PASS",1,true));assert(lines:find("CONTROL_PARTIAL",1,true));if scenario=="no_effect" then assert(lines:find("native_heal_effect_not_proven_within_30s",1,true))elseif scenario=="damage" then assert(lines:find("actual_health_decline",1,true))else assert(lines:find("actual_hostile_vision_or_target_actor_38943",1,true))end
end
return #actions
'''
l=C.CDLL(sys.argv[1]);l.luaL_newstate.restype=C.c_void_p;l.luaL_openlibs.argtypes=[C.c_void_p];l.luaL_loadbuffer.argtypes=[C.c_void_p,C.c_char_p,C.c_size_t,C.c_char_p];l.luaL_loadbuffer.restype=C.c_int;l.lua_pcall.argtypes=[C.c_void_p,C.c_int,C.c_int,C.c_int];l.lua_pcall.restype=C.c_int;l.lua_tolstring.argtypes=[C.c_void_p,C.c_int,C.c_void_p];l.lua_tolstring.restype=C.c_char_p;l.lua_close.argtypes=[C.c_void_p]
out=[]
for scenario in ('pass','damage','target','visible','no_effect'):
 b=pre.replace('SCENARIO','"'+scenario+'"').encode()+b'\n'+controller+b'\n'+post.encode();s=l.luaL_newstate()
 try:
  l.luaL_openlibs(s);assert l.luaL_loadbuffer(s,b,len(b),b'@heal15_synthetic')==0,l.lua_tolstring(s,-1,None);assert l.lua_pcall(s,0,1,0)==0,(scenario,l.lua_tolstring(s,-1,None));out.append({'case':scenario,'status':'PASS','mocked_input_count':int(l.lua_tolstring(s,-1,None))})
 finally:l.lua_close(s)
print(json.dumps({'status':'SYNTHETIC_LUA_VM_TESTS_PASS_NOT_GAME_RUNTIME','cases':out},indent=2))
