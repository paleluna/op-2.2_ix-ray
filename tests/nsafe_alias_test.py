#!/usr/bin/env python3
"""Test exact Lua alias patch against a mock IX engine lazy loader."""
from pathlib import Path
import argparse,ctypes,os,json,hashlib
from importlib.machinery import SourceFileLoader
ROOT=Path(__file__).resolve().parents[1];LOCAL=ROOT/'.local/nsafe-aliases';mod=SourceFileLoader('nsafe',str(ROOT/'tools/nsafe_alias_patch.py')).load_module()
def main():
    p=argparse.ArgumentParser();p.add_argument('--game-root',required=True,type=Path);a=p.parse_args();dev=a.game_root.resolve(strict=True);assert dev.name.casefold().endswith(' dev');m=json.loads((ROOT/'patches/NSAFE_ALIASES.json').read_text(encoding='utf-8'));b=(LOCAL/'before'/mod.REL).read_bytes();n=(LOCAL/'after'/mod.REL).read_bytes();assert hashlib.sha256(b).hexdigest()==m['before_sha256'] and hashlib.sha256(n).hexdigest()==m['after_sha256'];checks=['patch before/after SHA256']
    dll=dev/'bin_ixray_shape/lua51.dll'
    with os.add_dll_directory(str(dll.parent)):
        api=ctypes.CDLL(str(dll));api.luaL_newstate.restype=ctypes.c_void_p;api.luaL_openlibs.argtypes=[ctypes.c_void_p];api.lua_close.argtypes=[ctypes.c_void_p];api.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];api.luaL_loadbuffer.restype=ctypes.c_int;api.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];api.lua_pcall.restype=ctypes.c_int;api.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];api.lua_tolstring.restype=ctypes.c_char_p;api.lua_settop.argtypes=[ctypes.c_void_p,ctypes.c_int];L=api.luaL_newstate();assert L
        def load(code,name,run=False):
            if api.luaL_loadbuffer(L,code,len(code),name.encode()):raise RuntimeError(api.lua_tolstring(L,-1,None))
            if run and api.lua_pcall(L,0,0,0):raise RuntimeError(api.lua_tolstring(L,-1,None))
            api.lua_settop(L,0)
        try:
            api.luaL_openlibs(L);load(n,'_g_syntax');checks.append('whole _g Lua syntax')
            pre=b'''local loads=0; local ordinary={}; local expected={safe_artefactinformer=true,safe_itemelector=true,safe_stealmanager=true,safe_storageviewer=true,safe_steallogic=true}
setmetatable(_G,{__index=function(t,k) if expected[k] then loads=loads+1; local v={name=k, init=function() return k end}; rawset(t,k,v);return v elseif k=="ordinary_module" then return ordinary end end})
'''
            post=b'''assert(loads==0 and rawget(_G,"safe_artefactinformer")==nil)
assert(safe_ArtefactInformer.init()=="safe_artefactinformer")
assert(safe_ArtefactInformer==safe_artefactinformer and loads==1)
assert(safe_ItemElector==safe_itemelector and safe_StealManager==safe_stealmanager and safe_StorageViewer==safe_storageviewer and safe_StealLogic==safe_steallogic and loads==5)
assert(loadstring("return safe_StealManager.init()")()=="safe_stealmanager")
assert(ordinary_module==ordinary and unknown_other_name==nil and loads==5)
''';load(pre+mod.BLOCK.encode('ascii')+post,'nsafe_alias_mock',True);checks+=['no module eager loading','all five aliases use same canonical instance','old dynamic timer string resolves','unrelated lazy modules unchanged']
        finally:api.lua_close(L)
    out=ROOT/'.local/reports/nsafe-alias-tests.json';out.write_text(json.dumps({'passed':len(checks),'checks':checks,'scope':'syntax/mock engine lazy loader'},indent=2)+'\n',encoding='utf-8');print(json.dumps({'passed':len(checks),'checks':checks},indent=2))
if __name__=='__main__':main()
