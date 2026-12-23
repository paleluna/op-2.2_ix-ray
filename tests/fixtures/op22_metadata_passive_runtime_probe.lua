-- Diagnostic module only; read-only existing in-world objects.
-- No engine state mutation, Lua callback injection, synthetic input, spawn, save,
-- inventory moves, reloads, firing, selection changes, or dialogue start/stop.
-- After compiling relevant candidates, load deliberately in root diagnostic harness.
local M = {}
local function eq(got, expected, label)
    assert(got == expected, label .. ": " .. tostring(got) .. " != " .. tostring(expected))
end
local function report(message)
    if type(log) == "function" then log("[OP22_META_PROBE] " .. message)
    elseif type(printf) == "function" then printf("[OP22_META_PROBE] %s", message)
    else print("[OP22_META_PROBE] " .. message) end
end
local function has(obj, name)
    if obj == nil then return false end
    local ok, value = pcall(function() return obj[name] end)
    return ok and type(value) == "function"
end
local function expected_slot(item)
    if not item or not config or not has(config,"line_exist") or not has(config,"r_s32") then return nil end
    local ok, number = pcall(function()
        if not config:line_exist(item:section(), "slot") then return nil end
        local slot = config:r_s32(item:section(), "slot")
        return slot == -1 and 0 or slot + 1
    end)
    return ok and number or nil
end
local function existing_items(actor, supplied)
    local out = {slot_item=supplied.slot_item, slot_expected=supplied.slot_expected, metadata_item=supplied.metadata_item, count_item=supplied.count_item, weight_item=supplied.weight_item, non_owner_item=supplied.non_owner_item}
    if not actor or not has(actor, "iterate_inventory") then return out end
    -- IX IterateInventory passes explicit object context, then actual client item.
    -- Returning false continues enumeration; never modify current inventory.
    actor:iterate_inventory(function(_, item)
        if not out.weight_item and has(item, "weight") then out.weight_item=item end
        if not out.non_owner_item and has(item,"weight") then out.non_owner_item=item end
        if not out.slot_item then
            local expected=expected_slot(item)
            if expected~=nil and expected > 0 then out.slot_item=item; out.slot_expected=expected end
        end
        if not out.metadata_item and has(item,"is_weapon") and item:is_weapon() then out.metadata_item=item end
        if not out.count_item and has(item,"is_ammo") and item:is_ammo() then out.count_item=item end
        return false
    end, actor)
    return out
