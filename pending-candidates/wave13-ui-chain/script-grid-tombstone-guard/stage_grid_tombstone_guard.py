from pathlib import Path
import hashlib,json,difflib,sys,re
p=Path(sys.argv[1]);r=Path(sys.argv[2]);src=r/'.local/ixray-source';sys.path.insert(0,str(r/'tools'));from verify_native_patch_chain import apply_delta
sha=lambda x:hashlib.sha256(x).hexdigest();rel='src/xrGame/ui/UICellCustomItems.cpp';before=(src/rel).read_bytes();old=b'bool CUIInventoryCellItem::IsHelper ()\n{\n\treturn object()->is_helper_item();\n}';new=b'''bool CUIInventoryCellItem::IsHelper ()
{
    // Script-grid item teardown may invalidate several siblings before native PopChild's
    // virtual item text recompute. Tombstones count as hidden helpers until next prune.
    if(m_op22_script_owned && !object()) return true;
\treturn object()->is_helper_item();
}''';old=old.replace(b'\n',b'\r\n') if b'\r\n' in before else old;new=new.replace(b'\n',b'\r\n') if b'\r\n' in before else new;assert before.count(old)==1;after=before.replace(old,new);diff=b''.join(difflib.diff_bytes(difflib.unified_diff,before.splitlines(True),after.splitlines(True),fromfile=('a/'+rel).encode(),tofile=('b/'+rel).encode()));assert apply_delta(before,diff)==after
root=p/'wave13-grid-tombstone-guard';root.mkdir(exist_ok=False);(root/'op22-native-script-grid-tombstone-guard.patch').write_bytes(diff);m={'source_commit':'ebfe2458295a73b4e3e1c011576a5f621f629ce4','patch_sha256':sha(diff),'requires_previous_patch_sha256':'671c8f5b80ae0fcea5ebe3e1ef55d69e1ac58553ef9388c753697c19aa5256a4','files':[{'file':rel,'before_sha256':sha(before),'after_sha256':sha(after)}],'scope':'Tracked scripted cell tombstones only; virtual inventory/stack ammo count must not access invalidated item pointer during PopChild/UpdateItemText. Ordinary cells unchanged.','validation':'Exact staged proof, extracted multi-invalidated ownership model pending; native build/runtime pending.'};(root/'NATIVE_SCRIPT_GRID_TOMBSTONE_GUARD.json').write_text(json.dumps(m,indent=2),encoding='ascii');q=root/'candidate'/rel;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(after);print(json.dumps(m,indent=2))
