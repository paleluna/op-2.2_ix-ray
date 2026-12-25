local S={full=1194}
local ROOT="op22_a64b_inv_receiver"
local BAG="op22_a64b_inv_bag"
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
local ROOT_TAG="op22_a64b_inv_receiver"
local BAG_TAG="op22_a64b_inv_bag"
local function a64b_identity(m,expected,shown)
 if not m or not m:IsAlive() or (shown and not m:IsShown()) or m:WindowName()~=expected then return end
 local r=Frect();m:GetAbsoluteRect(r);if math.abs(r.x1)>.05 or math.abs(r.y1)>.05 or math.abs(r.x2-1024)>.05 or math.abs(r.y2-768)>.05 then return end
 local b=m:FindStatic(BAG_TAG);if not b or not b:IsAlive() or (shown and not b:IsShown()) or b:WindowName()~=BAG_TAG then return end
 local p=b:GetParent();if not p or not p:IsAlive() or (shown and not p:IsShown()) or p:WindowName()~=expected then return end
 return m,r
end
local function top(expected)
 if ActorMenu.get_actor_menu() then return end
 return a64b_identity(level.main_input_receiver(),expected,true)
end
local function a64b_current_viewer()
 local old=S.receiver;local fresh=level.main_input_receiver()
 assert(S.nonce and old and old:IsAlive() and old:IsShown() and old:WindowName()==S.nonce and fresh and fresh:IsAlive() and fresh:IsShown() and fresh:WindowName()==S.nonce and not ActorMenu.get_actor_menu(),"actual named native inventory receiver changed")
 -- FindChild may temporarily decline its UI lock; wait inside current phase, never click without both exact identities.
 if not a64b_identity(old,S.nonce,true) then return end
 return a64b_identity(fresh,S.nonce,true)
end
local function a64b_claim(m)
 assert(a64b_identity(m,ROOT_TAG,true),"exact native inventory XML root/bag not identified")
 S.receiver=m;S.nonce="op22_a64b_inv_live_"..device().frame.."_"..tostring(45821)
 m:SetWindowName(S.nonce);assert(m:WindowName()==S.nonce,"native root metadata nonce not set")
end
local function a64b_restore()
 if not a64b_current_viewer() then return false end
 S.receiver:SetWindowName(ROOT_TAG);assert(S.receiver:WindowName()==ROOT_TAG,"native root metadata restore failed");S.restored=true;return true
end
local function a64b_restored()
 assert(S.restored and S.receiver and S.receiver:IsAlive() and S.receiver:IsShown() and S.receiver:WindowName()==ROOT_TAG,"retained inventory metadata restore mismatch")
 local fresh=level.main_input_receiver();assert(fresh and fresh:IsAlive() and fresh:IsShown() and fresh:WindowName()==ROOT_TAG and not ActorMenu.get_actor_menu(),"fresh inventory metadata restore mismatch")
 return a64b_identity(S.receiver,ROOT_TAG,true) and a64b_identity(fresh,ROOT_TAG,true)
end
local function a64b_cleanup()
 -- On failure never send input, touch game state, or rename a replacement; only remove our exact nonce on its retained living root.
 if S.receiver and S.nonce and not S.restored and S.receiver:IsAlive() and S.receiver:WindowName()==S.nonce then
  S.receiver:SetWindowName(ROOT_TAG);S.restored=S.receiver:WindowName()==ROOT_TAG;return S.restored
 end
 return false
end

local first=top(ROOT_TAG);assert(first);a64b_claim(first);assert(actual.name==S.nonce and a64b_current_viewer())
actual.no_bag=true;assert(not a64b_current_viewer());actual.no_bag=false;assert(a64b_current_viewer())
local replacement=make();current=replacement;assert(not pcall(a64b_current_viewer));assert(replacement.name==ROOT)
current=actual;actual.bag.parent=replacement;assert(not a64b_current_viewer());actual.bag.parent=actual;assert(a64b_current_viewer())
actual.badrect=true;assert(not a64b_current_viewer());actual.badrect=false
assert(a64b_restore());assert(a64b_restored());assert(actual.name==ROOT)
S={full=1194};a64b_claim(top(ROOT));current=replacement;assert(a64b_cleanup());assert(actual.name==ROOT and replacement.name==ROOT)
S={full=1194};current=actual;a64b_claim(top(ROOT));actual.alive=false;assert(not a64b_cleanup());assert(not pcall(a64b_current_viewer));actual.alive=true
