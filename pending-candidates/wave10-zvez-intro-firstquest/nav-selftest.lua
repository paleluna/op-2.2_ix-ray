local f=assert(io.open(arg[1],"rb"));local body=f:read("*a");f:close()
body=body:gsub("__OP22_TAG__","mocktag"):gsub("__OP22_TOKEN__","mocktoken"):gsub("__OP22_DELAY__","1000"):gsub("__OP22_HOLD__","5000"):gsub("__OP22_CAPTURE__","true"):gsub("__OP22_ALLOW_USE__","true"):gsub("__OP22_ALLOW_APPROACH__","true"):gsub("__OP22_ALLOW_QUEST_KEYS__","false")
local function run(opt)
 local time,frame=0,0;local evidence="";local nav_down,nav_up,nav_holds,uses,releases,captures=0,0,0,0,0,0;local active=nil;local talking=false;local top=nil
 local ap={x=opt.outside and 93 or 79.3192,y=-.0741,z=462.9201};local np={x=77.9031,y=-.3102,z=467.3354}
 local yaw=opt.yaw or 1.57;local pitch=opt.pitch or 0
 local names={"kLEFT","kRIGHT","kUP","kDOWN","kFWD","kBACK","kL_STRAFE","kR_STRAFE","kUSE","kJUMP","kACCEL","kCROUCH"}
 local binds,lookup={},{}
 for i,n in ipairs(names) do binds[n]=i;lookup[100+i]=n end
 local npc={id=function()return 42 end,alive=function()return true end,is_talking=function()return false end,is_talk_enabled=function()return true end,position=function()return np end,center=function()return {x=np.x,y=np.y+1,z=np.z} end}
 local actor={id=function()return 1 end,alive=function()return true end,position=function()return ap end,is_talking=function()return talking end,get_talk_partner=function()return npc end}
 local widget={IsShown=function()return true end}
 local dialog={IsShown=function()return true end,FindWindow=function(_,name) if name=="----CUITalkDialogWnd" or name=="---UIQuestionsList" or name=="---UIAnswersList" then return widget end end}
 local function center()return math.sqrt((np.x-ap.x)^2+(np.y-ap.y)^2+(np.z-ap.z)^2)end
 local function qualify()
   local x,z=np.x-ap.x,np.z-ap.z
   local y=np.y+1-(ap.y+1.6);local planar=math.sqrt(x*x+z*z)
   local target_yaw=math.atan2(x,z)
   local delta=(target_yaw-yaw+math.pi)%(2*math.pi)-math.pi
   local delta_pitch=math.atan2(y,planar)-pitch
   return math.abs(delta)<.10 and math.abs(delta_pitch)<.13
 end
 local prompt={IsShown=function()return qualify() and center()<2 end,GetText=function() return "Talk (F)" end}
 local hud={UIStaticQuickHelp=prompt}
 local io_mock={open=function(path,mode)
  if path:find("%.gate$") then if opt.no_gate or time<10000 then return nil end; return {read=function()return "OP22_ZVEZ_TALK_SESSION=mocktoken:SYNC_OK" end,close=function()end} end
  assert(path=="_appdata_ixray_/op22_zvez_talk_mocktag.probe" and mode=="a+");return {seek=function()end,read=function()return evidence:match("^([^\n]+)")end,write=function(_,s)evidence=evidence..s end,flush=function()end,close=function()end}
 end}
 local function noinput(a) return opt.held and a==binds.kFWD or false end
 local env=setmetatable({db={actor=actor},server_object=function(name)assert(name=="esc_zvezdochet");return {id=42} end,has_info=function()return false end,app_ready=function()return true end,
 level={present=function()return true end,name=function()return "l01_escape" end,main_input_receiver=function()if opt.menu or (opt.interrupt and time>12500) then return dialog else return top end end,is_ui_shown=function()return true end,
 object_by_id=function(id)assert(id==42);return npc end,get_target_obj=function()if qualify() then return npc end end,get_target_dist=function()if qualify() then return center()-.3 elseif opt.obstacle then return .5 else return 10 end end,
 is_block_action=function(action)return opt.blocked and action==binds.kRIGHT or false end,
 press_action=function(dik)
   local name=assert(lookup[dik])
   if name=="kUSE" then
     assert(not active and uses==0 and qualify() and center()<2 and not top);uses=uses+1
     if not opt.refuse then talking=true;top=dialog end
   else
     assert(not top and not active and not opt.held and not opt.menu,"invalid navigation press")
     assert(name=="kLEFT" or name=="kRIGHT" or name=="kUP" or name=="kDOWN" or name=="kFWD" or name=="kBACK")
     active=dik;nav_down=nav_down+1
   end
 end,
 hold_action=function(dik)
   assert(active==dik);nav_holds=nav_holds+1
   if opt.stall then return end
   local name=lookup[dik];local turn=opt.reverse and -.035 or .035
   if name=="kLEFT" then yaw=yaw-turn elseif name=="kRIGHT" then yaw=yaw+turn
   elseif name=="kUP" then pitch=pitch+turn elseif name=="kDOWN" then pitch=pitch-turn
   else
    local step=name=="kFWD" and .055 or -.055
    ap.x=ap.x+math.sin(yaw)*step;ap.z=ap.z+math.cos(yaw)*step
   end
 end,
 release_action=function(dik)
   if lookup[dik]=="kUSE" then assert(uses==1);releases=releases+1
   else assert(active==dik);active=nil;nav_up=nav_up+1 end
 end},
 ActorMenu={get_maingame=function()return hud end},game={translate_string=function(s)assert(s=="character_use");return "Talk (Use)" end,has_active_tutorial=function()return opt.menu or false end,active_tutorial_name=function()return "intro_dream2" end},key_bindings=binds,any_binded_key_for_action_pressed_c=noinput,bind_to_dik=function(action,slot)return 100+action end,dik_to_bind=function(dik)return dik-100 end,key_state=function()return false end,
 io=io_mock,log=function()end,time_global=function()return time end,device=function()return {frame=frame,precache_frame=0,is_paused=function()return false end,cam_pos={x=ap.x,y=ap.y+1.6,z=ap.z},cam_dir={x=math.sin(yaw)*math.cos(pitch),y=math.sin(pitch),z=math.cos(yaw)*math.cos(pitch)},cam_right={x=math.cos(yaw),y=0,z=-math.sin(yaw)}}end,os={time=function()return 100000+math.floor(time/1000)end},get_console=function()return {execute=function(_,cmd)assert(talking and top==dialog and cmd=="screenshot op22_zvez_talk_mocktag_OPEN");captures=captures+1 end}end},{__index=_G})
 local chunk=assert(loadstring(body));setfenv(chunk,env);chunk()
 for n=1,13000 do time=time+25;frame=frame+1
  env.tick(actor);if evidence:find("NATIVE_TALK_DONE",1,true) then break end
 end
 assert(evidence:find("NATIVE_TALK_DONE",1,true),evidence)
 assert(nav_down==nav_up and active==nil,"unreleased native input")
 return evidence,nav_down,nav_holds,uses,releases,captures
