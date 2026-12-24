from pathlib import Path
import hashlib,json,re,sys
p=Path(sys.argv[1]);r=Path(sys.argv[2]);src=r/'.local/ixray-source';sys.path.insert(0,str(r/'tools'));from verify_native_patch_chain import apply_delta
sha=lambda x:hashlib.sha256(x).hexdigest()
oldroot=p/'wave13-ui-chain-v2';newroot=p/'wave13-ui-chain-v4';newroot.mkdir(exist_ok=False)
rel='src/xrGame/ScriptXMLInit.cpp';oldtoken=b'mask->InitTexture(v,false)';newtoken=b'mask->InitTexture(v,nullptr)'
oldpatch=oldroot/'script-grid-core/op22-native-script-grid-core.patch';oldman=oldroot/'script-grid-core/NATIVE_SCRIPT_GRID_CORE.json';old=oldpatch.read_bytes();m=json.loads(oldman.read_text());assert sha(old)==m['patch_sha256'] and old.count(oldtoken)==1
patch=old.replace(oldtoken,newtoken);before=(src/rel).read_bytes();record=next(x for x in m['files'] if x['file']==rel);assert sha(before)==record['before_sha256']
sections={s.splitlines()[0].decode():s for s in re.split(rb'(?m)^--- a/',patch)[1:]};oldsections={s.splitlines()[0].decode():s for s in re.split(rb'(?m)^--- a/',old)[1:]}
old_after=apply_delta(before,oldsections[rel]);assert sha(old_after)==record['after_sha256'];new_after=apply_delta(before,sections[rel]);assert new_after==old_after.replace(oldtoken,newtoken) and sha(new_after)!=sha(old_after)
oldsha=m['patch_sha256'];oldpost=record['after_sha256'];m['patch_sha256']=sha(patch);record['after_sha256']=sha(new_after);m['rebased_from_patch_sha256']=m['patch_sha256'];m['supersedes_grid_v3_patch_sha256']=oldsha;m['validation']+=' Peer cross-review fixed exact native CUIStatic::InitTexture raster/SVG pointer signature (nullptr, not false). Other source deltas and extracted grid-list model unchanged.'
newgrid=newroot/'script-grid-core';newgrid.mkdir();(newgrid/oldpatch.name).write_bytes(patch);(newgrid/oldman.name).write_text(json.dumps(m,indent=2),encoding='ascii')
for rec in m['files']:
 item=rec['file'];b=(oldroot/'script-grid-core/candidate'/item).read_bytes();assert sha(b)==(oldpost if item==rel else rec['after_sha256']);newb=new_after if item==rel else b;q=newgrid/'candidate'/item;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(newb)
chain=json.loads((oldroot/'WAVE13_UI_CHAIN.json').read_text());assert chain['patch_order'][-1]==oldsha and chain['source_final_sha256'][rel]==oldpost;chain['patch_order'][-1]=m['patch_sha256'];chain['source_final_sha256'][rel]=sha(new_after)
for step in chain['replayed_steps']:
 if step['patch_sha256']==oldsha:
  step['patch_sha256']=m['patch_sha256'];
  if step['file']==rel:assert step['after_sha256']==oldpost;step['after_sha256']=sha(new_after)
(newroot/'WAVE13_UI_CHAIN.json').write_text(json.dumps(chain,indent=2),encoding='ascii')
orig=p/'script-grid-core.cpp';b=orig.read_bytes();assert b.count(oldtoken)==1;newcore=b.replace(oldtoken,newtoken);(newroot/'script-grid-core.cpp').write_bytes(newcore)
print('V4 new patch SHA',m['patch_sha256'],'ScriptXMLInit.cpp',record['before_sha256'],'->',record['after_sha256'],'all other nine files and prior four deltas unchanged; actual native pointer signature corrected')
