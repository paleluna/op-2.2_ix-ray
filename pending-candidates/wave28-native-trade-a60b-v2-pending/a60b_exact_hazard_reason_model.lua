local S={}
local function finite(n)return type(n)=="number" and n==n and math.abs(n)<100000000 end
local function point(q)return q and finite(q.x) and finite(q.y) and finite(q.z) and {x=q.x,y=q.y,z=q.z} or nil end
local function dist(x,y)return math.sqrt((x.x-y.x)^2+(x.y-y.y)^2+(x.z-y.z)^2)end
local function anchor_ok(a,p,chosen)
 if not point(p) or not amk_anoms or type(amk_anoms.get_nearest_anomaly_for_pos)~="function" or type(amk_anoms.is_anomaly)~="function" or not db or type(db.zone_by_name)~="table" or type(db.creatures)~="table" or type(isAliveEntity)~="function" then return false,"unknown_position_or_risk_registry" end
 local _,_,_,r=amk_anoms.get_nearest_anomaly_for_pos(p);if not finite(r) or r<3 then return false,"registered_anomaly_margin="..tostring(r) end
 for _,z in pairs(db.zone_by_name)do if z and amk_anoms.is_anomaly(z:clsid()) then local q=point(z:position());if not q then return false,"online_anomaly_position_invalid id="..tostring(z:id()) end;local d=dist(p,q);if d<6 then return false,"online_anomaly_margin id="..tostring(z:id()).." distance="..tostring(d) end end end
 local count=0
 for _,o in pairs(db.creatures)do
  count=count+1;if count>65536 then return false,"creature_registry_count_exceeded" end
  if o and o:id()~=a:id() and isAliveEntity(o) then
   local q=point(o:position());if not q then return false,"creature_position_invalid id="..tostring(o:id()) end
   local d=dist(p,q);if d<1.0 then return false,"native_collision_margin id="..tostring(o:id()).." distance="..tostring(d) end
   if d<30 and (a:relation(o)==game_object.enemy or o:relation(a)==game_object.enemy) then
    local ok,alive,hp=pcall(function()return o:alive(),o.health end)
    if not ok or type(alive)~="boolean" or not finite(hp) or alive or hp>0 then return false,"native_hostile_or_unknown id="..tostring(o:id()).." distance="..tostring(d).." alive="..tostring(alive).." hp="..tostring(hp) end
    S.dead=S.dead or {};if not S.dead[o:id()] then S.dead[o:id()]=true;emit("ACTUAL_HOSTILE_CORPSE_NOT_THREAT id="..o:id().." hp="..hp.." dist="..d)end
   end
  end
 end
 if chosen then local sep=dist(p,chosen);if not (sep>1.25) then return false,"chosen_separation="..tostring(sep) end end
 return true,"safe_all_existing_margins"
end

local actor={id=function()return 0 end,relation=function(_,o)return o.rel1 end};game_object={enemy=1};amk_anoms={get_nearest_anomaly_for_pos=function()return nil,nil,nil,10 end,is_anomaly=function()return false end};db={zone_by_name={},creatures={}};local point0={x=0,y=0,z=0}
function isAliveEntity()return true end
function emit()end
local function check(want,p,chosen)local ok,why=anchor_ok(actor,p,chosen);assert((want=="safe")==ok and why:find(want,1,true)==1,(why or "nil"))end
check("safe",point0,nil);check("chosen_separation",point0,{x=1.25,y=0,z=0});check("safe",point0,{x=1.26,y=0,z=0});check("chosen_separation",point0,{x=0/0,y=0,z=0});check("unknown_position",nil,nil)
amk_anoms.get_nearest_anomaly_for_pos=function()return nil,nil,nil,2.99 end;check("registered_anomaly_margin",point0,nil)
amk_anoms.get_nearest_anomaly_for_pos=function()return nil,nil,nil,3 end;check("safe",point0,nil)
local o={id=function()return 5237 end,health=0,rel1=1,position=function()return{x=.5,y=0,z=0}end,relation=function()return 1 end,alive=function()return false end};db.creatures={o}
check("native_collision_margin",point0,nil);o.position=function()return{x=7,y=0,z=0}end;check("safe",point0,nil);o.alive=function()return true end;check("native_hostile_or_unknown",point0,nil)
o.position=function()return nil end;check("creature_position_invalid",point0,nil);db.creatures={};amk_anoms.is_anomaly=function()return true end;local z={clsid=function()return 1 end,id=function()return 20 end,position=function()return{x=5.99,y=0,z=0}end};db.zone_by_name={z};check("online_anomaly_margin",point0,nil);z.position=function()return nil end;check("online_anomaly_position_invalid",point0,nil)
