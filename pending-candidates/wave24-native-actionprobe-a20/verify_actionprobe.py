
from pathlib import Path
import ctypes as C,hashlib,json,sys,os
D=Path(__file__).resolve().parent;ROOT=D.parents[1]
sys.path.insert(0,str(ROOT/'tools'))
from verify_native_patch_chain import apply_delta
sha=lambda b:hashlib.sha256(b).hexdigest()
M=json.loads((D/'A20_NATIVE_ACTIONPROBE_MANIFEST.json').read_text())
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
for name,blob in [('module',module),('binder postimage',binder)]:run(blob,name);print('actual Lua DLL syntax PASS',name)
pre=r'''
local scenario=@@CASE@@
local t,f=0,0
local logs,actions,shots={}, {}, {}
local inv,moving,wishing=false,false,false
local pos={x=0,y=0,z=0}
local mode={mcAnyMove=1,mcFwd=16,mcSprint=2,mcJumpSeq=4,mcJump=8}
EMovementStates={eReal=1,eWishful=2};EMoveCommand=mode
local names={"kFWD","kBACK","kL_STRAFE","kR_STRAFE","kLEFT","kRIGHT","kUP","kDOWN","kJUMP","kCROUCH","kACCEL","kINVENTORY","kQUIT","kUSE","kPDA","kQUICK_SAVE","kQUICK_LOAD","kWPN_FIRE","kWPN_ZOOM"}
key_bindings={};for i,n in ipairs(names) do key_bindings[n]=i end
DIK_keys={DIK_MOUSE_1=200,DIK_MOUSE_2=201,DIK_MOUSE_3=202,DIK_X=203}
function key_state(k) return false end
function any_binded_key_for_action_pressed_c(id) return false end
function bind_to_dik(id,slot) return slot==0 and id+100 or 0 end
function dik_to_bind(k) return k-100 end
function save_extension() return ".scop" end
local paths={["$fs_root$"]="C:/fixture",["$app_data_root$"]="C:/fixture/_appdata_ixray_wave24_actionprobe_a20",["$game_saves$"]="C:/fixture/_appdata_ixray_wave24_actionprobe_a20/savedgames",["$screenshots$"]="C:/fixture/_appdata_ixray_wave24_actionprobe_a20/screenshots",["$logs$"]="C:/fixture/_appdata_ixray_wave24_actionprobe_a20/logs",["$game_settings$"]="C:/fixture/_appdata_ixray_wave24_actionprobe_a20/settings",["$game_scripts$"]="C:/fixture/_op22_wave24_actionprobe_scripts_a20",["$game_config$"]="C:/fixture/_op22_wave24_actionprobe_configs_a20"}
if scenario=="wrong_alias" then paths["$game_scripts$"]="C:/fixture/other" end
function getFS() return {path_exist=function(self,n)return paths[n]~=nil end,update_path=function(self,n,v)return paths[n] end} end
io.open=function(p,m)
 assert(p=="_appdata_ixray_wave24_actionprobe_a20/op22_actionprobe_a20.probe")
 if m=="r" then return nil end
 assert(m=="a");return {write=function(self,v)logs[#logs+1]=v end,close=function()end}
end
function device() return {dwtime_continual=t,frame=f,precache_frame=0,is_paused=function()return scenario=="paused" end} end
function game_is_running()return true end
function app_ready()return true end
function is_god_mode()return false end
game={has_active_tutorial=function()return false end};game_object={enemy=1}
function get_console()return {get_bool=function(self,k)assert(k=="g_no_clip");return false end,execute=function(self,s)assert(s=="screenshot op22_actionprobe_a20_inventory" or s=="screenshot op22_actionprobe_a20_world");shots[#shots+1]=s end} end
function Frect()return {} end
local top={IsAlive=function()return true end,IsShown=function()return true end,IsEnabled=function()return true end,GetAbsoluteRect=function(self,r)r.x1=0;r.y1=0;r.x2=1024;r.y2=768 end}
ActorMenu={get_actor_menu=function()return nil end}
local a={health=.05,radiation=.3,psy_health=.4}
function a:id()return 0 end;function a:alive()return scenario~="dead" end;function a:is_talking()return false end
function a:has_info(n)return n=="actor_cant_move" and inv end
function a:enemy_see_actor()return false end
function a:get_movement_state(k,bit)return (k==EMovementStates.eReal and (bit==mode.mcAnyMove or bit==mode.mcFwd) and moving and scenario~="alias") or (k==EMovementStates.eWishful and (bit==mode.mcAnyMove or bit==mode.mcFwd) and wishing) end
function a:position()return pos end
function a:active_slot()return 0 end
function a:iterate_inventory(cb,dummy)cb(dummy,{id=function()return 1 end,section=function()return "test" end})end
function a:relation(o)return 0 end
db={actor=a,zone_by_name={},creatures={}}
if scenario=="near" then db.creatures[1]={id=function()return 2 end,position=function()return {x=.5,y=0,z=0} end,relation=function()return 0 end} end
function isAliveEntity()return true end
amk_anoms={get_nearest_anomaly_for_pos=function()return nil,nil,nil,100 end,is_anomaly=function()return false end}
level={present=function()return true end,name=function()return "l01_escape" end,is_ui_shown=function()return true end,main_input_receiver=function()if inv then return top end end,
 is_block_action=function(id)return scenario=="blocked" and id==key_bindings.kINVENTORY end}
function level.press_action(k)
 assert(k==key_bindings.kINVENTORY+100 or k==key_bindings.kFWD+100)
 actions[#actions+1]="P"..k
 if k==key_bindings.kINVENTORY+100 then inv=not inv else moving=scenario~="nomove" end
end
function level.hold_action(k)
 assert(k==key_bindings.kFWD+100);actions[#actions+1]="H"..k
 if scenario=="hold_error" then error("injected mock failure") end
 wishing=scenario~="no_wish"
 if scenario~="nomove" and scenario~="no_wish" then pos.x=pos.x+((scenario=="reverse" and pos.x>.01) and -.06 or .06) end
 if scenario=="vertical" then pos.y=pos.y+.2 end
 if scenario=="damage_move" then a.health=a.health-.01 end
end
function level.release_action(k)
 actions[#actions+1]="R"..k;if k==key_bindings.kFWD+100 then moving=false;wishing=false end
end
'''
post=r'''
for i=1,1200 do t=t+50;f=f+1;if scenario=="drift" and #actions==4 then pos.x=pos.x+.01 end;if scenario=="damage_baseline" and f==45 then a.health=a.health-.01 end;tick(a) end
local text=table.concat(logs)
local function has(s)return text:find(s,1,true)~=nil end
local function count(prefix)local n=0 for _,v in ipairs(actions)do if v:sub(1,1)==prefix then n=n+1 end end return n end
if scenario=="success" or scenario=="alias" then
 assert(has("ACTIONPROBE_DONE PASS inventory=PASS movement=PASS"),text)
 assert(has("BASELINE_STABLE frames=90") and has("hp_start=0.050000000") and has("rad_start=0.300000000") and has("psy_start=0.400000000"))
 assert(has("INVENTORY_OPEN_OBSERVED") and has("INVENTORY_CLOSE_OBSERVED") and has("MOVE_STOP_OBSERVED"))
 if scenario=="alias" then assert(has("real_move_seen=false wish_fwd_count=2 progress_samples=2")) end
 assert(count("P")==4 and count("H")==2 and count("R")==4 and #shots==2 and not inv and not moving)
elseif scenario=="wrong_alias" then assert(#logs==0 and #actions==0)
elseif scenario=="blocked" or scenario=="paused" or scenario=="dead" then assert(has("ACTIONPROBE_DONE PARTIAL") and #actions==0)
elseif scenario=="damage_baseline" then assert(has("ACTIONPROBE_DONE PARTIAL") and has("CONDITION_ABORT") and not has("BASELINE_STABLE") and #actions==0)
elseif scenario=="damage_move" then assert(has("ACTIONPROBE_DONE PARTIAL inventory=PASS movement=INCONCLUSIVE") and has("CONDITION_ABORT") and count("H")==1 and count("P")==3 and count("R")==3 and not moving)
elseif scenario=="near" then assert(has("ACTIONPROBE_DONE PARTIAL inventory=PASS movement=INCONCLUSIVE") and count("H")==0 and count("P")==2 and count("R")==2 and not inv)
elseif scenario=="nomove" then assert(has("ACTIONPROBE_DONE PARTIAL inventory=PASS movement=INCONCLUSIVE") and count("H")==10 and count("P")==12 and count("R")==12 and not moving)
elseif scenario=="drift" then assert(has("baseline_position_not_stable") and count("H")==0)
elseif scenario=="vertical" then assert(has("movement_bound_or_release") and count("H")==1 and count("R")==3)
elseif scenario=="reverse" then assert(has("movement_direction_reversed") and count("H")==2 and count("R")==4)
elseif scenario=="no_wish" then assert(has("native_wish_not_observed") and count("H")==1 and count("R")==3)
elseif scenario=="hold_error" then assert(has("ACTIONPROBE_DONE PARTIAL") and count("H")==1 and count("P")==3 and count("R")==3 and not moving)
end
'''
cases=['success','alias','drift','vertical','reverse','no_wish','wrong_alias','blocked','paused','near','nomove','hold_error','dead','damage_baseline','damage_move']
for case in cases:
 b=pre.replace('@@CASE@@',json.dumps(case)).encode('ascii')+b'\n'+module+b'\n'+post.encode('ascii')
 run(b,case,True);print('actual Lua DLL mock contract PASS',case)
print('ALL 15 MOCK TESTS PASS; NO GAME EXECUTION')

