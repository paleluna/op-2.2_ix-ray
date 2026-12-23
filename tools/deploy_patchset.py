#!/usr/bin/env python3
"""Hash-guarded deployment or rollback of the prepared patch to a dev game only."""
from pathlib import Path
import argparse, hashlib, json, os, tempfile, time
ROOT = Path(__file__).resolve().parents[1]
LOCAL = ROOT / '.local'

def sha(data):
    return hashlib.sha256(data).hexdigest()

def verify(path, expected):
    data = path.read_bytes()
    if sha(data) != expected:
        raise ValueError(f'Unexpected SHA256: {path}')
    return data

def atomic_write(path, data):
    with tempfile.NamedTemporaryFile(dir=path.parent, prefix='op22-patch-', suffix='.tmp', delete=False) as f:
        tmp = Path(f.name)
        f.write(data)
    try:
        os.replace(tmp, path)
    finally:
        if tmp.exists():
            tmp.unlink()

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--game-root', required=True, type=Path)
    group = ap.add_mutually_exclusive_group()
    group.add_argument('--apply', action='store_true')
    group.add_argument('--revert', action='store_true')
    a = ap.parse_args()
    game = a.game_root.resolve(strict=True)
    if not game.name.casefold().endswith(' dev') or not (game/'bin_ixray').is_dir() or not (game/'gamedata').is_dir():
        raise ValueError('Only a distinct dev game folder with bin_ixray and gamedata is supported')
    patch = json.loads((ROOT/'patches/PATCHSET.json').read_text(encoding='utf-8'))
    verify(ROOT/'patches/op22-lua-dltx.patch', patch['patch_sha256'])
    backup = LOCAL/'patch-backup'/patch['patch_sha256']
    overlay = LOCAL/'overlay'
    plan=[]
    for entry in patch['files']:
        rel=Path(entry['file'])
        target=(game/rel).resolve(strict=True)
        if not target.is_relative_to(game/'gamedata') or rel.is_absolute() or '..' in rel.parts:
            raise ValueError(f'Unsafe game path: {rel}')
        before, after = entry['before_sha256'], entry['after_sha256']
        old = target.read_bytes()
        state = sha(old)
        if state not in (before,after):
            raise ValueError(f'Unrecognized current contents, no changes made: {rel}')
        bak=(backup/rel)
        if a.apply:
            new=verify(overlay/rel, after)
            if bak.is_file(): verify(bak,before)
            elif state==before: pass
            else: raise ValueError(f'Original backup missing: {rel}')
        elif a.revert:
            new=verify(bak,before) if state==after else old
        else:
            new=old
        plan.append((entry,target,bak,old,new,'before' if state==before else 'after'))
    if a.apply:
        for entry,target,bak,old,new,state in plan:
            if state=='before' and not bak.exists():
                bak.parent.mkdir(parents=True, exist_ok=True)
                atomic_write(bak,old)
                verify(bak,entry['before_sha256'])
    written=[]
    try:
        for entry,target,bak,old,new,state in plan:
            if old!=new:
                if target.read_bytes()!=old: raise ValueError(f'File changed concurrently: {target.name}')
                atomic_write(target,new); written.append((target,old))
                verify(target,sha(new))
    except BaseException:
        for target,old in reversed(written): atomic_write(target,old)
        raise
    report={'timestamp_utc':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'operation':'apply' if a.apply else 'revert' if a.revert else 'verify', 'patch_sha256':patch['patch_sha256'], 'files':[{'file':e['file'],'was':state,'now':'after' if sha(new)==e['after_sha256'] else 'before','sha256':sha(new)} for e,t,b,o,new,state in plan], 'changed':len(written), 'backup':str(backup.relative_to(ROOT)).replace('\\','/'), 'scope':'dev game only; no binary replacement, no game launch'}
    if a.apply or a.revert:
        dest=LOCAL/'reports'/'patch-deployment.json'; dest.parent.mkdir(parents=True,exist_ok=True); atomic_write(dest,(json.dumps(report,indent=2)+'\n').encode())
    print(json.dumps(report,indent=2))

if __name__=='__main__': main()
