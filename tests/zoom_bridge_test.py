#!/usr/bin/env python3
"""Lua syntax and exact callback ID/argument/cleanup behavior for zoom bridge."""
from pathlib import Path
import argparse,ctypes,os,json,hashlib
ROOT=Path(__file__).resolve().parents[1];LOCAL=ROOT/'.local/zoom-bridge'
def main():
    p=argparse.ArgumentParser();p.add_argument('--game-root',required=True,type=Path);a=p.parse_args();dev=a.game_root.resolve(strict=True);assert dev.name.casefold().endswith(' dev');m=json.loads((ROOT/'patches/ZOOM_BRIDGE.json').read_text(encoding='utf-8'));checks=[];contents={}
    for row in m['files']:
        f=row['file'];old=(LOCAL/'before'/f).read_bytes();new=(LOCAL/'after'/f).read_bytes();assert hashlib.sha256(old).hexdigest()==row['before_sha256'] and hashlib.sha256(new).hexdigest()==row['after_sha256'];contents[f]=new;checks.append('verified hashes: '+f)
    dll=dev/'bin_ixray_time/lua51.dll'
    with os.add_dll_directory(str(dll.parent)):
        api=ctypes.CDLL(str(dll));api.luaL_newstate.restype=ctypes.c_void_p;api.luaL_openlibs.argtypes=[ctypes.c_void_p];api.lua_close.argtypes=[ctypes.c_void_p];api.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];api.luaL_loadbuffer.restype=ctypes.c_int;api.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];api.lua_pcall.restype=ctypes.c_int;api.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];api.lua_tolstring.restype=ctypes.c_char_p;api.lua_settop.argtypes=[ctypes.c_void_p,ctypes.c_int];L=api.luaL_newstate();assert L
        def load(code,name,run=False):
            if api.luaL_loadbuffer(L,code,len(code),name.encode()):raise RuntimeError(api.lua_tolstring(L,-1,None))
            if run and api.lua_pcall(L,0,0,0):raise RuntimeError(api.lua_tolstring(L,-1,None))
            api.lua_settop(L,0)
        try:
            api.luaL_openlibs(L)
            for f,b in contents.items():load(b,f);checks.append('Lua syntax: '+f)
            b=contents['gamedata/scripts/op22_compat.script'];src=b[b.index(b'local function op22_zoom_callback'):b.index(b'function op22_has_callback')]+b'''\nlocal calls,seen,logs={},{},{}
function SemiLog(msg) logs[#logs+1]=msg end
local owner,weapon={},{}
local binder={object={}}
function binder.object:set_callback(id,fn,who) assert(type(id)=="number");calls[id]=fn and {fn,who} or nil end
function binder:on_zoom_in(item) assert(item==weapon);seen[#seen+1]="in" end
function binder:on_zoom_out(item) assert(item==weapon);seen[#seen+1]="out" end
callback={weapon_zoom_in=51,weapon_zoom_out=52}
bind_zoom_events(binder);calls[51][1](binder,owner,weapon);calls[52][1](binder,owner,weapon);assert(#seen==2);unbind_zoom_events(binder);assert(calls[51]==nil and calls[52]==nil)
callback={on_zoom_in=101,on_zoom_out=102,weapon_zoom_in=51,weapon_zoom_out=52}
bind_zoom_events(binder);assert(calls[101][1]==binder.on_zoom_in and calls[102][1]==binder.on_zoom_out and not calls[51] and not calls[52]);calls[101][1](binder,weapon);calls[102][1](binder,weapon);unbind_zoom_events(binder);assert(#seen==4 and not calls[101] and not calls[102])
callback={};bind_zoom_events(binder);unbind_zoom_events(binder);assert(#logs==2 and binder._op22_zoom_in==nil and binder._op22_zoom_out==nil)
''';load(src,'zoom_bridge_mock',True);checks+=['IX owner+weapon translated into OP active_item for both events','native OP callback preserved and unregister uses exact selected IDs','missing callbacks reported safely, no invalid enum passed']
        finally:api.lua_close(L)
    out=ROOT/'.local/reports/zoom-bridge-tests.json';out.write_text(json.dumps({'passed':len(checks),'checks':checks,'scope':'syntax and mock callback semantics'},indent=2)+'\n',encoding='utf-8');print(json.dumps({'passed':len(checks),'checks':checks},indent=2))
if __name__=='__main__':main()
