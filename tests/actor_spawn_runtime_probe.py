#!/usr/bin/env python3
"""Temporary actor net_spawn/update marker; restore the dev binder exactly."""
from pathlib import Path
import argparse,hashlib,json,os,tempfile
ROOT=Path(__file__).resolve().parents[1];BACKUP=ROOT/'.local/actor-spawn-probe';REL=Path('gamedata/scripts/binders/bind_actor.script')
def sha(b):return hashlib.sha256(b).hexdigest()
def atomic(path,data):
    with tempfile.NamedTemporaryFile(dir=path.parent,prefix='op22-actor-probe-',suffix='.tmp',delete=False) as f:tmp=Path(f.name);f.write(data)
    try:os.replace(tmp,path)
    finally:
        if tmp.exists():tmp.unlink()
def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--game-root',required=True,type=Path);g=ap.add_mutually_exclusive_group(required=True);g.add_argument('--apply',action='store_true');g.add_argument('--restore',action='store_true');a=ap.parse_args();dev=a.game_root.resolve(strict=True)
    if not dev.name.casefold().endswith(' dev') or not (dev/'bin_ixray_time').is_dir():raise ValueError('dev only')
    p=(dev/REL).resolve(strict=True);assert p.is_relative_to(dev/'gamedata');cur=p.read_bytes();old=BACKUP/'bind_actor.script';meta=BACKUP/'hashes.json'
    if a.restore:
        m=json.loads(meta.read_text(encoding='utf-8'));b=old.read_bytes();assert sha(b)==m['before_sha256'] and sha(cur)==m['probe_sha256'];atomic(p,b);assert p.read_bytes()==b;print('Actor probe restored; original SHA256 verified');return
    if (dev/'_appdata_ixray_/op22_actor_lifecycle_probe.log').exists():raise FileExistsError('Existing probe output; do not overwrite')
    nl=b'\r\n' if b'\r\n' in cur else b'\n';a=b'function actor_binder:net_spawn(data)'+nl;reg=b'\tdb.add_actor(self.object)'+nl;update=b'function actor_binder:update(delta)'+nl+b'\tobject_binder.update(self, delta)'+nl
    assert cur.count(a)==cur.count(reg)==cur.count(update)==1
    helper=nl.join([b'local __op22_actor_probe_update = false',b'local function __op22_actor_probe(message)',b'\tlocal f = assert(io.open("_appdata_ixray_/op22_actor_lifecycle_probe.log", "a"))',b'\tf:write(message .. "\\n")',b'\tf:close()',b'end',b''])+nl
    new=cur.replace(a,helper+a+b'\t__op22_actor_probe("net_spawn entered")'+nl,1).replace(reg,reg+b'\t__op22_actor_probe("db.actor registered id=" .. tostring(self.object:id()))'+nl,1).replace(update,update+b'\tif not __op22_actor_probe_update then __op22_actor_probe_update = true; __op22_actor_probe("actor first update") end'+nl,1)
    BACKUP.mkdir(parents=True,exist_ok=True)
    if old.exists() and old.read_bytes()!=cur:raise ValueError('Existing original backup differs')
    old.write_bytes(cur);meta.write_text(json.dumps({'file':REL.as_posix(),'before_sha256':sha(cur),'probe_sha256':sha(new)},indent=2)+'\n',encoding='utf-8');atomic(p,new);print('Actor probe installed temporarily')
if __name__=='__main__':main()
