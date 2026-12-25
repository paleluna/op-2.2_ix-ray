from pathlib import Path
import ctypes as C,hashlib,json,sys,os,re
D=Path(__file__).resolve().parent;ROOT=D.parents[1]
sys.path.insert(0,str(ROOT/'tools'));from verify_native_patch_chain import apply_delta
sha=lambda b:hashlib.sha256(b).hexdigest()
dev=next(x for x in Path(r'C:\project').iterdir() if x.name.endswith('. dev'))
base=dev/'_op22_wave23_npcprobe_scripts_a13'
module=(D/'op22_doctorprobe_a26.script').read_bytes()
autopause=(D/'op22_a26_autopause.script').read_bytes();patch=(D/'op22-gamedata-a26-doctor-hooks.patch').read_bytes()
assert sha(patch)=='2d0ecbfcc894fd1680eb108001b5774394de704e688d38bc61b863e5db0feb62'
sections={s.splitlines()[0].decode():s for s in re.split(rb'(?m)^--- a/',patch)[1:]}
posts=[]
for f,b,z in [('binders/bind_actor.script','35899bb363462622fca8607acc449306bedd4a14bbddcf7d35483cbf29310c49','d305e58fad1a53af5f8803f683cdbaeddd7c8fbcc5426d90947fb55072264cf5'),('autopause.script','453bc2d82f73c0b3d0c62405c32be3f8ff2c4dbab0f0a08109faffa77466884e','ce018ee3a51a01747612983c5ec10207d62502fc4d96ed148c5e325b81674ce4'),('___ixr_engine_callbacks.script','6c146ed0e3502e7393a5350debdc7fa220dce6197c2dea9a835ac4dcdf8e161e','8e50ac8f1bb46fc60aec3c8a42607988458c9c37df9f05dd571b41aea779604f')]:
 old=(base/f).read_bytes();assert sha(old)==b;post=apply_delta(old,sections['gamedata/scripts/'+f]);assert sha(post)==z;posts.append((f,post))
