local function checked_inventory(owner,callback)
 local fail=nil;local count=0
 local ok,why=pcall(function()
  owner:iterate_inventory(function(_,o)
   if fail then return false end
   local yes,err=pcall(function()
    count=count+1;assert(count<=2048 and o and type(o.id)=="function","inventory iterator object/bound")
    callback(o)
   end)
   if not yes then fail=tostring(err) end
   return false
  end,owner)
 end)
 assert(ok and not fail,"native iterator fail-closed "..tostring(fail or why))
end

local n=0
local function owner(rows) return {iterate_inventory=function(self,cb,context) for _,v in ipairs(rows) do pcall(cb,context,v) end end} end
local function obj(i) return {id=function()return i end} end
local o=owner({obj(1),obj(2)})
checked_inventory(o,function(v)n=n+v:id()end);assert(n==3)
assert(not pcall(checked_inventory,o,function(v)if v:id()==1 then error("swallowed native callback failure")end end))
local seen={};assert(not pcall(checked_inventory,owner({obj(1),obj(1)}),function(v)assert(not seen[v:id()]);seen[v:id()]=true end))
assert(not pcall(checked_inventory,owner({{}}),function()end))
assert(not pcall(checked_inventory,{iterate_inventory=function()error("native fail")end},function()end))
local rows={};for i=1,2049 do rows[i]=obj(i)end;assert(not pcall(checked_inventory,owner(rows),function()end))
