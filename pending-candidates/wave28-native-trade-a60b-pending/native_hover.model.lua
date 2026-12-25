-- Executed after exact controller hover functions extracted.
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
local function win(flag)
 return {IsAlive=function()return true end,IsShown=function()return true end,IsEnabled=function()return true end,GetAbsoluteRect=function(_,r)r.x1=0;r.y1=0;r.x2=1024;r.y2=768 end,IsCursorOverWindow=function()return flag()end,GetText=function()return "Trade" end}
end
local t=win(function()return receiver_hover end);local w=win(function()return hover end)
prepare_hover(t,w,100,100,"test",nil,nil);yes(clicks==0 and S.pending.frame==10)
hover=true;receiver_hover=true;no(hover_ready(t,S.pending));no(pcall(click_hovered,t,S.pending))
fr=11;hover=false;no(hover_ready(t,S.pending));hover=true;receiver_hover=false;no(hover_ready(t,S.pending));receiver_hover=true
yes(hover_ready(t,S.pending));click_hovered(t,S.pending);yes(clicks==1);fr=12;click_hovered(t,S.pending);yes(clicks==2)
cursor.x=101;no(pcall(hover_ready,t,S.pending));cursor.x=100;no(pcall(hover_ready,win(function()return true end),S.pending));no(pcall(prepare_hover,t,w,2000,100,"test",nil,nil));no(pcall(prepare_hover,t,w,100,100,"test",nil,"wrong"))
print("A55_EXACT_NATIVE_HOVER_PASS assertions="..asserted)
