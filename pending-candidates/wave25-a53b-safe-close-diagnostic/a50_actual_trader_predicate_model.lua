local clsid={actor=102,script_stalker=36};local iAmStalker={[102]=true,[36]=true};local traderDistanceState={nearby=1,beth=2,afar=3};local level={name=function()return "l01_escape"end};table.size=function(t)local n=0;for _ in pairs(t)do n=n+1 end;return n end
local flag="true";local cfg={section_exist=function(_,s)return s=="op22_compatibility" end,line_exist=function(_,s,k)return flag~=nil and k=="legacy_safe_trader_actor_exclusion" end,r_string=function()return flag end};local config=cfg
local pos={distance_to=function(_,p)return p.dist end};local actor={id=function()return 0 end,position=function()return pos end};local db={actor=actor,storage={}};local objects={};local function server_object(id)return objects[id]end
local profile_calls=0
local function obj(id,name,sec,cls,profile,dist)return {id=id,name=function()return name end,section_name=function()return sec end,clsid=function()return cls end,position={dist=dist or 0},profile_name=profile and function()profile_calls=profile_calls+1;return profile end or nil}end
-- Original OP excludes runtime actor name "single_player". IX legacy save can expose
-- actual player ID 0 as an empty-name actor wrapper without a trader profile method.
-- Opt-in only: exclude exact actual actor identity, never an unknown NPC or trader.
local function op22_legacy_safe_actor_exclusion(alifeObj,id)
    local s,k = "op22_compatibility", "legacy_safe_trader_actor_exclusion"
    return config and config:section_exist(s) and config:line_exist(s,k) and config:r_string(s,k)=="true" and
        db and db.actor and db.actor:id()==0 and id==0 and alifeObj and alifeObj.id==0 and
        alifeObj:clsid()==clsid.actor and alifeObj:section_name()=="actor"
end
local function probe(self)
	local traderIsClose=function()
		--проверяем, есть ли рядом торговцы
		local levelTraders=self.tradersConfig[level.name()]
		if levelTraders==nil then
			return traderDistanceState.afar,nil --на этом уровне никого
		end
		local count=table.size(levelTraders)
		local found=0
		local foundTraders={}
		for id,_ in pairs(db.storage) do --искаем наших торговцев, проверить придется максимум
			local alifeObj=server_object(id) --в alife-е точно должны быть
			if alifeObj and not op22_legacy_safe_actor_exclusion(alifeObj,id) and ((iAmStalker[alifeObj:clsid()] and alifeObj:name()~="single_player") or (alifeObj:section_name()=="m_trader"))then
				local name=alifeObj:profile_name():lower()
				if levelTraders[name] then
					found=found+1
					local delta=db.actor:position():distance_to(alifeObj.position)-levelTraders[name]
					foundTraders[name]=delta --выходить нельзя, ибо дальше могут быть еще
					if found==count then --нашли всех для данного уровне
						break
					end
				end
			end
		end
		--проверим досягаемость найденных торговцев
		local traderName=nil
		local minDelta=10000
		for name, delta in pairs(foundTraders) do --по всем найденным ближайшего
			if minDelta>delta then
				minDelta=delta
				traderName=name
			end
		end 
		if minDelta <0 then
			return traderDistanceState.nearby,traderName
		elseif minDelta>0 and minDelta<=self.bethDistance then
			return traderDistanceState.beth,traderName
		else
			return traderDistanceState.afar,nil --никого нигде не нашли, либо далеко совсем...
		end
	end
	--спавн самого хранилища 
 return traderIsClose()
end
local actual=obj(0,"","actor",102,nil);assert(op22_legacy_safe_actor_exclusion(actual,0));flag="false";assert(not op22_legacy_safe_actor_exclusion(actual,0));flag=nil;assert(not op22_legacy_safe_actor_exclusion(actual,0));flag="TRUE";assert(not op22_legacy_safe_actor_exclusion(actual,0));config=nil;assert(not op22_legacy_safe_actor_exclusion(actual,0));config=cfg;flag="true"
assert(not op22_legacy_safe_actor_exclusion(actual,1));assert(not op22_legacy_safe_actor_exclusion(obj(1,"","actor",102,nil),0));assert(not op22_legacy_safe_actor_exclusion(obj(0,"","actor",36,nil),0));assert(not op22_legacy_safe_actor_exclusion(obj(0,"","stalker",102,nil),0));db.actor={id=function()return 1 end};assert(not op22_legacy_safe_actor_exclusion(actual,0));db.actor=actor;assert(not op22_legacy_safe_actor_exclusion(nil,0))
local self={tradersConfig={l01_escape={escape_trader=50}},bethDistance=18};objects={[0]=actual};db.storage={[0]=true};flag="false";assert(not pcall(probe,self));flag="true";assert(probe(self)==traderDistanceState.afar);assert(profile_calls==0)
objects[0]=obj(0,"single_player","actor",102,nil);flag="false";assert(probe(self)==traderDistanceState.afar);flag="true";assert(probe(self)==traderDistanceState.afar);assert(profile_calls==0)
-- All legitimate NPC profile/distance branches unchanged with option off/on, including original exact boundary.
for _,val in ipairs({"false","true"})do flag=val;objects={};db.storage={[5297]=true};for _,pair in ipairs({{49,1},{51,2},{68,2},{69,3},{50,3}})do objects[5297]=obj(5297,"esc_trader","m_trader",36,"ESCAPE_TRADER",pair[1]);local result,n=probe(self);assert(result==pair[2] and ((result==3 and n==nil) or (result~=3 and n=="escape_trader")))end end;assert(profile_calls==10)
-- A missing profile on anything except exact actor remains original error, never silently skipped.
flag="true";db.storage={[0]=true};objects={[0]=obj(0,"","stalker",36,nil)};assert(not pcall(probe,self));objects={[0]=obj(1,"","actor",102,nil)};assert(not pcall(probe,self));db.storage={[1]=true};objects={[1]=obj(1,"","actor",102,nil)};assert(not pcall(probe,self));db.storage={[0]=true};objects={[0]=obj(0,"","actor",36,nil)};assert(not pcall(probe,self));assert(profile_calls==10)
