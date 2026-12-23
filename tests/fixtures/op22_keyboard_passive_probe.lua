-- OP-2.2 / IX-Ray read-only diagnostic probe; never auto-run on gameplay.
-- dofile/load this file in a diagnostic game harness after Lua registration.
-- Only call check_registration(); install_passive_observer() is separately opt-in.
local M = { presses = 0, releases = 0, action_lookups = 0 }
local function eq(got, expected, label)
    assert(got == expected, label .. ": " .. tostring(got) .. " != " .. tostring(expected))
end
local function report(message)
    if type(log) == "function" then log("[OP22_KEY_PROBE] " .. message)
    elseif type(printf) == "function" then printf("[OP22_KEY_PROBE] %s", message)
    else print("[OP22_KEY_PROBE] " .. message) end
end
function M.check_registration()
    eq(type(id_to_action_name), "function", "registered Lua global")
    if debug and debug.getinfo then
        local info = debug.getinfo(id_to_action_name, "S")
        eq(info and info.what, "C", "native rather than Lua shim")
    else
        report("debug.getinfo unavailable; native provenance is verified from engine export, not Lua introspection")
    end
    local expected = {
        kFWD = "forward", kJUMP = "jump", kUSE = "use",
        kSCORES = "scores", kINVENTORY = "inventory", kCUSTOM1 = "custom1",
    }
    for key, name in pairs(expected) do
        local id = key_bindings[key]
        eq(type(id), "number", key .. " native enum exported")
        eq(id_to_action_name(id), name, key .. " native mapping")
        report(key .. "=" .. tostring(id) .. " -> " .. name)
    end
    eq(type(key_bindings.kNOTBINDED), "number", "unbound sentinel exported")
    eq(id_to_action_name(key_bindings.kNOTBINDED), nil, "unbound lookup")
    eq(id_to_action_name(-1), nil, "unknown lookup")
    eq(id_to_action_name(2147483647), nil, "large unknown lookup")
    report("REGISTRATION_PASS")
    return true
end
-- Observer never calls or simulates input functions. It only records the real
-- callbacks that naturally arrive through actor_binder:on_keyboard_* and then
-- delegates untouched. Install after actor binder and key_handlers are loaded.
function M.install_passive_observer()
    assert(not M.original, "observer already installed")
    assert(key_handlers and type(key_handlers.handler_press) == "function" and type(key_handlers.handler_release) == "function" and type(key_handlers.get_handler_action) == "function", "actual key_handlers module is not loaded")
    local target = key_handlers
    local original = { press = target.handler_press, release = target.handler_release, lookup = target.get_handler_action }
    M.original = original
    M.target = target
    target.handler_press = function(key, action)
        M.presses = M.presses + 1
        if M.presses <= 8 then report("actual PRESS key=" .. tostring(key) .. " id=" .. tostring(action) .. " name=" .. tostring(action and id_to_action_name(action))) end
        return original.press(key, action)
    end
    target.handler_release = function(key, action)
        M.releases = M.releases + 1
        if M.releases <= 8 then report("actual RELEASE key=" .. tostring(key) .. " id=" .. tostring(action) .. " name=" .. tostring(action and id_to_action_name(action))) end
        return original.release(key, action)
    end
    target.get_handler_action = function(id)
        M.action_lookups = M.action_lookups + 1
        if M.action_lookups <= 8 then report("actual GET_HANDLER_ACTION id=" .. tostring(id) .. " name=" .. tostring(id_to_action_name(id))) end
        return original.lookup(id)
    end
    M.wrapper_press, M.wrapper_release, M.wrapper_lookup = target.handler_press, target.handler_release, target.get_handler_action
    report("PASSIVE_OBSERVER_INSTALLED; waiting for naturally arriving key callbacks")
end
function M.finish_passive_observer()
    assert(M.original and M.target, "observer is not installed")
    local target, original = M.target, M.original
    -- Do not overwrite another diagnostic module's changes.
    if target.handler_press == M.wrapper_press then target.handler_press = original.press end
    if target.handler_release == M.wrapper_release then target.handler_release = original.release end
    if target.get_handler_action == M.wrapper_lookup then target.get_handler_action = original.lookup end
    M.original, M.target = nil, nil
    report("PASSIVE_COUNTS press=" .. M.presses .. " release=" .. M.releases .. " action_lookups=" .. M.action_lookups)
    if M.presses > 0 and M.releases > 0 and M.action_lookups > 0 then
        report("PASSIVE_CALLBACK_PASS")
        return true
    end
    report("PASSIVE_CALLBACK_PENDING; no assertion of callback success from absence of live input")
    return false
end
return M
