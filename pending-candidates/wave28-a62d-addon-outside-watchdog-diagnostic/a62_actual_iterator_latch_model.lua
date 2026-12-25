local function checked_iterate(owner,which,fn)
 local err=nil;owner[which](owner,function(_,o)local ok,why=pcall(fn,o);if not ok and not err then err=tostring(why)end;return false end,owner);assert(not err,"native iterator callback failed: "..tostring(err))
end
local owner={iterate=function(_,fn,_)for i=1,3 do pcall(fn,nil,i)end end};local n=0;checked_iterate(owner,"iterate",function(o)n=n+o end);assert(n==6);local ok,why=pcall(checked_iterate,owner,"iterate",function(o)if o==2 then error("native swallowed this")end end);assert(not ok and tostring(why):find("native swallowed this",1,true))
