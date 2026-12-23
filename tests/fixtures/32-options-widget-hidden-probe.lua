-- Hidden real-native widget probes. Run each independently in a disposable IX session.
-- No live menu, option registration, console writes, gameplay, synthetic input, or saves.
local P = {}
local function mark(s) print("[OP22_WIDGET] "..s) end
local function root()
    local wnd = CUIWindow()
    wnd:Show(false)
    return wnd
end
local function close(parent, child)
    parent:DetachChild(child) -- factory auto-delete, no access after this call
end
local function label_test(xml, path, width, height, expect_text)
    local parent = root()
    local label = xml:InitLabel(path, parent)
    assert(label ~= nil, "label factory returned nil: "..path)
    assert(label:GetWidth() == width and label:GetHeight() == height, "label geometry: "..path)
    if expect_text then assert(label:GetText() == expect_text, "initial localized label text: "..path) end
    label:SetText("OP22 label literal 100%")
    assert(label:GetText() == "OP22 label literal 100%", "label literal round-trip")
    label:SetText("replacement")
    assert(label:GetText() == "replacement", "replace existing text")
    label:SetWidth(width + 20)
    label:SetHeight(height + 4)
    assert(label:GetWidth() == width + 20 and label:GetHeight() == height + 4, "label resize")
    label:SetText("")
    assert(label:GetText() == "" or label:GetText() == nil, "clear label")
    close(parent,label); label=nil; parent=nil
    collectgarbage("collect")
end
function P.label_creator()
    mark("BEGIN label_creator")
    local xml=CScriptXmlInit(); xml:ParseFile("ui_creator.xml")
    label_test(xml,"label_element_template",430,23)
    mark("PASS label_creator")
    return true
end
function P.label_controls()
    mark("BEGIN label_controls")
    local xml=CScriptXmlInit(); xml:ParseFile("ui_mm_opt.xml")
    label_test(xml,"tab_controls:cap_keyboardsetup",456,23,game.translate_string("ui_mm_keyboard_setup"))
    mark("PASS label_controls")
    return true
end
function P.label_storage()
    -- Optional after native atlas/frame-line resources have been restored.
    mark("BEGIN label_storage")
    local xml=CScriptXmlInit(); xml:ParseFile("safe_storage_viewer.xml")
    label_test(xml,"actor_inv:caption",100,21)
    label_test(xml,"actor_inv:background_frame:column1",220,22)
    label_test(xml,"info_box:frame_name",321,20)
    mark("PASS label_storage")
    return true
end
function P.track_creator()
    mark("BEGIN track_creator")
    local parent=root()
    local xml=CScriptXmlInit(); xml:ParseFile("ui_creator.xml")
    local track=xml:InitTrackBarCustom("vtrack_element_template:track",parent)
    assert(track ~= nil, "custom track factory")
    track:SetMaxValue(3000); track:SetMinValue(150); track:SetStep(5)
    track:SetValue(1234.9); assert(track:GetValue() == 1234,"integer floor without step quantization")
    track:SetValue(-100); assert(track:GetValue()==150,"minimum clamp")
    track:SetValue(4000); assert(track:GetValue()==3000,"maximum clamp")
    track:ShowDynamicValue(false); track:ShowDynamicValue(true)
    track:SetType(true); track:SetMinValue(-10); track:SetMaxValue(10); track:SetStep(0.5)
    track:SetValue(1.25); assert(math.abs(track:GetValue()-1.25)<0.0001,"floating value without step quantization")
    track:SetMinValue(3); track:SetMaxValue(3); track:SetValue(0)
    assert(track:GetValue()==3,"fixed range safe")
    close(parent,track); track=nil; parent=nil; collectgarbage("collect")
    mark("PASS track_creator")
    return true
end
function P.combo_synthetic()
    -- Install only isolated synthetic XML under disposable $game_config$/ui first.
    -- No options_item: never register or write any real console setting.
    mark("BEGIN combo_synthetic")
    local parent=root()
    local xml=CScriptXmlInit(); xml:ParseFile("__op22_options_widget_fixture.xml")
    local combo=xml:InitComboBox("combo",parent)
    assert(combo ~= nil, "combo factory")
    combo:AddItem("OP22 test one",1); combo:AddItem("OP22 test two",47); combo:AddItem("OP22 test three",101)
    assert(combo:GetSize()==3,"combo rows")
    combo:SetCurrentID(1)
    assert(combo:CurrentID()==47 and combo:GetCurrentIdx()==1,"row index distinct from token ID")
    assert(combo:GetText()=="OP22 test two","actual selected text")
    combo:SetCurrentID(2); assert(combo:CurrentID()==101,"third row token")
    close(parent,combo); combo=nil; parent=nil; collectgarbage("collect")
    mark("PASS combo_synthetic")
    return true
end
function P.list_selection()
    mark("BEGIN list_selection")
    -- Original setter stores selected int directly. No list draw, ShowSelectedItem, or item dereference.
    local list=CUIListWnd()
    assert(list:GetSelectedItem()==-1,"list default")
    list:SetSelectedItem(2); assert(list:GetSelectedItem()==2,"selected integer")
    list:SetSelectedItem(-1); assert(list:GetSelectedItem()==-1,"reset")
    list=nil; collectgarbage("collect")
    mark("PASS list_selection")
    return true
end
function P.renderer_readonly()
    mark("BEGIN renderer_readonly")
    assert(type(op22_renderer_selection_available())=="boolean","renderer choices flag")
    assert(op22_renderer_mode_by_id(-2147483648)==nil,"unknown renderer ID")
    -- Native token IDs can differ by available build renderer. Do not prescribe old D3D9 IDs.
    mark("PASS renderer_readonly choice_available="..tostring(op22_renderer_selection_available()))
    return true
end
return P
