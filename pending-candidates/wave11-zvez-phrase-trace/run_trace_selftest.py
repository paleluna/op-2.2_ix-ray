#!/usr/bin/env python3
"""Mock trace helper on exact Wave11 Lua DLL. No game launch, no fixture writes."""
import argparse,ctypes
from pathlib import Path
H=Path(__file__).resolve().parent
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--lua-dll',required=True,type=Path);p.add_argument('--skip-intro-mock',action='store_true');a=p.parse_args()
helper=(H/'trace_helpers.lua').read_bytes()
for k,v in ((b'APP',b'_appdata_ixray_ztrace_mock'),(b'SCRIPTS',b'_op22_ztrace_scripts_mock'),(b'CONFIGS',b'_op22_ztrace_configs_mock'),(b'SKIP',b'true' if a.skip_intro_mock else b'false')):helper=helper.replace(b'@@'+k+b'@@',v)
b=(H/'trace-selftest.lua').read_bytes().replace(b'@@TRACE_HELPER@@',helper)
l=ctypes.CDLL(str(a.lua_dll.resolve(strict=True)));l.luaL_newstate.restype=ctypes.c_void_p;l.luaL_openlibs.argtypes=[ctypes.c_void_p];l.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];l.luaL_loadbuffer.restype=ctypes.c_int;l.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];l.lua_pcall.restype=ctypes.c_int;l.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];l.lua_tolstring.restype=ctypes.c_char_p;l.lua_close.argtypes=[ctypes.c_void_p];s=l.luaL_newstate()
try:
    l.luaL_openlibs(s);rc=l.luaL_loadbuffer(s,b,len(b),b'@trace-mock');assert rc==0,l.lua_tolstring(s,-1,None);rc=l.lua_pcall(s,0,0,0);assert rc==0,l.lua_tolstring(s,-1,None)
finally:l.lua_close(s)
