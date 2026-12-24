#!/usr/bin/env python3
"""Apply a single SHA-guarded native delta to the pinned local IX-Ray source, never the original game."""
from pathlib import Path
import argparse, json, re, subprocess
from deploy_patchset import atomic_write, sha
from verify_native_patch_chain import ROOT, SRC, BASE, apply_delta

def require(ok, msg):
    if not ok: raise ValueError(msg)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--patch', required=True, type=Path)
    p.add_argument('--manifest', required=True, type=Path)
    action=p.add_mutually_exclusive_group(required=True)
    action.add_argument('--verify', action='store_true'); action.add_argument('--apply', action='store_true'); action.add_argument('--revert', action='store_true')
    a=p.parse_args(); source=SRC.resolve(strict=True)
    require(source.is_relative_to((ROOT/'.local').resolve()), 'unexpected source root')
    require(subprocess.check_output(['git','-C',str(source),'rev-parse','HEAD']).decode().strip()==BASE,'wrong source revision')
    m=json.loads(a.manifest.read_text(encoding='utf-8-sig')); raw=a.patch.read_bytes(); require(sha(raw)==m['patch_sha256'] and m['source_commit']==BASE,'patch/base manifest mismatch')
    sections={}
    for sec in re.split(rb'(?m)^--- a/',raw)[1:]:
        name=sec.splitlines()[0].decode(); require(name not in sections,'duplicate patch section')
        sections[name]=re.split(rb'(?m)^diff --git ',sec,1)[0]
    require(set(sections)=={x['file'] for x in m['files']} and len(m['files'])==len(sections),'manifest/diff mismatch')
    backup=ROOT/'.local/native-exact-backup'/m['patch_sha256']; plan=[]
    for rec in m['files']:
        rel=Path(rec['file']); require(not rel.is_absolute() and '..' not in rel.parts and rel.parts[0]=='src','unsafe relative path')
        t=(source/rel).resolve(strict=True); require(t.is_relative_to(source/'src'),'escaped source')
        b=backup/rel; old=t.read_bytes(); actual=sha(old); h0=rec['before_sha256']; h1=rec['after_sha256']; require(actual in (h0,h1),'foreign source change: '+str(rel))
        orig=old if actual==h0 else b.read_bytes(); require(sha(orig)==h0,'backup SHA mismatch')
        new=apply_delta(orig,sections[rec['file']]); require(sha(new)==h1,'exact delta replay mismatch: '+str(rel))
        if b.exists(): require(b.read_bytes()==orig,'backup conflict')
        plan.append((t,b,old,orig,new))
    if a.apply:
        for t,b,old,orig,new in plan:
            if not b.exists(): b.parent.mkdir(parents=True,exist_ok=True); atomic_write(b,orig); require(b.read_bytes()==orig,'backup failed')
    written=[]
    try:
        if a.apply or a.revert:
            for t,b,old,orig,new in plan:
                want=new if a.apply else orig
                if want==old: continue
                require(t.read_bytes()==old,'concurrent source edit'); atomic_write(t,want); written.append((t,old,want)); require(t.read_bytes()==want,'write verification failed')
    except BaseException:
        for t,old,want in reversed(written):
            if t.read_bytes()==want: atomic_write(t,old)
        raise
    print(json.dumps({'operation':'apply' if a.apply else 'revert' if a.revert else 'verify','patch_sha256':m['patch_sha256'],'files':[{'file':str(t.relative_to(source)).replace(chr(92),'/'),'sha256':sha(t.read_bytes())} for t,b,old,orig,new in plan]},indent=2))
if __name__=='__main__': main()
