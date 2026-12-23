-- UI test only: create a disposable custom spin under a diagnostic parent.
-- Never pass a production Matras/option window or invoke the Sleep action.
local M={}
local function eq(got, expected, label) assert(got==expected,label..": "..tostring(got).." != "..tostring(expected)) end
function M.create_and_check(parent)
    assert(parent,"explicit disposable diagnostic parent required")
    local xml=CScriptXmlInit()
    xml:ParseFile("ui_matras_wnd.xml")
    local frame=xml:InitStatic("dialog",parent)
    local spin=xml:InitSpinTextCustom("dialog:spin_sleep_time",frame)
    assert(spin,"custom spin missing; compile first")
    eq(spin:GetSelectedId(),-1,"empty selection")
    spin:AddItem("test_alpha",11)
    spin:AddItem("test_beta",42)
    spin:AddItem("test_gamma",99)
    eq(spin:GetSelectedId(),11,"first row selected")
    eq(spin:GetSelectedText(),"test_alpha","raw first text")
    eq(spin:GetIdByIndex(0),11,"zero-based index")
    eq(spin:GetIdByIndex(2),99,"third row ID")
    eq(spin:GetIdByIndex(-1),-1,"invalid index")
    eq(spin:GetTextByIndex(9),"","invalid text index")
    local clicks={}
    spin:SetSpinButtonCallback(function(old_index,new_index)
        clicks[#clicks+1]={old_index,new_index,spin:GetSelectedId()}
        if type(log)=="function" then log("[OP22_CUSTOM_SPIN] click old="..old_index.." new="..new_index.." id="..spin:GetSelectedId()) end
    end)
    spin:SetSelectedId(42)
    eq(spin:GetSelectedId(),42,"select by ID, not index")
    eq(spin:GetSelectedText(),"test_beta","selected raw text")
    spin:SetSelectedText("test_gamma")
    eq(spin:GetSelectedId(),99,"select by raw text")
    spin:SetSelectedId(123456)
    eq(spin:GetSelectedId(),-1,"missing ID clears")
    eq(spin:GetSelectedText(),"","missing ID blank")
    spin:SetSelectedText("missing_text")
    eq(spin:GetSelectedId(),-1,"missing text clears")
    spin:SetSelectedId(42)
    eq(#clicks,0,"programmatic changes are not click callbacks")
    if type(log)=="function" then log("[OP22_CUSTOM_SPIN] SELECTOR_PASS; optional real arrow input pending") end
    -- Optional manual arrow click in this diagnostic UI (not actual sleep button)
    -- from current row index 1 must yield 0 or 2 and selected ID 11 or 99.
    return {frame=frame,spin=spin,clicks=clicks,check_first_click=function()
        if #clicks==0 then return false,"no real arrow click observed" end
        local c=clicks[1]
        eq(c[1],1,"old row index, not ID")
        assert((c[2]==0 and c[3]==11) or (c[2]==2 and c[3]==99),"new row index/ID mismatch")
        if type(log)=="function" then log("[OP22_CUSTOM_SPIN] ACTUAL_ARROW_CALLBACK_PASS") end
        return true
    end}
end
return M
