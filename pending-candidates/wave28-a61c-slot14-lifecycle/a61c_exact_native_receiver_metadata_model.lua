local S={full=1194}
local ROOT="op22_a61c_inv_receiver"
local BAG="op22_a61c_inv_bag"
local function wrapper(o)
 if not o then return nil end
 return setmetatable({}, {__eq=function()error("native __eq undefined")end,__index={
 IsAlive=function()return o.alive end,IsShown=function()return o.shown end,
 WindowName=function()return o.name end,SetWindowName=function(_,v)o.name=v end,
 GetAbsoluteRect=function(_,r)r.x1=0;r.y1=0;r.x2=o.badrect and 900 or 1024;r.y2=768 end,
 FindStatic=function(_,n)if o.no_bag then return nil end;if n==BAG then return wrapper(o.bag)end end,
 GetParent=function()return wrapper(o.parent)end}})
end
local function make()
 local x={name=ROOT,alive=true,shown=true};x.bag={name=BAG,alive=true,shown=true,parent=x};return x
end
local actual=make();local current=actual
function Frect()return {}end
function device()return {frame=160}end
ActorMenu={get_actor_menu=function()return nil end}
level={main_input_receiver=function()return wrapper(current)end}
local ROOT_TAG="op22_a61c_inv_receiver"
local BAG_TAG="op22_a61c_inv_bag"
local function a61c_identity(m,expected,shown)
 if not m or not m:IsAlive() or (shown and not m:IsShown()) or m:WindowName()~=expected then return end
 local r=Frect();m:GetAbsoluteRect(r);if math.abs(r.x1)>.05 or math.abs(r.y1)>.05 or math.abs(r.x2-1024)>.05 or math.abs(r.y2-768)>.05 then return end
 local b=m:FindStatic(BAG_TAG);if not b or not b:IsAlive() or (shown and not b:IsShown()) or b:WindowName()~=BAG_TAG then return end
 local p=b:GetParent();if not p or not p:IsAlive() or (shown and not p:IsShown()) or p:WindowName()~=expected then return end
 return m,r
end
local function top(expected)
 if ActorMenu.get_actor_menu() then return end
 return a61c_identity(level.main_input_receiver(),expected,true)
end
local function a61c_current_viewer()
 local old=S.viewer;local fresh=level.main_input_receiver()
 assert(S.nonce and old and old:IsAlive() and old:IsShown() and old:WindowName()==S.nonce and fresh and fresh:IsAlive() and fresh:IsShown() and fresh:WindowName()==S.nonce and not ActorMenu.get_actor_menu(),"actual named native inventory receiver changed")
 -- FindChild may temporarily decline its UI lock; wait inside current phase, never click without both exact identities.
 if not a61c_identity(old,S.nonce,true) then return end
 return a61c_identity(fresh,S.nonce,true)
end
local function a61c_claim(m)
 assert(a61c_identity(m,ROOT_TAG,true),"exact native inventory XML root/bag not identified")
 S.viewer=m;S.nonce="op22_a61c_inv_live_"..device().frame.."_"..S.full
 m:SetWindowName(S.nonce);assert(m:WindowName()==S.nonce,"native root metadata nonce not set")
end
local function a61c_restore()
 if not a61c_current_viewer() then return false end
 S.viewer:SetWindowName(ROOT_TAG);assert(S.viewer:WindowName()==ROOT_TAG,"native root metadata restore failed");S.restored=true;return true
end
local function a61c_restored()
 assert(S.restored and S.viewer and S.viewer:IsAlive() and S.viewer:IsShown() and S.viewer:WindowName()==ROOT_TAG,"retained inventory metadata restore mismatch")
 local fresh=level.main_input_receiver();assert(fresh and fresh:IsAlive() and fresh:IsShown() and fresh:WindowName()==ROOT_TAG and not ActorMenu.get_actor_menu(),"fresh inventory metadata restore mismatch")
 return a61c_identity(S.viewer,ROOT_TAG,true) and a61c_identity(fresh,ROOT_TAG,true)
end
local function a61c_cleanup()
 -- On failure never send input, touch game state, or rename a replacement; only remove our exact nonce on its retained living root.
 if S.viewer and S.nonce and not S.restored and S.viewer:IsAlive() and S.viewer:WindowName()==S.nonce then
  S.viewer:SetWindowName(ROOT_TAG);S.restored=S.viewer:WindowName()==ROOT_TAG;return S.restored
 end
 return false
end

local first=top(ROOT_TAG);assert(first);a61c_claim(first);assert(actual.name==S.nonce and a61c_current_viewer())
actual.no_bag=true;assert(not a61c_current_viewer());actual.no_bag=false;assert(a61c_current_viewer())
local replacement=make();current=replacement;assert(not pcall(a61c_current_viewer));assert(replacement.name==ROOT)
current=actual;actual.bag.parent=replacement;assert(not a61c_current_viewer());actual.bag.parent=actual;assert(a61c_current_viewer())
actual.badrect=true;assert(not a61c_current_viewer());actual.badrect=false
assert(a61c_restore());assert(a61c_restored());assert(actual.name==ROOT)
S={full=1194};a61c_claim(top(ROOT));current=replacement;assert(a61c_cleanup());assert(actual.name==ROOT and replacement.name==ROOT)
S={full=1194};current=actual;a61c_claim(top(ROOT));actual.alive=false;assert(not a61c_cleanup());assert(not pcall(a61c_current_viewer));actual.alive=true
