#!/usr/bin/env python3
import argparse,ctypes,json
from pathlib import Path
H=Path(__file__).resolve().parent;p=argparse.ArgumentParser();p.add_argument('--lua-dll',required=True,type=Path);p.add_argument('--full-route-mock',action='store_true');a=p.parse_args();b=(H/'doctor-nav-selftest.lua').read_bytes().replace(b'@@CONTROLLER@@',(H/'doctor_nav_controller.lua').read_bytes());route=b'false';
if a.full_route_mock:
 x=json.loads((H/'CORDON_DOCTOR_AI_ROUTE.json').read_bytes());route=('{'+','.join('{%d,%.4f,%.4f,%.4f}'%(i,*p) for i,p in enumerate(x['full_path_points'],1))+'}').encode('ascii')
b=b.replace(b'@@REAL_ROUTE@@',route)
l=ctypes.CDLL(str(a.lua_dll.resolve(strict=True)));l.luaL_newstate.restype=ctypes.c_void_p;l.luaL_openlibs.argtypes=[ctypes.c_void_p];l.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];l.luaL_loadbuffer.restype=ctypes.c_int;l.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];l.lua_pcall.restype=ctypes.c_int;l.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];l.lua_tolstring.restype=ctypes.c_char_p;l.lua_close.argtypes=[ctypes.c_void_p];s=l.luaL_newstate()
try:
 l.luaL_openlibs(s);rc=l.luaL_loadbuffer(s,b,len(b),b'@doctor-controller-mock');assert rc==0,l.lua_tolstring(s,-1,None);rc=l.lua_pcall(s,0,0,0);assert rc==0,l.lua_tolstring(s,-1,None)
finally:l.lua_close(s)
