#!/usr/bin/env python3
"""Lua 5.1 syntax and lifecycle behavior for exact prepared actor guards."""
from pathlib import Path
import argparse,ctypes,os,re,json,hashlib
ROOT=Path(__file__).resolve().parents[1];LOCAL=ROOT/'.local/actor-lifecycle';MANIFEST=ROOT/'patches/ACTOR_LIFECYCLE.json'

def sha(b):return hashlib.sha256(b).hexdigest()
def function_body(b,name):
    start=b.rindex(name);end=re.search(rb'(?m)^end[ \t]*\r?$',b[start:]);assert end
    return b[start:start+end.end()]+b'\n'

def main():
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('--game-root',required=True,type=Path);q=a.parse_args();dev=q.game_root.resolve(strict=True)
    if not dev.name.casefold().endswith(' dev'):raise ValueError('Dev only')
    files=json.loads(MANIFEST.read_text(encoding='utf-8'))['files'];checks=[];contents={}
    for row in files:
        rel=row['file'];old=(LOCAL/'before'/rel).read_bytes();new=(LOCAL/'after'/rel).read_bytes();assert sha(old)==row['before_sha256'] and sha(new)==row['after_sha256'];contents[rel]=new;checks.append('verified source/patch hashes: '+rel)
    dll=dev/'bin_ixray_time/lua51.dll'
    with os.add_dll_directory(str(dll.parent)):
        api=ctypes.CDLL(str(dll));api.luaL_newstate.restype=ctypes.c_void_p;api.luaL_openlibs.argtypes=[ctypes.c_void_p];api.lua_close.argtypes=[ctypes.c_void_p];api.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];api.luaL_loadbuffer.restype=ctypes.c_int;api.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];api.lua_pcall.restype=ctypes.c_int;api.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];api.lua_tolstring.restype=ctypes.c_char_p;api.lua_settop.argtypes=[ctypes.c_void_p,ctypes.c_int];L=api.luaL_newstate();assert L
        def load(code,name,run=False):
            if api.luaL_loadbuffer(L,code,len(code),name.encode()):raise RuntimeError(api.lua_tolstring(L,-1,None))
            if run and api.lua_pcall(L,0,0,0):raise RuntimeError(api.lua_tolstring(L,-1,None))
            api.lua_settop(L,0)
        try:
            api.luaL_openlibs(L)
            for name,b in contents.items():load(b,name);checks.append('Lua syntax: '+name)
            src=b"se_respawn={}; lc_binder={}; object_binder={update=function() end}; db={actor=nil,storage={}}; local switched=0;\n"+function_body(contents['gamedata/scripts/cse/se_respawn.script'],b'function se_respawn:update_online()')+function_body(contents['gamedata/scripts/binders/bind_lc.script'],b'function lc_binder:update(delta)')+function_body(contents['gamedata/scripts/xr_logic.script'],b'function try_switch_to_another_section(npc, st)')
            src+=b'''\nlocal calls=0
local vec={distance_to=function() calls=calls+1; return 100 end}
local actor={position=function() return vec end}
local npc={id=function() return 1 end,position=function() return vec end,name=function() return "test" end}
local resp={respawn_radius=10,position=vec,execute=function(self,online) assert(online);calls=calls+1 end}
local lc={object=npc,sms_sent=true}
se_respawn.update_online(resp);lc_binder.update(lc,0);assert(calls==0)
function switch_to_section() switched=switched+1;return true end
function pick_section_from_condlist() return "next" end
function distance_between(a,b) assert(a);return 100 end
function time_global() return 10 end
function abort() error("unexpected abort") end
db.storage[1]={activation_time=0}
local function rule(name) return {logic={{name=name,v1=5,condlist={}}}} end
assert(not try_switch_to_another_section(npc,rule("on_actor_dist_ge_nvis")))
assert(not try_switch_to_another_section(npc,rule("on_actor_not_in_zone")))
assert(try_switch_to_another_section(npc,rule("on_timer")))
assert(switched==1)
db.actor=actor
se_respawn.update_online(resp);lc_binder.update(lc,0);assert(calls==3)
assert(try_switch_to_another_section(npc,rule("on_actor_dist_ge_nvis")));assert(switched==2)
''';load(src,'actor_lifecycle_mock',True);checks+=['actor absent: respawn and level changers defer, do not access coordinates','actor absent: actor-specific positive and negative rules false; timer still switches','actor present: original distance and respawn behavior preserved']
        finally:api.lua_close(L)
    out=ROOT/'.local/reports/actor-lifecycle-tests.json';out.write_text(json.dumps({'passed':len(checks),'checks':checks,'scope':'syntax and mocked lifecycle only'},indent=2)+'\n',encoding='utf-8');print(json.dumps({'passed':len(checks),'checks':checks},indent=2))
if __name__=='__main__':main()
