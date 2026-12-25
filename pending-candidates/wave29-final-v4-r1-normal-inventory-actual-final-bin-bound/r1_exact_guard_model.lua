-- Exact extracted R1 guard/state functions; model-only mocks, no game calls.
local count=0
local function pass()count=count+1 end
local function bad(f)local ok=pcall(f);assert(not ok,"invalid accepted");pass()end
local function finite(n)return type(n)=="number" and n==n and math.abs(n)<100000000 end
local function emit(s)end
local function frame()return 10 end
local calls={};local blocked,pressed,failpress=false,false,false
key_bindings={kINVENTORY=50,kFWD=8};DIK_keys={DIK_MOUSE_1=1,DIK_MOUSE_2=2,DIK_MOUSE_3=3,DIK_X=4}
function any_binded_key_for_action_pressed_c(k)return pressed end
function key_state(k)return false end
function bind_to_dik(k,i)return 12 end;function dik_to_bind(d)return 50 end
level={is_block_action=function(k)return blocked end,press_action=function(d)calls[#calls+1]="press:"..d;if failpress then error("native failure")end end,release_action=function(d)calls[#calls+1]="release:"..d end}
local function input_clear()
 for _,name in ipairs({"kFWD","kBACK","kL_STRAFE","kR_STRAFE","kLEFT","kRIGHT","kUP","kDOWN","kJUMP","kCROUCH","kACCEL","kINVENTORY","kQUIT","kUSE","kPDA","kQUICK_SAVE","kQUICK_LOAD","kWPN_FIRE","kWPN_ZOOM"}) do local k=key_bindings[name];if type(k)=="number" and any_binded_key_for_action_pressed_c(k)~=false then return false end end
 for _,name in ipairs({"DIK_MOUSE_1","DIK_MOUSE_2","DIK_MOUSE_3","DIK_X"})do local k=DIK_keys[name];if type(k)~="number" or key_state(k)~=false then return false end end;return true
end
local function action(which)
 assert(input_clear(),"native external input active");local k=key_bindings.kINVENTORY;assert(type(k)=="number" and level.is_block_action(k)==false and any_binded_key_for_action_pressed_c(k)==false,"native inventory binding blocked")
 for i=0,1 do local d=bind_to_dik(k,i);if type(d)=="number" and d>0 and dik_to_bind(d)==k and key_state(d)==false then
  local f=frame();local ok,why=pcall(level.press_action,d);local rel,msg=pcall(level.release_action,d);assert(ok and rel,"actual native inventory action failed "..tostring(why or msg));emit(string.format("R1_NATIVE_INVENTORY_ACTION phase=%s frame=%d dik=%d press=true release=true physical_SDL=false",which,f,d));return
 end end;error("no actual unpressed inventory key")
end

action("open");assert(table.concat(calls,",")=="press:12,release:12");pass();blocked=true;bad(function()action("open")end);blocked=false;pressed=true;bad(function()action("open")end);pressed=false;assert(#calls==2);failpress=true;bad(function()action("close")end);assert(#calls==4 and calls[4]=="release:12");failpress=false
local H={"advancer","asket","asket_v2","cop","cop_v2","cop_v3","default_hud","heroin_zero","heroin_zero_v2","modern","neoclassic","oracle_new","overhaul","overhaul_2","overhaul_light","pda","serafim","stalker_shoc"}
local I={"alter_dark","alter_light","alter_medium","classic_fly_dark","classic_fly_light","classic_fly_medium","default","default_light","default_medium","homyak_dark","homyak_light","homyak_medium","project_x_dark","project_x_light","project_x_medium"}
local hname,iname,atlas_bad="default_hud","default_medium",false
local function mgr(names,selected)return {enabled=function()return true end,current=function()return {get_name=function()return selected end}end,profiles=function()local r={};for _,n in ipairs(names)do r[#r+1]={get_name=function()return n end}end;return r end}end
function get_multihuds()return mgr(H,hname)end;function get_multiinvs()return mgr(I,iname)end
function get_console()return {get_string=function(_,n)return ({g_current_hud=hname,g_current_inventory=iname,hud_art_panel_visible="on",g_artefacts_on_hud="true"})[n]end}end
function GetTextureInfo(k,f)local r=k=="ui_hud_map" and {x1=1024,y1=0,x2=1373,y2=241} or {x1=745,y1=0,x2=981,y2=40};if atlas_bad then r.x2=1 end;return {get_file_name=function()return "op22_skin/huds/default_hud/textures/ui/ui_hud" end,get_rect=function()return r end}end
local function profile()
 local h,i=assert(get_multihuds()),assert(get_multiinvs())
 assert(h:enabled() and i:enabled() and h:current() and i:current() and h:current():get_name()=="default_hud" and i:current():get_name()=="default_medium","native selected baseline mismatch")
 local function roster(m,want)local seen,n={},0;for _,p in pairs(m:profiles())do local v=p:get_name();assert(type(v)=="string" and not seen[v],"invalid native profile roster");seen[v]=true;n=n+1 end;assert(n==#want,"native full roster count");for _,name in ipairs(want)do assert(seen[name],"native full roster missing "..name)end end
 roster(h,{"advancer","asket","asket_v2","cop","cop_v2","cop_v3","default_hud","heroin_zero","heroin_zero_v2","modern","neoclassic","oracle_new","overhaul","overhaul_2","overhaul_light","pda","serafim","stalker_shoc"})
 roster(i,{"alter_dark","alter_light","alter_medium","classic_fly_dark","classic_fly_light","classic_fly_medium","default","default_light","default_medium","homyak_dark","homyak_light","homyak_medium","project_x_dark","project_x_light","project_x_medium"})
 local c=get_console();assert(c:get_string("g_current_hud")=="default_hud" and c:get_string("g_current_inventory")=="default_medium" and c:get_string("hud_art_panel_visible")=="on" and c:get_string("g_artefacts_on_hud")=="true","native console baseline differs")
 local path="op22_skin/huds/default_hud/textures/ui/ui_hud"
 local function atlas(k,f,x1,y1,x2,y2)local t=assert(GetTextureInfo(k,f));local n=t:get_file_name();local r=t:get_rect();assert(type(n)=="string" and n:gsub("\\","/"):lower()==path and r and r.x1==x1 and r.y1==y1 and r.x2==x2 and r.y2==y2,"actual default HUD atlas identity "..k)end
 atlas("ui_hud_map","ui_hud_fragBig",1024,0,1373,241);atlas("ui_hud_fragBig","ui_hud_map",745,0,981,40)
 emit("R1_PROFILE_PASS frame="..frame().." hud=default_hud inventory=default_medium roster=18/15 art=on map="..path.." map_rect=1024,0,1373,241 frag_rect=745,0,981,40")
end

profile();pass();hname="cop";bad(profile);hname="default_hud";table.remove(I);bad(profile);I[#I+1]="project_x_medium";atlas_bad=true;bad(profile);atlas_bad=false
local rootname,bagname,bagy,modern="op22_r1_inventory","op22_r1_bag",355,false
local root={IsAlive=function()return true end,IsShown=function()return true end,IsEnabled=function()return true end,WindowName=function()return rootname end,GetAbsoluteRect=function(_,r)r.x1=0;r.y1=0;r.x2=1024;r.y2=768 end}
local bag={IsAlive=function()return true end,IsShown=function()return true end,WindowName=function()return bagname end,GetParent=function()return root end,GetAbsoluteRect=function(_,r)r.x1=0;r.y1=bagy;r.x2=1024;r.y2=bagy+412 end}
root.FindStatic=function()return bag end;level.main_input_receiver=function()return root end;ActorMenu={get_actor_menu=function()return modern end};function Frect()return {}end
local function rect(w)local r=Frect();w:GetAbsoluteRect(r);return r end
local function rectmatch(r,a)return r and finite(r.x1) and finite(r.y1) and finite(r.x2) and finite(r.y2) and math.abs(r.x1-a[1])<.05 and math.abs(r.y1-a[2])<.05 and math.abs(r.x2-a[3])<.05 and math.abs(r.y2-a[4])<.05 end
local function actual_inventory()
 local w=level.main_input_receiver();if not w or ActorMenu.get_actor_menu() or not w:IsAlive() or not w:IsShown() or not w:IsEnabled() or w:WindowName()~="op22_r1_inventory" then return false end
 local wr=rect(w);if not rectmatch(wr,{0,0,1024,768})then return false end
 local b=w:FindStatic("op22_r1_bag");if not b or not b:IsAlive() or not b:IsShown() or b:WindowName()~="op22_r1_bag" then return false end
 local parent=b:GetParent();if not parent or not parent:IsAlive() or parent:WindowName()~=w:WindowName() then return false end
 local br=rect(b);if not rectmatch(br,{0,355,1024,767}) and not rectmatch(br,{0,352,1024,764})then return false end;return true,br
end

assert(actual_inventory());pass();bagy=352;assert(actual_inventory());pass();bagy=350;assert(not actual_inventory());pass();bagy=355;rootname="wrong";assert(not actual_inventory());pass();rootname="op22_r1_inventory";bagname="wrong";assert(not actual_inventory());pass();bagname="op22_r1_bag";modern=true;assert(not actual_inventory());pass();modern=false
-- Whole exact phase transition function below; all dependencies are mocks.
do
 local S={phase="waiting"};local nowv,framev,locked,failflags=0,100,false,false;local log={};local a={active_slot=function()return 2 end,has_info=function(_,n)return n=="actor_cant_move" and locked end};local function add(k,v)log[#log+1]=k..":"..tostring(v)end
 local function now()return nowv end;local function frame()return framev end;local function emit(x)add("emit",x)end
 local APP="isolated";local op22_r1_autopause={completed=function()return true end,gameplay_ready=function()return not locked end};local amk={oau_watchdog=0}
 local function world_ready()return not locked end;local function alive_ready()return true end;local function input_clear()return true end;local function safety()end;local function size()return 3933410 end;local function extra_flags()return failflags and "changed" or "same" end
 local function snapshot(_,v)add("snapshot",v)end;local function profile()add("profile","exact")end;local function scale_atlas()add("scale",9)end;local function capture(x) add("capture",x)end
 local function action(x)add("action",x);locked=(x=="open")end;local function actual_inventory()return locked,{x1=0,y1=355,x2=1024,y2=767}end
local function phase(p,timeout,delay)S.phase=p;S.deadline=now()+timeout;S.next=now()+(delay or 0);S.minframe=frame()+3 end
local function step(a)
 assert(amk.oau_watchdog==0,"fixture must run outside original actor watchdog")
 if S.phase=="waiting" then
  if not op22_r1_autopause.completed() then op22_r1_autopause.gameplay_ready(a);return end
  if not op22_r1_autopause.gameplay_ready(a) or not world_ready(a) then return end
  assert(size(APP.."/savedgames/r1_cordon_seed.scop")==3933410,"actual exact seed byte length mismatch")
  safety(a);S.initial_active=a:active_slot();S.extra_flags=extra_flags(a);snapshot(a,"before");profile();scale_atlas();capture("world_before",a);phase("open_request",12000,750);return
 end
 assert(alive_ready(a) and input_clear() and now()<=S.deadline,"native readiness or bounded phase timeout");safety(a)
 if now()<S.next or frame()<S.minframe then return end
 if S.phase=="open_request" then assert(world_ready(a) and a:active_slot()==S.initial_active and extra_flags(a)==S.extra_flags,"native world changed before open");action("open");phase("opened",15000,0);return end
 if S.phase=="opened" then
  local yes,br=actual_inventory();if not yes or not a:has_info("actor_cant_move")then return end
  snapshot(a,"opened");emit(string.format("R1_ACTUAL_OPEN frame=%d actor_cant_move=true native_legacy=true root=0,0,1024,768 bag=%.2f,%.2f,%.2f,%.2f",frame(),br.x1,br.y1,br.x2,br.y2));capture("inventory_open",a);phase("close_request",12000,1000);return
 end
 if S.phase=="close_request" then assert(actual_inventory() and a:has_info("actor_cant_move"),"native inventory disappeared prematurely");snapshot(a,"before_close");action("close");phase("closed",15000,500);return end
 if S.phase=="closed" then
  if not world_ready(a) or a:active_slot()~=S.initial_active or extra_flags(a)~=S.extra_flags then return end
  snapshot(a,"after");emit("R1_ACTUAL_CLOSE frame="..frame().." actor_cant_move=false native_receiver_absent=true HUD=true active_slot_same=true flags_same=true custody_same=true")
  capture("world_after",a);S.done=true;emit("R1_DONE PASS inventory_open_close=true verified_custody17=true no_use_save_move=true physical_SDL=false");return
 end;error("unexpected R1 phase")
end

 local function advance(ms)nowv=nowv+ms;framev=framev+3;step(a)end
 amk.oau_watchdog=1;bad(function()step(a)end);amk.oau_watchdog=0;step(a);assert(S.phase=="open_request" and not locked);pass();advance(750);assert(S.phase=="opened" and locked);pass();advance(1);assert(S.phase=="close_request");pass();advance(1000);assert(S.phase=="closed" and not locked);pass();failflags=true;advance(500);assert(not S.done and S.phase=="closed");pass();failflags=false;advance(1);assert(S.done and log[#log]=="emit:R1_DONE PASS inventory_open_close=true verified_custody17=true no_use_save_move=true physical_SDL=false");pass()
 local actions,captures,snaps={},{},{};for _,l in ipairs(log)do if l:sub(1,7)=="action:"then actions[#actions+1]=l end;if l:sub(1,8)=="capture:"then captures[#captures+1]=l end;if l:sub(1,9)=="snapshot:"then snaps[#snaps+1]=l end end
 assert(table.concat(actions,",")=="action:open,action:close" and table.concat(captures,",")=="capture:world_before,capture:inventory_open,capture:world_after" and table.concat(snaps,",")=="snapshot:before,snapshot:opened,snapshot:before_close,snapshot:after");pass()
end
assert(count==22,"expected exact model count got "..count);print("R1 EXACT EXTRACTED SOURCE MODEL PASS count="..count)
