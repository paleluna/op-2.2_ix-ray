from pathlib import Path
import hashlib,json,re,xml.etree.ElementTree as ET,ctypes,os
R=Path('C:/git/op-2.2_ix-ray');D=Path('C:/project/\u041e\u041f-2.2. dev');P=R/'pending-candidates/wave29-full-roster-qualification-plan';F=R/'pending-candidates/wave29-original-ui-full33-bridge-source-v2';V5=R/'pending-candidates/wave29-p0-v5-original-ui-regression-pending';I=P/'FULL33_ALL16_SOURCE_ONLY_FIXTURE_INDEX.json';M=P/'ORIGINAL_PROFILE_33_EXPECTED_NATIVE_MATRIX.json';T=P/'FULL33_NATIVE_SEQUENTIAL_CASES_PENDING.json'
h=lambda b:hashlib.sha256(b).hexdigest();fh=lambda p:h(p.read_bytes());j=lambda p:json.loads(p.read_text(encoding='utf-8'));idx=j(I);fm=j(F/'manifest.sealed.json');matrix=j(M);cases=j(T);v5=j(V5/'manifest.sealed.json');old=v5['aliases']['warm_cold']
assert fh(I)=='d6772545b9371e351f337fd4224888472e0cbd07bffc7a909dd22ed736a04a0f' and fh(M)=='a2b544c1149d51fd3f0bc06517b44fddadb4ebf971c96d299b498d959cd70a8c' and fh(T)==idx['source_machine_cases_sha256'] and fh(F/'manifest.sealed.json')==idx['full33_source_seal'] and len(idx['cases'])==16
for n,x in idx['generator_hashes'].items():assert fh(P/n)==x
PFS={(x['kind'],x['profile']):x for x in matrix['profiles']};machine={x['case_id']:x for x in cases['cases']};tree=lambda p:{x.relative_to(p).as_posix():fh(x) for x in p.rglob('*') if x.is_file()};canon=lambda d:h(json.dumps(dict(sorted(d.items())),ensure_ascii=False,separators=(',',':')).encode());st0=tree(D/'_op22_wave29_p1_ui_normal_scripts_a01');ct0=tree(D/'_op22_wave29_p1_ui_normal_configs_a01');assert (len(st0),canon(st0))==(704,'854422f2adef74a2d2db0a350abfa877688e379601228238ed9d01c9eb221068');assert (len(ct0),canon(ct0))==(5319,fm['config']['source_P1_tree_sha256'])
for n,x in fm['config']['added_356'].items():assert n not in ct0 and fh(R/x['payload'])==x['sha256'];ct0[n]=x['sha256']
ct0['system.ltx']=fh(R/fm['config']['system']['payload']);assert (len(ct0),canon(ct0))==(5675,fm['config']['target_tree_sha256']);B=D/'bin_ixray_wave29_full33_ui_profiles_v2_candidate_a01';os.add_dll_directory(str(B));dll=ctypes.CDLL(str(B/'lua51.dll'));dll.luaL_newstate.restype=ctypes.c_void_p;dll.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];dll.lua_close.argtypes=[ctypes.c_void_p];dll.luaL_openlibs.argtypes=[ctypes.c_void_p];dll.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];dll.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];dll.lua_tolstring.restype=ctypes.c_char_p
seed_path=Path(v5['seed']['source']);seedhash=fh(seed_path);assert seedhash=='88b691d1b99f849283d31b03549ccd0803f154fef389a941bb109a08128081b9';print('source trees, seed, index hashes independently exact',flush=True)
def lua(v):
 if isinstance(v,str):return json.dumps(v,ensure_ascii=True)
 if isinstance(v,(int,float)):return str(v)
 if isinstance(v,(list,tuple)):return '{'+','.join(lua(x) for x in v)+'}'
 if isinstance(v,dict):return '{'+','.join('['+lua(k)+']='+lua(x) for k,x in sorted(v.items()))+'}'
 raise TypeError(v)
