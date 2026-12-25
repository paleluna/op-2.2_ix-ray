local lines={};local reads=0;local allow=true
op22_a34_autopause={guard=function()return allow end};io={open=function()return {write=function(_,s)lines[#lines+1]=s end,close=function()end}end};clsid={actor=1,script_stalker=2};db={actor={id=function()return 0 end,clsid=function()return 1 end}}
local function obj(id,name,sec,cls,profile)return {id=id,name=function()return name end,section_name=function()return sec end,clsid=function()return cls end,profile_name=profile}end
local actor=obj(0,"","actor",1,nil);server_object=function(i)assert(i==0);return actor end
local trader=obj(5297,"esc_trader","m_trader",2,function()reads=reads+1;return "escape_trader"end)
-- A49 passive diagnostic only. No profile invocation, setter, creation, or change to original branch.
local APP="_appdata_ixray_wave25_safestorage_a49"
local seen={}
local function emit(s)
 local f=assert(io.open(APP.."/op22_a49_profilediag.probe","a"));f:write(s.."\n");f:close()
end
function observe(o,source)
 if not op22_a34_autopause.guard() then return end
 local ok,why=pcall(function()
  assert(source=="fixture" or source=="original","unexpected source")
  assert(o and type(o.id)=="number","no server ID")
  local k=source..":"..o.id;if seen[k] then return end
  local a=db and db.actor;local aid=a and a:id() or -1;local aidcls=a and a:clsid() or -1
  local aso=aid>=0 and server_object(aid) or nil
  local aname=aso and aso:name() or "<unavailable>"
  local asection=aso and aso:section_name() or "<unavailable>"
  local aprofile=aso and type(aso.profile_name) or "<unavailable>"
  emit(string.format("PROFILE_CANDIDATE source=%s id=%d name=%q section=%q clsid=%s class_actor=%s class_stalker=%s profile_type=%s actor_id=%s actor_name=%q actor_section=%q actor_clsid=%s actor_profile_type=%s same_actor=%s",source,o.id,tostring(o:name()),tostring(o:section_name()),tostring(o:clsid()),tostring(o:clsid()==clsid.actor),tostring(o:clsid()==clsid.script_stalker),type(o.profile_name),tostring(aid),tostring(aname),tostring(asection),tostring(aidcls),tostring(aprofile),tostring(o.id==aid)))
  seen[k]=true
 end)
 if not ok then pcall(emit,"A49_OBSERVER_ERROR "..tostring(why):gsub("[\r\n]"," "))end
end
observe(actor,"fixture");assert(#lines==1 and lines[1]:find("profile_type=nil",1,true) and lines[1]:find("same_actor=true",1,true));observe(actor,"fixture");assert(#lines==1);observe(actor,"original");assert(#lines==2 and lines[2]:find("source=original",1,true));observe(trader,"original");assert(#lines==3 and lines[3]:find("profile_type=function",1,true) and lines[3]:find("same_actor=false",1,true));assert(reads==0);allow=false;observe(trader,"fixture");assert(#lines==3);allow=true;observe(nil,"fixture");assert(#lines==4 and lines[4]:find("A49_OBSERVER_ERROR",1,true));assert(reads==0)
