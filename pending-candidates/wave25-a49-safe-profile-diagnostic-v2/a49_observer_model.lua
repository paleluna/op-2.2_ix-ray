local lines={};local reads=0;local allow=true
op22_a34_autopause={guard=function()return allow end};io={open=function()return {write=function(_,s)lines[#lines+1]=s end,close=function()end}end};clsid={actor=1,script_stalker=2};db={actor={id=function()return 0 end,clsid=function()return 1 end}}
local function obj(id,name,sec,cls,profile)return {id=id,name=function()return name end,section_name=function()return sec end,clsid=function()return cls end,profile_name=profile}end
local actor=obj(0,"","actor",1,nil);local lookup_objects={[0]=actor};server_object=function(i)return lookup_objects[i] end
local trader=obj(5297,"esc_trader","m_trader",2,function()reads=reads+1;return "escape_trader"end)
lookup_objects[5297]=trader
local alt={};alife=function()return {object=function(_,i,b) assert(b==true);return lookup_objects[i]end}end
level={object_by_id=function(i)if i==5297 then error("client lookup test")end;return {id=function()return i end,section=function()return "actor"end,name=function()return "client_actor"end,clsid=function()return 1 end,profile_name=function()reads=reads+1 end}end}
-- A49 passive diagnostic only. No profile invocation, setter, creation, or change to original branch.
local APP="_appdata_ixray_wave25_safestorage_a49b"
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
  local function compare(label,get,client)
   local pass,desc=pcall(function()
    local q=get();if not q then return "present=false" end
    local qid=client and q:id() or q.id
    local sec=client and q:section() or q:section_name()
    return string.format("present=true id=%s name=%q section=%q clsid=%s profile_type=%s same_native_id=%s",tostring(qid),tostring(q:name()),tostring(sec),tostring(q:clsid()),type(q.profile_name),tostring(qid==o.id))
   end)
   emit("PROFILE_POINTER_COMPARE source="..source.." candidate_id="..o.id.." lookup="..label.." "..(pass and desc or "lookup_error="..tostring(desc):gsub("[\r\n]"," ")))
  end
  compare("server_object",function()return server_object(o.id)end,false)
  compare("alife_object_true",function()return alife():object(o.id,true)end,false)
  compare("client_object",function()return level.object_by_id(o.id)end,true)
  seen[k]=true
 end)
 if not ok then pcall(emit,"A49_OBSERVER_ERROR "..tostring(why):gsub("[\r\n]"," "))end
end
observe(actor,"fixture");assert(#lines==4 and lines[1]:find("profile_type=nil",1,true) and lines[1]:find("same_actor=true",1,true));assert(lines[2]:find("lookup=server_object",1,true) and lines[2]:find("profile_type=nil",1,true));assert(lines[3]:find("lookup=alife_object_true",1,true) and lines[3]:find("same_native_id=true",1,true));assert(lines[4]:find("lookup=client_object",1,true) and lines[4]:find("profile_type=function",1,true));observe(actor,"fixture");assert(#lines==4);observe(actor,"original");assert(#lines==8);observe(trader,"original");assert(#lines==12 and lines[9]:find("profile_type=function",1,true) and lines[9]:find("same_actor=false",1,true));assert(lines[12]:find("lookup_error",1,true));assert(reads==0);allow=false;observe(trader,"fixture");assert(#lines==12);allow=true;observe(nil,"fixture");assert(#lines==13 and lines[13]:find("A49_OBSERVER_ERROR",1,true));assert(reads==0)