def normalized_controller(lines):return [re.sub(r'f33\d\d','f33XX',x) for x in lines if not x.startswith(('local CASE_ID','local BASE_H','local HUD_ATLAS','local INV_BAG'))]
base_controller=normalized_controller((R/'pending-candidates/wave29-full33-f3301-source-only/op22_uiprofile_p0.script').read_text(encoding='ascii').splitlines());unique_aliases=set();target_h=set();target_i=set();totalbytes=0;rows=0;zeros=0;oobs=0;messages=0;results=[]
for entry in idx['cases']:
 case=entry['case'];E=machine[case];p=R/entry['manifest'];O=p.parent;x=j(p);assert fh(p)==entry['sha256'];assert x['case']==case and x['target_pair']==entry['target_pair']==[E['hud'],E['inventory']] and x['baseline_pair']==E['warm_baseline'];assert x['aliases']==entry['aliases'];assert set(x['aliases'].values()).isdisjoint(unique_aliases);unique_aliases.update(x['aliases'].values());assert x['target_scripts']==entry['scripts'] and x['target_config']==entry['config'];assert x['matrix_sha256']==fh(M) and x['case_machine_sha256']==fh(T) and x['source_exact_full33_seal_sha256']==fh(F/'manifest.sealed.json')
 assert len(x['payloads'])==entry['payload_count'];bytecount=0
 for n,m in x['payloads'].items():q=O/n;assert fh(q)==m['sha256'] and q.stat().st_size==m['bytes'],(case,n);bytecount+=m['bytes']
 totalbytes+=bytecount;st=dict(st0);ct=dict(ct0);aliases=x['aliases']
 for rec in x['script_delta']:
  n=rec['payload'];b=(O/n).read_bytes();assert st.get(rec['target'])==rec['pre_sha256'] and h(b)==rec['post_sha256'];st[rec['target']]=h(b)
  if n=='op22_a24b_autopause.script':
   rev=b
   for k in ('app','scripts','configs'):rev=rev.replace(aliases[k].encode(),old[k].encode())
   assert rev==(V5/n).read_bytes(),(case,n)
  elif n!='op22_uiprofile_p0.script':assert b==(V5/n).read_bytes(),(case,n)
 assert (len(st),canon(st))==(706,x['target_scripts']['canonical_sha256'])
 for rec in x['metadata_delta']:
  t=rec['target'];n=t.split('/')[-2];variant=t.split('/')[-1];ref=PFS['inventory',n]['xml_hashes'][variant];before=(R/ref['path']).read_bytes();b=(O/rec['payload']).read_bytes();assert h(before)==rec['pre_sha256']==ct[t] and h(b)==rec['post_sha256'];rev=b
  for tag,name in {'main':'op22_p0_inv_'+n,'bag_static':'op22_p0_bag_'+n,'back':'op22_f33_back_'+n}.items():
   child=b'<window_name>'+name.encode()+b'</window_name>';assert rev.count(child)==1
   if re.search(rb'<'+tag.encode()+rb'(?=[ >])[^>]*?/>',before):rev=re.sub(rb'(<'+tag.encode()+rb'(?=[ >])[^>]*?)>'+re.escape(child)+rb'</'+tag.encode()+rb'>',rb'\1/>',rev,count=1)
   else:rev=rev.replace(child,b'',1)
  assert rev==before and rec['name_only'];root=ET.fromstring(b);ct[t]=h(b)
 assert len(x['metadata_delta'])==entry['metadata_count'] and (len(ct),canon(ct))==(5675,x['target_config']['canonical_sha256'])
 fs=(O/aliases['fsgame']).read_bytes();rev=fs
 for k in ('app','scripts','configs'):rev=rev.replace(aliases[k].encode(),old[k].encode())
 assert rev==(V5/old['fsgame']).read_bytes();assert (O/'user.ltx.seed').read_bytes()==(V5/'user.ltx.seed').read_bytes();assert Path(x['seed']['source']).resolve()==seed_path.resolve() and x['seed']['sha256']==seedhash and x['native_prior_parser_real_seed']['status'].startswith('PASS_') and x['native_prior_parser_real_seed']['seed']['sha256']==seedhash
 lines=(O/'op22_uiprofile_p0.script').read_text(encoding='ascii').splitlines();assert normalized_controller(lines)==base_controller,case;assert f'local APP="{aliases["app"]}"' in lines and f'local SCRIPTS="{aliases["scripts"]}"' in lines and f'local CONFIG="{aliases["configs"]}"' in lines
 H0,I0=x['baseline_pair'];H1,I1=x['target_pair'];target_h.add(H1);target_i.add(I1);assert 'local CASE_ID='+lua(case) in lines and 'local BASE_H,BASE_I,TARGET_H,TARGET_I='+','.join(lua(q) for q in (H0,I0,H1,I1)) in lines;assert 'local ROSTER_H,ROSTER_I='+lua(fm['roster']['huds'])+','+lua(fm['roster']['inventory']) in lines
 ar={k:PFS['huds',k]['atlas']['all_original_rects'] for k in (H0,H1)};counts={k:PFS['huds',k]['atlas']['id_count'] for k in (H0,H1)};paths={k:PFS['huds',k]['atlas']['actual_expected_unique'].lower() for k in (H0,H1)};assert 'local HUD_ATLAS,HUD_COUNT,HUD_PATH='+lua(ar)+','+lua(counts)+','+lua(paths) in lines;assert counts==entry['native_atlas_counts']==x['native_visual_protocol']['atlas_count'];assert all(len(ar[k])==counts[k] for k in ar);rows+=sum(counts.values());A=PFS['huds',H1]['atlas'];assert [z['id'] for z in A['zero_placeholders']]==entry['zero_region_ids'] and [z['id'] for z in A['positive_out_of_bounds']]==entry['oob_ids'];zeros+=len(entry['zero_region_ids']);oobs+=len(entry['oob_ids']);assert E['messages_window']==entry['cold_message_window']==x['native_visual_protocol'].get('cold_message_window_expected');messages+=int(E['messages_window'] is not None)
 bag={};back={};preview={}
 for n in set((I0,I1)):
  a=PFS['inventory',n]['aspect_expected']['1920x1080'];bag[n]=a['bag_parent_rect_virtual'];b=a['back_texture_rect'];back[n]=[float(b['x']),float(b['y']),float(b['x'])+float(b['width']),float(b['y'])+float(b['height'])];asset=D/'gamedata/skins_ui'/(a['back_actual_expected_unique'].removeprefix('op22_skin/')+'.dds');assert fh(asset)==a['back_original_dds_sha256']
 for k,n in [('huds',H0),('huds',H1),('inventory',I0),('inventory',I1)]:
  a=PFS[k,n]['original_preview'];suffix=Path(a['image']).stem.lower() if k=='huds' else 'preview';preview[n]=f'op22_skin/{k}/{n}/{suffix}';asset=D/'gamedata/skins_ui'/k/n/((a['image'] if k=='huds' else 'preview.dds'));assert fh(asset)==a['image_sha256']
 for n in (H0,H1):
  a=PFS['huds',n]['atlas'];asset=D/'gamedata/skins_ui'/(a['actual_expected_unique'].removeprefix('op22_skin/')+'.dds');assert fh(asset)==a['original_dds_sha256']
 assert 'local INV_BAG,INV_BACK,PREVIEW_PATH='+lua(bag)+','+lua(back)+','+lua(preview) in lines
 count=0;model=0
 for n in x['payloads']:
  if not(n.endswith('.script') or n.endswith('.lua')):continue
  b=(O/n).read_bytes();L=dll.luaL_newstate();dll.luaL_openlibs(L);rc=dll.luaL_loadbuffer(L,b,len(b),n.encode());err=dll.lua_tolstring(L,-1,None) if rc else None;assert rc==0,(case,n,err);count+=1
  if n.endswith('_extracted_model.lua'):
   rc=dll.lua_pcall(L,0,0,0);err=dll.lua_tolstring(L,-1,None) if rc else None;assert rc==0,(case,n,err);model+=1
  dll.lua_close(L)
 assert count==10 and model==1;results.append({'case':case,'manifest_sha256':entry['sha256'],'payloads':len(x['payloads']),'payload_bytes':bytecount,'scripts':x['target_scripts'],'config':x['target_config'],'hud_atlas_regions':counts,'zero':entry['zero_region_ids'],'oob':entry['oob_ids'],'message_cold':bool(E['messages_window']),'same_original_callback_postimages_and_controller_except_case_data':True,'exact_source_xml_reverse':True,'actual_lua_syntax':count,'actual_extracted_model_pass':model});print(case,'PASS',H1,I1,'atlas',counts[H1],'metadata',len(x['metadata_delta']),flush=True)
