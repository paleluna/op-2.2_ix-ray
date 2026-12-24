#!/usr/bin/env python3
"""Stage OP Options default keyboard transaction (native preview, actual default_controls only upon Accept)."""
from pathlib import Path
import argparse,hashlib,difflib,json,subprocess,sys
from stage_native_control_guards import rep,req,sha
ROOT='src/xrUI/Widgets/'
H=ROOT+'UIOptionsManager.h';CPP=ROOT+'UIOptionsManager.cpp';SH=ROOT+'UIOptionsManagerScript.h';SC=ROOT+'UIOptionsManagerScript.cpp';KH=ROOT+'UIEditKeyBind.h';KC=ROOT+'UIEditKeyBind.cpp'
HELPER=r'''namespace
{
// Only pending UI preview state; never overwrite actual g_key_bindings while browsing Options.
xr_vector<xr_string> op22_pending_default_rows;

bool op22_read_default_file(const char* rel, xr_vector<xr_string>& rows)
{
    IReader* reader = FS.r_open(_game_config_, rel);
    if (!reader)
        return false;
    string1024 line;
    while (!reader->eof())
    {
        reader->r_string(line, sizeof(line));
        rows.emplace_back(line);
    }
    FS.r_close(reader);
    return true;
}

bool op22_read_default_controls(xr_vector<xr_string>& rows)
{
    // Same exact config selection and ordering as native CCC_DefControls.
    const char* base = "ixray_settings\\default_controls.ltx";
    if (!FS.exist(_game_config_, base))
        base = "default_controls.ltx";
    if (!op22_read_default_file(base, rows))
        return false;
    string_path overlay;
    xr_strconcat(overlay, "ixray_settings\\default_controls_", EngineExternal().GetCurrentPlatformName(), ".ltx");
    return !FS.exist(_game_config_, overlay) || op22_read_default_file(overlay, rows);
}

bool op22_preview_keyboard_defaults(const xr_vector<xr_string>& rows, _binding (&defaults)[bindings_count])
{
    unsigned keyboard_commands = 0;
    for (int i = 0; i < bindings_count; ++i)
    {
        defaults[i] = {};
        defaults[i].m_action = g_key_bindings[i].m_action;
        if (!defaults[i].m_action)
            return false;
    }
    for (const auto& line : rows)
    {
        string256 cmd = {}, action = {}, key = {}, extra = {};
        const int n = sscanf(line.c_str(), "%255s %255s %255s %255s", cmd, action, key, extra);
        if (n <= 0 || cmd[0] == ';' || cmd[0] == '#')
            continue;
        const bool keyboard = !xr_strcmp(cmd, "bind") || !xr_strcmp(cmd, "bind_sec");
        const bool pad = !xr_strcmp(cmd, "bind_gamepad") || !xr_strcmp(cmd, "bind_gamepad_sec");
        const bool unbind = !xr_strcmp(cmd, "unbind") || !xr_strcmp(cmd, "unbind_sec");
        const bool unbind_pad = !xr_strcmp(cmd, "unbind_gamepad") || !xr_strcmp(cmd, "unbind_gamepad_sec");
        if (keyboard || pad)
        {
            // Native CCC_Bind / CCC_BindGamepad ignore missing or unknown action/key.
            if (n == 1 || n == 2)
                continue;
            if (n != 3)
                return false;
            _action* a = action_name_to_ptr(action);
            _keyboard* k = keyname_to_ptr(key);
            if (!a || !k)
                continue;
            if (static_cast<unsigned>(a->id) >= bindings_count)
                return false;
            if (pad)
                continue; // Real native default_controls applies gamepad only on Accept.
            ++keyboard_commands;
            const unsigned slot = !xr_strcmp(cmd, "bind_sec") ? 1u : 0u;
            auto& target = defaults[a->id];
            target.m_keyboard[slot] = k;
            // Mirrors actual CCC_Bind: same action excluded, both group rules respected.
            for (int i = 0; i < bindings_count; ++i)
            {
                auto& other = defaults[i];
                if (&other == &target || is_group_not_conflicted(other.m_action->key_group, a->key_group) ||
                    !is_action_group_matching(other.m_action->action_group, a->action_group))
                    continue;
                for (auto& existing : other.m_keyboard)
                    if (existing == k)
                        existing = nullptr;
            }
        }
        else if (unbind || unbind_pad)
        {
            // Stock CCC_UnBind assumes a valid action index. Refuse unsafe config.
            _action* a = n == 2 ? action_name_to_ptr(action) : nullptr;
            if (!a || static_cast<unsigned>(a->id) >= bindings_count)
                return false;
            if (unbind)
                defaults[a->id].m_keyboard[!xr_strcmp(cmd, "unbind_sec") ? 1 : 0] = nullptr;
        }
        else if (!xr_strcmp(cmd, "unbindall") && n == 1)
        {
            for (auto& b : defaults)
                b.m_keyboard[0] = b.m_keyboard[1] = nullptr;
        }
        else if (n == 2 && (!xr_strcmp(cmd, "slot_0") || !xr_strcmp(cmd, "slot_1") ||
                            !xr_strcmp(cmd, "slot_2") || !xr_strcmp(cmd, "slot_3")))
        {
            // Actual stock command's quick slots are applied only upon Accept.
        }
        else
        {
            // Don't execute arbitrary/recursive cfg commands, nor misrepresent a modified default script.
            Msg("! OP22 unsupported default controls preview command [%s]", cmd);
            return false;
        }
    }
    return keyboard_commands > 0;
}
} // namespace

bool CUIOptionsManager::StageDefaultControls()
{
    xr_vector<xr_string> rows;
    _binding defaults[bindings_count] = {};
    if (!op22_read_default_controls(rows) || !op22_preview_keyboard_defaults(rows, defaults))
        return false;
    auto group = m_groups.find("key_binding");
    if (group == m_groups.end() || group->second.empty())
        return false;
    for (auto* item : group->second)
        if (!dynamic_cast<CUIEditKeyBind*>(item))
            return false;
    // All validation completed before changing any UI row.
    for (auto* item : group->second)
        static_cast<CUIEditKeyBind*>(item)->StageDefaultKeyboard(defaults);
    op22_pending_default_rows.swap(rows);
    return true;
}

bool CUIOptionsManager::CommitDefaultControls()
{
    // Verify the exact validated stock source hasn't changed between preview and Apply.
    xr_vector<xr_string> now;
    if (op22_pending_default_rows.empty() || !op22_read_default_controls(now) || now != op22_pending_default_rows)
    {
        Msg("! OP22 default controls changed since preview; reset again before applying");
        return false;
    }
    // Native implementation loads keyboard, gamepad, console and platform defaults.
    // Individual key-binding UI changes made after preview are saved by SaveValues.
    Console->Execute("default_controls");
    op22_pending_default_rows.clear();
    return true;
}

void CUIOptionsManager::CancelDefaultControls()
{
    op22_pending_default_rows.clear();
}

'''.encode()
def edits(old):
    d={}
    d[H]=rep(old[H],b'\tvoid OptionsPostAccept',b'\tbool StageDefaultControls();\n\tbool CommitDefaultControls();\n\tvoid CancelDefaultControls();\n\tvoid OptionsPostAccept','native manager methods')
    b=rep(old[CPP],b'#include "../../xrEngine/XR_IOConsole.h"',b'#include "../../xrEngine/XR_IOConsole.h"\n#include "../../xrEngine/xr_level_controller.h"\n#include "../../xrCore/EngineExternal.h"\n#include "UIEditKeyBind.h"','native manager includes')
    d[CPP]=rep(b,b'void CUIOptionsManager::OptionsPostAccept()',HELPER+b'void CUIOptionsManager::OptionsPostAccept()','native preview/commit/cancel')
    d[KH]=rep(old[KH],b'struct _keyboard;',b'struct _keyboard;\nstruct _binding;','binding forward declaration')
    d[KH]=rep(d[KH],b'\tvirtual bool\tIsChangedOptValue\t\t() const;',b'\tvoid StageDefaultKeyboard(const _binding* defaults);\n\tvirtual bool\tIsChangedOptValue\t\t() const;','row preview method')
    b=rep(old[KC],b'void CUIEditKeyBind::SaveOptValue()',b'''void CUIEditKeyBind::StageDefaultKeyboard(const _binding* defaults)
{
    if (!m_action || !defaults)
        return;
    SetEditMode(false);
    m_keyboard = defaults[m_action->id].m_keyboard[m_bPrimary ? 0 : 1];
    // SaveValues compares post-preview edits against real defaults, not pre-reset binds.
    m_opt_backup_value = m_keyboard;
    SetValue();
}

void CUIEditKeyBind::SaveOptValue()''','native row preview')
    d[KC]=rep(b,b'if( is_group_not_conflicted(m_action->key_group,other_action->key_group) )',b'if (is_group_not_conflicted(m_action->key_group, other_action->key_group) ||\n\t\t!is_action_group_matching(m_action->action_group, other_action->action_group))','native conflict action group parity')
    d[SH]=rep(old[SH],b'\tvoid \t\tOptionsPostAccept',b'\tbool StageDefaultControls();\n\tbool CommitDefaultControls();\n\tvoid CancelDefaultControls();\n\tvoid \t\tOptionsPostAccept','Lua wrapper declarations')
    b=rep(old[SC],b'void CUIOptionsManagerScript::OptionsPostAccept()',b'''bool CUIOptionsManagerScript::StageDefaultControls()
{
    return CUIOptionsItem::GetOptionsManager()->StageDefaultControls();
}
bool CUIOptionsManagerScript::CommitDefaultControls()
{
    return CUIOptionsItem::GetOptionsManager()->CommitDefaultControls();
}
void CUIOptionsManagerScript::CancelDefaultControls()
{
    CUIOptionsItem::GetOptionsManager()->CancelDefaultControls();
}

void CUIOptionsManagerScript::OptionsPostAccept()''','native Lua wrappers')
    d[SC]=rep(b,b'\t\t\t.def("OptionsPostAccept",',b'\t\t\t.def("StageDefaultControls", &CUIOptionsManagerScript::StageDefaultControls)\n\t\t\t.def("CommitDefaultControls", &CUIOptionsManagerScript::CommitDefaultControls)\n\t\t\t.def("CancelDefaultControls", &CUIOptionsManagerScript::CancelDefaultControls)\n\t\t\t.def("OptionsPostAccept",','actual Lua export')
    return d

