-- OP-2.2 UI diagnostic only; no production options/menu/quest/actor actions.
local M={}
local function mark(s) (engine_log or log or print)("[OP22_UI_COMPAT] "..s) end
local function eq(got,expected,label) assert(got==expected,label..": "..tostring(got).." != "..tostring(expected)) end
local function test_widget(w,label)
    assert(w and w:IsAutoDelete(),"native factory child must be parent-owned")
    w:SetText("OP22_DIAGNOSTIC_CAPTION")
    local width,height=w:GetWidth(),w:GetHeight()
    local visible=w:GetText()
    mark("BEFORE_HINT "..label)
    w:SetHintText("OP22 temporary tooltip 100% literal")
    w:SetHintText("OP22 replacement tooltip")
    w:SetHintText("")
    eq(w:GetText(),visible,"hint must not overwrite caption "..label)
    eq(w:GetWidth(),width,"hint must not resize width "..label)
    eq(w:GetHeight(),height,"hint must not resize height "..label)
    mark("HINT_BINDING_PASS "..label)
end
function M.run_hint_hidden()
    local root=CUIWindow()
    root:Init(0,0,1024,768)
    root:Show(false)
    local ok,err=pcall(function()
        local xml=CScriptXmlInit()
        xml:ParseFile("ui_creator.xml") -- actual option templates, no options_item or hint attributes
        local caption=xml:InitStatic("edit_element_template:caption",root)
        local check=xml:InitCheck("check_element_template",root)
        local button=xml:Init3tButton("button_template",root)
        test_widget(caption,"CUIStatic")
        test_widget(check,"CUICheckButton")
        test_widget(button,"CUI3tButton")
        -- Native DetachChild deletes each auto-owned widget. Never invoke child after.
        root:DetachChild(caption)
        root:DetachChild(check)
        root:DetachChild(button)
        caption,check,button=nil,nil,nil
    end)
    root=nil
    collectgarbage("collect")
    if not ok then mark("HINT_FAIL "..tostring(err)); return false end
    mark("HIDDEN_HINT_PASS registration/ownership/caption size only; real hover not exercised")
    return true
end
local default_font="ui_font_letterica18_russian"
local default_color=0xff08a315
local function disposable_hud(confirmation)
    assert(confirmation=="DISPOSABLE_IX_WORLD","explicit disposable-world flag required; no production HUD overlay")
    local hud=get_hud()
    assert(hud,"actual existing HUD required")
    return hud
end
function M.run_hud_hidden(confirmation)
    local hud=disposable_hud(confirmation)
    mark("BEFORE_HUD_EMPTY_TEXT")
    hud:SetCustomText("")
    mark("BEFORE_HUD_FONT")
    hud:SetCustomTextFont("ui_font_letter_25")
    mark("BEFORE_HUD_COLOR")
    hud:SetCustomTextColor(default_color)
    hud:SetCustomText("")
    hud:SetCustomTextFont(default_font)
    hud:SetCustomTextColor(default_color)
    mark("HIDDEN_HUD_SETTERS_PASS registration/clear only; no nonempty output")
    return true
end
-- Optional, separate visible test. Root captures screenshot after real render and calls clear_sample.
-- No input, photo-mode activation or quest flags. The only visible change is diagnostic text.
function M.show_sample(confirmation,variant)
    local hud=disposable_hud(confirmation)
    hud:SetCustomTextFont("ui_font_letter_25")
    hud:SetCustomTextColor(default_color)
    if variant==2 then
        hud:SetCustomText("OP22 HUD replacement 100% literal")
    else
        hud:SetCustomText("OP22 HUD test 100% literal")
    end
    mark("HUD_VISIBLE_REQUEST variant="..tostring(variant or 1).." expected x50% y45% center green")
    return true
end
function M.clear_sample(confirmation)
    local hud=disposable_hud(confirmation)
    hud:SetCustomText("")
    hud:SetCustomTextFont(default_font)
    hud:SetCustomTextColor(default_color)
    mark("HUD_CLEAR_REQUEST verify next drawn frame has no diagnostic phrase")
    return true
end
return M
