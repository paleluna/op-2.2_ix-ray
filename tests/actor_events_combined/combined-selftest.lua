-- Synthetic isolated Lua module test. Does not launch game or generate game events.
local source=assert(arg[1])
local function trial(case_name)
    local now, active, logs, pending, delegated=0,false,{},{},0
    local evidence=""
    local fake_io={}
    function fake_io.open(path,mode)
        assert(mode=="a+"); assert(path:match("^_appdata_ixray_/op22_actor_events_")); local f={}
        function f:seek() return 0 end
        function f:read() return evidence:match("^([^\n]*)\n") end
        function f:write(s) evidence=evidence..s;return self end
        function f:flush()return true end
        function f:close()return true end
        return f
    end
    local actor,other={},{}; function actor:id()return 7 end; function other:id()return 8 end
    function actor:has_info()return active end
    local ids={infoportion_disable=71,on_object_hit=72,on_before_actor_change_level=73,on_after_fail_actor_change_level=74}
    if case_name=="missing" then ids.infoportion_disable=nil end
    local enable,disable=function()end,function()end
    local function original(...)delegated=delegated+1;return "delegated",select("#",...)end
    local env={callback=ids,callback_hit={process=original},callback_info={info_enable_callback=enable,info_disable_callback=disable},time_global=function()return now end,io=fake_io,log=nil}
    function actor:give_info_portion(id) if not active then active=true;env.callback_info.info_enable_callback(self,id) end end
    function actor:disable_info_portion(id)
        local was=active;active=false
        if was or case_name=="duplicate" then env.callback_info.info_disable_callback(self,id) end
    end
    setmetatable(env,{__index=_G});local chunk=assert(loadfile(source));setfenv(chunk,env);chunk()
    env.startup_begin(actor);for _,name in ipairs({"infoportion_disable","on_object_hit","on_before_actor_change_level","on_after_fail_actor_change_level"}) do if ids[name] then env.registered(actor,name,function()end) else env.missing(actor,name) end end;env.startup_done(actor)
    env.tick(actor)
    if case_name=="abort" then env.stop("actor_net_destroy")
    elseif case_name=="event" then local rv,n=env.callback_hit.process(other,nil,nil,"sample_section",5,"bone",1.0,2);assert(rv=="delegated" and n==8 and delegated==1) end
    if case_name~="abort" then for i=1,5 do now=i*1000;env.tick(actor) end;now=46000;env.tick(actor) end
    local text=evidence
    assert(text:find("MODULE_LOADED",1,true),text)
    assert(text:find("FIRST_TICK",1,true),text)
    assert(text:find(case_name=="missing" and "STARTUP=FAIL" or "STARTUP=PASS",1,true),text)
    local info_expected=(case_name=="missing" or case_name=="duplicate") and "[OP22-INFO-DISABLE-PROBE] FAIL" or case_name=="abort" and "[OP22-INFO-DISABLE-PROBE] PARTIAL" or "[OP22-INFO-DISABLE-PROBE] PASS"
    assert(text:find(info_expected,1,true),text)
    assert(text:find(case_name=="event" and "EVENT=PASS" or "EVENT=PARTIAL",1,true),text)
    assert(env.callback_info.info_enable_callback==enable and env.callback_info.info_disable_callback==disable and env.callback_hit.process==original,"originals not restored")
    if case_name~="abort" then assert(not active,"fixture remains") end
    print(case_name.." PASS (expected outcomes, originals restored)")
end
for _,case in ipairs({"no_event","event","missing","duplicate","abort"})do trial(case)end
