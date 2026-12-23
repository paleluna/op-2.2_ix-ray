-- Standalone LuaJIT harness, not a game/engine invocation.
local source = assert(arg[1], "probe path required")
local function trial(mode, expected)
    local now, active, logs, pending = 0, false, {}, {}
    local actor = {}
    function actor:id() return 7 end
    function actor:has_info(id) return active end
    local env = {callback = {infoportion_disable = 100}, callback_info = {}, log = function(msg) logs[#logs+1] = msg end, time_global = function() return now end}
    setmetatable(env, {__index = _G})
    local enable = function() end
    local disable = function() end
    env.callback_info.info_enable_callback = enable
    env.callback_info.info_disable_callback = disable
    function actor:give_info_portion(id)
        if not active then active = true; env.callback_info.info_enable_callback(self, id) end
        pending[#pending+1] = function() if not active then error("unexpected late echo") end end
    end
    function actor:disable_info_portion(id)
        local was = active
        active = false
        if mode == "wrong_state" and was then
            active = true; env.callback_info.info_disable_callback(self, id); active = false
        elseif was or mode == "duplicate" then
            env.callback_info.info_disable_callback(self, id)
        end
        pending[#pending+1] = function()
            if mode == "duplicate" then env.callback_info.info_disable_callback(self, id) end
        end
    end
    local chunk = assert(loadfile(source)); setfenv(chunk, env); chunk()
    for i = 1, 8 do
        env.tick(actor)
        for _, fn in ipairs(pending) do fn() end
        pending = {}; now = now + 1000
    end
    local result = logs[#logs]
    assert(result and result:find(expected, 1, true), tostring(result))
    assert(env.callback_info.info_enable_callback == enable and env.callback_info.info_disable_callback == disable, "hooks not restored")
    assert(not active, "fixture still present")
    print(mode .. ": " .. result)
end
trial("normal", "PASS")
trial("duplicate", "FAIL")
trial("wrong_state", "FAIL")
