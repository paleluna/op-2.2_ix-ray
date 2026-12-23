-- Isolated synthetic Lua test only; never launches an engine or causes an in-world event.
local source=assert(arg[1])
local function trial(case_name)
    local now, logs, delegated = 0, {}, 0
    local actor, other={},{}
    function actor:id() return 7 end
    function other:id() return 8 end
    local ids={infoportion_disable=71,on_object_hit=72,on_before_actor_change_level=73,on_after_fail_actor_change_level=74}
    if case_name=="missing" then ids.on_before_actor_change_level=nil end
    if case_name=="alias" then ids.on_after_fail_actor_change_level=ids.on_object_hit end
    local function original(...) delegated=delegated+1; return "delegated",select("#",...) end
    local env={callback=ids,callback_hit={process=original},time_global=function() return now end,log=function(s) logs[#logs+1]=s end}
    setmetatable(env,{__index=_G}); local chunk=assert(loadfile(source));setfenv(chunk,env);chunk()
    env.startup_begin(actor)
    for _,name in ipairs({"infoportion_disable","on_object_hit","on_before_actor_change_level","on_after_fail_actor_change_level"}) do
        if ids[name]~=nil then env.registered(actor,name,function()end) else env.missing(actor,name) end
    end
    env.startup_done(actor)
    local full=table.concat(logs,"\n")
    local startup_expected=(case_name=="missing" or case_name=="alias") and "STARTUP=FAIL" or "STARTUP=PASS"
    assert(full:find(startup_expected,1,true),full)
    env.tick(actor)
    if case_name=="partial_event" or case_name=="full" or case_name=="invalid" then
        local rv,n=env.callback_hit.process(actor,nil,nil,"sample_section",5,"bone",1.0,2)
        assert(rv=="delegated" and n==8 and delegated==1,"observer altered original return or count")
    end
    if case_name=="full" then
        local rv,n=env.callback_hit.process(other,actor,nil,"",65535,"",0.1,2)
        assert(rv=="delegated" and n==8 and delegated==2)
    elseif case_name=="invalid" then
        local rv,n=env.callback_hit.process(actor,nil,nil,nil,5,"bone",1.0,2)
        assert(rv=="delegated" and n==8 and delegated==2)
    end
    now=46000;env.tick(actor)
    local summary=logs[#logs]
    local expected=case_name=="invalid" and "EVENT=FAIL" or (case_name=="full" or case_name=="partial_event") and "EVENT=PASS" or "EVENT=PARTIAL"
    assert(summary:find(expected,1,true),summary)
    if case_name=="no_event" then assert(summary:find("no_event=true",1,true),summary) end
    if case_name=="full" then assert(summary:find("COVERAGE=SHAPE_PASS",1,true),summary) else assert(summary:find("COVERAGE=PARTIAL",1,true),summary) end
    assert(env.callback_hit.process==original,"original not restored")
    print(case_name.." "..summary)
end
for _,case in ipairs({"no_event","missing","alias","partial_event","full","invalid"}) do trial(case) end
