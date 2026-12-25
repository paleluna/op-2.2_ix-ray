#!/usr/bin/env python3
"""Read-only exact replay; optional --extract emits production helper to explicit new local file."""
from pathlib import Path
import argparse,hashlib,json,sys
D=Path(__file__).resolve().parent; R=D.parent.parent
sys.path.insert(0,str(R/'tools')); from verify_native_patch_chain import apply_delta
h=lambda b:hashlib.sha256(b).hexdigest()
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--extract',type=Path);args=p.parse_args()
m=json.loads((D/'NATIVE_LEGACY_SAFE_PROGRESS_D3DX.json').read_text())
row=m['files'][0];src=R/'.local/ixray-source'/row['file'];old=src.read_bytes()
patch=(D/'op22-native-legacy-safe-progress-d3dx.patch').read_bytes()
assert h(patch)==m['patch_sha256']
if h(old)==row['before_sha256']:
    post=apply_delta(old,patch);assert h(post)==row['after_sha256']
else:
    assert h(old)==row['after_sha256'],'unrecognized source'
    post=old
start=b'// BEGIN OP22 safe_progress D3DX exact legacy helper'
end=b'// END OP22 safe_progress D3DX exact legacy helper'
assert post.count(start)==post.count(end)==1
helper=start+post.split(start,1)[1].split(end,1)[0]+end+b'\n'
assert b'LOAD_LIBRARY_SEARCH_SYSTEM32' in helper
assert b'legacy_safe_progress_d3dx' in post
if args.extract:
    target=args.extract.resolve()
    assert target.is_relative_to((R/'.local').resolve()),'only local probe workspace'
    with target.open('xb') as f:f.write(helper)
print('PASS exact scope and patch postimage; helper SHA',h(helper))
