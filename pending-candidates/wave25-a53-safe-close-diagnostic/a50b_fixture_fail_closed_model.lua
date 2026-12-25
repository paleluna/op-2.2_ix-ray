local notes={};local emit=function(t)notes[#notes+1]=t end;local function finite(v)return type(v)=="number" and v==v and math.abs(v)<10000000 end
local config={section_exist=function()return true end,line_exist=function()return true end,r_string=function()return "true"end};local clsid={actor=102,script_stalker=36};local iAmStalker={[102]=true,[36]=true};local a={id=function()return 0 end,position=function()return {distance_to=function(_,p)return p.dist end}end};local db={actor=a};local manager=function()return {enable=true,firstSpawn=true}end;local has_info=function()return false end
local objects={};local swallowed=0;local alife=function()return {iterate_alife_objects=function(_,cb)for _,o in ipairs(objects)do if not pcall(cb,o)then swallowed=swallowed+1 end end end}end
local function obj(id,name,sec,cls,profile,dist)return {id=id,name=function()return name end,section_name=function()return sec end,clsid=function()return cls end,position={dist=dist},profile_name=profile and function()return profile end or nil}end
local actor=obj(0,"","actor",102,nil,0);local t1=obj(1,"x","m_trader",36,"escape_trader",219);local t2=obj(2,"y","stalker",36,"esc_akim",745);local t3=obj(3,"z","stalker",36,"esc_soldier_commander",225)
local function op22_legacy_safe_actor_exclusion(alifeObj,id)
    local s,k = "op22_compatibility", "legacy_safe_trader_actor_exclusion"
    return config and config:section_exist(s) and config:line_exist(s,k) and config:r_string(s,k)=="true" and
        db and db.actor and db.actor:id()==0 and id==0 and alifeObj and alifeObj.id==0 and
        alifeObj:clsid()==clsid.actor and alifeObj:section_name()=="actor"
end

local function trader_gate(a)
 local reg={escape_trader=true,esc_akim=true,esc_soldier_commander=true};local seen=0;local actor_skipped=0;local profiles=0;local found={};local failure=nil
 alife():iterate_alife_objects(function(o)
  if failure then return end
  local ok,why=pcall(function()
   seen=seen+1;assert(seen<=65536,"registry bound")
   if o and op22_legacy_safe_actor_exclusion(o,o.id) then
    emit("A50_FIXTURE_ACTUAL_ACTOR_EXCLUDED id="..o.id.." clsid="..o:clsid().." name="..string.format("%q",o:name()).." real_profile_type="..type(o.profile_name));actor_skipped=actor_skipped+1
   elseif o and ((iAmStalker[o:clsid()] and o:name()~="single_player") or o:section_name()=="m_trader")then
    local name=o:profile_name():lower();profiles=profiles+1
    if reg[name] then
     local d=a:position():distance_to(o.position);assert(finite(d) and d>68,"actual configured trader within protected region or invalid distance")
     emit("TRADER_DISTANCE profile="..name.." id="..o.id.." dist="..d);found[name]=(found[name] or 0)+1
    end
   end
  end)
  if not ok then failure=tostring(why) end
 end)
 assert(not failure,"native trader registry scan rejected: "..tostring(failure))
 assert(actor_skipped==1 and profiles>0 and found.escape_trader==1 and found.esc_akim==1 and found.esc_soldier_commander==1,"exact actual actor exclusion or legitimate trader profile scan incomplete")
 emit("A50_FIXTURE_TRADER_SCAN_COMPLETE actor_skipped="..actor_skipped.." real_profiles="..profiles.." configured_traders=3")
 assert(manager().enable and manager().firstSpawn and not has_info("peshera_go"),"original storage manager not in initial state")
end
objects={actor,t1,t2,t3};assert(pcall(trader_gate,a) and swallowed==0 and notes[#notes]:find("configured_traders=3",1,true));t1.position.dist=50;local ok,e=pcall(trader_gate,a);assert(not ok and e:find("native trader registry scan rejected",1,true) and swallowed==0);t1.position.dist=0/0;ok,e=pcall(trader_gate,a);assert(not ok and e:find("native trader registry scan rejected",1,true) and swallowed==0);t1.position.dist=219;objects={actor,t1,t2,t3,obj(4,"bad","stalker",36,nil,100)};ok,e=pcall(trader_gate,a);assert(not ok and e:find("native trader registry scan rejected",1,true) and swallowed==0);objects={actor,t1,t2};assert(not pcall(trader_gate,a));objects={actor,actor,t1,t2,t3};assert(not pcall(trader_gate,a));objects={actor,t1,t2,t3};assert(pcall(trader_gate,a) and swallowed==0)