assert len(target_h)==16 and len(target_i-{'default_medium','project_x_medium','default'})==12 and zeros==34 and oobs==1 and messages==2 and totalbytes==idx['coverage']['case_payload_bytes_total'];print('ALL PASS',len(results),'payloadbytes',totalbytes,'rows including baseline',rows,'unique target HUD',len(target_h),'zero',zeros,'oob',oobs,'messages',messages,flush=True)
receipt={'status':'PASS_ALL16_SOURCE_ONLY_INDEPENDENT_EXACT_REVIEW_NOT_ACTUAL_RUNTIME','index_sha256':fh(I),'full33_source_sha256':fh(F/'manifest.sealed.json'),'matrix_sha256':fh(M),'case_machine_sha256':fh(T),'genuine_seed_sha256':seedhash,'source_script_tree_sha256':canon(st0),'source_full33_config_tree_sha256':canon(ct0),'case_count':16,'payload_bytes':totalbytes,'all16_controller_logic_same_except_case_data_and_aliases':True,'actual_native_lua_DLL_sha256':fh(B/'lua51.dll'),'atlas_native_expected_rows_including_baseline':rows,'all34_zero_and_one_OOB_exact':True,'cold_message_cases':messages,'results':results,'scope':'All source-only fixture contracts; no game run/visual/raw final claim. Pilot actual independent and per-case stage binds still required.'};o=P/'ALL16_SOURCE_ONLY_INDEPENDENT_REVIEW_VERIFIED.json';assert not o.exists();o.write_bytes(json.dumps(receipt,ensure_ascii=True,indent=2).encode()+b'\n');print('RECEIPT',fh(o),flush=True)
