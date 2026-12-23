local f=assert(io.open(arg[1],"rb"));local body=f:read("*a");f:close()
body=body:gsub("__OP22_TAG__","mocktag"):gsub("__OP22_TOKEN__","mocktoken"):gsub("__OP22_DELAY__","1000"):gsub("__OP22_HOLD__","5000"):gsub("__OP22_CAPTURE__","true")
local function run(opt)
 local time,frame=0,0;local evidence="";local presses,releases,captures=0,0,0;local talking=false;local top=nil
 local npc={id=function()return 42 end,alive=function()return not opt.dead end,is_talking=function()return false end,is_talk_enabled=function()return not opt.disabled end,position=function()return {x=opt.center or 1.5,y=0,z=0} end}
 local actor={id=function()return 1 end,alive=function()return true end,position=function()return {x=0,y=0,z=0}end,is_talking=function()return talking end,get_talk_partner=function()return opt.other_partner and {id=function()return 999 end} or npc end}
 local widget={IsShown=function()return true end}
 local dialog={IsShown=function()return true end,FindWindow=function(_,name) if name=="----CUITalkDialogWnd" or name=="---UIQuestionsList" or name=="---UIAnswersList" then return widget end end}
 local function begin_talk() talking=true;top=dialog end
 local prompt_expected=string.char(0xC3).." speak (Use)"
 local prompt={IsShown=function()return not opt.hidden_prompt end,GetText=function() return opt.wrong_prompt and "Trade" or string.char(0xC3).." speak (F)" end}
 local hud={UIStaticQuickHelp=prompt}
 local io_mock={open=function(path,mode)
  if path:find("%.gate$") then if opt.no_gate or time<10000 then return nil end; return {read=function()return "OP22_ZVEZ_TALK_SESSION=mocktoken:SYNC_OK" end,close=function()end} end
  assert(path=="_appdata_ixray_/op22_zvez_talk_mocktag.probe" and mode=="a+");return {seek=function()end,read=function()return evidence:match("^([^\n]+)")end,write=function(_,s)evidence=evidence..s end,flush=function()end,close=function()end}
 end}
 local env=setmetatable({db={actor=actor},server_object=function(name)assert(name=="esc_zvezdochet");if not opt.no_npc then return {id=42} end end,has_info=function()return opt.flag or false end,
 level={present=function()return true end,name=function()return "l01_escape" end,main_input_receiver=function()return top end,is_ui_shown=function()return true end,
 object_by_id=function(id)assert(id==42);if not opt.offline then return npc end end,get_target_obj=function()if opt.no_ray then return nil elseif opt.wrong_target then return {id=function()return 99 end} else return npc end end,get_target_dist=function()return opt.ray or 1.2 end,
 is_block_action=function()return opt.blocked or false end,press_action=function(dik)assert(dik==33 and presses==0 and not top);presses=presses+1;if not opt.refuse then begin_talk()end end,release_action=function(dik)assert(dik==33);releases=releases+1 end},
 ActorMenu={get_maingame=function()return hud end},game={translate_string=function(s)assert(s=="character_use");return prompt_expected end},key_bindings={kUSE=55},any_binded_key_for_action_pressed_c=function()return opt.held or false end,bind_to_dik=function(action,slot)assert(action==55);return 33 end,dik_to_bind=function(dik)return opt.wrong_bind and 999 or 55 end,key_state=function()return false end,
 io=io_mock,log=function()end,time_global=function()return time end,device=function()return {frame=frame}end,os={time=function()return 100000+math.floor(time/1000)end},get_console=function()return {execute=function(_,cmd)assert(talking and top==dialog and cmd=="screenshot op22_zvez_talk_mocktag_OPEN");captures=captures+1 end}end},{__index=_G})
 local chunk=assert(loadstring(body:gsub("__OP22_ALLOW_USE__",opt.observe_only and "false" or "true")));setfenv(chunk,env);chunk()
 for n=1,520 do time=time+250;frame=frame+5
  if opt.manual and time>=15000 and not talking then begin_talk() end
  env.tick(actor);if evidence:find("NATIVE_TALK_DONE",1,true) then break end
 end
 assert(evidence:find("NATIVE_TALK_DONE",1,true),evidence);return evidence,presses,releases,captures
end
local e,p,r,c=run({});assert(p==1 and r==1 and c==1 and e:find("PASS NATIVE_TALK_DONE",1,true),e);assert(e:find("\\xC3",1,true))
for _,opt in ipairs({{dead=true},{disabled=true},{center=2},{ray=2},{wrong_target=true},{no_ray=true},{wrong_prompt=true},{hidden_prompt=true},{no_npc=true},{offline=true},{flag=true},{blocked=true},{held=true},{wrong_bind=true},{no_gate=true},{observe_only=true}}) do
 e,p,r,c=run(opt);assert(p==0 and r==0 and c==0 and not e:find("PASS NATIVE_TALK_DONE",1,true),e)
end
e,p,r,c=run({refuse=true});assert(p==1 and r==1 and c==0 and e:find("native_use_not_accepted; no_retry",1,true),e)
e,p,r,c=run({observe_only=true,manual=true});assert(p==0 and r==0 and c==1 and e:find("PASS NATIVE_TALK_DONE",1,true) and e:find("manual=true",1,true),e)
e,p,r,c=run({other_partner=true});assert(p==1 and r==1 and c==0 and not e:find("PASS NATIVE_TALK_DONE",1,true),e)
print("PASS: one physical-equivalent down/up, 16 guard rejection scenarios no input, refusal no retry, read-only manual actual partner, wrong partner no capture; no game run")
