local manager = {}
local function state()
    local s=keyvals("OP2"):get("op22_queues",{last=0,items={}})
    if type(s)~="table" or type(s.items)~="table" or type(s.last)~="number" or s.last<0 or s.last>9007199254740991 or s.last~=math.floor(s.last) then
        local msg="OP22 invalid saved pre-random manager; no reset performed"
        if type(SemiLog)=="function" then SemiLog(msg) end
        error(msg,2)
    end
    return s
end

-- Original CPreRandomQueue pregenerates 1024 independent uniform values and
-- cycles that fixed sequence. Store exact LE u32 bytes (binary-safe Marshal
-- string), not 2048 Lua numbers/table entries per original quest queue.
local queue_size,queue_u32=1024,4294967296
local queue_bit=bit
local function queue_integer(x)
    return type(x)=="number" and x==math.floor(x) and x>=-2147483648 and x<=2147483647
end
local function queue_id_format(id)
    return type(id)=="string" and #id==32 and id:sub(9,9)=="-" and id:sub(14,14)=="-"
        and id:sub(19,19)=="-" and id:sub(24,24)=="-" and #id:gsub("-","")==28
        and not id:gsub("-",""):find("[^0-9A-Z]")
end
local function queue_uuid()
    local id=generate_uuid()
    assert(queue_id_format(id),"OP22 invalid native pre-random UUID")
    return id
end
local function queue_seed(id)
    local x=0
    for i=1,#id do
        local c=id:sub(i,i)
        if c~="-" then x=(x*36+tonumber(c,36))%queue_u32 end
    end
    return x
end

-- Private MT19937 stream, matching the original queue engine family. The
-- native UUID source supplies fresh seed entropy; no Lua global math.random
-- consumption, no claim of matching an old executable's entropy/seed state.
local function queue_mt(seed)
    assert(queue_bit and queue_bit.tobit,"OP22 pre-random MT19937 requires LuaJIT bit")
    local b=queue_bit
    local function mul(a,c)
        local lo,hi=b.band(a,65535),b.rshift(a,16)
        local cl,ch=c%65536,math.floor(c/65536)
        return (lo*cl+((lo*ch+hi*cl)%65536)*65536)%queue_u32
    end
    local m={b.tobit(seed)}
    for i=2,624 do
        local y=b.bxor(m[i-1],b.rshift(m[i-1],30))
        m[i]=b.tobit((mul(y,1812433253)+i-1)%queue_u32)
    end
    local index=625
    return function()
        if index>624 then
            for i=1,624 do
                local y=b.bor(b.band(m[i],0x80000000),b.band(m[i%624+1],0x7fffffff))
                local v=b.bxor(m[(i+396)%624+1],b.rshift(y,1))
                if b.band(y,1)~=0 then v=b.bxor(v,0x9908b0df) end
                m[i]=v
            end
            index=1
        end
        local y=m[index];index=index+1
        y=b.bxor(y,b.rshift(y,11))
        y=b.bxor(y,b.band(b.lshift(y,7),0x9d2c5680))
        y=b.bxor(y,b.band(b.lshift(y,15),0xefc60000))
        y=b.bxor(y,b.rshift(y,18))
        return y<0 and y+queue_u32 or y
    end
end
local queue_rng
local function queue_uniform(lo,hi)
    if not queue_rng then queue_rng=queue_mt(queue_seed(queue_uuid())) end
    local span=hi-lo+1
    local limit=queue_u32-queue_u32%span
    local draw
    repeat draw=queue_rng() until draw<limit
    return lo+draw%span
end
local function queue_pack(x)
    if x<0 then x=x+queue_u32 end
    local b=queue_bit
    return string.char(b.band(x,255),b.band(b.rshift(x,8),255),b.band(b.rshift(x,16),255),b.rshift(x,24))
end
local function queue_unpack(sequence,cursor)
    local i=cursor*4+1
    local a,b,c,d=sequence:byte(i,i+3)
    local x=a+b*256+c*65536+d*16777216
    return x>=2147483648 and x-queue_u32 or x
end
local function queue_bad(id,reason)
    local msg="OP22 invalid saved pre-random queue "..tostring(id)..": "..reason
    if type(SemiLog)=="function" then SemiLog(msg) end
    error(msg,3)
