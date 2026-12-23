#!/usr/bin/env python3
"""Wave11 fallback: no destructive immediate keyboard reset until native transaction lands."""
import stage_native_option_guards_v2 as base
import json,sys
from pathlib import Path
original=base.edits
def safe_edits(orig):
    out,paths=original(orig)
    rel=base.MAIN;b=out[rel];nl=b'\r\n' if b'\r\n' in b else b'\n'
    old=nl.join((b'function options_dialog:OnBtnDefault()',b'--\tconsole:execute\t\t\t("cfg_load default_controls")',b'\tconsole:execute\t\t\t("unbindall")',b'',b'\tlocal opt\t\t\t\t= COptionsManager()',b'\topt:SetCurrentValues\t("mm_opt_controls")',b'\topt:SetCurrentValues\t("key_binding")',b'end'))
    new=nl.join((b'function options_dialog:OnBtnDefault()',b'\t-- No global reset before Accept: original unbindall erases keyboard, gamepad and console binds.',b'\t-- This control is disabled until a transactional native default preview is available.',b'\tlog("! OP22 keyboard default reset unavailable: global bindings left unchanged")',b'\treturn false',b'end'))
    out[rel]=base.replace_once(b,old,new,'destructive original keyboard default callback')
    b=out[rel]
    anchor=b'\topt:SetCurrentValues("key_binding")'+nl
    out[rel]=base.replace_once(b,anchor,anchor+b'\topt:SaveBackupValues("key_binding")'+nl,'exact keyboard backup during open')
    rel=base.CONTROLS;b=out[rel];nl=b'\r\n' if b'\r\n' in b else b'\n'
    anchor=b'\thandler:Register(btn, "btn_keyb_default")'
    replacement=nl.join((anchor,b'\tself.op22_reset_default_button=btn',b'\tbtn:SetText("Default: N/A")',b'\tbtn:Enable(false)'))
    out[rel]=base.replace_once(b,anchor,replacement,'native disabled default reset button')
    return out,paths
base.edits=safe_edits
if __name__=='__main__':
    base.main()
    dst=Path(sys.argv[sys.argv.index('--output')+1]);m=dst/'GAMEDATA_NATIVE_OPTION_GUARDS.json'
    obj=json.loads(m.read_text());obj['reset_disabled']=True
    obj['scope']+=' Wave11 keyboard Default is explicitly disabled, callback cannot unbind, and opening saves native key-binding backup. Full transactional reset pending native follow-up.'
    m.write_text(json.dumps(obj,indent=2),encoding='ascii')
