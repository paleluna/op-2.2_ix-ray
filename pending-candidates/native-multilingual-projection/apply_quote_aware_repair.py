"""Apply narrowly corrected localization chunk manifests: two duplicate rows only.
Default preflight is read-only. Explicit --execute requires stopped game.
No recursive changes; unchanged payloads and native original files verified exact.
"""
from pathlib import Path
import argparse,hashlib,json,re,subprocess,xml.etree.ElementTree as ET
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--dev-root',required=True,type=Path);p.add_argument('--old-stage',required=True,type=Path);p.add_argument('--corrected-stage',required=True,type=Path);p.add_argument('--execute',action='store_true');a=p.parse_args()
dev=a.dev_root.resolve(strict=True);old=a.old_stage.resolve(strict=True);fixed=a.corrected_stage.resolve(strict=True);assert dev.name.lower().endswith(' dev') and all(not x.is_relative_to(dev) for x in (old,fixed)) and old!=fixed
sha=lambda b:hashlib.sha256(b).hexdigest();oldbytes=(old/'manifest.json').read_bytes();prior=json.loads(oldbytes);m=json.loads((fixed/'manifest.json').read_bytes());assert m['repair']['original_manifest_sha256']==sha(oldbytes);repair=m['repair']['changes'];assert len(repair)==2 and {e['language'] for e in repair}=={'rus','eng'} and all(e['id']=="Bandit's flash" for e in repair)
changes=[]
for lang in ('rus','eng'):
    spec=next(x for x in repair if x['language']==lang);root=(dev/f'gamedata/configs/text/{lang}').resolve(strict=True);assert root.is_relative_to(dev)
    before={Path(e['target_relative']).name:e['sha256'] for e in prior['summary']['language'][lang]['chunks']};after={Path(e['target_relative']).name:e['sha256'] for e in m['summary']['language'][lang]['chunks']};base={x['file']:x['sha256'] for x in prior['native_baseline'][lang]};assert not (set(base)&set(before)) and not (set(base)&set(after));assert {x.name:sha(x.read_bytes()) for x in root.glob('*.xml')}==base|before,'old-stage installed baseline changed'
    assert base=={x['file']:x['sha256'] for x in m['native_baseline'][lang]} and sha((root/spec['original_native_file']).read_bytes())==spec['original_native_sha256']
    nold=Path(spec['before']['target_relative']).name;nnew=Path(spec['after']['target_relative']).name;assert before.keys()-after.keys()=={nold} and after.keys()-before.keys()=={nnew};assert all(before[k]==after[k] for k in before.keys()&after.keys())
    src_old=(old/spec['before']['payload']).resolve(strict=True);src_fixed=(fixed/spec['after']['payload']).resolve(strict=True);dst_old=(root/nold).resolve(strict=True);dst_new=(root/nnew).resolve();assert src_old.is_relative_to(old) and src_fixed.is_relative_to(fixed) and dst_old.parent==root and dst_new.parent==root and not dst_new.exists()
    b=src_old.read_bytes();c=src_fixed.read_bytes();assert sha(b)==before[nold] and sha(c)==after[nnew] and dst_old.read_bytes()==b
    rowpat=rb'\t<string id="Bandit&#x27;s flash"><text>[^\r\n]*</text></string>\r\n';removed,n=re.subn(rowpat,b'',b);assert n==1 and removed==c
    assert len(ET.fromstring(b.decode('cp1251')).findall('string'))-1==len(ET.fromstring(c.decode('cp1251')).findall('string'));changes.append((dst_old,dst_new,b,c))
print('NARROW REPAIR PLAN PASS: two replacements, two identical duplicate values removed; 127 untouched projected XMLs + all native baseline verified')
if not a.execute:raise SystemExit(0)
process=subprocess.check_output(['tasklist','/FO','CSV','/NH'],encoding='utf-8',errors='replace');assert not re.search(r'"(?:xrengine|xr_3da)\.exe"',process,re.I),'game running'
created=[];removed=[]
try:
    for oldp,newp,oldb,newb in changes:
        with newp.open('xb') as f:f.write(newb)
        created.append((newp,newb));assert newp.read_bytes()==newb
    for oldp,newp,oldb,newb in changes:
        assert oldp.read_bytes()==oldb;oldp.unlink();removed.append((oldp,oldb))
    for lang in ('rus','eng'):
        root=dev/f'gamedata/configs/text/{lang}';expected={x['file']:x['sha256'] for x in m['native_baseline'][lang]}|{Path(e['target_relative']).name:e['sha256'] for e in m['summary']['language'][lang]['chunks']};assert {x.name:sha(x.read_bytes()) for x in root.glob('*.xml')}==expected
except BaseException:
    for f,b in removed:
        if not f.exists():
            with f.open('xb') as out:out.write(b)
    for f,b in created:
        if f.is_file() and f.read_bytes()==b:f.unlink()
    raise
print('NARROW REPAIR APPLIED: 129 projected XMLs exact; no existing priority native translations changed')
