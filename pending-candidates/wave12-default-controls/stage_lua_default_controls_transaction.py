#!/usr/bin/env python3
"""Stage Lua companion to native transactional controls preview from exact Wave11-safe base."""
from pathlib import Path
import argparse,difflib,hashlib,importlib.util,json,sys
from stage_native_control_guards import rep,req,sha
M='gamedata/scripts/ui/ui_mm_opt_main.script';C='gamedata/scripts/ui/ui_mm_opt_controls.script'
def edits(old):
    b=old[M]
    b=rep(b,b'function options_dialog:__finalize()\n\nend',b'''function options_dialog:__finalize()
    if self.op22_defaults_pending then
        COptionsManager():CancelDefaultControls()
        self.op22_defaults_pending=false
    end
end''','pending reset finalizer')
    b=rep(b,b'function options_dialog:UpdateControls()\n\tlocal opt = COptionsManager()',b'''function options_dialog:UpdateControls()
	local opt = COptionsManager()
	if self.op22_defaults_pending then
		opt:CancelDefaultControls()
		self.op22_defaults_pending=false
	end''','open discards old pending reset')
    oldcb=b'''function options_dialog:OnBtnDefault()
	-- No global reset before Accept: original unbindall erases keyboard, gamepad and console binds.
	-- This control is disabled until a transactional native default preview is available.
	log("! OP22 keyboard default reset unavailable: global bindings left unchanged")
	return false
end'''
    newcb=b'''function options_dialog:OnBtnDefault()
    -- Preview only. Real keyboard/gamepad/console/quick-slot reset requires Accept.
    if not self.dlg_controls.op22_reset_default_available then
        log("! OP22 keyboard default reset unavailable: global bindings left unchanged")
        return false
    end
    if not COptionsManager():StageDefaultControls() then
        log("! OP22 cannot preview the current default controls file; bindings left unchanged")
        return false
    end
    self.op22_defaults_pending=true
    return true
end'''
    b=rep(b,oldcb,newcb,'native reset preview callback')
    b=rep(b,b'function options_dialog:OnBtnAccept()\n\tlocal opt = COptionsManager()',b'''function options_dialog:OnBtnAccept()
	local opt = COptionsManager()
	if self.op22_defaults_pending then
		if not opt:CommitDefaultControls() then
			log("! OP22 default controls changed; reset again before applying")
			return false
		end
		self.op22_defaults_pending=false
	end''','commit only explicit Accept before SaveValues')
    b=rep(b,b'function options_dialog:OnBtnCancel()\n\tlocal opt = COptionsManager()',b'''function options_dialog:OnBtnCancel()
	local opt = COptionsManager()
	if self.op22_defaults_pending then
		opt:CancelDefaultControls()
		self.op22_defaults_pending=false
	end
	-- Return controls UI to actual live bindings; no native binding command executed.
	opt:SetCurrentValues("key_binding")
	opt:SaveBackupValues("key_binding")''','Cancel clears preview')
    b=rep(b,b'''\t\t\t\t\tself:GetHolder():start_stop_menu\t(self.owner, true) --new(show main window)
\t\t\t\t\tself:GetHolder():start_stop_menu\t(self,true)
\t\t\t\t\tself.owner:Show\t\t\t\t\t\t(true)''',b'\t\t\t\t\tself:OnBtnCancel()','Esc same actual cancellation path')
    c=old[C]
    c=rep(c,b'''\tself.op22_reset_default_button=btn
\tbtn:SetText("Default: N/A")
\tbtn:Enable(false)''',b'''\tself.op22_reset_default_button=btn
	local ok,supported=pcall(function()
		local opt=COptionsManager()
		return type(opt.StageDefaultControls)=="function" and type(opt.CommitDefaultControls)=="function" and type(opt.CancelDefaultControls)=="function"
	end)
	self.op22_reset_default_available=ok and supported
	if not self.op22_reset_default_available then
		btn:SetText("Default: N/A")
		btn:Enable(false)
	end''','conditional actual native reset button')
    return {M:b,C:c}
def main():
    p=argparse.ArgumentParser();p.add_argument('--repo',required=True,type=Path);p.add_argument('--safe',required=True,type=Path);p.add_argument('--lua-dll',required=True,type=Path);p.add_argument('--output',required=True,type=Path);a=p.parse_args()
    req(not a.output.exists(),'fresh stage only');m=json.loads((a.safe/'GAMEDATA_NATIVE_OPTION_GUARDS.json').read_text());req(m['patch_sha256']=='1bbe181a6a712e1cba1ed381336d9a17f7c5188b3bad99cbe37cf567995344f6','exact Wave11 safe base')
    pins={x['file']:x['after_sha256'] for x in m['files']};old={x:(a.safe/'candidate'/x).read_bytes() for x in (M,C)};req(all(sha(b)==pins[x] for x,b in old.items()),'base drift')
    helper=a.repo/'tests/timer_pending_isolated/timer_pending_runtime_fixture_v2.py';spec=importlib.util.spec_from_file_location('fixture',helper);h=importlib.util.module_from_spec(spec);spec.loader.exec_module(h)
    sys.path.insert(0,str(a.repo/'tools'));from verify_native_patch_chain import apply_delta
    new=edits(old);delta=b'';recs=[];a.output.mkdir(parents=True)
    for rel,b in new.items():
        h.compile_only(b,a.lua_dll);d=b''.join(difflib.diff_bytes(difflib.unified_diff,old[rel].splitlines(True),b.splitlines(True),fromfile=('a/'+rel).encode(),tofile=('b/'+rel).encode()));req(d and apply_delta(old[rel],d)==b,'exact replay '+rel);delta+=d
        recs.append({'file':rel,'before_sha256':sha(old[rel]),'after_sha256':sha(b)})
        q=a.output/'candidate'/rel;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(b)
    (a.output/'op22-gamedata-default-controls-transaction.patch').write_bytes(delta)
    obj={'patch_sha256':sha(delta),'files':recs,'requires_base_patch_sha256':m['patch_sha256'],'requires_native_export':'COptionsManager::{Stage,Commit,Cancel}DefaultControls','scope':'Real defaults pending only after native UI preview. Real reset after explicit Accept; Cancel/Esc/finalize discard pending; no global mutations; safe disabled fallback if native methods unavailable.'}
    (a.output/'GAMEDATA_DEFAULT_CONTROLS_TRANSACTION.json').write_text(json.dumps(obj,indent=2),encoding='ascii');print(json.dumps(obj,indent=2))
if __name__=='__main__':main()
