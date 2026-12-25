local run={origin={x=0,y=0,z=0},enters=0};local notes={};local emit=function(t)notes[#notes+1]=t end;local q=true;local k=true
local function quiet(a)return q end
local function clear_keys()return k end
local function distance(a,b)return math.sqrt((a.x-b.x)^2+(a.y-b.y)^2+(a.z-b.z)^2)end
local function horizontal(a,b)return math.sqrt((a.x-b.x)^2+(a.z-b.z)^2)end
local function frame()return 1 end
local function movement_detail(a,p)
    return string.format("pos=%.6f,%.6f,%.6f origin=%.6f,%.6f,%.6f displacement=%.6f horizontal=%.6f vertical=%.6f quiet=%s frame=%d",p.x,p.y,p.z,run.origin.x,run.origin.y,run.origin.z,distance(p,run.origin),horizontal(p,run.origin),math.abs(p.y-run.origin.y),tostring(quiet(a)),frame())
end
local function settle_before_pulse(a,p,inside)
    if (inside and run.enters==0) or (not inside and run.enters==1) then
        local gate=inside and "wait_native_enter" or "wait_native_exit"
        if run.wait_boundary~=gate then emit("WAIT_NATIVE_BOUNDARY "..gate.." "..movement_detail(a,p)) end
        run.wait_boundary=gate;run.settle=0;run.settle_pos=nil;return false
    end
    if run.wait_boundary then run.wait_boundary=nil;run.settle=0;run.settle_pos=nil end
    if not quiet(a) or not clear_keys() then run.settle=0;run.settle_pos=nil;return false end
    if run.settle_pos and distance(run.settle_pos,p)<=.004 then run.settle=(run.settle or 0)+1 else run.settle=0 end
    run.settle_pos={x=p.x,y=p.y,z=p.z}
    if run.settle<3 then return false end
    return true
end
local p={x=.1,y=0,z=0};assert(not settle_before_pulse({},p,false));assert(not settle_before_pulse({},p,false));assert(not settle_before_pulse({},p,false));assert(settle_before_pulse({},p,false));q=false;assert(not settle_before_pulse({},p,false));q=true;assert(not settle_before_pulse({},p,false));p={x=.11,y=0,z=0};assert(not settle_before_pulse({},p,false));assert(not settle_before_pulse({},p,true) and #notes==1 and notes[1]:find("wait_native_enter",1,true));assert(not settle_before_pulse({},p,true) and #notes==1);run.enters=1;assert(not settle_before_pulse({},p,true));assert(not settle_before_pulse({},p,true));assert(not settle_before_pulse({},p,true));assert(settle_before_pulse({},p,true));assert(not settle_before_pulse({},p,false) and #notes==2 and notes[2]:find("wait_native_exit",1,true));for i=1,10 do assert(not settle_before_pulse({},p,false)) end
