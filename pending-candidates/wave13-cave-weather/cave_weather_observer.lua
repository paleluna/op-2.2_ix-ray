-- Insert after the existing normal(actor) declaration, before the inner route observer.
-- Invoke only inside authenticated isolated route inner(), after sync and level checks.
-- Read-only engine/actor observations. Reuses existing normal() and emit() guard.
local cave_weather_observe
do
 local count, last_signature, stable_signature, first_at, failed = 0, nil, nil, 0, false
 local function val(v) return tostring(v):gsub("[%s|]", "_") end
 local keys={0,10800,16200,23400,43200,64800,73800,79200}
 local function expected_pair(t)
  for i,s in ipairs(keys) do
   if t<=s then return keys[(i-2)%#keys+1],s end
  end
  return keys[#keys],keys[1]
 end
 local function sample(actor,now)
  if count>=48 or not normal(actor) then return end
  local name=level.name();if name~="l01_escape" and name~="peshera" then return end
  local tm=level.get_weather_game_time();local weather=level.get_weather();local fx=level.is_wfx_playing();local fxleft=fx and level.get_wfx_time() or 0
  local past,nextw=level.get_past_weather(),level.get_next_weather()
  local po,no=level.get_weather_keyframe_cycle(false),level.get_weather_keyframe_cycle(true)
  local ps,ns=level.get_past_wdesc_execution_time(),level.get_next_wdesc_execution_time()
  local blow,horror=get_value("blowout",-1),get_value("HT_state",0)
  local idol=not not actor:item_in_belt("af_idol_monolita")
  local torch=actor:object("device_torch");local torch_on=torch and torch:torch_enabled() or false
  local ep,en=expected_pair(tm);local status="OUTDOOR_OBSERVED"
  if fx or (type(blow)=="number" and blow>=0 and blow<=5) or horror~=0 or idol then status="SPECIAL_STATE_OBSERVED"
  elseif weather==nil or po==nil or no==nil or ps<0 or ns<0 then status="INCOMPLETE_NATIVE_READBACK"
  elseif name=="peshera" then
   -- Cave authored cycles must be indoor, both native pointer owners, and actual adjacent frames.
   -- At an exact execution boundary either adjacent pair is temporarily valid under nonforced lerp.
   local match=math.abs(ps-ep)<.1 and math.abs(ns-en)<.1
   if math.abs(tm-en)<.1 then
    local _,following=expected_pair((tm+.2)%86400)
    match=match or (math.abs(ps-en)<.1 and math.abs(ns-following)<.1)
   end
   if weather=="indoor" and po=="indoor" and no=="indoor" and match then status="INDOOR_AUTHORED_MATCH" else status="INDOOR_REVIEW" end
  end
  local sig=table.concat({name,val(weather),val(po),val(no),val(past),val(nextw),val(ps),val(ns),val(fx),val(blow),val(horror),val(idol),val(torch~=nil),val(torch_on),status},"|")
  local reason
  if sig~=last_signature then last_signature=sig;stable_signature=nil;first_at=now;reason="change"
  elseif stable_signature~=sig and now-first_at>=5000 then stable_signature=sig;reason="stable_5s" else return end
  count=count+1
  emit(string.format("WEATHER_NATIVE level=%s reason=%s status=%s epoch=%d frame=%d weather_seconds=%.5f weather=%s past=%s next=%s past_cycle=%s next_cycle=%s past_sec=%.5f next_sec=%.5f expected_indoor_past=%d expected_indoor_next=%d wfx=%s wfx_time=%.3f blowout=%s horror=%s idol=%s flashlight_present=%s flashlight_enabled=%s",name,reason,status,os.time(),device().frame,tm,val(weather),val(past),val(nextw),val(po),val(no),ps,ns,ep,en,val(fx),fxleft,val(blow),val(horror),val(idol),val(torch~=nil),val(torch_on)))
 end
 cave_weather_observe=function(actor, now)
  if failed then return end
  local ok,err=pcall(sample,actor,now)
  if not ok then failed=true;pcall(emit,"WEATHER_OBSERVER_ERROR "..val(err)) end
 end
end

