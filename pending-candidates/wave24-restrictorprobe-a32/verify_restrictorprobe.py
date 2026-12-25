#!/usr/bin/env python3
"""Read-only exact replay, native shipped Lua syntax, mocked host contracts only."""
from pathlib import Path
import ctypes as C,os,sys,hashlib,json
D=Path(__file__).resolve().parent;R=D.parents[1];sys.path.insert(0,str(R/'tools'));from verify_native_patch_chain import apply_delta
M=json.loads((D/'A32_RESTRICTORPROBE_MANIFEST.json').read_text());H=lambda x:hashlib.sha256(x).hexdigest()
dev=Path(sys.argv[1]).resolve();assert dev.name.casefold().endswith(' dev')
b=M['binder'];old=(dev/M['source_aliases']['scripts']/b['path']).read_bytes();patch=(D/b['patch']).read_bytes()
assert H(old)==b['before_sha256'] and H(patch)==b['patch_sha256']
post=apply_delta(old,patch);assert H(post)==b['after_sha256'];module=(D/M['module']['path']).read_bytes();assert H(module)==M['module']['sha256']
assert H((D/M['target_aliases']['fsgame']).read_bytes())==M['target_aliases']['fsgame_sha256']
bin=dev/M['bin'];handle=os.add_dll_directory(str(bin));lua=C.CDLL(str(bin/'lua51.dll'))
lua.luaL_newstate.restype=C.c_void_p;lua.luaL_openlibs.argtypes=[C.c_void_p];lua.luaL_loadbuffer.argtypes=[C.c_void_p,C.c_char_p,C.c_size_t,C.c_char_p];lua.luaL_loadbuffer.restype=C.c_int
lua.lua_pcall.argtypes=[C.c_void_p,C.c_int,C.c_int,C.c_int];lua.lua_pcall.restype=C.c_int;lua.lua_tolstring.argtypes=[C.c_void_p,C.c_int,C.POINTER(C.c_size_t)];lua.lua_tolstring.restype=C.c_void_p;lua.lua_close.argtypes=[C.c_void_p]
def run(blob,name,execute=False):
 L=lua.luaL_newstate();assert L
 try:
  if execute:lua.luaL_openlibs(L)
  rc=lua.luaL_loadbuffer(L,blob,len(blob),name.encode())
  if not rc and execute:rc=lua.lua_pcall(L,0,0,0)
  if rc:
   n=C.c_size_t();ptr=lua.lua_tolstring(L,-1,C.byref(n));raise RuntimeError(name+': '+C.string_at(ptr,n.value).decode('utf8','replace'))
 finally:lua.lua_close(L)
for name,blob in [('module',module),('binder postimage',post)]:run(blob,name);print('actual Lua DLL syntax PASS',name)
pre=(D/'fixture_mock.lua').read_text(encoding='utf-8-sig');tail=(D/'fixture_mock_tail.lua').read_text(encoding='utf-8-sig')
# Model dispatch calls test callback only as mocked sr_idle condition transition; production module never invokes own callbacks directly.
for case in ('pass','collision','no_client','duplicate','stale_release','blocked_before','blocked_after'):
 blob=pre.replace('@@CASE@@',json.dumps(case)).encode()+b'\n'+module+b'\n'+tail.encode()
 run(blob,case,True);print('mock host scenario PASS',case)
print('PASS exact source replay and 7 simulated contracts; actual runtime not run')
