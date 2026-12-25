local S={diag_enabled=true}
local APP="mock"
local lines={}
function guard()return true end
function device()return {frame=10}end
function server_object(i)return {parent_id=0}end
level={object_by_id=function(i)return {}end}
local object={id=function()return 48255 end,section=function()return "wpn_addon_scope_cmore" end,parent=function()return {id=function()return 0 end}end}
io={open=function()return {write=function(_,x)lines[#lines+1]=x end,close=function()end}end}
-- Diagnostic-only observer: bounded file trace, original game callbacks and crash command unchanged.
function diag(tag,obj,extra)
 if not S.diag_enabled or S.diag_busy then return end
 S.diag_per=S.diag_per or {};S.diag_total=S.diag_total or 0
 if (S.diag_per[tag] or 0)>=3 or S.diag_total>=64 then return end
 S.diag_busy=true
 local ok=pcall(function()
  if not guard() then return end
  S.diag_per[tag]=(S.diag_per[tag] or 0)+1;S.diag_total=S.diag_total+1
  local function value(f)local good,x=pcall(f);if not good then return "<read_error>"end;return tostring(x)end
  local function safe_text(x,n)return tostring(x or ""):gsub("[\r\n]+"," | "):sub(1,n)end
  local ident=nil;local sec="<none>";local parent_client="<none>";local parent_server="<none>";local server_exists="<none>";local client_exists="<none>"
  if obj then
   local good,i=pcall(function()return obj:id()end);if good and type(i)=="number" then ident=i end
   sec=value(function()return obj:section()end)
   parent_client=value(function()local p=obj:parent();return p and p:id() or 65535 end)
  end
  if ident then
   server_exists=value(function()return server_object(ident)~=nil end)
   parent_server=value(function()local o=server_object(ident);return o and o.parent_id or "absent" end)
   client_exists=value(function()return level.object_by_id(ident)~=nil end)
  end
  local tb=value(function()return debug.traceback("",2)end)
  local f=assert(io.open(APP.."/op22_a62c_abort_diag.probe","a"))
  f:write("A62C_DIAG tag="..safe_text(tag,100).." count="..S.diag_per[tag].." total="..S.diag_total.." frame="..value(function()return device().frame end).." id="..tostring(ident).." sec="..safe_text(sec,150).." client_parent="..safe_text(parent_client,80).." server_exists="..server_exists.." server_parent="..parent_server.." client_exists="..client_exists.." extra="..safe_text(extra,1200).." trace="..safe_text(tb,2400).."\n")
  f:close()
 end)
 S.diag_busy=false
 -- Deliberately swallow observer-only failure; it must not change authored callback/crash behavior.
end

for i=1,136 do diag("original_abort",object,"known reason")end
assert(#lines==3 and S.diag_per.original_abort==3 and lines[1]:find("id=48255",1,true) and lines[1]:find("server_parent=0",1,true) and lines[1]:find("known reason",1,true))
io.open=function()error("observer denied")end
assert(pcall(diag,"observer_fail",object,"x") and not S.diag_busy)
