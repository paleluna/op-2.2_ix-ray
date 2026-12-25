from pathlib import Path
import sys,re,json,hashlib,difflib
R,S=map(Path,sys.argv[1:]);sys.path.insert(0,str(R/'tools'));from verify_native_patch_chain import apply_delta
src=R/'.local/ixray-source';sel=R/'pending-candidates/legacy-selection-suitable';sha=lambda b:hashlib.sha256(b).hexdigest()
def read_patch(path,manifest,expected):
 raw=path.read_bytes();m=json.loads(manifest.read_text());assert sha(raw)==m['patch_sha256']==expected
 return m,{s.splitlines()[0].decode():s for s in re.split(rb'(?m)^--- a/',raw)[1:]}
sm,sp=read_patch(sel/'op22-native-legacy-selection-suitable.patch',sel/'NATIVE_LEGACY_SELECTION_SUITABLE.json','f7599d7ae0d0904402b9b077e1334f39c98871733d9e572b376fe56f114e5bee')
qm,qp=read_patch(S/'op22-native-legacy-quick-ui.patch',S/'NATIVE_LEGACY_QUICK_UI.json','ac35138dd79cd43af72d0c4c38706ca2bda6b299d7a5c048d8a462a5387e2dea')
assert sm['source_commit']==qm['source_commit'];selection={};actual={}
for f in sm['files']:
 n=f['file'];raw=(src/n).read_bytes();assert sha(raw)==f['before_sha256'];after=apply_delta(raw,sp[n]);assert sha(after)==f['after_sha256'];selection[n]=after;actual[n]=raw
out=b'';files=[];evidence=[]
for f in qm['files']:
 n=f['file'];raw=(src/n).read_bytes();assert sha(raw)==f['before_sha256'];quick=apply_delta(raw,qp[n]);assert sha(quick)==f['after_sha256'];actual[n]=raw
 before=selection.get(n,raw);after=before;ops=[]
 for hunk in re.split(rb'(?m)^@@ ',qp[n])[1:]:
  _,body=hunk.split(b'\n',1);lines=body.splitlines(keepends=True)
  old=b''.join(l[1:] for l in lines if l.startswith((b' ',b'-')));new=b''.join(l[1:] for l in lines if l.startswith((b' ',b'+')))
  if after.count(old)==1:
   after=after.replace(old,new,1);ops.append('unique exact hunk')
  else:
   assert n.endswith('UIInventoryWnd.h') and after.count(old)==0
   insert=b''.join(l[1:] for l in lines if l.startswith(b'+'))
   assert not any(l.startswith(b'-') for l in lines) and insert.startswith(b'private:\r\n') and insert.endswith(b'\tbool Op22OnQuickSourceDblClick(CUICellItem* reference);\r\n')
   anchor=b'protected:\r\n    std::array<CUIDragDropListEx*, 12> Op22SuitableLists();\r\n';assert after.count(anchor)==1
   # Preserve all selection public methods+protected list/invalidation declarations;
   # exact quick private declarations inserted immediately before the same protected scope.
   after=after.replace(anchor,insert+anchor,1);ops.append('unique exact overlapping access-specifier anchor, original inserted lines unchanged')
 if n not in selection:assert after==quick
 if n.endswith('UIInventoryWnd.h'):
  assert all(after.count(t)==1 for t in (b'bool Op22SelectionSuitabilityActive();',b'void ClearAllSuitables();',b'void SetSuitableBySection(const char* section);',b'std::array<CUIDragDropListEx*, 12> Op22SuitableLists();',b'void InvalidateDerivedCellRefsForList(CUIDragDropListEx* list) override;',b'void InvalidateDerivedCellRefsForCell(CUICellItem* cell) override;',b'virtual ~CUIInventoryWnd();',b'Op22DropIntoQuickSlot(CUICellItem* item',b'Op22QuickUiCount = 5;'))
  assert after.index(b'bool Op22SelectionSuitabilityActive();')<after.index(b'private:\r\n\tstatic constexpr int Op22QuickUiCount')<after.index(b'protected:\r\n    std::array<CUIDragDropListEx*, 12> Op22SuitableLists();')
 if n.endswith('UIActorMenuBase_callbacks.cpp'):
  assert after.index(b'legacy->Op22DropIntoQuickSlot(itm, old_owner, new_owner)')<after.index(b'EDDListType t_new = GetListType(new_owner);')
  assert after.count(b'Op22SelectionSuitabilityActive()')==3 and after.count(b'Op22DropIntoQuickSlot(itm, old_owner, new_owner)')==1
 delta=b''.join(difflib.diff_bytes(difflib.unified_diff,before.splitlines(keepends=True),after.splitlines(keepends=True),fromfile=('a/'+n).encode(),tofile=('b/'+n).encode()))
 part=re.split(rb'(?m)^--- a/',delta)[1];assert apply_delta(before,part)==after
 out+=delta;files.append({'file':n,'before_sha256':sha(before),'after_sha256':sha(after)})
 p=S/'isolated-postimages/native-legacy-quick-ui-after-selection'/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(after)
 evidence.append({'file':n,'old_quick_after':sha(quick),'selection_after':sha(before),'new_after':sha(after),'operations':ops})
assert all((src/n).read_bytes()==raw for n,raw in actual.items())
manifest={'scope':'native legacy quick reference UI after exact legacy-selection-suitable; unchanged reviewed quick and selection source logic','source_commit':qm['source_commit'],'patch_sha256':sha(out),'requires_prior_patch_sha256':sm['patch_sha256'],'original_quick_ui_patch_sha256':qm['patch_sha256'],'files':files}
p=S/'after-selection';p.mkdir(exist_ok=True);(p/'op22-native-legacy-quick-ui.patch').write_bytes(out);(p/'NATIVE_LEGACY_QUICK_UI.json').write_text(json.dumps(manifest,indent=2)+'\n');(p/'REBASE_VERIFIED.json').write_text(json.dumps({'status':'PASS exact sequential replay and source-scope checks; no compile or runtime','manifest':manifest,'evidence':evidence,'live_unchanged':True},indent=2)+'\n');print(json.dumps(manifest,indent=2));print(json.dumps(evidence,indent=2))
