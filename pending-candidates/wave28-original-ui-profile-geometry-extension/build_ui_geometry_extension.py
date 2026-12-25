from pathlib import Path
import copy,csv,hashlib,json,re,xml.etree.ElementTree as ET
R=Path(r'C:\git\op-2.2_ix-ray');D=Path('C:/project/\u041e\u041f-2.2. dev');C=D/'_op22_wave28_normal_configs_a01/ui';G=D/'gamedata/skins_ui'
P=R/'pending-candidates/wave28-original-ui-profile-geometry-extension';H=lambda b:hashlib.sha256(b).hexdigest()
ref=R/'compatibility-audit/ORIGINAL_UI_PROFILE_REFERENCE.json';assert H(ref.read_bytes())=='d3e861c8d7f1e2c7bf9d552591d085160552e188c34a41581104318546da8106'
j=json.loads(ref.read_bytes());assert j['original_effective_user_ltx_selected']['g_current_hud']=='default_hud' and j['original_effective_user_ltx_selected']['g_current_inventory']=='default_medium'
priority=R/'pending-candidates/wave28-original-ui-profile-geometry/UI_GEOMETRY_DATA_MANIFEST.json';assert H(priority.read_bytes())=='057d57b299fba42e1518094d7ef0b294dc64c96d91b520a866ae304ca0a7e344'
profile_set={kind:sorted(set(j['profiles'][kind]) - excluded) for kind,excluded in [('huds',{'default_hud','cop'}),('inventory',{'default_medium','project_x_medium'})]}
assert len(profile_set['huds'])==16 and len(profile_set['inventory'])==13,profile_set
profile_pairs=[(k,v) for k,names in profile_set.items() for v in names]
assert not P.exists();files={};records=[]
def parse(raw):
 try:s=raw.decode('utf-8-sig');enc='utf8'
 except UnicodeDecodeError:s=raw.decode('cp1251');enc='cp1251'
 s=re.sub(r'<\?xml[^?]*\?>','',s,count=1)
 # Original TinyXML accepted pseudo comments <! text ...>; strip only these comment forms.
 s,pc=re.subn(r'<!\s+[^>]*>','',s)
 s,comments=re.subn(r'<!--.*?-->','',s,flags=re.S)
 # Attribute scanner does not touch already quoted strings; only quote legacy unquoted XML values.
 changed=0
 def start(m):
  nonlocal changed
  def attr(n):
   nonlocal changed
   if n.group('quoted') is not None:return n.group(0)
   changed+=1;return n.group('name')+'"'+n.group('value')+'"'
  return re.sub(r'(?P<quoted>"[^"]*"|\'[^\']*\')|(?P<name>[A-Za-z_][\w:.-]*\s*=\s*)(?P<value>[^\s\'"/>]+)',attr,m.group(0))
 s=re.sub(r'<[A-Za-z_][^>]*>',start,s)
 # Advancer four authored layouts contain an exact joined attribute token accepted by old parser.
 s,joined=re.subn(r'a="160"align="c"','a="160" align="c"',s)
 root=ET.fromstring(s.strip());return root,{'input_encoding':enc,'legacy_unquoted_attrs_quoted':changed,'pseudo_comments_removed':pc,'comments_omitted':comments,'legacy_joined_attr_space_inserted':joined}
def dump(x):
 ET.indent(x,space='  ');b=ET.tostring(x,encoding='utf-8',xml_declaration=True,short_empty_elements=True)+b'\n';ET.fromstring(b);return b
def attr(x,keys):return {k:x.attrib[k]for k in keys if k in x.attrib}
def cp(x):return copy.deepcopy(x)
def q(root,n):x=root.find(n);assert x is not None,n;return x
def geo(x):return attr(x,('x','y','width','height','cell_width','cell_height','rows_num','cols_num','indent','stretch','vertical'))
def intv(x,k):return int(float(x.attrib[k]))
def native_fallback(n):
 f=C/n
 if n.startswith('car_panel') and not f.exists():f=C/('car_panel.xml' if n=='car_panel_1024x768.xml' else 'car_panel_16.xml')
 if n.endswith('_21.xml'):f=C/n.replace('_21.xml','_16.xml')
 assert f.is_file();x,stats=parse(f.read_bytes());return x,{'path':str(f),'sha256':H(f.read_bytes())}
