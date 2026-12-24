-- Test-only controller injected into isolated passive early-route probe when explicitly opted in.
-- Only ordinary bound native key press/hold/release; never actor/AI/camera position writes.
local nav={phase="seed",pulses=0,walk_pulses=0,turn_pulses=0,index=nil,held=nil,travel=0,stalls=0,bad_turns=0,reviewed=0,step=1}
local nav_actions={"kLEFT","kRIGHT","kUP","kDOWN","kFWD","kBACK","kL_STRAFE","kR_STRAFE","kUSE","kJUMP","kACCEL","kCROUCH"}
local function finite(n)return type(n)=="number" and n==n and math.abs(n)<100000000 end
local function valid_vec(v)return v and finite(v.x) and finite(v.y) and finite(v.z)end
local function copypos(v)return {x=v.x,y=v.y,z=v.z}end
local function v3(p)return vector():set(p.x,p.y,p.z)end
local function planar_dist(a,b)return math.sqrt((a.x-b.x)^2+(a.z-b.z)^2)end
local function valid_action(action)
 local unbound=key_bindings.kNOTBINDED
 return type(action)=="number" and type(unbound)=="number" and action>=0 and action<unbound-1 and action==math.floor(action)
end
local function binding(name)
 local action=key_bindings[name]
 if not valid_action(action) or level.is_block_action(action)~=false or any_binded_key_for_action_pressed_c(action)~=false then return nil end
 for slot=0,1 do local dik=bind_to_dik(action,slot);if type(dik)=="number" and dik>0 and dik_to_bind(dik)==action and key_state(dik)==false then return dik end end
end
local function physical_clear()
 for _,name in ipairs(nav_actions) do local action=key_bindings[name];if not valid_action(action) or any_binded_key_for_action_pressed_c(action)~=false then return false,"physical_input_or_unknown_"..name end end
 for _,name in ipairs({"kSPRINT_TOGGLE","kINVENTORY","kPDA","kQUIT","kQUICK_SAVE","kQUICK_LOAD","kWPN_FIRE","kWPN_ZOOM"}) do local action=key_bindings[name];if valid_action(action) and any_binded_key_for_action_pressed_c(action)~=false then return false,"physical_input_or_unknown_"..name end end
 for _,name in ipairs({"DIK_MOUSE_1","DIK_MOUSE_2","DIK_MOUSE_3"}) do local dik=DIK_keys[name];if type(dik)~="number" or key_state(dik)~=false then return false,"physical_mouse_or_unknown_"..name end end
 return true
end
local function release(reason)
 local h=nav.held;if not h then return true end;nav.held=nil
 local ok,err=pcall(level.release_action,h.dik);emit("CONTROL_RELEASE action="..h.name.." dik="..h.dik.." reason="..reason.." ok="..tostring(ok).." detail="..tostring(err));return ok
end
local function end_control(why,ok)
 if nav.phase=="done" then return end
 local release_ok=release("control_terminal");nav.phase="done"
 emit((ok and release_ok and "CONTROL_PASS" or "CONTROL_PARTIAL").." reason="..why.." route_index="..tostring(nav.index).." pulses="..nav.pulses.." walk_pulses="..nav.walk_pulses.." turn_pulses="..nav.turn_pulses.." distance_m="..string.format("%.3f",nav.travel).." reviewed_numbers="..nav.reviewed.." native_use_once="..tostring(nav.used==true))
end
controller_stop=function(reason)if nav.phase~="done" then end_control(reason or "actor_teardown",false)end end
local function basic(actor)
 if not actor or not db.actor or actor:id()~=db.actor:id() or actor:id()~=0 or not actor:alive() or not level.present() or level.name()~="l01_escape" then return false,"not_exact_alive_cordon_actor" end
 if not guard() or not gate() or not seen.SEED_BASELINE or not route_valid.l01_escape then return false,"not_exact_isolated_seed_or_route" end
 if not actor:has_info("zvezdochet_talk_start") or actor:has_info("peshera_go") or actor:has_info("arhara_shaxter_start") or story_object(91)~=nil then return false,"unexpected_quest_scope" end
 if not app_ready() or device().precache_frame~=0 or device():is_paused() or game.has_active_tutorial() then return false,"native_input_unready" end
 local clear,reason=physical_clear();if not clear then return false,reason end
 return true
