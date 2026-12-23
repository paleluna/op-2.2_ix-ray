from pathlib import Path
import argparse,hashlib,json,shutil
p=argparse.ArgumentParser()
p.add_argument('--v2',required=True,type=Path);p.add_argument('--bindings',required=True,type=Path);p.add_argument('--output',required=True,type=Path)
a=p.parse_args()
def sha(b):return hashlib.sha256(b).hexdigest()
mi=[(a.v2,a.v2/'GAMEDATA_NATIVE_OPTION_GUARDS.json',a.v2/'op22-gamedata-native-option-guards.patch'),(a.bindings,a.bindings/'GAMEDATA_OPTIONS_NATIVE_BINDINGS.json',a.bindings/'op22-gamedata-options-native-bindings.patch')]
assert not a.output.exists()
recs=[];diff=b'';seen=set();aliases=None;components=[];reset_disabled=False
for root,manifest,patch in mi:
 m=json.loads(manifest.read_text());d=patch.read_bytes();assert sha(d)==m['patch_sha256'];components.append(m['patch_sha256']);diff+=d
 for r in m['files']:
  rel=r['file'];assert rel not in seen;seen.add(rel);recs.append(r)
  b=(root/'candidate'/rel).read_bytes();assert sha(b)==r['after_sha256']
 if 'custom_aliases' in m:aliases=m['custom_aliases']
 if m.get('reset_disabled'):reset_disabled=True
assert aliases and len(aliases)==6
a.output.mkdir(parents=True)
for root,manifest,patch in mi:
 for r in json.loads(manifest.read_text())['files']:
  rel=r['file'];q=a.output/'candidate'/rel;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes((root/'candidate'/rel).read_bytes())
(a.output/'GAMEDATA_NATIVE_OPTION_GUARDS.json').write_text(json.dumps({'patch_sha256':sha(diff),'files':recs,'custom_aliases':aliases,'component_patch_sha256':components,'reset_disabled':reset_disabled,'scope':'Isolated test composition only; deploy v2 and bindings individually after verification.'},indent=2),encoding='ascii')
(a.output/'op22-gamedata-native-option-guards.patch').write_bytes(diff)
print('Combined isolated test exact patch',sha(diff),'files',len(recs))

