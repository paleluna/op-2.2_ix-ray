"""Independent exact-delta replay and actual Lua VM synthetic before/after reset controls.
Not a native game run. No files written under either game.
"""
from pathlib import Path
import argparse,ctypes,hashlib,json,re,sys,zlib
P=argparse.ArgumentParser();P.add_argument('--repo',required=True,type=Path);P.add_argument('--dev',required=True,type=Path);P.add_argument('--original',required=True,type=Path);P.add_argument('--stage',required=True,type=Path);a=P.parse_args();repo=a.repo.resolve(strict=True);dev=a.dev.resolve(strict=True);orig=a.original.resolve(strict=True);stage=a.stage.resolve(strict=True);sha=lambda b:hashlib.sha256(b).hexdigest();sys.path.insert(0,str(repo/'tools'));from verify_native_patch_chain import apply_delta
m=json.loads((stage/'GAMEDATA_WEATHER_RESET.json').read_bytes());p=(stage/'op22-gamedata-weather-reset.patch').read_bytes();assert sha(p)==m['patch_sha256'];f=m['files'][0];before=(dev/f['file']).read_bytes();assert sha(before)==f['before_sha256'];after=apply_delta(before,re.split(rb'(?m)^--- a/',p)[1]);assert sha(after)==f['after_sha256'];e=m['source_archive']
with (orig/e['name']).open('rb') as fp:fp.seek(e['offset']);b=fp.read(e['bytes'])
assert b==before and zlib.crc32(b)==int(e['crc32'],16);assert before[before.index(b'-- save states by encoding'):]==after[after.index(b'-- save states by encoding'):],'save/load/timed functions changed unexpectedly';assert b'level.set_weather("default",true)' in before and b'level.set_weather("default",true)' in after
# Full source executed in real Lua 5.1 VM against bounded mocks of game APIs; no fake engine state asserted.
l=ctypes.CDLL(str(dev/'bin_ixray_wave12/lua51.dll'));l.luaL_newstate.restype=ctypes.c_void_p;l.luaL_openlibs.argtypes=[ctypes.c_void_p];l.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];l.luaL_loadbuffer.restype=ctypes.c_int;l.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];l.lua_pcall.restype=ctypes.c_int;l.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];l.lua_tolstring.restype=ctypes.c_char_p;l.lua_close.argtypes=[ctypes.c_void_p]
pre=b'''
function class(n)_G[n]={}end
local native_calls={};local blow,horr,idol,wfx,name,weather=-1,0,false,false,"l01_escape","cordon";local pp_remove=0
level={name=function()return name end,get_time_hours=function()return 7 end,get_time_minutes=function()return 40 end,set_weather=function(c,f)native_calls[#native_calls+1]={c,f}end,is_wfx_playing=function()return wfx end,remove_pp_effector=function(i)assert(i==999);pp_remove=pp_remove+1 end,add_pp_effector=function()error('unexpected mock postprocess')end}
function get_value(n,d)if n=="blowout" then return blow elseif n=="HT_state"then return horr else return d end end
Inventory={on_belt=function(_,item)assert(item=="af_idol_monolita");return idol end}
utils={cfg_get_string=function(_,_,k,...)if k=="postprocess"then return nil elseif k=="weathers" then return weather end end}
function ini_file(n)assert(n=="game.ltx");return {}end
db={actor={}}
local function instance(dyn)
 return setmetatable({ini={section_exist=function()return false end},dyn_weather=dyn or "cloudy_dark_rain",lvl_suffix="",cycle_time=12,last_time=360,next_time=480,last_time_idx=2,next_time_idx=3,time=490,trans_times={0,360,480,540,600},trans_lists={[480]="list"},cycle_idx={cloudy_dark_rain=1,clear=2},cycles={{name="cloudy_dark_rain",skipped=0},{name="clear",skipped=3}},default_cycle_id=2},{__index=WeatherManager})
end
local function clear()native_calls={};blow=-1;horr=0;idol=false;wfx=false;name="l01_escape";weather="cordon";pp_remove=0 end
local function verify(c,f)assert(#native_calls==1 and native_calls[1][1]==c and native_calls[1][2]==f, 'wrong actual call '..tostring(c)..' '..tostring(f))end
'''
post=b'''
local initialize=@@INITIALIZE@@
clear();local q=instance();q:reset();verify("cloudy_dark_rain",initialize);assert(q.cycle_time==12 and pp_remove==1)
clear();name="peshera";weather="indoor";q=instance();q:reset();verify("indoor",initialize);assert(pp_remove==1)
clear();wfx=true;q=instance();q:reset();verify("cloudy_dark_rain",false)
clear();blow=3;q=instance();q:reset();assert(#native_calls==0)
clear();horr=1;q=instance();q:reset();assert(#native_calls==0)
clear();idol=true;q=instance();q:reset();verify("default",true)
clear();idol=true;wfx=true;q=instance();q:reset();verify("default",true)
clear();q=instance();q:select_weather(false);verify("cloudy_dark_rain",false)
clear();q=instance();q:select_weather(true);verify("cloudy_dark_rain",false);assert(q.cycle_time==132 and q.last_time==480 and q.next_time==540)
clear();q=instance("transition1");q.ini={section_exist=function()return true end,line_exist=function()return true end,r_string=function()return "clear"end};q:select_weather(true);verify("clear",false);assert(q.cycle_time==0 and q.cycles[2].skipped==2)
clear();q=instance("transition1");q:reset();verify("transition1",initialize);assert(q.cycle_time==12)
clear();q=instance("");q:reset();verify("clear",initialize);assert(q.dyn_weather=="clear" and q.cycle_time==0)
'''
for label,src,flag in [('before',before,b'false'),('after',after,b'true')]:
 data=pre+b'\n'+src+b'\n'+post.replace(b'@@INITIALIZE@@',flag);L=l.luaL_newstate();l.luaL_openlibs(L)
 try:
  rc=l.luaL_loadbuffer(L,data,len(data),b'@weather_reset_control');assert rc==0,l.lua_tolstring(L,-1,None);rc=l.lua_pcall(L,0,0,0);assert rc==0,l.lua_tolstring(L,-1,None)
 finally:l.lua_close(L)
 print(label,'PASS 12 actual Lua VM controls (mock native calls)')
print(json.dumps({'status':'PASS static exact replay+original archive; 24 Lua VM controls, no game run','patch_sha256':sha(p),'before':sha(before),'after':sha(after),'controls':['reset outdoor','reset indoor','active native WFX nonforced','blowout skip','horror skip','idol unchanged','idol during WFX unchanged','external ordinary false unchanged','timed update nonforced and counters preserved','transition completion nonforced','reset saved authored transition','fresh default selection reset'],'save_load_timed_suffix_exact':True},indent=2))