end
local e,n,h,u,r,c=run({});assert(n>0 and h>n and u==1 and r==1 and c==1 and e:find("PASS NATIVE_TALK_DONE",1,true),e)
print("PASS normal approach native key pulse counts",n,h,u,r,c)
e,n,h,u,r,c=run({yaw=-1.2});assert(n>0 and u==1 and r==1 and c==1 and e:find("PASS NATIVE_TALK_DONE",1,true),e)
e,n,h,u,r,c=run({reverse=true});assert(n>0 and u==1 and r==1 and c==1 and e:find("NAV_YAW_FEEDBACK_REVERSE",1,true) and e:find("NAV_PITCH_FEEDBACK_REVERSE",1,true),e)
for _,opt in ipairs({{outside=true},{held=true},{menu=true},{no_gate=true}}) do
 e,n,h,u,r,c=run(opt);assert(n==0 and u==0 and r==0 and c==0 and not e:find("PASS NATIVE_TALK_DONE",1,true),e)
end
for _,opt in ipairs({{stall=true},{interrupt=true},{obstacle=true}}) do
 e,n,h,u,r,c=run(opt);assert(n>=1 and u==0 and r==0 and c==0 and not e:find("PASS NATIVE_TALK_DONE",1,true),e)
end
e,n,h,u,r,c=run({refuse=true});assert(n>0 and u==1 and r==1 and c==0 and e:find("native_use_not_accepted; no_retry",1,true),e)
print("PASS simulated left/right movement, reversed measured feedback, four no-input guards, stalled/interrupted/obstructed bounded stops, use refusal no retry.")
