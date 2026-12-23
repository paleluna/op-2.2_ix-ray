# OP-2.2 options/UI compatibility, candidates 28–32

Scope: exact native widgets and truthful temporary Lua guards. Static original/IX review and staged patch validation are complete; the root owns actual compile/game/visible rendering tests. No fake manager, console variable, hardware capability, or success marker is introduced. Original Game binary SHA-256 `9ae0ad19a48aeab09e9f78b96dafe72cbbe4543bda2f2221c3f7a30dbfc5fe4d`.

## 28: list selection

- Original ComboBox binding 0x180b34394 -> 0x180b32f70 -> 0x180b3d400 -> 0x180b3cf70 traverses list rows, selects requested **zero-based row**, copies row data token and text. It does not submit option changes. IX `SetItemIDX` can persist when the options item depends on ApplyOnChange; not an alias. New `SetCurrentID(int row_index)` uses actual `GetItemByIDX`, `SetSelectedIDX`, item data and selected text, rejects invalid row and retains. Existing CurrentID returns token ID, not row.
- Original list selected field thunk 0x1805ae560 directly writes signed int at +0xc8; current `CUIListWnd::SetSelectedItem` does the same but lacked Lua export. Restored exact direct setter; not a new selected-item click or callback.
- `28-options-list-row-selection.patch` exact SHA `4ab249573f5c6517997253e1aab0e7507fb1f9194539e30be594abab2d59ede8`; 4 source files.

## 29: distinct CUITrackBarCustom

- Original registration 0x180797260 -> 0x180797ed0 -> 0x180286c74 -> constructor 0x180b36430, distinct derived track class. XML 0x180b09d20 reads `is_integer`, invert, step default .1, max1/min0/value0; unlike ordinary options track no option registration. Original GetValue 0x180b35b20 clamps; SetValue 0x180b35fe0 floors int and bounds, does not step-snap. Original SetType thunk 0x180531d80 byte true=floating; ShowDynamicValue 0x180531da0 defaults true, Draw/update 0x180b35510 formats `%d`/`%f` (PE VA 0x180c18ba8/0x180bd27bc). Existing native base supports slider textures and drawing numeric text. `SetType` safely converts numerical data instead of reinterpreting union bits; fixed range no divide.
- `ui_mm_opt_creator` actual active vertical slider `g_fly_show_info_delay`, source `ui_creator.xml:56–61`, int XML, range150..3000. `ls_text_offset_x/y` are block-commented, not active. Later HUD tab uses `track_qsp_animation_time` int max8000/min0/step1. Current `backend/trackbar.xml` maps slider textures. No option write in factory or programmatic setter.
- `29-options-custom-trackbar.patch` SHA `a051dd8061ff30bea7ab18faecf3fdcbf5b2eb180283c0d1dddf90642f8be13e`; 5 source files, exact after 24 and before 32.

## 30: temporary, explicit unavailable feature guards

- Original X-Ray executable CMultiUIConfigs 0x140067d20 loads profile directories/default manifest; EnabledMultiConfigs 0x140067ba0 true iff selected index != -1 and nonempty; GetCurrentProfile 0x140067b70. `fsgame.ltx` aliases `$game_huds$`, `$game_ui_inventory$`; actual `gamedata/skins_ui/huds` has 18 profiles and default manifest (default_hud), inventory has 15 profiles and default manifest (default), each profile contains config/textures/description/preview. Original CTexture::Load @0x1400ccc90 redirects profile resources; xrGame XML 0x180b019f0 chooses profile-specific config; console `g_current_hud/inventory` binds actual manager. Therefore a synthetic manager with fake list/count/default is not correct and would silently accept nonfunctional UI skins. Full multi-profile mechanism is **not ported**; needs profile discovery/resolver/texture transition and save/reload preference tests later.
- Explicit optional profile guard tests actual factory existence and real Enabled function. Controls whose required actual console variable is unavailable are disabled and their load/save skipped; not forced off or fabricated numbers. `CConsole::GetString` only returns nullptr for unknown names (not empty value). `g_fly_show_info_delay` is one missing console variable otherwise SetValue(nil) would crash. Crosshair chooser unavailable if its three required console keys absent. Optional per-edit original LoadSettings (0x180b1bc50) loads Windows input layout from `$game_settings$/ceb.settings` using normalized control identifier/ActivateKeyboardLayout, not UI edits. Existing modern SDL text input remains real; invoke original compatibility method only when available.
- `30-options-unavailable-feature-guards.patch` SHA `de56d5a77f58f01f9bfbd5a3e112905856f75de58f803b7af2bfbd172af5213c`; dev-only Lua, syntax PASS. These guards enable the ordinary Options path without claiming all OP options functionality.

## 31 / 31b: modern renderer choices, not legacy hardware tests

