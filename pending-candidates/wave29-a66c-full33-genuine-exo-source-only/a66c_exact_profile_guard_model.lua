
local H,I,HC,IC,HE,IE="default_hud","default_medium","default_hud","default_medium",true,true
local function obj(n,e)return {enabled=function()return e end,current=function()return {get_name=function()return n end}end}end
function get_multihuds()return obj(H,HE)end
function get_multiinvs()return obj(I,IE)end
function get_console()return {get_string=function(_,k)return k=="g_current_hud" and HC or IC end}end
local function a66_profile_ready()
 local h,i=get_multihuds(),get_multiinvs();local c=get_console()
 assert(h and i and h:enabled() and i:enabled() and h:current() and i:current() and h:current():get_name()=="default_hud" and i:current():get_name()=="default_medium" and c:get_string("g_current_hud")=="default_hud" and c:get_string("g_current_inventory")=="default_medium","actual default_hud/default_medium profile mismatch")
 return true
end

assert(a66_profile_ready())
I="default";assert(not pcall(a66_profile_ready));I="default_medium"
IC="project_x_medium";assert(not pcall(a66_profile_ready));IC="default_medium"
HE=false;assert(not pcall(a66_profile_ready));HE=true
H="cop";assert(not pcall(a66_profile_ready));H="default_hud"
assert(a66_profile_ready())
print("A66C_PROFILE_GUARD_MODEL_PASS exact selected manager and console plus disabled/mismatch refusals")
