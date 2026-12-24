#!/usr/bin/env python3
"""Actual staged Lua VM execution of extracted healing controls with fenced synthetic mocks; NOT native gameplay proof."""
from pathlib import Path
import argparse,ctypes,hashlib,json
P=argparse.ArgumentParser(description=__doc__);P.add_argument('--game-root',type=Path,required=True);a=P.parse_args();dev=a.game_root.resolve(strict=True);assert dev.name.casefold().endswith(' dev');h=Path(__file__).resolve().parent;p=h/'intended_nav_controller_wave13.lua';raw=p.read_bytes();s=raw.decode('ascii').replace('\r\n','\n');a0=s.index('local function heal_item_id(actor)');a1=s.index('local function unique_potion(actor)',a0);m0=s.index(' if label=="HEAL_INVENTORY" then');m1=s.index(' if label=="POTION_INVENTORY" then',m0);t0=s.index('local function heal_tick(actor,now)');t1=s.index('-- Teardown during actual potion level transition',t0)
pre='''
local nav={};local actor={health=.058154825, radiation=0, psy_health=1};local se;local items={};local log={};local inputs={};local endwhy;local reviewlabel;local state={normal=true,legacy=true,safe=true};local next_segment=nil;local seen={};local captures={}
function actor:id()return 0 end
function actor:iterate_inventory(f,_)for _,o in ipairs(items) do f(nil,o) end end
local function obj(id,sec,parent)return {id=function()return id end,section=function()return sec end,parent_id=parent,section_name=function()return sec end}end
local function server_object(id)if se and id==17 then return se end end
local function finite(n)return type(n)=="number" and n==n and math.abs(n)<100000000 end
local function inv_count(a,sec)local n=0;a:iterate_inventory(function(_,o)if o:section()==sec then n=n+1 end end,a);return n end
local function emit(s)log[#log+1]=s end
local function end_control(why,ok)endwhy=why;nav.phase="done";assert(not ok)end
local function review_start(label,now)reviewlabel=label;nav.phase="review";nav.label=label end
local function risk()return state.safe,"mock_hazard" end
local function basic()return true end
local function normal()return state.normal end
local function inv_menu()return state.legacy and {} or nil end
local function establish_legacy_inventory()return state.legacy end
local function restore_legacy_menu()inputs[#inputs+1]="restore" end
local function tap(name)inputs[#inputs+1]=name;return true end
local function tap_raw(dik,label)inputs[#inputs+1]=label;return true end
local function begin_segment(name,a,now)next_segment=name;nav.stage=name;nav.phase="route"end
local function snapshot(label,details,when)seen[label]=true;log[#log+1]=label end
local function review_command()return nil,nil end
local cursor={x=0,y=0};function SetCursorPosition(v)cursor=v end;function GetCursorPosition()return cursor end
function vector2()return {set=function(self,x,y)self.x=x;self.y=y;return self end}end
DIK_keys={MOUSE_1=1,MOUSE_2=2}
local function reset(hp,which,parent)
 nav={};actor.health=hp;actor.radiation=0;actor.psy_health=1;items=which and {obj(17,"medkit",0)} or {};se=which and obj(17,"medkit",parent or 0) or nil;log={};inputs={};endwhy=nil;reviewlabel=nil;state={normal=true,legacy=true,safe=true};next_segment=nil;seen={};captures={}
end
'''
post='''
reset(.65,true);assert(heal_start(actor,1)==false and #inputs==0 and reviewlabel==nil and inv_count(actor,"medkit")==1)
reset(.058154825,true);assert(heal_start(actor,1)==true and nav.stage=="heal" and nav.heal_id==17 and reviewlabel=="HEAL_INVENTORY" and #inputs==0)
process_review(actor,"INVENTORY",2);assert(nav.phase=="heal_inventory_wait" and inputs[1]=="kINVENTORY")
state.normal=false;heal_tick(actor,2000);assert(reviewlabel=="HEAL_UI")
process_review(actor,"SELECT,350,240",2001);assert(reviewlabel=="HEAL_CONTEXT" and inputs[2]=="HEAL_VISUAL_SELECT" and not nav.heal_requested and inv_count(actor,"medkit")==1)
process_review(actor,"USE,415,305",2002);assert(nav.phase=="heal_verify" and nav.heal_requested and inputs[3]=="restore" and inputs[4]=="HEAL_VISUAL_USE" and inv_count(actor,"medkit")==1)
actor.health=.358154825;local ok,why=heal_outcome(actor);assert(not ok and why=="actual_medkit_id_not_yet_consumed")
items={};se=nil;actor.health=.058154825;local ok,why=heal_outcome(actor);assert(not ok and why=="actual_health_improvement_not_yet_proven")
actor.health=.358154825;local ok,delta=heal_outcome(actor);assert(ok and math.abs(delta-.3)<1e-6)
heal_tick(actor,2003);assert(nav.heal_verified and reviewlabel=="HEAL_CLOSE" and next_segment==nil)
process_review(actor,"CLOSE",2004);assert(nav.phase=="heal_hud_wait" and inputs[5]=="restore" and inputs[6]=="kINVENTORY")
state.normal=true;heal_tick(actor,2005);assert(nav.phase=="heal_capture_wait" and seen.SEED_HEALED and next_segment==nil)
captures.SEED_HEALED=true;heal_tick(actor,2006);assert(next_segment=="farm" and nav.phase=="route")
reset(.058154825,false);assert(heal_start(actor,0) and endwhy=="low_native_health_no_unique_genuine_zvez_medkit" and #inputs==0)
reset(.058154825,true,44);assert(heal_start(actor,0) and endwhy=="low_native_health_no_unique_genuine_zvez_medkit" and #inputs==0)
reset(.058154825,true);state.safe=false;assert(heal_start(actor,0) and endwhy=="healing_seed_unsafe_mock_hazard" and #inputs==0)
reset(.058154825,true);heal_start(actor,0);actor.health=.251;process_review(actor,"INVENTORY",1);assert(next_segment=="farm" and #inputs==0 and inv_count(actor,"medkit")==1)
reset(.058154825,true);heal_start(actor,0);nav.label="HEAL_UI";process_review(actor,"USE,1,1",1);assert(endwhy=="legacy_healing_command_not_allowed" and #inputs==0 and inv_count(actor,"medkit")==1)
reset(.058154825,true);heal_start(actor,0);nav.label="HEAL_CONTEXT";nav.heal_context=true;items={};se=nil;process_review(actor,"USE,1,1",1);assert(endwhy=="native_legacy_heal_unique_medkit_lost" and #inputs==0)
'''
body=(pre+s[a0:a1]+'\nlocal function process_review(actor,cmd,now)\n local label=nav.label\n'+s[m0:m1]+'\nend\n'+s[t0:t1]+post).encode('ascii');dll=dev/'bin_ixray_wave13/lua51.dll';l=ctypes.CDLL(str(dll));l.luaL_newstate.restype=ctypes.c_void_p;l.luaL_openlibs.argtypes=[ctypes.c_void_p];l.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];l.luaL_loadbuffer.restype=ctypes.c_int;l.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];l.lua_pcall.restype=ctypes.c_int;l.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];l.lua_tolstring.restype=ctypes.c_char_p;l.lua_close.argtypes=[ctypes.c_void_p];state=l.luaL_newstate();assert state;tryerr=None
try:
 l.luaL_openlibs(state);rc=l.luaL_loadbuffer(state,body,len(body),b'actual_wave13_heal_mock_controls');assert rc==0,l.lua_tolstring(state,-1,None);rc=l.lua_pcall(state,0,0,0);assert rc==0,l.lua_tolstring(state,-1,None)
finally:l.lua_close(state)
print(json.dumps({'status':'PASS actual Wave13 Lua VM synthetic fenced healing control tests, no gameplay proof','controller_sha256':hashlib.sha256(raw).hexdigest(),'mock_body_sha256':hashlib.sha256(body).hexdigest(),'native_lua_dll_sha256':hashlib.sha256(dll.read_bytes()).hexdigest(),'controls':['normal healthy actor skips and keeps actual mock medkit','low actor requires unique owned matching native mock item','ordinary inventory and reviewed context SELECT then USE input only','health gain without consumption rejected','consumption without improvement rejected','actual mock health delta+consumed ID required','close HUD and actual capture gate before farm route','no medkit rejected','wrong owner rejected','hazard rejected','natural recovery preserves medkit','wrong review stage rejected','disappeared item rejected'],'game_launched':False},indent=2))
