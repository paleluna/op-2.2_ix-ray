#!/usr/bin/env python3
"""Stage narrow OP Options native command bridge; do not modify DEV."""
from pathlib import Path
import argparse, difflib, hashlib, importlib.util, json, re, sys, xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parent
MAIN='gamedata/scripts/ui/ui_mm_opt_main.script'
VIDEO='gamedata/scripts/ui/ui_mm_opt_video.script'
ADV='gamedata/scripts/ui/ui_mm_opt_video_adv.script'
SOUND='gamedata/scripts/ui/ui_mm_opt_sound.script'
CONTROLS='gamedata/scripts/ui/ui_mm_opt_controls.script'
XMLS=['gamedata/configs/ui/ui_mm_opt.xml','gamedata/configs/ui/ui_mm_opt_16.xml']
PIN={
 MAIN:'9dae57b510de33e5066d81dd43ebe904ad288239accc67776ef7baea75ac0e45',
 VIDEO:'0668db66d19005b011a5d1ec1d814c914622e82aeba34f7a8f6e4b1be74fec72',
 ADV:'28601d42177d0f60f83ba11ddc3b1699815e522c90c811ddfdc4a9fb5a35f989',
 SOUND:'527044ff5f718ef31021dbcf6b9ceda44ea4ffd8dc6dff224abba6f5d0c62963',
 CONTROLS:'75e320c1f14140abd63cbb76a4657e6e55cfe8118b8955df388a2ce6a6104ba5',
 **dict.fromkeys(XMLS,'a49806579b3bbf8665daee70743093544ff47b0f03d41933ffd7896d9e3d2308')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def req(x,m):
    if not x:raise ValueError(m)
def replace_once(b,a,c,desc):
    req(b.count(a)==1,'anchor mismatch: '+desc)
    return b.replace(a,c,1)
HELPER=b'''-- IX native Options bindings: only construct real controls for available console commands.
-- Missing controls render a noninteractive status label instead, so no false value,
-- no absent-command options registration, and no zero-denominator float slider.
function options_dialog:InitAvailableOption(xml,factory,path,parent)
	local entry=xml:ReadAttribute(path..":options_item",0,"entry")
	assert(entry and entry~="","OP22 native option entry missing: "..path)
	if get_console():get_string(entry)~=nil then
		return xml[factory](xml,path,parent)
	end
	log("! OP22 native option unavailable: [%s] not registered",entry)
	-- Real original embedded checkbox caption uses its XML-selected font. Do
	-- not convert its Cyrillic bytes through a different font. Separate ASCII
	-- N/A label owns no settings item and is aligned beside the caption.
	local embedded=xml:NodeExist(path..":text",0)
	if embedded then
		local caption=xml:InitStatic(path,parent)
		caption:SetTextColor(255,156,156,156)
		caption:Enable(false)
	end
	local status=CUIStatic()
	xml:InitWindow(path,0,status)
	local p=status:GetWndPos()
	if embedded or path=="tab_sound:track_mm_volume" then
		status:SetWndPos(280,p.y)
		status:SetWidth(160)
	else
		status:SetWidth(math.max(status:GetWidth(),245))
	end
	status:SetAutoDelete(true)
	status:SetFont(GetFontMedium())
	status:SetTextColor(255,156,156,156)
	status:SetText("[IX-Ray: N/A]")
	status:Enable(false)
	parent:AttachChild(status)
	return nil
end

'''
def edits(orig):
    out={}
    b=orig[MAIN];nl=b'\r\n' if b'\r\n' in b else b'\n'
    anchor=b'function options_dialog:InitControls()'
    out[MAIN]=replace_once(b,anchor,HELPER.replace(b'\n',nl)+anchor,'native option helper')
    b=orig[VIDEO];nl=b'\r\n' if b'\r\n' in b else b'\n'
    # Existing IX language command reloads real language and defers UI recreation
    # after normal Apply. Do not retain obsolete restart-message callback.
    pat=rb'\thandler\.lang_box=xml:InitComboBox\("tab_video:list_languages",\t\t_st\)\r?\n\thandler:Register.*?\r?\n\thandler:AddCallback\("lang_box",.*?\r?\n\t,handler\)\t?\r?\n'
    rows=list(re.finditer(pat,b,re.S));req(len(rows)==1,'exact language callback block')
    row=rows[0];b=b[:row.start()]+b'\thandler.lang_box=handler:InitAvailableOption(xml,"InitComboBox","tab_video:list_languages",_st)'+nl+b[row.end():]
    b=replace_once(b,b'xml:InitComboBox\t\t\t\t("tab_video:cb_fps_lock",\t\t\t_st)',b'handler:InitAvailableOption(xml,"InitTrackBar","tab_video:track_fps_limit",_st)','FPS integer bridge')
    out[VIDEO]=b
    out[ADV]=orig[ADV];out[SOUND]=orig[SOUND];out[CONTROLS]=orig[CONTROLS]
    # Route each optional standard native options control through actual
    # console availability. Keep mandatory renderer/preset (must exist) unchanged.
    path_map={}
    for rel in (VIDEO,ADV,SOUND,CONTROLS):
        b=out[rel]
        pattern=rb'(?m)^([ \t]*(?:ctl[ \t]*=[ \t]*)?)xml:(Init(?:ComboBox|TrackBar|Check))[ \t]*\("([^"]+)",[ \t]*(_st|self)\)'
        found=[]
        def sub(m):
            prefix,kind,path,parent=m.groups()
            found.append(path.decode())
            return prefix+b'handler:InitAvailableOption(xml,"'+kind+b'","'+path+b'",'+parent+b')'
        b2=re.sub(pattern,sub,b)
        req(found,rel+' no bindings rewritten')
        # Handler preconditions can be absent on renderer-specific build.
        if rel==ADV:
            b2,n=re.subn(rb'(?m)^(\s*)handler\.m_preconditions\[ctl\][ \t]*=[ \t]*(only_(?:2|12)_mode)',rb'\1if ctl then handler.m_preconditions[ctl]=\2 end',b2)
            req(n==4,'exact 4 conditional renderer options')
        out[rel]=b2;path_map[rel]=found
    for rel in XMLS:
        b=orig[rel];nl=b'\r\n' if b'\r\n' in b else b'\n'
        pat=rb'(?ms)^\t\t<cb_fps_lock\b.*?</cb_fps_lock>'
        rows=list(re.finditer(pat,b));req(len(rows)==1,'exact FPS old XML')
        old=rows[0].group(0);req(old.count(b'entry="r_fps_lock"')==1,'old FPS command')
        replacement=nl.join((b'\t\t<track_fps_limit x="194" y="0" width="245" height="21" is_integer="1" step="1" show_value="1">',b'\t\t\t<options_item entry="rs_fps_limit" group="mm_opt_video_adv"/>',b'\t\t</track_fps_limit>'))
        b=replace_once(b,old,replacement,'old fps combo')
        b=replace_once(b,b'entry="g_lang" group="mm_opt_video"',b'entry="language" group="mm_opt_video"','real language option')
        out[rel]=b
    return out,path_map
def main():
    p=argparse.ArgumentParser()
    p.add_argument('--repo',required=True,type=Path);p.add_argument('--game-root',required=True,type=Path);p.add_argument('--lua-dll',required=True,type=Path);p.add_argument('--output',required=True,type=Path)
    a=p.parse_args()
    dev=a.game_root.resolve(strict=True);req(dev.name.casefold().endswith(' dev'),'DEV only')
    dst=a.output.resolve();req(not dst.exists() and not dst.is_relative_to(dev),'fresh staging only')
    helper=a.repo/'tests/timer_pending_isolated/timer_pending_runtime_fixture_v2.py'
    spec=importlib.util.spec_from_file_location('fixture',helper);h=importlib.util.module_from_spec(spec);spec.loader.exec_module(h)
    sys.path.insert(0,str(a.repo/'tools'))
    from verify_native_patch_chain import apply_delta
    orig={}
    for rel,pin in PIN.items():
        p=(dev/rel).resolve(strict=True);req(p.is_relative_to(dev/'gamedata'),'path escape')
        orig[rel]=p.read_bytes();req(sha(orig[rel])==pin,'baseline drift '+rel)
    new,path_map=edits(orig)
    root=ET.fromstring(new[XMLS[0]]);req(new[XMLS[0]]==new[XMLS[1]],'base/aspect diverged')
    # Every active adjusted control still has exact native option registration.
    references=set()
    for rel,b in new.items():
        if rel.endswith('.script'):
            h.compile_only(b,a.lua_dll.resolve(strict=True))
            for path in re.findall(rb'handler:InitAvailableOption\(xml,"Init(?:TrackBar|Check|ComboBox)","([^"]+)"',b):
                s=path.decode().replace(':','/');node=root.find(s)
                req(node is not None and node.find('options_item') is not None,'missing XML option: '+s)
                references.add((s,node.find('options_item').attrib['entry']))
    req(('tab_video/track_fps_limit','rs_fps_limit') in references and ('tab_video/list_languages','language') in references,'real bridges not referenced')
    patch=b'';records=[]
    for rel,b in new.items():
        before=orig[rel]
        hunks=b''.join(difflib.diff_bytes(difflib.unified_diff,before.splitlines(True),b.splitlines(True),fromfile=('a/'+rel).encode(),tofile=('b/'+rel).encode()))
        req(hunks and apply_delta(before,hunks)==b,'native exact replay failed '+rel)
        patch+=hunks
        records.append({'file':rel,'before_sha256':sha(before),'after_sha256':sha(b)})
    m={'patch_sha256':sha(patch),'files':records,'scope':'Stand-alone original options: dynamic real-command availability with noninteractive status label using native embedded-caption font; modern real rs_fps_limit integer slider and native language selection. No fake backend; v2 actual visible check / save/apply testing pending.','actual_control_bindings':[{'xml_path':s,'console_entry':c} for s,c in sorted(references)]}
    dst.mkdir(parents=True)
    (dst/'op22-gamedata-native-option-guards.patch').write_bytes(patch)
    (dst/'GAMEDATA_NATIVE_OPTION_GUARDS.json').write_text(json.dumps(m,indent=2),encoding='ascii')
    for rel,b in new.items():
        p=dst/'candidate'/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
    print(json.dumps(m,indent=2))
if __name__=='__main__':main()
