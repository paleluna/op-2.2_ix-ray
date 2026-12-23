#!/usr/bin/env python3
"""Stage PDA lifecycle and deferred exact close. Never modify live files."""
from pathlib import Path
import argparse,difflib,hashlib,importlib.util,json,re,subprocess,sys
def sha(x):return hashlib.sha256(x).hexdigest()
def req(x,m):
    if not x:raise ValueError(m)
def replace_once(b,a,c,desc):
    req(b.count(a)==1,'anchor mismatch: '+desc)
    return b.replace(a,c,1)
def eol(b):
    return b'\r\n' if b'\r\n' in b else b'\n'
def rep(b,old,new,desc):
    nl=eol(b);return replace_once(b,old.replace(b'\n',nl),new.replace(b'\n',nl),desc)
DIALOG_H='src/xrUI/Widgets/UIDialogWnd.h'
HOLDER='src/xrUI/Widgets/UIDialogHolder.cpp'
PDA_H='src/xrGame/ui/UIPdaWnd.h'
PDA_CPP='src/xrGame/ui/UIPdaWnd.cpp'
HUD_H='src/xrGame/ui/UIGameCustom.h'
HUD_CPP='src/xrGame/ui/UIGameCustom.cpp'
HUD_SCRIPT='src/xrGame/ui/UIGameCustom_script.cpp'
KEY_SCRIPT='src/xrGame/key_binding_registrator_script.cpp'
FILES=[DIALOG_H,HOLDER,PDA_H,PDA_CPP,HUD_H,HUD_CPP,HUD_SCRIPT,KEY_SCRIPT]
LUA='gamedata/scripts/pda_addons.script'
def cpp_edits(old):
    new={}
    new[DIALOG_H]=rep(old[DIALOG_H],b'\tvirtual bool IR_process\t\t\t\t\t\t();\n\n\tvirtual CUIWindow* ui_cast_window() { return this; }',b'\tvirtual bool IR_process\t\t\t\t\t\t();\n\n\tvirtual CUIWindow* ui_cast_window() { return this; }\n\t// Only after StartMenu has installed the actual input receiver and indicator state.\n\tvirtual void OnMenuStarted() {}\n\tvirtual void BeforeMenuStopped() {}','dialog hook')
    new[HOLDER]=rep(old[HOLDER],b'\t\tGActorInterface->IR_OnKeyboardRelease(get_action_dik(kWPN_FIRE));\n\t}\n}\n\nvoid CDialogHolder::StartStopMenu',b'\t\tGActorInterface->IR_OnKeyboardRelease(get_action_dik(kWPN_FIRE));\n\t}\n\n\t// Call last: a legacy PDA callback can open another dialog or close itself.\n\t// The existing early Show and talk-dialog short-close handling stay unchanged.\n\tif (pDialog->IsShown() && pDialog->GetHolder() == this && TopInputReceiver() == pDialog)\n\t\tpDialog->OnMenuStarted();\n}\n\nvoid CDialogHolder::StartStopMenu','post-start callback')
    new[HOLDER]=rep(new[HOLDER],b'\tR_ASSERT( pDialog->IsShown() );\n\n\tif( TopInputReceiver()==pDialog )',b'\tR_ASSERT( pDialog->IsShown() );\n\t// Exact owner may close its covering child first; preserves the existing\n\t// indicator stack and leaves unrelated dialogs untouched.\n\tpDialog->BeforeMenuStopped();\n\n\tif( TopInputReceiver()==pDialog )','pre-stop owner cover cleanup')
    b=old[PDA_H]
    b=rep(b,b'private:\n\tbool m_isSetActiveSubdialog = false;',b'private:\n\tbool m_op22_close_requested = false;\n\tCUIDialogWnd* m_op22_cover = nullptr; // non-owning, compare only to actual top receiver\n\tbool m_isSetActiveSubdialog = false;','PDA state')
    b=rep(b,b'\tvirtual void \t\t\tShow\t\t\t\t(bool status);',b'\tvirtual void \t\t\tShow\t\t\t\t(bool status);\n\tvoid OnMenuStarted() override;\n\tvoid BeforeMenuStopped() override;\n\tbool RequestLegacyClose();\n\tbool CoverLegacyOverlay(CUIDialogWnd* overlay);','PDA hook/close/cover')
    new[PDA_H]=b
    b=old[PDA_CPP];nl=eol(b)
    start=b.index(b'void CUIPdaWnd::Show(bool status)')
    end=b.index(b'void CUIPdaWnd::UpdateDateTime',start)
    show=b[start:end]
    # Preserve the pre-existing open info BEFORE initial native tab/page events,
    # but issue all opening work after the holder has installed the receiver.
    prefix=b'void CUIPdaWnd::Show(bool status)'+nl+b'{'+nl+b'\tinherited::Show\t\t\t\t\t\t(status);'+nl+b'\tif(status)'+nl+b'\t{'+nl
    req(show.startswith(prefix),'known Show prefix')
    width=b'\t\tUI().GetUICursor().m_static->SetWidth(UI().GetUICursor().m_width_initial * CHudPdaAnimator::GetPDAScreen_kx());'+nl
    marker=b'\t'+b'}'+nl+b'\telse'+nl+b'\t{'+nl
    req(show.count(marker)==1 and show[len(prefix):].startswith(width),'Show branch anchors')
    opening,closing=show[len(prefix)+len(width):].split(marker,1)
    req(opening.startswith(b'\t\tInventoryUtilities::SendInfoToActor\t(PdaActorInfo::Show);'+nl),'original event')
    req(closing.endswith(b'\t}'+nl+b'}'+nl+nl),'Show closing suffix')
    opening=b''.join(line[1:] if line.startswith(b'\t') else line for line in opening.splitlines(True))
    event=b'\tInventoryUtilities::SendInfoToActor\t(PdaActorInfo::Show);'+nl
    opening=replace_once(opening,event,event+b'\tif (!IsShown() || !GetHolder()) return;'+nl,'callback may synchronously close')
    state=b'\tm_op22_close_requested = false;'+nl+b'\tm_op22_cover = nullptr;'+nl
    show_new=prefix.replace(b'\tif(status)'+nl,state+b'\tif(status)'+nl)+width+marker+closing
    hook=b'void CUIPdaWnd::OnMenuStarted()'+nl+b'{'+nl+b'\tif (!IsShown() || !GetHolder() || GetHolder()->TopInputReceiver() != this) return;'+nl+opening+b'}'+nl+nl
    extra=b'''void CUIPdaWnd::BeforeMenuStopped()
{
	// Close exactly our covering overlay first, if it is current top. This
	// restores the saved PDA indicator state before the PDA restores gameplay.
	auto* holder = GetHolder();
	CUIDialogWnd* cover = m_op22_cover;
	m_op22_cover = nullptr;
	if (holder && cover && holder->TopInputReceiver() == cover)
		holder->StopDialog(cover);
}

bool CUIPdaWnd::RequestLegacyClose()
{
	if (!IsShown() || !GetHolder() || GetHolder()->TopInputReceiver() != this)
		return false;
	m_op22_close_requested = true;
	return true;
}

bool CUIPdaWnd::CoverLegacyOverlay(CUIDialogWnd* overlay)
{
	if (!overlay || overlay == this || !IsShown() || !GetHolder() ||
		GetHolder()->TopInputReceiver() != overlay || overlay->GetHolder() != GetHolder() || !overlay->IsShown())
		return false;
	m_op22_cover = overlay;
	return true;
}

'''.replace(b'\n',nl)
    b=b[:start]+show_new+hook+extra+b[end:]
    b=rep(b,b'void CUIPdaWnd::Update()\n{\n\tinherited::Update();',b'void CUIPdaWnd::Update()\n{\n\t// The request comes from the child button. Never destroy that child while\n\t// its mouse callback is still executing.\n\tif (m_op22_cover && GetHolder() && GetHolder()->TopInputReceiver() == this)\n\t{\n\t\t// An external generic close dismissed the broken overlay, so close\n\t\t// its actual owner instead of revealing a broken PDA as normal.\n\t\tm_op22_cover = nullptr;\n\t\tHideDialog();\n\t\treturn;\n\t}\n\tif (m_op22_close_requested)\n\t{\n\t\tm_op22_close_requested = false;\n\t\tif (IsShown() && GetHolder() && GetHolder()->TopInputReceiver() == this)\n\t\t{\n\t\t\tHideDialog();\n\t\t\treturn;\n\t\t}\n\t}\n\tinherited::Update();','deferred normal close')
    b=rep(b,b'void CUIPdaWnd::Draw()\n{\n\tif (g_pdaRenderFrame == Device.dwFrame)',b'void CUIPdaWnd::Draw()\n{\n\t// Broken PDA overlay covers the underlying native window, but it remains\n\t// shown and in its holder. Do not send a spurious hide/info event.\n\tif (m_op22_cover && GetHolder() && GetHolder()->TopInputReceiver() == m_op22_cover)\n\t\treturn;\n\tif (g_pdaRenderFrame == Device.dwFrame)','cover only when exact overlay top')
    new[PDA_CPP]=b
    new[HUD_H]=rep(old[HUD_H],b'\t\t\tvoid\t\tHidePdaMenu\t\t\t\t();',b'\t\t\tvoid\t\tHidePdaMenu\t\t\t\t();\n\t\t\tbool RequestOp22PdaClose();\n\t\t\tbool CoverOp22PdaOverlay(CUIDialogWnd* overlay);','hud declarations')
    new[HUD_CPP]=rep(old[HUD_CPP],b'bool CUIGameCustom::ShowRadialMenuWeapon()\n{',b'bool CUIGameCustom::RequestOp22PdaClose()\n{\n\treturn m_PdaMenu && m_PdaMenu->RequestLegacyClose();\n}\n\nbool CUIGameCustom::CoverOp22PdaOverlay(CUIDialogWnd* overlay)\n{\n\treturn m_PdaMenu && m_PdaMenu->CoverLegacyOverlay(overlay);\n}\n\nbool CUIGameCustom::ShowRadialMenuWeapon()\n{','HUD typed native request')
    new[HUD_SCRIPT]=rep(old[HUD_SCRIPT],b'\t\t\t.def("HidePdaMenu",\t\t\t\t&CUIGameCustom::HidePdaMenu)',b'\t\t\t.def("HidePdaMenu",\t\t\t\t&CUIGameCustom::HidePdaMenu)\n\t\t\t.def("RequestOp22PdaClose", &CUIGameCustom::RequestOp22PdaClose)\n\t\t\t.def("CoverOp22PdaOverlay", &CUIGameCustom::CoverOp22PdaOverlay)','HUD bindings')
    new[KEY_SCRIPT]=rep(old[KEY_SCRIPT],b'\t\t\t\tvalue("kACTIVE_JOBS",\t\t\t\tint(kACTIVE_JOBS)),',b'\t\t\t\tvalue("kACTIVE_JOBS",\t\t\t\tint(kACTIVE_JOBS)),\n\t\t\t\tvalue("kMAP", int(kMAP)),\n\t\t\t\tvalue("kCONTACTS", int(kCONTACTS)),','real existing native PDA action enum exports')
    return new
