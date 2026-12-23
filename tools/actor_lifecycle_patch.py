#!/usr/bin/env python3
"""Hash-guarded startup lifecycle gates for observed actor-dependent callbacks."""
from pathlib import Path
import argparse,difflib,hashlib,json,os,tempfile
ROOT=Path(__file__).resolve().parents[1]
LOCAL=ROOT/'.local/actor-lifecycle';MANIFEST=ROOT/'patches/ACTOR_LIFECYCLE.json';PATCH=ROOT/'patches/op22-actor-lifecycle.patch'
FILES={
'gamedata/scripts/cse/se_respawn.script':('if db.actor:position():distance_to (self.position) >= self.respawn_radius then','if not db.actor then return end\n\tif db.actor:position():distance_to (self.position) >= self.respawn_radius then'),
'gamedata/scripts/binders/bind_lc.script':('if self.object:position():distance_to(db.actor:position()) < 5 then','if not db.actor then return end\n\tif self.object:position():distance_to(db.actor:position()) < 5 then'),
'gamedata/scripts/xr_logic.script':('if name == "on_info" then','if not db.actor and name and string.find(name, "^on_actor_") then\n      -- Actor-dependent conditions cannot be evaluated before actor net_spawn.\n      switched = false\n    elseif name == "on_info" then')}

def sha(b):return hashlib.sha256(b).hexdigest()
def atomic(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent,prefix='op22-actor-',suffix='.tmp',delete=False) as f:tmp=Path(f.name);f.write(data)
    try:os.replace(tmp,path)
    finally:
        if tmp.exists():tmp.unlink()

def resolve(dev,rel):
    p=(dev/rel).resolve(strict=True)
    if not p.is_relative_to(dev/'gamedata'):raise ValueError('Unsafe path')
    return p

def main():
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('--game-root',required=True,type=Path);g=a.add_mutually_exclusive_group(required=True);g.add_argument('--prepare',action='store_true');g.add_argument('--apply',action='store_true');g.add_argument('--restore',action='store_true');g.add_argument('--verify',action='store_true');q=a.parse_args()
    dev=q.game_root.resolve(strict=True)
    if not dev.name.casefold().endswith(' dev') or not (dev/'bin_ixray_time').is_dir():raise ValueError('Distinct dev game only')
    if q.prepare:
        entries=[];diff=[];items=[]
        for rel,(before,after) in FILES.items():
            p=resolve(dev,rel);old=p.read_bytes();nl=b'\r\n' if b'\r\n' in old else b'\n';a=before.encode('ascii');b=after.encode('ascii').replace(b'\n',nl)
            if old.count(a)!=1:raise ValueError('Unexpected anchor: '+rel)
            new=old.replace(a,b,1);entries.append({'file':rel,'before_sha256':sha(old),'after_sha256':sha(new)});items.append((rel,old,new));diff+=list(difflib.diff_bytes(difflib.unified_diff,old.splitlines(keepends=True),new.splitlines(keepends=True),fromfile=('a/'+rel).encode(),tofile=('b/'+rel).encode()))
        for rel,old,new in items:
            atomic(LOCAL/'before'/rel,old);atomic(LOCAL/'after'/rel,new)
        content=b''.join(diff);PATCH.write_bytes(content);MANIFEST.write_text(json.dumps({'files':entries,'patch_sha256':sha(content),'scope':'defer only observed actor-dependent conditions until actor exists; no fake coordinates, no suppression of unrelated conditions'},indent=2)+'\n',encoding='utf-8',newline='\n');print('Prepared three actor lifecycle gates; game unchanged');return
    m=json.loads(MANIFEST.read_text(encoding='utf-8'));assert sha(PATCH.read_bytes())==m['patch_sha256'];plan=[]
    for e in m['files']:
        rel=e['file'];p=resolve(dev,rel);old=(LOCAL/'before'/rel).read_bytes();new=(LOCAL/'after'/rel).read_bytes();assert sha(old)==e['before_sha256'] and sha(new)==e['after_sha256'];cur=p.read_bytes()
        if cur not in (old,new):raise ValueError('Unexpected file contents: '+rel)
        target=new if q.apply else old if q.restore else cur;plan.append((p,cur,target,rel,sha(cur)))
    changed=[]
    try:
        for p,cur,target,rel,_ in plan:
            if cur!=target:
                if p.read_bytes()!=cur:raise ValueError('Concurrent edit')
                atomic(p,target);changed.append((p,cur));assert p.read_bytes()==target
    except BaseException:
        for p,cur in reversed(changed):atomic(p,cur)
        raise
    print(json.dumps({'operation':'apply' if q.apply else 'restore' if q.restore else 'verify','changed':len(changed),'files':[{'file':rel,'sha256':sha(target)} for p,cur,target,rel,_ in plan]},indent=2))
if __name__=='__main__':main()
