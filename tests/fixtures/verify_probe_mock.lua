-- Standalone probe logic smoke test; not an engine/game test.
assert(loadfile(arg[1]))()
callback = {on_before_actor_change_level = 1, on_after_fail_actor_change_level = 2}
local obj = {}
function obj:set_callback_ex(k, f, self) self = self or false; self_ex = self; self_f = f end
function obj:set_callback(k, f, self) self = self or false; fail_self = self; fail_f = f end
function obj:enemys_see_actor() return {0, 7, 65535} end
local b = {object=obj, on_before_actor_change_level=function() return true end, on_after_fail_actor_change_level=function() end}
local function vec() return {x=1,y=2,z=3} end
local function fire()
    local allowed=true
    if self_f then
        if self_ex then allowed=self_f(self_ex, 9, 10, vec(), vec(), vec(), vec())
        else allowed=self_f(9, 10, vec(), vec(), vec(), vec()) end
    end
    if not allowed and fail_f then
        if fail_self then fail_f(fail_self, 9, 10, vec(), vec(), vec(), vec())
        else fail_f(9, 10, vec(), vec(), vec(), vec()) end
    end
    return allowed
end
install(b, false, true, false)
assert(not fire()); local n,m=counts(); assert(n==1 and m==1)
set_allowed(true); assert(fire()); n,m=counts(); assert(n==2 and m==1)
clear_before(true); assert(fire()); n,m=counts(); assert(n==2 and m==1)
restore(); assert(self_f==b.on_before_actor_change_level and fail_f==b.on_after_fail_actor_change_level)
install(b, false, false, true); assert(not fire()); n,m=counts(); assert(n==1 and m==1)
clear_before(false); assert(fire()); n,m=counts(); assert(n==1 and m==1)
restore(); assert(#visibility_ids(obj)==3)
print("MOCK_PROBE_PASS")
