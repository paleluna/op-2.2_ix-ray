#!/usr/bin/env python3
"""Strict Wave13 intended-route read-only gate: source, staged PE/PDB, native v137 actual proof, live paired assets."""
from pathlib import Path
import hashlib,json,re,sys
H=Path(__file__).resolve().parent; R=H.parent.parent
BIN='bin_ixray_wave13'; PATCH_GROUP='wave13-frozen89-native-patch-groups-v137-grid-condition-release'; COMMIT='ebfe2458295a73b4e3e1c011576a5f621f629ce4'
SCHEMA='ed00c47735ec6d62f46c8b513766305cfd4183c0f229bab5114585c53107aab8'; OLD_SCHEMA='a47644b53fd21bd27ad23c2877f0458e63b3e03d82615f1ebf28016efead1409'; SCHEMA_PATCH='c9431c4128b9138faab3fa080de98c3b94f1862bd58738dba0ea808818a194c8'; CSE_SEED='b6843c80f6e7a7ecfb85e5d7b88b87631156fc9b215ae95391beb707713eeaa0'
CSE_EVIDENCE_SHA='4f199082396c23e691bbf4ffd5e3376332c5c0722c5dd5165979d1b41c8e9d76'; CSE_STATUS='ACTUAL_V137_ITEM_FIELDS_CREATE_RESAVE_RELOAD_PASS_EXPOSURE_AND_RESTRICTIONS_SEPARATELY_CLASSIFIED'; CSE_EXPOSURE='INCONCLUSIVE_ACTOR_EXPOSURE'; CSE_RESTRICTOR='PARTIAL_CLIENT_SPAWN_SNAPSHOT_STALE_AUTHORITATIVE_CSE_CLEAN'
CHAIN='8bba4ebba74f1737f0a4773c8259d3f9b420ce7e17a9cf35adfd19e1fbb24f95'
ASSETS={'scripts/level_weathers.script':'c71a501f8cb343b2c36f4f7b4fc2b00dde72b1998d64a5ce752f3dd8f481455e','shaders/r2/combine_1.ps.hlsl':'d229e537e1234f4093bd8ea8c412cc3e725530efdb9162ac8435dda819a820c6','shaders/r2/hmodel.hlsli':'c19dde77ee8efab069a6764494271f764b558009f7394fcd9525597b0ddcd0be','configs/engine_external.ltx':'19b9f171eb28e90272b56e8ab10b0ff83f9794402c321ce0768d3a054903abe7','configs/ui/inventory.xml':'987bd1d248d60017a36c40bc2e9e87cc05ce07b71ec079aeaa0d19e2ed586bf8','configs/ui/inventory_new.xml':'01f86ee0861dcac8085f7706ccbd36852b6a51cbec3cf07452b400be14bb6ab2','configs/ui/inventory_new_16.xml':'e070d64a2971b88698598b1c5f560d807daA0c30e509d812592d291eb62da402'.lower(),'configs/ui/inventory_item.xml':'3f15ad2155410490c3f7e4bae563e1f911f35aa364e0248009bf88d3f372da37','configs/ui/inventory_item_16.xml':'d61b7eca34f9354c4f393c42692bc52f73088b0b25023f83cad103e67487593a','configs/misc/items.ltx':'4151dace6568a89e93018e1be7141aa1d2278d67afae72617882829e0f4b32c4','configs/defines.ltx':'acd47113155a97b566a89f15c36534c52849279fa264bf05fdf055d2f7fc8acf','scripts/pda_addons.script':'7e7a8a1d4d44f86de342797e057c39576527615afcf1176faa5280c59740cb1d','scripts/ui/ui_mm_opt_main.script':'dc0e21f800664cba343cb0fbd6bd316c884ea1ff9dfae4e296edd242cf06cbae','scripts/ui/ui_mm_opt_controls.script':'fdf3ec6f1b738853b05d757d44b3e55f245d57b158741c678c97cd46bd41eddd'}
SETTINGS={'renderer':'renderer_r2','vid_mode':'1920x1200','rs_c_gamma':'1.','rs_c_brightness':'1.','rs_c_contrast':'1.','r2_sun':'on','r2_new_autoexposure':'false','r2_new_bloom_tonemap':'false'}
REQUIRED_PE=('xrEngine.exe','xrGame.dll','xrScripts.dll','xrCore.dll','xrEngineCore.dll','xrUI.dll','xrRender_R2.dll'); EXTRA=('lua51.dll','lzo2.dll')
ABSENT_ACTOR_MENU=('actor_menu.xml','actor_menu_16.xml','actor_menu_16x10.xml','actor_menu_21.xml')

