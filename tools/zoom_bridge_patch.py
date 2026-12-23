#!/usr/bin/env python3
"""Prepare/apply/restore the real IX-Ray weapon zoom event bridge in dev only."""
from pathlib import Path
import argparse,difflib,hashlib,json,os,tempfile
ROOT=Path(__file__).resolve().parents[1];LOCAL=ROOT/'.local/zoom-bridge';MANIFEST=ROOT/'patches/ZOOM_BRIDGE.json';PATCH=ROOT/'patches/op22-zoom-bridge.patch'
COMPAT='gamedata/scripts/op22_compat.script';ACTOR='gamedata/scripts/binders/bind_actor.script'
HELPER='''-- OP handlers receive only the active item. IX receives owner, weapon.
local function op22_zoom_callback(native_name, ix_name)
    local ok, id = pcall(function() return callback[native_name] end)
    if ok and id ~= nil then return id, false end
    ok, id = pcall(function() return callback[ix_name] end)
    if ok and id ~= nil then return id, true end
    SemiLog("OP22 missing zoom callback: "..native_name.." / "..ix_name)
    return nil, false
end

local function op22_ix_zoom_in(binder, owner, active_item)
    return binder:on_zoom_in(active_item)
end

local function op22_ix_zoom_out(binder, owner, active_item)
    return binder:on_zoom_out(active_item)
end

function bind_zoom_events(binder)
    local zoom_in, ix_in = op22_zoom_callback("on_zoom_in", "weapon_zoom_in")
    local zoom_out, ix_out = op22_zoom_callback("on_zoom_out", "weapon_zoom_out")
    binder._op22_zoom_in = zoom_in
    binder._op22_zoom_out = zoom_out
    if zoom_in ~= nil then
        binder.object:set_callback(zoom_in, ix_in and op22_ix_zoom_in or binder.on_zoom_in, binder)
    end
    if zoom_out ~= nil then
        binder.object:set_callback(zoom_out, ix_out and op22_ix_zoom_out or binder.on_zoom_out, binder)
    end
end

function unbind_zoom_events(binder)
    if binder._op22_zoom_in ~= nil then
        binder.object:set_callback(binder._op22_zoom_in, nil)
        binder._op22_zoom_in = nil
    end
    if binder._op22_zoom_out ~= nil then
        binder.object:set_callback(binder._op22_zoom_out, nil)
        binder._op22_zoom_out = nil
    end
end

'''
def sha(b):return hashlib.sha256(b).hexdigest()
def atomic(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent,prefix='op22-zoom-',suffix='.tmp',delete=False) as f:tmp=Path(f.name);f.write(data)
    try:os.replace(tmp,path)
    finally:
        if tmp.exists():tmp.unlink()
def resolve(dev,rel):
    p=(dev/rel).resolve(strict=True);assert p.is_relative_to(dev/'gamedata');return p
def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--game-root',required=True,type=Path);g=ap.add_mutually_exclusive_group(required=True);g.add_argument('--prepare',action='store_true');g.add_argument('--apply',action='store_true');g.add_argument('--restore',action='store_true');g.add_argument('--verify',action='store_true');a=ap.parse_args();dev=a.game_root.resolve(strict=True)
    if not dev.name.casefold().endswith(' dev') or not (dev/'bin_ixray_time').is_dir():raise ValueError('dev only')
    if a.prepare:
        expected={e['file']:e['after_sha256'] for e in json.loads((ROOT/'patches/PATCHSET.json').read_text(encoding='utf-8'))['files']};entries=[];diff=[];items=[]
        for rel in (COMPAT,ACTOR):
            old=resolve(dev,rel).read_bytes();assert sha(old)==expected[rel],'Unexpected source state (possibly a temporary probe)';nl=b'\r\n' if b'\r\n' in old else b'\n'
            if rel==COMPAT:
                anchor=b'function op22_has_callback(key)';assert old.count(anchor)==1;new=old.replace(anchor,HELPER.encode('ascii').replace(b'\n',nl)+anchor,1)
            else:
                new=old
                for old_text,new_text in [('self.object:set_callback(callback.on_zoom_in, self.on_zoom_in, self)\n\tself.object:set_callback(callback.on_zoom_out, self.on_zoom_out, self)','op22_compat.bind_zoom_events(self)'),('self.object:set_callback(callback.on_zoom_in, nil)\n\tself.object:set_callback(callback.on_zoom_out, nil)','op22_compat.unbind_zoom_events(self)')]:
                    pattern=old_text.encode('ascii').replace(b'\n',nl);assert new.count(pattern)==1;new=new.replace(pattern,new_text.encode('ascii'),1)
            entries.append({'file':rel,'before_sha256':sha(old),'after_sha256':sha(new)});items.append((rel,old,new));diff+=list(difflib.diff_bytes(difflib.unified_diff,old.splitlines(keepends=True),new.splitlines(keepends=True),fromfile=('a/'+rel).encode(),tofile=('b/'+rel).encode()))
        for rel,old,new in items:atomic(LOCAL/'before'/rel,old);atomic(LOCAL/'after'/rel,new)
        content=b''.join(diff);PATCH.write_bytes(content);MANIFEST.write_text(json.dumps({'files':entries,'patch_sha256':sha(content),'evidence':'IX-Ray script_game_object_script.cpp:105-106 exports weapon_zoom_in/out; WeaponMagazined.cpp:3591,3624 sends (owner, weapon); OP bind_actor.script expects only active_item. Preserve native OP callbacks if present; unregister exactly selected IDs.'},indent=2)+'\n',encoding='utf-8',newline='\n');print('Prepared two-file zoom bridge; dev not changed');return
    m=json.loads(MANIFEST.read_text(encoding='utf-8'));assert sha(PATCH.read_bytes())==m['patch_sha256'];plan=[]
    for row in m['files']:
        rel=row['file'];old=(LOCAL/'before'/rel).read_bytes();new=(LOCAL/'after'/rel).read_bytes();assert sha(old)==row['before_sha256'] and sha(new)==row['after_sha256'];p=resolve(dev,rel);cur=p.read_bytes();assert cur in (old,new),'Unknown file state';target=new if a.apply else old if a.restore else cur;plan.append((p,cur,target,rel))
    changed=[]
    try:
        for p,cur,target,rel in plan:
            if cur!=target:
                assert p.read_bytes()==cur;atomic(p,target);changed.append((p,cur));assert p.read_bytes()==target
    except BaseException:
        for p,cur in reversed(changed):atomic(p,cur)
        raise
    print(json.dumps({'operation':'apply' if a.apply else 'restore' if a.restore else 'verify','changed':len(changed),'files':[{'file':rel,'sha256':sha(new)} for p,old,new,rel in plan]},indent=2))
if __name__=='__main__':main()