end
-- All risk gates are read-only and conservative; ordinary native damage/AI stay active.
local function actor_condition(actor,now)
 local health,rad,psy,power=actor.health,actor.radiation,actor.psy_health,actor.power
 if not(finite(health) and finite(rad) and finite(psy) and finite(power)) then return false,"condition_unknown" end
 local prev=nav.condition
 if health<=.03 or rad>.20 or psy<.50 then return false,"actor_condition_unsafe" end
 if prev and (health<prev.health-.003 or rad>prev.rad+.015 or psy<prev.psy-.015) then return false,"damage_radiation_or_psy_declined" end
 if not prev then nav.condition_base={health=health,rad=rad,psy=psy};nav.condition={health=health,rad=rad,psy=psy} end
 local base=nav.condition_base;if health<base.health-.015 or rad>base.rad+.025 or psy<base.psy-.025 then return false,"cumulative_actor_condition_decline" end
 if not nav.condition_at or now-nav.condition_at>=150 then nav.condition_at=now;nav.condition={health=health,rad=rad,psy=psy} end
 if power<.10 then return false,"low_stamina_wait" end
 return true
end
local function anomaly_clear(point)
 if not amk_anoms or type(amk_anoms.get_nearest_anomaly_for_pos)~="function" or type(amk_anoms.is_anomaly)~="function" then return false,"anomaly_registry_unavailable" end
 local id,pos,radius,d=amk_anoms.get_nearest_anomaly_for_pos(v3(point))
 if not finite(d) then return false,"anomaly_distance_unknown" end
 if d<3.0 then return false,"registered_anomaly_margin_"..tostring(id).."_"..string.format("%.3f",d) end
 if type(db.zone_by_name)~="table" then return false,"zone_registry_unavailable" end
 -- Static/other online anomalies not in the active radius registry: conservative center margin.
 for _,z in pairs(db.zone_by_name) do if z and amk_anoms.is_anomaly(z:clsid()) then local p=z:position();if not valid_vec(p) then return false,"zone_position_unknown" end;if dist(point,p)<6 then return false,"online_anomaly_center_margin_"..z:id() end end end
 return true
end
local function risk(actor,point,now,force)
 local p=actor:position();if not valid_vec(p) then return false,"actor_position_unknown" end
 if (force or not nav.risk_at or now-nav.risk_at>=200) then
  nav.risk_at=now
  if type(db.creatures)~="table" or type(isAliveEntity)~="function" then return false,"creature_registry_unavailable" end
  for _,o in pairs(db.creatures) do
   if o and o:id()~=actor:id() and isAliveEntity(o) then local q=o:position();if not valid_vec(q) then return false,"creature_position_unknown" end
    if dist(p,q)<30 and (actor:relation(o)==game_object.enemy or o:relation(actor)==game_object.enemy) then return false,"hostile_within_30m_id_"..o:id() end
   end
  end
  local ok,why=anomaly_clear(p);if not ok then return false,why end
 end
 if point and force then
  -- A short next cell/path ray is checked at endpoint and midpoint; no reroute through danger.
  local mid={x=(p.x+point.x)*.5,y=(p.y+point.y)*.5,z=(p.z+point.z)*.5}
  local ok,why=anomaly_clear(mid);if not ok then return false,why end;ok,why=anomaly_clear(point);if not ok then return false,why end
 end
 return true
