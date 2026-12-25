local scenario=@@CASE@@
local t,f=0,0
local logs,saves={},{}
local pos={x=0,y=0,z=0}
local movement=false
local created,released=0,0
local se,z,sid,inside_prior=nil,nil,nil,false
local mode=0
local APP="_appdata_ixray_wave24_restrictorprobe_a32"
local function normpath(n)
 local map={["$app_data_root$"]=APP,["$game_saves$"]=APP.."/savedgames",["$game_scripts$"]="_op22_wave24_restrictorprobe_scripts_a32",["$game_config$"]="_op22_wave24_restrictorprobe_configs_a32",["$screenshots$"]=APP.."/screenshots",["$logs$"]=APP.."/logs",["$game_settings$"]=APP.."/settings",["$fs_root$"]="root"}
 return map[n]
end
function getFS() return {path_exist=function(_,n)return normpath(n)~=nil end,update_path=function(_,n)return normpath(n) end} end
function save_extension() return ".scop" end
io={open=function(path,mode)
 if mode=="a" then return {write=function(_,s)logs[#logs+1]=s end,close=function()end} end
 if mode=="rb" and saves[path] then return {read=function(_,n)return "\255\255\255\255\6\0\0\0\1\0\0\0" end,seek=function()return 100 end,close=function()end} end
 end}
function get_console()return {get_bool=function()return false end,execute=function(_,cmd)local n=cmd:match("^save (.+)$");assert(n);saves[APP.."/savedgames/"..n..".scop"]=true end}end
function vector() return {set=function(self,x,y,z) self.x=x;self.y=y;self.z=z;return self end} end
function device() return {dwtime_continual=t,frame=f,precache_frame=0,is_paused=function()return false end,cam_dir={x=1,y=0,z=0}} end
function game_is_running()return true end
function app_ready()return true end
function is_god_mode()return false end
game={has_active_tutorial=function()return false end}
game_object={enemy=1}
EMovementStates={eReal=1,eWishful=2};EMoveCommand={mcAnyMove=1,mcSprint=2,mcJumpSeq=4,mcJump=8,mcFwd=16}
local names={"kFWD","kBACK","kL_STRAFE","kR_STRAFE","kLEFT","kRIGHT","kUP","kDOWN","kJUMP","kCROUCH","kACCEL","kINVENTORY","kQUIT","kUSE","kPDA","kQUICK_SAVE","kQUICK_LOAD","kWPN_FIRE","kWPN_ZOOM"};key_bindings={};for i,n in ipairs(names) do key_bindings[n]=i end
DIK_keys={DIK_MOUSE_1=200,DIK_MOUSE_2=201,DIK_MOUSE_3=202,DIK_X=203}
function key_state()return false end
function any_binded_key_for_action_pressed_c()return false end
function bind_to_dik(id)return id end
function dik_to_bind(k)return k end
u3_utils={can_save=function()return scenario~="blocked_before" end}
local actor={health=.05,radiation=0,psy_health=1,id=function()return 0 end,alive=function()return true end,is_talking=function()return false end,has_info=function(_,n)return n=="save_prohibited" and scenario=="blocked_after" and released==1 end,position=function()return pos end,game_vertex_id=function()return 199 end,enemy_see_actor=function()return false end,get_movement_state=function(_,state,mask)return state==2 and (mask==16 or mask==1) and movement or false end,iterate_inventory=function()end}
db={actor=actor,zone_by_name={},creatures={},storage={}}
amk_anoms={get_nearest_anomaly_for_pos=function()return nil,nil,nil,10 end,is_anomaly=function()return false end}
function isAliveEntity()return true end
level={present=function()return true end,is_ui_shown=function()return true end,main_input_receiver=function()return nil end,is_block_action=function()return false end,vertex_id=function()return 373155 end,vertex_position=function()return {x=.62,y=0,z=0} end,get_target_dist=function()return 3 end,press_action=function()end,hold_action=function()movement=true end,release_action=function()movement=false end,object_by_id=function(id)if z and id==z:id() then return z end end}
function story_object(id) if scenario=="collision" and not se then return {id=888} end;if sid==id and se then return se end end
function server_object(id)if se and se.id==id then return se end end
function net_packet()
 local q,i={},1
 return {w_begin=function()end,set=function(self,x)q=x end,w_tell=function()return 2+18+#se.ini+1+8+19 end,r_seek=function()i=1 end,r_u16=function()local x=q[i];i=i+1;return x end,r_float=function()local x=q[i];i=i+1;return x end,r_u32=function()local x=q[i];i=i+1;return x end,r_u8=function()local x=q[i];i=i+1;return x end,r_stringZ=function()local x=q[i];i=i+1;return x end,r_eof=function()return i==#q+1 end}
end
function create(section,v,lv,gv)
 assert(section=="space_restrictor" and not se);created=created+1
 se={id=321,section_name=function()return "space_restrictor" end,g=gv,n=lv,c=v,r=0,ini="",get_ini_lua_string=function(self)return self.ini end,set_ini_lua_string=function(self,s)self.ini=s end,
 add_shape=function(self,r)
 self.r=r
 if scenario=="no_client" then return end
 z={id=function()return 321 end,name=function()return "space_restrictor0321" end,clsid=function()return 1 end,position=function()return self.c end,inside=function(_,p)return math.abs(p.x-self.c.x)<=self.r end}
 db.zone_by_name[z:name()]=z;db.storage[321]={}
 end,STATE_Write=function(self,p)p:set({self.g,0,0,self.n,0,self.ini,sid,4294967295,1,0,0,0,0,self.r,0})end}
 return se
end
ai={assign_story_id=function(_,id,key)assert(se and id==se.id);sid=key end}
function alife()return {iterate_alife_objects=function(_,fn)if se then fn(se) end end}end
m_netpk={get=function(o,m)assert(m==1);return {isOk=function()return true end,get=function()return {shapes={count=function()return 1 end,get=function()return {getTable=function()return {type=0,offset={x=0,y=0,z=0},radius=o.r} end} end},game_vertex_id=o.g,level_vertex_id=o.n} end}end}
function release(o)assert(se==o);released=released+1;se=nil;sid=nil;if scenario~="stale_release" then db.zone_by_name[z:name()]=nil;db.storage[321]=nil;z=nil end end
local function dispatch()
 if not z then return end
 local inside=z:inside(pos)
 if inside and mode==0 then mode=1;on_enter(actor,z);if scenario=="duplicate" then on_enter(actor,z) end
 elseif not inside and mode==1 then mode=2;on_exit(actor,z) end
end
