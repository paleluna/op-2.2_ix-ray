"""Exact narrow original script-grid XML/adjust_cells geometry follow-on after Wave13 V4."""
from pathlib import Path
import argparse,difflib,hashlib,json,sys
p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--v4',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();sys.path.insert(0,str(a.repo/'tools'));from verify_native_patch_chain import apply_delta
sha=lambda x:hashlib.sha256(x).hexdigest();v4=json.loads((a.v4/'NATIVE_SCRIPT_GRID_CORE.json').read_text(encoding='utf-8-sig'));assert v4['patch_sha256']=='671c8f5b80ae0fcea5ebe3e1ef55d69e1ac58553ef9388c753697c19aa5256a4';files=('src/xrGame/ScriptXMLInit.cpp','src/xrGame/ui/UICellItem.h');before={x:(a.v4/'candidate'/x).read_bytes() for x in files};assert all(sha(b)==next(r['after_sha256'] for r in v4['files'] if r['file']==x) for x,b in before.items())
def rep(b,old,new):
 if b'\r\n' in b:old=old.replace(b'\n',b'\r\n');new=new.replace(b'\n',b'\r\n')
 assert b.count(old)==1,old
 return b.replace(old,new,1)
c,h=files;new={}
new[h]=rep(before[h],b'\tvoid SetGridSize(const Ivector2& Size);',b'''\tvoid SetGridSize(const Ivector2& Size);
    // Original scripted adjust_cells stretches the COMPLETE atlas icon into
    // the configured grid; unlike SetGridSize this never crops/rescales UVs.
    void Op22AdjustScriptCellGeometry(const Ivector2& size)
    {
        if(size.x<1||size.y<1)return;
        m_grid_size=size;
        ExtraGridWidth=0;
        SetStretchTexture(true);
    }''')
b=rep(before[c],b'    CUICellItem* focused=nullptr;\n    Callback* Event(int event)',b'''    CUICellItem* focused=nullptr;
    bool adjustCells=false;
    Ivector2 AdjustedCellSize()
    {
        // Original raw adjusted grid fills the full physical container. IX
        // PlaceItemInCells swaps raw dimensions for vertical placement itself.
        Ivector2 size=CellsCapacity();
        if(GetVerticalPlacement())std::swap(size.x,size.y);
        return size;
    }
    Callback* Event(int event)''')
b=rep(b,b'        if(Op22TryGroup(cell))return;\n        Ivector2 size=cell->GetGridSize();',b'''        if(Op22TryGroup(cell))return;
        // Original FUN_180b532a0 adjusted raw cell geometry to container
        // capacity and enabled texture stretching, preserving the full icon UV.
        if(adjustCells)cell->Op22AdjustScriptCellGeometry(AdjustedCellSize());
        Ivector2 size=cell->GetGridSize();''')
b=rep(b,b'public:\n    ~CUIOp22ScriptDragDropList()override',b'''public:
    void InitLegacyLayout(bool adjust,int condition,const char* name)
    {
        adjustCells=adjust;
        if(condition>=0)SetConditionProgBarVisibility(condition!=0);
        if(name&&*name)SetWindowName(name);
    }
    ~CUIOp22ScriptDragDropList()override''')
b=rep(b,b'    bool HasRoom(){return Op22HasFreeCell(Ivector2().set(1,1));}',b'    bool HasRoom(){return Op22HasFreeCell(adjustCells?AdjustedCellSize():Ivector2().set(1,1));}')
b=rep(b,b'    CUIXmlInitGame::InitDragDropListEx(m_xml,path,0,list);\n    _attach_child(list,parent);',b'''    CUIXmlInitGame::InitDragDropListEx(m_xml,path,0,list);
    // Original OP FUN_180b061b0 XML initializer used these distinct legacy
    // attributes. Keep normal native behavior if show_condition_bar is absent.
    const char* name=m_xml.ReadAttrib(path,0,"window_name",nullptr);
    const bool adjust=m_xml.ReadAttribInt(path,0,"adjust_cells",0)!=0;
    const int condition=m_xml.ReadAttribInt(path,0,"show_condition_bar",-1);
    list->InitLegacyLayout(adjust,condition,(name&&*name)?name:path);
    _attach_child(list,parent);''')
new[c]=b
a.output.mkdir(parents=True,exist_ok=False);delta=b'';recs=[]
for rel,b in new.items():
 old=before[rel];d=b''.join(difflib.diff_bytes(difflib.unified_diff,old.splitlines(True),b.splitlines(True),fromfile=('a/'+rel).encode(),tofile=('b/'+rel).encode()));assert d and apply_delta(old,d)==b;delta+=d;recs.append({'file':rel,'before_sha256':sha(old),'after_sha256':sha(b)});q=a.output/'candidate'/rel;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(b)
patch=a.output/'op22-native-script-grid-legacy-layout.patch';patch.write_bytes(delta);m={'source_commit':v4['source_commit'],'patch_sha256':sha(delta),'requires_previous_patch_sha256':['671c8f5b80ae0fcea5ebe3e1ef55d69e1ac58553ef9388c753697c19aa5256a4','c7f9dac9a4cf164435a128b3a4d168c793407cc5968bb15e69e1224ed859bb12'],'files':recs,'scope':'Original scripted XML adjust_cells (fill physical capacity and stretch entire icon without UV crop), explicit show_condition_bar override, original window_name attribute/fallback path. Script list only; ordinary native inventory grids unchanged. Original charger ddw_what 1x1 with adjust flag, akkumulytor 2x1 actual config. Normal script grids retain dimensions.','validation':'Exact staged V4 before/replayed after bytes verified, original decomp FUN_180b061b0 and FUN_180b532a0 verified. Native type and extracted model pending; no live writes.'};(a.output/'NATIVE_SCRIPT_GRID_LEGACY_LAYOUT.json').write_text(json.dumps(m,indent=2),encoding='ascii');print(json.dumps(m,indent=2))
