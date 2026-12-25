
from pathlib import Path
import ctypes as C,hashlib,json,sys,os
D=Path(__file__).resolve().parent;ROOT=D.parents[1]
sys.path.insert(0,str(ROOT/'tools'))
from verify_native_patch_chain import apply_delta
sha=lambda b:hashlib.sha256(b).hexdigest()
M=json.loads((D/'A33_QUESTRELOAD_MANIFEST.json').read_text())
dev=next(x for x in Path(r'C:\project').iterdir() if x.name.endswith('. dev'))
src=dev/M['source_aliases']['scripts']/M['binder']['path']
original=src.read_bytes();assert sha(original)==M['binder']['before_sha256']
patch=(D/M['binder']['patch']).read_bytes();assert sha(patch)==M['binder']['patch_sha256']
binder=apply_delta(original,patch.split(b'--- a/',1)[1]);assert sha(binder)==M['binder']['after_sha256']
module=(D/M['module']['path']).read_bytes();assert sha(module)==M['module']['sha256']
assert sha((D/M['target_aliases']['fsgame']).read_bytes())==M['target_aliases']['fsgame_sha256']
bin=dev/M['bin'];assert sha((bin/'xrEngineCore.dll').read_bytes())==M['expected_core_sha256']
dll=bin/'lua51.dll';handle=os.add_dll_directory(str(bin));lua=C.CDLL(str(dll))
lua.luaL_newstate.restype=C.c_void_p
lua.luaL_openlibs.argtypes=[C.c_void_p]
lua.luaL_loadbuffer.argtypes=[C.c_void_p,C.c_char_p,C.c_size_t,C.c_char_p];lua.luaL_loadbuffer.restype=C.c_int
lua.lua_pcall.argtypes=[C.c_void_p,C.c_int,C.c_int,C.c_int];lua.lua_pcall.restype=C.c_int
lua.lua_tolstring.argtypes=[C.c_void_p,C.c_int,C.POINTER(C.c_size_t)];lua.lua_tolstring.restype=C.c_void_p
lua.lua_close.argtypes=[C.c_void_p]
def run(blob,name,execute=False):
 L=lua.luaL_newstate();assert L
 try:
  if execute:lua.luaL_openlibs(L)
  rc=lua.luaL_loadbuffer(L,blob,len(blob),name.encode())
  if not rc and execute:rc=lua.lua_pcall(L,0,0,0)
  if rc:
   n=C.c_size_t();ptr=lua.lua_tolstring(L,-1,C.byref(n));raise RuntimeError(name+': '+C.string_at(ptr,n.value).decode('utf8','replace'))
 finally:lua.lua_close(L)
observer=(D/M['additional_observer_module']['path']).read_bytes();assert sha(observer)==M['additional_observer_module']['sha256']
for name,blob in [('module',module),('binder postimage',binder),('passive observer',observer)]:run(blob,name);print('actual Lua DLL syntax PASS',name)


pre=r'''
local scenario=@@CASE@@
local t,f=0,0
local logs,snapshots={},0
local APP="_appdata_ixray_wave24_questreload_a33"
local paths={["$fs_root$"]="C:/fixture",["$app_data_root$"]="C:/fixture/"..APP,["$game_saves$"]="C:/fixture/"..APP.."/savedgames",["$screenshots$"]="C:/fixture/"..APP.."/screenshots",["$logs$"]="C:/fixture/"..APP.."/logs",["$game_settings$"]="C:/fixture/"..APP.."/settings",["$game_scripts$"]="C:/fixture/_op22_wave24_questreload_scripts_a33",["$game_config$"]="C:/fixture/_op22_wave24_questreload_configs_a33"}
if scenario=="wrong_alias" then paths["$game_scripts$"]="C:/other" end
function getFS() return {path_exist=function(self,n)return paths[n]~=nil end,update_path=function(self,n,v)return paths[n] end} end
function save_extension()return ".scop"end
io.open=function(p,m)
 assert(p==APP.."/op22_questreload_a33.probe")
 if m=="r" then if scenario=="stale" then return {close=function()end} end return nil end
 assert(m=="a");return {write=function(self,value)logs[#logs+1]=value end,close=function()end}
end
function device() return {dwtime_continual=t,frame=f,precache_frame=0,is_paused=function()return scenario=="paused" end} end
function game_is_running()return true end
function app_ready()return true end
game={has_active_tutorial=function()return false end}
level={present=function()return true end,name=function()return "l01_escape" end,is_ui_shown=function()return scenario~="no_hud" end,main_input_receiver=function()return scenario=="top" and {} or nil end}
local a={id=function()return scenario=="wrong_actor" and 1 or 0 end,alive=function()return true end,is_talking=function()return false end,has_info=function()return false end}
db={actor=a}
op22_a33_story_observer={snapshot=function(actor,phase)
 assert(actor==a and phase=="AFTER_RELOAD");snapshots=snapshots+1
 if scenario=="observer_error" then return nil,"mock" end
 local r={}
 for _,k in ipairs({"buusty_dialog.koshmar_peshera","arhara_dialog.moroz_sms","arhara_dialog.kanal_sms","arhara_dialog.garbage_adren_sms","arhara_dialog.gar_naemn_grup1_sms","arhara_dialog.lysyi_sms"})do r[k]={"pos_exact=true:ini_exact=true:graph_exact=true:node_exact=true"}end
 if scenario=="duplicate" then r["arhara_dialog.lysyi_sms"]={"pos_exact=true:ini_exact=true:graph_exact=true:node_exact=true","duplicate"}end
 return {flags={zvezdochet_talk_start=scenario~="flag_missing"},tasks={storyline_eliminate_gunslinger={count=3,states=scenario=="task_mismatch" and {"0:completed","1:in_progress","2:in_progress"} or {"0:in_progress","1:in_progress","2:in_progress"}}},items={medkit={"1:parent0"},wpn_pm=scenario=="gift_missing" and {} or {"2:parent0"}},restrictors=r}
end}
'''
post=r'''
for i=1,2000 do t=t+50;f=f+1;tick(a) end
local text=table.concat(logs)
local function has(s)return text:find(s,1,true)~=nil end
if scenario=="success" then assert(has("PASS_STRUCTURAL") and has("same_ids_external_comparison_required=true") and snapshots==1,text)
elseif scenario=="wrong_alias" or scenario=="stale" then assert(#logs==0 and snapshots==0)
elseif scenario=="paused" or scenario=="no_hud" or scenario=="top" or scenario=="wrong_actor" then assert(has("readiness_timeout") and snapshots==0)
else assert(has("A33_RELOAD_DONE PARTIAL") and snapshots==1,text) end
'''
cases=['success','wrong_alias','stale','paused','no_hud','top','wrong_actor','observer_error','duplicate','flag_missing','task_mismatch','gift_missing']
for case in cases:
 b=pre.replace('@@CASE@@',json.dumps(case)).encode('ascii')+b'\n'+module+b'\n'+post.encode('ascii')
 run(b,case,True);print('actual Lua DLL mock contract PASS',case)
print('ALL 12 MOCK TESTS PASS; NO GAME EXECUTION')
