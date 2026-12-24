from pathlib import Path
import sys,re,hashlib,xml.etree.ElementTree as ET,itertools,zlib,json
R,D=map(Path,sys.argv[1:]); A=D/'_op22_wave17_candidate_configs_a01'; O=D.parent/'OP-2.2'; S=R/'.local/ixray-source/src'; H=D/'gamedata/skins_ui/huds/default_hud';sha=lambda b:hashlib.sha256(b).hexdigest()
sys.path.insert(0,str(R/'pending-candidates/wave17-legacy-quick-hud-display')); from original_archive_index import index
want={
 'gamedata.db_bdata_0':{'config/ui/maingame_21.xml':('a9fde914a4fc4f4fa5763cd58456ef667d26fe70ea895a2248c2297e01ce72d5',A/'ui/maingame_21.xml')},
 'gamedata.dbz_patch':{'config/ui/inventory_new_21.xml':('d1f2824037d69ec6c39377414aa21219467b0e8c5d21f9ccba37eea637b44995',A/'ui/inventory_new_21.xml')},
 'gamedata.db_cdata_0':{'skins_ui/huds/default_hud/config/ui/maingame_21.xml':('1efa8e98a77ac6b65a61504e3d346793fd5fbb7d94586ab23ddd0dc1927f7527',H/'config/ui/maingame_21.xml'),'skins_ui/inventory/default/config/ui/inventory_new_21.xml':('0bde5090c77e742279c1c7178ee464622fd6eca0847c28e1a756a50a78c92d68',D/'gamedata/skins_ui/inventory/default/config/ui/inventory_new_21.xml')}}
records={}
for arc,files in want.items():
 p=O/arc;mode,rows=index(p)
 for rel,(expected,live) in files.items():
  sz,dsize,crc,off=rows[rel];assert sz==dsize
  with p.open('rb') as f:f.seek(off);b=f.read(sz)
  assert zlib.crc32(b)==crc and sha(b)==expected and live.read_bytes()==b
  records[rel]={'archive':arc,'offset':off,'size':sz,'crc32':f'{crc:08x}','sha256':sha(b),'actual_clone_or_skin_identical':True}
raw=(A/'ui/inventory_new_21.xml').read_bytes(); assert b'<inventory_slot_wnd>' not in raw and b'<slot_dragdrop' not in raw
# In-memory standard parser normalization only. Do not write/modify original XML.
try: ET.fromstring(raw); raise AssertionError('Expected original unquoted attrs')
except ET.ParseError: pass
fixed,n=re.subn(rb'(\b[A-Za-z_][\w-]*\s*=\s*)(-?\d+)(?=[\s/>])',rb'\1"\2"',raw); assert n==12;root=ET.fromstring(fixed)
slot_names={1:'knife',2:'pistol',3:'automatic',5:'apparatus',7:'outfit',9:'detector_arts',12:'detector_anoms',13:'pnv',14:'shotgun',15:'biodev'}
assert all(root.find('dragdrop_'+v) is not None for v in slot_names.values());assert all(root.find(f'dragdrop_quick{i}') is not None for i in range(5))
def rect(t,offset=(0,0),grid=False):
 x,y,w,h=[float(t.get(k)) for k in ('x','y','width','height')];x+=offset[0];y+=offset[1]
 if grid and t.tag not in ['dragdrop_bag','dragdrop_outfit']: w=float(t.get('cell_width'))*float(t.get('cols_num'));h=float(t.get('cell_height'))*float(t.get('rows_num'))
 return x,y,x+w,y+h
def intersection(a,b):
 x,y,X,Y=max(a[0],b[0]),max(a[1],b[1]),min(a[2],b[2]),min(a[3],b[3]);return (x,y,X,Y) if x<X and y<Y else None
