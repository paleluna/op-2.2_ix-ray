#!/usr/bin/env python3
"""Offline exact patch and real Lua format evidence; no live source/game/save writes."""
from pathlib import Path
import hashlib, json, tempfile, subprocess, ctypes, sys
D=Path(__file__).resolve().parent
R=D.parent.parent
M=json.loads((D/'SAVE_MENU_HEALTH_DIAGNOSTIC.json').read_text(encoding='utf-8'))
H=lambda x: hashlib.sha256(x).hexdigest()
GIT=Path(r'C:\Program Files\Git\cmd\git.exe')

def check_lua(old,new,post):
    dll=ctypes.CDLL(str(R/'.local/build/Engine-x64-Windows/bin/RelWithDebInfo/lua51.dll'));P=ctypes.c_void_p
    for n,args,res in [('luaL_newstate',[],P),('luaL_openlibs',[P],None),('luaL_loadbuffer',[P,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p],ctypes.c_int),('lua_pcall',[P,ctypes.c_int,ctypes.c_int,ctypes.c_int],ctypes.c_int),('lua_tolstring',[P,ctypes.c_int,ctypes.POINTER(ctypes.c_size_t)],ctypes.c_char_p),('lua_close',[P],None)]: f=getattr(dll,n);f.argtypes=args;f.restype=res
    L=dll.luaL_newstate();assert L
    try:
        dll.luaL_openlibs(L)
        assert dll.luaL_loadbuffer(L,post,len(post),b'@actual_postimage')==0,dll.lua_tolstring(L,-1,None)
        # Compile entire postimage, do not execute UI module. Execute only exact old/new field blocks with mocked getter and logger.
        code=b"""local function original(v)
 local count=0; local sg={actor_health=function()count=count+1;return v end}
 local translate=function()return 'Health'end
 """+old+b"""
 return health,count
end
local function diagnostic(v,enable,mode)
 local count,logs=0,{}; local sg={actor_health=function()count=count+1;return v end}
 local translate=function()return 'Health'end; local fname='probe'
 local engine_log=enable and function(s)table.insert(logs,s)end or nil
 local function system_ini()
  if mode=='null' then return nil end
  return {section_exist=function(self,s)assert(s=='op22_compatibility');return mode~='no_section'end,
   line_exist=function(self,s,k)assert(s=='op22_compatibility' and k=='save_menu_health_diagnostics' and mode~='no_section');return mode~='no_flag'end,
   r_bool=function(self,s,k)assert(s=='op22_compatibility' and k=='save_menu_health_diagnostics' and mode~='no_section' and mode~='no_flag');return mode=='true'end}
 end
 """+new+b"""
 return health,count,logs
end
for _,case in ipairs({{0.6027538776397705,60},{0.05,5},{0,0},{1,100}}) do
 local v,want=unpack(case); local a,n=original(v); local b,m,logs=diagnostic(v,true,'true')
 assert(a==b and n==1 and m==1 and #logs==1)
 assert(a==string.char(92)..string.format('nHealth: %d%%',want),a)
 assert(string.find(logs[1],string.format('raw=%.9f',v),1,true))
 assert(string.find(logs[1],string.format('rendered=%q',a),1,true))
 for _,mode in ipairs({'null','no_section','no_flag','false'}) do
  local c,k,none=diagnostic(v,true,mode);assert(c==a and k==1 and #none==0)
 end
 local c,k,none=diagnostic(v,false,'true');assert(c==a and k==1 and #none==0)
end
return 'PASS: actual Lua formatting 60/5/0/100, diagnostic equals original; 1 getter; logger nil safe; config null/missing/false no log'
"""
        assert dll.luaL_loadbuffer(L,code,len(code),b'@format_compare')==0,dll.lua_tolstring(L,-1,None)
        assert dll.lua_pcall(L,0,1,0)==0,dll.lua_tolstring(L,-1,None)
        print(dll.lua_tolstring(L,-1,None).decode())
    finally: dll.lua_close(L)

def check_native(new,t):
    v=t/'native_guard';v.mkdir()
    cpp=v/'guard.cpp'
    head=b"""#include <cassert>
#include <cstring>
struct Settings { bool section, line, value; bool section_exist(const char* x) { assert(!strcmp(x,"op22_compatibility"));return section; } bool line_exist(const char* x,const char* k) { assert(section && !strcmp(x,"op22_compatibility") && !strcmp(k,"save_menu_health_diagnostics"));return line; } bool r_bool(const char* x,const char* k) { assert(section && line && !strcmp(x,"op22_compatibility") && !strcmp(k,"save_menu_health_diagnostics"));return value; } };
Settings* pSettings=nullptr; int logs=0; int getters=0; void Msg(const char*,...) {++logs;}
struct Actor {float get_health(){++getters; return 0.6027538776397705f;}};
struct Obj {unsigned ID=0;};
float probe(Settings* cfg) {pSettings=cfg;Actor a;Actor* actor=&a;Obj o;Obj* object=&o;const char* saved_game_name="probe";float m_actor_health=0;
"""
    tail=b"""
return m_actor_health;}
int main(){Settings none{false,false,false},missing{true,false,false},off{true,true,false},on{true,true,true};Settings* cases[]={nullptr,&none,&missing,&off,&on};for(int i=0;i<5;++i){ logs=0;getters=0;assert(probe(cases[i])==0.6027538776397705f);assert(getters==1 && logs==(i==4?1:0));} }
"""
    cpp.write_bytes(head+new+tail)
    vs=Path(r'C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\Common7\Tools\VsDevCmd.bat'); assert vs.is_file()
    cmd=f'call "{vs}" -arch=x64 -host_arch=x64 >nul && cl /nologo /EHsc guard.cpp /Fe:guard.exe'
    (v/'compile.cmd').write_text('@echo off\n'+cmd+'\n',encoding='ascii')
    subprocess.run(['cmd.exe','/d','/c','compile.cmd'],cwd=v,check=True)
    subprocess.run([str(v/'guard.exe')],cwd=v,check=True)
    print('PASS native exact guard C++: null/missing section/missing key/false = no log; true = one log; assigned value identical')

def main():
    with tempfile.TemporaryDirectory(prefix='op22-save-health-') as td:
        t=Path(td)
        for row in M['files']:
            src=Path(row['source']); original=src.read_bytes(); assert H(original)==row['before_sha256']
            patch=D/row['patch'];assert H(patch.read_bytes())==row['patch_sha256']
            a,b=bytes.fromhex(row['anchor_hex']),bytes.fromhex(row['replacement_hex']); assert original.count(a)==1
            p=t/row['file'];p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(original)
            def apply(*args): subprocess.run([str(GIT),'apply','--whitespace=nowarn',*args,str(patch)],cwd=t,check=True)
            apply('--check');apply();post=p.read_bytes();assert H(post)==row['after_sha256'];assert post==original.replace(a,b,1)
            if row['kind']=='gamedata':check_lua(a,b,post)
            elif row['kind']=='native':check_native(b,t)
            apply('--reverse','--check');apply('--reverse');assert p.read_bytes()==original and src.read_bytes()==original
            print('PASS',row['file'],row['after_sha256'])
    print('PASS source and save untouched; no game launch or production promotion')
if __name__=='__main__':main()
