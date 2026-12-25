local function finite(n)return type(n)=="number" and n==n and math.abs(n)<100000000 end
local function dist(x,y)return math.sqrt((x.x-y.x)^2+(x.y-y.y)^2+(x.z-y.z)^2)end
local function a64_dead_hostile_allowed(o)
 local ok,alive,hp=pcall(function()return o:alive(),o.health end)
 return ok and type(alive)=="boolean" and finite(hp) and alive==false and hp<=0,alive,hp
end

local function a64_cursor_ready(m,c)
 if device().frame==c.frame then return false end
 local p=GetCursorPosition();assert(p and finite(p.x) and finite(p.y) and math.abs(p.x-c.x)<.1 and math.abs(p.y-c.y)<.1,"native reviewed cursor changed before click")
 assert(type(m.IsCursorOverWindow)=="function","native receiver hover API unavailable")
 return m:IsCursorOverWindow()==true
end

local fr=1;local x,y=100,200;local over=false;function device()return {frame=fr}end;function GetCursorPosition()return{x=x,y=y}end
local c={frame=1,x=100,y=200};local m={IsCursorOverWindow=function()return over end}
assert(not a64_cursor_ready(m,c));fr=2;assert(not a64_cursor_ready(m,c));over=true;assert(a64_cursor_ready(m,c));x=101;assert(not pcall(a64_cursor_ready,m,c));x=100;assert(not pcall(a64_cursor_ready,{},c))
local function obj(alive,hp)return{alive=function()return alive end,health=hp}end
assert(a64_dead_hostile_allowed(obj(false,0)));assert(a64_dead_hostile_allowed(obj(false,-.1)));assert(not a64_dead_hostile_allowed(obj(true,0)));assert(not a64_dead_hostile_allowed(obj(false,.1)));assert(not a64_dead_hostile_allowed(obj(nil,0)));assert(not a64_dead_hostile_allowed(obj(false,0/0)));assert(not a64_dead_hostile_allowed({alive=function()error("unknown")end,health=0}))
