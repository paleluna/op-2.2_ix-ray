local f=assert(io.open(arg[1],"rb"));local body=f:read("*a");f:close()
body=body:gsub("__OP22_TAG__","mocktag"):gsub("__OP22_TOKEN__","mocktoken"):gsub("__OP22_DELAY__","1000"):gsub("__OP22_HOLD__","5000"):gsub("__OP22_CAPTURE__","true"):gsub("__OP22_ALLOW_USE__","true"):gsub("__OP22_ALLOW_APPROACH__","true"):gsub("__OP22_ALLOW_QUEST_KEYS__","true")
local function run(opt)
 local time,frame=0,0;local evidence="";local passive="";local phrase_count=0;local qcaptures=0;local qreleases=0;local quest_flag=false;local nav_down,nav_up,nav_holds,uses,releases,captures=0,0,0,0,0,0;local active=nil;local talking=false;local top=nil
 local ap={x=opt.outside and 93 or 79.3192,y=-.0741,z=462.9201};local np={x=77.9031,y=-.3102,z=467.3354}
 local yaw=opt.yaw or 1.57;local pitch=opt.pitch or 0
 local names={"kLEFT","kRIGHT","kUP","kDOWN","kFWD","kBACK","kL_STRAFE","kR_STRAFE","kUSE","kJUMP","kACCEL","kCROUCH"}
 local binds,lookup={},{}
 for i,n in ipairs(names) do binds[n]=i;lookup[100+i]=n end
 local npc={id=function()return 42 end,alive=function()return true end,is_talking=function()return false end,is_talk_enabled=function()return true end,position=function()return np end,center=function()return {x=np.x,y=np.y+1,z=np.z} end}
 local actor={id=function()return 1 end,alive=function()return true end,position=function()return ap end,is_talking=function()return talking end,get_talk_partner=function()return npc end}
 local binder={object=actor};actor.has_info=function(_,s)return s=="zvezdochet_talk_start" and quest_flag or false end;actor.get_task=function(_,s)if quest_flag and s=="storyline_eliminate_gunslinger" then return {get_objectives_cnt=function()return 3 end,get_objective=function(_,i)return {get_state=function()return 1 end} end} end end;actor.iterate_inventory=function(_,cb,owner)if quest_flag then cb(owner,{section=function()return "medkit" end});cb(owner,{section=function()return "wpn_pm" end})end end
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
  if path:find("%.observe$") then return {write=function(_,s)passive=passive..s end,close=function()end} end
  local step=path:match("_quest_(%d+)%.cmd$")
  if step then
   if opt.no_review or not evidence:find("QUEST_UI_CAPTURE step="..step.." ",1,true) then return nil end
   local token=opt.wrong_token and "wrong" or "mocktoken"
   local content="OP22_ZVEZ_TALK_SESSION="..token..":QUEST_STEP="..step..":KEY=1:SHOT="..string.rep("a",64).."\n"
   return {read=function()return content end,close=function()end}
  end
  if path:find("%.gate$") then if opt.no_gate or time<10000 then return nil end; return {read=function()return "OP22_ZVEZ_TALK_SESSION=mocktoken:SYNC_OK" end,close=function()end} end
  assert(path=="_appdata_ixray_/op22_zvez_talk_mocktag.probe" and mode=="a+");return {seek=function()end,read=function()return evidence:match("^([^\n]+)")end,write=function(_,s)evidence=evidence..s end,flush=function()end,close=function()end}
 end}
 local function noinput(a) return opt.held and a==binds.kFWD or false end
 local env=setmetatable({db={actor=actor},server_object=function(name)if name=="esc_zvezdochet" then return {id=42,section_name=function()return "stalker" end} end end,has_info=function(s)return s=="zvezdochet_talk_start" and quest_flag or false end,story_object=function()return nil end,task={in_progress=1,completed=2,fail=3},DIK_keys={DIK_1=201},app_ready=function()return true end,
 level={present=function()return true end,name=function()return "l01_escape" end,main_input_receiver=function()if opt.menu or (opt.interrupt and time>12500) then return dialog else return top end end,is_ui_shown=function()return true end,
 object_by_id=function(id)assert(id==42);return npc end,get_target_obj=function()if qualify() then return npc end end,get_target_dist=function()if qualify() then return center()-.3 elseif opt.obstacle then return .5 else return 10 end end,
 is_block_action=function(action)return opt.blocked and action==binds.kRIGHT or false end,
 press_action=function(dik)
   if dik==201 then assert(talking and top==dialog and not active);phrase_count=phrase_count+1;if phrase_count==7 then quest_flag=true;talking=false;top=nil end;return end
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
   if dik==201 then qreleases=qreleases+1;return end
   if lookup[dik]=="kUSE" then assert(uses==1);releases=releases+1
   else assert(active==dik);active=nil;nav_up=nav_up+1 end
 end},
 ActorMenu={get_maingame=function()return hud end},game={translate_string=function(s)assert(s=="character_use");return "Talk (Use)" end,has_active_tutorial=function()return false end,active_tutorial_name=function()return nil end},key_bindings=binds,any_binded_key_for_action_pressed_c=noinput,bind_to_dik=function(action,slot)return 100+action end,dik_to_bind=function(dik)return dik-100 end,key_state=function()return false end,
 io=io_mock,log=function()end,time_global=function()return time end,device=function()return {frame=frame,precache_frame=0,is_paused=function()return false end,cam_pos={x=ap.x,y=ap.y+1.6,z=ap.z},cam_dir={x=math.sin(yaw)*math.cos(pitch),y=math.sin(pitch),z=math.cos(yaw)*math.cos(pitch)},cam_right={x=math.cos(yaw),y=0,z=-math.sin(yaw)}}end,os={time=function()return 100000+math.floor(time/1000)end},get_console=function()return {execute=function(_,cmd)assert(talking and top==dialog);if cmd=="screenshot op22_zvez_talk_mocktag_OPEN" then captures=captures+1 elseif cmd:match("^screenshot op22_zvez_talk_mocktag_QUEST_%d+$") then qcaptures=qcaptures+1 else error("unexpected screenshot "..cmd) end end}end},{__index=_G})
 local chunk=assert(loadstring(body));setfenv(chunk,env);chunk()
 for n=1,13000 do time=time+25;frame=frame+1
  env.tick(actor,binder);if evidence:find("QUEST_INPUT_FINISHED",1,true) or evidence:find("QUEST_INPUT_STOP",1,true) then for _=1,100 do time=time+25;frame=frame+1;env.tick(actor,binder)end;break end
 end
 assert(evidence:find("NATIVE_TALK_DONE",1,true),evidence)
 assert(nav_down==nav_up and active==nil,"unreleased native input")
 return evidence,nav_down,nav_holds,uses,releases,captures,phrase_count,qcaptures,qreleases,passive
end

local e,n,h,u,r,c,phrases,shots,rels,passive=run({})
assert(n>0 and u==1 and r==1 and c==1 and phrases==7 and shots==7 and rels==7 and e:find("QUEST_INPUT_FINISHED observed_original_flag=true",1,true),e)
assert(passive:find("info.zvezdochet_talk_start=false",1,true) and passive:find("info.zvezdochet_talk_start=true",1,true) and passive:find("task.storyline_eliminate_gunslinger=present objectives=3",1,true) and passive:find("item.medkit=1",1,true) and passive:find("item.wpn_pm=1",1,true),passive)
print("PASS simulated reviewed numbered input sequence and passive before/after flags/task/items",phrases,shots,rels)
e,n,h,u,r,c,phrases,shots,rels,passive=run({no_review=true});assert(phrases==0 and rels==0 and shots==1 and e:find("QUEST_INPUT_STOP reason=step_timeout",1,true),e)
e,n,h,u,r,c,phrases,shots,rels,passive=run({wrong_token=true});assert(phrases==0 and rels==0 and shots==1 and e:find("QUEST_INPUT_STOP reason=command_session_step_mismatch",1,true),e)
print("PASS no review and wrong session fail closed without numbered input")
