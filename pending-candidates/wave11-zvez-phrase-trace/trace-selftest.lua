-- Mock contract only. Actual Wave11 Lua DLL executes this; not real game proof.
local TAG,HEADER,GATE,NPC="ztrace_mock","OP22_ZVEZ_TALK_SESSION=fixturemock","_appdata_ixray_ztrace_mock/op22_zvez_talk_ztrace_mock.gate","esc_zvezdochet"
local phase="waiting"
local paths={['$fs_root$']='d:/dev/',['$app_data_root$']='d:/dev/_appdata_ixray_ztrace_mock/',['$game_saves$']='d:/dev/_appdata_ixray_ztrace_mock/savedgames/',['$game_scripts$']='d:/dev/_op22_ztrace_scripts_mock/',['$game_config$']='d:/dev/_op22_ztrace_configs_mock/'}
local fs={};function fs:update_path(alias,path)return paths[alias]end;function fs:path_exist(alias)return paths[alias]~=nil end
function getFS()return fs end;function save_extension()return '.scop'end
local gate=true;local orig_open=io.open
io.open=function(p,m)assert(p==GATE and m=='r');if not gate then return nil end;return{read=function()return HEADER..':SYNC_OK'end,close=function()end}end
local tm=1000;local f=90;function time_global()return tm end;function device()return{frame=f}end
function key_state(k)assert(k==33 or k==2);return k==2 end
local actor={id=function()return 0 end,is_talking=function()return phase=='render' or phase=='hold'end};db={actor=actor};local npc={id=function()return 6416 end};function server_object(n)assert(n==NPC);return{id=6416}end
level={name=function()return 'l01_escape'end};local flag=false;function has_info(k)assert(k=='zvezdochet_talk_start');return flag end
@@TRACE_HELPER@@
local lines={};trace_emit=function(s)lines[#lines+1]=s end
trace_key('press',33,11);assert(#lines==0,'waiting irrelevant input suppressed')
phase='await_talk';gate=false;trace_key('press',33,11);assert(#lines==0,'wrong gate suppressed');gate=true
local ok=trace_native(function(k)trace_key('press',k,11);trace_phrase(actor,npc,'zvezdochet_talk','0')end,33,'fixture_use_press');assert(ok and trace_dispatch==nil and #lines==2)
assert(lines[1]:find('source=fixture_use_press physical_state=false',1,true))
assert(lines[2]:find('id=0 dialog=zvezdochet_talk speaker1=0 speaker2=6416',1,true))
assert(lines[2]:find('source=fixture_use_press last_key_seq=1 last_key_age_ms=0 quest_flag=false',1,true))
phase='render';tm=1150;f=95;trace_key('press',2,45);assert(lines[3]:find('source=unmarked_native_input physical_state=true',1,true))
trace_phrase(actor,npc,'incorrect_dialog','6');trace_phrase(actor,actor,'zvezdochet_talk','6');trace_phrase(npc,actor,'zvezdochet_talk','8');assert(#lines==3,'wrong dialog/id/partner must not log')
flag=true;tm=1200;trace_phrase(npc,actor,'zvezdochet_talk','6');assert(lines[4]:find('id=6 dialog=zvezdochet_talk speaker1=6416 speaker2=0',1,true))
assert(lines[4]:find('source=unmarked_native_phrase last_key_seq=2 last_key_age_ms=50 quest_flag=true',1,true))
local accepted=trace_native(function()error('mock failure')end,33,'failure');assert(not accepted and not trace_dispatch,'dispatch marker reset on native error')
paths['$game_config$']='d:/dev/gamedata/configs/';accepted=trace_native(function()error('must not dispatch')end,33,'failure');assert(not accepted and #lines==4);trace_phrase(npc,actor,'zvezdochet_talk','6');assert(#lines==4,'wrong isolation suppressed')
-- Mock native intro skip gate only. No real engine/timer/scene calls.
paths['$game_config$']='d:/dev/_op22_ztrace_configs_mock/'
local active=true;local name='other_tutorial';local paused=true;local ui=false;local native_stops=0
actor.alive=function()return true end;level.present=function()return true end;level.is_ui_shown=function()return ui end
function device()return{frame=f,is_paused=function()return paused end}end
Timer={timers={},has=function()return false end};game={has_active_tutorial=function()return active end,active_tutorial_name=function()return name end,stop_tutorial=function()native_stops=native_stops+1;active=false;paused=false;Timer.timers={{'run',1000,'intro_dream.on_stop2()'}}end}
function has_info(k)if k=='intro_dream_done' then return true elseif k=='zvezdochet_talk_start' then return false else error('unexpected flag')end end
trace_intro_tick(actor);assert(native_stops==0,'other tutorial must never stop')
name='intro_dream2';gate=false;trace_intro_tick(actor);assert(native_stops==0,'no gate no native skip')
gate=true;trace_intro_tick(actor);assert(native_stops==(TRACE_SKIP and 1 or 0),'exact active intro opt-in native stop only')
if TRACE_SKIP then trace_intro_tick(actor);assert(lines[#lines]:find('stop_callbacks=intro_dream.on_stop2()',1,true));active=true;paused=true;Timer.timers={};trace_intro_tick(actor);assert(native_stops==1,'one bounded native stop') end
io.open=orig_open
print('INTRO_NATIVE_SKIP_MOCK PASS opt_in='..tostring(TRACE_SKIP)..' wrong tutorial/gate refused; one native stop only')
print('TRACE_HELPERS_SELFTEST PASS mock scoped aliases, exact native source, physical false/true, actual speaker/phrase IDs, wrong dialog/id/gate, dispatch reset')
