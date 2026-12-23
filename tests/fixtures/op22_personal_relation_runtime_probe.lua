-- OP-2.2 relation registry data probe; NOT a gameplay/quest test harness.
-- Explicitly provide an existing harmless NPC/target pair in a disposable IX world.
-- No spawning, forced switching, player actions or community/quest changes. Only personal neutral.
local M={}
local function mark(s) (engine_log or log or print)("[OP22_PERSONAL_RELATION] "..s) end
local function valid_id(i) return type(i)=="number" and i>=0 and i<65535 and i==math.floor(i) end
local function trader(o)
    if not o then return false end
    local c=o:clsid()
    return c==clsid.script_stalker or c==clsid.script_trader or c==clsid.actor
end
local function read(sim,from,to)
    assert(sim and valid_id(from) and valid_id(to) and from~=to,"valid distinct simulator IDs required")
    local a,b=sim:object(from,true),sim:object(to,true)
    assert(a and a:clsid()==clsid.script_stalker and a:alive() and trader(b),"existing living server stalker and valid trader target required")
    local c1,c2=a:community(),b:community()
    local R=relation_registry
    local community=R.community_goodwill(c1,to)
    local between=R.community_relation(c1,c2)
    local reverse_community=R.community_goodwill(c2,from)
    local reverse_between=R.community_relation(c2,c1)
    -- IX native getter is exact sum personal+community_to_object+community_relation;
    -- isolate it without reading or mutating any registry outside native public API.
    local personal=R.get_general_goodwill_between(from,to)-community-between
    local reverse=R.get_general_goodwill_between(to,from)-reverse_community-reverse_between
    if a.online and b.online then
        local from_client,to_client=level.object_by_id(from),level.object_by_id(to)
        if from_client and to_client then
            assert(from_client:goodwill(to_client)==personal,"independent client raw personal readback mismatch")
        end
    end
    return {from=from,to=to,from_name=a:name(),to_name=b:name(),from_online=a.online,
        from_community=c1,to_community=c2,community=community,between=between,
        personal=personal,reverse=reverse,reverse_community=reverse_community,reverse_between=reverse_between}
end
function M.read(sim,from,to)
    local x=read(sim,from,to)
    mark("BASELINE from="..from.." to="..to.." online="..tostring(x.from_online).." personal="..x.personal.." community="..x.community.." between="..x.between)
    return x
end
function M.prepare(sim,from,to,confirmation,expect_online)
    assert(confirmation=="DISPOSABLE_IX_WORLD","explicit disposable-world flag required; never run on production saves")
    if db and db.actor then assert(not db.actor:is_talking(),"run outside dialogue") end
    local before=M.read(sim,from,to)
    if expect_online~=nil then assert(before.from_online==expect_online,"receiver must already be in requested natural online/offline state") end
    assert(game_object.neutral==1,"native original neutral enum")
    local neutral=system_ini():r_s32("game_relations","goodwill_neutal")
    assert(neutral==0,"current OP benign neutral config")
    assert(before.personal>=neutral,"choose a harmless already-neutral or positive-personal pair; no hostility test")
    mark("BEFORE_SET_NEUTRAL from="..from.." to="..to)
    relation_registry.set_personal_relation(from,to,game_object.neutral)
    local after=read(sim,from,to)
    assert(after.personal==neutral,"raw personal neutral readback")
    assert(after.community==before.community and after.between==before.between,"community relation changed unexpectedly")
    assert(after.reverse==before.reverse and after.reverse_community==before.reverse_community and after.reverse_between==before.reverse_between,"reverse relation changed unexpectedly")
    local changed=before.personal~=after.personal
    mark("NEUTRAL_PASS changed="..tostring(changed).." from="..from.." to="..to.." online="..tostring(after.from_online).." before="..before.personal.." after="..after.personal)
    if not changed then mark("NEUTRAL_ALREADY choose positive-personal pair for actual mutation proof") end
    return {from=from,to=to,from_name=before.from_name,to_name=before.to_name,changed=changed,neutral=neutral}
end
function M.verify(sim,token)
    assert(type(token)=="table" and token.neutral==0,"use saved diagnostic token from prepare")
    local after=read(sim,token.from,token.to)
    assert(after.from_name==token.from_name and after.to_name==token.to_name,"wrong entities after reload")
    assert(after.personal==token.neutral,"personal relation not preserved across ordinary IX save/load")
    mark("RELOAD_PASS changed_before_save="..tostring(token.changed).." online_now="..tostring(after.from_online).." personal="..after.personal)
    return true
end
return M
