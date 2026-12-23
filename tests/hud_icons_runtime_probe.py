#!/usr/bin/env python3
"""Temporary OP native HUD icons and completed actor update probe, dev only."""
from pathlib import Path
import argparse,hashlib,json,os,tempfile
ROOT=Path(__file__).resolve().parents[1]; BACKUP=ROOT/'.local/hud-icons-probe'
def sha(b):return hashlib.sha256(b).hexdigest()
def atomic(p,b):
    with tempfile.NamedTemporaryFile(dir=p.parent,prefix='op22-spawn-probe-',suffix='.tmp',delete=False) as f:t=Path(f.name);f.write(b)
    try:os.replace(t,p)
    finally:
        if t.exists():t.unlink()
def edit(name,b):
    nl=b'\r\n' if b'\r\n' in b else b'\n'
    def rep(anchor,body):
        nonlocal b
        a=anchor.encode()+nl;assert b.count(a)==1
        b=b.replace(a,body.encode().replace(b'\n',nl)+nl,1)
    if name=='sleepless.script':
        rep('function CSleepless:sleepless_effector(factor_p)', """local __op22_hud_probe_done = false
function CSleepless:sleepless_effector(factor_p)
    if not __op22_hud_probe_done then
        local wnd = assert(get_mainwnd(), "OP22 actual mainwnd missing")
        local view = assert(wnd:GetIconsView(), "OP22 native HUD icon view missing")
        local alias_view = assert(ActorMenu.get_maingame():GetIconsView())
        local widget = CUIStatic()
        widget:SetAutoDelete(false)
        widget:SetWndRect(Frect():set(0,0,20,20))
        widget:SetWindowName("op22_hud_probe")
        assert(not view:HasWindow(widget))
        assert(op22_compat.show_hud_icon(widget))
        assert(view:HasWindow(widget) and alias_view:HasWindow(widget))
        assert(op22_compat.show_hud_icon(widget))
        assert(op22_compat.hide_hud_icon(widget))
        assert(not view:HasWindow(widget) and not alias_view:HasWindow(widget))
        assert(op22_compat.hide_hud_icon(widget))
        widget:SetWindowName("op22_hud_probe_reused")
        assert(op22_compat.show_hud_icon(widget) and op22_compat.hide_hud_icon(widget))
        local f = assert(io.open("_appdata_ixray_/op22_hud_icons_probe.log","a"))
        f:write("real HUD view: alias same membership; repeated add/remove; widget survives removal and can be reattached\\n"); f:close()
        __op22_hud_probe_done = true
    end""")
    else:
        b=b'local __op22_update_count = 0'+nl+b
        rep('\t\tself:first_update(delta)', '''		self:first_update(delta)
		local f = assert(io.open("_appdata_ixray_/op22_hud_icons_probe.log", "a"))
		f:write("actor first_update completed\\n"); f:close()''')
        rep('function actor_binder:update(delta)', '''function actor_binder:update(delta)
	__op22_update_count = __op22_update_count + 1
	if __op22_update_count == 100 then
		local f = assert(io.open("_appdata_ixray_/op22_hud_icons_probe.log", "a"))
		f:write("actor update entered 100 times\\n"); f:close()
	end''')
    return b
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',required=True,type=Path);g=p.add_mutually_exclusive_group(required=True);g.add_argument('--apply',action='store_true');g.add_argument('--restore',action='store_true');a=p.parse_args();dev=a.game_root.resolve(strict=True)
    if not dev.name.casefold().endswith(' dev') or not (dev/'bin_ixray_hudicons').is_dir():raise ValueError('dev only')
    meta=BACKUP/'hashes.json'
    if a.restore:
        records=json.loads(meta.read_text(encoding='utf-8'))
        for rec in records:
            path=(dev/rec['file']).resolve(strict=True);assert path.is_relative_to(dev/'gamedata');old=(BACKUP/path.name).read_bytes();assert sha(old)==rec['before'];cur=sha(path.read_bytes());assert cur in (rec['after'],rec['before']);atomic(path,old);assert path.read_bytes()==old
        print('Both probe files restored; original hashes verified');return
    if (dev/'_appdata_ixray_/op22_hud_icons_probe.log').exists():raise FileExistsError('Existing runtime probe')
    records=[];changes=[];BACKUP.mkdir(parents=True,exist_ok=True)
    for name in ('sleepless.script','bind_actor.script'):
        paths=list((dev/'gamedata/scripts').rglob(name));assert len(paths)==1;path=paths[0].resolve(strict=True);assert path.is_relative_to(dev/'gamedata');old=path.read_bytes();new=edit(name,old);backup=BACKUP/name
        if backup.exists():assert backup.read_bytes()==old
        backup.write_bytes(old);records.append({'file':path.relative_to(dev).as_posix(),'before':sha(old),'after':sha(new)});changes.append((path,new))
    meta.write_text(json.dumps(records,indent=2)+'\n',encoding='utf-8')
    for path,b in changes:atomic(path,b)
    print('Temporary HUD icons probe installed')
if __name__=='__main__':main()