end
local function nearest_path(p,index,rows)
 local lo,hi=math.max(1,(index or 1)-12),math.min(#rows,(index or 1)+40)
 local best,d=lo,math.huge
 for i=lo,hi do local x=dist(p,route_pos(rows[i]));if x<d then best,d=i,x end end
 return best,d
end
local function choose_target(actor,rows,p,index)
 -- Validate ordinary native ray on AI graph from actual actor's current vertex to a short lookahead.
 local av=actor:level_vertex_id();if not level.valid_vertex_id(av) then av=level.vertex_id(p) end
 if not level.valid_vertex_id(av) or not level.is_accessible_vertex_id(av) then return nil,"no_accessible_actor_vertex" end
 local base=level.vertex_position(av);if not valid_vec(base) or dist(p,base)>2.0 then return nil,"actor_off_native_ai_map" end
 local min=math.max(1,index);local max=math.min(#rows,index+20)
 for i=max,min,-1 do
  local q=route_pos(rows[i]);local len=dist(base,q)
  if len>.35 and len<=5.2 and planar_dist(p,q)>.45 and level.is_accessible_vertex_id(rows[i][1]) then
   local dir=vector():set(q.x-base.x,q.y-base.y,q.z-base.z);local got=level.vertex_in_direction(av,dir,len)
   -- Engine farthest point can be last adjacent cell due quantization. Require <=0.8m to exact desired path point.
   if level.valid_vertex_id(got) and level.is_accessible_vertex_id(got) and dist(level.vertex_position(got),q)<=.8 then return {index=i,node=rows[i][1],pos=q,actual_ray_node=got,kind="route"} end
  end
 end
 return nil,"no_verified_native_short_path_ray"
end
local function geometry(actor,target)
 local p,cp,cd,cr=actor:position(),device().cam_pos,device().cam_dir,device().cam_right
 if not(valid_vec(p) and valid_vec(cp) and valid_vec(cd) and valid_vec(cr) and valid_vec(target.pos)) or dist(p,cp)>3 then return nil,"invalid_native_camera_or_actor_geometry" end
 local ax,az=target.pos.x-cp.x,target.pos.z-cp.z;local len=math.sqrt(ax*ax+az*az);local dnorm=math.sqrt(cd.x*cd.x+cd.z*cd.z);local rnorm=math.sqrt(cr.x*cr.x+cr.z*cr.z)
 if len<.1 or dnorm<.05 or rnorm<.05 then return nil,"camera_geometry_unusable" end
 local y=target.pos.y
 -- Route aim stays at live eye height above next ground cell. Final talk uses actual NPC center.
 if target.kind=="route" then y=y+math.max(.9,math.min(2.2,cp.y-p.y)) end
 local yaw=math.atan2((ax*cr.x+az*cr.z)/(len*rnorm),(ax*cd.x+az*cd.z)/(len*dnorm))
 local pitch=math.atan2(y-cp.y,len)-math.atan2(cd.y,dnorm)
 local ray=level.get_target_dist();local hit=level.get_target_obj();if not finite(ray) or ray<=0 then return nil,"native_target_ray_unknown" end
 return {p=copypos(p),cam=copypos(cp),yaw=yaw,pitch=pitch,distance=planar_dist(p,target.pos),ray=ray,hit=hit and hit:id() or -1,target=target},nil
end
local function decide(f,final)
 local ay,ap=math.abs(f.yaw),math.abs(f.pitch);local near=final and f.distance<2.1
 if ay>(near and .08 or .13) then return ((f.yaw>0)~=(nav.flip_yaw==true)) and "kRIGHT" or "kLEFT",math.min(180,math.max(ay<.25 and 15 or 35,ay*(ay<.25 and 90 or 115)))end
 if ap>(near and .06 or .16) then return ((f.pitch>0)~=(nav.flip_pitch==true)) and "kUP" or "kDOWN",math.min(120,math.max(ap<.25 and 15 or 35,ap*(ap<.25 and 95 or 120)))end
 if final and f.distance<.75 then return "kBACK",65 end
 if final and f.distance<=1.20 then return nil,"close_aligned_no_confirmed_prompt" end
 if not final and f.distance<=.45 then return nil,"next_path_cell_reached" end
 -- Ray checks are a conservative obstacle gate. A human-sized non-target close hit or unknown obstruction stops, never pushes through.
 if (not final and f.ray<1.6) or (final and f.hit~=f.target.id and f.ray<.9) then return nil,"close_native_obstruction" end
 if not final and f.hit~=-1 and f.ray<2.8 then return nil,"near_native_object_obstruction" end
 -- Long route pulse capped at 480ms; actual displacement feedback and risk checked while held.
 local ms=final and (f.distance>2.7 and 160 or 65) or math.min(480,math.max(80,(f.distance-.35)*120))
 return "kFWD",math.floor(ms)
end
local function pulse_start(f,name,ms,now)
 local dik=binding(name);if not dik then return false,"binding_unavailable_"..name end
 if name=="kFWD" or name=="kBACK" then local ok,why=risk(db.actor,f.target.pos,now,true);if not ok then return false,why end;nav.walk_pulses=nav.walk_pulses+1 else nav.turn_pulses=nav.turn_pulses+1 end
 nav.pulses=nav.pulses+1;nav.pre=f;nav.held={name=name,dik=dik,started=now,until_ms=now+ms,frame=device().frame,last_frame=device().frame,from=f.p,target=f.target};nav.last_name=name
 emit(string.format("CONTROL_PRESS phase=%s action=%s dik=%d duration_ms=%d route_index=%s target_node=%s target_pos=%s yaw=%.4f pitch=%.4f distance=%.3f ray=%.3f",nav.phase,name,dik,ms,tostring(nav.index),tostring(f.target.node),posstr(f.target.pos),f.yaw,f.pitch,f.distance,f.ray))
 local ok,err=pcall(level.press_action,dik);if not ok then release("press_error");return false,"native_press_failed_"..tostring(err) end
 local hok,herr=pcall(level.hold_action,dik);if not hok then release("hold_error");return false,"native_hold_failed_"..tostring(herr) end
 return true
end
local function pulse_advance(actor,now)
 local h=nav.held;if not h then return true end
 if binding(h.name)~=h.dik then return false,"binding_or_physical_input_changed" end
 local f,reason=geometry(actor,h.target)
 if not f then
  local p=actor:position()
  if h.name=="kFWD" and h.target.kind=="route" and valid_vec(p) and planar_dist(p,h.target.pos)<=.45 and dist(p,h.from)<=2.9 then if not release("target_cell_center_reached") then return false,"native_release_failed" end;nav.settle_until=now+95;nav.settle_frame=device().frame+3;return true end
  return false,reason
 end
 -- Never continue a pulse that displaced far more than a normal bounded walk.
 if dist(f.p,h.from)>2.9 then return false,"single_pulse_displacement_limit" end
 if (h.name=="kFWD" or h.name=="kBACK") and f.target.kind=="route" and f.ray<1.15 then return false,"obstruction_during_pulse" end
 if (h.name=="kFWD" or h.name=="kBACK") and f.target.kind=="final" and f.hit~=f.target.id and f.ray<.65 then return false,"obstruction_during_final_pulse" end
 if now>=h.until_ms and device().frame>h.frame or (h.name=="kFWD" and f.target.kind=="route" and f.distance<.6) then if not release("bounded_pulse") then return false,"native_release_failed" end;nav.settle_until=now+95;nav.settle_frame=device().frame+3;return true end
 if device().frame~=h.last_frame then h.last_frame=device().frame;local ok,err=pcall(level.hold_action,h.dik);if not ok then return false,"native_hold_failed_"..tostring(err) end end
 return true
end
local function feedback(actor,now)
 if not nav.settle_until then return true end
 if now<nav.settle_until or device().frame<nav.settle_frame then return nil end;nav.settle_until=nil
 local old=nav.pre;local name=nav.last_name;if not old then return false,"missing_pulse_feedback" end
 local f,why=geometry(actor,old.target)
 if not f then
  local p=actor:position()
  if name=="kFWD" and old.target.kind=="route" and valid_vec(p) and planar_dist(p,old.target.pos)<=.45 then f={p=copypos(p),distance=planar_dist(p,old.target.pos),yaw=old.yaw,pitch=old.pitch,ray=old.ray,hit=old.hit} else return false,why end
 end
 local moved=dist(old.p,f.p);local effect=0
 if name=="kLEFT" or name=="kRIGHT" then
  effect=math.abs(old.yaw)-math.abs(f.yaw);if effect<-.025 then if not nav.did_flip_yaw then nav.did_flip_yaw=true;nav.flip_yaw=not nav.flip_yaw;emit("CONTROL_YAW_FEEDBACK_REVERSE measured_worse") else nav.bad_turns=nav.bad_turns+1 end else nav.bad_turns=math.max(0,nav.bad_turns-1) end
 elseif name=="kUP" or name=="kDOWN" then
  effect=math.abs(old.pitch)-math.abs(f.pitch);if effect<-.025 then if not nav.did_flip_pitch then nav.did_flip_pitch=true;nav.flip_pitch=not nav.flip_pitch;emit("CONTROL_PITCH_FEEDBACK_REVERSE measured_worse") else nav.bad_turns=nav.bad_turns+1 end else nav.bad_turns=math.max(0,nav.bad_turns-1) end
 else
  nav.travel=nav.travel+moved;effect=old.distance-f.distance
  if moved<.05 or (name=="kFWD" and effect<-.15) then nav.stalls=nav.stalls+1 else nav.stalls=0 end
  if moved>3.5 then return false,"settled_walk_displacement_limit" end
 end
 if name=="kLEFT" or name=="kRIGHT" or name=="kUP" or name=="kDOWN" then
  if math.abs(effect)<.003 then nav.bad_turns=nav.bad_turns+1 end
  local a,b=old.yaw,f.yaw;if name=="kUP" or name=="kDOWN" then a,b=old.pitch,f.pitch end
  if a*b<0 and math.abs(a)<.3 and math.abs(b)>.055 then nav.small_oscillation=(nav.small_oscillation or 0)+1 else nav.small_oscillation=0 end
  if (nav.small_oscillation or 0)>=8 then return false,"native_turn_resolution_oscillation" end
 else nav.small_oscillation=0 end
 emit(string.format("CONTROL_FEEDBACK action=%s moved=%.4f distance=%.3f yaw=%.4f pitch=%.4f effect=%.4f ray=%.3f hit=%d travel=%.3f",name,moved,f.distance,f.yaw,f.pitch,effect,f.ray,f.hit,nav.travel))
 if nav.bad_turns>=5 or nav.stalls>=3 then return false,"native_pulses_stalled_or_diverged" end
 return true
end
local function doctor(actor)
 local se=server_object("doktor1");if not se or not se.id then return nil,nil,"original_doctor_absent" end
 if nav.doctor_id and se.id~=nav.doctor_id then return nil,nil,"doctor_identity_changed" end;nav.doctor_id=se.id
 local d=level.object_by_id(se.id)
 if d and d:id()~=se.id then return nil,nil,"doctor_identity_mismatch" end
 return se,d,nil
end
local function actual_doctor_talk(actor)
 local se=server_object("doktor1");return se and nav.doctor_id==se.id and actual_talk(actor,{id=se.id})
end
local function native_prompt(actor,d)
 if not d or not d:alive() or not d:is_talk_enabled() or d:is_talking() or not normal(actor) then return nil end
 local ap,np=actor:position(),d:position();local center=dist(ap,np);local hit=level.get_target_obj();local ray=level.get_target_dist()
 if center<=0 or center>1.35 or not hit or hit:id()~=d:id() or not finite(ray) or ray<=0 or ray>=1.6 then return nil end
 local m=ActorMenu.get_maingame();local prompt=m and m.UIStaticQuickHelp;local txt=prompt and prompt:IsShown() and prompt:GetText() or nil
 local translated=game.translate_string("character_use");if not txt or not translated then return nil end
 local function base(t)return (t:gsub("%s*%b()%s*$",""))end
 if txt~=translated and (base(translated)=="" or base(txt)~=base(translated)) then return nil end
 local dik=binding("kUSE");if not dik then return nil end
 return {id=d:id(),center=center,ray=ray,dik=dik,prompt=txt}
end
local function open_doctor(actor,now)
 if not actual_doctor_talk(actor) then return false end
 if not release("actual_doctor_native_talk_opened") then end_control("release_failed_on_talk",false);return false end
 nav.phase="talk";nav.qphase="settle";nav.qat=now+900;nav.qframe=device().frame+3;nav.qdeadline=now+60000
 emit("CONTROL_DOCTOR_TALK_OPEN actual_partner="..nav.doctor_id.." native_ui_widgets=true source="..(nav.used and "single_normal_use" or "unmarked_or_natural").." frame="..device().frame);return true
end
local function doctor_answers(actor,now)
 if actor:has_info("kordon_doctor_dialog_start") then nav.phase="reward";nav.reward_deadline=now+12000;emit("CONTROL_DOCTOR_FLAG_OBSERVED reviewed_numbers="..nav.reviewed.." actual_reward_verification_pending");return end
 if not actual_doctor_talk(actor) then if now<nav.qat+900 and nav.qphase=="settle" then return end;end_control("native_doctor_talk_closed_without_final_flag",false);return end
 if now>=nav.qdeadline or nav.step>10 then end_control("reviewed_dialogue_step_timeout_or_limit",false);return end
 if now<nav.qat or device().frame<nav.qframe then return end
 if nav.qphase=="settle" then
  local ok,err=pcall(function()get_console():execute("screenshot op22_early_"..TAG.."_DOCTOR_"..nav.step)end)
  if not ok then end_control("doctor_capture_failed_"..tostring(err),false);return end
  emit("DOCTOR_UI_CAPTURE step="..nav.step.." epoch="..os.time().." frame="..device().frame.." partner_id="..nav.doctor_id.." tag="..TAG)
  nav.qphase="review";nav.qat=now+900;nav.qframe=device().frame+3;return
 end
 local path=APP.."/op22_early_"..TAG.."_doctor_"..nav.step..".cmd";local f=io.open(path,"r");if not f then return end;local data=f:read("*a");f:close()
 local prefix=HEADER..":DOCTOR_STEP="..nav.step..":";if data:sub(1,#prefix)~=prefix then end_control("doctor_command_session_step_mismatch",false);return end
 local key,hash=data:sub(#prefix+1):match("^KEY=([1-9]):SHOT=([0-9a-f]+)%s*$");if not key or #hash~=64 then end_control("doctor_command_malformed",false);return end
 local dik=DIK_keys["DIK_"..key];if type(dik)~="number" or key_state(dik)~=false or not actual_doctor_talk(actor) then end_control("doctor_reviewed_normal_key_unavailable",false);return end
 local action=dik_to_bind(dik)
 -- Native CLevel::IR_OnKeyboardPress skips blocked_bings for kNOTBINDED, then UI accelerator works. Never index blocked_bings with this sentinel.
 if action~=key_bindings.kNOTBINDED and (not valid_action(action) or level.is_block_action(action)~=false) then end_control("doctor_number_binding_unavailable",false);return end
 if type(action)~="number" or type(key_bindings.kNOTBINDED)~="number" then end_control("doctor_key_binding_contract_unknown",false);return end
 local step=nav.step;nav.step=step+1;nav.reviewed=nav.reviewed+1;nav.qphase="settle";nav.qat=now+1000;nav.qframe=device().frame+3;nav.qdeadline=now+60000
 emit("DOCTOR_NUMBER_PRESS step="..step.." key="..key.." dik="..dik.." actual_reviewed_shot_sha256="..hash.." partner="..nav.doctor_id)
 local pok,perr=pcall(level.press_action,dik);local rok,rerr=pcall(level.release_action,dik);emit("DOCTOR_NUMBER_RELEASE step="..step.." press_ok="..tostring(pok).." release_ok="..tostring(rok));if not pok or not rok then end_control("doctor_number_dispatch_failed_"..tostring(perr or rerr),false) end
end
controller_tick=function(actor)
 if nav.phase=="done" then return end
 local now=time_global()
 if nav.phase=="seed" then
  if not seen.SEED_BASELINE or not captures.SEED_BASELINE then return end
  if not nav.seed_wait then nav.seed_wait=now+350;nav.seed_frame=device().frame+4;return end
  if now<nav.seed_wait or device().frame<nav.seed_frame then return end
  local ok,why=basic(actor);if not ok then end_control(why,false);return end
  if not normal(actor) then end_control("initial_hud_not_normal",false);return end
  local p=actor:position();local rows=routes.l01_escape;local i,d=nearest_path(p,nil,rows)
  if d>8 or i>40 or dist(p,route_pos(rows[1]))>14 then end_control("seed_outside_first_route_envelope",false);return end
  nav.phase="route";nav.index=i;nav.max_index=i;nav.start=now;nav.wall=os.time();nav.progress_at=now;nav.progress_index=i;nav.last_report=now
  emit("CONTROL_ROUTE_START index="..i.." exact_nodes="..#rows.." nearest_m="..d.." actor_pos="..posstr(p).." finite_pulses_only=true")
 end
 local ok,why=basic(actor);if not ok then end_control(why,false);return end
 if now-nav.start>520000 or os.time()-nav.wall>540 or nav.pulses>=2200 or nav.travel>1250 then end_control("finite_route_budget_reached",false);return end
 local cond,reason=actor_condition(actor,now)
 if not cond then
  if reason=="low_stamina_wait" and (nav.phase=="route" or nav.phase=="final") then if not release("stamina_recovery") then end_control("native_release_failed",false);return end;nav.settle_until=nil;nav.rest_since=nav.rest_since or now;if now-nav.rest_since>15000 then end_control("stamina_not_recovered",false)end;return end
  end_control(reason,false);return
 end
 if nav.rest_since then if actor.power<.25 then if now-nav.rest_since>15000 then end_control("stamina_not_recovered",false) end;return end;nav.rest_since=nil;emit("CONTROL_STAMINA_RECOVERED ordinary_wait")end
 if nav.phase=="reward" then
  if seen.DOCTOR_QUEST_REWARD and captures.DOCTOR_QUEST_REWARD and actor:object("snotvornoe_tele") then end_control("actual_doctor_reward_and_native_capture_proven; do_not_consume_potion",true);return end
  if now>=nav.reward_deadline then end_control("doctor_flag_without_full_reward_or_visual_capture",false)end;return
 end
 if nav.phase=="talk" then doctor_answers(actor,now);return end
 if nav.phase=="use_wait" then if open_doctor(actor,now) then return end;if now>=nav.use_deadline then end_control("single_normal_use_did_not_open_actual_doctor_talk",false) end;return end
 if not normal(actor) then if open_doctor(actor,now) then return end;end_control("unexpected_native_ui_or_talk_during_navigation",false);return end
 if actor:has_info("kordon_doctor_dialog_start") then end_control("doctor_flag_advanced_before_expected_talk_attribution",false);return end
 local hazard,hwhy=risk(actor,nil,now,false);if not hazard then end_control(hwhy,false);return end
 if nav.held then local ok,hwhy=pulse_advance(actor,now);if not ok then end_control(hwhy,false) end;return end
 local fb,fbwhy=feedback(actor,now);if fb==nil then return elseif not fb then end_control(fbwhy,false);return end
 local se,d,dwhy=doctor(actor);if not se then end_control(dwhy,false);return end
 local rows=routes.l01_escape;local p=actor:position()
 if nav.phase=="route" then
  local i,dd=nearest_path(p,nav.index,rows)
  if dd>8 or i<nav.max_index-12 or i>nav.max_index+12 then end_control("route_feedback_diverged",false);return end
  nav.index=i;nav.max_index=math.max(nav.max_index,i)
  if nav.max_index>nav.progress_index then nav.progress_index=nav.max_index;nav.progress_at=now end
  if now-nav.progress_at>22000 then end_control("no_route_progress_within_22s",false);return end
  if now-nav.last_report>=5000 then nav.last_report=now;emit(string.format("CONTROL_ROUTE_PROGRESS index=%d/%d nearest=%.3f pos=%s",i,#rows,dd,posstr(p)))end
  -- Only finish on actual live Doctor within source goal envelope, not arbitrary NPC or force online.
  local goal=route_pos(rows[#rows]);local docpos=se.position
  if not valid_vec(docpos) then end_control("native_doctor_server_position_unknown",false);return end
  if (i>=#rows-18 or dist(p,goal)<9) and d and dist(p,d:position())<10 and dist(d:position(),goal)<=20 then nav.phase="final";nav.final_origin=copypos(p);nav.final_at=now;emit("CONTROL_ROUTE_NEAR_DOCTOR actual_id="..se.id.." goal_dist="..dist(p,goal))
  elseif i>=#rows-2 then end_control("doctor_not_online_within_original_goal_envelope",false);return end
  if nav.phase=="route" then
   local target,twhy=choose_target(actor,rows,p,i);if not target then end_control(twhy,false);return end
   local f,fwhy=geometry(actor,target);if not f then end_control(fwhy,false);return end
   local name,ms=decide(f,false);if not name then end_control(ms,false);return end
   local ok,pwhy=pulse_start(f,name,ms,now);if not ok then end_control(pwhy,false) end;return
  end
 end
 if nav.phase=="final" then
  if not d or not d:alive() or not d:is_talk_enabled() or d:is_talking() or now-nav.final_at>45000 or dist(p,nav.final_origin)>15 then end_control("doctor_final_approach_not_eligible_or_budget",false);return end
  local e=native_prompt(actor,d)
  if e then
   if not nav.stable_at or nav.stable_id~=e.id or nav.stable_dik~=e.dik then nav.stable_at=now+400;nav.stable_frame=device().frame+3;nav.stable_id=e.id;nav.stable_dik=e.dik;emit(string.format("CONTROL_DOCTOR_USE_ELIGIBLE native_id=%d center=%.3f ray=%.3f prompt=%s",e.id,e.center,e.ray,e.prompt));return end
   if now<nav.stable_at or device().frame<nav.stable_frame then return end
   if nav.used then end_control("second_use_prevented",false);return end
   nav.used=true;nav.phase="use_wait";nav.use_deadline=now+12000;emit("CONTROL_DOCTOR_USE_PRESS_ONCE native_id="..e.id.." dik="..e.dik)
   local pok,perr=pcall(level.press_action,e.dik);local rok,rerr=pcall(level.release_action,e.dik);emit("CONTROL_DOCTOR_USE_RELEASE_ONCE press_ok="..tostring(pok).." release_ok="..tostring(rok));if not pok or not rok then end_control("native_doctor_use_failed_"..tostring(perr or rerr),false)end;return
  end
  nav.stable_at=nil;nav.stable_id=nil
  local nc=d:center();if not valid_vec(nc) then end_control("doctor_native_center_unavailable",false);return end
  local target={kind="final",id=d:id(),pos=copypos(nc)};local f,fwhy=geometry(actor,target);if not f then end_control(fwhy,false);return end
  local name,ms=decide(f,true)
  if not name then if ms=="close_aligned_no_confirmed_prompt" then nav.prompt_since=nav.prompt_since or now;if now-nav.prompt_since>5000 then end_control(ms,false)end;return else end_control(ms,false);return end end
  nav.prompt_since=nil;local ok,pwhy=pulse_start(f,name,ms,now);if not ok then end_control(pwhy,false)end
 end
end
