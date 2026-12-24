#!/usr/bin/env python3
"""Synthetic adversarial gate test with exact Lua source and game Lua DLL; never launches game."""
from pathlib import Path
import argparse,ctypes,hashlib
p=Path(__file__).resolve().parent
P=p/'op22_satiety_passive_bolt_v2_probe.script'
source=P.read_bytes();start=source.index(b'local function inventory_control(a)');end=source.index(b'local function safe(a)',start)
rule=source[start:end]
mock=b'''
local S,logs={},{}
local function log(s)logs[#logs+1]=s end
op22_compat={slots={BOLT=6,OUTFIT=7}}
local inv,servers,online,slots={}, {}, {}, {}
local belt,outfit=0,nil
local a={id=function()return 0 end}
function a:iterate_inventory(f,d)for _,o in ipairs(inv)do assert(f(d,o)==false)end end
function a:iterate_belt(f)for i=1,belt do f({})end end
function a:item_in_slot(n) if n==7 and outfit then return outfit end return slots[n] end
function alife()return {object=function(self,i)return servers[i] end}end
level={object_by_id=function(i)return online[i] end}
local function add(id,sec,parent,with_server,server_online)
 local o={id=function()return id end,section=function()return sec end,parent=function()return {id=function()return parent end}end}
 inv[#inv+1]=o;online[id]=o
 if with_server then servers[id]={id=id,parent_id=parent,online=server_online,section_name=function()return sec end}end
 return o
end
local function reset()
 S={};logs={};inv,servers,online,slots={}, {}, {}, {};belt=0;outfit=nil;op22_compat.slots.BOLT=6
 add(1,"device_torch",0,true,true);add(2,"device_pda",0,true,true);add(39450,"wpn_pm",0,true,true)
end
local function bolt(id,parent,with_server,slot)
 local o=add(id,"bolt",parent,with_server,true);slots[slot]=o;return o
end
'''
cases=[
('without transient','reset();assert(inventory_control(a));assert(inventory_control(a));assert(S.bolt_id==65535)'),
('one exact transient','reset();bolt(458,0,false,6);assert(inventory_control(a));assert(inventory_control(a));assert(S.bolt_id==458)'),
('wrong slot','reset();bolt(458,0,false,5);assert(not inventory_control(a))'),
('ALife persistent bolt','reset();bolt(458,0,true,6);assert(not inventory_control(a))'),
('wrong client parent','reset();bolt(458,3,false,6);assert(not inventory_control(a))'),
('two bolts','reset();bolt(458,0,false,6);bolt(459,0,false,5);assert(not inventory_control(a))'),
('unrelated extra','reset();bolt(458,0,false,6);add(501,"medkit",0,false,false);assert(not inventory_control(a))'),
('missing original','reset();table.remove(inv,2);bolt(458,0,false,6);assert(not inventory_control(a))'),
('duplicate original','reset();bolt(458,0,false,6);inv[#inv+1]=inv[1];assert(not inventory_control(a))'),
('missing ALife original','reset();servers[2]=nil;assert(not inventory_control(a))'),
('offline original','reset();servers[2].online=false;assert(not inventory_control(a))'),
('wrong original server parent','reset();servers[2].parent_id=3;assert(not inventory_control(a))'),
('lookup missing bolt','reset();bolt(458,0,false,6);online[458]=nil;assert(not inventory_control(a))'),
('slot6 hidden noninventory','reset();slots[6]=add(458,"bolt",0,false,false);table.remove(inv,#inv);assert(not inventory_control(a))'),
('bolt changes identity','reset();bolt(458,0,false,6);assert(inventory_control(a));table.remove(inv,#inv);bolt(459,0,false,6);assert(not inventory_control(a))'),
('bolt vanishes','reset();bolt(458,0,false,6);assert(inventory_control(a));table.remove(inv,#inv);slots[6]=nil;assert(not inventory_control(a))'),
('late bolt appears','reset();assert(inventory_control(a));bolt(458,0,false,6);assert(not inventory_control(a))'),
('belt influence','reset();bolt(458,0,false,6);belt=1;assert(not inventory_control(a))'),
('outfit influence','reset();bolt(458,0,false,6);outfit={};assert(not inventory_control(a))'),
('wrong compatibility mapping','reset();bolt(458,0,false,6);op22_compat.slots.BOLT=5;assert(not inventory_control(a))')]
def main():
 q=argparse.ArgumentParser();q.add_argument('--dll',type=Path,required=True);a=q.parse_args();lua=ctypes.CDLL(str(a.dll));lua.luaL_newstate.restype=ctypes.c_void_p
 lua.luaL_openlibs.argtypes=[ctypes.c_void_p];lua.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];lua.luaL_loadbuffer.restype=ctypes.c_int;lua.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];lua.lua_pcall.restype=ctypes.c_int;lua.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];lua.lua_tolstring.restype=ctypes.c_char_p;lua.lua_close.argtypes=[ctypes.c_void_p]
 for name,test in cases:
  blob=mock+rule+test.encode('ascii')+b'\n';s=lua.luaL_newstate()
  try:
   lua.luaL_openlibs(s);rc=lua.luaL_loadbuffer(s,blob,len(blob),b'@test_transient_bolt_gate');assert rc==0,(name,lua.lua_tolstring(s,-1,None));rc=lua.lua_pcall(s,0,0,0);assert rc==0,(name,lua.lua_tolstring(s,-1,None))
  finally:lua.lua_close(s)
  print('PASS',name)
 print('SYNTHETIC_ONLY',len(cases),'rule_sha',hashlib.sha256(rule).hexdigest(),'dll_sha',hashlib.sha256(a.dll.read_bytes()).hexdigest())
if __name__=='__main__':main()