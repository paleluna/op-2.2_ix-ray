#!/usr/bin/env python3
import argparse,ctypes
from pathlib import Path
H=Path(__file__).resolve().parent;p=argparse.ArgumentParser();p.add_argument('--lua-dll',required=True,type=Path);a=p.parse_args();body=(H/'op22_early_route_probe.script').read_bytes()
for k,v in (('TAG','route_mock'),('APP','_appdata_ixray_early_mock'),('SCRIPTS','_op22_early_scripts_mock'),('CONFIGS','_op22_early_configs_mock'),('TOKEN','mocktoken')):body=body.replace(('@@'+k+'@@').encode(),v.encode())
body=body.replace(b'@@ROUTES@@',b'{l01_escape={{1,1,0,0},{2,2,0,0},{3,3,0,0}},peshera={{1,1,0,0},{2,2,0,0},{3,3,0,0}}}');body=body.replace(b'@@DRIVE@@',b'false').replace(b'@@CONTROLLER@@',b'');b=(H/'observer-selftest.lua').read_bytes().replace(b'@@PROBE@@',body)
l=ctypes.CDLL(str(a.lua_dll.resolve(strict=True)));l.luaL_newstate.restype=ctypes.c_void_p;l.luaL_openlibs.argtypes=[ctypes.c_void_p];l.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];l.luaL_loadbuffer.restype=ctypes.c_int;l.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];l.lua_pcall.restype=ctypes.c_int;l.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];l.lua_tolstring.restype=ctypes.c_char_p;l.lua_close.argtypes=[ctypes.c_void_p];s=l.luaL_newstate()
try:
 l.luaL_openlibs(s);rc=l.luaL_loadbuffer(s,b,len(b),b'@early-route-mock');assert rc==0,l.lua_tolstring(s,-1,None);rc=l.lua_pcall(s,0,0,0);assert rc==0,l.lua_tolstring(s,-1,None)
finally:l.lua_close(s)
