local run={};local markers={};local emit=function(t) markers[#markers+1]=t end
local function finite(n)return type(n)=="number" and n==n and math.abs(n)<100000000 end
local function point(a)return a:position()end
local function distance(a,b)return math.sqrt((a.x-b.x)^2+(a.y-b.y)^2+(a.z-b.z)^2)end
local function condition_safe(a)return true end
local game_object={enemy=1};local isAliveEntity=function(o)return true end
local amk_anoms={get_nearest_anomaly_for_pos=function(a)return nil,nil,nil,10 end,is_anomaly=function()return false end};local db={zone_by_name={}, creatures={}}
local actor={id=function()return 0 end,position=function()return {x=0,y=0,z=0}end,relation=function(_,o)return o.rel1 end}
local function safe_movement(a)
    local ok,why=condition_safe(a);if not ok then return false,why end
    local p=point(a);if not p then return false,"invalid_position" end
    if not amk_anoms or type(amk_anoms.get_nearest_anomaly_for_pos)~="function" or type(amk_anoms.is_anomaly)~="function" or
        type(db.zone_by_name)~="table" or type(db.creatures)~="table" or type(isAliveEntity)~="function" then return false,"risk_registry_unavailable" end
    local _,_,_,d=amk_anoms.get_nearest_anomaly_for_pos(a:position())
    if not finite(d) or d<3 then return false,"registered_anomaly_margin" end
    for _,z in pairs(db.zone_by_name) do
        if z and amk_anoms.is_anomaly(z:clsid()) then
            local q=point(z);if not q or distance(p,q)<6 then return false,"online_anomaly_margin" end
        end
    end
    for _,o in pairs(db.creatures) do
        if o and o:id()~=a:id() and isAliveEntity(o) then
            local q=point(o);if not q then return false,"unknown_creature_position" end
            local d=distance(p,q)
            if d<1.0 then return false,"collision_margin_"..o:id() end
            if d<30 and (a:relation(o)==game_object.enemy or o:relation(a)==game_object.enemy) then
                local ok,alive,hp=pcall(function() return o:alive(),o.health end)
                if not ok or type(alive)~="boolean" or not finite(hp) then return false,"hostile_life_unknown_"..o:id() end
                if alive then return false,"hostile_margin_"..o:id() end
                if hp>0 then return false,"hostile_life_inconsistent_"..o:id() end
                -- The engine class helper is not a life-state predicate. Preserve collision guard above,
                -- and re-read actual native alive+health each safety check before excluding a corpse as threat.
                run.dead_hostile=run.dead_hostile or {}
                if not run.dead_hostile[o:id()] then
                    run.dead_hostile[o:id()]=true
                    emit(string.format("NATIVE_HOSTILE_CORPSE_NOT_THREAT id=%d section=%s name=%s alive=false hp=%.9f distance=%.6f actor=%.6f,%.6f,%.6f corpse=%.6f,%.6f,%.6f",o:id(),o:section(),o:name(),hp,d,p.x,p.y,p.z,q.x,q.y,q.z))
                end
            end
        end
    end
    return true
end

local function go(d,alive,hp,r1,r2,id)
 local o={health=hp,rel1=r1,id=function()return id or 5237 end,position=function()return {x=d,y=0,z=0}end,relation=function()return r2 end,alive=function() if alive=="error" then error("native fail")end;return alive end,section=function()return "stalker"end,name=function()return "dead_military_esc"end};db.creatures={o};return safe_movement(actor)
end
local ok,why
ok,why=go(7.449,false,0,1,1);assert(ok and #markers==1 and markers[1]:find("id=5237",1,true));assert(go(7.449,false,0,1,1) and #markers==1)
ok,why=go(.5,false,0,1,1);assert(not ok and why=="collision_margin_5237")
ok,why=go(7,true,1,1,0);assert(not ok and why=="hostile_margin_5237")
ok,why=go(7,true,0,0,1);assert(not ok and why=="hostile_margin_5237")
ok,why=go(7,false,.1,1,0);assert(not ok and why=="hostile_life_inconsistent_5237")
ok,why=go(7,false,0/0,1,0);assert(not ok and why=="hostile_life_unknown_5237")
ok,why=go(7,nil,0,0,1);assert(not ok and why=="hostile_life_unknown_5237")
ok,why=go(7,"error",0,1,0);assert(not ok and why=="hostile_life_unknown_5237")
ok,why=go(29.99,true,1,0,1);assert(not ok and why=="hostile_margin_5237")
assert(go(30,true,1,1,1));assert(go(7,true,1,0,0));assert(go(7,false,-.1,0,1,5238));assert(#markers==2)
