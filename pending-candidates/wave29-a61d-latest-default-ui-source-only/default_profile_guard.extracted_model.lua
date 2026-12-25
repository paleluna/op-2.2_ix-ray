local function op22_default_profile_rect(r,e)
 if not r then return false end
 local a={r.x1,r.y1,r.x2,r.y2}
 for k=1,4 do if type(a[k])~="number" or a[k]~=a[k] or math.abs(a[k]-e[k])>=.06 then return false end end
 return true
end
local function op22_default_profile_normalize(p)
 return type(p)=="string" and p:gsub("\\","/"):lower():gsub("^%./",""):gsub("/+$","") or ""
end
local function op22_default_profile_guard()
 local h=assert(get_multihuds());local i=assert(get_multiinvs())
 assert(h:enabled() and i:enabled() and h:current() and i:current(),"actual default profile manager unavailable")
 local c=assert(get_console());local hn=h:current():get_name();local inv=i:current():get_name()
 assert(hn=="default_hud" and inv=="default_medium" and c:get_string("g_current_hud")==hn and c:get_string("g_current_inventory")==inv,"actual selected Default HUD/Medium mismatch")
 local want="op22_skin/huds/default_hud/textures/ui/ui_hud";local mr={1024,0,1373,241};local fr={745,0,981,40}
 local m=assert(GetTextureInfo("ui_hud_map","ui_hud_fragBig"));local f=assert(GetTextureInfo("ui_hud_fragBig","ui_hud_map"))
 assert(op22_default_profile_normalize(m:get_file_name())==want and op22_default_profile_normalize(f:get_file_name())==want and op22_default_profile_rect(m:get_rect(),mr) and op22_default_profile_rect(f:get_rect(),fr),"actual default atlas fallback anchors invalid")
 assert(op22_default_profile_normalize(GetTextureName("ui_hud_map"))==want and op22_default_profile_rect(GetTextureRect("ui_hud_map"),mr),"actual applied Default HUD mismatch")
 return true
end
local BACK_TAG="op22_a61d_inv_back"
local function op22_default_inventory_applied(m,expected,b)
 local r=Frect();b:GetAbsoluteRect(r)
 assert(op22_default_profile_rect(r,{0,355,1024,767}),"actual Default Medium bag parent geometry mismatch")
 local back=m:FindStatic(BACK_TAG);if not back or not back:IsAlive() or not back:IsShown() or back:WindowName()~=BACK_TAG then return false end
 local p=back:GetParent();if not p or not p:IsAlive() or p:WindowName()~=expected then return false end
 local pr=Frect();p:GetAbsoluteRect(pr)
 assert(op22_default_profile_rect(pr,{0,0,1024,768}) and op22_default_profile_rect(back:GetTextureRect(),{0,234,1024,1024}),"actual Default Medium background/root geometry mismatch")
 return true
end
local want="op22_skin/huds/default_hud/textures/ui/ui_hud"
local function rr(a,b,c,d)return {x1=a,y1=b,x2=c,y2=d} end
local map=rr(1024,0,1373,241);local frag=rr(745,0,981,40)
local hud,inv,enabled,console_match="default_hud","default_medium",true,true
local missing_map,bad_direct,foreign=false,false,false
local function manager(n)return {enabled=function()return enabled end,current=function()return {get_name=function()return n end} end}end
function get_multihuds()return manager(hud)end
function get_multiinvs()return manager(inv)end
function get_console()return {get_string=function(_,k)return console_match and (k=="g_current_hud" and hud or inv) or "foreign" end}end
function GetTextureInfo(a,b)local r=(a=="ui_hud_map" and not missing_map) and map or frag;return {get_file_name=function()return foreign and "other" or want end,get_rect=function()return r end}end
function GetTextureName()return want end
function GetTextureRect()return bad_direct and frag or map end
assert(op22_default_profile_guard())
hud="cop";assert(not pcall(op22_default_profile_guard));hud="default_hud"
inv="default";assert(not pcall(op22_default_profile_guard));inv="default_medium"
enabled=false;assert(not pcall(op22_default_profile_guard));enabled=true
console_match=false;assert(not pcall(op22_default_profile_guard));console_match=true
missing_map=true;assert(not pcall(op22_default_profile_guard));missing_map=false
bad_direct=true;assert(not pcall(op22_default_profile_guard));bad_direct=false
foreign=true;assert(not pcall(op22_default_profile_guard));foreign=false
assert(op22_default_profile_guard())
local br,rootr,texr=rr(0,355,1024,767),rr(0,0,1024,768),rr(0,234,1024,1024)
local no_back,wrong_parent,bad_bag,bad_back=false,false,false,false
function Frect()return {}end
local function set(q,r)for k,v in pairs(q)do r[k]=v end end
local p={IsAlive=function()return true end,WindowName=function()return wrong_parent and "foreign" or "nonce" end,GetAbsoluteRect=function(_,r)set(rootr,r)end}
local back={IsAlive=function()return true end,IsShown=function()return true end,WindowName=function()return BACK_TAG end,GetParent=function()return p end,GetTextureRect=function()return bad_back and map or texr end}
local m={FindStatic=function(_,k)if not no_back and k==BACK_TAG then return back end end}
local b={GetAbsoluteRect=function(_,r)set(bad_bag and map or br,r)end}
assert(op22_default_inventory_applied(m,"nonce",b))
no_back=true;assert(op22_default_inventory_applied(m,"nonce",b)==false);no_back=false
wrong_parent=true;assert(op22_default_inventory_applied(m,"nonce",b)==false);wrong_parent=false
bad_bag=true;assert(not pcall(op22_default_inventory_applied,m,"nonce",b));bad_bag=false
bad_back=true;assert(not pcall(op22_default_inventory_applied,m,"nonce",b));bad_back=false
assert(op22_default_inventory_applied(m,"nonce",b))
