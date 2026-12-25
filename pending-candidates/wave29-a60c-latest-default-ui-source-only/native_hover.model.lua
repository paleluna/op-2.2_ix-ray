local asserted=0;local function yes(x)assert(x);asserted=asserted+1 end;local function no(x)yes(not x)end
local fr=10;local hover=false;local receiver_hover=false;local clicks=0;local cursor={x=0,y=0}
function frame()return fr end
function emit(s)end
function physical_clear()return true end
function finite(x)return type(x)=="number" and x==x and math.abs(x)<100000000 end
function trim(x)return x end
function Frect()return {}end
function vector2()return {set=function(_,x,y)return {x=x,y=y}end}end
function SetCursorPosition(v)cursor=v end
function GetCursorPosition()return cursor end
DIK_keys={MOUSE_1=256};function native(k)assert(k==256);clicks=clicks+1 end
local function add(p,name)
 local q={name=name,alive=true,shown=true,parent=p,children={}};if p then p.children[#p.children+1]=q end;return q
end
local function find(o,n)
 if o.name==n then return o end;for _,x in ipairs(o.children)do local r=find(x,n);if r then return r end end
end
local function wrap(o)
 if not o then return nil end
 return setmetatable({}, {__eq=function()error("CUIDialogWnd __eq undefined")end,__index={
 IsAlive=function()return o.alive end,IsShown=function()return o.shown end,IsEnabled=function()return true end,WindowName=function()return o.name end,SetWindowName=function(_,v)o.name=v end,
 GetAbsoluteRect=function(_,r)r.x1=0;r.y1=0;r.x2=1024;r.y2=768 end,
 GetParent=function()return wrap(o.parent)end,
 FindWindow=function(_,n)if o.locked then return nil end;return wrap(find(o,n))end,
 FindStatic=function(_,n)if o.locked then return nil end;return wrap(find(o,n))end,
 IsCursorOverWindow=function()if o.parent then return hover else return receiver_hover end end,GetText=function()return "Trade" end}})
end
local function trade_root()
 local r=add(nil,"op22_a55_trade_wide")
 for _,k in ipairs({"op22_a55_actor_bag_panel","op22_a55_partner_bag_panel","op22_a55_actor_offer_panel","op22_a55_partner_offer_panel"})do add(r,k)end
 return r
end
S.candidate={id=5306};S.seq=1
local root=trade_root();local t=wrap(root);local w=wrap(root.children[1])
prepare_hover(t,w,100,100,"op22_a55_actor_bag_panel",{},nil);yes(clicks==0 and S.pending.frame==10 and root.name==S.pending.nonce)
hover=true;receiver_hover=true;no(hover_ready(wrap(root),S.pending));no(pcall(click_hovered,wrap(root),S.pending,true))
fr=11;hover=false;no(hover_ready(wrap(root),S.pending));hover=true;receiver_hover=false;no(hover_ready(wrap(root),S.pending));receiver_hover=true
root.locked=true;no(hover_ready(wrap(root),S.pending));root.locked=false
yes(hover_ready(wrap(root),S.pending));click_hovered(wrap(root),S.pending,true);yes(clicks==1 and root.name==S.pending.nonce)
fr=12;click_hovered(wrap(root),S.pending,false);yes(clicks==2 and root.name=="op22_a55_trade_wide" and S.pending.restored)
fr=13;prepare_hover(t,w,100,100,"op22_a55_actor_bag_panel",{},nil);fr=14
cursor.x=101;no(pcall(hover_ready,wrap(root),S.pending));cursor.x=100
local replacement=trade_root();no(pcall(hover_ready,wrap(replacement),S.pending));yes(a60v3_restore(S.pending,false) and replacement.name=="op22_a55_trade_wide")
no(pcall(prepare_hover,t,w,2000,100,"op22_a55_actor_bag_panel",{},nil));no(pcall(prepare_hover,t,w,100,100,"op22_a55_actor_bag_panel",{},"wrong"))
local talk=add(nil,nil);local dlg=add(talk,"----CUITalkDialogWnd");local btn=add(dlg,"op22_a55_talk_trade")
fr=15;prepare_hover(wrap(talk),wrap(btn),100,100,"talk_trade",nil,"Trade");yes(talk.name==nil and dlg.name==S.pending.nonce)
fr=16;yes(hover_ready(wrap(talk),S.pending));click_hovered(wrap(talk),S.pending,false);yes(clicks==3 and talk.name==nil and dlg.name=="----CUITalkDialogWnd")
fr=17;prepare_hover(wrap(talk),wrap(btn),100,100,"talk_trade",nil,"Trade");fr=18;local oth=add(nil,nil);add(oth,"----CUITalkDialogWnd");no(hover_ready(wrap(oth),S.pending));yes(a60v3_restore(S.pending,false));yes(dlg.name=="----CUITalkDialogWnd")
print("A60B_V3_EXACT_NATIVE_HOVER_IDENTITY_PASS assertions="..asserted)
