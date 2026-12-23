-- Isolated compatibility probe, no live PDA state, input, or quest changes.
local M={}
local function mark(s) (engine_log or log or print)("[OP22_PDA_BTN] "..s) end
function M.run_hidden()
    local root=CUIWindow()
    root:Init(0,0,1024,768)
    root:Show(false)
    local xml=CScriptXmlInit()
    xml:ParseFile("ui_pda_add.xml")
    mark("BEFORE_FACTORY")
    local b=xml:InitButton("btn_off",root)
    assert(b and b:IsAutoDelete(),"plain button must be parent-owned")
    local pos=b:GetWndPos()
    assert(pos.x==320 and pos.y==0 and b:GetWidth()==67 and b:GetHeight()==20,"real XML rect differs")
    assert(type(b.EnableTextHighlighting)=="function","CUIButton inherited binding missing")
    b:EnableTextHighlighting(false)
    b:Enable(false)
    assert(not b:IsEnabled(),"button did not disable")
    b:Enable(true)
    assert(b:IsEnabled(),"button did not enable")
    mark("FIRST_PASS width=67 height=20 x=320 y=0")
    root:DetachChild(b) -- deletes auto-owned native child, never call it again
    b=nil
    root=nil
    collectgarbage("collect")
    mark("OWNERSHIP_PASS hidden fixture; native actual click/tooltip not exercised")
    return true
end
return M
