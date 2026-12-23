local f=assert(io.open(arg[1],"rb"));local body=f:read("*a");f:close()
body=body:gsub("__OP22_TAG__","mocktag"):gsub("__OP22_TOKEN__","mocktoken"):gsub("__OP22_DELAY__","1000"):gsub("__OP22_HOLD__","5000"):gsub("__OP22_CAPTURE__","true")
local function run(opt)
 local time,frame=0,0;local evidence="";local sets,captures={},{};local top=nil
 local actor={alive=function()return true end,id=function()return 37 end};local hud={SetCustomText=function(_,s)sets[#sets+1]=s end}
 local io_mock={open=function(path,mode)
  if path:find("%.gate$") then
   assert(mode=="r")
   if opt.no_gate or time<10000 then return nil end
   return {read=function()return opt.bad_gate and "wrong" or "OP22_NATIVE_HUD_SESSION=mocktoken:SYNC_OK" end,close=function()end}
  end
  assert(path=="_appdata_ixray_/op22_native_hud_mocktag.probe" and mode=="a+")
  return {seek=function()end,read=function()return evidence:match("^([^\n]+)")end,write=function(_,s)evidence=evidence..s end,flush=function()end,close=function()end}
 end}
 local env=setmetatable({db={actor=actor},level={present=function()return true end,main_input_receiver=function()return top end,is_ui_shown=function()return not opt.hidden end,name=function()return "l01_escape" end},get_hud=function()return hud end,log=function()end,time_global=function()return time end,device=function()return {frame=frame}end,io=io_mock,os={time=function()return 100000+math.floor(time/1000)end},get_console=function()return {execute=function(_,cmd)
  local n=#sets;assert(time>=11000 and n>=1 and n<=3)
  assert(cmd=="screenshot op22_native_hud_mocktag_"..({"SAMPLE","REPLACE","CLEAR"})[n]);if opt.capture_fail==n then error("mock screenshot failure") end
  captures[#captures+1]=n
 end}end},{__index=_G})
 local chunk=assert(loadstring(body));setfenv(chunk,env);chunk()
 for n=1,520 do
  time=time+250;frame=frame+5
  if opt.interrupt and #captures>=1 then top={} end
  env.tick(actor)
  if evidence:find("NATIVE_HUD_DONE",1,true) then break end
 end
 assert(evidence:find("NATIVE_HUD_DONE",1,true),evidence);return evidence,sets,captures
end
local e,s,c=run({});assert(e:find("PASS NATIVE_HUD_DONE sets=3 capture_requests=3",1,true));assert(s[1]=="OP22 HUD mocktag sample 100% literal" and s[2]=="OP22 HUD mocktag replacement 100% literal" and s[3]=="");assert(#c==3)
e,s,c=run({no_gate=true});assert(#s==0 and #c==0 and e:find("sync_gate_timeout",1,true))
e,s,c=run({bad_gate=true});assert(#s==0 and #c==0 and e:find("sync_gate_timeout",1,true))
e,s,c=run({hidden=true});assert(#s==0 and #c==0 and e:find("ordinary_world_unavailable",1,true))
e,s,c=run({interrupt=true});assert(#s==1 and #c==1 and e:find("CLEANUP_PENDING",1,true) and not e:find("PASS NATIVE_HUD_DONE",1,true))
e,s,c=run({capture_fail=2});assert(#s==3 and #c==2 and s[3]=="" and e:find("CAPTURE_REQUEST_FAILED",1,true) and not e:find("PASS NATIVE_HUD_DONE",1,true))
print("PASS: native HUD render-only mock sync/wrong token/hidden gate, exact sample replacement clear, external UI no overwrite, capture failure partial")
