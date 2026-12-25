#!/usr/bin/env python3
"""Lightweight standalone actual Lua extraction of optional one-medkit preparation. Mock native actor/input calls; no game."""
from pathlib import Path
import ctypes, hashlib, sys
src=Path(sys.argv[1]).read_bytes();dll=Path(sys.argv[2]);i=src.index(b'local function action_valid');j=src.index(b'local function actor_safe',i);func=src[i:j]
model=br'''
local S, actor, registry, inventory, clock, presses, releases, created, logs, blocked, physical, action_missing
local function close(x,y)return math.abs(x-y)<.000002 end
local function log(s)logs[#logs+1]=s end
key_bindings={kUSE_MEDKIT=1,kQUICK_SAVE=2,kNOTBINDED=240};DIK_keys={DIK_LBRACKET=47,DIK_MOUSE_1=1001,DIK_MOUSE_2=1002,DIK_MOUSE_3=1003};clsid={obj_medkit=77}
level={is_block_action=function(a)return blocked end,press_action=function(d)assert(d==47);presses=presses+1 end,release_action=function(d)assert(d==47);releases=releases+1 end}
function any_binded_key_for_action_pressed_c(a)return physical end
function key_state(d)return physical end
function bind_to_dik(a,slot)if a==1 and not action_missing and slot==0 then return 47 end return -1 end
function dik_to_bind(d)return d==47 and 1 or -1 end
local cfg={section_exist=function(_,s)return s=='medkit' end,r_float=function(_,s,k)assert(s=='medkit' and k=='eat_health');return .3 end,line_exist=function()return false end};function system_ini()return cfg end
function device()return {dwtime_continual=clock}end
local function make(id)
 local o={id=id,parent_id=0};function o:section_name()return 'medkit'end;function o:story_id()return -1 end
 local c={};function c:id()return id end;function c:section()return 'medkit'end;function c:clsid()return 77 end
 registry[id]=o;inventory[id]=c;return o
end
local sim={};function sim:create(sec,pos,node,g,parent)assert(sec=='medkit' and parent==0);created=created+1;return make(100+created)end;function sim:object(id)return registry[id]end;function alife()return sim end
local function reset(hp)
 S={phase='wait',synthetic_medkit=true};clock=0;presses=0;releases=0;created=0;logs={};blocked=false;physical=false;action_missing=false;registry={};inventory={}
 actor={health=hp,radiation=0};function actor:id()return 0 end;function actor:position()return {}end;function actor:level_vertex_id()return 5 end;function actor:game_vertex_id()return 7 end;function actor:iterate_inventory(f)for _,v in pairs(inventory)do f(nil,v)end end
end
'''
tests=br'''
reset(.396);assert(input_clear() and binding()==47);medkit_spawn(actor);assert(created==1 and S.medkit_id==101 and S.phase=='heal_owned');medkit_tick(actor);assert(presses==1 and releases==1 and S.phase=='heal_effect');medkit_tick(actor);assert(presses==1 and releases==1 and S.phase=='heal_effect');actor.health=.696;registry[101]=nil;inventory[101]=nil;clock=1000;medkit_tick(actor);assert(S.phase=='heal_settle');clock=3999;medkit_tick(actor);assert(S.phase=='heal_settle');clock=4000;medkit_tick(actor);assert(S.phase=='wait' and S.medkit_verified and presses==1 and releases==1 and created==1)
reset(.6);assert(not pcall(medkit_spawn,actor) and created==0 and presses==0)
reset(.2);assert(not pcall(medkit_spawn,actor) and created==0)
reset(.396);make(777);assert(not pcall(medkit_spawn,actor) and created==0)
reset(.396);blocked=true;assert(not pcall(medkit_spawn,actor) and created==0)
reset(.396);physical=true;assert(not pcall(medkit_spawn,actor) and created==0)
reset(.396);action_missing=true;assert(not pcall(medkit_spawn,actor) and created==0)
reset(.396);medkit_spawn(actor);make(777);assert(not pcall(medkit_tick,actor) and presses==0)
reset(.396);medkit_spawn(actor);medkit_tick(actor);actor.health=.50;registry[101]=nil;inventory[101]=nil;clock=1000;medkit_tick(actor);assert(S.phase=='heal_effect' and presses==1);clock=31000;assert(not pcall(medkit_tick,actor) and presses==1)
print('PASS optional medkit extracted Lua model: one unique native class + exact [ press/release, no repeat, missing/duplicate/unsafe/binding refusal, actual HP delta + disappearance + three-second settle required; no mock actor setter in fixture.')
'''
code=model+func+tests;l=ctypes.CDLL(str(dll));l.luaL_newstate.restype=ctypes.c_void_p;l.luaL_openlibs.argtypes=[ctypes.c_void_p];l.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];l.luaL_loadbuffer.restype=ctypes.c_int;l.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];l.lua_pcall.restype=ctypes.c_int;l.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];l.lua_tolstring.restype=ctypes.c_char_p;l.lua_close.argtypes=[ctypes.c_void_p];s=l.luaL_newstate();l.luaL_openlibs(s)
try:
 rc=l.luaL_loadbuffer(s,code,len(code),b'@medkit_model');assert not rc,l.lua_tolstring(s,-1,None);rc=l.lua_pcall(s,0,0,0);assert not rc,l.lua_tolstring(s,-1,None)
finally:l.lua_close(s)
print('probe_sha256',hashlib.sha256(src).hexdigest(),'lua_sha256',hashlib.sha256(dll.read_bytes()).hexdigest())
