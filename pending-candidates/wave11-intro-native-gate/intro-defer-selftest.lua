local f=assert(io.open(arg[1],"rb"));local body=f:read("*a");f:close()
local function world()
 local w={queue={},log={},flags={intro_dream_done=true},ready=true,precache=0,paused=false,level_name="l01_escape",renderer=true,native=nil,actor=true}
 local function push(x)w.log[#w.log+1]=x end
 local env=setmetatable({
 db={actor={alive=function()return w.actor end}},
 level={present=function()return true end,name=function()return w.level_name end,main_input_receiver=function()return w.top end,
 add_pp_effector=function(name,id,loop)assert(name=="deadcity_wake_old.ppe" and id==2001 and not loop);push("ppe")end,
 remove_pp_effector=function(id)assert(id==2001);push("remove_ppe")end,
 add_cam_effector=function(name,id,loop,args)assert(id==3001 and not loop and args=="");push("fatigue_camera")end},
 device=function()return{precache_frame=w.precache,is_paused=function()return w.paused end}end,app_ready=function()return w.ready end,
 has_info=function(name)return w.flags[name] or false end,
 game={has_active_tutorial=function()return w.native~=nil end,active_tutorial_name=function()return w.native or "invalid" end,start_tutorial=function(name)assert(name=="intro_dream2" and not w.native);push("real_start_attempt");if not w.renderer then w.native=name;push("real_start_success") end end},
 xr_effects={disable_ui=function()assert(w.native=="intro_dream2");push("disable_ui")end,enable_ui=function()push("enable_ui")end},
 Timer={has=function(_,name)for _,e in ipairs(w.queue) do if e.name==name then return true end end return false end},
 timer=function(name,delay,params)w.queue[#w.queue+1]={name=name,delay=delay,params=params};push("timer:"..name..":"..tostring(delay))end,
 say=function()push("say")end,translate=function(s)return s end,amk={send_tip=function()push("tip")end}
 },{__index=_G})
 local function load_module()
  local copy=setmetatable({}, {__index=env})
  local chunk=assert(loadstring(body));setfenv(chunk,copy);chunk()
  env.intro_dream=copy;w.module=copy
  return copy
 end
 function w.pop()
  local e=assert(table.remove(w.queue,1));local f=assert(loadstring(e.params));setfenv(f,env);f();return e
 end
 w.reload=load_module
 w.reload()
 return w
end
local function count(w,s)local n=0 for _,v in ipairs(w.log) do if v==s then n=n+1 end end return n end
local w=world();w.precache=4
w.module.show();w.module.show()
assert(#w.queue==1 and w.queue[1].name=="op22_intro_dream_retry" and count(w,"real_start_attempt")==0 and count(w,"disable_ui")==0)
w.precache=0;w.pop();assert(#w.queue==1 and count(w,"real_start_attempt")==1 and count(w,"disable_ui")==0 and count(w,"ppe")==0)
-- The actual Timer queue survives module reload; no duplicate named retry.
w.reload();w.module.show();assert(#w.queue==1)
w.renderer=false;w.pop();assert(#w.queue==0 and w.native=="intro_dream2" and count(w,"real_start_success")==1 and count(w,"disable_ui")==1 and count(w,"ppe")==1)
assert(w.log[#w.log-2]=="real_start_success" and w.log[#w.log-1]=="disable_ui" and w.log[#w.log]=="ppe")
w.module.show();w.module.retry_show();assert(#w.queue==0 and count(w,"real_start_success")==1)
print("PASS guarded initial startup, native silent refusal, named retry persistence after module reload, exact native start+HUD+PPE once")
-- Existing unrelated sequence not replaced; exact already-active original not restarted.
w=world();w.renderer=false;w.native="other_tutorial";w.module.show();assert(#w.queue==1 and count(w,"real_start_attempt")==0)
w.native=nil;w.pop();assert(w.native=="intro_dream2" and count(w,"real_start_success")==1)
w=world();w.native="intro_dream2";w.module.show();assert(#w.queue==0 and count(w,"real_start_attempt")==0 and count(w,"disable_ui")==0)
w=world();w.level_name="peshera";w.module.show();assert(#w.queue==0 and count(w,"real_start_attempt")==0)
w=world();w.actor=false;w.module.show();assert(#w.queue==0 and count(w,"real_start_attempt")==0)
w=world();w.module.show();assert(#w.queue==1);w.flags.zvezdochet_talk_start=true;w.renderer=false;w.pop();assert(#w.queue==0 and count(w,"disable_ui")==0)
print("PASS unrelated tutorial deferred, exact active intro not restarted, wrong level/dead actor/stale postquest retry no mutation")
-- Synthetic native stop event, never invoked by patched production retry.
w=world();w.renderer=false;w.module.show();w.native=nil;w.module.on_stop()
assert(w.queue[1].name=="run" and w.queue[1].delay==3.5 and w.queue[1].params=="intro_dream.on_stop2()")
w.pop();assert(w.queue[1].delay==3 and w.queue[1].params=="intro_dream.on_stop3()")
w.pop();assert(w.queue[1].delay==23 and w.queue[1].params=="intro_dream.on_stop4()")
w.pop();assert(count(w,"enable_ui")==1 and count(w,"fatigue_camera")==1 and count(w,"tip")==1 and #w.queue==0)
print("PASS unchanged original native-stop chain 3.5+3+23 and actual enable function only when synthetic engine stop event occurs.")