end
local verified_queues=setmetatable({},{__mode="k"})
local function queue_validate(q,id)
    if type(q)~="table" then queue_bad(id,"not a table") end
    if not queue_integer(q.lo) or not queue_integer(q.hi) or q.lo>q.hi then queue_bad(id,"invalid inclusive bounds") end
    if q.version==2 then
        if type(q.sequence)~="string" or #q.sequence~=queue_size*4 or not queue_integer(q.cursor) or q.cursor<0 or q.cursor>=queue_size or q.bag~=nil or q.legacy_current~=nil then queue_bad(id,"invalid fixed sequence/cursor") end
        if not verified_queues[q] then
            for i=0,queue_size-1 do
                local x=queue_unpack(q.sequence,i)
                if x<q.lo or x>q.hi then queue_bad(id,"sequence value outside bounds") end
            end
        end
    elseif q.version==nil then
        if type(q.bag)~="table" or q.sequence~=nil or q.cursor~=nil then queue_bad(id,"invalid legacy bag") end
        if q.legacy_current~=nil and (not queue_integer(q.legacy_current) or q.legacy_current<q.lo or q.legacy_current>q.hi) then queue_bad(id,"invalid legacy current") end
        if not verified_queues[q] then
            local seen,n={},#q.bag
            if n>q.hi-q.lo+1 then queue_bad(id,"oversize legacy bag") end
            local count=0
            for k,x in pairs(q.bag) do
                if not queue_integer(k) or k<1 or k>n or not queue_integer(x) or x<q.lo or x>q.hi or seen[x] then queue_bad(id,"invalid legacy bag value/index") end
                seen[x]=true;count=count+1
            end
            if count~=n then queue_bad(id,"sparse legacy bag") end
        end
    else queue_bad(id,"unknown version") end
    verified_queues[q]=true
end
local function queue_build(q)
    local values={}
    for i=1,queue_size do values[i]=queue_pack(queue_uniform(q.lo,q.hi)) end
    local seq=table.concat(values)
    -- Publish only a complete ring. Old numeric queue IDs and remaining bag
    -- values are preserved; an exhausted old bag becomes a new fixed ring.
    q.sequence=seq;q.cursor=0;q.version=2;q.bag=nil;q.legacy_current=nil
    verified_queues[q]=true
end
function manager:new_queue(lo,hi)
    if lo==nil and hi==nil then lo,hi=0,1024 elseif hi==nil then lo,hi=0,lo end
    assert(queue_integer(lo) and queue_integer(hi) and lo<=hi,"OP22 invalid pre-random queue bounds")
    local s=state()
    local id
    for i=1,32 do
        local v=queue_uuid()
        if s.items[v]==nil then id=v;break end
    end
    assert(id,"OP22 failed to allocate unique pre-random queue UUID")
    local q={lo=lo,hi=hi}
    queue_build(q)
    s.items[id]=q
    return id
end
function manager:remove_queue(id)
    local s=state()
    if s.items[id]==nil and type(SemiLog)=="function" then SemiLog("OP22 pre-random queue not found: "..tostring(id)) end
    s.items[id]=nil
end
function manager:get_queue(id)
    local q=state().items[id]
    if q==nil then return nil end
    queue_validate(q,id)
    local function get(preview)
        -- Re-resolve the current saved-state table each call, never dereference
        -- a stale old manager table after load or an explicitly removed queue.
        local a=state().items[id]
        if a==nil then queue_bad(id,"removed or missing") end
        queue_validate(a,id)
        if a.version==nil then
            if preview then
                -- The previous bag shim never saved its last result. Preserve
                -- any known post-migration result, otherwise preview next pending.
                if a.legacy_current~=nil then return a.legacy_current end
                if #a.bag>0 then return a.bag[#a.bag] end
            elseif #a.bag>0 then
                local x=table.remove(a.bag);a.legacy_current=x;return x
            end
            queue_build(a)
        end
        if not preview then a.cursor=(a.cursor+1)%queue_size end
        return queue_unpack(a.sequence,a.cursor)
    end
    return {get_next=function() return get(false) end,get_next_preview=function() return get(true) end}
end
function queues() return manager end
