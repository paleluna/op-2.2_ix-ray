-- Read-only OP-2.2 spawn-story lookup fixture for current loose all.spawn.
-- Never creates/releases/changes an object or touches a save. Test on existing fresh IX world.
local M={}
local function mark(s) (engine_log or log or print)("[OP22_SPAWN_LOOKUP] "..s) end
local function eq(got,expected,label)
    if got~=expected then mark("FAIL "..label.." got="..tostring(got).." expected="..tostring(expected)); return false end
    return true
end
function M.run_positive(sim)
    if not sim then mark("FAIL no existing ALife simulator"); return false end
    -- These values were directly decoded from actual all.spawn native graph and OP v118 object packet.
    -- Both SSIDs unique; template vertex zero is valid, not a missing value.
    for _,pair in ipairs({{800001,0},{900080,14214},{417,5119}}) do
        mark("BEFORE_POSITIVE ssid="..pair[1])
        local id=sim:spawn_id(pair[1])
        if not eq(id,pair[2],"template vertex ID for "..pair[1]) then return false end
        if not eq(sim:valid_spawn_id(id,true),true,"actual graph vertex valid") then return false end
    end
    mark("POSITIVE_PASS vertices=0,14214,5119")
    return true
end
function M.run_missing(sim)
    if not sim then mark("FAIL no existing ALife simulator"); return false end
    -- This ID was absent in all 24708 actual parsed template packets. Original emits one warning.
    -- Keep separate from a zero-unexpected-warnings smoke test.
    local ssid=2147483647
    mark("BEFORE_MISSING ssid="..ssid)
    local id=sim:spawn_id(ssid)
    mark("AFTER_MISSING type="..type(id).." id="..tostring(id))
    if not eq(id,65535,"original missing u16 sentinel") then return false end
    if not eq(sim:valid_spawn_id(id,true),false,"missing sentinel not a graph vertex") then return false end
    mark("MISSING_PASS sentinel=65535 invalid=false")
    return true
end
return M