NEW_LUA=rb'''-- Original normal close button and broken PDA page; native info opening now
-- arrives only after the actual PDA is the holder's input receiver.
local wnd = nil

function on_info(info_id)
	if info_id == "ui_pda" then
		local l_mir=level.main_input_receiver()
		if wnd or not l_mir then return end
		wnd=PDAAdd(l_mir)
		wnd:ActivateBroken()
	elseif info_id == "ui_pda_hide" then
		if wnd then
			local old=wnd
			wnd=nil
			old:DetachWnd()
		end
	end
end

class "PDAAdd" (CUIScriptWnd)

function PDAAdd:__init(owner) super()
	self.owner=owner
	self:Init(0,0,1024,768)
	self:InitControls()
end

function PDAAdd:InitControls()
	local xml=CScriptXmlInit()
	xml:ParseFile("ui_pda_add.xml")
	self.broken=has_info("pda_dont_work")
	if self.broken then
		self:SetWindowName("op22_pda_broken_overlay")
		xml:InitStatic("bsod_back",self)
		local k=(1024/768)/(screen.width/screen.height)
		local w=1920
		local h=(w*696/974)*k
		self.bsod=CUIStatic()
		self.bsod:Init(25,32,974,696)
		self.bsod:SetAutoDelete(true)
		self.bsod:InitTexture("ui\\ui_bsod")
		self.bsod:SetOriginalRect(0,0,w,h)
		self.bsod:SetStretchTexture(true)
		self:AttachChild(self.bsod)
		self:Register(xml:InitButton("btn_off",self),"button_off")
		self:AddCallback("button_off",ui_events.BUTTON_CLICKED,function()
			self.close_requested=true
		end,self)
	else
		self.stat=CUIStatic()
		self.stat:Init(0,0,1024,768)
		self.stat:SetWindowName("op22_pda_addon")
		self.stat:SetAutoDelete(true)
		self.owner:AttachChild(self.stat)
		self.stat:Show(true)
		local btn=xml:InitButton("btn_off",self.stat)
		self:Register(btn,"button_off")
		self:AddCallback("button_off",ui_events.BUTTON_CLICKED,function()
			-- Native queue closes on the next PDA Update, once click has returned.
			-- Do not close an unrelated input receiver and do not destroy this
			-- button inside its own native mouse event.
			get_hud():RequestOp22PdaClose()
		end,self)
	end
end

function PDAAdd:ActivateBroken()
	if not self.broken then return end
	-- Keep the real PDA shown/in its holder. Starting a covering native modal
	-- must never call owner:Show(false), which fires the hide info recursively.
	level.start_stop_menu(self,true)
	if not get_hud():CoverOp22PdaOverlay(self) then
		log("! OP22 PDA broken overlay refused: closing actual PDA")
		local holder=self:GetHolder()
		if holder and self:IsShown() then holder:start_stop_menu(self,true) end
		if self.owner:IsAlive() and self.owner:IsShown() then self.owner:HideDialog() end
	end
end

function PDAAdd:DetachWnd()
	self.close_requested=false
	if self.stat then
		local stat=self.stat
		self.stat=nil
		if self.owner:IsAlive() and stat:IsAlive() then
			self.owner:DetachChild(stat) -- native AutoDelete owns exactly once
		end
	elseif self:IsShown() and self:GetHolder() then
		-- Native PDA can close due to death/transition while the overlay is top.
		self:GetHolder():start_stop_menu(self,true)
	end
end

function PDAAdd:Update()
	CUIScriptWnd.Update(self)
	if not self.broken or not self.close_requested then return end
	local holder=self:GetHolder()
	local top=holder and holder:TopInputReceiver()
	if not top or top:WindowName()~="op22_pda_broken_overlay" or not self:IsShown() then return end
	self.close_requested=false
	holder:start_stop_menu(self,true) -- actual modal first; no reentrant hide
	if self.owner:IsAlive() and self.owner:IsShown() then self.owner:HideDialog() end
end

function PDAAdd:OnKeyboard(dik,action)
	CUIScriptWnd.OnKeyboard(self,dik,action)
	if self.broken and action==ui_events.WINDOW_KEY_PRESSED then
		local bind=dik_to_bind(dik)
		if bind==key_bindings.kQUIT or bind==key_bindings.kACTIVE_JOBS or bind==key_bindings.kMAP or bind==key_bindings.kCONTACTS then
			self.close_requested=true
		end
	end
	return true
end
'''
def patch_bytes(old,new):
    patch=b'';records=[]
    for rel,b in new.items():
        before=old[rel]
        hunks=b''.join(difflib.diff_bytes(difflib.unified_diff,before.splitlines(True),b.splitlines(True),fromfile=('a/'+rel).encode(),tofile=('b/'+rel).encode()))
        req(hunks,'no patch '+rel)
        patch+=hunks;records.append({'file':rel,'before_sha256':sha(before),'after_sha256':sha(b)})
    return patch,records
