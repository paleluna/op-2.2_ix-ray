
from pathlib import Path
import ctypes as C,hashlib,json,sys,os
D=Path(__file__).resolve().parent;ROOT=D.parents[1]
sys.path.insert(0,str(ROOT/'tools'))
from verify_native_patch_chain import apply_delta
sha=lambda b:hashlib.sha256(b).hexdigest()
M=json.loads((D/'A30_ZVEZQUEST_MANIFEST.json').read_text())
dev=next(x for x in Path(r'C:\project').iterdir() if x.name.endswith('. dev'))
src=dev/M['source_aliases']['scripts']/M['binder']['path']
original=src.read_bytes();assert sha(original)==M['binder']['before_sha256']
cfg=M['config_patch'];cb=(dev/M['source_aliases']['config']/cfg['path']).read_bytes();assert sha(cb)==cfg['before_sha256'];cp=(D/cfg['patch']).read_bytes();assert sha(cp)==cfg['patch_sha256'];ca=apply_delta(cb,cp.split(b'--- a/',1)[1]);assert sha(ca)==cfg['after_sha256'];assert ca.count(b'<window_name>op22_test_question_number</window_name>')==1 and ca.count(b'<window_name>op22_test_question_content</window_name>')==1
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
local logs,actions,shots,observers={}, {}, {}, {}
local quest,talk,wishing=false,false,false
local selected=0;local digits={2,1,3,1};local ids={"zvezdochet_talk_0","zvezdochet_talk_2","zvezdochet_talk_4","zvezdochet_talk_6"}
local pos={x=79.3192,y=-.0741,z=462.9201}
local np={x=83.9692,y=-.0741,z=462.9201}
local mode={mcAnyMove=1,mcFwd=16,mcSprint=2,mcJumpSeq=4,mcJump=8}
EMovementStates={eReal=1,eWishful=2};EMoveCommand=mode
local names={"kFWD","kBACK","kL_STRAFE","kR_STRAFE","kLEFT","kRIGHT","kUP","kDOWN","kJUMP","kCROUCH","kACCEL","kINVENTORY","kQUIT","kUSE","kPDA","kQUICK_SAVE","kQUICK_LOAD","kWPN_FIRE","kWPN_ZOOM"}
key_bindings={};for i,n in ipairs(names) do key_bindings[n]=i end
DIK_keys={DIK_MOUSE_1=200,DIK_MOUSE_2=201,DIK_MOUSE_3=202,DIK_X=203,DIK_1=31,DIK_2=32,DIK_3=33}
function key_state(k) return false end
function any_binded_key_for_action_pressed_c(id) return false end
function bind_to_dik(id,slot) return slot==0 and id+100 or 0 end
function dik_to_bind(k) return (k>=31 and k<=39) and 20+k-31 or k-100 end
function save_extension() return ".scop" end
local APP="_appdata_ixray_wave24_questprobe_a30"
local paths={["$fs_root$"]="C:/fixture",["$app_data_root$"]="C:/fixture/"..APP,["$game_saves$"]="C:/fixture/"..APP.."/savedgames",["$screenshots$"]="C:/fixture/"..APP.."/screenshots",["$logs$"]="C:/fixture/"..APP.."/logs",["$game_settings$"]="C:/fixture/"..APP.."/settings",["$game_scripts$"]="C:/fixture/_op22_wave24_questprobe_scripts_a30",["$game_config$"]="C:/fixture/_op22_wave24_questprobe_configs_a30"}
if scenario=="wrong_alias" then paths["$game_scripts$"]="C:/fixture/other" end
function getFS() return {path_exist=function(self,n)return paths[n]~=nil end,update_path=function(self,n,v)return paths[n] end} end
local shotframe=nil
io.open=function(p,m)
 if p==APP.."/op22_zvezquest_a30.probe" then
  if m=="r" then return nil end
  assert(m=="a");return {write=function(self,value)logs[#logs+1]=value;local z=value:match("CHOICE_CAPTURE step=1 frame=(%d+)");if z then shotframe=tonumber(z) end end,close=function()end}
 end
 assert(m=="r" and p==APP.."/op22_zvezquest_a30_choice_1.cmd")
 if not shotframe or scenario=="no_review" or scenario=="auto_mismatch" then return nil end
 local data="A30:1:"..(scenario=="stale" and shotframe-1 or shotframe)..":2:"..string.rep("a",64)
 local consumed=false;return {read=function(self,n) if consumed then return nil end;consumed=true;return data end,close=function()end}
end
function device() return {dwtime_continual=t,frame=f,precache_frame=0,is_paused=function()return scenario=="paused" end,cam_pos={x=pos.x,y=pos.y+1,z=pos.z},cam_dir={x=1,y=0,z=0}} end
function game_is_running()return true end
function app_ready()return true end
function is_god_mode()return false end
game={has_active_tutorial=function()return false end,translate_string=function(k)return k=="character_use" and "Talk" or "phrase "..k end};game_object={enemy=1}
function get_console()return {get_bool=function(self,k)assert(k=="g_no_clip");return false end,execute=function(self,s)assert(s:match("^screenshot op22_zvezquest_a30_choice_[1-4]$") or s=="screenshot op22_zvezquest_a30_postquest" or s=="screenshot op22_zvezquest_a30_failure");shots[#shots+1]=s end} end
local row={IsShown=function()return true end,FindStatic=function(self,name)
 if name=="op22_test_question_number" then return {IsShown=function()return true end,GetText=function()return tostring(digits[selected+1]).."." end} end
 assert(name=="op22_test_question_content")
 return {IsShown=function()return true end,GetText=function()
  if selected==0 and (scenario=="stale" or scenario=="no_review" or scenario=="not_first" or scenario=="auto_mismatch") then return "other actual row" end
  return "  phrase "..ids[selected+1].."   "
 end}
end}
local child={IsShown=function()return true end,FindWindow=function(self,name)assert(name=="question_item");return row end}
local top={IsAlive=function()return true end,IsShown=function()return true end,FindWindow=function(self,n) if scenario=="transient_child" and shotframe and f-shotframe<8 then return nil end;if scenario=="hidden_child" and shotframe then return nil end;return child end}
ActorMenu={get_actor_menu=function()return nil end,get_maingame=function()return {UIStaticQuickHelp={IsShown=function()return np.x-pos.x<2 end,GetText=function()return "Talk (F)" end}} end}
local a={health=.05,radiation=.0,psy_health=1}
local n={id=function()return 6416 end,position=function()return np end,center=function()return {x=np.x,y=np.y+1,z=np.z}end,alive=function()return true end,is_talk_enabled=function()return true end,is_talking=function()return talk end,relation=function()return 0 end}
function a:id()return 0 end;function a:alive()return scenario~="dead" end;function a:is_talking()return talk end
function a:has_info(name)return quest and name=="zvezdochet_talk_start" end
function a:enemy_see_actor()return false end
function a:get_movement_state(k,bit)return k==EMovementStates.eWishful and (bit==mode.mcFwd or bit==mode.mcAnyMove) and wishing end
function a:position()return pos end
function a:actor_look_at_point(c)assert(c.x==np.x)end
function a:iterate_inventory(cb,dummy)if quest then for _,sect in ipairs({"medkit","wpn_pm"})do cb(dummy,{section=function()return sect end})end end end
function a:get_task(id,b)assert(id=="storyline_eliminate_gunslinger" and b==false);if quest then return {get_objectives_cnt=function()return 3 end}end end
function a:get_talk_partner()return scenario=="wrong_partner" and {id=function()return 5 end} or n end
function a:relation(o)return 0 end
db={actor=a,zone_by_name={},creatures={n}}
function isAliveEntity()return true end
amk_anoms={get_nearest_anomaly_for_pos=function()return nil,nil,nil,100 end,is_anomaly=function()return false end}
function server_object(name)assert(name=="esc_zvezdochet");return {id=6416}end
op22_a30_story_observer={snapshot=function(a,phase)
 observers[#observers+1]=phase
 local r={}
 for _,k in ipairs({"buusty_dialog.koshmar_peshera","arhara_dialog.moroz_sms","arhara_dialog.kanal_sms","arhara_dialog.garbage_adren_sms","arhara_dialog.gar_naemn_grup1_sms","arhara_dialog.lysyi_sms"})do r[k]={"pos_exact=true:ini_exact=true:graph_exact=true:node_exact=true"} end
 if scenario=="restr_mismatch" then r["arhara_dialog.lysyi_sms"]={} end
 return {restrictors=r}
end}
level={present=function()return true end,name=function()return "l01_escape" end,is_ui_shown=function()return not talk end,main_input_receiver=function()if talk then return top end end,
 object_by_id=function(id)assert(id==6416);return n end,get_target_obj=function()return n end,get_target_dist=function()return np.x-pos.x end,
 is_block_action=function(id)return scenario=="blocked" and id==key_bindings.kFWD end}
function level.press_action(k)
 assert(k==key_bindings.kFWD+100 or k==key_bindings.kUSE+100 or k==key_bindings.kQUICK_SAVE+100 or (k>=31 and k<=39))
 actions[#actions+1]="P"..k
 if k==key_bindings.kUSE+100 then if talk and quest then if scenario~="close_refused" then talk=false end else talk=true;if scenario=="unreviewed" then quest=true;talk=false end end
 elseif k>=31 and k<=39 then assert(talk and k==30+digits[selected+1]);selected=selected+1;if selected==4 then quest=true;if scenario=="auto_closed" then talk=false end end end
end
function level.hold_action(k)
 assert(k==key_bindings.kFWD+100);actions[#actions+1]="H"..k
 wishing=scenario~="no_wish"
 if scenario~="nomove" and scenario~="no_wish" then pos.x=pos.x+.15 end
 if scenario=="damage" then a.health=a.health-.01 end
end
function level.release_action(k) actions[#actions+1]="R"..k;wishing=false end
'''
post=r'''
for i=1,4000 do t=t+50;f=f+1;if scenario=="true_closed" and shotframe and f-shotframe>3 then talk=false end;tick(a) end
local text=table.concat(logs)
local function has(s)return text:find(s,1,true)~=nil end
local function count(x)local n=0 for _,v in ipairs(actions)do if v==x then n=n+1 end end return n end
if scenario=="success" or scenario=="transient_child" or scenario=="not_first" or scenario=="auto_closed" then
 assert(has("ZVEZQUEST_DONE PASS") and has("QUEST_STATE_OBSERVED flag=true") and has("NATIVE_F5_REQUEST"),text)
 assert(count("P"..(key_bindings.kUSE+100))==(scenario=="auto_closed" and 1 or 2) and count("P31")==2 and count("R31")==2 and count("P32")==1 and count("P33")==1)
 assert(count("P"..(key_bindings.kQUICK_SAVE+100))==1 and #shots==5)
 assert(table.concat(observers,",")=="BEFORE_TALK,AFTER_QUEST,BEFORE_SAVE,AFTER_SAVE")
 if scenario=="transient_child" then assert(has("status=TRANSIENT_UI")) end
 if scenario=="not_first" then assert(has("provenance=reviewed_native_screenshot")) else assert(has("CHOICE_AUTO_TEXT_MATCH step=1 expected_id=zvezdochet_talk_0 actual_number=2")) end
elseif scenario=="close_refused" then assert(has("POSTQUEST_NATIVE_CLOSE_REQUEST") and has("postquest_ui_not_closed") and count("P"..(key_bindings.kUSE+100))==2 and count("P"..(key_bindings.kQUICK_SAVE+100))==0)
elseif scenario=="restr_mismatch" then assert(has("FIRST_DIALOG_RESTRICTORS exact=5 expected=6") and has("native_actual_quest_state_save_requested_restrictor_mismatch") and count("P"..(key_bindings.kQUICK_SAVE+100))==1)
elseif scenario=="true_closed" then assert(has("native_talk_not_present_reliable") and has("FAILURE_CAPTURE") and selected==0)
elseif scenario=="hidden_child" then assert(has("review_timeout_ui_transient") and has("FAILURE_CAPTURE") and selected==0)
elseif scenario=="wrong_alias" then assert(#logs==0 and #actions==0)
elseif scenario=="blocked" then assert(has("binding_or_block") and #actions==0)
elseif scenario=="no_wish" then assert(has("native_wish_missing") and selected==0)
elseif scenario=="nomove" then assert(has("no_natural_navigation_progress") and selected==0)
elseif scenario=="stale" then assert(has("choice_malformed_or_stale") and selected==0)
elseif scenario=="wrong_partner" then assert(has("native_talk_not_present") and selected==0)
elseif scenario=="no_review" or scenario=="auto_mismatch" then assert(has("review_timeout") and selected==0)
elseif scenario=="unreviewed" then assert(has("quest_state_without_all_reviewed_choices") and selected==0)
elseif scenario=="damage" then assert(has("actual_damage_or_exposure") and selected==0)
elseif scenario=="paused" or scenario=="dead" then assert(has("ZVEZQUEST_DONE PARTIAL") and #actions==0) end
'''
cases=['success','auto_closed','close_refused','restr_mismatch','not_first','auto_mismatch','transient_child','true_closed','hidden_child','wrong_alias','blocked','no_wish','nomove','stale','wrong_partner','no_review','unreviewed','damage','paused','dead']
for case in cases:
 b=pre.replace('@@CASE@@',json.dumps(case)).encode('ascii')+b'\n'+module+b'\n'+post.encode('ascii')
 run(b,case,True);print('actual Lua DLL mock contract PASS',case)
print('ALL 20 MOCK TESTS PASS; NO GAME EXECUTION')
