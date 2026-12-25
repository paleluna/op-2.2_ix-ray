local S={ids={}};local sections={pos="bread",neg="akkumulytor"};local EXPECTED={[1]="old"};local db={actor={id=function()return 0 end}}
local function finite(x)return type(x)=="number" and x==x and math.abs(x)<math.huge end
local function latch_created(o,k,i)
 local n=o.id;assert(sections[k] and finite(n) and n==math.floor(n) and n>=0 and n<65535 and n~=db.actor:id() and not i[n] and not EXPECTED[n] and n~=S.ids.pos and n~=S.ids.neg,"actual synthetic ID invalid/old/duplicate")
 S.ids[k]=n;return n
end

local n=latch_created({id=1194},"pos",{[1]=true});assert(n==1194 and S.ids.pos==1194)
-- Returned CSE_Abstract need not have story_id; latch precedes any subsequent custody assertion.
assert(not pcall(function()local o={id=1195};latch_created(o,"neg",{});assert(o.parent_id==0)end) and S.ids.neg==1195)
for _,n in ipairs({0,1,1194,1195,65535,-1,0/0,1.5})do assert(not pcall(latch_created,{id=n},"neg",{}))end
assert(not pcall(latch_created,{id=541},"neg",{[541]=true}))
assert(not pcall(latch_created,{},"neg",{}))
print("A65B_EXACT_EARLY_SYNTHETIC_ID_LATCH_MODEL_PASS")
