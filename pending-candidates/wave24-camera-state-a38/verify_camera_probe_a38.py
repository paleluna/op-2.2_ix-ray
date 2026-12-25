from pathlib import Path
import ctypes as C,hashlib,json,sys,os,re
D=Path(__file__).resolve().parent;ROOT=D.parents[1]
sys.path.insert(0,str(ROOT/'tools'));from verify_native_patch_chain import apply_delta
sha=lambda b:hashlib.sha256(b).hexdigest()
dev=next(x for x in Path(r'C:\project').iterdir() if x.name.endswith('. dev'));base=dev/'_op22_wave23_npcprobe_scripts_a13'
M=json.loads((D/'A38_CAMERA_STATE_MANIFEST.json').read_text());module=(D/M['module']['path']).read_bytes();assert sha(module)==M['module']['sha256']
patch=(D/M['script_patch']['path']).read_bytes();assert sha(patch)==M['script_patch']['sha256']
sections={s.splitlines()[0].decode():s for s in re.split(rb'(?m)^--- a/',patch)[1:]};posts=[]
for rec in M['script_patch']['files']:
 f,b,z=rec['path'],rec['before'],rec['after']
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
for name,blob in [('module',module)]+posts:run(blob,name);print('actual Lua DLL syntax PASS',name)
pre=r"""
local scenario=@@CASE@@
local app="_appdata_ixray_wave24_cameraprobe_a38"
local paths={["$fs_root$"]="C:/fixture",["$app_data_root$"]="C:/fixture/"..app,["$game_saves$"]="C:/fixture/"..app.."/savedgames",["$screenshots$"]="C:/fixture/"..app.."/screenshots",["$logs$"]="C:/fixture/"..app.."/logs",["$game_settings$"]="C:/fixture/"..app.."/settings",["$game_scripts$"]="C:/fixture/_op22_wave24_cameraprobe_scripts_a38",["$game_config$"]="C:/fixture/_op22_wave24_cameraprobe_configs_a38"}
if scenario=="wrong_alias"then paths["$game_config$"]="C:/bad"end
function getFS()return {path_exist=function(self,n)return paths[n]~=nil end,update_path=function(self,n)return paths[n]end}end
function save_extension()return ".scop"end
local logs={};io.open=function(p,m)if m=="r"then return nil end;assert(p==app.."/op22_cameraprobe_a38.probe" and m=="a");return {write=function(self,v)logs[#logs+1]=v end,close=function()end}end
local t,f=0,0;local ncreate,npress=0,0;local active=false;local born=false;local state=6;local transition=0;local cam_id=456;local flagged=false;local born_frame=0
EWeaponStates={eIdle=0,eShowing=4,eHiding=5,eHidden=6,eMagEmpty=8};EMovementStates={eReal=1,eWishful=2};EMoveCommand={mcAnyMove=1,mcSprint=2,mcJumpSeq=4,mcJump=8}
key_bindings={kWPN_2=42};DIK_keys={DIK_MOUSE_1=200,DIK_MOUSE_2=201,DIK_MOUSE_3=202,DIK_X=203};function key_state()return false end;function any_binded_key_for_action_pressed_c()return false end;function bind_to_dik(id,slot)return slot==0 and id+100 or 0 end;function dik_to_bind(k)return k-100 end
function device()return {frame=f,dwtime_continual=t,precache_frame=0,is_paused=function()return false end}end
function game_is_running()return true end;function app_ready()return true end;function is_god_mode()return false end;game={has_active_tutorial=function()return false end};function get_console()return {get_bool=function()return false end}end
local a={health=.05,radiation=0,psy_health=1};function a:id()return 0 end;function a:alive()return true end;function a:is_talking()return false end;function a:has_info(n)
 if n=="intro_dream_done" then return f>=20 and scenario~="intro_never_done" end
 if n=="foto_ohota_start" then return born end
 return (n=="foto_strelok_start" and flagged)or(scenario=="quest" and n=="zvezdochet_talk_start")
end
function get_value(n,v)assert(n=="foto_ohota_value");return v end
Timer={has=function(self,n)return n=="run" and f<90 or n=="op22_intro_dream_retry" and f<20 end}
task={in_progress=1}
function a:get_task(n,flag)
 if not born or scenario=="task_missing" then return nil end
 return {get_state=function()return task.in_progress end,get_objectives_cnt=function()return n=="foto_ohota" and 110 or 14 end}
end
function a:position()return {x=0,y=0,z=0}end;function a:level_vertex_id()return 4 end;function a:game_vertex_id()return 5 end;function a:get_movement_state()return false end;function a:enemy_see_actor()return false end
local cam={id=function()return cam_id end,section=function()return "wpn_fot" end,get_weapon_state=function()return state end};local server={id=cam_id,parent_id=0,section_name=function()return "wpn_fot" end};function cam:parent()return a end
function a:item_in_slot(n)if n==2 and (born or scenario=="occupied")then return cam end end;function a:active_item()if active then return cam end end
db={actor=a};level={present=function()return true end,name=function()return "l01_escape"end,is_ui_shown=function()return not(scenario=="transient" and born and f<born_frame+18)end,main_input_receiver=function()return nil end,is_block_action=function()return false end,object_by_id=function(id)if born and id==cam_id then return cam end end}
function level.press_action(k)assert(k==142 and born and f>=born_frame+90);npress=npress+1;if npress==1 then if scenario=="handler" or scenario=="mixed" then observe("STATE_CHANGE",cam,4,false)end;state=scenario=="skip_show" and 0 or 4;active=true;transition=f+4 elseif npress==2 then state=5;transition=f+4;active=false else error("extra action")end end
function level.release_action(k)assert(k==142)end
function alife()return {create=function(self,sec,p,lv,gv,parent)assert(sec=="wpn_fot" and parent==0 and lv==4 and gv==5);assert(f>=180,"spawn before original intro completion+90 stable frames");ncreate=ncreate+1;born=true;born_frame=f;return server end,object=function(self,id,missing)if born and id==cam_id then return server end end,iterate_alife_objects=function(self,cb)if scenario=="existing" then cb(server)end end}end
"""
post=r"""
local didspawn=false
for i=1,2000 do
 t=t+50;f=f+1
 if born and not didspawn then didspawn=true;if scenario~="no_binder" then observe("NET_SPAWN",cam);observe("FIRST_UPDATE",cam)end;if scenario=="flag_change"then flagged=true end end
 if transition>0 and f>=transition then if state==4 then state=0 elseif state==5 then if scenario=="handler"then observe("STATE_CHANGE",cam,6,false)end;state=6 end;transition=0 end
 tick(a)
end
local text=table.concat(logs);local function has(s)return text:find(s,1,true)~=nil end
if scenario=="missing" or scenario=="transient" then assert(has("DISPATCH_MISSING_REPRODUCED") and ncreate==1 and npress==2,text)
elseif scenario=="handler"then assert(has("HANDLER_OBSERVED") and has("native_state_before=6")and npress==2,text)
elseif scenario=="mixed"then assert(has("PARTIAL")and npress==2,text)
elseif scenario=="wrong_alias"then assert(ncreate==0 and npress==0 and #logs==0)
elseif scenario=="existing" or scenario=="occupied" or scenario=="quest" or scenario=="intro_never_done"then assert(ncreate==0 and npress==0 and has("PARTIAL"),text)
else assert(ncreate==1 and has("PARTIAL")and npress<=1,text)end
"""
for case in ('missing','handler','mixed','wrong_alias','existing','occupied','quest','no_binder','skip_show','flag_change','task_missing','transient','intro_never_done'):
 b=pre.replace('@@CASE@@',json.dumps(case)).encode('ascii')+b'\n'+module+b'\n'+post.encode('ascii');run(b,case,True);print('actual Lua DLL mock contract PASS',case)
print('13 MOCK CASES PASS; NO GAME EXECUTION')
