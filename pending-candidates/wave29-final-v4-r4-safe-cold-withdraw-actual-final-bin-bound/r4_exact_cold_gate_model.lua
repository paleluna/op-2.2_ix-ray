-- Exact R4 cold-only waiting gate extracted; mocks only.
local APP="isolated";local TOKEN=APP.."/op22_a34_storage.expect";local POST=APP.."/savedgames/safe_probe_post.scop";local FINAL=APP.."/savedgames/safe_probe_withdrawn.scop";local S={phase="waiting"};local SECTION="energy_drink";local token="A34 1228 39196 40 6\r\n";local postlen=3934657;local seedlen=3933410;local finalexists=false;local mismatch=false;local wrong_wallet=false;local wrong_group=false;local wrong_registered=false;local nativegate=true;local n=0
local function pass()n=n+1 end;local function bad(f)local ok=pcall(f);assert(not ok,"unsafe accepted");pass()end
local op22_a34_autopause={completed=function()return true end,gameplay_ready=function()return true end};local function safety(a)end;local function time()return 1 end;local function emit(s)end;local config={section_exist=function()return true end,line_exist=function()return true end,r_string=function()return nativegate and "true" or "false" end};ui_events={WINDOW_STOP_DIALOG=107}
local function size(p)if p==TOKEN then return #token end;if p==POST then return postlen end;if p==FINAL then return finalexists and 1 or nil end;if p==APP.."/savedgames/safe_probe_seed.scop"then return seedlen end end
local oldio=io.open;io.open=function(p,m)assert(p==TOKEN and m=="rb");return{read=function()return token end,close=function()end}end
local function mgr(name)return{enabled=function()return true end,current=function()return{get_name=function()return name end}end}end
function get_multihuds()return mgr(mismatch and "cop" or "default_hud")end;function get_multiinvs()return mgr("default_medium")end;function get_console()return{get_string=function(_,n)return n=="g_current_hud" and "default_hud" or "default_medium"end}end
local function read_token()S.storage=1228;S.wallet=40;S.group=6 end;local function exact_inventory(a,s)assert(s=="stored")end;local function virtual_count(n)return wrong_group and 9 or 6 end;local function storage_live()return {}end;local function registered()return wrong_registered and {1227} or {1228}end;local function phase(p)S.phase=p end
local a={money=function()return wrong_wallet and 41 or 40 end}
local function tick_inner(a)
 if not op22_a34_autopause.completed() then op22_a34_autopause.gameplay_ready(a);return end
 safety(a)
 if S.deadline then assert(time()<=S.deadline,"actual native phase timeout "..S.phase)end
 if S.next and time()<S.next then return end
 if S.phase=="waiting" then
  if not S.native_stop_checked then
   local section,key="op22_compatibility","legacy_script_dialog_stop"
   assert(config and config:section_exist(section) and config:line_exist(section,key) and config:r_string(section,key)=="true","actual native stop gate not enabled")
   assert(type(ui_events.WINDOW_STOP_DIALOG)=="number" and ui_events.WINDOW_STOP_DIALOG==107,"actual native appended STOP symbolic event absent/incorrect")
   assert(config:line_exist(section,"legacy_safe_text_utf8_permissive") and config:r_string(section,"legacy_safe_text_utf8_permissive")=="true","actual legacy safe text gate not enabled")
   emit("A57_LEGACY_SAFE_TEXT_GATE_BOUND true")
   S.native_stop_checked=true;emit("A54_NATIVE_STOP_SYMBOL_BOUND event_value="..ui_events.WINDOW_STOP_DIALOG.." gate=true")
  end
  if not op22_a34_autopause.gameplay_ready(a) then return end
  assert(size(APP.."/savedgames/safe_probe_seed.scop")==3933410 and size(POST)==3934657,"exact existing genuine seed/deposited save required; no fresh safe creation")
  assert(not size(FINAL),"withdrawal output exists")
  local f=assert(io.open(TOKEN,"rb"));local token=f:read("*a");f:close();assert(token=="A34 1228 39196 40 6\r\n","exact existing deposited token required; no fresh safe creation")
  local h,i=get_multihuds(),get_multiinvs();local c=get_console();assert(h and i and h:enabled() and i:enabled() and h:current():get_name()=="default_hud" and i:current():get_name()=="default_medium" and c:get_string("g_current_hud")=="default_hud" and c:get_string("g_current_inventory")=="default_medium","actual default HUD/inventory profile mismatch")
  emit("R4_ACTUAL_PROFILE_PASS hud=default_hud inventory=default_medium registered_existing_safe_only=true")
   S.direction="withdraw";read_token();assert(a:money()==S.wallet,"cold wallet mismatch");exact_inventory(a,"stored");assert(virtual_count(1)==S.group,"cold actual keyvals group mismatch");local o=storage_live();assert(o and #registered()==1 and registered()[1]==S.storage,"cold actual storage registration mismatch")
   emit("COLD_KEYVALS_NATIVE_PASS storage="..S.storage.." old_id_absent=true count=1 condition100 section="..SECTION);phase("aim",15000,0);return
 end
 assert(S.direction=="withdraw","R4 cold-only operation, fresh deposit prohibited")

end

local function reset()S={phase="waiting"}end
nativegate=false;bad(function()tick_inner(a)end);nativegate=true;reset();token="";bad(function()tick_inner(a)end);token="A34 1228 39196 40 6\r\n";reset();postlen=0;bad(function()tick_inner(a)end);postlen=3934657;reset();seedlen=1;bad(function()tick_inner(a)end);seedlen=3933410;reset();finalexists=true;bad(function()tick_inner(a)end);finalexists=false;reset();mismatch=true;bad(function()tick_inner(a)end);mismatch=false;reset();wrong_wallet=true;bad(function()tick_inner(a)end);wrong_wallet=false;reset();wrong_group=true;bad(function()tick_inner(a)end);wrong_group=false;reset();wrong_registered=true;bad(function()tick_inner(a)end);wrong_registered=false;reset();tick_inner(a);assert(S.phase=="aim" and S.direction=="withdraw" and S.storage==1228);pass();S.direction="deposit";bad(function()tick_inner(a)end);io.open=oldio;print("R4 EXACT EXTRACTED COLD-ONLY GATE MODEL PASS count="..n);assert(n==11)
