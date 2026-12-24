#!/usr/bin/env python3
"""Exact temporary DEV intro candidate deployment; source patch only, no original resource bulk."""
from pathlib import Path
import argparse,hashlib,json,os,re,subprocess,tempfile
def req(v,m):
    if not v:raise ValueError(m)
def sha(b):return hashlib.sha256(b).hexdigest()
here=Path(__file__).resolve().parent
def no_engine():
    s=subprocess.check_output(['tasklist','/FO','CSV','/NH'],encoding='utf-8',errors='replace')
    req(not re.search(r'"(?:xrengine|xr_3da)\.exe"',s,re.I),'game engine running')
def target(dev):
    req(dev.is_dir() and dev.name.casefold().endswith(' dev'),'DEV root only')
    p=(dev/'gamedata/scripts/intro_dream.script').resolve(strict=True)
    req(p.is_relative_to(dev) and p.is_file(),'unsafe target');return p
def reconstruct(before,m):
    patch=(here/'intro-dream-loading-defer.patch').read_bytes();req(sha(patch)==m['patch_sha256'],'patch SHA mismatch')
    req(sha(before)==m['before_sha256'],'source SHA mismatch')
    nl=b'\r\n' if b'\r\n' in before else b'\n';base=before.replace(b'\r\n',b'\n').splitlines(keepends=True)
    lines=patch.splitlines(keepends=True);req(lines[0]==b'--- a/gamedata/scripts/intro_dream.script\n' and lines[1]==b'+++ b/gamedata/scripts/intro_dream.script\n','wrong patch target')
    out=[];idx=0;i=2
    while i<len(lines):
        h=re.fullmatch(rb'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@.*\n',lines[i]);req(h,'invalid hunk')
        start=int(h[1])-1;req(start>=idx,'hunk overlap');out+=base[idx:start];idx=start;i+=1
        removed=added=0
        while i<len(lines) and not lines[i].startswith(b'@@ '):
            l=lines[i];req(l[:1] in (b' ',b'+',b'-'),'bad line')
            if l[:1] in (b' ',b'-'):
                req(idx<len(base) and base[idx]==l[1:],'exact context mismatch');idx+=1;removed+=1
            if l[:1] in (b' ',b'+'):out.append(l[1:]);added+=1
            i+=1
        req(removed==int(h[2] or 1) and added==int(h[4] or 1),'hunk count')
    out+=base[idx:];after=b''.join(out).replace(b'\n',nl)
    req(sha(after)==m['after_sha256'],'reconstructed patch hash mismatch')
    return after
def cas(p,data,expected):
    req(sha(p.read_bytes())==expected,'CAS precheck')
    with tempfile.NamedTemporaryFile(dir=p.parent,prefix='op22-intro-',suffix='.tmp',delete=False) as f:
        q=Path(f.name);f.write(data);f.flush();os.fsync(f.fileno())
    try:
        req(sha(p.read_bytes())==expected,'CAS final check');os.replace(q,p)
    finally:
        if q.exists():q.unlink()
    req(sha(p.read_bytes())==sha(data),'CAS result hash')
def main():
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('--game-root',required=True,type=Path);a.add_argument('--state-dir',required=True,type=Path)
    g=a.add_mutually_exclusive_group(required=True);g.add_argument('--plan',action='store_true');g.add_argument('--apply',action='store_true');g.add_argument('--restore',action='store_true')
    x=a.parse_args();dev=x.game_root.resolve(strict=True);state=x.state_dir.resolve();req(not state.is_relative_to(dev) and not dev.is_relative_to(state),'separate state required')
    p=target(dev);m=json.loads((here/'INTRO_DEFER_MANIFEST.json').read_text(encoding='utf-8'))
    req(m['path']=='gamedata/scripts/intro_dream.script','wrong manifest path')
    if x.restore:
        no_engine();s=json.loads((state/'state.json').read_text(encoding='utf-8'));b=(state/'intro.before').read_bytes()
        req(s['path']==str(p) and s['before']==m['before_sha256'] and s['after']==m['after_sha256'] and sha(b)==s['before'],'restore backup conflict')
        current=sha(p.read_bytes());req(current in (s['before'],s['after']),'live script changed; refuse restore')
        if current==s['after']:cas(p,b,current)
        print('INTRO_RESTORED',sha(p.read_bytes()));return
    b=p.read_bytes();after=reconstruct(b,m);req(not state.exists(),'state exists')
    print(json.dumps({'target':str(p),'before':sha(b),'after':sha(after),'patch':m['patch_sha256'],'plan_only':x.plan},indent=2))
    if x.plan:return
    no_engine();state.mkdir(parents=True,exist_ok=False);(state/'intro.before').write_bytes(b);(state/'state.json').write_text(json.dumps({'path':str(p),'before':sha(b),'after':sha(after)},indent=2),encoding='utf-8')
    cas(p,after,sha(b))
    print('INTRO_TEMPORARY_APPLIED',sha(p.read_bytes()))
if __name__=='__main__':main()

