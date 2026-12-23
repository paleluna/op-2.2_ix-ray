-- Test-only, strictly stationary; condition, inventory and flags are read-only.
-- Only possible native inputs: one known [ medkit and one known F5 normal quicksave.
local nav={phase="seed"}
local function finite(n)return type(n)=="number" and n==n and math.abs(n)<100000000 end
local function valid_vec(v)return v and finite(v.x) and finite(v.y) and finite(v.z)end
local function terminal(why,ok)
 if nav.phase=="done" then return end;nav.phase="done"
 emit((ok and "CONTROL_PASS" or "CONTROL_PARTIAL").." reason="..why.." walk_pulses=0 turn_pulses=0 distance_m=0.000 medkit_dispatches="..tostring(nav.medkit_sent and 1 or 0).." quicksave_dispatches="..tostring(nav.save_sent and 1 or 0))
end
controller_stop=function(reason)terminal(reason or "actor_teardown",false)end
local function action_valid(x)return type(x)=="number" and type(key_bindings.kNOTBINDED)=="number" and x>=0 and x<key_bindings.kNOTBINDED-1 and x==math.floor(x)end
local function binding(name,expected)
 local a=key_bindings[name];if not action_valid(a) or level.is_block_action(a)~=false or any_binded_key_for_action_pressed_c(a)~=false then return nil end
 for slot=0,1 do local dik=bind_to_dik(a,slot);if dik==expected and type(dik)=="number" and dik>0 and dik_to_bind(dik)==a and key_state(dik)==false then return dik end end
end
local function input_clear()
 for _,name in ipairs({"kLEFT","kRIGHT","kUP","kDOWN","kFWD","kBACK","kL_STRAFE","kR_STRAFE","kUSE","kJUMP","kACCEL","kCROUCH","kSPRINT_TOGGLE","kINVENTORY","kPDA","kQUIT","kQUICK_SAVE","kQUICK_LOAD","kWPN_FIRE","kWPN_ZOOM","kUSE_MEDKIT","kUSE_BANDAGE"}) do
  local a=key_bindings[name];if (name=="kUSE_MEDKIT" or name=="kQUICK_SAVE") and not action_valid(a) or action_valid(a) and any_binded_key_for_action_pressed_c(a)~=false then return false,"physical_input_or_unknown_"..name end
 end
 for _,name in ipairs({"DIK_MOUSE_1","DIK_MOUSE_2","DIK_MOUSE_3"}) do local dik=DIK_keys[name];if type(dik)~="number" or key_state(dik)~=false then return false,"physical_mouse_or_unknown_"..name end end
 return true
end
local function tap(name,expected)
 local dik=binding(name,expected);if not dik then return false,"ordinary_binding_unavailable_"..name end
 local a,e=pcall(level.press_action,dik);local b,f=pcall(level.release_action,dik);emit("INTENDED_NORMAL_INPUT action="..name.." dik="..dik.." press_ok="..tostring(a).." release_ok="..tostring(b));return a and b,tostring(e or f)
end
local function basic(actor)
 if not actor or not db.actor or actor:id()~=db.actor:id() or actor:id()~=0 or not actor:alive() or not level.present() or level.name()~="l01_escape" then return false,"not_exact_alive_cordon_actor" end
 if not guard() or not gate() or not seen.SEED_BASELINE or not route_valid.l01_escape then return false,"not_exact_isolated_seed_or_route" end
 if not actor:has_info("zvezdochet_talk_start") or not actor:has_info("x_first_run") or not actor:has_info("global_dialogs") or actor:has_info("helping_fox") or actor:has_info("kordon_doctor_dialog_start") or actor:has_info("peshera_go") or actor:has_info("arhara_shaxter_start") or story_object(91)~=nil then return false,"unexpected_quest_scope" end
 if not app_ready() or device().precache_frame~=0 or device():is_paused() or game.has_active_tutorial() then return false,"native_input_unready" end
 return input_clear()
end
local function medkit_state(actor)
 local count,nt,id,native_id=0,0,nil,nil
 actor:iterate_inventory(function(dummy,item)
  if item:section()=="medkit" then count=count+1;id=item:id()end
  if type(clsid.obj_medkit)=="number" and item:clsid()==clsid.obj_medkit then nt=nt+1;native_id=item:id()end
  return false
 end,actor)
 local se=server_object(39451);return count,nt,id,native_id,se
end
local function anomaly_clear(p)
 if not amk_anoms or type(amk_anoms.get_nearest_anomaly_for_pos)~="function" or type(amk_anoms.is_anomaly)~="function" then return false,"anomaly_registry_unavailable" end
 local id,pos,radius,d=amk_anoms.get_nearest_anomaly_for_pos(p);if not finite(d) then return false,"anomaly_distance_unknown" end
 if d<3 then return false,"registered_anomaly_margin_"..tostring(id) end
 if type(db.zone_by_name)~="table" then return false,"zone_registry_unavailable" end
 for _,z in pairs(db.zone_by_name) do if z and amk_anoms.is_anomaly(z:clsid()) then local q=z:position();if not valid_vec(q) or dist(p,q)<6 then return false,"online_anomaly_center_margin" end end end
 return true
end
local function safe(actor,now)
 local hp,rad,psy,p=actor.health,actor.radiation,actor.psy_health,actor:position()
 if not(finite(hp) and finite(rad) and finite(psy) and valid_vec(p)) or hp<=.01 or rad>.20 or psy<.50 then return false,"stationary_actor_condition_unsafe" end
 if not nav.origin then nav.origin={x=p.x,y=p.y,z=p.z} end
 if dist(p,nav.origin)>1.0 then return false,"stationary_actor_displacement_limit" end
 if nav.last_hp and hp<nav.last_hp-.0015 then return false,"actual_health_decline_during_stationary_heal" end
 if nav.rad and rad>nav.rad+.015 then return false,"actual_radiation_increase" end
 if nav.psy and psy<nav.psy-.015 then return false,"actual_psy_decline" end
 nav.last_hp=math.max(nav.last_hp or hp,hp);nav.rad=math.min(nav.rad or rad,rad);nav.psy=math.max(nav.psy or psy,psy)
 if actor:enemy_see_actor()~=false then return false,"native_enemy_visibility_during_stationary_heal" end
 if not nav.risk_at or now-nav.risk_at>=150 then
  nav.risk_at=now;local ok,why=anomaly_clear(p);if not ok then return false,why end
  if type(db.creatures)~="table" or type(isAliveEntity)~="function" then return false,"stationary_creature_registry_unknown" end
  local tolerated=0;local nearest=math.huge
  for _,o in pairs(db.creatures) do if o and o:id()~=0 and isAliveEntity(o) then
   local q=o:position();if not valid_vec(q) then return false,"stationary_creature_position_unknown" end
   if actor:relation(o)==game_object.enemy or o:relation(actor)==game_object.enemy then
    local d=dist(p,q);nearest=math.min(nearest,d)
    if d<30 then
     local st=db.storage and db.storage[o:id()];local active=st and st.active_section;local name=o:name();local en=o:best_enemy();local sees=o:see(actor)
     if sees~=false or (en and en:id()==0) then return false,"actual_hostile_vision_or_target_actor_"..o:id() end
     -- After one real key, distance alone cannot end bounded native effect observation. Before input preserve original conservative rat guard.
     if not nav.medkit_sent and not(d>=25 and type(name)=="string" and name:match("^rat_%a+%d+$") and active=="mob_home") then return false,"before_medkit_imminent_or_unknown_hostile_"..o:id() end
     tolerated=tolerated+1
    end
   end
  end end
  if not nav.risk_logged or now-nav.risk_logged>=1000 then nav.risk_logged=now;emit(string.format("INTENDED_STATIONARY_SAFETY actual_hp=%.6f enemy_visibility=false nearest_hostile=%.3f tolerated_no_vision_or_target=%d medkit_sent=%s proximity_only_no_stop_after_input=true no_movement_input=true",hp,nearest,tolerated,tostring(nav.medkit_sent==true)))end
 end
 return true
end
local function observe(actor,now)
 local n,k,id,nid,se=medkit_state(actor);local hp=actor.health;local delta=hp-nav.before
 if not nav.observed_at or now-nav.observed_at>=1000 then nav.observed_at=now;emit(string.format("INTENDED_HEAL_NATIVE_OBSERVATION elapsed_ms=%d expected_id=39451 actor_medkit_count=%d native_medkit_class_count=%d server_absent=%s actual_health=%.7f delta=%.7f",now-nav.used_at,n,k,tostring(se==nil),hp,delta))end
 if n==0 and k==0 and delta>=.20 and hp>=.22 and not nav.verified then
  nav.verified=true;emit(string.format("INTENDED_HEAL_NATIVE_CONSUMED expected_id=39451 absent_server=%s absent_inventory=true actual_health_before=%.7f actual_health_after=%.7f delta=%.7f",tostring(se==nil),nav.before,hp,delta))
 end
 return n==0 and k==0 and delta>=.20 and hp>=.22
end
controller_tick=function(actor)
 if nav.phase=="done" then return end
 local now=time_global()
 if nav.phase=="seed" then
  if not seen.SEED_BASELINE or not captures.SEED_BASELINE then return end
  local ok,why=basic(actor);if not ok or not normal(actor) then terminal(why or "native_hud_unready",false);return end
  local safe0,why0=safe(actor,now);if not safe0 then terminal(why0,false);return end
  if not nav.seed_at then nav.seed_at=now;nav.seed_hp=actor.health;emit(string.format("INTENDED_HEAL_BASELINE actual_native_health=%.7f original_medkit_count=1 baseline_source_not_assumed=true",actor.health));return end
  if now-nav.seed_at<900 then return end
  local n,k,id,nid,se=medkit_state(actor);local hp=actor.health;emit(string.format("INTENDED_HEAL_PRE_INPUT actual_native_health=%.7f passive_baseline=%.7f passive_delta=%.7f original_medkit_count=%d",hp,nav.seed_hp,hp-nav.seed_hp,n))
  if n~=1 or k~=1 or id~=39451 or nid~=39451 or not se or se.parent_id~=actor:id() or se:section_name()~="medkit" then terminal("exact_genuine_medkit_identity_missing",false);return end
  if hp>.75 then terminal("natural_recovery_no_medkit_needed_no_input",false);return end
  local dik=binding("kUSE_MEDKIT",DIK_keys.DIK_LBRACKET);if not dik then terminal("exact_original_quick_medkit_binding_unavailable",false);return end
  nav.before=hp;nav.used_at=now;nav.medkit_sent=true
  emit(string.format("INTENDED_QUICK_MEDKIT_ELIGIBLE native_dik=%d original_binding=LBRACKET unique_native_class=1 expected_id=39451 actual_health_before=%.7f prior_native_HUD_capture=true",dik,nav.before))
  local t,e=tap("kUSE_MEDKIT",DIK_keys.DIK_LBRACKET);if not t then terminal(e,false);return end
  nav.phase="effect";nav.deadline=now+30000;emit(string.format("INTENDED_HEAL_USE_NATIVE_INPUT expected_id=39451 actual_health_before=%.7f via_bound_quick_medkit=true normal_stationary_native_input=true",nav.before));return
 end
 local ok,why=basic(actor);if not ok then terminal(why,false);return end
 local sa,why0=safe(actor,now);if not sa then terminal(why0,false);return end
 if nav.phase=="effect" then
  local verified=observe(actor,now)
  -- Original audio/animation may block item slots for up to ~9s. Observe real effect; never duplicate input.
  if verified and nav.verified and now-nav.used_at>=10000 and normal(actor) then
   snapshot("SEED_HEALED",string.format("actual_medkit_id=39451 consumed=true health_before=%.7f health_after=%.7f",nav.before,actor.health),normal)
   nav.phase="capture";nav.deadline=now+15000;return
  end
  if now>=nav.deadline then terminal(verified and "native_heal_verified_but_HUD_not_available" or "native_heal_effect_not_proven_within_30s",false)end;return
 end
 if nav.phase=="capture" then
  if not observe(actor,now) then terminal("native_heal_effect_lost_before_checkpoint",false);return end
  if seen.SEED_HEALED and captures.SEED_HEALED and normal(actor) then
   if not u3_utils.can_save() or actor:has_info("save_prohibited") or actor:has_info("teleport_started") or nav.save_sent then terminal("actual_heal_verified_but_native_quicksave_not_permitted",false);return end
   local dik=binding("kQUICK_SAVE",DIK_keys.DIK_F5);if not dik then terminal("original_quicksave_F5_binding_unavailable",false);return end
   nav.save_sent=true;local t,e=tap("kQUICK_SAVE",DIK_keys.DIK_F5);if not t then terminal(e,false);return end
   emit(string.format("INTENDED_HEAL_NATIVE_QUICKSAVE_REQUESTED actual_health=%.7f consumed_medkit_id=39451 stationary_checkpoint=true external_file_verification_required=true epoch=%d frame=%d",actor.health,os.time(),device().frame));nav.phase="save_wait";nav.deadline=now+9000;return
  end
  if now>=nav.deadline then terminal("actual_heal_capture_not_proven",false)end;return
 end
 if nav.phase=="save_wait" then if now>=nav.deadline then terminal("actual_native_heal_hud_quicksave_requested_verify_saved_file_externally_no_travel",true)end;return end
 terminal("invalid_stationary_phase",false)
end
