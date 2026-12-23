#!/usr/bin/env python3
"""Temporary readback probe for first real anomaly sphere, no extra shapes created."""
from pathlib import Path
import argparse,hashlib,json,os,tempfile
ROOT=Path(__file__).resolve().parents[1];BACKUP=ROOT/'.local/add-shape-probe'
def sha(b):return hashlib.sha256(b).hexdigest()
def atomic(path,data):
    with tempfile.NamedTemporaryFile(dir=path.parent,prefix='op22-shape-probe-',suffix='.tmp',delete=False) as f:tmp=Path(f.name);f.write(data)
    try:os.replace(tmp,path)
    finally:
        if tmp.exists():tmp.unlink()
def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--game-root',required=True,type=Path);g=ap.add_mutually_exclusive_group(required=True);g.add_argument('--apply',action='store_true');g.add_argument('--restore',action='store_true');a=ap.parse_args();dev=a.game_root.resolve(strict=True)
    if not dev.name.casefold().endswith(' dev') or not (dev/'bin_ixray_shape').is_dir():raise ValueError('dev only')
    candidates=list((dev/'gamedata/scripts').rglob('amk_anoms.script'));assert len(candidates)==1;p=candidates[0].resolve(strict=True);assert p.is_relative_to(dev/'gamedata');cur=p.read_bytes();old=BACKUP/'amk_anoms.script';meta=BACKUP/'hashes.json'
    if a.restore:
        m=json.loads(meta.read_text(encoding='utf-8'));b=old.read_bytes();assert sha(b)==m['before_sha256'] and sha(cur)==m['probe_sha256'];atomic(p,b);assert p.read_bytes()==b;print('Shape probe restored; original SHA256 verified');return
    if (dev/'_appdata_ixray_/op22_add_shape_probe.log').exists():raise FileExistsError('Existing probe output')
    nl=b'\r\n' if b'\r\n' in cur else b'\n';func=b'function spawn_anomaly(section, pos, gv, lv, radius, status)'+nl;anchor=b'\tsobj:add_shape(radius)'+nl;assert cur.count(func)==1
    start=cur.index(func);part=cur[start:];assert anchor in part
    before=nl.join([b'\tlocal _op22_shape_before_ok, _op22_shape_before',b'\tif not __op22_shape_probe_done then',b'\t\t_op22_shape_before_ok, _op22_shape_before = pcall(function() return netpacket:get(sobj).shapes:count() end)',b'\tend'])+nl
    after=nl.join([b'\tif not __op22_shape_probe_done then',b'\t\t__op22_shape_probe_done = true',b'\t\tlocal ok, result = pcall(function()',b'\t\t\tassert(_op22_shape_before_ok, "read before: "..tostring(_op22_shape_before))',b'\t\t\tlocal shapes = netpacket:get(sobj).shapes',b'\t\t\tassert(shapes:count() == _op22_shape_before + 1, "shape count mismatch")',b'\t\t\tlocal last = shapes:get(shapes:count())',b'\t\t\tassert(last.type == 0 and math.abs(last.radius-radius) < 0.001, "sphere type/radius mismatch")',b'\t\t\tassert(last.offset.x == 0 and last.offset.y == 0 and last.offset.z == 0, "sphere center mismatch")',b'\t\t\treturn "PASS state packet shapes before="..tostring(_op22_shape_before).." after="..tostring(shapes:count()).." radius="..tostring(last.radius).." center=0,0,0 type=0"',b'\t\tend)',b'\t\tlocal f = assert(io.open("_appdata_ixray_/op22_add_shape_probe.log", "w"))',b'\t\tf:write((ok and result or "READBACK_UNAVAILABLE "..tostring(result)).."\\n")',b'\t\tf:close()',b'\tend'])+nl
    new=cur[:start]+b'local __op22_shape_probe_done = false'+nl+part.replace(anchor,before+anchor+after,1)
    BACKUP.mkdir(parents=True,exist_ok=True)
    if old.exists() and old.read_bytes()!=cur:raise ValueError('Original backup differs')
    old.write_bytes(cur);meta.write_text(json.dumps({'file':p.relative_to(dev).as_posix(),'before_sha256':sha(cur),'probe_sha256':sha(new)},indent=2)+'\n',encoding='utf-8');atomic(p,new);print('Shape probe installed temporarily')
if __name__=='__main__':main()