bin=dev/'bin_ixray_wave24_safeui_candidate_a19';assert sha((bin/'xrEngineCore.dll').read_bytes())=='0d57c0f22be5b137fe61c3ea6bfe92916c9b9929e7e0684c5d3de977c0b888fd'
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
for name,blob in [('module',module),('autopause',autopause)]+posts:run(blob,name);print('actual Lua DLL syntax PASS',name)
pre=r"""
local scenario=@@CASE@@
local app="_appdata_ixray_wave24_doctorprobe_a26"
local paths={["$fs_root$"]="C:/fixture",["$app_data_root$"]="C:/fixture/"..app,["$game_saves$"]="C:/fixture/"..app.."/savedgames",["$screenshots$"]="C:/fixture/"..app.."/screenshots",["$logs$"]="C:/fixture/"..app.."/logs",["$game_settings$"]="C:/fixture/"..app.."/settings",["$game_scripts$"]="C:/fixture/_op22_wave24_doctorprobe_scripts_a26",["$game_config$"]="C:/fixture/_op22_wave24_doctorprobe_configs_a26"}
if scenario=="wrong_alias" then paths["$game_config$"]="C:/bad" end
function getFS()return {path_exist=function(self,n)return paths[n]~=nil end,update_path=function(self,n)return paths[n]end}end
function save_extension()return ".scop"end
local logs={};io.open=function(p,m)if m=="r"then return nil end;assert(p==app.."/op22_doctorprobe_a26.probe" and m=="a");return {write=function(self,v)logs[#logs+1]=v end,close=function()end}end
local time,fr=100,40;local pos={x=-35.563835,y=-10.145457,z=-68.100388};local node=123;local place_count,eat_count=0,0;local inv=false;local flags={zvezdochet_talk_start=true};local registry={};local active={}
function device()return {frame=fr,dwtime_continual=time,precache_frame=0,is_paused=function()return false end}end
function game_is_running()return true end;function app_ready()return true end;function is_god_mode()return false end
game={has_active_tutorial=function()return false end};game_object={enemy=1};function get_console()return {get_bool=function()return false end}end
EMovementStates={eReal=1,eWishful=2};EMoveCommand={mcAnyMove=1,mcSprint=2,mcJumpSeq=4,mcJump=8}
DIK_keys={DIK_MOUSE_1=200,DIK_MOUSE_2=201,DIK_MOUSE_3=202,DIK_X=203};key_bindings={};function key_state()return false end;function any_binded_key_for_action_pressed_c()return false end
local a={health=.461,radiation=0,psy_health=1}
function a:id()return 0 end;function a:alive()return true end;function a:is_talking()return false end;function a:has_info(n)return (n=="actor_cant_move" and inv) or flags[n]==true end
function a:position()return pos end;function a:level_vertex_id()return node end;function a:get_movement_state()return false end;function a:enemy_see_actor()return false end;function a:relation()return 0 end
function a:set_actor_position(v)place_count=place_count+1;pos=v;node=41965 end
function a:eat(o)assert(inv and o:id()==900 and o:section()=="snotvornoe_tele");eat_count=eat_count+1 end
function a:iterate_inventory(cb,dummy)for _,o in pairs(active)do assert(cb(dummy,o)==false)end end
local function obj(id,sec,name,parent)
 local o={id=id,parent_id=parent,section_name=function()return sec end,name=function()return name end};registry[id]=o;return o
end
local function item(id,sec)
 local o=obj(id,sec,sec..id,0);active[id]={id=function()return id end,section=function()return sec end};return o
end
for i=1,17 do item(i,(i<=2 and "medkit" or "ordinary"))end
local doc=obj(6347,"stalker_trader","doktor1",65535);local stash=obj(6137,"inventory_box","l01_escape_inventory_box_0003",65535)
db={actor=a,creatures={},zone_by_name={}};function isAliveEntity()return true end
amk_anoms={get_nearest_anomaly_for_pos=function()return nil,nil,nil,scenario=="hazard" and 1 or 99 end,is_anomaly=function()return false end}
function story_object(id)if id==9503 then return doc end end;function server_object(name)if name=="l01_escape_inventory_box_0003"then return stash end end
function alife()return {object=function(self,id)return registry[id] end,iterate_alife_objects=function(self,cb)for _,o in pairs(registry)do cb(o)end end}end
function Frect()return {}end
ActorMenu={get_actor_menu=function()return nil end}
local top={IsAlive=function()return true end,IsShown=function()return true end,IsEnabled=function()return true end,GetAbsoluteRect=function(self,r)r.x1=0;r.y1=0;r.x2=1024;r.y2=768 end}
level={present=function()return true end,name=function()return "l01_escape" end,is_ui_shown=function()return true end,main_input_receiver=function()if inv then return top end end,valid_vertex_id=function()return scenario~="invalid_vertex" end,is_accessible_vertex_id=function()return true end,vertex_position=function()return {x=-211.4,y=-23.176,z=-128.8}end,object_by_id=function(id)return active[id]end}
op22_a26_autopause={gameplay_ready=function()return scenario~="pause" end,completed=function()return scenario~="pause" end}
local function reward_objects()
 flags.helping_fox=true;flags.kordon_doctor_dialog_start=true;item(900,"snotvornoe_tele");item(901,"medkit")
 local b=obj(902,"m_inventory_box16","box",65535);b.m_game_vertex_id=2880;b.m_level_vertex_id=32285
 local ar=obj(903,"af_part_monolit","artifact",65535);ar.m_game_vertex_id=2880;ar.m_level_vertex_id=32286
 local nodes={{217656,35.10,1.325,-55.38},{218650,36.03,1.325,-51.59},{218610,35.76,1.325,-59.03}}
 for i,v in ipairs(nodes)do local o=obj(904+i,"space_restrictor","restr"..i,65535);o.get_ini_lua_string=function()return "[logic]\n cfg invalid" end;o.get_ini_lua_string=function()return "[logic]\ncfg = scripts\\val\\bandit_krisyk_done_sr.ltx"end;o.m_level_vertex_id=v[1];o.m_game_vertex_id=1084;o.position={x=v[2],y=v[3],z=v[4]}end
end
"""
post=r"""
-- Same chunk exposes actual local functions to in-memory test; fixture source unchanged.
if scenario=="row1" or scenario=="row3" or scenario=="row_mismatch" then
 run.step=scenario=="row3" and 2 or 1; game.translate_string=function(id)return "localized "..id end
 local row={IsShown=function()return true end,FindStatic=function(self,name)return {IsShown=function()return true end,GetText=function()if name=="op22_test_question_number"then return "2." end; return scenario=="row_mismatch" and "wrong" or "localized "..(run.step==1 and "kordon_doctor_dialog_1" or "kordon_doctor_dialog_3")end}end};
 local questions={IsShown=function()return true end,FindWindow=function(self,name)assert(name=="question_item");return row end};level.main_input_receiver=function()return {IsAlive=function()return true end,IsShown=function()return true end,FindWindow=function(self,name)assert(name=="---UIQuestionsList");return questions end}end
 local digit,reason=read_expected_row();if scenario=="row_mismatch"then assert(not digit and reason=="first_row_text_not_expected")else assert(digit=="2" and reason==(run.step==1 and "kordon_doctor_dialog_1" or "kordon_doctor_dialog_3"))end
elseif scenario=="wrong_alias" or scenario=="bad_seed" or scenario=="invalid_vertex" or scenario=="hazard" or scenario=="placement" or scenario=="pause" then
 if scenario=="bad_seed"then flags.helping_fox=true end;tick(a)
 assert(place_count==(scenario=="placement" and 1 or 0) and eat_count==0,table.concat(logs))
 if scenario=="wrong_alias"then assert(#logs==0)elseif scenario=="placement"then assert(run.phase=="doctor_place_verify" and table.concat(logs):find("STAGED_SAME_LEVEL_APPROACH",1,true))end
elseif scenario=="reward" or scenario=="reward_bad" then
 reward_objects();run.initial_med=2;if scenario=="reward_bad"then registry[905].m_level_vertex_id=17 end
 local v=reward(a,true);assert((v~=nil)==(scenario=="reward"));assert(place_count==0 and eat_count==0)
else
 reward_objects();run.started=true;run.start=time;run.phase="inventory";run.phase_time=time;run.potion=900;run.pre_eat=scan(a).actor;inv=true
 if scenario=="wrong_parent"then registry[900].parent_id=6137 end
 if scenario=="blocked_use"then flags.save_prohibited=true end
 tick(a)
 assert(eat_count==(scenario=="eat" and 1 or 0),table.concat(logs));if scenario=="eat"then tick(a);assert(eat_count==1 and run.phase=="transition")end
end
"""
for case in ('wrong_alias','bad_seed','invalid_vertex','hazard','placement','pause','reward','reward_bad','eat','wrong_parent','blocked_use','row1','row3','row_mismatch'):
 b=pre.replace('@@CASE@@',json.dumps(case)).encode('ascii')+b'\n'+module+b'\n'+post.encode('ascii');run(b,case,True);print('actual Lua DLL mock contract PASS',case)
print('14 MOCK CASES PASS; NO GAME EXECUTION')
