#!/usr/bin/env python3
"""Read-only exact A07 candidate forward/reverse check; no apply, build or game."""
import argparse,hashlib,json,re,runpy,sys
from pathlib import Path
sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
H=lambda b:hashlib.sha256(b).hexdigest()
def need(x,msg):
    if not x: raise RuntimeError(msg)
def verify(before,raw,meta,apply_delta,patch_sections):
    need(H(raw)==meta['patch_sha256'],'foreign patch bytes')
    row=meta['files'][0];name=row['file']
    need(name=='src/xrGame/ui/UITalkDialogWnd.cpp','foreign target')
    need((H(before),len(before))==(row['before_sha256'],row['before_bytes']),'foreign A06 preimage')
    need(before.count(b'\n')==before.count(b'\r\n') and b'\r' not in before.replace(b'\r\n',b''),'unexpected source newline')
    need(b'\r' not in raw,'unexpected patch newline')
    sec=patch_sections(raw);need(set(sec)=={name},'wrong patch target')
    a=before.replace(b'\r\n',b'\n');b=apply_delta(a,sec[name]);after=b.replace(b'\n',b'\r\n')
    need((H(after),len(after))==(row['after_sha256'],row['after_bytes']),'wrong A07 postimage')
    rev=[]
    for l in raw.splitlines(keepends=True):
        if l.startswith(b'@@ '):
            m=re.fullmatch(rb'@@ -(\d+(?:,\d+)?) \+(\d+(?:,\d+)?) @@(.*)\n',l);need(m is not None,'malformed hunk');l=b'@@ -'+m[2]+b' +'+m[1]+b' @@'+m[3]+b'\n'
        elif l.startswith((b'--- ',b'+++ ')): pass
        elif l.startswith(b'+'):l=b'-'+l[1:]
        elif l.startswith(b'-'):l=b'+'+l[1:]
        rev.append(l)
    rv=patch_sections(b''.join(rev));need(set(rv)=={name},'wrong inverse target')
    need(apply_delta(b,rv[name]).replace(b'\n',b'\r\n')==before,'inverse differs')
    return after
def main():
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('--native-root',required=True,type=Path);z=a.parse_args()
    man=json.loads((HERE/'MANIFEST.json').read_bytes());entry=man['new_native_groups'][0]
    meta_path=HERE/entry['manifest'];raw=(HERE/entry['patch']).read_bytes();mb=meta_path.read_bytes()
    need(H(mb)==entry['manifest_sha256'] and H(raw)==entry['patch_sha256'],'manifest binding differs')
    m=json.loads(mb)
    helper=HERE.parent/'wave30-a05-nightly-exact-source/verify_exact_candidate.py';need(H(helper.read_bytes())=='a6ef5ed0e19e10155d78296ead6569d0165e41f821da69d5cb4a30d24d3c9b27','prior read-only delta helper differs')
    v=runpy.run_path(str(helper),run_name='a07_exact_delta_helpers')
    before=v['child'](z.native_root,m['files'][0]['file']).read_bytes();after=verify(before,raw,m,v['apply_delta'],v['patch_sections'])
    print(json.dumps({'status':'PASS_EXACT_A07_SOURCE_DELTA_FORWARD_REVERSE_ONLY','before_sha256':H(before),'after_sha256':H(after),'writes':False,'runtime_qualified':False,'release_ready':False},indent=2))
if __name__=='__main__':main()