def main():
    p=argparse.ArgumentParser()
    p.add_argument('--repo',required=True,type=Path);p.add_argument('--game-root',required=True,type=Path)
    p.add_argument('--lua-dll',required=True,type=Path);p.add_argument('--output',required=True,type=Path)
    a=p.parse_args()
    dev=a.game_root.resolve(strict=True);repo=a.repo.resolve(strict=True)
    req(dev.name.casefold().endswith(' dev'),'DEV only')
    dst=a.output.resolve();req(not dst.exists() and not dst.is_relative_to(dev),'fresh staging only')
    src=(repo/'.local/ixray-source').resolve(strict=True)
    sys.path.insert(0,str(repo/'tools'));from verify_native_patch_chain import apply_delta
    actual_commit=subprocess.check_output(['git','-C',str(src),'rev-parse','HEAD']).decode().strip()
    req(actual_commit=='ebfe2458295a73b4e3e1c011576a5f621f629ce4','pinned source only')
    old={rel:(src/rel).read_bytes() for rel in FILES};new=cpp_edits(old)
    original=(dev/LUA).read_bytes()
    req(original.count(b'level.main_input_receiver()')==2 and original.count(b'self.owner:Show(false)')==1,'original Lua anchors')
    lua=NEW_LUA.replace(b'\n',eol(original))
    # Preserve source encoding and original header line, not incidental diff.
    lua=original.splitlines(True)[0]+lua
    spec=importlib.util.spec_from_file_location('fixture',repo/'tests/timer_pending_isolated/timer_pending_runtime_fixture_v2.py')
    h=importlib.util.module_from_spec(spec);spec.loader.exec_module(h);h.compile_only(lua,a.lua_dll.resolve(strict=True))
    cpp,cr=patch_bytes(old,new);lp,lr=patch_bytes({LUA:original},{LUA:lua})
    # Exact replay, including original line endings, verifies no collateral edits.
    for patch,base,after in [(cpp,old,new),(lp,{LUA:original},{LUA:lua})]:
        rows={s.splitlines()[0].decode():s for s in re.split(rb'(?m)^--- a/',patch)[1:]}
        for rel,b in after.items():req(apply_delta(base[rel],rows[rel])==b,'replay mismatch '+rel)
    dst.mkdir(parents=True)
    (dst/'op22-native-pda-addon-lifecycle.patch').write_bytes(cpp)
    (dst/'NATIVE_PDA_ADDON_LIFECYCLE.json').write_text(json.dumps({'source_commit':actual_commit,'patch_sha256':sha(cpp),'files':cr,'scope':'Scoped post-input receiver PDA event; deferred exact-owned close; actual broken overlay cover with native owner shown. Requires full fresh UI+Game compile and actual runtime.'},indent=2),encoding='ascii')
    (dst/'op22-gamedata-pda-addon-lifecycle.patch').write_bytes(lp)
    (dst/'GAMEDATA_PDA_ADDON_LIFECYCLE.json').write_text(json.dumps({'patch_sha256':sha(lp),'files':lr,'scope':'Requires native PDA lifecycle patch; no story flag manipulation.'},indent=2),encoding='ascii')
    for rel,b in new.items():
        p=dst/'candidate-native'/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
    p=dst/'candidate-gamedata'/LUA;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(lua)
    print(json.dumps({'cpp_patch':sha(cpp),'gamedata_patch':sha(lp),'files_native':cr,'files_lua':lr},indent=2))
if __name__=='__main__':main()
