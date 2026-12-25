-- Exact shipped Lua observer executed against read-only mocks. No game files or state changed.
local logs={};local app="_appdata_ixray_wave28_alife_lager_observer_a01";local scripts="_op22_wave28_alife_lager_observer_scripts_a01";local configs="_op22_wave28_alife_lager_observer_configs_a01"
local paths={["$fs_root$"]="C:/mock",["$app_data_root$"]=app,["$game_saves$"]=app.."/savedgames",["$screenshots$"]=app.."/screenshots",["$game_scripts$"]=scripts,["$game_config$"]=configs}
local fs={path_exist=function(_,n)return paths[n]~=nil end,update_path=function(_,n)return paths[n]end};function getFS()return fs end;function save_extension()return ".scop"end
io.open=function(path,mode) assert(path==app.."/op22_smart_group_observer.probe" and mode=="a");return {write=function(_,s)logs[#logs+1]=s end,close=function()end}end
local dev={frame=0,dwtime_continual=0,precache_frame=0,is_paused=function()return false end};function device()return dev end
local blocked=false;function has_info(n)return blocked and n=="save_prohibited" or false end
local actor={health=.461,id=function()return 0 end,alive=function()return true end,position=function()return{x=-35,y=-10,z=-68}end,is_talking=function()return false end,has_info=function(_,n)return has_info(n)end}
db={actor=actor,storage={},zone_by_name={}}
local client={};level={present=function()return true end,name=function()return "l01_escape"end,is_ui_shown=function()return true end,main_input_receiver=function()return nil end,object_by_id=function(id)return client[id]end,indicators_shown=function()return true end};game={has_active_tutorial=function()return false end};function game_is_running()return true end;function app_ready()return true end;u3_utils={can_save=function()return true end};Timer={has=function()return false end}
local servers={};function server_object(id)return servers[id]end
local grp={id=5363,registred=true,initialized=true,gulag_working=true,population_locked=false,position={x=-208,y=-20,z=-141},name=function()return "esc_lager"end,section_name=function()return "smart_terrain"end,npc_info={}}
local g={name="esc_lager",smrttrn=grp,npc_info=grp.npc_info,population=10,population_comed=10,population_non_exclusive=1,casualities=0,state=0,Job={},Object={},ObjectJob={},Object_begin_job={},Object_didnt_begin_job={}};grp.gulag=g
for i=1,29 do g.Job[i]={}end
local function add(id,name,sec,job,og,os,ex,team,squad,group,hp)
 local so={id=id,online=false,position={x=-200,y=-20,z=-140},name=function()return name end,section_name=function()return sec end,smart_terrain_id=function()return 5363 end,health=function()return hp end,g_team=function()return team end,g_squad=function()return squad end,g_group=function()return group end};servers[id]=so
 grp.npc_info[id]={se_obj=so,o_group=og,o_squad=os,exclusive=ex};g.Object[id]=true;g.ObjectJob[id]=job;g.Object_begin_job[id]=true;g.Object_didnt_begin_job[id]=false
end
add(5306,"esc_lager1","stalker",17,5,1,true,5,1,5,1.000000)
add(5313,"esc_lager2","stalker",19,5,1,true,5,1,5,1.000000)
add(5320,"esc_lager3","stalker",18,5,1,true,5,1,5,1.000000)
add(5327,"esc_lager4","stalker",21,5,1,true,5,1,5,1.000000)
add(5333,"esc_lager5","stalker",22,5,1,true,5,1,5,1.000000)
add(5340,"esc_lager6","stalker",23,5,1,true,5,1,5,1.000000)
add(5348,"esc_lager7","stalker",25,5,1,true,5,1,5,1.000000)
add(5356,"esc_wolf","stalker_antisniper",8,5,1,true,5,1,5,2.000000)
add(5646,"esc_stalker_fanat","stalker_antisniper",5,5,1,true,5,1,5,2.000000)
add(37890,"esc_stalker_respawn_237890","esc_stalker_respawn_2",16,0,0,false,5,0,0,1.000000)
local function hit(pattern)local n=0;for _,l in ipairs(logs)do if string.find(l,pattern,1,true)then n=n+1 end end;return n end
local function run()dev.frame=dev.frame+1;dev.dwtime_continual=dev.dwtime_continual+600;tick()end
local function on(id)
 local s=servers[id];s.online=true;local c={id=function()return id end,name=s.name,section=s.section_name,alive=function()return true end};client[id]=c;db.storage[id]={};g.Object[id]=c
end
local function off(id)servers[id].online=false;client[id]=nil;db.storage[id]=nil;g.Object[id]=true end

-- Disposable exact read-only observer for existing real Cordon group esc_lager. No actor, group, quest or save mutations.
local APP="_appdata_ixray_wave28_alife_lager_observer_a01"
local SCRIPTS="_op22_wave28_alife_lager_observer_scripts_a01"
local CONFIG="_op22_wave28_alife_lager_observer_configs_a01"
local GROUP=5363
local IDS={5306,5313,5320,5327,5333,5340,5348,5356,5646,37890}
local EXPECT={
 [5306]={name="esc_lager1",section="stalker",job=17,og=5,os=1,exclusive=true,team=5,squad=1,group=5,health=1.000000},
 [5313]={name="esc_lager2",section="stalker",job=19,og=5,os=1,exclusive=true,team=5,squad=1,group=5,health=1.000000},
 [5320]={name="esc_lager3",section="stalker",job=18,og=5,os=1,exclusive=true,team=5,squad=1,group=5,health=1.000000},
 [5327]={name="esc_lager4",section="stalker",job=21,og=5,os=1,exclusive=true,team=5,squad=1,group=5,health=1.000000},
 [5333]={name="esc_lager5",section="stalker",job=22,og=5,os=1,exclusive=true,team=5,squad=1,group=5,health=1.000000},
 [5340]={name="esc_lager6",section="stalker",job=23,og=5,os=1,exclusive=true,team=5,squad=1,group=5,health=1.000000},
 [5348]={name="esc_lager7",section="stalker",job=25,og=5,os=1,exclusive=true,team=5,squad=1,group=5,health=1.000000},
 [5356]={name="esc_wolf",section="stalker_antisniper",job=8,og=5,os=1,exclusive=true,team=5,squad=1,group=5,health=2.000000},
 [5646]={name="esc_stalker_fanat",section="stalker_antisniper",job=5,og=5,os=1,exclusive=true,team=5,squad=1,group=5,health=2.000000},
 [37890]={name="esc_stalker_respawn_237890",section="esc_stalker_respawn_2",job=16,og=0,os=0,exclusive=false,team=5,squad=0,group=0,health=1.000000},
}
local S={hist={},last=-10000,failed=false,drift=false,ready=false,started=false}
local function norm(p)
 if type(p)~="string" then return "" end
 p=p:gsub("\\","/"):lower():gsub("/+$","")
 while p:sub(1,2)=="./" do p=p:sub(3) end
 return p
end
function guard()
 local fs=getFS();local root=norm(fs:update_path("$fs_root$",""))
 local function exact(n,rel)
  if not fs:path_exist(n) then return false end
  local p=norm(fs:update_path(n,""));return p==rel or (root~="" and p==root.."/"..rel)
 end
 return exact("$app_data_root$",APP) and exact("$game_saves$",APP.."/savedgames") and
  exact("$screenshots$",APP.."/screenshots") and exact("$game_scripts$",SCRIPTS) and
  exact("$game_config$",CONFIG) and save_extension()==".scop"
end
local function emit(s)
 assert(guard(),"ALIFE observer alias mismatch")
 local f=assert(io.open(APP.."/op22_smart_group_observer.probe","a"));f:write(s.."\n");f:close()
end
local function finite(x)return type(x)=="number" and x==x and math.abs(x)<10000000 end
local function xyz(p)
 assert(p and finite(p.x) and finite(p.y) and finite(p.z),"nonfinite position")
 return p.x,p.y,p.z
end
local function dist(x,y,z,p)
 local a,b,c=xyz(p);return math.sqrt((x-a)^2+(y-b)^2+(z-c)^2)
end
local function count(t)local n=0;for _ in pairs(t) do n=n+1 end;return n end
local function ready_actor()
 if not level.present() or level.name()~="l01_escape" or not db or not db.actor then return nil end
 local a=db.actor
 if a:id()~=0 then return nil,"ACTOR_IDENTITY_MISMATCH" end
 if not a:alive() then return nil,"ACTOR_DEAD" end
 if not game_is_running() or not app_ready() or device().precache_frame~=0 or device():is_paused() or
  not level.is_ui_shown() or level.main_input_receiver() or a:is_talking() or game.has_active_tutorial() or has_info("paused_on_load") then return nil end
 return a
end
local function wound_state(id)
 -- Same original condition semantics, but an absent/unfinished online storage record is UNKNOWN, not a counted zero.
 local st=db.storage[id];if not st then return nil,nil end
 if st.wounded==nil then return false,false end
 local wm=st.wounded.wound_manager;if not wm then return nil,nil end
 local state=tostring(wm.state);local heavy=state~="nil"
 local psy=state=="psy_pain" or state=="psy_armed" or state=="psy_shoot" or state=="psycho_pain" or state=="psycho_shoot"
 return heavy,psy
end
local function advance(h,online)
 -- DEBOUNCE: only two consecutive coherent observations confirm a state; never count initial state as transition.
 if h.pending==online then h.streak=(h.streak or 0)+1 else h.pending=online;h.streak=1 end
 if h.streak<2 then return false end
 if h.confirmed==nil then h.confirmed=online;h.transitions=0;return false end
 if h.confirmed~=online then h.confirmed=online;h.transitions=(h.transitions or 0)+1;return true end
 return false
end
local function break_pending()
 for _,h in pairs(S.hist)do h.pending=nil;h.streak=0 end
end
local function status(kind,msg,members,summary)
 return {kind=kind,msg=msg,members=members or {},summary=summary or ""}
end
local function snapshot(a)
 local ax,ay,az=xyz(a:position());local st=server_object(GROUP)
 if not st then return status("WAIT","actual_group_server_object_absent_not_zero") end
 if st.id~=GROUP or st:name()~="esc_lager" or st:section_name()~="smart_terrain" then return status("DRIFT","actual_group_identity_changed") end
 if not st.registred or not st.initialized or st.gulag_working~=true or not st.gulag then return status("WAIT","existing_group_not_yet_registered_initialized_working") end
 local g=st.gulag;local roster=st.npc_info
 if type(roster)~="table" or type(g.Object)~="table" or type(g.Object_begin_job)~="table" or type(g.Object_didnt_begin_job)~="table" or type(g.ObjectJob)~="table" or type(g.Job)~="table" then return status("WAIT","existing_group_tables_not_ready") end
 if g.name~="esc_lager" or not g.smrttrn or g.smrttrn.id~=GROUP or g.npc_info~=roster then return status("DRIFT","group_backreference_mismatch") end
 local zone=db.zone_by_name and db.zone_by_name.esc_lager
 if zone and zone:id()~=GROUP then return status("DRIFT","online_db_zone_id_changed") end
 local rc,oc=count(roster),count(g.Object)
 if rc~=10 then return status("DRIFT","roster_count="..rc) end
 for id in pairs(roster)do if not EXPECT[id] then return status("DRIFT","unexpected_roster_member="..tostring(id)) end end
 if oc~=10 then return status("WAIT","Object_count_unsettled="..oc) end
 for id in pairs(g.Object)do if not EXPECT[id] then return status("DRIFT","unexpected_Object_member="..tostring(id)) end end
 if g.population~=10 or g.population_comed~=10 or g.population_non_exclusive~=1 or g.casualities~=0 or g.state~=0 or #g.Job~=29 or st.population_locked~=false then
  return status("DRIFT",string.format("group_counters pop=%s comed=%s nonexclusive=%s casualties=%s state=%s jobs=%s locked=%s",tostring(g.population),tostring(g.population_comed),tostring(g.population_non_exclusive),tostring(g.casualities),tostring(g.state),tostring(#g.Job),tostring(st.population_locked)))
 end
 local members={};local active=0;local on_count=0;local off_count=0
 for _,id in ipairs(IDS)do
  local e=EXPECT[id];local info=roster[id];local so=server_object(id);local value=g.Object[id]
  if not info or not so or value==nil then return status("WAIT","member_native_or_logic_unsettled="..id) end
  if so.id~=id or so:name()~=e.name or so:section_name()~=e.section or so:smart_terrain_id()~=GROUP then return status("DRIFT","member_identity_or_reciprocal_changed="..id) end
  if not info.se_obj then return status("WAIT","member_info_server_ref_not_ready="..id) end
  if info.se_obj~=so then return status("WAIT","member_info_server_wrapper_identity_unsettled="..id) end
  if info.o_group~=e.og or info.o_squad~=e.os or info.exclusive~=e.exclusive or g.ObjectJob[id]~=e.job or g.Object_begin_job[id]~=true or g.Object_didnt_begin_job[id]~=false then
   return status("DRIFT","member_original_group_job_bits_changed="..id)
  end
  local hp=so:health();if not finite(hp) or math.abs(hp-e.health)>0.00001 or so:g_team()~=e.team or so:g_squad()~=e.squad or so:g_group()~=e.group then return status("DRIFT","member_health_team_group_changed="..id) end
  local cl=level.object_by_id(id);local online=(cl~=nil)
  if type(so.online)~="boolean" or so.online~=online then return status("WAIT","native_server_client_online_unsettled="..id) end
  local heavy,psy,alive=false,false,true
  if online then
   if value==true or type(value)=="boolean" then return status("WAIT","online_Object_representation_unsettled="..id) end
   if cl:id()~=id or cl:name()~=e.name or cl:section()~=e.section then return status("DRIFT","client_identity_changed="..id) end
   -- Only compare wrapper identity; never dereference stored wrappers that may refer to a destroyed CGameObject.
   if value~=cl then return status("WAIT","stored_client_wrapper_identity_unsettled="..id) end
   alive=cl:alive();heavy,psy=wound_state(id)
   if heavy==nil or psy==nil then return status("WAIT","actual_online_wound_storage_not_ready="..id) end
   on_count=on_count+1
  else
   if value~=true then return status("WAIT","offline_Object_representation_unsettled="..id) end
   off_count=off_count+1
  end
  if (not online or (alive and not heavy and not psy)) and g.Object_begin_job[id]==true then active=active+1 end
  members[#members+1]={id=id,online=online,distance=dist(ax,ay,az,so.position),health=hp,job=g.ObjectJob[id],begun=g.Object_begin_job[id],didnt=g.Object_didnt_begin_job[id],alive=alive,heavy=heavy,psy=psy}
 end
 local summary=string.format("group=%d name=esc_lager actor=%.3f,%.3f,%.3f actor_hp=%.6f group_m=%.3f db_zone=%s pop=%d comed=%d nonexclusive=%d jobs=%d casualties=%d online=%d offline=%d active=%d",GROUP,ax,ay,az,a.health,dist(ax,ay,az,st.position),tostring(zone~=nil),g.population,g.population_comed,g.population_non_exclusive,#g.Job,g.casualities,on_count,off_count,active)
 return status("OK","native_current_group_coherent",members,summary)
end
function tick()
 if S.failed then return end
 local gok,valid=pcall(guard);if not gok or not valid then return end
 local ok,err=xpcall(function()
  local now=device().dwtime_continual;if now-S.last<500 then return end;S.last=now
  local a,reason=ready_actor()
  if not a then
   break_pending();if reason and not S.drift then S.drift=true;emit("PARTIAL "..reason)end
   return
  end
  if not S.started then S.started=true;emit("READ_ONLY_OBSERVER_STARTED frame="..device().frame.." no_actions=true no_group_initialization=true")end
  local ss=snapshot(a);local frame=device().frame
  if ss.kind~="OK" then
   break_pending();if ss.kind=="DRIFT" then S.drift=true end
   emit(ss.kind.." frame="..frame.." reason="..ss.msg);return
  end
  emit("SNAPSHOT frame="..frame.." "..ss.summary)
  local complete={}
  for _,m in ipairs(ss.members)do
   local h=S.hist[m.id] or {};S.hist[m.id]=h;local changed=advance(h,m.online)
   emit(string.format("MEMBER frame=%d id=%d online=%s distance=%.3f health=%.6f job=%d begun=%s didnt=%s alive=%s heavy=%s psy=%s confirmed=%s transitions=%d",frame,m.id,tostring(m.online),m.distance,m.health,m.job,tostring(m.begun),tostring(m.didnt),tostring(m.alive),tostring(m.heavy),tostring(m.psy),tostring(h.confirmed),h.transitions or 0))
   if changed then emit("NATURAL_TRANSITION frame="..frame.." id="..m.id.." online="..tostring(h.confirmed).." transitions="..h.transitions)end
   if (h.transitions or 0)>=2 then complete[#complete+1]=m.id end
  end
  if #complete>0 and not S.ready and not S.drift then
   -- Observe legal save predicate only; no console command and no actual save by this observer.
   local can=u3_utils.can_save();local timer_ok=Timer and type(Timer.has)=="function" and Timer:has("no_save")==false
   local unblocked=has_info("save_prohibited")==false and a:has_info("save_prohibited")==false and has_info("actor_cant_move")==false and a:has_info("actor_cant_move")==false
   if can==true and timer_ok and unblocked and level.indicators_shown() then S.ready=true;emit("READY_FOR_EXTERNAL_NAMED_SAVE frame="..frame.." cycle_ids="..table.concat(complete,",").." timer_ok=true no_save=false native_flags_clear=true no_observer_save=true")end
  end
 end,(debug and debug.traceback) or tostring)
 if not ok then S.failed=true;pcall(emit,"INCONCLUSIVE observer_error="..tostring(err):gsub("[\r\n]+"," | "))end
end


-- Wrong or stale alias never observes, logs or actions.
paths["$game_config$"]="wrong";run();assert(#logs==0);paths["$game_config$"]=configs
-- No group is not zero/pass; then actual coherent baseline.
run();assert(hit("actual_group_server_object_absent_not_zero")==1 and hit("READY_FOR_EXTERNAL_NAMED_SAVE")==0)
servers[5363]=grp;run();run();assert(hit("online=0 offline=10 active=10") ==2 and hit("NATURAL_TRANSITION")==0)
-- A stale wrapper must not be dereferenced, even if an actual client with same ID exists.
on(5306);local good=g.Object[5306];g.Object[5306]=setmetatable({},{__index=function()error("stale wrapper dereferenced")end});run();assert(hit("stored_client_wrapper_identity_unsettled=5306")==1 and hit("INCONCLUSIVE")==0);g.Object[5306]=good
-- Missing online wound storage remains unsettled, not a counted zero.
db.storage[5306]=nil;run();assert(hit("actual_online_wound_storage_not_ready=5306")==1);db.storage[5306]={}
-- Two coherent samples in each state, not glitches.
run();assert(hit("NATURAL_TRANSITION")==0);run();assert(hit("NATURAL_TRANSITION")==1 and hit("online=1 offline=9 active=10")>=2)
off(5306);run();assert(hit("NATURAL_TRANSITION")==1);blocked=true;run();assert(hit("NATURAL_TRANSITION")==2 and hit("READY_FOR_EXTERNAL_NAMED_SAVE")==0)
blocked=false;run();run();assert(hit("READY_FOR_EXTERNAL_NAMED_SAVE")==1 and hit("INCONCLUSIVE")==0)
print("MOCK_PASS_EXACT_OBSERVER_ALIAS_ABSENT_STALE_WRAPPER_WOUND_UNKNOWN_DEBOUNCE_CYCLE_SAVE_GATE")
