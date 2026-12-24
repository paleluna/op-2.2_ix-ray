#!/usr/bin/env python3
"""Stage native bindings UI null guards and original plain checkbox draw fix."""
from pathlib import Path
import argparse,hashlib,difflib,json,re,subprocess,sys
def sha(x):return hashlib.sha256(x).hexdigest()
def req(x,m):
    if not x:raise ValueError(m)
def rep(b,old,new,name):
    nl=b'\r\n' if b'\r\n' in b else b'\n'
    old=old.replace(b'\n',nl);new=new.replace(b'\n',nl)
    req(b.count(old)==1,'anchor mismatch: '+name)
    return b.replace(old,new,1)
KEY_LIST='src/xrGame/ui/UIKeyBinding.cpp'
KEY_EDIT='src/xrUI/Widgets/UIEditKeyBind.cpp'
CHECK_H='src/xrUI/Widgets/UICheckButton.h'
CHECK_CPP='src/xrUI/Widgets/UICheckButton.cpp'
def key_edits(old):
    new={}
    b=old[KEY_LIST]
    marker=b'''#ifdef DEBUG
			if ( kNOTBINDED == action_name_to_id(*exe) )
			{
				Msg("action [%s] not exist. update data",exe.c_str());
				continue;
			}
#endif'''
    fixed=b'''			// Old OP actions may not exist in this IX build. Do not construct
			// two editable CUIEditKeyBind objects with null m_action in Release.
			// Keep the actual original translated action visible, explicitly N/A.
			if (kNOTBINDED == action_name_to_id(*exe))
			{
				const char* caption = pItem->TextItemControl()->GetText();
				xr_string unavailable = caption ? caption : command_id.c_str();
				unavailable += " [IX-Ray: N/A]";
				pItem->TextItemControl()->SetText(unavailable.c_str());
				pItem->Enable(false);
				Msg("! OP22 legacy key binding unavailable: [%s]", exe.c_str());
				continue;
			}'''
    b=rep(b,marker,fixed,'release missing action row guard')
    new[KEY_LIST]=b
    b=old[KEY_EDIT]
    for signature in (b'bool CUIEditKeyBind::OnMouseDown(int mouse_btn)',b'bool CUIEditKeyBind::OnKeyboardAction(int dik, EUIMessages keyboard_action)'):
        anchor=signature+b'\n{'
        b=rep(b,anchor,anchor+b'\n\tif (!m_action)\n\t{\n\t\tSetEditMode(false);\n\t\treturn false;\n\t}',signature.decode())
    b=rep(b,b'void CUIEditKeyBind::BindAction2Key()\n{',b'void CUIEditKeyBind::BindAction2Key()\n{\n\tif (!m_action) return;','bind null')
    b=rep(b,b'void CUIEditKeyBind::OnMessage(const char* message)\n{',b'void CUIEditKeyBind::OnMessage(const char* message)\n{\n\tif (!m_action || !message) return;','message null')
    b=rep(b,b'\t_action* other_action\t= action_name_to_ptr(command);\n\tif( is_group_not_conflicted',b'\t_action* other_action\t= action_name_to_ptr(command);\n\tif (!other_action) return;\n\tif( is_group_not_conflicted','other action null')
    new[KEY_EDIT]=b
    return new
def check_edits(old):
    new={}
    # Override inherited DrawTexture only, existing virtual slot. Plain check
    # glyph draws native-sized atlas rect; frame line/window untouched.
    new[CHECK_H]=rep(old[CHECK_H],b'\tvirtual void\tUpdate\t\t\t\t\t();',b'\tvirtual void\tUpdate\t\t\t\t\t();\n\tvoid DrawTexture() override;','checkbox existing virtual slot override')
    b=old[CHECK_CPP]
    b=rep(b,b'void CUICheckButton::SetCurrentOptValue()\n{',b'''void CUICheckButton::DrawTexture()
{
	// A plain checkbox owns a small state glyph plus a wider text/interaction
	// rectangle. The ordinary 3t button stretches its texture over that full
	// rectangle; doing so here renders a smeared yellow/gray bar under text.
	// Use the original actual texture dimensions; retain real input geometry.
	if (m_frameline_mode == Framemode_None && m_background)
	{
		if (m_bTextureEnable)
		{
			m_background->SetStretchTexture(false);
			m_background->Draw();
		}
		return;
	}
	inherited::DrawTexture();
}

void CUICheckButton::SetCurrentOptValue()
{''','native plain checkbox draw')
    new[CHECK_CPP]=b
    return new
def main():
    p=argparse.ArgumentParser()
    p.add_argument('--repo',required=True,type=Path);p.add_argument('--output',required=True,type=Path)
    a=p.parse_args();repo=a.repo.resolve(strict=True);src=(repo/'.local/ixray-source').resolve(strict=True)
    dst=a.output.resolve();req(not dst.exists(),'fresh stage only')
    sys.path.insert(0,str(repo/'tools'));from verify_native_patch_chain import apply_delta
    commit=subprocess.check_output(['git','-C',str(src),'rev-parse','HEAD']).decode().strip()
    req(commit=='ebfe2458295a73b4e3e1c011576a5f621f629ce4','pinned source only')
    old={x:(src/x).read_bytes() for x in (KEY_LIST,KEY_EDIT,CHECK_H,CHECK_CPP)}
    dst.mkdir(parents=True)
    result=[]
    for stem,ident,edits,scope in [('keybinding-null-guards','KEYBINDING_NULL_GUARDS',key_edits(old),'Prevent actual unsupported action null pointer dereference; retain visible N/A row and native diagnostics; no fake bind.'),('plain-checkbox-draw','PLAIN_CHECKBOX_DRAW',check_edits(old),'Native plain checkbox state glyph uses actual atlas dimensions; frame mode and interaction geometry unchanged.')]:
        diff=b'';records=[]
        for rel,b in edits.items():
            before=old[rel];p=b''.join(difflib.diff_bytes(difflib.unified_diff,before.splitlines(True),b.splitlines(True),fromfile=('a/'+rel).encode(),tofile=('b/'+rel).encode()))
            req(p and apply_delta(before,p)==b,'exact replay mismatch '+rel)
            diff+=p;records.append({'file':rel,'before_sha256':sha(before),'after_sha256':sha(b)})
        patch=dst/('op22-native-'+stem+'.patch');patch.write_bytes(diff)
        m={'source_commit':commit,'patch_sha256':sha(diff),'files':records,'scope':scope,'validation':'Static exact source/replay and git apply --check. Native compile and real UI runtime pending; no runtime claim.'}
        (dst/('NATIVE_'+ident+'.json')).write_text(json.dumps(m,indent=2),encoding='ascii')
        cmd=['git','-C',str(src),'apply','--check','--verbose',str(patch)]
        subprocess.run(cmd,check=True)
        result.append(m)
    print(json.dumps(result,indent=2))
if __name__=='__main__':main()
