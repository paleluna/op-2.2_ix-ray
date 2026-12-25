from pathlib import Path
import ctypes as C,hashlib,json,sys,os
D=Path(__file__).resolve().parent;ROOT=D.parents[1]
sha=lambda b:hashlib.sha256(b).hexdigest()
dev=next(x for x in Path(r'C:\project').iterdir() if x.name.endswith('. dev'))
module=(D/'op22_a23_story_observer.script').read_bytes(); assert sha(module)=='1082e3aef694727b9b3522cbe0ed6d55c357a19f5c2bcf41b88c5d019e6762c2'
bin=dev/'bin_ixray_wave24_safeui_candidate_a19'; assert sha((bin/'xrEngineCore.dll').read_bytes())=='0d57c0f22be5b137fe61c3ea6bfe92916c9b9929e7e0684c5d3de977c0b888fd'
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
run(module,'module');print('actual Lua DLL syntax PASS module')
pre=r"""
local scenario=@@CASE@@
local app="_appdata_ixray_wave24_questprobe_a23"
local paths={["$fs_root$"]="C:/fixture",["$app_data_root$"]="C:/fixture/"..app,["$game_saves$"]="C:/fixture/"..app.."/savedgames",["$logs$"]="C:/fixture/"..app.."/logs",["$game_settings$"]="C:/fixture/"..app.."/settings",["$game_scripts$"]="C:/fixture/_op22_wave24_questprobe_scripts_a23",["$game_config$"]="C:/fixture/_op22_wave24_questprobe_configs_a23"}
if scenario=="wrong_alias" then paths["$game_config$"]="C:/bad" end
function getFS()return {path_exist=function(self,n)return paths[n]~=nil end,update_path=function(self,n)return paths[n] end}end
function save_extension()return ".scop"end
local logs={};io.open=function(p,m)assert(p==app.."/op22_a23_story.observe" and m=="a");return {write=function(self,v)logs[#logs+1]=v end,close=function()end}end
function time_global()return 123 end;function device()return {frame=456}end
local rec={};local function obj(id,sec,name,parent)
 local o={id=id,parent_id=parent,section_name=function()return sec end,name=function()return name end,position={x=0,y=0,z=0}}
 rec[id]=o;return o
end
local med=obj(71,"medkit","medkit71",0);local pm=obj(72,"wpn_pm","wpn_pm72",0);local z=obj(80,"stalker","esc_zvezdochet",65535)
local rest=obj(81,"space_restrictor","space_restrictor81",65535);rest.position={x=-136.4626464,y=2.6658339,z=27.6743106};rest.m_game_vertex_id=2866;rest.m_level_vertex_id=7033
rest.get_ini_lua_string=function()return "[logic]\nactive = sr_idle\n[sr_idle]\non_actor_inside = {+zvezdochet_talk_start} nil %=buusty_dialog.koshmar_peshera%"end
if scenario=="suffix" then rest.get_ini_lua_string=function()return "buusty_dialog.koshmar_peshera1%"end end
if scenario=="missing_server" then rec[72]=nil end
if scenario=="duplicate" then local o=obj(82,"space_restrictor","space_restrictor82",65535);o.get_ini_lua_string=rest.get_ini_lua_string end
local a={id=function()return 0 end,has_info=function(self,id)return scenario~="before" and id=="zvezdochet_talk_start" end}
task={in_progress=1,completed=2,fail=3}
function a:get_task(id,flag)assert(id=="storyline_eliminate_gunslinger" and flag==false);if scenario=="before" then return nil end; return {get_objectives_cnt=function()return scenario=="bad_objective" and 99 or 3 end,get_objective=function(self,i)assert(i>=0 and i<3);return {get_state=function()return 1 end}end}end
function a:iterate_inventory(cb,dummy)
 if scenario~="before" then for _,o in ipairs({med,pm})do assert(cb(dummy,{id=function()return o.id end,section=function()return o:section_name() end})==false)end end
end
db={actor=a};level={present=function()return true end,name=function()return "l01_escape" end,object_by_id=function(id)if id==80 then return {} end end}
function story_object(sid)if sid==17 then return z end end
local scans=0;function alife()return {object=function(self,id)return rec[id] end,iterate_alife_objects=function(self,cb)scans=scans+1;for _,o in pairs(rec)do cb(o)end end}end
"""
post=r"""
local phase=scenario=="wrong_phase" and "INVALID" or (scenario=="before" and "BEFORE_TALK" or "AFTER_QUEST")
local result,err=snapshot(a,phase);local text=table.concat(logs)
if scenario=="wrong_alias" or scenario=="wrong_phase" then assert(result==nil and scans==0 and #logs==0)
elseif scenario=="bad_objective" then assert(result==nil and text:find("OBSERVER_ERROR",1,true) and scans==0)
elseif scenario=="before" then assert(result.flags.zvezdochet_talk_start==false and #result.items.medkit==0 and result.tasks.storyline_eliminate_gunslinger==nil and scans==1)
else assert(result,err);assert(result.flags.zvezdochet_talk_start==true and #result.items.medkit==1 and #result.items.wpn_pm==1 and result.tasks.storyline_eliminate_gunslinger.count==3 and scans==1);assert(text:find("[0:in_progress,1:in_progress,2:in_progress]",1,true) and text:find("named.esc_zvezdochet=80:",1,true))
 if scenario=="suffix" then assert(#result.restrictors["buusty_dialog.koshmar_peshera"]==0)
 elseif scenario=="duplicate" then assert(#result.restrictors["buusty_dialog.koshmar_peshera"]==2)
 else assert(#result.restrictors["buusty_dialog.koshmar_peshera"]==1 and text:find("pos_exact=true:ini_exact=true:graph_exact=true:node_exact=true",1,true))end
 if scenario=="missing_server" then assert(result.items.wpn_pm[1]=="72:absent")else assert(text:find("72:72:wpn_pm:wpn_pm72:parent=0",1,true))end
end
"""
for case in ('before','after','wrong_alias','wrong_phase','bad_objective','suffix','duplicate','missing_server'):
 b=pre.replace('@@CASE@@',json.dumps(case)).encode('ascii')+b'\n'+module+b'\n'+post.encode('ascii');run(b,case,True);print('actual Lua DLL mock contract PASS',case)
print('8 MOCK CASES PASS; NO GAME EXECUTION')