end
function M.run(opts)
    opts=opts or {}
    local actor=opts.actor or (db and db.actor)
    local result={passed=0, failed=0, pending=0, cases={}}
    local function record(name,status,detail)
        result.cases[#result.cases+1]={name=name,status=status,detail=detail}
        if status=="PASS" then result.passed=result.passed+1
        elseif status=="FAIL" then result.failed=result.failed+1
        else result.pending=result.pending+1 end
        report(status .. " " .. name .. (detail and (": "..tostring(detail)) or ""))
    end
    local function test(name, receiver, required, body)
        if not receiver then record(name,"PENDING","no existing positive receiver in current save"); return end
        for _,n in ipairs(required) do
            if not has(receiver,n) then
                record(name,opts.expect_all and "FAIL" or "PENDING","missing method "..n.."; compile relevant native patch first")
                return
            end
        end
        local ok, detail=pcall(body)
        if ok then record(name,"PASS",detail) else record(name,"FAIL",tostring(detail)) end
    end
    if not actor then record("actor","PENDING","actor not yet in world"); return result end
    local ok,items=pcall(existing_items,actor,opts)
    if not ok then record("enumerate actual inventory","FAIL",tostring(items)); return result end
    local slot=items.slot_item
    test("get_slot/current configured slot",slot,{"get_slot","section"},function()
        local expected=items.slot_expected or expected_slot(slot)
        assert(expected~=nil,"expected IX configured BaseSlot unavailable; supply opts.slot_expected explicitly")
        local actual=slot:get_slot(); eq(type(actual),"number","slot type"); eq(actual,expected,"configured BaseSlot, not current placement")
        return slot:section() .. "=" .. tostring(actual)
    end)
    local metadata=items.metadata_item
    test("current_ammo_type/existing selected index",metadata,{"current_ammo_type","get_ammo_type","section"},function()
        local actual=metadata:current_ammo_type(); eq(type(actual),"number","metadata index type"); eq(actual,metadata:get_ammo_type(),"same active current index")
        return metadata:section() .. " index=" .. tostring(actual)
    end)
    test("current_ammo_section/real existing section",metadata,{"current_ammo_section","section"},function()
        local section=metadata:current_ammo_section(); eq(type(section),"string","section type"); assert(section~="","empty section")
        if opts.ammo_section_expected then eq(section,opts.ammo_section_expected,"independently known active section")
        elseif config and has(config,"section_exist") then assert(config:section_exist(section),"section missing from existing game config") end
        return metadata:section() .. " current section=" .. section
    end)
    local count=items.count_item
    test("get_ammo_left/existing box count",count,{"get_ammo_left","ammo_get_count","section"},function()
        local actual=count:get_ammo_left(); eq(type(actual),"number","count type"); eq(actual,count:ammo_get_count(),"same count as existing IX getter")
        assert(actual>=0 and actual<65535,"invalid count on real positive receiver")
        return count:section() .. " count=" .. tostring(actual)
    end)
    local weight=items.weight_item
    test("item_weight/read-only getter",weight,{"item_weight","weight","section"},function()
        local actual=weight:item_weight(); eq(type(actual),"number","weight type"); assert(math.abs(actual-weight:weight())<0.0001,"native weight getter mismatch")
        return weight:section() .. " weight=" .. tostring(actual)
    end)
    local graph=game_graph and game_graph()
    test("level_name_by_gvid/actual graph vertex",graph,{"level_name_by_gvid","valid_vertex_id","vertex"},function()
        local gvid=actor:game_vertex_id(); assert(graph:valid_vertex_id(gvid),"actor current game graph vertex invalid")
        local level_id=graph:vertex(gvid):level_id(); local expected=alife():level_name(level_id)
        local actual=graph.level_name_by_gvid(gvid) -- original dot call: NO self
        eq(type(actual),"string","level name type"); eq(actual,expected,"same current level from existing graph/map API")
        return tostring(gvid) .. " -> " .. actual
    end)
    test("level_name_by_gvid/invalid vertex",graph,{"level_name_by_gvid","valid_vertex_id"},function()
        local id=2147483647; eq(graph:valid_vertex_id(id),false,"known-invalid graph vertex")
        eq(graph.level_name_by_gvid(id),"","invalid vertex returns original empty string convention")
    end)
    if has(actor,"is_talking") and actor:is_talking() then
        if opts.talk_partner then
            test("get_talk_partner/existing active dialogue",actor,{"get_talk_partner"},function()
                local actual=actor:get_talk_partner(); assert(actual,"nil inside active dialogue"); eq(actual:id(),opts.talk_partner:id(),"independently verified dialogue partner")
                return actual:name()
            end)
        else
            record("get_talk_partner/existing active dialogue","PENDING","supply independently identified current partner; do not infer from same API")
        end
    else
        test("get_talk_partner/outside dialogue",actor,{"get_talk_partner"},function() eq(actor:get_talk_partner(),nil,"nil outside actual dialogue") end)
        record("get_talk_partner/active dialogue","PENDING","no dialogue naturally active; do not start one automatically")
    end
    if opts.invalid_cases then
        -- Original error logging on non-owner/non-item receivers is expected; run
        -- separately from a zero-error smoke test. None of these calls mutates state.
        test("get_slot/invalid non-item actor",actor,{"get_slot"},function() eq(actor:get_slot(),0,"invalid fallback") end)
        test("current_ammo_section/invalid non-weapon actor",actor,{"current_ammo_section"},function() eq(actor:current_ammo_section(),nil,"invalid nil") end)
        test("current_ammo_type/invalid non-weapon actor",actor,{"current_ammo_type"},function() eq(actor:current_ammo_type(),4294967295,"unsigned 32-bit original invalid sentinel") end)
        test("get_ammo_left/invalid non-ammo actor",actor,{"get_ammo_left"},function() eq(actor:get_ammo_left(),65535,"unsigned 16-bit original invalid sentinel") end)
        test("item_weight/invalid non-item actor",actor,{"item_weight"},function() eq(actor:item_weight(),0,"invalid native weight fallback") end)
        local invalid=items.non_owner_item
        test("get_talk_partner/invalid non-owner item",invalid,{"get_talk_partner"},function() eq(invalid:get_talk_partner(),nil,"invalid nil") end)
    else record("invalid receiver subset","PENDING","opts.invalid_cases is false; deliberate native diagnostic logs should run separately") end
    report("SUMMARY pass="..result.passed.." fail="..result.failed.." pending="..result.pending)
    return result
end
return M