def require(ok,msg):
 if not ok:raise ValueError(msg)
def hf(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def readj(p):return json.loads(p.read_bytes())
def inside(p,root):
 q=p.resolve(strict=True);require(q.is_relative_to(root.resolve(strict=True)) and q.is_file(),'unsafe or missing file '+str(p));return q

def verify_pair_sources():
 q=R/'docs/WAVE13_NATIVE_CHAIN_DEPLOYMENT.json';require(hf(q)==CHAIN,'frozen native chain changed; root review needed');m=readj(q);require(m['status']=='verified' and m['source_commit']==COMMIT and m['patch_count']==89 and m['source_file_count']==159,'wrong exact frozen 89-group source chain')
 required={('op22-native-weather-format.patch','src/xrEngine/Environment_misc.cpp'):'ab9c972d277bd5e0b2b541d7d6b3979aab2bc5d5d7371a424ee7e05e1348c0e1',('op22-native-r2-legacy-light.patch','src/Layers/xrRenderPC_R2/r2_rendertarget_phase_combine.cpp'):'c45b589546577a4616e86e488382fe1ab11ea57f8fd75365df645b5e9b07d15a'}
 for (patch,rel),after in required.items():
  hits=[x['after_sha256'] for x in m['steps'] if x['patch']==patch and x['file']==rel];require(hits==[after],'native weather/render pair not integrated');require(hf(R/'.local/ixray-source'/rel)==after,'native paired weather/R2 source differs')
 h=R/'.local/ixray-source/src/xrServerEntities/xrServer_Objects.h';require(re.search(rb'#define SPAWN_VERSION\s+u16\(137\)',h.read_bytes()),'native v137 source not integrated')
 p=R/'pending-candidates/inventory-radiation-wave12';j=readj(p/'GAMEDATA_INVENTORY_RADIATION_V137.json');require(j['files']==[{'file':'gamedata/scripts/m_netpk.script','before_sha256':OLD_SCHEMA,'after_sha256':SCHEMA}] and j['patch_sha256']==SCHEMA_PATCH and hf(p/'op22-gamedata-inventory-radiation-v137.patch')==SCHEMA_PATCH,'paired v137 Lua exact manifest mismatch')
 return {'chain_sha':CHAIN,'patch_groups':89,'source_files':159,'schema_delta_sha':SCHEMA_PATCH,'native_weather_render_source':{rel:h for (p,rel),h in required.items()}}

def settings_exact(p):
 rows={}
 for k in SETTINGS:
  hits=re.findall(r'(?m)^'+re.escape(k)+r'\s+([^\r\n]+)$',p.read_text(encoding='cp1251'));require(hits==[SETTINGS[k]],'not actual approved R2 settings '+k);rows[k]=hits[0]
 return {'sha256':hf(p),'settings':rows}

def assets(dev,clone_scripts=None,clone_configs=None,strict_schema=True):
 root=dev/'gamedata';actual={}
 for name,expected in ASSETS.items():
  p=inside(root/name,root);require(hf(p)==expected,'live paired weather/legacy asset changed '+name);actual[name]=expected
  if clone_scripts is not None and name.startswith('scripts/'):
   require(hf(inside(clone_scripts/name[len('scripts/'):],clone_scripts))==expected,'clone corrected weather changed')
  if clone_configs is not None and name.startswith('configs/'):
   require(hf(inside(clone_configs/name[len('configs/'):],clone_configs))==expected,'clone legacy config changed '+name)
 for folder in (root/'configs/ui',clone_configs/'ui' if clone_configs else None):
  if folder is not None:require(all(not (folder/x).exists() for x in ABSENT_ACTOR_MENU),'unexpected CoP actor menu layout')
 schema=hf(inside(root/'scripts/m_netpk.script',root));
 if strict_schema:require(schema==SCHEMA,'root has not deployed exact actual-v137-verified live Lua ed00')
 else:require(schema in (OLD_SCHEMA,SCHEMA),'unexpected live schema during read-only preflight')
 if clone_scripts is not None:require(hf(inside(clone_scripts/'m_netpk.script',clone_scripts))==SCHEMA==schema,'clone/schema pair changed')
 return {'assets':actual,'live_schema':schema,'legacy_actor_menu_absent':list(ABSENT_ACTOR_MENU),'legacy_layout':'actual previous report84 legacy CUIInventoryWnd, runtime top proof still required','source_settings':settings_exact(inside(dev/'_appdata_ixray_/user.ltx',dev))}

def verify_native(dev,stage,binname=BIN,previous=None,full=True):
 stage=stage.resolve(strict=True);vr=(R/'docs/WAVE13_BUILD_VERIFIED.json').resolve(strict=True);require(stage==(R/'docs/WAVE13_BUILD_STAGE.json').resolve(strict=True) and binname==BIN,'wrong exact Wave13 stage report');m=readj(stage);v=readj(vr)
 require(m['target']=='dev/'+BIN and m['existing_bin_unchanged'] is True and m['build_directory']==v['directory'] and v['build']['status']=='success' and v['build']['patch']==PATCH_GROUP and v['build']['commit']==COMMIT,'not root verified frozen 89-group Wave13 native build')
 d=(dev/BIN).resolve(strict=True);require(d.parent==dev.resolve(strict=True),'unsafe staged native bin');files={x['name']:x for x in m['files']};pairs={x['binary']:x for x in v['verified_module_pdb_pairs']};require(len(files)==m['file_count']==len(m['files']) and set(REQUIRED_PE)==pairs.keys() and set((*REQUIRED_PE,*EXTRA))<=files.keys(),'incomplete Wave13 stage/PE/PDB report')
 stage_sha=hf(stage);verified_sha=hf(vr);out={};stamps={};cvpairs={}
 if previous:require(previous['stage_sha']==stage_sha and previous['verified_sha']==verified_sha,'native stage/build report changed')
 if full:
  sys.path.insert(0,str(R/'tools'));from read_pdb_ids import inspect as inspect_pe;from verify_local_build import pdb_id
 def exact(n):
  f=inside(d/n,d);s=f.stat();x=files[n];require(s.st_size==x['size'],'native stage file size changed '+n);stamp={'size':s.st_size,'mtime_ns':s.st_mtime_ns}
  if full or previous is None:require(hf(f)==x['sha256'],'native stage SHA mismatch '+n)
  else:require(previous['file_stamps'][n]==stamp and previous['files'][n]==x['sha256'],'native stage changed since full verification '+n)
  out[n]=x['sha256'];stamps[n]=stamp;return f
 for n in (*REQUIRED_PE,*EXTRA):exact(n)
 for n in REQUIRED_PE:
  r=pairs[n];require(r['sha256']==files[n]['sha256'] and r['bytes']==files[n]['size'] and len(r['matching_pdbs'])==1,'verified PE mismatch '+n);pr=r['matching_pdbs'][0];p=pr['name'];require(p==n.rsplit('.',1)[0]+'.pdb' and p in files and pr['sha256']==files[p]['sha256'] and pr['bytes']==files[p]['size'],'verified PDB mismatch '+p);pdb=exact(p)
  if full:
   cv=inspect_pe(d/n)['codeview'];require(len(cv)==1 and cv[0]['pdb_name']==p,'actual PE CodeView mismatch '+n);guid,age=pdb_id(pdb);require(guid.lower()==cv[0]['guid'].lower()==pr['guid'].lower() and age==cv[0]['age']==pr['age'],'actual staged PE/PDB GUID/age mismatch '+n)
  else:guid,age=pr['guid'],pr['age'];require(previous['codeview'][n]=={'pdb':p,'guid':guid,'age':age},'PE/PDB verification identity changed')
  cvpairs[n]={'pdb':p,'guid':guid,'age':age}
 result={'bin':BIN,'stage_sha':stage_sha,'verified_sha':verified_sha,'files':out,'file_stamps':stamps,'codeview':cvpairs,'patch':PATCH_GROUP}
 if previous:require(result==previous,'native exact stage evidence differs')
 return result,d/'lua51.dll'

def verify_cse_evidence(dev,proof,native):
 p=inside(proof,dev);require(p.name=='op22_v137_evidence.json' and p.parent.parent==dev.resolve(strict=True) and re.fullmatch(r'_appdata_ixray_v137_[a-z0-9_]{1,24}',p.parent.name),'wrong actual isolated CSE evidence source');m=readj(p)
 require(hf(p)==CSE_EVIDENCE_SHA and m['status']==CSE_STATUS and m['input_sha']==CSE_SEED and m['output_sha']!=CSE_SEED and re.fullmatch(r'[0-9a-f]{64}',m['output_sha']),'actual classified item-schema create/resave/reload gate incomplete')
 ex=m['exposure'];require(ex['status']==CSE_EXPOSURE and ex['reason']=='unsafe_baseline' and ex['actor_setters'] is False and ex['completed_markers']==[] and abs(ex['observed_health']-.0581548)<2e-6 and abs(ex['initial_health']-.0581548)<2e-6 and ex['observed_radiation']==0.0,'unexpected actor-exposure classification; do not claim exposure PASS')
 require(m['restrictor_lifecycle_status']==CSE_RESTRICTOR,'unexpected restrictor classification; do not claim client warning full PASS');revs=m['restrictor_evidence'];dogs=['38145','38147','38148','38150'];rats=['38943','38944','38945'];require(revs['dog_survivors_verified']==dogs and revs['rat_survivors_verified']==rats and revs['actual_target6090_identity']=='esc_zone_radioactive_weak','authoritative restrictor controls missing');require(all(revs['v136'][i]['in']==[778] and revs['v137'][i]['in']==[] and revs['v137'][i]['out']==[] and revs['v136'][i]['name']==revs['v137'][i]['name'] and revs['v137'][i]['present'] for i in dogs) and all(revs['v136'][i]['in']==[6090] and revs['v137'][i]['in']==[6090] and revs['v137'][i]['out']==[] and revs['v136'][i]['name']==revs['v137'][i]['name'] and revs['v137'][i]['present'] for i in rats),'actual saved authoritative vectors differ');require(len(revs['cleanup_logs'])==1 and 'release id=778' in revs['cleanup_logs'][0] and len(revs['missing_logs'])==4 and all('missing_dynamic_id=778' in x for x in revs['missing_logs']),'classified queued client snapshot warnings differ')
 man=inside(p.parent/'op22_v137_manifest.json',p.parent);v=readj(man);expected={'engine_sha':native['files']['xrEngine.exe'],'game_sha':native['files']['xrGame.dll'],'lua_sha':native['files']['lua51.dll'],'lzo_sha':native['files']['lzo2.dll'],'stage_manifest_sha':native['stage_sha'],'build_verification_sha':native['verified_sha']}
 tag=p.parent.name.removeprefix('_appdata_ixray_v137_');require(v['tag']==tag and v['game_root']==str(dev) and v['bin']==BIN and v['build']==expected and v['payload_hashes']['m_netpk.script']==SCHEMA and v['input_sha']==CSE_SEED and re.fullmatch(r'op22_v137_[a-z0-9_]+_output',v['output']),'actual CSE fixture wrong native/schema/input identity')
 save=inside(p.parent/'savedgames'/(v['output']+'.scop'),p.parent);require(hf(save)==m['output_sha'] and hf(inside(p.parent/'savedgames'/(v['input']+'.scop'),p.parent))==CSE_SEED,'actual CSE save evidence changed')
 for kind in ('create','reload'):
  e=m[kind+'_runtime'];rp=inside(Path(e['runtime_report']),R/'.local/reports/runtime');rr=readj(rp);log=inside(rp.with_suffix('.log'),R/'.local/reports/runtime');expected_load=v['input'] if kind=='create' else v['output'];require(rr['bin']==BIN and v['fsgame'] in rr['command'] and expected_load+'/single/alife/load' in rr['command'] and e['source_save']==expected_load and rr['engine_sha256'].lower()==native['files']['xrEngine.exe'] and rr['exit_code']==0 and rr['log_present'] and rr['log_sha256'].lower()==e['log_sha']==hf(log),'actual native CSE '+kind+' report/log/bin/alias mismatch');text=log.read_text(encoding='cp1251',errors='replace');require('* Game '+expected_load+' is successfully loaded' in text and '* Creating new game' not in text,'actual exact CSE '+kind+' load missing')
  probe=inside(p.parent/('op22_v137_'+tag+'_'+kind+'.probe'),p.parent);require(hf(probe)==m[kind+'_probe_sha'],'actual CSE '+kind+' probe changed')
  text=probe.read_text(encoding='ascii');lines=text.splitlines();require('ERROR' not in text,'actual CSE '+kind+' unexpected probe error')
  if kind=='create':
   require(lines.count('V137_CREATE_PASS')==1 and [q for q in lines if 'INCONCLUSIVE' in q]==['EXPOSURE_INCONCLUSIVE reason=unsafe_baseline actual_health=0.0581548 actual_radiation=0.0000000 no_actor_setters=true'] and any(q.startswith('SAME_CALLBACK_SAVE_ENTER battery=2474 condition_client=0.6100000 condition_cse_raw=0.6100000 positive=0.0075000 negative=-0.0125000') for q in lines),'actual item-schema CREATE terminal/isolated exposure classification differs')
  else:require('INCONCLUSIVE' not in text and lines.count('V137_RELOAD_PASS pos=2472 positive=0.0075000 neg=2473 negative=-0.0125000 control=2474 condition=0.6100000 raw_eof=true ruck=true')==1,'actual item-schema RELOAD terminal differs')
 require(abs(m['new_v137']['pos']['radiation']-.0075)<2e-6 and abs(m['new_v137']['neg']['radiation']+.0125)<2e-6 and abs(m['new_v137']['control']['condition']-.61)<2e-6 and abs(m['new_v137']['control']['radiation'])<2e-6 and all(abs(x['radiation'])<2e-6 for x in m['old_v137'].values()),'actual signed per-item value and ordinary condition CSE persistence proof differs')
 # Root deployment binds actual item schema gate and current exact paired UI Lua; do not label unrelated dynamic exposure PASS.
 dep=R/'docs/WAVE13_GAMEDATA_PAIRED_DEPLOYMENT.json';d=readj(dep);require(d['bin']==BIN and d['native_stage_report']=='WAVE13_BUILD_STAGE.json' and d['schema_runtime_evidence_sha256']==CSE_EVIDENCE_SHA,'root paired live deployment evidence missing/mismatched');rows={f['file']:f['sha256'] for x in d['after'] for f in x['files']};require(rows=={'gamedata/scripts/m_netpk.script':SCHEMA,'gamedata/scripts/pda_addons.script':ASSETS['scripts/pda_addons.script'],'gamedata/scripts/ui/ui_mm_opt_main.script':ASSETS['scripts/ui/ui_mm_opt_main.script'],'gamedata/scripts/ui/ui_mm_opt_controls.script':ASSETS['scripts/ui/ui_mm_opt_controls.script']} and all(hf(inside(dev/f,dev))==v for f,v in rows.items()),'actual root paired live Lua deployment differs')
 return {'path':p.relative_to(dev).as_posix(),'sha256':hf(p),'manifest_sha':hf(man),'output_save_sha':m['output_sha'],'status':m['status'],'exposure_status':CSE_EXPOSURE,'restrictor_lifecycle_status':CSE_RESTRICTOR,'authoritative_saved_restrictor_vectors_clean':True,'queued_client_snapshot_warnings_partial':True,'actual_item_fields_create_resave_reload_pass':True,'paired_live_deployment_sha':hf(dep),'paired_schema_sha':SCHEMA,'native_engine_sha':native['files']['xrEngine.exe'],'native_game_sha':native['files']['xrGame.dll']}

if __name__=='__main__':
 import argparse
 q=argparse.ArgumentParser(description=__doc__);q.add_argument('--game-root',type=Path,required=True);a=q.parse_args();dev=a.game_root.resolve(strict=True);require(dev.name.casefold().endswith(' dev'),'DEV only')
 print(json.dumps({'status':'READ_ONLY_PREFLIGHT not runtime authorization','pair_sources':verify_pair_sources(),'asset_prerequisites':assets(dev,strict_schema=False),'stage_report_present':(R/'docs/WAVE13_BUILD_STAGE.json').is_file(),'verified_report_present':(R/'docs/WAVE13_BUILD_VERIFIED.json').is_file()},indent=2));print('Stage + full actual CSE create/resave/reload + exact live ed00 still required before prepare.')