def ensure_top(x,active,names,changes):
 for name in names:
  if x.find(name)is None:
   x.append(cp(q(active,name)));changes.append('native-required structural fallback '+name)
slotmap={1:'dragdrop_knife',2:'dragdrop_pistol',3:'dragdrop_automatic',5:'dragdrop_apparatus',7:'dragdrop_outfit',9:'dragdrop_detector_arts',12:'dragdrop_detector_anoms',13:'dragdrop_pnv',14:'dragdrop_shotgun',15:'dragdrop_biodev'}
inames=('burn_immunity','shock_immunity','chemical_burn_immunity','radiation_immunity','telepatic_immunity','wound_immunity','fire_wound_immunity','strike_immunity','explosion_immunity')
for kind,profile in profile_pairs:
 assets=j['profiles'][kind][profile]['assets']
 for rel,rec in sorted(assets.items()):
  if not rel.startswith('config/ui/') or not rel.endswith('.xml'):continue
  name=Path(rel).name;path=G/kind/profile/rel;raw=path.read_bytes();assert H(raw)==rec['sha256'] and len(raw)==rec['bytes']
  x,stats=parse(raw);changes=[];geometry={};required=[];fallbacks=[];original=x
  if stats['legacy_joined_attr_space_inserted']:assert kind=='huds' and profile=='advancer',(profile,name,stats)
  if kind=='inventory':
   active,fr=native_fallback(name);fallbacks.append(fr)
   original_geometry={tag:geo(q(x,tag))for tag in list(slotmap.values())+['dragdrop_bag','dragdrop_belt','bag_static','back','outfit_info']+['dragdrop_quick'+str(i) for i in range(5)]}
   # Original named physical controls retained as authored; the native index container is extra schema only.
   assert x.find('inventory_slot_wnd')is None
   slotroot=ET.Element('inventory_slot_wnd');current=q(active,'inventory_slot_wnd').findall('slot');assert len(current)==15
   for idx in range(1,16):
    s=ET.SubElement(slotroot,'slot')
    if idx not in slotmap:assert current[idx-1].find('slot_dragdrop')is None;continue
    a=q(x,slotmap[idx]);b=cp(a);b.tag='slot_dragdrop'
    base=q(current[idx-1],'slot_dragdrop')
    # IX consumes condition_progress_bar, not legacy show_condition_bar; retain source attr as documentation.
    if 'show_condition_bar' in a.attrib:b.set('condition_progress_bar',a.attrib['show_condition_bar'])
    elif 'condition_progress_bar' in base.attrib:b.set('condition_progress_bar',base.attrib['condition_progress_bar'])
    # preserve necessary existing native non-geometry flags including full-scale outfit.
    for k in ('custom_placement','use_full_scale_icon','full_scale_animation'):
     if k in base.attrib and k not in b.attrib:b.set(k,base.attrib[k])
    assert geo(b)==geo(a),(profile,name,idx)
    assert intv(b,'cell_width')>0 and intv(b,'cell_height')>0 and intv(b,'rows_num')>0 and intv(b,'cols_num')>0
    s.append(b)
   x.append(slotroot);changes.append('native indexed 15 physical slots; 10 cloned authored named geometry, 5 empty; physical ID order preserved, original named controls unchanged')
   ensure_top(x,active,['item_colors','gamepad_legend','ui_c_navi_inventory'],changes)
   # Original bag coordinates are local to bag_static in UIInventoryWnd: native parent relationship retained.
   bag=q(x,'dragdrop_bag');assert intv(bag,'rows_num')>0 and intv(bag,'cols_num')>0 and bag.get('unlimited')=='1' and bag.get('group_similar')=='1'
   if 'show_condition_bar' in bag.attrib:bag.set('condition_progress_bar',bag.get('show_condition_bar'));changes.append('bag condition_progress_bar alias of authored show_condition_bar')
   belt=q(x,'dragdrop_belt');assert intv(belt,'rows_num')*intv(belt,'cols_num')==14
   for i in range(5):
    qk=q(x,'dragdrop_quick'+str(i));assert intv(qk,'rows_num')==2 and intv(qk,'cols_num')==2
    if 'custom_placement' not in qk.attrib:qk.set('custom_placement','0')
    if 'group_similar' not in qk.attrib:qk.set('group_similar','0')
   changes.append('five original quick reference grids with existing native no-custom-placement/no-grouping flags, 14 belt cells')
   # Native UIOutfitInfo plain compatibility requires actual scroll_view list and nine native row XML nodes.
   outfit=q(x,'outfit_info');legacy=q(outfit,'immunities_list');fallback=q(active,'outfit_info')
   assert outfit.find('scroll_view')is None;sc=cp(q(fallback,'scroll_view'))
   for k in ('x','y','width','height','always_show_scroll'):
    if k in legacy.attrib:sc.set(k,legacy.attrib[k])
   sc.set('vert_interval','1');outfit.append(sc)
   # Native UIOutfitInfo InitPlain uses actual static_<hit> rows (icon and combined label), not old four-column class.
   stat=legacy.findall('static');assert len(stat)>=2
   for name_ in inames:
    t=cp(q(fallback,'static_'+name_));t.set('x',stat[0].get('x','0'));t.set('y',stat[0].get('y','0'));t.set('width',stat[0].get('width'));t.set('height',stat[0].get('height'));t.set('stretch','1')
    textnode=t.find('text');assert textnode is not None;origtext=q(stat[1],'text')
    for key in ('font','vert_align','align','r','g','b','a','complex_mode'):
     if key in origtext.attrib:textnode.set(key,origtext.attrib[key])
    textnode.set('x',str(intv(stat[1],'x')+int(float(origtext.get('x','0')))));textnode.set('y',origtext.get('y','0'))
    # Original exact icon descriptor follows the authored list icon names; source active fallback uses same references.
    ico=q(legacy,'icons').find(name_.removesuffix('_immunity'));assert ico is not None and ico.text.strip()==q(t,'texture').text.strip()
    outfit.append(t)
   changes.append('native-only outfit scroll_view from original list bounds; nine existing native plain rows mapped original icon/label geometry. Does not recreate original four independent value/modifier columns or exact legacy outfit subimage; explicit runtime limitation.')
   for tag,a in original_geometry.items():assert geo(q(x,tag))==a
   required=['item_colors','properties_box','main','gamepad_legend','belt_slots','back','bottom_static','inventory_slot_wnd','dragdrop_bag','dragdrop_belt','bag_static','money_static','descr_static','character_frame_window','progress_background','progress_back_rank','progress_bar_health','progress_bar_psy','progress_bar_radiation','progress_bar_rank','static_personal','outfit_info','outfit_info/scroll_view','rank','rank/pic','time_static','time_static_str','exit_button','ui_c_navi_inventory']+['dragdrop_quick'+str(i) for i in range(5)]
   for req in required:q(x,req)
   geometry={'physical_slot_mapping':{str(k):{'source_name':v,'geometry':geo(q(x,v))}for k,v in slotmap.items()},'native_container_count':len(slotroot.findall('slot')),'active_physical_slot_count':sum(s.find('slot_dragdrop') is not None for s in slotroot),'empty_physical_slots':[i for i in range(1,16) if i not in slotmap],'bag_parent':geo(q(x,'bag_static')),'bag_local':geo(bag),'bag_absolute':{'x':float(q(x,'bag_static').get('x'))+float(bag.get('x')),'y':float(q(x,'bag_static').get('y'))+float(bag.get('y'))},'belt':geo(belt),'quick':[geo(q(x,'dragdrop_quick'+str(i)))for i in range(5)],'back_geometry':geo(q(x,'back')),'back_logical_texture':q(q(x,'back'),'texture').text.strip(),'back_texture_rect':q(q(x,'back'),'texture').attrib,'outfit_immunity_list':geo(legacy),'outfit_native_scroll':geo(sc)}
  elif name.startswith('maingame') and 'pda_msg' not in name:
   qpanel=q(x,'quickslots_panel');assert qpanel.get('vertical') in ('false','0') and qpanel.get('icons_align_horizontal')=='c'
   pgeo=geo(qpanel);slot=q(qpanel,'slot');assert slot.find('label_key') is not None and slot.find('label_count') is not None and q(slot,'texture').text.strip()=='ui_frame_qs'
   p2=cp(qpanel);p2.tag='op22_quickslots_panel';s2=q(p2,'slot')
   # Native InitOp22QuickHud sets final frame size to cell dims; give these valid initial sizes instead of legacy dummy1.
   s2.set('width',p2.get('cell_width'));s2.set('height',p2.get('cell_height'))
   # Original engine created icon automatically; IX requires explicit child, using existing native margin/cell centering.
   cw,ch=intv(p2,'cell_width'),intv(p2,'cell_height');icon=ET.Element('icon',{'x':'4','y':'7','width':str(cw-8),'height':str(ch-14),'stretch':'1'});s2.insert(1,icon)
   # Keep original width/x and legacy alignment. Native renderer must allow centered overflow of 8 logical px (5 cells + 4 indent), as agreed with bridge owner.
   i=list(x).index(qpanel);x.remove(qpanel);x.insert(i,p2)
   assert geo(p2)==pgeo;total=cw*5+intv(p2,'indent')*4;pw=intv(p2,'width');assert total-pw==8
   changes.append('quickslots_panel renamed op22_quickslots_panel; preserve exact original origin, width, height, indent, cell sizes and label geometry. Explicit native icon child, frame initial size cell size (original dummy1); 8px total center overflow preserved; native profile-gated renderer acceptance required, no widened artificial layout.')
   required=['speech_menu','static_health','static_armor','static_weapon','static_ammo','static_wpn_icon','car_panel','static_pda_online','quick_info','icons_scroll_view','weapon_jammed_static','radiation_static','wound_static','starvation_static','psy_health_static','invincible_static','can_sleep_static','artefact_static','flashing_icons','pick_up_item','artefact_panel','new_contact_snd','op22_quickslots_panel/slot/icon','op22_quickslots_panel/slot/label_key','op22_quickslots_panel/slot/label_count']
   for req in required:q(x,req)
   geometry={'quick_panel':geo(p2),'required_total_width':total,'authored_width':pw,'required_native_center_offset_when_all5':(pw-total)/2,'labels':{k:geo(q(s2,k))for k in ['label_key','label_count']},'hud_time':geo(q(x,'static_hud_time')),'radiation':geo(q(x,'static_radiation')),'weapon_panel':geo(q(x,'static_weapon')),'pda':geo(q(x,'static_pda_online')),'artefact_panel':geo(q(x,'artefact_panel'))}
  elif name.startswith('car_panel'):
   # Native CUICarPanel requires wrapper and additional widgets not present in legacy skin. Keep exact source health geometry; native-only fuel/lamp/speed fallback definitions retained.
   active,fr=native_fallback(name);fallbacks.append(fr);base=q(active,'car_panel')
   health=q(x,'car_health_static');progress=q(x,'car_health_progress_bar');parent=cp(base);car=q(parent,'car_static');idx=list(parent).index(car);parent.remove(car);c2=cp(health);c2.tag='car_static';parent.insert(idx,c2);pb=q(parent,'car_health_progress_bar');idx=list(parent).index(pb);parent.remove(pb);parent.insert(idx,cp(progress))
   x.append(parent);required=['car_panel/car_static','car_panel/car_health_progress_bar','car_panel/car_fuel_progress_bar','car_panel/car_speed_mode','car_panel/car_engine_lamp/on','car_panel/car_engine_lamp/off','car_panel/car_light_lamp/on','car_panel/car_light_lamp/off']
   for req in required:q(x,req)
   assert geo(q(x,'car_panel/car_static'))==geo(health) and geo(q(x,'car_panel/car_health_progress_bar'))==geo(progress)
   changes.append('native car_panel wrapper with authored health base+bar geometry exactly copied; native-only fuel/lamp/speed fallbacks retained from current compatible XML, no exact vehicle visual parity claim')
   geometry={'car_health_static':geo(health),'car_health_progress_bar':geo(progress)}
  elif name=='ui_hud.xml':
   # Strict descriptor retains original logical file_name and every texture ID/rectangle exactly.
   required=['file_name'];q(x,'file_name');geometry={'logical_file_name':q(x,'file_name').text.strip(),'texture_count':len(x.findall('texture'))}
  elif name.startswith('messages_window'):
   required=['sp_log_list'];q(x,'sp_log_list');geometry={'single_player_log':geo(q(x,'sp_log_list'))}
  elif name.startswith('zone_map'):
   required=['minimap/level_frame','minimap/background','minimap/background/dist_text','minimap/compass','minimap/center']
   for req in required:q(x,req)
   geometry={k:geo(q(x,k))for k in required}
  # No original source edits, all output strict UTF8 normalized.
  outrel=f'ui/op22_profiles/{kind}/{profile}/{name}';b=dump(x);files[outrel]=b
  records.append({'kind':kind,'profile':profile,'source':path.relative_to(D).as_posix(),'source_sha256':H(raw),'source_bytes':len(raw),'target':outrel,'target_sha256':H(b),'target_bytes':len(b),'normalization':stats,'native_schema_adaptations':changes,'native_fallbacks':fallbacks,'required_paths_verified':required,'geometry':geometry})