- Original xrRender_test_r2_hw registration 0x180b5ff60 -> 0x180980cd0 creates Direct3D9, tests shader capabilities and old mode IDs. Modern `CEngineAPI::CreateRendererList` EngineAPI.cpp:192–267 exposes actual available compiled renderer DLLs R1/R2/R4. New read-only functions query existing `renderer` command token table, return true only if actually more than one choice, and actual token name by ID or Lua nil. No hardware capability simulation.
- 31b developer Lua changes use native token names to decide corresponding advanced panes and disable single-mode combo, selecting row0 only if actual items exist. No obsolete original numeric renderer IDs. Actual renderer settings still use existing console options machinery.
- `31-options-renderer-choices-native.patch` SHA `57c27a3c4420e4b8ddc5f7c8994af2dc85841bbbae1ea48a2577ba0f6d7f3cdf`; source 1 file. `31b-options-renderer-choices-lua.patch` SHA `088afdb82a11170cc2fa05f651ddf8b4fd1c847b87a044783d4abae1e51ce78e`; dev Lua 2 scripts, syntax PASS.

## 32: CUILabel is not a CUIFrameLineWnd alias

- Original factory registration `0x180797260 -> 0x180798830 -> 0x18028668c -> 0x180b56240` allocates distinct CUILabel; `0x18054bbec` luabind RTTI explicitly adds CUIFrameLineWnd base. Separate ordinary InitFrameLine factory 0x1807988a0 -> 0x180286638 -> 0x180b06da0.
- Original CUILabel constructor 0x180b56240 has independent IUIFontControl/IUITextControl/CUILinesOwner and CUILines, sets offsets0, vertical alignment center. XML 0x180b07200 calls original frame-line 0x180b06da0, then `path:text` text-control init 0x180b042e0 reading font/color, l/c/r align, translated initial text, and original x/y offsets. Current IX CUIXmlInit::InitText(CUILines*) (`UIXmlInit.cpp:384–453`) already does these plus modern optional explicit vertical alignment/complex/gradient/shadow; unrecognized old `complex="1"` is unchanged/no-op as original generic label XML init did not read it. Current actual explicit vertical align is center, matching original default; x offset is added once by CUILines::DrawInternal. Original CUILabel::Draw @0x180b56040 draws real frame base then CUILines at absolute pos + offsets; SetWidth 0x180b560f0 and SetHeight 0x180b56150 update line dimensions as well as native frame size; SetFont 0x180b561b0 targets separate text lines.
- IX previously mapped InitLabel to InitFrameLine and no SetText export; InitFrameLine reads `path:title` only. New subclass has independent CUILines, native SetText + readback for test, default center, base preserved; before each real Draw sync text dimensions (also covers inherited SetWndSize), native CUILines offsets and rendering, lock against text updates. Factory still calls ordinary InitFrameLine preserving optional title/texture and normal ownership, then InitText on separate `path:text` and registers CUILabel-derived class. Ordinary frame-line API and texture guard untouched. No conversion all labels/frames to statics.
- Actual 27 InitLabel callsites including 12 `nsafe/safe_storageviewer` (562,572,574,576,579,603,611,613,615,644,649,650 at audit), ui_storage_viewer 1072–73, ui_mm_opt_controls:18 and unconditional creator group header ui_mm_opt_creator:909–910. Actual `ui_creator.xml:13–16` width430,height23, ui_brokenline, text x10; `ui_mm_opt.xml:404–407` keyboard caption width456,height23 translated ui_mm_keyboard_setup; `safe_storage_viewer.xml:7–10,27–44,49–52,58–61,84–101,132–148` texture/text geometry with center alignment. No guessed texture fallback: actual atlas fixes resource agent.
- `32-ui-label.patch` SHA `2e6704f027d63979358db2065083ffcc78f86952dd93de284bb4bed55114fd4b`; exact 5-file manifest after 29 native. Read-only git apply --check --verbose and independent hunk-memory byte reconstruction PASS. CUILines includes, public native InitText, explicit frame-line header, virtual base Draw/SetFont, linked existing source files (no new CMake). Native compile and runtime only root can prove. GetText is direct owner readback for validation; no claim of unverified extra original methods.

## Isolated runtime tests

`32-options-widget-hidden-probe.lua` SHA `e0e32643b9be5892b9720fb358ba400d4d298312c1b5cc3cc9350217afed4063`, tree-sitter Lua syntax PASS. Run individual functions, not one chained error-masking pcall:

```lua
local P=dofile("<staged/32-options-widget-hidden-probe.lua>")
P.label_creator() -- actual creator XML, real label text set/replace/clear and dimensions
P.label_controls() -- checks actual translated original XML initial caption
P.track_creator() -- actual track XML, floor/bounds/floating/fixed-range
P.list_selection() -- direct list selected integer reset
P.renderer_readonly() -- actual native choice flag and absent token nil
-- after known-good atlas resources:
P.label_storage()
-- install only staged synthetic XML in disposable test configs/ui first:
P.combo_synthetic() -- row index != token ID; real native selected text and current ID
```

Synthetic XML SHA `0817da7d4141f778afa5c96b433b6d2b6dec060b9ff0ca8cb83998db64b8d701`, ElementTree parse PASS. No options_item. Parent is hidden standalone Lua-owned window; factory sets auto-delete child; detach once destroys child, no calls after detach. No input actions, console writes, settings changes, gameplay or save. This proves native exports and data behavior, not visual draw. Root should separately open real Options tab and capture representative heading/slider; real visible label center/left offset validated only by rendered frame. Full profile manager and unavailable console backends remain open.
