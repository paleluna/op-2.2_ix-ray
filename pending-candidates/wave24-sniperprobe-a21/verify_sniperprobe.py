from pathlib import Path
import ctypes as C,hashlib,json,sys,os
D=Path(__file__).resolve().parent;ROOT=D.parents[1]
sys.path.insert(0,str(ROOT/'tools'))
from verify_native_patch_chain import apply_delta
sha=lambda b:hashlib.sha256(b).hexdigest()
dev=next(x for x in Path(r'C:\project').iterdir() if x.name.endswith('. dev'))
original=(dev/'_op22_wave23_npcprobe_scripts_a13/binders/bind_actor.script').read_bytes(); assert sha(original)=='35899bb363462622fca8607acc449306bedd4a14bbddcf7d35483cbf29310c49'
patch=(D/'op22-gamedata-a21-sniperprobe-binder.patch').read_bytes(); assert sha(patch)=='d906d8258250c5a7fd4e4d985797f5824f13a7b6ae0beaceb37d74a49615290f'
binder=apply_delta(original,patch); assert sha(binder)=='ce8ccca52c53a0cdba9116676c99103f94f2ddf95d500d4ca75e8f9b92e9a01b'
module=(D/'op22_sniperprobe_a21.script').read_bytes()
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
for name,blob in [('module',module),('binder postimage',binder)]:run(blob,name);print('actual Lua DLL syntax PASS',name)
pre=r'''
local scenario=@@CASE@@
local t,f=0,0
local logs,actions,shots={}, {}, {}
local inv,moving,wishing=false,false,false
local pos={x=0,y=0,z=0}
local mode={mcAnyMove=1,mcFwd=16,mcSprint=2,mcJumpSeq=4,mcJump=8}
EMovementStates={eReal=1,eWishful=2};EMoveCommand=mode
local names={"kFWD","kBACK","kL_STRAFE","kR_STRAFE","kLEFT","kRIGHT","kUP","kDOWN","kJUMP","kCROUCH","kACCEL","kINVENTORY","kWPN_2","kWPN_4","kQUIT","kNOTBINDED","kUSE","kPDA","kQUICK_SAVE","kQUICK_LOAD","kWPN_FIRE","kWPN_ZOOM"}
key_bindings={};for i,n in ipairs(names) do key_bindings[n]=i end
DIK_keys={DIK_MOUSE_1=200,DIK_MOUSE_2=201,DIK_MOUSE_3=202,DIK_X=203,DIK_RETURN=40}
function key_state(k) return false end
function any_binded_key_for_action_pressed_c(id) return false end
function bind_to_dik(id,slot) return slot==0 and id+100 or 0 end
function dik_to_bind(k) if k==40 then return key_bindings.kNOTBINDED end return k-100 end
function save_extension() return ".scop" end
local paths={["$fs_root$"]="C:/fixture",["$app_data_root$"]="C:/fixture/_appdata_ixray_wave24_sniperprobe_a21",["$game_saves$"]="C:/fixture/_appdata_ixray_wave24_sniperprobe_a21/savedgames",["$screenshots$"]="C:/fixture/_appdata_ixray_wave24_sniperprobe_a21/screenshots",["$logs$"]="C:/fixture/_appdata_ixray_wave24_sniperprobe_a21/logs",["$game_settings$"]="C:/fixture/_appdata_ixray_wave24_sniperprobe_a21/settings",["$game_scripts$"]="C:/fixture/_op22_wave24_sniperprobe_scripts_a21",["$game_config$"]="C:/fixture/_op22_wave24_sniperprobe_configs_a21"}
if scenario=="wrong_alias" then paths["$game_scripts$"]="C:/fixture/other" end
function getFS() return {path_exist=function(self,n)return paths[n]~=nil end,update_path=function(self,n,v)return paths[n] end} end
io.open=function(p,m)
 assert(p=="_appdata_ixray_wave24_sniperprobe_a21/op22_sniperprobe_a21.probe")
 if m=="r" then return nil end
 assert(m=="a");return {write=function(self,v)logs[#logs+1]=v end,close=function()end}
end
function device() return {dwtime_continual=t,frame=f,precache_frame=0,is_paused=function()return scenario=="paused" end} end
function game_is_running()return true end
function app_ready()return true end
function is_god_mode()return false end
game={has_active_tutorial=function()return false end};game_object={enemy=1}
function get_console()return {get_bool=function(self,k)assert(k=="g_no_clip");return false end,execute=function(self,s)assert(s=="screenshot op22_sniperprobe_a21_inventory" or s=="screenshot op22_sniperprobe_a21_world");shots[#shots+1]=s end} end

local a={health=.5}; local s={health=1}; local count=0;local loaded=scenario=="empty" and 0 or 3;local equipped=scenario~="equip";local debug=false
local w={id=function()return 45821 end,section=function()return "wpn_pm" end,get_ammo_in_magazine_and_chamber=function()return loaded end}
function a:id()return 0 end;function a:alive()return scenario~="dead" end;function a:is_talking()return false end;function a:has_info(n)return false end
function a:get_movement_state()return false end;function a:position()return {x=-40.83609,y=-10.06231,z=-69.68557} end
function a:active_item()if equipped then return w end end;function a:item_in_slot(n)if n==2 then return w end end
function a:actor_look_at_point(v)assert(v.x==-96.1)end
function vector()return {set=function(self,x,y,z)return {x=x,y=y,z=z} end} end
function s:id()return 47370 end;function s:name()return "snp_kordon147370" end;function s:section()return "snp_kordon1" end;function s:alive()return true end;function s:position()return {x=-96.1,y=-4.6,z=-17.6}end
op22_a21_autopause={gameplay_ready=function()return scenario~="pause_incomplete" end,completed=function()return scenario~="pause_incomplete" end}
db={actor=a};level={present=function()return true end,name=function()return "l01_escape" end,is_ui_shown=function()return true end,main_input_receiver=function()return nil end,is_block_action=function(id)return scenario=="blocked" and id==key_bindings.kWPN_FIRE end,object_by_id=function(id)if scenario~="missing" then return s end end,get_target_obj=function()if scenario~="occluded" then return s end end,get_target_dist=function()return 76 end}
function level.press_action(k)
 actions[#actions+1]="P"..k
 if k==40 then debug=not debug elseif k==key_bindings.kWPN_2+100 then equipped=true elseif k==key_bindings.kWPN_FIRE+100 then assert(debug);count=count+1;loaded=loaded-1;if scenario~="miss" then s.health=s.health-.01 end else error("unexpected action")end
end
function level.hold_action(k)assert(k==key_bindings.kWPN_FIRE+100);actions[#actions+1]="H"..k end
function level.release_action(k)actions[#actions+1]="R"..k end
'''
post=r'''
for i=1,1200 do t=t+50;f=f+1;tick(a) end
local text=table.concat(logs);local function has(s)return text:find(s,1,true)~=nil end
if scenario=="success" or scenario=="equip" then assert(count==1 and not debug and has("SNIPERPROBE_DONE OBSERVED_HIT") and has("FIRE_RELEASE") and has("ammo_delta=1"),text)
elseif scenario=="miss" then assert(count==1 and not debug and has("SNIPERPROBE_DONE INCOMPLETE") and has("no_confirmed_hit"),text)
elseif scenario=="wrong_alias" then assert(count==0 and #logs==0 and #actions==0)
else assert(count==0 and not debug and has("SNIPERPROBE_DONE INCOMPLETE"),text) end
'''
for case in ('success','equip','miss','wrong_alias','occluded','blocked','empty','missing','pause_incomplete','dead'):
 b=pre.replace('@@CASE@@',json.dumps(case)).encode('ascii')+b'\n'+module+b'\n'+post.encode('ascii');run(b,case,True);print('actual Lua DLL mock contract PASS',case)
print('10 MOCK CASES PASS; NO GAME EXECUTION')