def main():
    p=argparse.ArgumentParser();p.add_argument('--repo',required=True,type=Path);p.add_argument('--output',required=True,type=Path);a=p.parse_args()
    root=a.repo/'.local/ixray-source';dst=a.output;req(not dst.exists(),'fresh stage only')
    sys.path.insert(0,str(a.repo/'tools'));from verify_native_patch_chain import apply_delta
    old={x:(root/x).read_bytes() for x in (H,CPP,SH,SC,KH,KC)};new=edits(old);delta=b'';recs=[]
    for rel,b in new.items():
        d=b''.join(difflib.diff_bytes(difflib.unified_diff,old[rel].splitlines(True),b.splitlines(True),fromfile=('a/'+rel).encode(),tofile=('b/'+rel).encode()));req(d and apply_delta(old[rel],d)==b,'exact replay '+rel);delta+=d
        recs.append({'file':rel,'before_sha256':sha(old[rel]),'after_sha256':sha(b)})
    dst.mkdir(parents=True);patch=dst/'op22-native-default-controls-transaction.patch';patch.write_bytes(delta)
    for rel,b in new.items():
        path=dst/'candidate'/rel;path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(b)
    obj={'source_commit':subprocess.check_output(['git','-C',str(root),'rev-parse','HEAD']).decode().strip(),'patch_sha256':sha(delta),'files':recs,'scope':'Read exact native stock base+platform defaults into UI-only keyboard preview, no binding mutation until Accept. Actual native default_controls after source revalidation, Cancel clears pending and leaves keyboard/gamepad/console/quick slots unchanged. Native row conflicts mirror both action and key groups. No arbitrary/recursive default config commands.','validation':'Exact source replay and git apply --check; full native build/runtime pending.'}
    (dst/'NATIVE_DEFAULT_CONTROLS_TRANSACTION.json').write_text(json.dumps(obj,indent=2),encoding='ascii');subprocess.run(['git','-C',str(root),'apply','--check','--verbose',str(patch)],check=True);print(json.dumps(obj,indent=2))
if __name__=='__main__':main()
