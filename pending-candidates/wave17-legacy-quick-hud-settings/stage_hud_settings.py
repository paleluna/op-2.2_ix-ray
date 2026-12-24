from pathlib import Path
import hashlib,difflib,json,sys,re
R,D,S=map(Path,sys.argv[1:]); sha=lambda b:hashlib.sha256(b).hexdigest(); rel='gamedata/scripts/ui/ui_mm_opt_creator.script'; source=D/'_op22_wave17_candidate_scripts_a01/ui/ui_mm_opt_creator.script'; b=source.read_bytes();assert sha(b)=='d6ef0a3aa734fec9e49cbed5afece39ff87d8f49bb55a410a87a24744b2457db'
eol=b'\r\n' if b'\r\n' in b else b'\n'
def rep(b,a,z):
 a=a.encode().replace(b'\n',eol);z=z.encode().replace(b'\n',eol);assert b.count(a)==1,(a,b.count(a));return b.replace(a,z,1)
a=rep(b,'''local amk_radio_hud_emul=''', '''-- Expose genuine quick HUD controls in the existing generic options only
-- when the actual original multi-profile manager is unavailable. Do not
-- duplicate its controls or invent a profile when it is implemented.
local function op22_visible_option_nodes(group_data)
    local visible={}
    local profile_enabled=nil
    for _,node_data in ipairs(group_data) do
        if node_data["op22_quick_hud_fallback"] then
            if profile_enabled == nil then
                profile_enabled=op22_profile_enabled(get_multihuds)
            end
            if not profile_enabled then table.insert(visible,node_data) end
        else
            table.insert(visible,node_data)
        end
    end
    return visible
end

local amk_radio_hud_emul=''')
a=rep(a,'''\t\t{ \t--button for inventorys''','''        -- OP22 quick HUD fallback rows: original labels, genuine native settings.
        -- The original profile selection button above remains disabled if absent.
        {
            ["etype"]="check",
            ["op22_quick_hud_fallback"]=true,
            ["op22_required_console"]={"hud_qs_panel_visible"},
            ["text"]="ui_mm_qs_panel_visible",
            ["load"]=function() return get_bool_console("hud_qs_panel_visible") end,
            ["save"]=function(param_value) set_bool_console("hud_qs_panel_visible",param_value) end
        },
        {
            ["etype"]="check",
            ["op22_quick_hud_fallback"]=true,
            ["op22_required_console"]={"hud_qsp_empty_slot_visible"},
            ["text"]="ui_mm_qsp_empty_visible",
            ["load"]=function() return get_bool_console("hud_qsp_empty_slot_visible") end,
            ["save"]=function(param_value) set_bool_console("hud_qsp_empty_slot_visible",param_value) end
        },
        {
            ["etype"]="track",
            ["op22_quick_hud_fallback"]=true,
            ["op22_required_console"]={"hud_qspanel_anim_time"},
            ["text"]="ui_mm_qsp_anim_time",
            ["template_adorned"]="adorned_two_frame",
            ["template_track"]="vtrack_element_template",
            ["min"]=0,
            ["max"]=8000,
            ["fill"]=function(creator,track)
                track:SetType(false)
                track:SetMaxValue(8000)
                track:SetMinValue(0)
                track:SetStep(1)
            end,
            ["load"]=function() return get_number_console("hud_qspanel_anim_time",2000) end,
            ["save"]=function(param_value) set_number_console("hud_qspanel_anim_time",param_value) end
        },
        -- OP22 end quick HUD fallback rows.
\t\t{ \t--button for inventorys''')
a=rep(a,'''for id,node_data in ipairs(group_data) do''','''for id,node_data in ipairs(op22_visible_option_nodes(group_data)) do''')
raw=b''.join(difflib.diff_bytes(difflib.unified_diff,b.splitlines(keepends=True),a.splitlines(keepends=True),fromfile=('a/'+rel).encode(),tofile=('b/'+rel).encode())); S.mkdir(parents=True,exist_ok=True); (S/'ui_mm_opt_creator.after.script').write_bytes(a); (S/'op22-gamedata-legacy-quick-hud-settings.patch').write_bytes(raw)
m={'scope':'Expose three authentic quick HUD console options using existing OP generic controls and original labels; no profile manager invention, no duplicate fallback when real profile enabled','patch_sha256':sha(raw),'requires_native_patches':['0ac4abfd576a41b79d086d123f181f006abae4282e861fffa60090428a5386c6','a88ac952854603a32dd4e0d43a2d82bc9cf37429ef84b491bc99e712f4ae835e'],'files':[{'file':rel,'before_sha256':sha(b),'after_sha256':sha(a)}]}; (S/'GAMEDATA_LEGACY_QUICK_HUD_SETTINGS.json').write_text(json.dumps(m,indent=2)+'\n')
sys.path.insert(0,str(R/'tools'));from verify_native_patch_chain import apply_delta
assert apply_delta(b,raw.split(b'--- a/',1)[1])==a
print('EXACT_REPLAY_PASS',json.dumps(m,indent=2))
