-- Inserted into the isolated fresh quest fixture only.
local trace_emit,trace_dispatch,trace_last,trace_seq=nil,nil,nil,0
local TRACE_SKIP=@@SKIP@@
local TRACE_APP,TRACE_SCRIPTS,TRACE_CONFIGS="@@APP@@","@@SCRIPTS@@","@@CONFIGS@@"
local function trace_norm(p)
 if type(p)~="string" then return "" end
 p=(p:gsub("\\","/")):lower():gsub("/+$","")
 while p:sub(1,2)=="./" do p=p:sub(3) end
 return p
end
local function trace_guard()
 local fs=getFS();local root=trace_norm(fs:update_path("$fs_root$",""))
 local function exact(n,rel)
  if not fs:path_exist(n) then return false end
  local p=trace_norm(fs:update_path(n,""))
  return p==rel or (root~="" and p==root.."/"..rel)
 end
 return exact("$app_data_root$",TRACE_APP) and exact("$game_saves$",TRACE_APP.."/savedgames") and exact("$game_scripts$",TRACE_SCRIPTS) and exact("$game_config$",TRACE_CONFIGS) and save_extension()==".scop"
end
local function trace_gate()
 if not trace_guard() then return false end
 local f=io.open(GATE,"r");if not f then return false end
 local h=f:read("*l");f:close();return h==HEADER..":SYNC_OK"
end
local function trace_native(f,dik,label)
 if not trace_guard() then return false,"refused wrong isolated aliases" end
 local old=trace_dispatch;trace_dispatch=label
 local ok,err=pcall(f,dik)
 trace_dispatch=old;return ok,err
end
local function trace_ids(a,b)
 local actor=db and db.actor
 local npc=server_object(NPC)
 if not actor or not npc or not a or not b then return false end
 local x,y=a:id(),b:id()
 return (x==actor:id() and y==npc.id) or (y==actor:id() and x==npc.id),x,y
end
function trace_key(direction,key,action)
 pcall(function()
  if not trace_emit or not trace_gate() or not db.actor or level.name()~="l01_escape" then return end
  -- Only relevant game input during this fixture's use/talk, never unrelated desktop keys.
  if phase~="await_talk" and phase~="render" and phase~="hold" and not db.actor:is_talking() then return end
  if direction~="press" and direction~="release" then return end
  if type(key)~="number" then return end
  trace_seq=trace_seq+1
  local source=trace_dispatch or "unmarked_native_input"
  local ok,physical=pcall(key_state,key)
  local physical_label=ok and tostring(physical) or "unknown"
  trace_last={seq=trace_seq,time=time_global(),frame=device().frame,source=source,direction=direction,key=key}
  trace_emit("TRACE_NATIVE_KEY seq="..trace_seq.." t="..trace_last.time.." frame="..trace_last.frame.." dir="..direction.." dik="..key.." bind="..tostring(action).." source="..source.." physical_state="..physical_label.." talking="..tostring(db.actor:is_talking()))
 end)
end
function trace_phrase(s1,s2,dialog,phrase)
 pcall(function()
  if not trace_emit or not trace_gate() or dialog~="zvezdochet_talk" or not tostring(phrase):match("^[0-6]$") then return end
  local ok,x,y=trace_ids(s1,s2);if not ok then return end
  trace_emit("TRACE_NATIVE_PHRASE id="..phrase.." dialog="..dialog.." speaker1="..x.." speaker2="..y.." t="..time_global().." frame="..device().frame.." source="..(trace_dispatch or "unmarked_native_phrase").." last_key_seq="..tostring(trace_last and trace_last.seq or "nil").." last_key_age_ms="..tostring(trace_last and (time_global()-trace_last.time) or "nil").." quest_flag="..tostring(has_info("zvezdochet_talk_start")))
 end)
end

-- Passive intro lifecycle observation always. Optional legitimate native skip
-- is one test-only call on an ordinary existing actor tick, exact active intro,
-- original XML can_be_stopped=on/play_each_item=1 validated by installer.
local trace_skip_once=false
local trace_intro_last=nil
local function trace_intro_tick(actor)
 if not trace_emit or not trace_guard() or not Timer or not actor or not actor:alive() or not level.present() or level.name()~="l01_escape" then return end
 local active=game.has_active_tutorial();local name=active and game.active_tutorial_name() or "nil"
 local paused=device():is_paused();local ui=level.is_ui_shown();local original=has_info("intro_dream_done")
 local retry=Timer:has("op22_intro_dream_retry")
 local callbacks={}
 for _,t in ipairs(Timer.timers or {}) do
  if t[1]=="run" and type(t[3])=="string" and t[3]:match("^intro_dream%.on_stop[234]%(%s*%)$") then callbacks[#callbacks+1]=t[3] end
 end
 table.sort(callbacks)
 local sig="active="..tostring(active).." name="..tostring(name).." paused="..tostring(paused).." ui="..tostring(ui).." pending_retry="..tostring(retry).." stop_callbacks="..table.concat(callbacks,",").." original_flag="..tostring(original)
 if sig~=trace_intro_last then trace_intro_last=sig;trace_emit("INTRO_LIFECYCLE "..sig.." epoch="..os.time().." frame="..device().frame) end
 if not TRACE_SKIP or trace_skip_once or not trace_gate() or not original or not active or name~="intro_dream2" or not paused or ui or retry or #callbacks>0 or has_info("zvezdochet_talk_start") then return end
 -- Same native CUISequencer::Stop as bound ESC. For original play_each_item=1,
 -- Stop invokes Next -> actual video item Stop(false), honoring can_be_stopped.
 -- No call to intro_dream.on_stop, no flags, no forced HUD/PPE/timer changes.
 trace_skip_once=true
 trace_emit("INTRO_NATIVE_SKIP_REQUEST exact_active=intro_dream2 original_can_be_stopped_on=true original_play_each_item=1 frame="..device().frame)
 local ok,err=pcall(game.stop_tutorial)
 trace_emit("INTRO_NATIVE_SKIP_RESULT ok="..tostring(ok).." detail="..tostring(err).." active_after="..tostring(game.has_active_tutorial()).." frame="..device().frame)
end