-- Isolated native UUID registration probe; no pcall, asserts, storage or game state.
-- Run alone BEFORE any intentional Lua error/packet diagnostic in a disposable fresh game.
local M={}
function M.run(count)
    count=count or 1
    local emit=engine_log or log or print
    local function mark(s) emit("[OP22_UUID_ISOLATED] "..s) end
    mark("BEGIN count="..tostring(count))
    if type(count)~="number" or count<1 or count>1024 or count~=math.floor(count) then
        mark("FAIL invalid count")
        return false,"invalid count"
    end
    local f=rawget(_G,"generate_uuid")
    mark("EXPORT type="..type(f))
    if type(f)~="function" then mark("FAIL export missing"); return false,"export missing" end
    local seen={}
    for i=1,count do
        local checkpoint=(i==1 or i==2 or i==16 or i==128 or i==count)
        if checkpoint then mark("BEFORE_CALL i="..i) end
        local id=f() -- deliberately plain call, no pcall or assert
        local kind=type(id)
        if checkpoint then mark("AFTER_CALL i="..i.." type="..kind) end
        if kind~="string" then mark("FAIL return_type="..kind.." i="..i); return false,"wrong return type" end
        if checkpoint then mark("LENGTH i="..i.." n="..#id) end
        if #id~=32 or id:sub(9,9)~="-" or id:sub(14,14)~="-" or id:sub(19,19)~="-" or id:sub(24,24)~="-" then
            mark("FAIL shape i="..i); return false,"shape"
        end
        local data,n=id:gsub("-","")
        if n~=4 or #data~=28 or not data:match("^[0-9A-Z]+$") then
            mark("FAIL alphabet i="..i); return false,"alphabet"
        end
        if seen[id] then mark("FAIL duplicate i="..i); return false,"collision" end
        seen[id]=true
    end
    mark("PASS count="..count)
    return true
end
return M
