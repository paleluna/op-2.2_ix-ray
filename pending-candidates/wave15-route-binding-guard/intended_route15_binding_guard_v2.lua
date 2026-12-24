-- Test-only controller injected into isolated passive early-route probe when explicitly opted in.
-- Only ordinary bound native key press/hold/release; never actor/AI/camera position writes.
local nav={stage="corpse",phase="seed",counter=1,pulses=0,walk_pulses=0,turn_pulses=0,index=nil,held=nil,travel=0,stalls=0,bad_turns=0,reviewed=0,step=1}
local restore_legacy_menu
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
-- Native any_binded_key_for_action_pressed_c checks gamepad ONLY. Read actual keyboard slots as well.
local exact_route_primary={kFWD="DIK_W",kBACK="DIK_S",kL_STRAFE="DIK_A",kR_STRAFE="DIK_D",kLEFT="DIK_LEFT",kRIGHT="DIK_RIGHT",kUP="DIK_UP",kDOWN="DIK_DOWN",kJUMP="DIK_SPACE"}
local function action_keys(name,required)
 local a=key_bindings[name]
 if not valid_action(a) then return not required,nil,"invalid_action_"..name end
 if any_binded_key_for_action_pressed_c(a)~=false then return false,nil,"physical_gamepad_pressed_"..name end
 local available={};local expected=exact_route_primary[name] and DIK_keys[exact_route_primary[name]] or nil
 for i=0,1 do
  local k=bind_to_dik(a,i)
  if type(k)~="number" or k<0 or k~=math.floor(k) then return false,nil,"invalid_native_key_readback_"..name.."_slot"..i end
  if k>0 then
   local physical=key_state(k);local mapped=dik_to_bind(k)
   -- Key held even if reverse lookup differs: never interfere with a human key.
   if physical~=false then return false,nil,"physical_keyboard_pressed_or_unknown_"..name.."_slot"..i.."_dik"..k end
   if mapped==a then available[#available+1]=k end
   if i==0 and expected and (k~=expected or mapped~=a) then return false,nil,"route_keyboard_mode_or_binding_mismatch_"..name.."_dik"..k.."_mapped"..tostring(mapped).."_expected"..tostring(expected) end
  elseif i==0 and expected then return false,nil,"route_keyboard_primary_unbound_"..name end
 end
 if required and #available==0 then return false,nil,"no_verified_native_keyboard_binding_"..name end
 return true,available,nil
end
local function binding(name)
 local ok,keys,why=action_keys(name,true);local a=key_bindings[name]
 if not ok then emit("CONTROL_BIND_REJECT action="..name.." cause="..tostring(why));return nil end
 if level.is_block_action(a)~=false then emit("CONTROL_BIND_REJECT action="..name.." cause=native_action_blocked");return nil end
 return keys[1]
end
local function physical_clear()
 for _,name in ipairs(nav_actions) do local ok,_,why=action_keys(name,exact_route_primary[name]~=nil);if not ok then return false,why end end
 for _,name in ipairs({"kSPRINT_TOGGLE","kINVENTORY","kPDA","kQUIT","kQUICK_SAVE","kQUICK_LOAD","kWPN_FIRE","kWPN_ZOOM","kWPN_RELOAD","kUSE_MEDKIT","kUSE_BANDAGE","kCONSOLE","kWPN_1","kWPN_2","kWPN_3","kWPN_4","kWPN_5","kWPN_6"}) do local ok,_,why=action_keys(name,false);if not ok then return false,why end end
 for _,name in ipairs({"DIK_MOUSE_1","DIK_MOUSE_2","DIK_MOUSE_3"}) do local dik=DIK_keys[name];if type(dik)~="number" or key_state(dik)~=false then return false,"physical_mouse_or_unknown_"..name end end
 return true
end
local function release(reason)
 local h=nav.held;if not h then return true end;nav.held=nil
 local ok,err=pcall(level.release_action,h.dik);emit("CONTROL_RELEASE action="..h.name.." dik="..h.dik.." reason="..reason.." ok="..tostring(ok).." detail="..tostring(err));return ok
end
local function end_control(why,ok)
 if nav.phase=="done" then return end
 local release_ok=release("control_terminal");if restore_legacy_menu then pcall(restore_legacy_menu)end;nav.phase="done"
 emit((ok and release_ok and "CONTROL_PASS" or "CONTROL_PARTIAL").." reason="..why.." route_index="..tostring(nav.index).." pulses="..nav.pulses.." walk_pulses="..nav.walk_pulses.." turn_pulses="..nav.turn_pulses.." distance_m="..string.format("%.3f",nav.travel).." reviewed_numbers="..nav.reviewed.." native_use_once="..tostring(nav.used==true))
end
controller_stop=function(reason)if nav.phase~="done" then end_control(reason or "actor_teardown",false)end end
local function basic(actor)
 if not actor or not db.actor or actor:id()~=db.actor:id() or actor:id()~=0 or not actor:alive() or not level.present() or level.name()~="l01_escape" then return false,"not_exact_alive_cordon_actor" end
 if not guard() or not gate() or not seen.SEED_BASELINE or not route_valid.l01_escape then return false,"not_exact_isolated_seed_or_route" end
 if not actor:has_info("zvezdochet_talk_start") or actor:has_info("arhara_shaxter_start") or (not actor:has_info("kordon_doctor_dialog_start") and story_object(91)~=nil) then return false,"unexpected_quest_scope" end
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
local bridge_pat="^esc_bridge_soldier[1-6]$"
local function friendly_bridge_exception(actor,o)
 local commander=story_object(32);local live=commander and level.object_by_id(commander.id);local name=o:name();local storage=db.storage and db.storage[o:id()];local active=storage and storage.active_section
 return nav.bridge_reviewed==true and (nav.stage=="bridge" or (nav.stage=="doctor" and actor:has_info("esc_bridge_pass_on"))) and not actor:has_info("esc_bridge_pass_fire") and commander and live and live:alive() and (name:match(bridge_pat) or o:id()==commander.id) and type(active)=="string" and active:match("^%w+@esc_bridge_post")~=nil and not active:match("fire$")
end
local function risk(actor,point,now,force)
 local p=actor:position();if not valid_vec(p) then return false,"actor_position_unknown" end
 if (force or not nav.risk_at or now-nav.risk_at>=200) then
  nav.risk_at=now
  if type(db.creatures)~="table" or type(isAliveEntity)~="function" then return false,"creature_registry_unavailable" end
  for _,o in pairs(db.creatures) do
   if o and o:id()~=actor:id() and isAliveEntity(o) then local q=o:position();if not valid_vec(q) then return false,"creature_position_unknown" end
    if dist(p,q)<30 and (actor:relation(o)==game_object.enemy or o:relation(actor)==game_object.enemy) and not friendly_bridge_exception(actor,o) then local n=o:name();local st=db.storage and db.storage[o:id()];local a=st and st.active_section;local en=o:best_enemy();local sees=o:see(actor);emit("INTENDED_RISK_NATIVE id="..o:id().." name="..tostring(n).." active="..tostring(a).." stage="..nav.stage.." sees_actor="..tostring(sees).." targets_actor="..tostring(en and en:id()==0 or false));if type(n)=="string" and n:match("^rat_%a+%d+$") and a=="mob_home" and sees==false and (not en or en:id()~=actor:id()) and actor:enemy_see_actor()==false then return false,"roaming_rat_wait_id_"..o:id() end;return false,"hostile_within_30m_id_"..o:id() end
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
 if h.name~="kFWD" and h.name~="kBACK" and dist(f.p,h.from)>.30 then return false,"unexpected_actor_motion_during_turn" end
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
 if name~="kFWD" and name~="kBACK" and moved>.30 then return false,"unexpected_actor_motion_during_turn_feedback" end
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
-- Intended OP storyline: original farm cache, real one-vodka checkpoint, Doctor, normal potion UI.
-- Review commands are bound native inputs only, and are one-use exact screenshot gated.
local function begin_segment(name,actor,now)
 local rows=routes[name];if not rows or not verify_route(name) then end_control("native_segment_not_verified_"..name,false);return end
 local p=actor:position();local i,d=nearest_path(p,nil,rows)
 if d>8 or i>40 or dist(p,route_pos(rows[1]))>14 then end_control("outside_segment_start_"..name,false);return end
 routes.l01_escape=rows;route_valid.l01_escape=true;nav.stage=name;nav.phase="route";nav.index=i;nav.max_index=i;nav.progress_index=i;nav.progress_at=now;nav.last_report=now;nav.final_at=nil;nav.final_origin=nil;nav.used=false;nav.stable_at=nil;nav.prompt_since=nil;nav.target_id=nil
 emit("INTENDED_SEGMENT_START stage="..name.." nodes="..#rows.." index="..i.." position="..posstr(p))
end
local function active_item(actor)
 local o=actor:active_item();return o and o:section() or "none",o
end
local function inv_count(actor,section)
 local n=0;actor:iterate_inventory(function(dummy,item)if item:section()==section then n=n+1 end;return false end,actor);return n
end
local function equipment(actor)
 local active=active_item(actor);local pm=actor:object("wpn_pm");local mag=pm and pm:get_ammo_in_magazine_and_chamber() or -1;return "active="..active.." pm_rounds="..mag.." knife="..inv_count(actor,"wpn_knife").." vodka="..inv_count(actor,"vodka").." medkit="..inv_count(actor,"medkit")
end
local function target_for(actor)
 if nav.stage=="corpse" then return server_object("esc_stalker_0000")
 elseif nav.stage=="farm" then return server_object("esc_box_arhara")
 elseif nav.stage=="bridge" then return story_object(32)
 elseif nav.stage=="doctor" then return server_object("doktor1")
 elseif nav.stage=="stash" then return server_object("l01_escape_inventory_box_0003") end
end
local function tap(name)
 local dik=binding(name);if not dik then return false,"bound_action_unavailable_"..name end
 local a,e=pcall(level.press_action,dik);local b,f=pcall(level.release_action,dik);emit("INTENDED_NORMAL_INPUT action="..name.." dik="..dik.." press_ok="..tostring(a).." release_ok="..tostring(b));return a and b,tostring(e or f)
end
local function tap_raw(dik,label)
 if type(dik)~="number" or key_state(dik)~=false then return false,"ordinary_key_busy" end
 local action=dik_to_bind(dik);if type(action)~="number" then return false,"unknown_key_binding" end
 if action~=key_bindings.kNOTBINDED and (not valid_action(action) or level.is_block_action(action)~=false) then return false,"ordinary_key_blocked" end
 local a,e=pcall(level.press_action,dik);local b,f=pcall(level.release_action,dik);emit("INTENDED_NORMAL_UI_INPUT action="..label.." dik="..dik.." press_ok="..tostring(a).." release_ok="..tostring(b));return a and b,tostring(e or f)
end
local function review_start(label,now)
 if not release("review_stage_"..label) then end_control("release_failed_before_review",false);return end
 nav.phase="review";nav.label=label;nav.qphase="settle";nav.qat=now+1000;nav.qframe=device().frame+4;nav.qdeadline=now+90000
end
local function review_command(now)
 if now>nav.qdeadline then return nil,"review_timeout_"..nav.label end
 if now<nav.qat or device().frame<nav.qframe then return nil,nil end
 if nav.qphase=="settle" then
  local ok,err=pcall(function()get_console():execute("screenshot op22_early_"..TAG.."_INTENDED_"..nav.counter)end)
  if not ok then return nil,"capture_failed_"..tostring(err) end
  emit("INTENDED_UI_CAPTURE step="..nav.counter.." label="..nav.label.." epoch="..os.time().." frame="..device().frame.." tag="..TAG)
  nav.qphase="wait";nav.qat=now+800;nav.qframe=device().frame+3;return nil,nil
 end
 local path=APP.."/op22_early_"..TAG.."_intended_"..nav.counter..".cmd";local f=io.open(path,"r");if not f then return nil,nil end;local data=f:read("*a");f:close()
 local prefix=HEADER..":INTENDED_STEP="..nav.counter..":LABEL="..nav.label..":";if data:sub(1,#prefix)~=prefix then return nil,"review_wrong_session_stage" end
 local cmd,h=data:sub(#prefix+1):match("^ACTION=([A-Z0-9_,]+):SHOT=([a-f0-9]+)%s*$");if not cmd or #h~=64 then return nil,"review_malformed" end
 emit("INTENDED_REVIEWED_COMMAND step="..nav.counter.." label="..nav.label.." action="..cmd.." actual_reviewed_shot_sha256="..h);nav.counter=nav.counter+1;return cmd,nil
end
local function actual_partner(actor)
 local se=target_for(actor);return se and nav.target_id==se.id and actual_talk(actor,{id=se.id})
end
local function normal_talk_prompt(actor,d)
 if not d or not d:alive() or not d:is_talk_enabled() or d:is_talking() or not normal(actor) then return nil end
 local center=dist(actor:position(),d:position());local hit=level.get_target_obj();local ray=level.get_target_dist();if center<=0 or center>1.35 or not hit or hit:id()~=d:id() or not finite(ray) or ray<=0 or ray>=1.6 then return nil end
 local m=ActorMenu.get_maingame();local prompt=m and m.UIStaticQuickHelp;local txt=prompt and prompt:IsShown() and prompt:GetText() or nil;local translated=game.translate_string("character_use");if not txt or not translated then return nil end
 local function base(t)return (t:gsub("%s*%b()%s*$",""))end
 if txt~=translated and (base(translated)=="" or base(txt)~=base(translated)) then return nil end
 return true
end
local function exact_corpse_loot(parent)
 for id,section in pairs({[6036]="wpn_izh43_obrez",[39197]="ammo_410_dart",[39198]="device_pda_npc"}) do local o=server_object(id);if not o or o.parent_id~=parent or o:section_name()~=section then return false end end;return true
end
local function actor_exact_item(actor,section,id)
 local o=actor:object(section);local se=server_object(id);return o and o:id()==id and se and se.parent_id==actor:id() and se:section_name()==section and o
end
local function corpse_prompt(actor,d)
 if not d or d:id()~=6032 or d:alive() or not normal(actor) or not exact_corpse_loot(6032) then return false end
 local center=dist(actor:position(),d:position());local hit=level.get_target_obj();local ray=level.get_target_dist();if center>1.8 or not hit or hit:id()~=6032 or not finite(ray) or ray<=0 or ray>1.6 then return false end
 local m=ActorMenu.get_maingame();local prompt=m and m.UIStaticQuickHelp;local txt=prompt and prompt:IsShown() and prompt:GetText() or nil;if not txt then return false end
 local function base(t)return (t:gsub("%s*%b()%s*$",""))end
 for _,key in ipairs({"dead_character_use","dead_character_use_or_drag"}) do local t=game.translate_string(key);if t and (txt==t or (base(t)~="" and base(txt)==base(t))) then return true end end;return false
end
local function exact_crate(actor)
 local se=server_object("esc_box_arhara");local d=se and level.object_by_id(se.id);if not se or not d or d:id()~=nav.crate_id or d:section()~="physic_destroyable_object" then return nil end
 local hit=level.get_target_obj();local ray=level.get_target_dist();if not hit or hit:id()~=d:id() or not finite(ray) or ray<=0 or ray>2.5 or dist(actor:position(),d:position())>2.5 then return nil end;return d
end
local function farm_loot_target(actor,allow_dying_box)
 local b=server_object("esc_box_arhara");if not allow_dying_box and b and level.object_by_id(b.id) then return nil end
 local p=actor:position();local candidates={};local origin=route_pos(routes.farm[#routes.farm]);alife():iterate_alife_objects(function(o)
  if o and o:section_name()=="vodka" and o.parent_id==65535 and o.position and dist(o.position,origin)<5.0 and dist(o.position,p)<7.0 and level.object_by_id(o.id) then candidates[#candidates+1]=o.id end
 end);if #candidates~=1 then return nil end;return level.object_by_id(candidates[1])
end
local function continue_loot(actor,now)
 if inv_count(actor,"vodka")~=1 then return false end
 if not nav.crate_action then end_control("vodka_found_without_reviewed_crate_action",false);return true end
 local b=server_object("esc_box_arhara");if b and level.object_by_id(b.id) then end_control("vodka_while_original_crate_still_present",false);return true end
 emit("INTENDED_FARM_LOOT actual_vodka=1 medkit="..inv_count(actor,"medkit").." exact_original_crate_id="..nav.crate_id.." reviewed_actions=true");snapshot("FARM_VODKA_PICKED","native inventory exact, original cache no longer client",normal);nav.phase="farm_verify";nav.reward_deadline=now+12000;return true
end
local function rect(w)local r=Frect();w:GetAbsoluteRect(r);return r end
local function root_rect(w)local r=w and rect(w);return r and math.abs(r.x1)<.1 and math.abs(r.y1)<.1 and math.abs(r.x2-1024)<.1 and math.abs(r.y2-768)<.1 end
local function inv_menu()
 -- Actual report84 OP legacy CUIInventoryWnd: actor_menu.xml absent, no CoP selected-ID export.
 local top=level.main_input_receiver();if ActorMenu.get_actor_menu() or not top or not top:IsAlive() or not top:IsShown() or not root_rect(top) then return nil end
 if not nav.legacy_name or top:WindowName()~=nav.legacy_name then return nil end;return top
end
local function establish_legacy_inventory()
 local top=level.main_input_receiver();if ActorMenu.get_actor_menu() or not top or not top:IsAlive() or not top:IsShown() or not root_rect(top) or nav.legacy_name then return false end
 nav.legacy_oldname=top:WindowName();nav.legacy_name="op22_intended_"..TAG.."_potion";top:SetWindowName(nav.legacy_name)
 emit("INTENDED_NATIVE_LEGACY_INVENTORY actual_top=true rect=0,0,1024,768 selected_id_export_unavailable=true property_rect_export_unavailable=true");return true
end
restore_legacy_menu=function()
 local top=inv_menu();if top then top:SetWindowName(nav.legacy_oldname or "");emit("INTENDED_LEGACY_MARKER_RESTORED")end;nav.legacy_name=nil;nav.legacy_oldname=nil
end
-- Health is observed from the actual native actor, not inferred from the sealed save or modified.
local function heal_item_id(actor)
 local n,id=0,nil;actor:iterate_inventory(function(dummy,item)if item:section()=="medkit" then n=n+1;id=item:id()end;return false end,actor)
 if n~=1 or (nav.heal_id and nav.heal_id~=id) then return nil end
 local se=server_object(id);if not se or se.parent_id~=actor:id() or se:section_name()~="medkit" then return nil end;return id
end
local function heal_outcome(actor)
 local hp=actor.health;if not finite(hp) or not nav.heal_before or not nav.heal_requested or not nav.heal_id then return false,"missing_actual_heal_baseline" end
 local count=inv_count(actor,"medkit");local se=server_object(nav.heal_id)
 if count~=0 or se~=nil then return false,"actual_medkit_id_not_yet_consumed" end
 local delta=hp-nav.heal_before;if hp<.22 or delta<.20 then return false,"actual_health_improvement_not_yet_proven" end
 return true,delta
end
local function heal_start(actor,now)
 local hp=actor.health;if not finite(hp) or hp<=.01 then end_control("native_actor_unfit_for_safe_heal",false);return true end
 emit(string.format("INTENDED_HEAL_BASELINE actual_native_health=%.6f original_medkit_count=%d",hp,inv_count(actor,"medkit")))
 if hp>=.25 then emit("INTENDED_HEAL_SKIPPED native_health_not_critical no_medkit_consumed");return false end
 local id=heal_item_id(actor);if not id then end_control("low_native_health_no_unique_genuine_zvez_medkit",false);return true end
 local safe,why=risk(actor,nil,now,true);if not safe then end_control("healing_seed_unsafe_"..why,false);return true end
 nav.stage="heal";nav.heal_id=id;nav.heal_initial=hp;nav.heal_requested=false;nav.heal_deadline=now+180000;emit("INTENDED_HEAL_UNIQUE id="..id.." native_section=medkit actual_actor_parent=true count=1");review_start("HEAL_INVENTORY",now);return true
end
local function cursor_click(x,y,dik,label)
 if not x or not y or x<0 or x>1023 or y<0 or y>767 then return false,"legacy_coordinate_invalid" end
 SetCursorPosition(vector2():set(x,y));local p=GetCursorPosition();if not p or math.abs(p.x-x)>.1 or math.abs(p.y-y)>.1 then return false,"legacy_cursor_readback_failed" end
 return tap_raw(dik,label)
end
local function shotgun(actor)return actor_exact_item(actor,"wpn_izh43_obrez",6036)end
local function shotgun_slot(actor)if op22_compat.slots.PISTOL~=2 then return nil end;local o=actor:item_in_slot(op22_compat.slots.PISTOL);return o and o:id()==6036 and shotgun(actor)end
local function shotgun_active(actor)local o=actor:active_item();return o and o:id()==6036 and shotgun(actor)end
local function native_loadout(actor)
 local o=shotgun(actor);local s=actor:item_in_slot(op22_compat.slots.PISTOL);return "shotgun_id="..tostring(o and o:id()).." shotgun_physical_pistol_slot2="..tostring(s and s:id()).." shotgun_rounds="..tostring(o and o:get_ammo_in_magazine_and_chamber()).." ammo_packages="..inv_count(actor,"ammo_410_dart")
end
local function ready_farm(actor,now)
 if not shotgun(actor) then end_control("real_corpse_shotgun_not_owned",false);return end
 if not shotgun_slot(actor) then review_start("SHOTGUN_INVENTORY",now);return end
 if not shotgun_active(actor) then review_start("SHOTGUN_EQUIP",now);return end
 local o=shotgun(actor);if o:get_ammo_in_magazine_and_chamber()<=0 then review_start("SHOTGUN_RELOAD",now);return end
 emit("INTENDED_CORPSE_NATIVE_LOADOUT "..native_loadout(actor));snapshot("CORPSE_LOOT_EQUIPPED","actual native real corpse items and loaded normal firearm",normal);nav.phase="corpse_loadout_capture";nav.wait_until=now+12000
end
local function unique_potion(actor)
 local n,id=0,nil;actor:iterate_inventory(function(dummy,item)if item:section()=="snotvornoe_tele" then n=n+1;id=item:id()end;return false end,actor)
 if n~=1 or (nav.potion_id and nav.potion_id~=id) then return nil end;return id
end
local function potion_consumed(actor)
 if not nav.potion_id then
  local f=io.open(FILE,"r");if f then for l in f:lines() do local id=l:match("^INTENDED_POTION_USE_NATIVE_INPUT expected_id=(%d+) ");if id then nav.potion_id=tonumber(id);nav.consumed_requested=true end end;f:close()end
 end
 if not nav.consumed_requested or not nav.potion_id or not actor:has_info("peshera_go") or inv_count(actor,"snotvornoe_tele")~=0 or server_object(nav.potion_id)~=nil or actor:has_info("biznes_remove_special_item") then return false end
 if not nav.potion_consumption_logged then nav.potion_consumption_logged=true;emit("INTENDED_POTION_NATIVE_CONSUMED expected_id="..nav.potion_id.." absent_server=true absent_inventory=true peshera_go=true original_transfer_flag_closed=true")end;return true
end
local function stash_ready()
 local b=server_object("l01_escape_inventory_box_0003");return b and level.object_by_id(b.id)~=nil
end
local function do_potion_review(actor,now)
 if not actor:has_info("kordon_doctor_dialog_start") or not actor:object("snotvornoe_tele") or actor:has_info("peshera_go") or not stash_ready() then end_control("potion_preconditions_missing",false);return end
 nav.potion_id=unique_potion(actor);if not nav.potion_id then end_control("potion_not_unique_real_inventory",false);return end
 emit("INTENDED_POTION_UNIQUE id="..nav.potion_id.." section=snotvornoe_tele unique_count=1");nav.stage="potion";review_start("POTION_INVENTORY",now)
end
local function process_review(actor,cmd,now)
 local label=nav.label
 if label=="CORPSE_LOOT" then
  if cmd:match("^TAKEALL,%d+,%d+$")==nil or not inv_menu() or not exact_corpse_loot(6032) or not nav.used then end_control("native_corpse_takeall_preconditions_lost",false);return end
  local x,y=cmd:match("^TAKEALL,(%d+),(%d+)$");local ok,why=cursor_click(tonumber(x),tonumber(y),DIK_keys.MOUSE_1,"CORPSE_VISUAL_TAKEALL");if not ok then end_control(why,false);return end
  nav.corpse_take_sent=true;nav.phase="corpse_take_wait";nav.wait_until=now+12000;emit("INTENDED_CORPSE_TAKEALL_NATIVE_CLICK exact_original_ids=6036,39197,39198 reviewed=true");return
 end
 if label=="CORPSE_CLOSE" then
  if cmd~="CLOSE" or not inv_menu() or not nav.corpse_take_verified then end_control("corpse_actual_close_preconditions",false);return end
  restore_legacy_menu();local ok,why=tap("kQUIT");if not ok then end_control(why,false);return end;nav.phase="corpse_close_wait";nav.wait_until=now+5000;return
 end
 if label=="SHOTGUN_INVENTORY" then
  if cmd~="INVENTORY" or not normal(actor) or not shotgun(actor) or shotgun_slot(actor) then end_control("native_inventory_preconditions",false);return end
  local ok,why=tap("kINVENTORY");if not ok then end_control(why,false);return end;nav.phase="shotgun_inventory_wait";nav.wait_until=now+1800;return
 end
 if label=="SHOTGUN_UI" or label=="SHOTGUN_CONTEXT" then
  if not inv_menu() or not shotgun(actor) or shotgun_slot(actor) then end_control("real_shotgun_not_unique_or_UI_missing",false);return end
  local verb,x,y=cmd:match("^([A-Z]+),(%d+),(%d+)$");x=tonumber(x);y=tonumber(y)
  if label=="SHOTGUN_UI" and verb=="SELECT" then local ok,why=cursor_click(x,y,DIK_keys.MOUSE_2,"SHOTGUN_VISUAL_SELECT");if not ok then end_control(why,false);return end;review_start("SHOTGUN_CONTEXT",now);return end
  if label=="SHOTGUN_CONTEXT" and verb=="SLOT" then local ok,why=cursor_click(x,y,DIK_keys.MOUSE_1,"SHOTGUN_VISUAL_SLOT");if not ok then end_control(why,false);return end;nav.phase="shotgun_slot_wait";nav.wait_until=now+7000;return end
  end_control("native_shotgun_slot_review_rejected",false);return
 end
 if label=="SHOTGUN_CLOSE" then
  if cmd~="CLOSE" or not inv_menu() or not shotgun_slot(actor) then end_control("real_shotgun_slot_not_verified",false);return end
  restore_legacy_menu();local ok,why=tap("kINVENTORY");if not ok then end_control(why,false);return end;nav.phase="corpse_close_wait";nav.wait_until=now+5000;return
 end
 if label=="SHOTGUN_EQUIP" then
  if cmd~="EQUIP" or not normal(actor) or not shotgun_slot(actor) or shotgun_active(actor) or nav.shotgun_equip_sent then end_control("native_physical_slot2_equip_preconditions",false);return end
  nav.shotgun_equip_sent=true;local ok,why=tap("kWPN_2");if not ok then end_control(why,false);return end;nav.phase="shotgun_equip_wait";nav.wait_until=now+10000;return
 end
 if label=="SHOTGUN_RELOAD" then
  if cmd~="RELOAD" or not normal(actor) or not shotgun_active(actor) or inv_count(actor,"ammo_410_dart")<1 or nav.shotgun_reload_sent then end_control("native_shotgun_reload_preconditions",false);return end
  nav.shotgun_reload_sent=true;local ok,why=tap("kWPN_RELOAD");if not ok then end_control(why,false);return end;nav.phase="shotgun_reload_wait";nav.wait_until=now+15000;return
 end
 if label=="BRIDGE_APPROACH" then
  if cmd~="CONTINUE" or not normal(actor) or inv_count(actor,"vodka")~=1 or actor:has_info("esc_bridge_pass_fire") or actor:has_info("esc_bridge_pass_on") then end_control("bridge_review_rejected",false);return end
  nav.bridge_reviewed=true;nav.risk_at=nil;local ok,why=risk(actor,nil,now,true);if not ok then nav.bridge_reviewed=false;end_control("reviewed_bridge_unsafe_"..why,false);return end
  nav.phase="route";nav.progress_at=now;emit("INTENDED_BRIDGE_REVIEW accepted_native_guard_combat_ignore_scope_only");return
 end
 if label=="FARM_CRATE" then
  if not normal(actor) or not exact_crate(actor) then end_control("farm_actual_crate_target_lost",false);return end
  local active,it=active_item(actor);local pm=actor:object("wpn_pm")
  if cmd=="EQUIP_PM" and pm and pm:get_ammo_in_magazine_and_chamber()>0 then local ok,why=tap("kWPN_2");if not ok then end_control(why,false);return end;nav.phase="farm_wait";nav.wait_until=now+1500;return end
  if cmd=="EQUIP_KNIFE" and actor:object("wpn_knife") then local ok,why=tap("kWPN_1");if not ok then end_control(why,false);return end;nav.phase="farm_wait";nav.wait_until=now+1500;return end
  if cmd=="RELOAD" and shotgun_active(actor) and inv_count(actor,"ammo_410_dart")>0 and (nav.crate_reload or 0)<2 then nav.crate_reload=(nav.crate_reload or 0)+1;local ok,why=tap("kWPN_RELOAD");if not ok then end_control(why,false);return end;nav.phase="farm_wait";nav.wait_until=now+5000;return end
  if cmd~="CRATE" or not it or not (active=="wpn_knife" or ((active=="wpn_pm" or (active=="wpn_izh43_obrez" and it:id()==6036)) and it:get_ammo_in_magazine_and_chamber()>0)) then end_control("no_legitimate_reviewed_crate_tool",false);return end
  if (nav.crate_actions or 0)>=4 then end_control("crate_interaction_limit",false);return end
  local ok,why=risk(actor,nil,now,true);if not ok then end_control(why,false);return end
  nav.crate_action=true;nav.crate_actions=(nav.crate_actions or 0)+1;local ok,reason=tap("kWPN_FIRE");if not ok then end_control(reason,false);return end;nav.phase="farm_wait";nav.wait_until=now+1500;return
 end
 if label=="FARM_PICKUP" then
  local t=farm_loot_target(actor);local hit=level.get_target_obj();local ray=level.get_target_dist()
  if cmd~="PICKUP" or not normal(actor) or not t or t:id()~=nav.pickup_id or not hit or hit:id()~=t:id() or not finite(ray) or ray>1.6 then end_control("farm_pickup_target_not_exact",false);return end
  local ok,why=tap("kUSE");if not ok then end_control(why,false);return end;nav.phase="farm_pickup_wait";nav.wait_until=now+5000;return
 end
 if label=="BRIDGE_TALK" or label=="DOCTOR_TALK" then
  local num=cmd:match("^KEY([1-9])$");if not num or not actual_partner(actor) then end_control("reviewed_dialogue_partner_or_number_mismatch",false);return end
  local ok,why=tap_raw(DIK_keys["DIK_"..num],label.."_"..num);if not ok then end_control(why,false);return end
  nav.reviewed=nav.reviewed+1;nav.phase="talk_wait";nav.wait_until=now+1200;return
 end
 if label=="HEAL_INVENTORY" then
  if cmd~="INVENTORY" or not normal(actor) or not heal_item_id(actor) or not finite(actor.health) then end_control("native_healing_inventory_not_ready",false);return end
  if actor.health>=.25 then emit("INTENDED_HEAL_SKIPPED native_natural_recovery_before_inventory medkit_retained");begin_segment("farm",actor,now);return end
  local ok,why=tap("kINVENTORY");if not ok then end_control(why,false);return end;nav.phase="heal_inventory_wait";nav.wait_until=now+1800;return
 end
 if label=="HEAL_UI" or label=="HEAL_CONTEXT" then
  local menu=inv_menu();if not menu or not heal_item_id(actor) or not finite(actor.health) then end_control("native_legacy_heal_unique_medkit_lost",false);return end
  if actor.health>=.25 then nav.heal_natural=true;emit("INTENDED_HEAL_NATURAL_RECOVERY_NO_MEDKIT_USE");review_start("HEAL_CLOSE",now);return end
  local verb,x,y=cmd:match("^([A-Z]+),(%d+),(%d+)$");x=tonumber(x);y=tonumber(y);if not verb or not x or not y or x<0 or x>1023 or y<0 or y>767 then end_control("legacy_heal_ui_coordinate_invalid",false);return end
  SetCursorPosition(vector2():set(x,y));local p=GetCursorPosition();if not p or math.abs(p.x-x)>.1 or math.abs(p.y-y)>.1 then end_control("native_heal_cursor_readback_failed",false);return end
  if label=="HEAL_UI" and verb=="SELECT" and not nav.heal_context then
   local ok,why=tap_raw(DIK_keys.MOUSE_2,"HEAL_VISUAL_SELECT");if not ok then end_control(why,false);return end
   nav.heal_context=true;emit("INTENDED_HEAL_VISUAL_SELECT expected_id="..nav.heal_id.." native_selected_id_unavailable=true unique_real_section=true point="..x..","..y);review_start("HEAL_CONTEXT",now);return
  end
  if label=="HEAL_CONTEXT" and verb=="USE" and nav.heal_context and not nav.heal_requested then
   -- Ordinary selected native medkit item only, after independently reviewed actual context Use row.
   local expected=nav.heal_id;nav.heal_before=actor.health;restore_legacy_menu();local ok,why=tap_raw(DIK_keys.MOUSE_1,"HEAL_VISUAL_USE");if not ok then end_control(why,false);return end
   nav.heal_requested=true;nav.phase="heal_verify";nav.wait_until=now+30000;emit(string.format("INTENDED_HEAL_USE_NATIVE_INPUT expected_id=%d native_selected_id_unavailable=true unique_real_section=true health_before=%.6f point=%d,%d",expected,nav.heal_before,x,y));return
  end
  end_control("legacy_healing_command_not_allowed",false);return
 end
 if label=="HEAL_CLOSE" then
  if cmd~="CLOSE" or not inv_menu() or not (nav.heal_verified or nav.heal_natural) then end_control("legacy_heal_close_not_verified",false);return end
  restore_legacy_menu();local ok,why=tap("kINVENTORY");if not ok then end_control(why,false);return end;nav.phase="heal_hud_wait";nav.wait_until=now+15000;return
 end
 if label=="POTION_INVENTORY" then
  if cmd~="INVENTORY" or not normal(actor) then end_control("potion_inventory_not_ready",false);return end
  local ok,why=tap("kINVENTORY");if not ok then end_control(why,false);return end;nav.phase="inventory_wait";nav.wait_until=now+1800;return
 end
 if label=="POTION_UI" or label=="POTION_CONTEXT" then
  local menu=inv_menu();if not menu or not unique_potion(actor) or not stash_ready() then end_control("actual_legacy_inventory_or_unique_potion_lost",false);return end
  local verb,x,y=cmd:match("^([A-Z]+),(%d+),(%d+)$");x=tonumber(x);y=tonumber(y)
  if not verb or not x or not y or x<0 or x>1023 or y<0 or y>767 then end_control("legacy_ui_review_coordinate_invalid",false);return end
  SetCursorPosition(vector2():set(x,y));local p=GetCursorPosition();if not p or math.abs(p.x-x)>.1 or math.abs(p.y-y)>.1 then end_control("native_legacy_cursor_readback_failed",false);return end
  if label=="POTION_UI" and verb=="SELECT" and not nav.context_opened then
   -- Ordinary reviewed right-click on visually identified unique potion; never claim absent native selected-ID getter.
   local ok,why=tap_raw(DIK_keys.MOUSE_2,"POTION_VISUAL_SELECT");if not ok then end_control(why,false);return end
   nav.context_opened=true;emit("INTENDED_POTION_VISUAL_SELECT expected_id="..nav.potion_id.." native_selected_id_unavailable=true unique_real_section=true point="..x..","..y);review_start("POTION_CONTEXT",now);return
  end
  if label=="POTION_CONTEXT" and verb=="USE" and nav.context_opened then
   -- Second actual screenshot must visibly show original potion context Use; exact ID remains unique.
   local id=nav.potion_id;restore_legacy_menu();local ok,why=tap_raw(DIK_keys.MOUSE_1,"POTION_VISUAL_USE");if not ok then end_control(why,false);return end
   nav.consumed_requested=true;nav.phase="transition";nav.transition_until=now+90000;emit("INTENDED_POTION_USE_NATIVE_INPUT expected_id="..id.." native_selected_id_unavailable=true unique_real_section=true point="..x..","..y);return
  end
  end_control("legacy_potion_ui_command_not_allowed",false);return
 end
 end_control("unexpected_review_stage",false)
end
local function heal_tick(actor,now)
 local ok,why=basic(actor);if not ok then end_control(why,false);return end
 local hp,rad,psy=actor.health,actor.radiation,actor.psy_health
 if not(finite(hp) and finite(rad) and finite(psy)) or hp<=.01 or rad>.20 or psy<.50 or now>nav.heal_deadline then end_control("actual_heal_safety_or_deadline",false);return end
 local safe,why=risk(actor,nil,now,false);if not safe then end_control("actual_heal_hazard_"..why,false);return end
 if nav.phase=="review" then local cmd,why=review_command(now);if why then end_control(why,false);return end;if cmd then process_review(actor,cmd,now)end;return end
 if nav.phase=="heal_inventory_wait" then
  if now>=nav.wait_until then if not establish_legacy_inventory() then end_control("actual_legacy_heal_inventory_not_open",false)else review_start("HEAL_UI",now)end end;return
 end
 if nav.phase=="heal_verify" then
  local ok,delta=heal_outcome(actor);if not ok then if now>=nav.wait_until then end_control(delta,false)end;return end
  nav.heal_verified=true;emit(string.format("INTENDED_HEAL_NATIVE_CONSUMED expected_id=%d absent_server=true absent_inventory=true actual_health_before=%.6f actual_health_after=%.6f delta=%.6f",nav.heal_id,nav.heal_before,hp,delta))
  if normal(actor) then nav.phase="heal_hud_wait";nav.wait_until=now+15000;return end
  if establish_legacy_inventory() then review_start("HEAL_CLOSE",now);return end
  end_control("healing_actual_effect_verified_but_unexpected_native_ui",false);return
 end
 if nav.phase=="heal_hud_wait" then
  if normal(actor) then
   if nav.heal_natural then
    if not heal_item_id(actor) or hp<.25 then end_control("natural_recovery_not_stable_or_medkit_identity_lost",false);return end
    emit("INTENDED_HEAL_SKIPPED natural_recovery_actual_medkit_retained");begin_segment("farm",actor,now);return
   end
   local proven,delta=heal_outcome(actor);if not proven then end_control("actual_health_or_medkit_proof_lost_after_ui_"..tostring(delta),false);return end
   snapshot("SEED_HEALED",string.format("actual_medkit_id=%d consumed=true health_before=%.6f health_after=%.6f",nav.heal_id,nav.heal_before,hp),normal);nav.phase="heal_capture_wait";nav.wait_until=now+15000;return
  end
  if now>=nav.wait_until then end_control("actual_heal_hud_not_restored",false)end;return
 end
 if nav.phase=="heal_capture_wait" then
  if seen.SEED_HEALED and captures.SEED_HEALED and normal(actor) then
   local ok,delta=heal_outcome(actor);if not ok then end_control(tostring(delta),false);return end
   -- Establish new real post-consumption actor baseline only; no health/power setter.
   nav.condition=nil;nav.condition_base=nil;nav.condition_at=nil;nav.risk_at=nil;begin_segment("farm",actor,now);return
  end
  if now>=nav.wait_until then end_control("actual_heal_capture_not_proven",false)end;return
 end
 end_control("invalid_healing_phase",false)
end
-- Teardown during actual potion level transition is expected; never fake successful entry.
controller_stop=function(reason)
 if nav.phase=="transition" and nav.consumed_requested then release("native_level_transition");emit("INTENDED_EXPECTED_LEVEL_TEARDOWN "..tostring(reason));return end
 if nav.phase~="done" then end_control(reason or "actor_teardown",false)end
end
controller_tick=function(actor)
 if nav.phase=="done" then return end
 local now=time_global()
 if actor and level.present() and level.name()=="peshera" then
  if not potion_consumed(actor) then nav.cave_verify_until=nav.cave_verify_until or now+20000;if now>nav.cave_verify_until then end_control("native_cave_entry_potion_consumption_unproven",false)end;return end
  if seen.CAVE_ENTRY and captures.CAVE_ENTRY and normal(actor) then
   if not nav.cave_ready then nav.cave_ready=true;emit("INTENDED_CAVE_NATIVE_CHECKPOINT_READY save_allowed="..tostring(u3_utils.can_save()).." save_prohibited="..tostring(actor:has_info("save_prohibited")).." teleport_started="..tostring(actor:has_info("teleport_started")));end
   if u3_utils.can_save() and not actor:has_info("save_prohibited") and not actor:has_info("teleport_started") then
    local clear,why=risk(actor,nil,now,true);if not clear then end_control(why,false);return end
    if not nav.save_requested then nav.save_requested=true;local ok,why=tap("kQUICK_SAVE");if not ok then end_control(why,false);return end;nav.save_wait=now+5000;emit("INTENDED_NATIVE_QUICKSAVE_REQUESTED actual_cave_checkpoint_only");return end
    if now>=nav.save_wait then end_control("actual_cave_entry_and_normal_quicksave_requested_verify_file_externally",true)end
   end
  end;return
 end
 if nav.phase=="transition" then potion_consumed(actor);if nav.transition_until and now>nav.transition_until then end_control("normal_potion_did_not_reach_cave",false)end;return end
 if nav.phase=="seed" then
  if not seen.SEED_BASELINE or not captures.SEED_BASELINE then return end
  if not nav.seed_wait then local p=actor:position();if not valid_vec(p) or dist(p,{x=79.173,y=-.082,z=462.606})>.60 then end_control("healthy_seed_actor_moved_before_controller",false);return end;nav.seed_origin=copypos(p);nav.seed_wait=now+350;nav.seed_frame=device().frame+4;return end
  if not valid_vec(actor:position()) or dist(actor:position(),nav.seed_origin)>.30 then end_control("unattributed_actor_motion_before_first_control",false);return end
  if now<nav.seed_wait or device().frame<nav.seed_frame then return end
  local ok,why=basic(actor);if not ok or not normal(actor) then end_control(why or "native_hud_unready",false);return end
  if inv_count(actor,"vodka")~=0 or actor:has_info("esc_bridge_pass_on") or actor:has_info("esc_bridge_pass_fire") then end_control("exact_unpaid_farm_seed_required",false);return end
  nav.start=now;nav.wall=os.time();emit("INTENDED_SEED_EQUIPMENT "..equipment(actor));if not finite(actor.health) or actor.health<.25 or inv_count(actor,"medkit")~=0 or not exact_corpse_loot(6032) then end_control("genuine_healed_seed_or_exact_original_corpse_missing",false);return end;emit("INTENDED_HEALTHY_SEED_RELOAD health="..actor.health.." original_corpse_id=6032 children=6036,39197,39198 medkit_absent=true");begin_segment("corpse",actor,now)
 end
 if nav.stage=="heal" then heal_tick(actor,now);return end
 local ok,why=basic(actor);if not ok then end_control(why,false);return end
 if now-nav.start>850000 or os.time()-nav.wall>900 or nav.pulses>=3100 or nav.travel>1450 then end_control("intended_route_finite_budget",false);return end
 if actor:has_info("esc_bridge_pass_fire") then end_control("native_bridge_hostile_flag",false);return end
 local condition,reason=actor_condition(actor,now);if not condition then
  if reason=="low_stamina_wait" and (nav.phase=="route" or nav.phase=="final" or nav.phase=="loot_aim") then release("stamina_recovery");nav.settle_until=nil;nav.rest_since=nav.rest_since or now;if now-nav.rest_since>15000 then end_control("stamina_not_recovered",false)end;return end
  end_control(reason,false);return
 end
 if nav.rest_since then if actor.power<.25 then return end;nav.rest_since=nil;emit("INTENDED_STAMINA_RECOVERED")end
 if nav.phase=="review" then local cmd,why=review_command(now);if why then end_control(why,false);return end;if cmd then process_review(actor,cmd,now)end;return end
 if nav.phase=="corpse_open_wait" then
  if now<nav.wait_until then return end;local d=level.object_by_id(6032);if not d or d:alive() or dist(actor:position(),d:position())>2.5 or not exact_corpse_loot(6032) or not establish_legacy_inventory() then end_control("ordinary_corpse_window_not_proven",false);return end
  emit("INTENDED_CORPSE_NATIVE_LOOT_OPEN corpse_id=6032 original_children=6036,39197,39198 actual_top=true reviewed_required=true");review_start("CORPSE_LOOT",now);return
 end
 if nav.phase=="corpse_take_wait" then
  if nav.corpse_take_sent and actor_exact_item(actor,"wpn_izh43_obrez",6036) and actor_exact_item(actor,"ammo_410_dart",39197) then local pda=server_object(39198);if pda and pda.parent_id~=actor:id() then end_control("native_takeall_pda_not_actor_owned",false);return end;nav.corpse_take_verified=true;emit("INTENDED_CORPSE_ACTUAL_TRANSFER original_children_actor_parent=6036,39197 weapon_native_client=true ammo_native_client=true original_PDA_ID39198_status="..(pda and "actor_owned" or "absent_after_normal_takeall"));review_start("CORPSE_CLOSE",now);return end
  if now>=nav.wait_until then end_control("actual_corpse_transfer_no_exact_parent_outcome",false)end;return
 end
 if nav.phase=="corpse_close_wait" then if normal(actor) then ready_farm(actor,now)elseif now>=nav.wait_until then end_control("native_corpse_or_inventory_ui_did_not_close",false)end;return end
 if nav.phase=="shotgun_inventory_wait" then if now>=nav.wait_until then if not establish_legacy_inventory() then end_control("ordinary_shotgun_inventory_not_open",false)else review_start("SHOTGUN_UI",now)end end;return end
 if nav.phase=="shotgun_slot_wait" then if shotgun_slot(actor) then emit("INTENDED_SHOTGUN_NATIVE_SLOT "..native_loadout(actor));review_start("SHOTGUN_CLOSE",now)elseif now>=nav.wait_until then end_control("real_slot_assignment_not_observed",false)end;return end
 if nav.phase=="shotgun_equip_wait" then if shotgun_active(actor) and normal(actor) then ready_farm(actor,now)elseif now>=nav.wait_until then end_control("real_active_shotgun_not_observed",false)end;return end
 if nav.phase=="shotgun_reload_wait" then local o=shotgun_active(actor);if o and o:get_ammo_in_magazine_and_chamber()>0 and normal(actor) then if not nav.reload_settle then nav.reload_settle=now+2500;return end;if now>=nav.reload_settle then ready_farm(actor,now)end elseif now>=nav.wait_until then end_control("real_shotgun_reload_no_native_rounds",false)end;return end
 if nav.phase=="corpse_loadout_capture" then if seen.CORPSE_LOOT_EQUIPPED and captures.CORPSE_LOOT_EQUIPPED and normal(actor) then begin_segment("farm",actor,now)elseif now>=nav.wait_until then end_control("real_corpse_capture_missing",false)end;return end
 if nav.phase=="farm_wait" then
  if now<nav.wait_until then return end;if not normal(actor) then end_control("farm_unexpected_ui",false);return end
  local b=server_object("esc_box_arhara");if b and level.object_by_id(b.id) then
   -- Native eDeath creates obligatory drop before CPHDestroyable releases crate after sound/particles. Do not retry action into broken geometry.
   local drop=nav.crate_action and farm_loot_target(actor,true);if drop then emit("INTENDED_FARM_NATIVE_DROP_WAIT id="..drop:id().." original_crate_client_still_present=true");nav.phase="loot_aim";nav.loot_deadline=now+15000
   elseif not exact_crate(actor) then if nav.crate_action then nav.phase="loot_aim";nav.loot_deadline=now+15000 else end_control("actual_crate_aim_lost",false)end
   else emit("INTENDED_FARM_EQUIPMENT "..equipment(actor));review_start("FARM_CRATE",now)end
  else nav.phase="loot_aim";nav.loot_deadline=now+15000 end;return
 end
 if nav.phase=="farm_pickup_wait" then if continue_loot(actor,now) then return end;if now>=nav.wait_until then end_control("native_pickup_no_inventory_delta",false)end;return end
 if nav.phase=="farm_verify" then if seen.FARM_VODKA_PICKED and captures.FARM_VODKA_PICKED then begin_segment("bridge",actor,now)elseif now>nav.reward_deadline then end_control("farm_native_capture_missing",false)end;return end
 if nav.phase=="inventory_wait" then if now>=nav.wait_until then if not establish_legacy_inventory() then end_control("normal_legacy_inventory_did_not_open",false)else review_start("POTION_UI",now)end end;return end
 if nav.phase=="use_wait" or nav.phase=="talk_wait" then
  if nav.stage=="bridge" and actor:has_info("esc_bridge_pass_on") then
   if inv_count(actor,"vodka")~=0 or nav.reviewed==0 then end_control("unattributed_bridge_pass_or_wrong_payment",false);return end
   emit("INTENDED_BRIDGE_PASS actual_flag=true vodka_delta=-1 reviewed_numbers="..nav.reviewed);snapshot("BRIDGE_PASS_PAID","one vodka consumed and pass flag true",function(a)return a:has_info("esc_bridge_pass_on") and inv_count(a,"vodka")==0 end);nav.phase="bridge_wait_hud";nav.wait_until=now+20000;return
  elseif nav.stage=="doctor" and actor:has_info("kordon_doctor_dialog_start") then nav.phase="doctor_reward";nav.wait_until=now+20000;return end
  if now>=nav.wait_until then if actual_partner(actor) then review_start(nav.stage=="bridge" and "BRIDGE_TALK" or "DOCTOR_TALK",now)else end_control("native_talk_closed_without_expected_flag",false)end end;return
 end
 if nav.phase=="bridge_wait_hud" then if normal(actor) and seen.BRIDGE_PASS_PAID and captures.BRIDGE_PASS_PAID then begin_segment("doctor",actor,now)elseif now>=nav.wait_until then end_control("bridge_pass_hud_or_capture_missing",false)end;return end
 if nav.phase=="doctor_reward" then if normal(actor) and seen.DOCTOR_QUEST_REWARD and captures.DOCTOR_QUEST_REWARD and actor:object("snotvornoe_tele") then
   emit("INTENDED_DOCTOR_NATIVE_REWARD verified_original_flags_items_cave_objects");if stash_ready() then do_potion_review(actor,now)else begin_segment("stash",actor,now)end
  elseif now>=nav.wait_until then end_control("doctor_reward_or_hud_incomplete",false)end;return end
 if not normal(actor) then
  if (nav.stage=="bridge" or nav.stage=="doctor") and actual_partner(actor) then if nav.held then release("native_talk_opened")end;review_start(nav.stage=="bridge" and "BRIDGE_TALK" or "DOCTOR_TALK",now);return end
  end_control("unexpected_native_ui_during_navigation",false);return
 end
 local hazard,hwhy=risk(actor,nil,now,nav.rat_wait_at~=nil);if not hazard then
  if hwhy:match("^roaming_rat_wait_id_") then release("actual_roaming_rat_clearance_wait");nav.settle_until=nil;nav.rat_wait_at=nav.rat_wait_at or now;nav.progress_at=now;if now-nav.rat_wait_at>25000 then end_control("roaming_rat_still_within_30m_after_bounded_wait",false)end;return end
  if nav.stage=="bridge" and not nav.bridge_reviewed and hwhy:match("^hostile_within_30m_id_") and inv_count(actor,"vodka")==1 then review_start("BRIDGE_APPROACH",now);return end
  end_control(hwhy,false);return
 end
 if nav.rat_wait_at then emit("INTENDED_TRAVEL_NATIVE_RAT_MARGIN_CLEARED after_ms="..(now-nav.rat_wait_at));nav.rat_wait_at=nil;nav.progress_at=now end
 if nav.held then local ok,hwhy=pulse_advance(actor,now);if not ok then end_control(hwhy,false) end;return end
 local fb,fbwhy=feedback(actor,now);if fb==nil then return elseif not fb then end_control(fbwhy,false);return end
 local p=actor:position();local rows=routes.l01_escape
 if nav.phase=="loot_aim" then
  if continue_loot(actor,now) then return end;local d=farm_loot_target(actor);if not d then if now>=nav.loot_deadline then end_control("exact_original_vodka_drop_missing_or_ambiguous",false)end;return end
  local hit=level.get_target_obj();local ray=level.get_target_dist();if hit and hit:id()==d:id() and finite(ray) and ray>0 and ray<1.6 then nav.pickup_id=d:id();review_start("FARM_PICKUP",now);return end
  local center=d:center();if not valid_vec(center) then end_control("native_loot_center_unknown",false);return end
  local f,why=geometry(actor,{kind="final",id=d:id(),pos=copypos(center)});if not f then end_control(why,false);return end;local name,ms=decide(f,true);if not name then end_control(ms,false);return end;local ok,why=pulse_start(f,name,ms,now);if not ok then end_control(why,false)end;return
 end
 local se=target_for(actor);local d=se and level.object_by_id(se.id);if not se then end_control("original_stage_target_absent_"..nav.stage,false);return end
 if nav.target_id and nav.target_id~=se.id then end_control("stage_target_identity_changed",false);return end;nav.target_id=se.id
 if nav.phase=="route" then
  local i,dd=nearest_path(p,nav.index,rows);if dd>8 or i<nav.max_index-12 or i>nav.max_index+12 then end_control("route_feedback_diverged",false);return end;nav.index=i;nav.max_index=math.max(nav.max_index,i)
  if nav.max_index>nav.progress_index then nav.progress_index=nav.max_index;nav.progress_at=now end;if now-nav.progress_at>22000 then end_control("no_route_progress_within_22s",false);return end
  if now-nav.last_report>=5000 then nav.last_report=now;emit(string.format("INTENDED_PROGRESS stage=%s index=%d/%d nearest=%.3f pos=%s",nav.stage,i,#rows,dd,posstr(p)))end
  local goal=route_pos(rows[#rows]);if nav.stage=="stash" and stash_ready() and dist(p,goal)<12 then do_potion_review(actor,now);return end
  if (i>=#rows-18 or dist(p,goal)<9) and d and dist(p,d:position())<10 and dist(d:position(),goal)<=20 then nav.phase="final";nav.final_origin=copypos(p);nav.final_at=now;emit("INTENDED_STAGE_TARGET_NEAR stage="..nav.stage.." id="..se.id)
  elseif i>=#rows-2 then end_control("stage_target_not_online_near_original_goal",false);return end
  if nav.phase=="route" then local target,why=choose_target(actor,rows,p,i);if not target then end_control(why,false);return end;local f,why=geometry(actor,target);if not f then end_control(why,false);return end;local name,ms=decide(f,false);if not name then end_control(ms,false);return end;local ok,why=pulse_start(f,name,ms,now);if not ok then if nav.stage=="bridge" and not nav.bridge_reviewed and why:match("^hostile_within_30m_id_") and inv_count(actor,"vodka")==1 then review_start("BRIDGE_APPROACH",now)else end_control(why,false)end end;return end
 end
 if nav.phase=="final" then
  if not d or now-nav.final_at>45000 or dist(p,nav.final_origin)>15 then end_control("stage_final_approach_limit",false);return end
  if nav.stage=="corpse" then
   if d:id()~=6032 or d:alive() then end_control("exact_original_dead_corpse_not_native",false);return end
   if corpse_prompt(actor,d) then if not nav.stable_at then nav.stable_at=now+350;return end;if now<nav.stable_at then return end
    if nav.used then end_control("second_corpse_use_prevented",false);return end;nav.used=true;emit("INTENDED_NATIVE_USE stage=corpse actual_id=6032 exact_dead=true original_prompt=true");local ok,why=tap("kUSE");if not ok then end_control(why,false);return end;nav.phase="corpse_open_wait";nav.wait_until=now+2000;return end
  elseif nav.stage=="farm" then
   nav.crate_id=se.id;if exact_crate(actor) then if not nav.stable_at then nav.stable_at=now+400;return end;if now<nav.stable_at then return end;emit("INTENDED_FARM_CRATE_EXACT id="..se.id.." "..equipment(actor));review_start("FARM_CRATE",now);return end
  elseif nav.stage=="bridge" or nav.stage=="doctor" then
   if not d:alive() or d:is_talking() then end_control("native_npc_not_eligible",false);return end
   if normal_talk_prompt(actor,d) then
    if not nav.stable_at then nav.stable_at=now+400;nav.stable_frame=device().frame+3;return end;if now<nav.stable_at or device().frame<nav.stable_frame then return end
    if nav.used then end_control("second_native_use_prevented",false);return end;nav.used=true;emit("INTENDED_NATIVE_USE stage="..nav.stage.." actual_id="..d:id());local ok,why=tap("kUSE");if not ok then end_control(why,false);return end;nav.phase="use_wait";nav.wait_until=now+2000;return
   end
  elseif nav.stage=="stash" and stash_ready() then do_potion_review(actor,now);return end
  nav.stable_at=nil;local center=d:center();if not valid_vec(center) then end_control("stage_native_center_unknown",false);return end
  local f,why=geometry(actor,{kind="final",id=d:id(),pos=copypos(center)});if not f then end_control(why,false);return end;local name,ms=decide(f,true);if not name then if ms=="close_aligned_no_confirmed_prompt" then nav.prompt_since=nav.prompt_since or now;if now-nav.prompt_since>5000 then end_control(ms,false)end;return else end_control(ms,false);return end end
  nav.prompt_since=nil;local ok,why=pulse_start(f,name,ms,now);if not ok then end_control(why,false)end
 end
end
