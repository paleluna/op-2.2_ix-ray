#!/usr/bin/env python3
"""Read-only exact candidate delta replay. No apply/rollback, no game run, no writes."""
from pathlib import Path, PurePosixPath
import argparse, hashlib, json, os, re

HERE=Path(__file__).resolve().parent
PIN='ebfe2458295a73b4e3e1c011576a5f621f629ce4'
H=lambda b:hashlib.sha256(b).hexdigest()
def need(ok,msg):
    if not ok: raise ValueError(msg)
def relative(name):
    need(type(name) is str and '\\' not in name and ':' not in name and not name.startswith('/'),'invalid relative path')
    p=PurePosixPath(name)
    need(name==p.as_posix() and p.parts and all(x not in ('','.','..') for x in p.parts),'unsafe relative path')
    return p
def child(root,name,absent=False):
    p=relative(name); root=root.resolve(strict=True); x=root
    for part in p.parts:
        x=x/part
        need(not x.is_symlink(),'symlink forbidden: '+name)
    resolved=x.resolve(strict=not absent)
    need(resolved.is_relative_to(root),'path escapes declared root: '+name)
    return x
def load(p,expected=None):
    b=p.read_bytes();need(expected is None or H(b)==expected,'manifest SHA mismatch: '+p.name)
    return json.loads(b)
def patch_sections(raw):
    normalized=re.sub(rb'(?m)^--- /dev/null\n\+\+\+ b/([^\r\n]+)\n',lambda m:b'--- a/'+m[1]+b'\n+++ b/'+m[1]+b'\n',raw)
    d={}
    for sec in re.split(rb'(?m)^--- a/',normalized)[1:]:
        name=sec.splitlines()[0].decode('utf-8');relative(name);need(name not in d,'duplicate patch target')
        d[name]=re.split(rb'(?m)^diff --git ',sec,1)[0]
    return d
def apply_delta(before,section):
    lines=before.splitlines(keepends=True);out=[];pos=0
    hunks=re.split(rb'(?m)^@@ ',section)[1:];need(hunks,'no patch hunks')
    for h in hunks:
        hh,body=h.split(b'\n',1);m=re.match(rb'-(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@',hh);need(m is not None,'malformed hunk')
        oldn,newn=int(m[2] or 1),int(m[4] or 1);start=int(m[1])-(1 if oldn else 0);need(pos<=start<=len(lines),'invalid hunk offset')
        out.extend(lines[pos:start]);pos=start;ops=[]
        for l in body.splitlines(keepends=True):
            if l.startswith(b'\\ No newline at end of file'):
                need(bool(ops),'newline marker has no data');code,data=ops[-1];ops[-1]=(code,data.rstrip(b'\n').rstrip(b'\r'));continue
            need(l[:1] in (b' ',b'+',b'-'),'unknown patch operation');ops.append((l[:1],l[1:]))
        need(sum(c!=b'+' for c,_ in ops)==oldn and sum(c!=b'-' for c,_ in ops)==newn,'hunk count mismatch')
        for c,d in ops:
            if c!=b'+':need(pos<len(lines) and lines[pos]==d,'patch preimage/context mismatch');pos+=1
            if c!=b'-':out.append(d)
    return b''.join(out+lines[pos:])
def verify(groups,root,kind):
    root=root.resolve(strict=True);need(root.is_dir(),'root must be a directory');state={};count=0
    for package,group in groups:
        m=load(child(package,group['manifest']),group['manifest_sha256']);raw=child(package,group['patch']).read_bytes()
        need(m['group']==group['group'] and H(raw)==m['patch_sha256']==group['patch_sha256'],'patch group or SHA mismatch')
        if kind=='native':need(m['source_commit']==PIN,'wrong pinned source revision')
        sections=patch_sections(raw);need(set(sections)=={r['file'] for r in m['files']} and len(m['files'])==group['targets'],'patch manifest target mismatch')
        for r in m['files']:
            name=r['file'];relative(name);create=r['before_sha256'] is None
            need(kind!='native' or (name.startswith(('src/xrGame/','src/xrUI/')) and not create),'unsupported native target')
            if name not in state:
                p=child(root,name,absent=create)
                if create:need(not os.path.lexists(p),'create-only target already exists: '+name);before=b''
                else:need(p.is_file(),'missing exact preimage: '+name);before=p.read_bytes()
            else:need(not create,'create-only target overlaps previous edge');before=state[name]
            need(create or (H(before),len(before))==(r['before_sha256'],r['before_bytes']),'foreign preimage: '+name)
            after=apply_delta(before,sections[name]);need((H(after),len(after))==(r['after_sha256'],r['after_bytes']),'exact replay mismatch: '+name)
            state[name]=after;count+=1
    return {'scope':kind,'groups':len(groups),'sequential_edges':count,'unique_targets':len(state),'all_exact':True,'writes':False}
def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--native-root',type=Path);ap.add_argument('--config-root',type=Path);ap.add_argument('--include-a06',action='store_true');a=ap.parse_args()
    need(a.native_root or a.config_root,'explicit root required');need(not a.include_a06 or a.native_root,'A06 needs native root');m=load(HERE/'MANIFEST.json');need(m['source_commit']==PIN,'wrong base manifest')
    out=[]
    if a.native_root:
        groups=[(HERE,g) for g in m['native_groups']]
        if a.include_a06:
            q=HERE.parent/'wave30-a06-cover-alpha-source-only';n=load(q/'MANIFEST.json');need(n['source_commit']==PIN and n['online_duplicate_rejected'] is True,'wrong A06 manifest');groups.extend((q,g) for g in n['new_native_groups'])
        out.append(verify(groups,a.native_root,'native'))
    if a.config_root:out.append(verify([(HERE,g) for g in m['config_groups']],a.config_root,'config'))
    print(json.dumps({'status':'PASS_EXACT_SOURCE_CANDIDATE_REPLAY_ONLY','results':out,'runtime_qualified':False,'release_ready':False},indent=2))
if __name__=='__main__':main()
