local function finite(x)return type(x)=="number" and x==x and math.abs(x)<math.huge end
local function verified_dead(o)local ok,alive,hp=pcall(function()return o:alive(),o.health end);return ok and alive==false and finite(hp) and hp<=0 end
local function latch_scan()
 local r,err={},nil
 local function put(x)local ok,why=pcall(function()assert(x,"native item missing");local i=x:id();assert(type(i)=="number" and i==math.floor(i) and i>=0 and i<65535 and not r[i],"duplicate/invalid actual native ID");r[i]=x end);if not ok and not err then err=tostring(why)end end
 local function done()assert(not err,"native iterator callback failed: "..tostring(err));return r end
 return put,done
end
local function inv(a)local put,done=latch_scan();a:iterate_inventory(function(dummy,x)put(x);return false end,a);return done()end
local function place_scan(a,which)local put,done=latch_scan();a[which](a,function(x)put(x)end);return done()end
local function item(i)return {id=function()return i end}end
assert(verified_dead({alive=function()return false end,health=0}))
for _,o in ipairs({{alive=function()return true end,health=0},{alive=function()return false end,health=0/0},{alive=function()return false end,health=1},{alive=function()error("unreadable")end,health=0},{health=0}})do assert(not verified_dead(o))end
local function owner(list)
 local o={}
 function o:iterate_inventory(cb,ctx)for _,obj in ipairs(list)do pcall(cb,ctx,obj)end end
 function o:iterate_ruck(cb)for _,obj in ipairs(list)do pcall(cb,obj)end end
 function o:iterate_belt(cb)for _,obj in ipairs(list)do pcall(cb,obj)end end
 return o
end
local a=owner({item(1),item(2)});assert(inv(a)[2] and place_scan(a,"iterate_ruck")[1] and place_scan(a,"iterate_belt")[2])
for _,bad in ipairs({{item(1),item(1)},{item(1),item(0/0)},{item(65535)},{item(-1)},{{id=function()error("swallow")end}}})do local b=owner(bad);assert(not pcall(inv,b));assert(not pcall(place_scan,b,"iterate_ruck"));assert(not pcall(place_scan,b,"iterate_belt"))end
print("A65_EXACT_CORPSE_AND_ITERATOR_MODEL_PASS")
