-- Opt-in data utility test only. Does not read/write any inventory or gameplay state.
local M={}
function M.check(count)
    count=count or 1024
    assert(type(generate_uuid)=="function","native global missing; compile first")
    if debug and debug.getinfo then assert(debug.getinfo(generate_uuid,"S").what=="C","expected native function") end
    local seen={}
    for i=1,count do
        local id=generate_uuid()
        assert(type(id)=="string" and #id==32,"length/type")
        assert(id:sub(9,9)=="-" and id:sub(14,14)=="-" and id:sub(19,19)=="-" and id:sub(24,24)=="-","separators")
        local data,n=id:gsub("-","")
        assert(n==4 and #data==28 and data:match("^[0-9A-Z]+$"),"alphabet/shape")
        assert(not seen[id],"duplicate id")
        seen[id]=true
    end
    if type(log)=="function" then log("[OP22_UUID_PROBE] PASS "..count) end
    return true
end
return M
