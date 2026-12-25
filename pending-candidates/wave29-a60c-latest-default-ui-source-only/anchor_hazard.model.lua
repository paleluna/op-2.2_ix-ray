local checks=0;local function yes(x)assert(x);checks=checks+1 end;local function no(x)yes(not x)end
local actor={id=function()return 0 end,relation=function(_,o)return o.rel1 end};game_object={enemy=1};amk_anoms={get_nearest_anomaly_for_pos=function()return nil,nil,nil,10 end,is_anomaly=function()return false end};db={zone_by_name={},creatures={}};local point0={x=0,y=0,z=0}
function isAliveEntity()return true end
function emit()end
local function run(d,alive,hp,r1,r2,id)
 local o={health=hp,rel1=r1,id=function()return id or 5237 end,position=function()return {x=d,y=0,z=0}end,relation=function()return r2 end,alive=function()if alive=="error" then error("native fail")end;return alive end};db.creatures={o};return anchor_ok(actor,point0,nil)
end
yes(run(7.449,false,0,1,1));no(run(.5,false,0,1,1));no(run(7,true,1,1,0));no(run(7,true,0,0,1));no(run(7,false,.1,1,0));no(run(7,false,0/0,1,0));no(run(7,nil,0,0,1));no(run(7,"error",0,1,0));no(run(29.99,true,1,0,1));yes(run(30,true,1,1,1));yes(run(7,true,1,0,0));yes(run(7,false,-.1,0,1,5238))
db.creatures={};no(anchor_ok(actor,point0,{x=1,y=0,z=0}));yes(anchor_ok(actor,point0,{x=2,y=0,z=0}));amk_anoms.get_nearest_anomaly_for_pos=function()return nil,nil,nil,2.9 end;no(anchor_ok(actor,point0,nil));print("A55_EXACT_ANCHOR_HAZARD_PASS assertions="..checks)