# Verify exact source hash set/strict XML roundtrip, descriptors map only logical original names.
assert len(records)==len(files)
assert sum(x['kind']=='huds' for x in records)==320 and sum(x['kind']=='inventory' for x in records)==39
assert sum(1 for x in records if x['normalization']['legacy_joined_attr_space_inserted'])==4
for row in records:
 assert H((D/row['source']).read_bytes())==row['source_sha256'];x=ET.fromstring(files[row['target']])
 for req in row['required_paths_verified']:q(x,req)
catalog_summary={}
for kind,name in profile_pairs:
 assets=j['profiles'][kind][name]['assets'];rows=[r for r in records if r['kind']==kind and r['profile']==name];tex=[]
 for rel,rec in assets.items():
  raw=(G/kind/name/rel).read_bytes();assert H(raw)==rec['sha256'] and len(raw)==rec['bytes'],(kind,name,rel)
  if rel.startswith('textures/'):tex.append(rel)
 summary={'profile':name,'xml_count':len(rows),'verified_original_assets':len(assets),'verified_original_texture_paths':tex,'strict_data_only':True,'native_roster_qualified':False}
 if kind=='inventory':
  summary['family']=('default' if name=='default' or name.startswith('default_') else name.rsplit('_',1)[0]);summary['skin_tone']=('dark' if name=='default' else name.rsplit('_',1)[-1]);summary['authored_variants']={Path(r['target']).name:{'bag_parent':r['geometry']['bag_parent'],'bag_local':r['geometry']['bag_local'],'belt':r['geometry']['belt'],'back_texture':r['geometry']['back_logical_texture']} for r in rows}
 else:
  summary['exact_quick_width_center_offsets']={Path(r['target']).name:{'width':r['geometry']['authored_width'],'total':r['geometry']['required_total_width'],'center_offset':r['geometry']['required_native_center_offset_when_all5']} for r in rows if 'authored_width' in r['geometry']};summary['logical_hud_atlas']=[r['geometry'] for r in rows if Path(r['target']).name=='ui_hud.xml'];summary['messages_window_sp_variants']=[Path(r['target']).name for r in rows if Path(r['target']).name.startswith('messages_window')]
 catalog_summary[kind+'/'+name]=summary
