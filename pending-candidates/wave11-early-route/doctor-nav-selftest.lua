-- Deterministic simulated native input/geometry contract only (not real engine or game state).
local TAG,APP,HEADER="navmock","isolated_mock","OP22_EARLY_ROUTE_SESSION=mock"
local full_route=@@REAL_ROUTE@@
local routes={l01_escape={}}
for i=0,30 do routes.l01_escape[#routes.l01_escape+1]={i+1,0.7*i,0,0} end
for i=1,30 do routes.l01_escape[#routes.l01_escape+1]={31+i,21,0,0.7*i} end
if full_route then routes.l01_escape=full_route end
local rows=routes.l01_escape;local route_valid={l01_escape=true};local seen={SEED_BASELINE=true};local captures={SEED_BASELINE=true};local logs={};local t,fr=0,0;local p={x=0,y=0,z=0};local theta,pitch=0,0;local active_key=nil;local presses,releases,uses,numbers,turns=0,0,0,0,0;local talking=false;local doctorflag=false;local reward=false;local force_ui=false;local physical=false;local obstruct=false;local hostile=false;local anomaly=false;local stuck=false;local risk_cursor=0;local failed=nil;local commands={};local last_step=nil
local goal={x=rows[#rows][2],y=rows[#rows][3],z=rows[#rows][4]};local sim_index=1;local function dist(a,b)return math.sqrt((a.x-b.x)^2+(a.y-b.y)^2+(a.z-b.z)^2)end;local function route_pos(n)return{x=n[2],y=n[3],z=n[4]}end;local function posstr(p)return string.format("(%.3f,%.3f,%.3f)",p.x,p.y,p.z)end
local function emit(s)logs[#logs+1]=s;if s:find('CONTROL_PARTIAL',1,true) then failed=s end;if s:find('DOCTOR_UI_CAPTURE',1,true)then local i=tonumber(s:match('step=(%d+)'));last_step=i end end
local function guard()return true end;local function gate()return true end
function vector()return{set=function(self,x,y,z)return {x=x,y=y,z=z} end}end
local actions={"kLEFT","kRIGHT","kUP","kDOWN","kFWD","kBACK","kL_STRAFE","kR_STRAFE","kUSE","kJUMP","kACCEL","kCROUCH","kSPRINT_TOGGLE","kINVENTORY","kPDA","kQUIT","kQUICK_SAVE","kQUICK_LOAD","kWPN_FIRE","kWPN_ZOOM"};key_bindings={};local ac_by_dik={};for i,k in ipairs(actions)do key_bindings[k]=i;ac_by_dik[i+100]=k end
key_bindings.kNOTBINDED=1000
DIK_keys={DIK_MOUSE_1=300,DIK_MOUSE_2=301,DIK_MOUSE_3=302,DIK_1=401,DIK_2=402};function bind_to_dik(a,s)if s==0 then return a+100 end;return 0 end;function dik_to_bind(d)if d==401 or d==402 then return key_bindings.kNOTBINDED end;return d-100 end
function key_state(d)return physical and d==key_bindings.kFWD+100 or false end;function any_binded_key_for_action_pressed_c(a)return physical and a==key_bindings.kFWD or false end
function time_global()return t end;function device()return{frame=fr,precache_frame=0,is_paused=function()return false end,cam_pos={x=p.x,y=p.y+1.6,z=p.z},cam_dir={x=math.sin(theta)*math.cos(pitch),y=math.sin(pitch),z=math.cos(theta)*math.cos(pitch)},cam_right={x=math.cos(theta),y=0,z=-math.sin(theta)}}end
function app_ready()return true end;game={has_active_tutorial=function()return false end,translate_string=function(k)return 'Talk (F)'end};function story_object()return nil end
local actor={health=1,radiation=0,psy_health=1,power=1};function actor:id()return 0 end;function actor:alive()return true end;function actor:position()return {x=p.x,y=p.y,z=p.z}end;function actor:is_talking()return talking end;function actor:has_info(k)if k=='zvezdochet_talk_start'then return true elseif k=='kordon_doctor_dialog_start' then return doctorflag else return false end end;function actor:object(k)return k=='snotvornoe_tele' and reward and {} or nil end
local d={};function d:id()return 6354 end;function d:position()return goal end;function d:center()return{x=goal.x,y=goal.y+1.3,z=goal.z}end;function d:alive()return true end;function d:is_talk_enabled()return true end;function d:is_talking()return talking end
local function nearest(q,lo,hi)local best,n=lo or 1,math.huge;for i=lo or 1,hi or #rows do local e=dist(q,route_pos(rows[i]));if e<n then best,n=i,e end end;return best end
local function mock_ray(av,dir,len)
 local b=route_pos(rows[av]);local n=math.sqrt(dir.x^2+dir.y^2+dir.z^2);local q={x=b.x+dir.x/n*len,y=b.y+dir.y/n*len,z=b.z+dir.z/n*len};local candidate=nearest(q,math.max(1,av-8),math.min(#rows,av+30))
 if not full_route then return candidate end
 -- Simplified geometric directed-corridor check; no real collision or dynamic objects.
 local dx,dy,dz=q.x-b.x,q.y-b.y,q.z-b.z;local dd=dx*dx+dy*dy+dz*dz;local prev=av;local sign=candidate>=av and 1 or -1
 for i=av+sign,candidate,sign do local pos=route_pos(rows[i]);local t=((pos.x-b.x)*dx+(pos.y-b.y)*dy+(pos.z-b.z)*dz)/dd;local c={x=b.x+dx*t,y=b.y+dy*t,z=b.z+dz*t};if dist(pos,c)>1.0 then return prev end;prev=i end
 return candidate
end
function actor:level_vertex_id()sim_index=nearest(p,math.max(1,sim_index-8),math.min(#rows,sim_index+30));return sim_index end;function actor:relation(o)return hostile and 3 or 0 end;function actor:get_talk_partner()return talking and d or nil end
local enemy={id=function()return 800 end,position=function()return{x=p.x+5,y=0,z=p.z}end,relation=function()return 3 end};db={actor=actor,creatures={},zone_by_name={}};game_object={enemy=3};function isAliveEntity()return true end
amk_anoms={is_anomaly=function()return false end,get_nearest_anomaly_for_pos=function(q)if anomaly then return 42,q,1,1 else return nil,nil,nil,10000000 end end}
function server_object(name)if name=='doktor1' then return{id=6354,position=goal}end end
local function actual_talk(actor,o)return talking and o.id==6354 end;local function normal(actor)return not talking and not force_ui end
local function docray()
 local cp=device().cam_pos;local q=d:center();local ax,az=q.x-cp.x,q.z-cp.z;local len=math.sqrt(ax*ax+az*az);if len<.01 then return false,100 end
 local yaw=math.atan2(ax*math.cos(theta)-az*math.sin(theta),ax*math.sin(theta)+az*math.cos(theta));local py=math.atan2(q.y-cp.y,len)-pitch;local center=dist(p,goal)
 if center<2.1 and math.abs(yaw)<.09 and math.abs(py)<.09 then return true,dist(cp,q) end;return false,100
end
level={present=function()return true end,name=function()return 'l01_escape'end,main_input_receiver=function()return (talking or force_ui) and {} or nil end,is_ui_shown=function()return not talking and not force_ui end,is_block_action=function(k)assert(k>=0 and k<key_bindings.kNOTBINDED-1,"mock invalid native block array index");return false end,valid_vertex_id=function(i)return type(i)=='number' and i>=1 and i<=#rows end,is_accessible_vertex_id=function(i)return true end,vertex_id=function(p)return nearest(p,math.max(1,sim_index-8),math.min(#rows,sim_index+30)) end,vertex_position=function(i)return route_pos(rows[i])end,vertex_in_direction=mock_ray,object_by_id=function(id)if id==6354 and dist(p,goal)<15 then return d end end,get_target_dist=function()if obstruct then return .5 end;local ok,d=docray();return d end,get_target_obj=function()local ok=docray();return ok and d or nil end}
local prompt={IsShown=function()local ok=docray();return ok end,GetText=function()return 'Talk (F)'end};ActorMenu={get_maingame=function()return {UIStaticQuickHelp=prompt}end}
function level.press_action(dik)
 assert(active_key==nil,'overlapping native key press');active_key=dik;presses=presses+1;local a=ac_by_dik[dik];if a=='kLEFT' or a=='kRIGHT' or a=='kUP' or a=='kDOWN' then turns=turns+1 end
 if a=='kUSE'then local ok=docray();assert(ok and dist(p,goal)<=1.35,'non-genuine mock normal use');uses=uses+1;talking=true end
 if dik==401 or dik==402 then assert(talking,'mock number before actual talk');numbers=numbers+1;if numbers==2 then doctorflag=true;reward=true;talking=false;seen.DOCTOR_QUEST_REWARD=true;captures.DOCTOR_QUEST_REWARD=true end end
end
function level.hold_action(dik)assert(active_key==dik,'hold without exact pressed key')end;function level.release_action(dik)assert(active_key==dik,'release wrong key');active_key=nil;releases=releases+1 end
function get_console()return{execute=function(_,name)assert(name:find('screenshot op22_early_',1,true)==1)end}end
local origopen=io.open;io.open=function(path,mode)if commands[path] then return{read=function()return commands[path]end,close=function()end}end;return nil end
local controller_tick,controller_stop
@@CONTROLLER@@
local function frame_tick()
 local dt=.025;t=t+25;fr=fr+1
 if not stuck and active_key then local a=ac_by_dik[active_key];if a=='kRIGHT'then theta=theta+3.1*dt elseif a=='kLEFT'then theta=theta-3.1*dt elseif a=='kUP'then pitch=pitch+2.3*dt elseif a=='kDOWN'then pitch=pitch-2.3*dt elseif a=='kFWD'then p.x=p.x+math.sin(theta)*3.8*dt;p.z=p.z+math.cos(theta)*3.8*dt elseif a=='kBACK'then p.x=p.x-math.sin(theta)*2*dt;p.z=p.z-math.cos(theta)*2*dt end end
 if full_route and active_key and (ac_by_dik[active_key]=="kFWD" or ac_by_dik[active_key]=="kBACK") then sim_index=nearest(p,math.max(1,sim_index-8),math.min(#rows,sim_index+30));p.y=rows[sim_index][3] end
 controller_tick(actor)
 if last_step and not commands[APP..'/op22_early_'..TAG..'_doctor_'..last_step..'.cmd'] then commands[APP..'/op22_early_'..TAG..'_doctor_'..last_step..'.cmd']=HEADER..':DOCTOR_STEP='..last_step..':KEY=1:SHOT='..string.rep('a',64)..'\n' end
end
local function reset()
 nav={phase='seed',pulses=0,walk_pulses=0,turn_pulses=0,index=nil,held=nil,travel=0,stalls=0,bad_turns=0,reviewed=0,step=1};seen={SEED_BASELINE=true};captures={SEED_BASELINE=true};t=0;fr=0;p=route_pos(rows[1]);sim_index=1;theta=0;pitch=0;active_key=nil;presses=0;releases=0;uses=0;numbers=0;turns=0;talking=false;doctorflag=false;reward=false;force_ui=false;physical=false;obstruct=false;hostile=false;anomaly=false;stuck=false;db.creatures={};actor.health=1;actor.radiation=0;actor.psy_health=1;actor.power=1;logs={};failed=nil;commands={};last_step=nil
end
local function run_until(predicate,n)
 for i=1,n do frame_tick();if predicate() then return true end end;return false
end
reset();assert(run_until(function()return nav.phase=='done'end,full_route and 25000 or 15000),'controller timeout');if failed then error(failed..' last='..table.concat(logs,'\n',math.max(1,#logs-10)))end
assert(uses==1 and numbers==2 and active_key==nil and presses==releases and nav.walk_pulses>0 and turns>0 and nav.index>=#rows-18,'successful mock ordinary input proof')
print(string.format('DOCTOR_CONTROLLER_MOCK PASS %s travel=%.3f pulses=%d time_s=%.1f press_release=%d use=%d reviewed=%d',full_route and "actual graph points simulated geometry" or "curved directed route",nav.travel,nav.pulses,t/1000,presses,uses,numbers))
if full_route then io.open=origopen;return end
local function begin_move()reset();assert(run_until(function()return nav.held and nav.held.name=='kFWD'end,2000),'did not reach first bounded move')end
begin_move();hostile=true;db.creatures={enemy};assert(run_until(function()return nav.phase=='done'end,40));assert(failed:find('hostile_within_30m',1,true) and active_key==nil and presses==releases,'hostile stop')
begin_move();anomaly=true;assert(run_until(function()return nav.phase=='done'end,40));assert(failed:find('anomaly_margin',1,true) and active_key==nil and presses==releases,'anomaly stop')
begin_move();physical=true;frame_tick();assert(nav.phase=='done' and failed:find('physical_input',1,true) and not active_key and presses==releases,'physical input stop')
begin_move();force_ui=true;frame_tick();assert(nav.phase=='done' and failed:find('unexpected_native_ui',1,true) and not active_key and presses==releases,'unexpected UI stop')
begin_move();obstruct=true;frame_tick();assert(nav.phase=='done' and failed:find('obstruction_during_pulse',1,true) and not active_key and presses==releases,'ray obstruction stop')
begin_move();actor.health=actor.health-.01;frame_tick();assert(nav.phase=='done' and failed:find('damage_radiation_or_psy_declined',1,true) and not active_key and presses==releases,'damage stop')
begin_move();stuck=true;assert(run_until(function()return nav.phase=='done'end,3000));assert(failed:find('native_pulses_stalled_or_diverged',1,true) and not active_key and presses==releases,'stalled movement stop')
print('DOCTOR_CONTROLLER_MOCK STOPS PASS hostile, anomaly, physical input, unexpected UI, obstruction, damage, stalled ordinary movement; all held keys released')
io.open=origopen
