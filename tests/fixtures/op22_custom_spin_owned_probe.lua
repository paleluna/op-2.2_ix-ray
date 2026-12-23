-- Detached, Lua-owned diagnostic UI root. Pass loaded 18-custom-spin-probe.lua module.
-- No production Matras instance, no game menu registration, no sleep/wait or input.
local M={}
function M.run(probe)
    assert(type(probe)=="table" and type(probe.create_and_check)=="function","load selector probe")
    local parent=CUIWindow()
    parent:Init(0,0,1024,768)
    parent:Show(false)
    assert(not parent:IsAutoDelete(),"diagnostic parent must remain Lua-owned")
    local ok,state=pcall(probe.create_and_check,parent)
    local failure=nil
    if ok then
        -- Raw-pointer factory children are parent-owned; detach frame once.
        -- Native DetachChild deletes frame, spin, descendants and callback closure.
        if not (state.frame:IsAutoDelete() and state.spin:IsAutoDelete()) then
            failure="factory children must be auto-deleted"
        else
            parent:DetachChild(state.frame)
        end
        state=nil -- never call child references after DetachChild
    else
        failure=tostring(state)
        state=nil
    end
    parent=nil -- GC destroys standalone Lua-owned parent and any remaining children
    collectgarbage("collect")
    if failure then error(failure) end
    if type(log)=="function" then log("[OP22_CUSTOM_SPIN] OWNED_TREE_DISPOSAL_PASS") end
    return true
end
return M