P.mkdir()
for name,b in files.items():
 path=P/name;path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(b);assert H(path.read_bytes())==H(b)
manifest={'status':'PENDING_EXTENSION_DATA_ONLY_STRICT_ORIGINAL_PROFILE_GEOMETRY_NOT_RUNTIME_SUPPORTED_NO_STAGE_LAUNCH','source_reference_sha256':H(ref.read_bytes()),'source_normal_configs':'_op22_wave28_normal_configs_a01','effective_original_default':{'huds':'default_hud','inventory':'default_medium'},'data_normalized_profiles':profile_set,'priority_manifest_immutable_sha256':H(priority.read_bytes()),'production_roster_activation':False,'strict_xml_count':len(records),'combined_priority_plus_extension_xml_count':len(records)+45,'profile_family_geometry_summary':catalog_summary,'verified_original_assets_extension':sum(v['verified_original_assets'] for v in catalog_summary.values()),'native_roster_activation':False,'files':records,'critical_native_requirements':{'quick_hud_original_width_exact':'all profiles preserve exact original width; native renderer must allow total width+8 centered overflow only under original profile gate. Existing width guard otherwise rejects. No geometry widening.','native_ui_texture_descriptor':'logical file_name and descriptor rectangles remain authored; manager/VFS must map matching original profile DDS, not base atlas. Original inventory direct texture references preserved; profile-aware mapping necessary.','native_inventory_slots':'15 actual indexes, 10 lists (1/2/3/5/7/9/12/13/14/15), five empty, 14 belt, five quick refs; original geometry and bag parent local semantics preserved. Existing native required structural nodes/condition attrs only.','native_outfit_info':'original list bounds preserved, compatibility rows use native combined text rather than exact four original columns. Do not claim exact outfit data rendering/subimage.','native_car_panel':'native-only extra widgets copied from current compatible XML; original health geometry exact, vehicle full visual parity not tested. Oracle_new extra car panel 1024x768/16x10/16x9 use matching base/wide native structural fallback.','native_messages_window':'cop_v2 and serafim retain exact authored sp_log_list geometry and source-specific variants; native SP reads this node. MP not qualified.','legacy_hud_widgets':'raw authored clock/radiation/exo/etc geometry present; current native consumer support is separate; do not claim all rendered from data-only.'},
 'asset_texture_expected':{f'{kind}/{name}':{rel:r for rel,r in j['profiles'][kind][name]['assets'].items() if rel.startswith('textures/') }for kind,name in profile_pairs},
 'native_source_anchors':['UIInventoryWnd.cpp: UI bag attach parent/InitSlots/Op22InitQuickSlots','UIActorMenuBase.cpp:131-210, physical slot index i-1 maps native i','UIHelperGame.cpp:31-88, condition_progress_bar/actual bag/belt/grid flags','UIOutfitInfo.cpp:186-228 required native scroll and plain rows','UIMainIngameWnd.cpp:1952-1998 required quick panel, 5 entries size/cell/indent','UIMainIngameWnd.cpp:2020-2086 center reflow; original width+8 conflict requires native bridge gate','UICarPanel.cpp:12-39 mandatory wrapper/health/fuel/lamp/speed','UIMessagesWindow.cpp:61-81 original single-player sp_log_list preserved exactly'],
 'limits':['No native binaries, scripts, original files, normal profile or game runtime changed.','No claim original full UI functionality or exact runtime appearance before native profile bridge and visible actual tests.','Remaining 29 profile geometries are strict data only, not added to native roster; first four candidate runtime priority remains immutable. No pretend profile discovery.']}
out=P/'UI_GEOMETRY_EXTENSION_DATA_MANIFEST.json';out.write_bytes(json.dumps(manifest,ensure_ascii=True,indent=2).encode()+b'\n')
print(json.dumps({'manifest':str(out),'sha256':H(out.read_bytes()),'profiles':manifest['data_normalized_profiles'],'strict_xml_count':len(records),'hud_count':sum(x['kind']=='huds' for x in records),'inventory_count':sum(x['kind']=='inventory' for x in records),'source_exact':True,'verified_original_source_asset_count':manifest['verified_original_assets_extension'],'production_roster_activation':False,'native_bridge_required':True,'game_stage':False},indent=2))

