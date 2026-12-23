-- Offline state-machine test only; no native UI or gameplay proof.
local f=assert(io.open(arg[1],"rb"));local body=f:read("*a");f:close()
body=body:gsub("__OP22_TAG__","mocktag"):gsub("__OP22_TOKEN__","mocktoken"):gsub("__OP22_DELAY__","1000"):gsub("__OP22_HOLD__","5000"):gsub("__OP22_CAPTURE__","true")
local names={"QUESTS","MAP","DIARY","CONTACTS","RANKING","STATISTICS","ENCYCLOPEDIA"}
local ids={"eptQuests","eptMap","eptDiary","eptContacts","eptRankingGlobal","eptActorStatistic","eptEncyclopedia"}
local rects={{55,85,913,640},{82,90,761,475},{82,90,761,475},{82,90,761,475},{82,90,761,455},{82,90,761,455},{82,90,761,455}}
local function run(opt)
 local time,frame=0,0;local evidence="";local captures={};local selects={};local show,hide=0,0;local active=1;local shown=opt.preexisting or false;local top=nil
 local actor={alive=function() return true end};local pda,tab={},{}
 local parent={IsShown=function()return true end,GetWndPos=function()return {x=opt.wrong_geom and 131 or 0,y=0} end,GetWidth=function()return 1024 end,GetHeight=function()return 768 end}
 local wnd={IsShown=function()return true end,GetParent=function()return parent end,GetWndPos=function()return {x=rects[active][1],y=rects[active][2]} end,GetWidth=function()return rects[active][3] end,GetHeight=function()return rects[active][4] end}
 function pda:IsShown() return shown end
 function pda:IsEnabled() return true end
 function pda:ShowDialog(hide_indik)
  assert(hide_indik and top==nil and not shown);show=show+1
  if opt.gated then top={external=true};shown=false else shown=true;top=self end
 end
 function pda:HideDialog() assert(top==self and shown);hide=hide+1;shown=false;top=nil end
 function pda:GetTabControl() return tab end
 function pda:GetActiveDialog() if opt.unavailable==active then return nil end return wnd end
 function pda:GetActiveSection() return ids[active] end
 function tab:IsShown() return true end
 function tab:GetTabsCount() return opt.tabs or 7 end
 function tab:GetButtonByIndex(i)
  assert(i>=0 and i<self:GetTabsCount())
  return {IsShown=function()return opt.hidden~=i+1 end,IsEnabled=function()return opt.disabled~=i+1 end}
 end
 function tab:SetNewActiveTab(i)
  assert(top==pda and shown and i<self:GetTabsCount());assert(opt.hidden~=i+1 and opt.disabled~=i+1)
  active=i+1;selects[#selects+1]=active
 end
 function tab:GetActiveIndex() return active-1 end
 function tab:GetActiveId() return ids[active] end
 local io_mock={open=function(path,mode)
  assert(path=="_appdata_ixray_/op22_native_pda_mocktag.probe" and mode=="a+")
  return {seek=function()end,read=function()return evidence:match("^([^\n]+)")end,write=function(_,s)evidence=evidence..s end,flush=function()end,close=function()end}
 end}
 local env=setmetatable({db={actor=actor},level={main_input_receiver=function()return top end},log=function()end,time_global=function()return time end,device=function()return {frame=frame} end,io=io_mock,os={time=function()return 100000+math.floor(time/1000)end},ActorMenu={get_pda_menu=function()return pda end},get_console=function()return {execute=function(_,cmd)
  assert(top==pda and shown)
  assert(cmd=="screenshot op22_native_pda_mocktag_"..names[active],cmd)
  if opt.capture_fail==active then error("mock capture failure") end
  captures[#captures+1]=active
 end}end},{__index=_G})
 local chunk=assert(loadstring(body));setfenv(chunk,env);chunk()
 for n=1,500 do
  time=time+250;frame=frame+5
  if opt.external and #captures>=2 and top==pda then top={external=true} end
  env.tick(actor)
  if evidence:find("NATIVE_PDA_DONE",1,true) then break end
 end
 assert(evidence:find("NATIVE_PDA_DONE",1,true),evidence)
 return evidence,captures,selects,show,hide
end
local e,c,s,opened,closed=run({});assert(e:find("PASS NATIVE_PDA_DONE seen=7 geometry_valid=7 captured=7 skipped=0",1,true));assert(#c==7 and #s==7 and opened==1 and closed==1)
e,c,s,opened,closed=run({wrong_geom=true});assert(e:find("PARTIAL NATIVE_PDA_DONE seen=7 geometry_valid=0 captured=7",1,true));assert(opened==1 and closed==1)
e,c,s,opened,closed=run({tabs=6,hidden=3,disabled=4,unavailable=5});assert(#c==3 and #s==4 and closed==1);assert(e:find("skipped=4",1,true));assert(not e:find("PASS NATIVE_PDA_DONE",1,true))
e,c,s,opened,closed=run({gated=true});assert(#c==0 and #s==0 and opened==1 and closed==0);assert(e:find("PDA_GATE",1,true) and not e:find("PASS NATIVE_PDA_DONE",1,true))
e,c,s,opened,closed=run({external=true});assert(#c==2 and opened==1 and closed==0);assert(e:find("CLEANUP_PENDING external_input_receiver",1,true))
e,c,s,opened,closed=run({preexisting=true});assert(opened==0 and closed==0);assert(e:find("pda_preexisting",1,true))
e,c,s,opened,closed=run({capture_fail=4});assert(#c==6 and opened==1 and closed==1);assert(e:find("CAPTURE_REQUEST_FAILED",1,true) and not e:find("PASS NATIVE_PDA_DONE",1,true))
print("PASS: native tab-state mock full sweep, geometry diff, missing/hidden/disabled/gated tabs, external receiver ownership, preexisting PDA guard, capture failure; no gameplay executed")
