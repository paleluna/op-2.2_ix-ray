local function a61b_checked_iterate(owner,fn)
 local err=nil
 owner:iterate_inventory(function(_,o)local ok,why=pcall(fn,o);if not ok and not err then err=tostring(why)end;return false end,owner)
 assert(not err,"native inventory callback failed: "..tostring(err))
end
local owner={iterate_inventory=function(_,fn,_)for i=1,3 do pcall(fn,nil,i)end end};local n=0;a61b_checked_iterate(owner,function(o)n=n+o end);assert(n==6);local ok,why=pcall(a61b_checked_iterate,owner,function(o)if o==2 then error("native swallowed this")end end);assert(not ok and tostring(why):find("native swallowed this",1,true))
