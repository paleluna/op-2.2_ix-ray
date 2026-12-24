#!/usr/bin/env python3
"""Rebase item-use-only -> script-grid V3 after pinned radiation -> condition -> species.
Read-only original checkout; exact manifests checked; only stage output files written.
"""
from pathlib import Path
import argparse,difflib,hashlib,json,re,sys,subprocess
from stage_item_use_only import FILES as USE_FILES,edits as use_edits
from stage_script_grid_core import FILES as GRID_FILES,edits as grid_edits

def sha(b):return hashlib.sha256(b).hexdigest()
def req(v,m):
    if not v:raise ValueError(m)
def sections(diff):
    return {s.splitlines()[0].decode():re.split(rb'(?m)^diff --git ',s,1)[0] for s in re.split(rb'(?m)^--- a/',diff)[1:]}
def read_step(root,m,p):
    man=json.loads((root/m).read_text(encoding='utf-8-sig'));patch=(root/p).read_bytes();req(sha(patch)==man['patch_sha256'],f'patch SHA mismatch {root/p}');return man,patch

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--repo',required=True,type=Path);ap.add_argument('--output',required=True,type=Path);ap.add_argument('--core',required=True,type=Path);a=ap.parse_args()
    r=a.repo.resolve(strict=True);src=r/'.local/ixray-source';pending=r/'pending-candidates';req(not a.output.exists(),'fresh stage only');sys.path.insert(0,str(r/'tools'));from verify_native_patch_chain import apply_delta
    steps=[read_step(pending/'inventory-radiation-wave12','NATIVE_INVENTORY_RADIATION.json','op22-native-inventory-radiation.patch'),read_step(pending/'item-condition-sync/after-radiation-v137','NATIVE_ITEM_CONDITION_SYNC.json','op22-native-item-condition-sync.patch'),read_step(pending/'monster-species','NATIVE_MONSTER_SPECIES_AFTER_RADIATION.json','op22-native-monster-species.patch')]
    use_original,_=read_step(pending/'native-item-use-only','NATIVE_ITEM_USE_ONLY.json','op22-native-item-use-only.patch')
    grid_original,_=read_step(pending/'script-grid-core-v4','NATIVE_SCRIPT_GRID_CORE.json','op22-native-script-grid-core.patch')
    guard_man,guard_patch=read_step(pending/'wave13-ui-chain/script-grid-tombstone-guard','NATIVE_SCRIPT_GRID_TOMBSTONE_GUARD.json','op22-native-script-grid-tombstone-guard.patch')
    all_files=set(USE_FILES)|set(GRID_FILES)|{rec['file'] for m,p in steps for rec in m['files']}|{rec['file'] for rec in guard_man['files']};state={rel:(src/rel).read_bytes() for rel in all_files};before={rel:sha(b) for rel,b in state.items()};changes=[]
    for m,p in steps:
        ss=sections(p);req(set(ss)=={x['file'] for x in m['files']},'prior manifest section set mismatch')
        for rec in m['files']:
            rel=rec['file'];raw=state[rel];req(sha(raw)==rec['before_sha256'],f'prior ordering mismatch {rel} expected {rec["before_sha256"]} got {sha(raw)}')
            b=apply_delta(raw,ss[rel]);req(sha(b)==rec['after_sha256'],'prior exact after mismatch '+rel);state[rel]=b
            changes.append(dict(rec,patch_sha256=m['patch_sha256']))
    prior_shas=[x[0]['patch_sha256'] for x in steps];source_commit=subprocess.check_output(['git','-C',str(src),'rev-parse','HEAD']).decode().strip()
    def stage(name,prefix,manifest_name,original,files,transform):
        pins={x['file']:x for x in original['files']};old={x:state[x] for x in files};new=transform(old);req(set(old)==set(new)==set(pins),'edit file set mismatch');dest=a.output/name;dest.mkdir(parents=True)
        delta=b'';recs=[];changed=[]
        for rel,b in new.items():
            pre=sha(old[rel]);post=sha(b);pin=pins[rel]
            if pre==pin['before_sha256']:req(post==pin['after_sha256'],'unexpected unaffected postimage '+rel)
            else:changed.append(rel)
            d=b''.join(difflib.diff_bytes(difflib.unified_diff,old[rel].splitlines(True),b.splitlines(True),fromfile=('a/'+rel).encode(),tofile=('b/'+rel).encode()));req(d and apply_delta(old[rel],d)==b,'exact rebased replay '+rel);delta+=d;recs.append({'file':rel,'before_sha256':pre,'after_sha256':post});state[rel]=b
            q=dest/'candidate'/rel;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(b)
        # Identical local hunk bytes are legitimate when earlier changes are outside their contexts; only manifest pins change. Reject duplicate within actual integration order below.
        patch=dest/prefix;patch.write_bytes(delta);manifest=dict(original,source_commit=source_commit,patch_sha256=sha(delta),files=recs,requires_previous_patch_sha256=prior_shas.copy(),rebased_from_patch_sha256=original['patch_sha256'],rebased_preimages=changed,validation='Exact ordered prior manifests and patch hashes, scratch replay of every hunk, untouched per-file before/after pins retained, exact no live writes. Native build and runtime pending.')
        (dest/manifest_name).write_text(json.dumps(manifest,indent=2),encoding='ascii');prior_shas.append(sha(delta));print(json.dumps(manifest,indent=2))
        for rec in recs:changes.append(dict(rec,patch_sha256=sha(delta)))
        return manifest
    use=stage('item-use-only','op22-native-item-use-only.patch','NATIVE_ITEM_USE_ONLY.json',use_original,USE_FILES,use_edits)
    core=a.core.read_bytes().replace(b'\xef\xbb\xbf',b'').replace(b'\r\n',b'\n')
    grid=stage('script-grid-core','op22-native-script-grid-core.patch','NATIVE_SCRIPT_GRID_CORE.json',grid_original,GRID_FILES,lambda old:grid_edits(old,core))
    req(guard_man['requires_previous_patch_sha256']==grid['patch_sha256'],'grid tombstone guard requires exact V4')
    guard_sections=sections(guard_patch);guard_dest=a.output/'script-grid-tombstone-guard';guard_dest.mkdir();(guard_dest/'op22-native-script-grid-tombstone-guard.patch').write_bytes(guard_patch);(guard_dest/'NATIVE_SCRIPT_GRID_TOMBSTONE_GUARD.json').write_text(json.dumps(guard_man,indent=2),encoding='ascii')
    for rec in guard_man['files']:
        rel=rec['file'];req(sha(state[rel])==rec['before_sha256'],'tombstone guard before mismatch');state[rel]=apply_delta(state[rel],guard_sections[rel]);req(sha(state[rel])==rec['after_sha256'],'tombstone guard after mismatch');q=guard_dest/'candidate'/rel;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(state[rel]);changes.append(dict(rec,patch_sha256=guard_man['patch_sha256']))
    prior_shas.append(guard_man['patch_sha256'])
    layout_man,layout_patch=read_step(pending/'wave13-ui-chain/script-grid-legacy-layout','NATIVE_SCRIPT_GRID_LEGACY_LAYOUT.json','op22-native-script-grid-legacy-layout.patch')
    req(layout_man['requires_previous_patch_sha256']==prior_shas[-2:],'legacy layout requires exact preceding V4 and guard')
    ls=sections(layout_patch);layout_dest=a.output/'script-grid-legacy-layout';layout_dest.mkdir();(layout_dest/'op22-native-script-grid-legacy-layout.patch').write_bytes(layout_patch);(layout_dest/'NATIVE_SCRIPT_GRID_LEGACY_LAYOUT.json').write_text(json.dumps(layout_man,indent=2),encoding='ascii')
    for rec in layout_man['files']:
        rel=rec['file'];req(sha(state[rel])==rec['before_sha256'],'legacy layout before mismatch');state[rel]=apply_delta(state[rel],ls[rel]);req(sha(state[rel])==rec['after_sha256'],'legacy layout after mismatch');q=layout_dest/'candidate'/rel;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(state[rel]);changes.append(dict(rec,patch_sha256=layout_man['patch_sha256']))
    prior_shas.append(layout_man['patch_sha256'])
    req(all(sha((src/rel).read_bytes())==digest for rel,digest in before.items()),'actual source drift during replay')
    req(len(set(prior_shas))==len(prior_shas),'duplicate patch SHA')
    out={'status':'exact sequential scratch replay only','source_commit':source_commit,'patch_order':prior_shas,'source_before_sha256':before,'source_final_sha256':{k:sha(v) for k,v in state.items()},'replayed_steps':changes,'native_build_runtime_pending':True}
    (a.output/'WAVE13_UI_CHAIN.json').write_text(json.dumps(out,indent=2),encoding='ascii');print('PASS exact seven chained native patch SHA,',len(before),'source files,',len(changes),'file deltas, no live source drift')
if __name__=='__main__':main()
