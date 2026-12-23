#!/usr/bin/env python3
"""Use actual IX-Ray HUD scroll view; never transfer ownership of script-created icons."""
from pathlib import Path
import argparse,difflib,hashlib,json,re
from nsafe_alias_patch import atomic
ROOT=Path(__file__).resolve().parents[1];LOCAL=ROOT/'.local/hud-icons';PATCH=ROOT/'patches/op22-hud-icons.patch';META=ROOT/'patches/HUD_ICONS.json'
FILES={'gamedata/scripts/op22_compat.script':0,'gamedata/scripts/affects/booster.script':2,'gamedata/scripts/affects/sickness.script':1,'gamedata/scripts/affects/sleepless.script':5}
HELPER='''-- OP22 HUD icons use the real CUIMainIngameWnd scroll view, owned by the HUD.
-- Script-created widgets retain their own ownership; never auto-delete on removal.
local function hud_icon_view()
    local wnd = get_mainwnd()
    return wnd and wnd:GetIconsView()
end
function show_hud_icon(widget)
    local view = hud_icon_view()
    if not view then return false end
    if not view:HasWindow(widget) then
        view:AddWindow(widget, false)
    end
    return view:HasWindow(widget)
end
function hide_hud_icon(widget)
    local view = hud_icon_view()
    if not view then return false end
    if view:HasWindow(widget) then view:RemoveWindow(widget) end
    return not view:HasWindow(widget)
end

'''
def sha(b):return hashlib.sha256(b).hexdigest()
def edit(rel,b,count):
 nl=b'\r\n' if b'\r\n' in b else b'\n'
 if count==0:
  anchor=b'function bind_inventory_events(binder)\n';assert b.count(anchor)==1;return b.replace(anchor,HELPER.encode()+anchor,1)
 assert b.count(b'get_mainwnd():GetIconsView()')==count
 text=b.decode('latin1').replace('\r\n','\n')
 text,n=re.subn(r'^([ \t]*)local icons_view=get_mainwnd\(\):GetIconsView\(\)[ \t]*\n',r'',text,flags=re.M);assert n==count
 text,n1=re.subn(r'^([ \t]*)if not icons_view:IsChildWindow\(([^)]+)\) then\n[ \t]*icons_view:AddWindow\(\2\)\n\1end[ \t]*$',r'\1op22_compat.show_hud_icon(\2)',text,flags=re.M)
 text,n2=re.subn(r'icons_view:RemoveWindow\(([^)]+)\)',r'op22_compat.hide_hud_icon(\1)',text);assert n1+n2>=count and 'icons_view' not in text
 if rel.endswith('booster.script'):
  anchor='\top22_compat.show_hud_icon(self.ui)\n\tself.ui_drawed=true';assert text.count(anchor)==1;text=text.replace(anchor,'\tself.ui_drawed=op22_compat.show_hud_icon(self.ui)',1)
 return text.replace('\n',nl.decode()).encode('latin1')
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',required=True,type=Path);g=p.add_mutually_exclusive_group(required=True);g.add_argument('--prepare',action='store_true');g.add_argument('--apply',action='store_true');g.add_argument('--restore',action='store_true');a=p.parse_args();dev=a.game_root.resolve(strict=True)
 if not dev.name.casefold().endswith(' dev') or not (dev/'bin_ixray_movement').is_dir():raise ValueError('dev only')
 diffs=[];records=[];changes=[]
 for rel,count in FILES.items():
  path=(dev/rel).resolve(strict=True);assert path.is_relative_to(dev/'gamedata');cur=path.read_bytes();before=LOCAL/'before'/rel;after=LOCAL/'after'/rel
  if a.prepare:
   data=edit(rel,cur,count);atomic(before,cur);atomic(after,data);diffs.append(b''.join(difflib.diff_bytes(difflib.unified_diff,cur.splitlines(keepends=True),data.splitlines(keepends=True),fromfile=('a/'+rel).encode(),tofile=('b/'+rel).encode())));records.append({'file':rel,'before_sha256':sha(cur),'after_sha256':sha(data),'original_view_calls':count})
  else:
   m=json.loads(META.read_text(encoding='utf-8'));record=next(x for x in m['files'] if x['file']==rel);b=before.read_bytes();n=after.read_bytes();assert sha(b)==record['before_sha256'] and sha(n)==record['after_sha256'] and sha(PATCH.read_bytes())==m['patch_sha256'];assert cur in (b,n);changes.append((path,n if a.apply else b))
 if a.prepare:
  diff=b''.join(diffs);PATCH.write_bytes(diff);META.write_text(json.dumps({'files':records,'patch_sha256':sha(diff),'depends_on':'op22-native-hud-icons.patch','scope':'Eight original view accesses; actual native HUD; HasWindow, AddWindow(widget,false), guarded RemoveWindow; no fake view, preserve Lua ownership.'},indent=2)+'\n',encoding='utf-8',newline='\n');print('Prepared patch; dev unchanged');return
 for path,target in changes:
  if path.read_bytes()!=target:atomic(path,target)
  assert path.read_bytes()==target
 print('Verified HUD Lua files', 'applied' if a.apply else 'restored')
if __name__=='__main__':main()
