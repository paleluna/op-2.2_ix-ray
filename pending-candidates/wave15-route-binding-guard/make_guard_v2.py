from pathlib import Path
import hashlib
p=Path(__file__).parent;q=p/'intended_route15_controller.lua';s=q.read_text(encoding='ascii');assert hashlib.sha256(q.read_bytes()).hexdigest()=='738dbac19bc02fcd8c4cd5ae47a80bb488e5d30c64b6a35145bd42eba05f67e3'
def rep(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b,1)
start=s.index('local function binding(name)');end=s.index('local function release(reason)',start)
s=s[:start]+'''-- Native any_binded_key_for_action_pressed_c checks gamepad ONLY. Read actual keyboard slots as well.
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
 for _,name in ipairs(nav_actions) do local ok,_,why=action_keys(name,true);if not ok then return false,why end end
 for _,name in ipairs({"kSPRINT_TOGGLE","kINVENTORY","kPDA","kQUIT","kQUICK_SAVE","kQUICK_LOAD","kWPN_FIRE","kWPN_ZOOM","kWPN_RELOAD","kUSE_MEDKIT","kUSE_BANDAGE","kCONSOLE","kWPN_1","kWPN_2","kWPN_3","kWPN_4","kWPN_5","kWPN_6"}) do local ok,_,why=action_keys(name,false);if not ok then return false,why end end
 for _,name in ipairs({"DIK_MOUSE_1","DIK_MOUSE_2","DIK_MOUSE_3"}) do local dik=DIK_keys[name];if type(dik)~="number" or key_state(dik)~=false then return false,"physical_mouse_or_unknown_"..name end end
 return true
end
''' + s[end:]
# In-flight and settled displacement without issued walking input must fail before any next action.
rep(' if dist(f.p,h.from)>2.9 then return false,"single_pulse_displacement_limit" end',' if h.name~="kFWD" and h.name~="kBACK" and dist(f.p,h.from)>.30 then return false,"unexpected_actor_motion_during_turn" end\n if dist(f.p,h.from)>2.9 then return false,"single_pulse_displacement_limit" end')
rep(' local moved=dist(old.p,f.p);local effect=0',' local moved=dist(old.p,f.p);local effect=0\n if name~="kFWD" and name~="kBACK" and moved>.30 then return false,"unexpected_actor_motion_during_turn_feedback" end')
rep('if not nav.seed_wait then nav.seed_wait=now+350;nav.seed_frame=device().frame+4;return end','if not nav.seed_wait then local p=actor:position();if not valid_vec(p) or dist(p,{x=79.173,y=-.082,z=462.606})>.60 then end_control("healthy_seed_actor_moved_before_controller",false);return end;nav.seed_origin=copypos(p);nav.seed_wait=now+350;nav.seed_frame=device().frame+4;return end')
rep('if now<nav.seed_wait or device().frame<nav.seed_frame then return end\n  local ok,why=basic(actor);','if not valid_vec(actor:position()) or dist(actor:position(),nav.seed_origin)>.30 then end_control("unattributed_actor_motion_before_first_control",false);return end\n  if now<nav.seed_wait or device().frame<nav.seed_frame then return end\n  local ok,why=basic(actor);')
rep('local function shotgun_slot(actor)local o=actor:item_in_slot(1);return o and o:id()==6036 and shotgun(actor)end','local function shotgun_slot(actor)if op22_compat.slots.PISTOL~=2 then return nil end;local o=actor:item_in_slot(op22_compat.slots.PISTOL);return o and o:id()==6036 and shotgun(actor)end')
rep('local o=shotgun(actor);local s=actor:item_in_slot(1);return "shotgun_id="..tostring(o and o:id()).." shotgun_slot1="','local o=shotgun(actor);local s=actor:item_in_slot(op22_compat.slots.PISTOL);return "shotgun_id="..tostring(o and o:id()).." shotgun_physical_pistol_slot2="')
rep('nav.shotgun_equip_sent=true;local ok,why=tap("kWPN_1");','nav.shotgun_equip_sent=true;local ok,why=tap("kWPN_2");')
s=s.replace('native_slot1_equip_preconditions','native_physical_slot2_equip_preconditions')
# Do not assume ordinary blocked optional nav actions must all have bound keys: only exact route movement/turn and jump mandatory;
# if another valid action currently unbound, inspect it without requiring a positive mapping.
s=s.replace('local ok,_,why=action_keys(name,true);if not ok then return false,why end end','local ok,_,why=action_keys(name,exact_route_primary[name]~=nil);if not ok then return false,why end end',1)
(p/'intended_route15_binding_guard_v2.lua').write_text(s,encoding='ascii',newline='\n');print(hashlib.sha256((p/'intended_route15_binding_guard_v2.lua').read_bytes()).hexdigest())
