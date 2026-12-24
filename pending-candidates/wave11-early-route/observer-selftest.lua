-- Mock source-state contract on actual Lua DLL. NOT actual gameplay.
local tag="route_mock";local app="_appdata_ixray_early_mock";local scripts="_op22_early_scripts_mock";local configs="_op22_early_configs_mock";local token="mocktoken";local obs=app.."/op22_early_"..tag..".observe";local gatepath=app.."/op22_early_"..tag..".gate";local header="OP22_EARLY_ROUTE_SESSION="..token
local files={[gatepath]=header..":SYNC_OK\n"};local origopen=io.open
io.open=function(p,m)
 if m=="r" and not files[p] then return nil end
 if not files[p] then files[p]="" end
 local at=0;local f={}
 function f:seek(w,n)if w=="set" then at=n elseif w=="end" then at=#files[p] end;return at end
 function f:read(mode)local x=files[p]:sub(at+1):match("^([^\n]*)\n");if x then at=at+#x+1;return x end end
 function f:write(s)files[p]=files[p]..s;at=#files[p] end;function f:close()end
 function f:lines()return function()return f:read("*l")end end
 return f
end
local paths={['$fs_root$']='d:/dev/',['$app_data_root$']='d:/dev/'..app..'/', ['$game_saves$']='d:/dev/'..app..'/savedgames/', ['$game_scripts$']='d:/dev/'..scripts..'/', ['$game_config$']='d:/dev/'..configs..'/'}
local fs={};function fs:update_path(k,v)return paths[k]end;function fs:path_exist(k)return paths[k]~=nil end;function getFS()return fs end;function save_extension()return '.scop'end
local now,frame=0,0;function time_global()return now end;function device()return{frame=frame,precache_frame=0,is_paused=function()return false end}end;function app_ready()return true end;game={has_active_tutorial=function()return false end};op22_compat={param_get=function(k)assert(k=='pause_on_load');return 'off'end}
function vector()return{set=function(self,x,y,z)return {x=x,y=y,z=z} end}end
local levelname='l01_escape';local talking=nil;local menubox=nil;local widget={IsShown=function()return true end,FindWindow=function(self,n)return self end};local ui_menu={IsShown=function()return menubox~=nil end,GetMenuMode=function()return 4 end,GetInvBox=function()return menubox end};ActorMenu={get_actor_menu=function()return ui_menu end};EMenuMode={mmDeadBodySearch=4}
local source_flags={zvezdochet_talk_start=true,x_first_run=true,global_dialogs=true};local inv={medkit=1,wpn_pm=1};local client={};local named={};local objects={}
local function obj(id,section,x,y,z,g,n,parent)local a={id=id,position={x=x,y=y,z=z},m_game_vertex_id=g,m_level_vertex_id=n,parent_id=parent or 65535};function a:section_name()return section end;return a end
local function live(id)return {id=function()return id end}end
named.doktor1=obj(6354,'stalker_trader',-211,-23,-126,59,41973);named.peshera_shaxter=obj(37594,'stalker_trader',-188,-2,-76,2880,506);named.l01_escape_inventory_box_0003=obj(6138,'inventory_box',79,0,462,1,1);objects={named.doktor1,named.peshera_shaxter,named.l01_escape_inventory_box_0003};client[6354]=live(6354);client[37594]=live(37594);client[6138]=live(6138)
function server_object(n)return named[n]end;function story_object(n)return nil end
local function pos(i)return {x=i,y=0,z=0}end
level={present=function()return true end,name=function()return levelname end,main_input_receiver=function()return talking and widget or menubox and ui_menu or nil end,is_ui_shown=function()return not talking and not menubox end,object_by_id=function(id)return client[id]end,valid_vertex_id=function(i)return i>=1 and i<=3 end,vertex_position=pos,vertex_id=function(p)return 1 end,is_accessible_vertex_id=function(i)return true end,vertex_in_direction=function(av,dir,d)return 3 end}
function alife()return{iterate_alife_objects=function(_,f)for _,o in ipairs(objects)do f(o)end end}end
local actor={health=1};function actor:id()return 0 end;function actor:alive()return true end;function actor:has_info(k)return source_flags[k]==true end;function actor:position()return pos(1)end;function actor:level_vertex_id()return 1 end;function actor:is_talking()return talking~=nil end;function actor:get_talk_partner()return talking end;function actor:iterate_inventory(f,dummy)for k,n in pairs(inv)do for i=1,n do f(dummy,{section=function()return k end})end end end;function actor:object(k)return inv[k] and inv[k]>0 and {section=function()return k end} or nil end;task={in_progress=1};function actor:get_task(k,b)return{get_objectives_cnt=function()return 3 end,get_objective=function(_,i)return{get_state=function()return 1 end}end}end
db={actor=actor,creatures={}};local screenshot=0;function get_console()return{execute=function(_,s)assert(s:match('^screenshot op22_early_'));screenshot=screenshot+1 end}end
@@PROBE@@
local function pump()for _=1,2 do now=now+1200;frame=frame+5;tick(actor)end end
pump();assert(files[obs]:find('MILESTONE label=SEED_BASELINE',1,true));assert(screenshot==1)
talking=client[6354];pump();assert(files[obs]:find('MILESTONE label=DOCTOR_TALK_OPEN',1,true));assert(screenshot==2)
talking=nil;source_flags.helping_fox=true;source_flags.kordon_doctor_dialog_start=true;inv.medkit=2;inv.snotvornoe_tele=1
local box=obj(500,'m_inventory_box16',-.047491822391748,-2.4808914661407,-9.304651260376,2880,32285);local art=obj(501,'af_part_monolit',.101,-2.429,-8.607,2880,32286);objects[#objects+1]=box;objects[#objects+1]=art;client[500]=live(500);client[501]=live(501)
pump();assert(files[obs]:find('MILESTONE label=DOCTOR_QUEST_REWARD',1,true));assert(screenshot==3)
levelname='peshera';source_flags.peshera_go=true;inv.snotvornoe_tele=nil;pump();assert(files[obs]:find('MILESTONE label=CAVE_ENTRY',1,true));assert(screenshot==4)
menubox=client[500];pump();assert(files[obs]:find('MILESTONE label=CAVE_BOX_OPEN',1,true));assert(screenshot==5)
menubox=nil;for k,n in pairs({af_dik_1=5,af_part_monolit=1,af_power_3=1,wpn_usas20=1,exo_military_outfit=1,wpn_eagle_mark=1,af_vyvert_green=1,karta_peschera=1}) do inv[k]=n end;pump();assert(files[obs]:find('MILESTONE label=CAVE_REQUIRED_ITEMS_READY',1,true));assert(screenshot==6)
talking=client[37594];pump();assert(files[obs]:find('MILESTONE label=MINER_TALK_OPEN',1,true));assert(screenshot==7)
talking=nil;source_flags.arhara_shaxter_start=true;source_flags.encyclopedy=true;inv.shaxter_tele=1;pump();assert(files[obs]:find('MILESTONE label=MINER_HANDIN_REWARD',1,true));assert(screenshot==8)
levelname='l01_escape';source_flags.peshera_go=false;inv.shaxter_tele=nil;pump();assert(files[obs]:find('MILESTONE label=RETURN_CORDON',1,true));assert(screenshot==9);assert(not files[obs]:find('OBSERVER_ERROR',1,true),files[obs]);assert(not files[obs]:find('PARTIAL',1,true),files[obs]);assert(files[obs]:find('ROUTE_NATIVE_MAP_MATCH level=l01_escape',1,true));assert(files[obs]:find('ROUTE_NATIVE_MAP_MATCH level=peshera',1,true));stop();assert(files[obs]:find('ACTOR_TEARDOWN',1,true));io.open=origopen;print('EARLY_ROUTE_OBSERVER_MOCK PASS exact session/seed/native route; nine passive milestone/capture states; actual game not executed')
