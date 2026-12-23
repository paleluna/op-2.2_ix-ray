"""Stage display-only storage cell extension on verified Wave13 V4 image, no live edits."""
from pathlib import Path
import argparse,difflib,hashlib,json,sys
p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--v4',type=Path,required=True);p.add_argument('--code',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();sys.path.insert(0,str(a.repo/'tools'));from verify_native_patch_chain import apply_delta
sha=lambda x:hashlib.sha256(x).hexdigest();rel='src/xrGame/ScriptXMLInit.cpp';v4=json.loads((a.v4/'NATIVE_SCRIPT_GRID_CORE.json').read_text(encoding='utf-8-sig'));assert v4['patch_sha256']=='671c8f5b80ae0fcea5ebe3e1ef55d69e1ac58553ef9388c753697c19aa5256a4';before=(a.v4/'candidate'/rel).read_bytes();assert sha(before)==next(x['after_sha256'] for x in v4['files'] if x['file']==rel)
def rep(b,old,new):
 if b'\r\n' in b:old=old.replace(b'\n',b'\r\n');new=new.replace(b'\n',b'\r\n')
 assert b.count(old)==1,old
 return b.replace(old,new,1)
code=a.code.read_bytes().replace(b'\xef\xbb\xbf',b'').replace(b'\r\n',b'\n')
after=rep(before,b'class CUIOp22SectionCell final : public CUICellItem',b'class CUIOp22SectionCell : public CUICellItem');after=rep(after,b'CUICellItem* CreateSectionCell(const char* name,float condition,bool show)',code+b'\n\nCUICellItem* CreateSectionCell(const char* name,float condition,bool show)')
after=rep(after,b'        .def("SetMask", &SetScriptMask)\n        .def("SetSelected", &ScriptSelectCell)',b'''        .def("SetMask", &SetScriptMask)
        .def("AttachScope", &AttachDisplayScope)
        .def("DetachScope", &DetachDisplayScope)
        .def("AttachSilencer", &AttachDisplaySilencer)
        .def("DetachSilencer", &DetachDisplaySilencer)
        .def("AttachGrenadeLauncher", &AttachDisplayLauncher)
        .def("DetachGrenadeLauncher", &DetachDisplayLauncher)
        .def("AttachAccum", &AttachDisplayAccum)
        .def("DetachAccum", &DetachDisplayAccum)
        .def("SetSelected", &ScriptSelectCell)''')
after=rep(after,b'        def("item_section_condition", &CreateSectionCondition, adopt<result>())\n    ];',b'''        def("item_section_condition", &CreateSectionCondition, adopt<result>()),
        def("wpn_section_condition", &CreateWeaponSectionCondition, adopt<result>()),
        def("outfit_section_condition", &CreateOutfitSectionCondition, adopt<result>())
    ];''')
diff=b''.join(difflib.diff_bytes(difflib.unified_diff,before.splitlines(True),after.splitlines(True),fromfile=('a/'+rel).encode(),tofile=('b/'+rel).encode()));assert apply_delta(before,diff)==after
a.output.mkdir(parents=True,exist_ok=False);(a.output/'op22-native-storage-display-cells.patch').write_bytes(diff);m={'source_commit':v4['source_commit'],'patch_sha256':sha(diff),'requires_previous_patch_sha256':v4['patch_sha256'],'files':[{'file':rel,'before_sha256':sha(before),'after_sha256':sha(after)}],'scope':'Display-only synthetic storage icon factories and original overlay/charge marker. No live inventory objects created or altered, no storage transfers or game mechanics changed. Uses original script Lua callback names, configured UI sprite metadata and offsets, native stock 2D icon layout. Original cell_item.xml ci_exo_charge marker for actual battery presence. Separate Wave14+ candidate only; native build/runtime pending.','validation':'Exact staged V4 before/replayed after bytes checked. Extracted model pending. No live source writes.'};(a.output/'NATIVE_STORAGE_DISPLAY_CELLS.json').write_text(json.dumps(m,indent=2),encoding='ascii');q=a.output/'candidate'/rel;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(after);print(json.dumps(m,indent=2))