bag=root.find('bag_static'); off=(float(bag.get('x')),float(bag.get('y')))
rs={e.tag:rect(e,off if e.tag=='dragdrop_bag' else (0,0)) for e in root if e.tag.startswith('dragdrop_')};gs={e.tag:rect(e,off if e.tag=='dragdrop_bag' else (0,0),True) for e in root if e.tag.startswith('dragdrop_')}
def overlaps(r):return [(a,b,intersection(r[a],r[b])) for a,b in itertools.combinations(r,2) if intersection(r[a],r[b])]
old=overlaps(rs);assert [(a,b) for a,b,_ in old]==[('dragdrop_knife','dragdrop_pistol'),('dragdrop_automatic','dragdrop_belt'),('dragdrop_belt','dragdrop_bag')];assert not overlaps(gs)
assert all(0<=v[0]<v[2]<=1024 and 0<=v[1]<v[3]<=768 for v in gs.values())
item=ET.parse(A/'ui/inventory_item_21.xml').getroot();desc=root.find('descr_static');off2=(float(desc.get('x')),float(desc.get('y')));detail=rect(item.find('descr_list'),off2);detail_overlap=[(a,intersection(detail,x)) for a,x in gs.items() if intersection(detail,x)];assert detail_overlap==[('dragdrop_belt',(712.,284.,879.,364.)),('dragdrop_bag',(712.,381.,882.,470.))]
assert root.find('outfit_info/immunities_list') is not None and root.find('outfit_info/scroll_view') is None and not [e for e in root.find('outfit_info') if e.tag.startswith('static_')]
assert intersection(rect(desc),rect(root.find('outfit_info')))==(708.,12.,968.,284.)
skin=ET.parse(H/'config/ui/maingame_21.xml').getroot(); q=skin.find('quickslots_panel');assert q.attrib['x']=='22' and q.attrib['y']=='180' and q.attrib['width']=='140' and q.attrib['height']=='48' and q.attrib['cell_width']=='28' and q.attrib['cell_height']=='48' and q.attrib['indent']=='2';assert ET.parse(A/'ui/maingame_21.xml').getroot().find('quickslots_panel') is None
w=5*28+4*2; assert w==148; centered_x=22+(140-w)/2;assert centered_x==18
# Original selected profile atlas deliberately differs from actual root atlas;
# preserve read-only hashes to avoid claiming background overlay fidelity.
root_atlas=(A/'ui/ui_hud.xml').read_bytes(); skin_atlas=(H/'config/ui/ui_hud.xml').read_bytes();root_map=re.search(rb'<texture[^>]*id="ui_hud_map"[^>]*>',root_atlas)[0].decode();skin_map=re.search(rb'<texture[^>]*id="ui_hud_map"[^>]*>',skin_atlas)[0].decode();assert 'width="184" height="192"' in root_map and 'width="349" height="241"' in skin_map
root_dds=D/'gamedata/textures/ui/ui_hud.dds';skin_dds=H/'textures/ui/ui_hud.dds';assert sha(root_dds.read_bytes())!=sha(skin_dds.read_bytes())
# Actual native ordered slot and fixed details source anchors, no source changes.
source=(S/'xrGame/ui/UIActorMenuBase.cpp').read_bytes(); assert b'NavigateToNode("inventory_slot_wnd", 0)' in source and b'GetNodesNum(slot_node, "slot_dragdrop")' in source
source=(S/'xrGame/ui/UIInventoryWnd.cpp').read_bytes(); assert b'UIBagWnd.AttachChild(m_pUIBagList)' in source and b'UIDescrWnd.AttachChild' in source and b'UIOutfitInfo.InitFromXml' in source
source=(S/'xrGame/ui/UIOutfitInfo.cpp').read_bytes(); assert b'CreateScrollView(xml_doc, "scroll_view", this, false)' in source and b'm_items[id] = CreateItem' in source
source=(S/'xrGame/ui/UIItemInfo.cpp').read_bytes(); assert b'if(m_pInvItem)' in source and b'inherited::Draw()' in source
print(json.dumps({'status':'source_only_unsupported_aspect_no_patch','original_records':records,'current_native_physical_order_required':slot_names,'unquoted_numeric_attributes_for_analysis_only':n,'authored_drag_rectangles':rs,'authored_drag_intersections':old,'derived_grid_footprint_rectangles':gs,'derived_grid_no_intersections':True,'native_fixed_item_description_rect':detail,'native_fixed_description_overlaps_even_grid':detail_overlap,'outfit_info_schema_old_immunities_list_without_native_scroll_or_items':True,'original_default_skin_hud_panel':q.attrib,'derived_five_cell_width':w,'derived_centered_x':centered_x,'actual_root_hud_map':root_map,'original_skin_hud_map':skin_map,'root_atlas_sha':sha(root_atlas),'skin_atlas_sha':sha(skin_atlas),'root_dds_sha':sha(root_dds.read_bytes()),'skin_dds_sha':sha(skin_dds.read_bytes()),'native_source_prerequisites_verified':True},indent=2))
