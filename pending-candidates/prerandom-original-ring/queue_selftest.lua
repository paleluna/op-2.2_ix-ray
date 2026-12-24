local errors={}
function SemiLog(s) errors[#errors+1]=s end
local uuid_counter=0
function generate_uuid()
    uuid_counter=uuid_counter+1
    return string.format("%08X-0000-0000-0000-%08X",uuid_counter,uuid_counter+0x10000)
end
local uuid_calls=function() return uuid_counter end
local m_data={}
alife_storage_manager={get_state=function() return m_data end}
local function instantiate(bytes,expose)
    local ns=setmetatable({},{__index=_G})
    ns.keyvals=function(name) return ns.open(name) end
    local chunk=assert(loadstring(bytes..(expose and "\nreturn {mt=queue_mt,unpack=queue_unpack,pack=queue_pack,uniform=queue_uniform}" or ""),"@op22_exact_module"))
    setfenv(chunk,ns)
    local localtest=chunk()
    return ns,localtest
end
local old=instantiate(BASELINE,false)
local managed=old.queues();local id=managed:new_queue(0,3);local oldq=managed:get_queue(id);local seen={}
for i=1,4 do local x=oldq:get_next();assert(not seen[x]);seen[x]=true end
assert(oldq.get_next_preview==nil and type(id)=="number")
print("BASELINE_REPRODUCED shuffled_without_replacement numeric_id no_preview")
local ns,private=instantiate(CANDIDATE,true)
local mgr=ns.queues();local function qs() return m_data.op22_values.OP2.op22_queues end
local mt=private.mt(5489)
local mt_expected={3499211612,581869302,3890346734,3586334585,545404204,4161255391,3922919429,949333985,2715962298,1323567403}
for _,v in ipairs(mt_expected) do assert(mt()==v) end
for _,v in ipairs({-2147483648,-1,0,1,255,256,2147483647}) do assert(private.unpack(private.pack(v),0)==v) end
print("MT19937_REFERENCE_AND_SIGNED_LE_PACK_PASS")
-- New queue cannot consume gameplay Lua RNG, at creation or later reads.
m_data={};math.randomseed(905);local baseline=math.random();local baseline2=math.random();math.randomseed(905);assert(math.random()==baseline)
local a=mgr:new_queue(3,9);assert(type(a)=="string" and #a==32 and a:sub(9,9)=="-")
local q=mgr:get_queue(a);local rec=qs().items[a];assert(rec.lo==3 and rec.hi==9 and rec.cursor==0 and rec.version==2 and #rec.sequence==4096 and rec.sequence:find("\0",1,true))
local initial=rec.sequence;assert(q:get_next_preview()==private.unpack(initial,0) and q:get_next_preview()==private.unpack(initial,0));local occurrence={};local count=0
for i=1,2048 do
    local e=private.unpack(initial,i%1024);local actual=q:get_next();assert(actual==e and q:get_next_preview()==actual and actual>=3 and actual<=9)
    occurrence[actual]=(occurrence[actual] or 0)+1
end
for i=3,9 do assert(occurrence[i]>0 and occurrence[i]>1);count=count+occurrence[i] end
assert(count==2048 and rec.cursor==0 and rec.sequence==initial and math.random()==baseline2)
local def=mgr:new_queue();local one=mgr:new_queue(7);local signed=mgr:new_queue(-2147483648,2147483647);local flat=mgr:new_queue(5,5)
assert(qs().items[def].lo==0 and qs().items[def].hi==1024 and qs().items[one].lo==0 and qs().items[one].hi==7)
local fq=mgr:get_queue(flat);assert(fq:get_next_preview()==5 and fq:get_next()==5);assert(mgr:get_queue(signed):get_next()>=-2147483648)
assert(not pcall(function() mgr:new_queue(5,4) end));assert(not pcall(function() mgr:new_queue(1.5) end))
print("FIXED_CIRCULAR_DUPLICATES_PREVIEW_OVERLOADS_PRIVATE_RNG_PASS")
-- Round-trip through actual compiled lmarshal.c in native Lua DLL.
for i=1,37 do q:get_next() end
local cursor=rec.cursor;local expected=q:get_next_preview();local originalseq=rec.sequence
local bytes=marshal.encode(m_data);assert(bytes:byte(1)==142 and bytes:find(originalseq,1,true));m_data=marshal.decode(bytes)
assert(q:get_next_preview()==expected and qs().items[a].cursor==cursor and qs().items[a].sequence==originalseq)
assert(q:get_next()==private.unpack(originalseq,(cursor+1)%1024));local ns2,private2=instantiate(CANDIDATE,true);local q2=ns2.queues():get_queue(a);assert(q2:get_next_preview()==q:get_next_preview())
print("ACTUAL_MARSHAL_BINARY_ROUNDTRIP_AND_REBOUND_WRAPPER_PASS bytes="..#bytes)
-- Current native saved old bag remains exact until exhausted; no identity reset.
m_data={op22_values={OP2={op22_queues={last=77,items={[77]={lo=0,hi=4,bag={1,4,0}}}}}}}
local b=mgr:get_queue(77);assert(b:get_next_preview()==0 and qs().items[77].version==nil);assert(b:get_next()==0 and b:get_next_preview()==0)
m_data=marshal.decode(marshal.encode(m_data));assert(b:get_next()==4 and b:get_next_preview()==4 and b:get_next()==1 and b:get_next_preview()==1)
assert(qs().items[77].version==nil and #qs().items[77].bag==0 and qs().last==77)
local v=b:get_next();assert(qs().items[77].version==2 and qs().items[77].cursor==1 and qs().items[77].bag==nil and b:get_next_preview()==v and qs().items[77].lo==0 and qs().items[77].hi==4)
print("LEGACY_PENDING_ORDER_ID_AND_MARSHAL_MIGRATION_PASS")
-- Exact actual healthy checkpoint local plain Marshal tables, never whole save execution.
local actual=marshal.decode(RAW_OLD_IX_QUEUES);local refs=marshal.decode(RAW_OLD_IX_RQUEUES);m_data={op22_values={OP2={op22_queues=actual}}}
assert(actual.last==882);local n=0;local first
for k,vv in pairs(refs) do n=n+1;assert(type(k)=="string" and type(vv)=="number" and actual.items[vv] and #actual.items[vv].bag==0);if not first or vv<first then first=vv end end
assert(n==882);local count=0;for k,qq in pairs(actual.items) do count=count+1;assert(type(k)=="number" and qq.version==nil) end;assert(count==882)
local wrap=mgr:get_queue(first);assert(actual.items[first].version==nil);wrap:get_next();assert(actual.items[first].version==2 and actual.items[first].cursor==1)
local changed=0;for k,qq in pairs(actual.items) do if qq.version then changed=changed+1 end end;assert(changed==1 and actual.last==882 and refs[next(refs)]<=882)
m_data=marshal.decode(marshal.encode(m_data));assert(wrap:get_next_preview()==private.unpack(qs().items[first].sequence,1));assert(qs().items[first].cursor==1)
print("EXACT_ACTUAL_OLD_IX_882_QUEUE_TABLE_LAZY_ONE_RING_PASS")
-- Bad data never silently resets or creates a generated replacement.
local bads={{lo=0,hi=2,bag={1,1}},{lo=0,hi=2,bag={[1]=1,[3]=2}},{lo=0,hi=2,bag={3}}, {lo=2,hi=1,bag={}}, {version=2,lo=0,hi=2,sequence="x",cursor=0},{version=2,lo=0,hi=2,sequence=string.rep("\0",4096),cursor=1024},{version=2,lo=0,hi=2,sequence=string.rep(private.pack(9),1024),cursor=0},{version=9,lo=0,hi=2}}
for i,broken in ipairs(bads) do
    m_data={op22_values={OP2={op22_queues={last=i,items={[i]=broken}}}}};local oldlog=#errors
    local ok=pcall(function() mgr:get_queue(i) end);assert(not ok and #errors==oldlog+1 and qs().items[i]==broken)
end
m_data={};local removed=mgr:new_queue(0,1);local oldwrapper=mgr:get_queue(removed);mgr:remove_queue(removed);assert(mgr:get_queue(removed)==nil and not pcall(function() oldwrapper:get_next() end))
print("MALFORMED_SAVED_QUEUE_WARNING_AND_NO_RESET_PASS rows="..#bads)
-- Typical new-campaign queue count, compact binary persistence and actual encode/decode.
m_data={};local before=os.clock();local mass={};for i=1,882 do mass[i]=mgr:new_queue(0,77) end;local gen=os.clock()-before
local b2=marshal.encode(m_data);local decoded=marshal.decode(b2);local items=decoded.op22_values.OP2.op22_queues.items;local total=0;local qcount=0
for id2,row in pairs(items) do qcount=qcount+1;assert(type(id2)=="string" and #row.sequence==4096 and row.cursor==0);total=total+#row.sequence end
assert(qcount==882 and total==882*4096 and #b2<4000000)
print("ACTUAL_MARSHAL_882_NEW_QUEUE_COMPACT_PASS queue_bytes="..total.." marshal_bytes="..#b2.." gen_cpu_seconds="..string.format("%.3f",gen))
print("ALL_NATIVE_LUA_DLL_AND_ACTUAL_MARSHAL_HARNESS_PASS")
