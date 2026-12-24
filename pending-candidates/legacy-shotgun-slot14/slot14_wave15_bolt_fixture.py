#!/usr/bin/env python3
"""Root-exclusive Wave15 slot14 retry: exact report112 native transient bolt exception and authoritative persistent baseline.
No engine launch or original/live writes. Explicit root stage/build SHA and paired-data mode required.
"""
from pathlib import Path
import argparse,hashlib,importlib.util,json,math,os,re,shutil,struct,subprocess,sys
S=Path(__file__).resolve().parent;R=Path(os.environ.get('OP22_REPO',str(S.parents[1]))).resolve()
def load(n,p):
 spec=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
p=load('slot14_plan_reuse',S/'slot14_fixture_plan.py');h=p.h;v=p.v;hf=h.hashfile;sha=p.sha;require=p.require
SYSTEM='c51d59cabff190899be416dfaefcd06c337fc621f3ee22aa9a6b1577ae523848';SCHEMA='81d29909fbecdc6cabee0b20006425def4c6f7bbe6e2e3dfb957a5d9aa016a3a';COMMIT='ebfe2458295a73b4e3e1c011576a5f621f629ce4';USER=p.USER
PREVIOUS_GAME='5e774e941ab49687635189aa1c530ee571e90bf5d0e410c70cb8929d03590c25'
PE=('xrEngine.exe','xrGame.dll','xrScripts.dll','xrCore.dll','xrEngineCore.dll','xrUI.dll','xrRender_R2.dll');EXTRA=('lua51.dll','lzo2.dll')
CHAIN_SHA='0611b6fa4ba9a41207b15ed971877b91a0fc547b359b07bb2a7907b39f639ff7'
VERIFIED_LUA_SHA='87f46652195e4f1fa2c5fe90f6f26ca6f6e938339c99f11d5075989ac39285e5'
ACTOR_MENU='fa0f8dcd95d3dce625ce32e8d8642578bb33b4cd88e2de7c5322d9cdc7c9cdb2';PDA='7d6731d16988e8541c4debbd2721cd50da81647260d926173c97b13ac17a98d1';REPAIR='fa8df49ae001ec2e5893cf7d55ab8360a3d866d772e82566ad8d145c98e80184'
NATIVE_PATCHES={
 'NATIVE_SHOTGUN_SLOT14.json':('op22-native-shotgun-slot14.patch','2f8b46b4978c8ad14d22dfd9188c05302cb41564c3787f784c1f2198f2a72fdf'),
 'NATIVE_LEGACY_SATIETY.json':('op22-native-legacy-satiety.patch','1e80659c1aeb682a60bce887c8c5b95f0673a0130830e04e6b98033a65e1d8e8'),
 'NATIVE_LEGACY_OUTFIT_REPAIR_DROP.json':('op22-native-legacy-outfit-repair-drop.patch','983d89d98665f37b5b03d56849039c1cb899c49b73a10949a74f55b93a686acc')}
# Keep this order: system.ltx first slot14 and then actual rebased satiety.
CLONE_PATCHES={
 'GAMEDATA_SHOTGUN_SLOT14_CONFIG.json':('op22-gamedata-shotgun-slot14-config.patch','e2fb08a2e4365fa95dcee664ced0c47a43266c210c0ac60edd0d51b42c6de2fe'),
 'GAMEDATA_LEGACY_SATIETY_AFTER_SHOTGUN_SLOT14.json':('op22-gamedata-legacy-satiety-after-shotgun-slot14.patch','8f4adecf1b4ba97cdaefbab43e43c23bd2a9b93cd9f94c8757dd31f9c0e72c6a'),
 'GAMEDATA_SHOTGUN_SLOT14_UI.json':('op22-gamedata-shotgun-slot14-ui.patch','4031034b6c3dfea60e5ecacc5e08ddc9be02ec17c38e012420561ffe1d6ee186'),
 'GAMEDATA_SHOTGUN_SLOT14_LABELS.json':('op22-gamedata-shotgun-slot14-labels.patch','f9a6aa5167e455f474d5f25f0004b6745a0f6f3c951f177a017db9a220deff07'),
 'GAMEDATA_LEGACY_OUTFIT_REPAIR_DROP.json':('op22-gamedata-legacy-outfit-repair-drop.patch','6c3b40fc14b073879a55e6cf78e41bd35d1d1832894c8b15b565e5e9e8533f46')}
LIVE_LUA_PATCHES={
 'GAMEDATA_SKELETON_DISABLED_BONES.json':('op22-gamedata-skeleton-disabled-bones.patch','68c9ac2fe16eaf4e6db32b4d6ed913cf6b23baea7bdd3be845e624fd19276903'),
 'GAMEDATA_LEGACY_MONEY_CONTEXT.json':('op22-gamedata-legacy-money-context.patch','1d5a8fd473f8d9d57ce924377631985ab69b03193359590dcd33423218f63acd'),
 'GAMEDATA_PDA_BROKEN_RECT.json':('op22-gamedata-pda-broken-rect.patch','f671d252fe1037e0daf935b500d5e84fc8134993528b5afa90cf56a6c2fdd241')}
MANIFEST='slot14_runtime_manifest.json';SEAL='slot14_create_seal.json';PROBE_VERSION='v3-proven-native-transient-bolt';DIAG_MODULE='op22_slot14_bolt_diagnostic_probe.script'
def readj(f):return json.loads(f.read_text(encoding='utf-8-sig'))
def digest(x):return isinstance(x,str) and re.fullmatch(r'[0-9a-f]{64}',x) is not None

def _exact_patch(name,patch,expected):
 m=readj(R/'patches'/name);d=(R/'patches'/patch).read_bytes();require(m['patch_sha256']==sha(d)==expected,'foreign root patch manifest/bytes '+name)
 sections={a.splitlines()[0].decode():re.split(rb'(?m)^diff --git ',a,1)[0] for a in re.split(rb'(?m)^--- a/',d)[1:]}
 require(set(sections)=={x['file'] for x in m['files']} and len(m['files'])==len(sections),'exact patch/manifest paths differ '+name)
 return m,sections

def paired_plan(dev,mode):
 # Two explicit coherent states only. Never accept a partially deployed or foreign live data state.
 require(mode in ('isolated-old','live-final'),'explicit paired-data mode required')
 source=(R/'.local/ixray-source').resolve(strict=True);require(subprocess.check_output(['git','-C',str(source),'rev-parse','HEAD']).decode().strip()==COMMIT,'pinned native source moved')
 chain=R/'docs/WAVE15_NATIVE_CHAIN_DEPLOYMENT.json';require(hf(chain)==CHAIN_SHA,'root exact native97 chain report changed');j=readj(chain);require(j['status']=='verified' and j['source_commit']==COMMIT and j['patch_count']==97 and j['source_file_count']==167 and len({x['patch'] for x in j['steps']})==97,'unexpected native97 chain')
 final={r['canonical_git_file']:r['after_sha256'] for r in j['steps']};require(len(final)==167,'native97 canonical source count mismatch')
 for n,expected in final.items():
  t=(source/n).resolve(strict=True);require(t.is_relative_to(source/'src') and hf(t)==expected,'native97 source not exact deployed '+n)
 native={}
 for name,(patch,expected) in NATIVE_PATCHES.items():
  m,_=_exact_patch(name,patch,expected);require(m['source_commit']==COMMIT,'wrong native patch source revision')
  for f in m['files']:
   n=f['file'];require(final.get(n)==f['after_sha256'],'native source chain does not contain expected postimage '+n);native[n]=f['after_sha256']
 require(len(native)==8,'unexpected slot/satiety/repair native file count')
 # The three independently verified Lua fixes are already deployed live, exact final only.
 lua_report=R/'docs/WAVE15_VERIFIED_LUA_DEPLOYMENT.json';require(hf(lua_report)==VERIFIED_LUA_SHA,'root exact verified Lua report changed');lr=readj(lua_report);require(lr['status']=='deployed_exact_on_dev','verified Lua group deployment missing')
 required={};expected_live={'gamedata/scripts/m_netpk.script':SCHEMA,'gamedata/scripts/actor_menu.script':ACTOR_MENU,'gamedata/scripts/pda_addons.script':PDA}
 for name,(patch,expected) in LIVE_LUA_PATCHES.items():
  m,_=_exact_patch(name,patch,expected)
  for f in m['files']:
   n=f['file'];require(expected_live.get(n)==f['after_sha256'],'unexpected verified Lua postimage '+n);t=(dev/n).resolve(strict=True);require(t.is_relative_to(dev/'gamedata/scripts') and hf(t)==f['after_sha256'],'verified Lua not exact deployed '+n);required[n]=f['after_sha256']
 require(required==expected_live,'incomplete verified live Lua set')
 # Parse exact candidate groups, preserve the two successive system.ltx hashes and scope repair to one script.
 sys.path.insert(0,str(R/'tools'));from verify_native_patch_chain import apply_delta
 steps={}
 for name,(patch,expected) in CLONE_PATCHES.items():
  m,sections=_exact_patch(name,patch,expected)
  if name=='GAMEDATA_LEGACY_SATIETY_AFTER_SHOTGUN_SLOT14.json':require(m['requires_prior_gamedata_patch_sha256']==CLONE_PATCHES['GAMEDATA_SHOTGUN_SLOT14_CONFIG.json'][1] and m['requires_native_sha256']==NATIVE_PATCHES['NATIVE_LEGACY_SATIETY.json'][1],'satiety dependency mismatch')
  if name=='GAMEDATA_LEGACY_OUTFIT_REPAIR_DROP.json':require(m['requires_native_patch_sha256']==NATIVE_PATCHES['NATIVE_LEGACY_OUTFIT_REPAIR_DROP.json'][1],'repair dependency mismatch')
  for f in m['files']:
   n=f['file'];require(n.startswith(('gamedata/configs/','gamedata/scripts/')),'unsafe candidate path '+n)
   seq=steps.setdefault(n,[])
   if seq:require(seq[-1]['after']==f['before_sha256'],'candidate sequential preimage differs '+n)
   seq.append({'patch_sha':expected,'before':f['before_sha256'],'after':f['after_sha256'],'section':sections[n]})
 require(len(steps)==8 and len(steps['gamedata/configs/system.ltx'])==2 and steps['gamedata/configs/system.ltx'][-1]['after']==SYSTEM and steps['gamedata/scripts/repair_check.script'][-1]['after']==REPAIR,'wrong merged config/repair clone set')
 live={};clone={};payload={};audit={}
 for n,seq in steps.items():
  t=(dev/n).resolve(strict=True);require(t.is_relative_to(dev/'gamedata'),'unsafe paired data target '+n);before=t.read_bytes();actual=sha(before);want=seq[0]['before'] if mode=='isolated-old' else seq[-1]['after']
  require(actual==want,f'{mode} requires coherent exact {"old" if mode=="isolated-old" else "final"} preimage: {n} actual={actual} expected={want}')
  after=before
  if mode=='isolated-old':
   for e in seq:
    require(sha(after)==e['before'],'paired clone replay preimage differs '+n);after=apply_delta(after,e['section']);require(sha(after)==e['after'],'paired clone replay postimage differs '+n)
  require(sha(after)==seq[-1]['after'],'paired final byte hash differs '+n)
  live[n]=actual;clone[n]=sha(after);audit[n]=[{k:v for k,v in e.items() if k!='section'} for e in seq]
  if after!=before:payload[n]=after
 require(set(payload)==set(steps) if mode=='isolated-old' else not payload,'coherent isolated overlay payload count mismatch')
 out={'mode':mode,'native_chain_sha':CHAIN_SHA,'native_chain_sources':167,'verified_lua_deployment_sha':VERIFIED_LUA_SHA,'native_postimages':native,'verified_live_lua':required,'live_data_preimages':live,'clone_final_data':clone,'delta_audit':audit}
 return out,payload

def expected_files(dev,mode='live-final'):
 # Historical callers without an explicit mode still require fully deployed final data; no fallback.
 return paired_plan(dev,mode)[0]

BOLT_SOURCE_PROOF={'xrGame/InventoryOwner.cpp':'91c7cd1112bc3e1cee226bb0651eb459149272bcf9670f07eee502196d8e6b1a','xrServerEntities/xrServer_Objects_ALife_Items.cpp':'738b7e6a86ac3f0cf836ef85d968f342d12b5e9e21ee107c840ce713025f3bb3','xrGame/alife_simulator_base.cpp':'44f499f8a5913b9fdc64c074147911bab4f2da5d62f3c7ee4a85a56ee66cca86','xrGame/alife_simulator_script.cpp':'ff474e512d5806ed92d9ee4a5b2c895a34056630505d020f5f132a49728d185f','xrServerEntities/object_factory_register.cpp':'5630ba469366591a29b984088a672bd26280aa4058dbd73086a9ac0270668bcc','xrServerEntities/object_factory_script.cpp':'01f9d37c257377532eb2b3b4c846fe7aee4b94f0a83d2010754189c2bdfdf9ae','xrGame/level_script.cpp':'4f3f309dbde76a458f73bebc89b73f5eb21b955d269b1a746341be656ef18d1f'}
BOLT_CONFIG_PROOF={'gamedata/configs/game_global.ltx':'c306c6e71c17d455c9eb736ad70894b60cbd2e14d1f8b17e6b84a798ffdc99ac','gamedata/configs/weapons/w_bolt.ltx':'a39be7945fa3d03c03534ca9a854dc4227cf60f76f9983113dc69d4e211d1011'}
REPORT112_SHA='b707aa65ec4641a8c6118c3670df39c433f1a4eda3e2ea60ae5bd1e3f8cd1388'
def native_bolt_proof(dev):
 report=R/'docs/RUNTIME_TEST_112_WAVE15_ACTOR_BASELINE_TRANSIENT_BOLT_DIAGNOSTIC_VERIFIED.json';require(hf(report)==REPORT112_SHA,'actual report112 baseline evidence differs');r=readj(report);require(r['required_persistent_three_verified'] and r['additional_client_owned_transient_bolt']['physical_slot']==6 and r['additional_client_owned_transient_bolt']['alife_registry_lookup_absent'],'actual report112 transient evidence differs')
 src=R/'.local/ixray-source/src'
 for f,d in BOLT_SOURCE_PROOF.items():require(hf(src/f)==d,'exact native bolt source changed '+f)
 for f,d in BOLT_CONFIG_PROOF.items():require(hf(dev/f)==d,'exact configured bolt source changed '+f)
 return {'report112_sha':REPORT112_SHA,'source_sha':BOLT_SOURCE_PROOF,'live_config_sha':BOLT_CONFIG_PROOF,'scope':'At most one exact client CBolt/clsid.obj_bolt in physical6 with actual level identity/parent0 and ALife lookup absent, can_save false; persistent owner registry excludes only that transient.'}

def verify_stage(dev,a,previous=None,full=True):
 # Future actual stage names are explicitly provided, not guessed; require root SHA of both exact reports and exact build tag.
 require(re.fullmatch(r'bin_ixray_wave15(?:_[a-z0-9_]+)?',a.bin) and digest(a.stage_sha) and digest(a.verified_sha) and re.fullmatch(r'wave15-[a-zA-Z0-9_-]+',a.build_patch),'root-confirmed Wave15 build/stage parameters required')
 stage=(R/'docs'/a.stage_report).resolve(strict=True);verified=(R/'docs'/a.verified_report).resolve(strict=True);require(stage.parent==verified.parent==(R/'docs').resolve() and stage.name==a.stage_report and verified.name==a.verified_report and stage!=verified,'unsafe build/stage report names')
 require(hf(stage)==a.stage_sha and hf(verified)==a.verified_sha,'root exact stage/build report SHA mismatch');m=readj(stage);vv=readj(verified);build=vv['build']
 require(m['target']=='dev/'+a.bin and m['existing_bin_unchanged'] is True and m['build_directory']==vv['directory'] and build['status']=='success' and build['commit']==COMMIT and build['configuration']=='RelWithDebInfo' and build['patch']==a.build_patch,'not root-verified new Wave15 native stage')
 d=(dev/a.bin).resolve(strict=True);require(d.parent==dev,'bad native bin root');files={x['name']:x for x in m['files']};pairs={x['binary']:x for x in vv['verified_module_pdb_pairs']};require(len(files)==m['file_count']==len(m['files']) and set(PE)==pairs.keys() and set((*PE,*EXTRA))<=files.keys(),'incomplete native stage/PE/PDB pairs')
 require(files['xrGame.dll']['sha256']!=PREVIOUS_GAME,'not new native Wave15 binary')
 if previous:require(previous['stage_sha']==a.stage_sha and previous['verified_sha']==a.verified_sha and previous['build_patch']==a.build_patch,'actual stage identity changed')
 if full:
  sys.path.insert(0,str(R/'tools'));from read_pdb_ids import inspect as inspect_pe;from verify_local_build import pdb_id
 actual={};stamps={};cvpairs={}
 def exact(n):
  f=(d/n).resolve(strict=True);require(f.parent==d,'native stage escape');st=f.stat();x=files[n];stamp={'size':st.st_size,'mtime_ns':st.st_mtime_ns};require(st.st_size==x['size'],'native stage size differs '+n)
  if full or previous is None:require(hf(f)==x['sha256'],'native stage hash differs '+n)
  else:require(previous['file_stamps'][n]==stamp and previous['files'][n]==x['sha256'],'native stage changed from complete verification '+n)
  actual[n]=x['sha256'];stamps[n]=stamp;return f
 for n in (*PE,*EXTRA):exact(n)
 for n in PE:
  r=pairs[n];require(r['sha256']==files[n]['sha256'] and r['bytes']==files[n]['size'] and len(r['matching_pdbs'])==1,'verified PE mismatch '+n);pr=r['matching_pdbs'][0];pn=pr['name'];require(pn==n.rsplit('.',1)[0]+'.pdb' and pn in files and pr['sha256']==files[pn]['sha256'] and pr['bytes']==files[pn]['size'],'verified PDB mismatch '+pn);pf=exact(pn)
  if full:
   cv=inspect_pe(d/n)['codeview'];require(len(cv)==1 and cv[0]['pdb_name']==pn,'actual PE CodeView mismatch '+n);guid,age=pdb_id(pf);require(guid.lower()==cv[0]['guid'].lower()==pr['guid'].lower() and age==cv[0]['age']==pr['age'],'actual staged PE/PDB GUID/age mismatch '+n)
  else:guid,age=pr['guid'],pr['age'];require(previous['codeview'][n]=={'pdb':pn,'guid':guid,'age':age},'PE/PDB verification identity changed')
  cvpairs[n]={'pdb':pn,'guid':guid,'age':age}
 result={'bin':a.bin,'stage_sha':a.stage_sha,'verified_sha':a.verified_sha,'stage_report':a.stage_report,'verified_report':a.verified_report,'build_patch':a.build_patch,'files':actual,'file_stamps':stamps,'codeview':cvpairs}
 if previous:require(result==previous,'actual root native stage evidence differs')
 return result

def raw_proof(file,lzo,expected,ids=None,baseline=None):
 hs,env,rows=v.records(R,file,lzo,137);require(hs==expected,'immutable native save SHA differs');actor=rows[0];health=v.base_visual(actor['state']).take('BBBf')[-1];update=struct.unpack_from('<f',actor['update'],2)[0]
 require(actor['section']=='actor' and actor['parent']==65535 and math.isfinite(health) and .27<=health<=1 and abs(update-health)<1e-5,'native actor save STATE/UPDATE unsafe');owned={i:x['section'] for i,x in rows.items() if x['parent']==0};want=dict(baseline or p.BASE);require(all(want.get(k)==v for k,v in p.BASE.items()),'required raw seed IDs not preserved')
 if ids:
  f,s=ids;require(f!=s and f not in want and s not in want,'aliased disposable IDs');want.update({f:'wpn_izh43',s:'wpn_izh43_obrez'})
 require(owned==want,'actual native server actor-owned inventory differs');return {'sha':hs,'bytes':file.stat().st_size,'actor_health':health,'actor_update_health':update,'actor_owned':{str(k):x for k,x in owned.items()},'envelope':env,'scope':'canonical v137 CSE identity/ownership. Client physical slot is verified by actual reload, not inferred from CSE parent id.'}

def paths(dev,a,phase=None):return p.paths(dev,a.tag,phase or a.phase)
def seed():
 f=p.SOURCE.resolve(strict=True);require(f.is_relative_to(R) and hf(f)==p.SHA and f.stat().st_size==2150016,'actual report93 immutable seed mismatch');return f

def manifest(dev,a,full=True,phase=None):
 x=paths(dev,a,phase);m=readj(x['app']/MANIFEST);require(m['tag']==x['tag'] and m['phase']==(phase or a.phase) and m['save_name']==x['save'] and m['probe_version']==PROBE_VERSION,'actual diagnostic fixture identity mismatch')
 require(m['paired_data_mode']==a.paired_data_mode,'same explicit paired-data mode required for this fixture');stage=verify_stage(dev,a,m['build'],full=full);require(expected_files(dev,a.paired_data_mode)==m['paired_context'] and native_bolt_proof(dev)==m['native_bolt_proof'],'live paired code/config, bolt source or preimage changed')
 require(hf(x['fs'])==m['fsgame_sha'] and m['profile_sha_at_prepare']==USER and m['profile_runtime_mutable'] is True,'fixture aliases/profile provenance changed')
 # Engine may write user.ltx on clean close; native control actions always verify actual bound keys in probe.
 for f,d in m['payloads'].items():require(hf(x['scripts']/f)==d,'isolated script payload changed '+f)
 require(hf(x['scripts']/'m_netpk.script')==SCHEMA and hf(x['configs']/'system.ltx')==SYSTEM and hf(x['configs']/'op22_params.ltx')==m['pause_isolated_sha'],'isolated schema/config changed')
 for n,d in {**m['paired_context']['clone_final_data'],**m['paired_context']['verified_live_lua'],**BOLT_CONFIG_PROOF}.items():
  base,rel=(x['configs'],n.removeprefix('gamedata/configs/')) if n.startswith('gamedata/configs/') else (x['scripts'],n.removeprefix('gamedata/scripts/'));require(hf(base/rel)==d,'isolated exact paired data changed '+n)
 require(hf(x['app']/'savedgames'/(x['save']+'.scop'))==m['source_sha'],'immutable copied input changed')
 require(hf(seed())==p.SHA,'root original seed changed')
 if full:
  require(h.tree_hash(x['scripts'])==m['clone_scripts_sha'] and h.tree_hash(x['configs'])==m['clone_configs_sha'],'isolated trees changed')
  require(h.tree_hash(dev/'gamedata/scripts')==m['live_scripts_sha'] and h.tree_hash(dev/'gamedata/configs')==m['live_configs_sha'],'live trees changed')
 return x,m,stage

def sealed_source(dev,a,full=True):
 x,m,stage=manifest(dev,a,full=full,phase='create');z=readj(x['app']/SEAL);require(z['status']=='ACTUAL_SLOT14_CREATE_NATIVE_UI_KEYS_AND_CANONICAL_SAVE_PASS' and z['manifest_sha']==hf(x['app']/MANIFEST) and z['genuine_seed_sha']==p.SHA,'actual create seal not verified');f=(dev/z['output_relative']).resolve(strict=True);require(f.parent==(x['app']/'savedgames').resolve(strict=True) and f.name!=x['save']+'.scop' and hf(f)==z['output_sha'],'actual create save changed');require(raw_proof(f,dev/a.bin/'lzo2.dll',z['output_sha'],z['ids'],{int(k):v for k,v in z['baseline_owned'].items()})==z['raw_output'],'actual created raw proof differs');return f,z

def prepare(dev,a):
 h.no_engine();x=paths(dev,a);require(not any(x[k].exists() for k in ('app','scripts','configs','fs')),'fresh isolated alias only');stage=verify_stage(dev,a);paired,overlays=paired_plan(dev,a.paired_data_mode);bolt_proof=native_bolt_proof(dev)
 source=seed();source_sha=p.SHA;ids=None;seal=None;baseline=dict(p.BASE)
 if a.phase=='reload':source,seal=sealed_source(dev,a);source_sha=seal['output_sha'];ids=seal['ids'];baseline={int(k):v for k,v in seal['baseline_owned'].items()}
 proof=raw_proof(source,dev/a.bin/'lzo2.dll',source_sha,ids,baseline)
 p.SCHEMA=SCHEMA # deliberately only the exact root paired newly deployed schema, never the older plan default.
 data=p.payload(dev,a.tag,a.phase,dev/a.bin/'lua51.dll',*(ids or [65535,65535]));raw=(S/DIAG_MODULE).read_bytes()
 fields={'TAG':x['tag'],'APP':x['app'].name,'SCRIPTS':x['scripts'].name,'CONFIG':x['configs'].name,'MODE':a.phase,'FULL_ID':(ids or [65535,65535])[0],'SHORT_ID':(ids or [65535,65535])[1],'BASELINE':baseline_sig(baseline)}
 for k,val in fields.items():
  token=('@@'+k+'@@').encode('ascii');require(raw.count(token)==1,'diagnostic probe token '+k);raw=raw.replace(token,str(val).encode('ascii'),1)
 require(b'@@' not in raw,'unresolved diagnostic token');h.compile_only(raw,dev/a.bin/'lua51.dll');data['payload_bytes'][p.MODULE]=raw;data['syntax_payloads'][p.MODULE]=sha(raw);src=(dev/'gamedata/scripts').resolve(strict=True);cfg=(dev/'gamedata/configs').resolve(strict=True)
 template=dev/'_appdata_ixray_early_heal15';require(hf(template/'user.ltx')==USER,'not exact proven report93 original control profile')
 # Compile final Lua scripts in memory, including the paired native repair bridge even in old-live mode.
 for n,d in {**paired['clone_final_data'],**paired['verified_live_lua']}.items():
  if n.startswith('gamedata/scripts/'):
   b=overlays[n] if n in overlays else (dev/n).read_bytes();require(sha(b)==d,'isolated paired Lua postimage mismatch');h.compile_only(b,dev/a.bin/'lua51.dll')
 h.require_plain_tree(src);h.require_plain_tree(cfg);before_scripts=h.tree_hash(src);before_configs=h.tree_hash(cfg)
 m={'probe_version':PROBE_VERSION,'tag':x['tag'],'phase':a.phase,'save_name':x['save'],'source_sha':source_sha,'source_path':str(source),'source_proof':proof,'genuine_seed_sha':p.SHA,'ids':ids,'sealed_input_baseline':{str(k):v for k,v in baseline.items()},'build':stage,'native_bolt_proof':bolt_proof,'paired_data_mode':a.paired_data_mode,'paired_context':paired,'schema_sha':SCHEMA,'system_sha':SYSTEM,'payloads':data['syntax_payloads'],'fsgame_sha':data['fsgame_sha'],'pause_live_sha':data['pause_live_sha'],'pause_isolated_sha':data['pause_isolated_sha'],'profile_sha_at_prepare':USER,'profile_runtime_mutable':True,'live_scripts_sha':before_scripts,'live_configs_sha':before_configs,'create_seal_sha':hf(paths(dev,a,'create')['app']/SEAL) if seal else None,'profile_aspect':'verified 1920x1200; native _16 selection; no claim ultrawide'}
 shutil.copytree(src,x['scripts']);shutil.copytree(cfg,x['configs'])
 for f,b in data['payload_bytes'].items():
  q=(x['scripts']/f).resolve();require(q.is_relative_to(x['scripts']),'payload escape');q.write_bytes(b);require(q.read_bytes()==b,'payload write mismatch')
 q=x['configs']/'op22_params.ltx';q.write_bytes(data['params']);require(hf(q)==m['pause_isolated_sha'],'isolated native option mismatch')
 script_overlays=[];config_overlays=[]
 for n,b in overlays.items():
  if n.startswith('gamedata/configs/'):
   base,rel=x['configs'],n.removeprefix('gamedata/configs/');config_overlays.append(rel)
  else:base,rel=x['scripts'],n.removeprefix('gamedata/scripts/');script_overlays.append(rel)
  dest=(base/rel).resolve(strict=True);require(dest.is_relative_to(base) and hf(dest)==paired['live_data_preimages'][n],'isolated overlay target/preimage mismatch '+n);dest.write_bytes(b);require(hf(dest)==paired['clone_final_data'][n],'isolated overlay write mismatch '+n)
 for n,d in {**paired['clone_final_data'],**paired['verified_live_lua'],**BOLT_CONFIG_PROOF}.items():
  base,rel=(x['configs'],n.removeprefix('gamedata/configs/')) if n.startswith('gamedata/configs/') else (x['scripts'],n.removeprefix('gamedata/scripts/'));require(hf(base/rel)==d,'final isolated paired data mismatch '+n)
 script_ignore=tuple(data['payload_bytes'])+tuple(script_overlays);config_ignore=('op22_params.ltx',)+tuple(config_overlays)
 require(h.tree_hash(x['scripts'],script_ignore)==h.tree_hash(src,script_ignore) and h.tree_hash(x['configs'],config_ignore)==h.tree_hash(cfg,config_ignore),'unexpected clone differences')
 m['clone_scripts_sha']=h.tree_hash(x['scripts']);m['clone_configs_sha']=h.tree_hash(x['configs']);app=x['app'];app.mkdir();[(app/k).mkdir() for k in ('savedgames','logs','screenshots','settings')]
 for name in ('user.ltx','ixr_options.ixr','ixr_options.ltx'):
  q=template/name
  if q.is_file():shutil.copy2(q,app/name)
 for q in (template/'settings').glob('*.ltx'):shutil.copy2(q,app/'settings'/q.name)
 shutil.copy2(source,app/'savedgames'/(x['save']+'.scop'));require(hf(app/'savedgames'/(x['save']+'.scop'))==hf(source)==source_sha and hf(app/'user.ltx')==USER,'immutable copied seed/profile changed')
 h.put_new(x['fs'],data['fsgame']);require(hf(x['fs'])==m['fsgame_sha'] and h.tree_hash(src)==before_scripts and h.tree_hash(cfg)==before_configs and expected_files(dev,a.paired_data_mode)==paired and native_bolt_proof(dev)==bolt_proof and hf(seed())==p.SHA,'live tree, paired preimages, seed or fsgame changed');h.put_new(app/MANIFEST,json.dumps(m,indent=2,ensure_ascii=True).encode('ascii'))
 print(json.dumps({'status':'PREPARED_ISOLATED_ALIAS_NO_ENGINE_LAUNCH','manifest_sha':hf(app/MANIFEST),'run_command':{'script':str(R/'tools/run_dev_newgame_test.ps1'),'GameRoot':str(dev),'Bin':a.bin,'Tag':f'wave15-slot14-{a.tag}-{a.phase}','LoadSave':x['save'],'FsLtx':x['fs'].name,'AppDataName':app.name,'TimeoutSeconds':480,'StopOnFatal':True,'Execute':True},'manifest':m},indent=2,ensure_ascii=True))

def probe(x):return x['app']/('op22_slot14_'+x['tag']+'.probe')
def screenshot_rows(x,log):
 refs=re.findall(r'^NATIVE_UI_CAPTURE prefix=([a-z0-9_]+) ',log,re.M);shots=sorted((x['app']/'screenshots').glob('*.png'),key=lambda f:(f.stat().st_mtime_ns,f.name));require(refs and len(shots)==len(refs),'pending or unrelated actual screenshot count; wait')
 nums=[re.search(r'_(\d+)\.png$',q.name,re.I) for q in shots];require(all(nums) and [int(n[1]) for n in nums]==list(range(int(nums[0][1]),int(nums[0][1])+len(nums))),'nonsequential native PNGs')
 rows=[]
 for q,prefix in zip(shots,refs):
  require(q.resolve().parent==(x['app']/'screenshots').resolve() and q.read_bytes()[:8]==b'\x89PNG\r\n\x1a\n','invalid native PNG');rows.append({'prefix':prefix,'file':q.name,'sha256':hf(q),'bytes':q.stat().st_size})
 return rows

def ui_step(dev,a):
 x,m,_=manifest(dev,a,full=False);log=probe(x).read_text('ascii');require('NATIVE_LEGACY_UI_OPEN actual_receiver=true' in log and 'NATIVE_UI_CLOSE_PASS ' not in log and 'SLOT14_DONE ' not in log,'actual open inventory not proved/closed')
 require(1<=a.sequence<=999 and a.verb in ('capture','close','select_full','select_short','equip_full','equip_short','ruck_full','ruck_short'),'unsupported UI gate verb/sequence');require(a.phase=='create' or a.verb in ('capture','close'),'reload UI read only')
 existing=sorted(x['app'].glob('op22_slot14_'+x['tag']+'_step_*.txt'));require(len(existing)==a.sequence-1 and all(q.name.endswith(f'_{i:03d}.txt') for i,q in enumerate(existing,1)),'previous one-shot gate sequence mismatch')
 digest_='-';xpos=ypos=0
 if a.verb not in ('capture','close'):
  require(a.x is not None and a.y is not None and 0<=a.x<1024 and 0<=a.y<768 and digest(a.screenshot),'reviewed actual native PNG/point required');rows=screenshot_rows(x,log);last=rows[-1];require(last['prefix'].startswith('op22_slot14_'+x['tag']+'_'+str(a.sequence-1)+'_') and last['sha256']==a.screenshot,'reviewed latest actual native screenshot/prefix differs');digest_=a.screenshot;xpos,ypos=a.x,a.y
 gate=x['app']/f'op22_slot14_{x["tag"]}_step_{a.sequence:03d}.txt';line=f'{x["tag"]} {a.sequence} {a.verb} {xpos:.3f} {ypos:.3f} {digest_}\n'.encode('ascii');h.put_new(gate,line);print(json.dumps({'status':'one reviewed native UI gate written','gate':str(gate),'sha':sha(line),'screenshot_sha':digest_},indent=2,ensure_ascii=True))

def baseline_sig(d):return ','.join(f'{k}:{d[k]}' for k in sorted(d))
def baseline_map(sig):
 words=sig.split(',');out={}
 for w_ in words:
  m=re.fullmatch(r'(\d+):([a-zA-Z0-9_]+)',w_);require(m and 0<=int(m[1])<65535 and int(m[1]) not in out,'invalid baseline signature');out[int(m[1])]=m[2]
 require(baseline_sig(out)==sig and all(out.get(k)==v for k,v in p.BASE.items()),'required raw three IDs missing or baseline signature order');return out

def validate_snapshot(lines,sig,before):
 records=[]
 for i,l in enumerate(lines[:before]):
  m=re.fullmatch(r'BASELINE_NATIVE_SNAPSHOT client_count=(\d+) persistent_count=(\d+) signature=([a-zA-Z0-9_:,]+) all_classified=(true|false) native_transient_bolt_id=(\d+) before_fixture_mutation=true',l)
  if m:records.append((i,m))
 require(records,'actual diagnostic baseline snapshot absent');i,m=records[-1];require(m[3]==sig and m[4]=='true','latest actual baseline snapshot not classified/exact')
 actual=baseline_map(sig);bolt_id=int(m[5]);require(0<=bolt_id<=65535 and bolt_id not in actual and int(m[2])==len(actual) and int(m[1])==len(actual)+(bolt_id!=65535),'actual persistent/transient/client count differs');items={};slots={};transient=None;bolt_item=False
 for l in lines[i+1:before]:
  bz=re.fullmatch(r'BASELINE_TRANSIENT_BOLT id=(\d+) section=bolt client_parent=0 level_id=(\d+) level_section=bolt level_parent=0 physical_slot=6 alife_registry_absent=true native_obj_bolt_class=true native_nonpersistent=true',l)
  if bz:
   require(bolt_id!=65535 and transient is None and int(bz[1])==int(bz[2])==bolt_id,'actual transient native level identity differs');transient={'id':bolt_id,'section':'bolt','parent':0,'physical_slot':6,'level_identity_exact':True,'native_obj_bolt':True,'alife_registry_absent':True}
  z=re.fullmatch(r'BASELINE_NATIVE_ITEM id=(\d+) section=([a-zA-Z0-9_]+) client_parent=(\d+) server_id=(\d+) server_section=([a-zA-Z0-9_]+) server_parent=(\d+) authoritative=(true|false) kind=(persistent|native_transient_bolt|unknown)',l)
  if z:
   k=int(z[1]);require(int(z[3])==0,'actual client inventory parent differs')
   if z[8]=='native_transient_bolt':require(k==bolt_id and not bolt_item and z[2]=='bolt' and int(z[4])==int(z[6])==65535 and z[5]=='none' and z[7]=='false','transient bolt has unexpected ALife identity');bolt_item=True
   else:require(z[8]=='persistent' and k not in items and k in actual and actual[k]==z[2]==z[5] and int(z[6])==0 and int(z[4])==k and z[7]=='true','actual client/ALife persistent baseline identity mismatch');items[k]=z[2]
  ss=re.fullmatch(r'BASELINE_NATIVE_SLOT slot=(\d+) id=(\d+) section=([a-zA-Z0-9_]+)',l)
  if ss:
   slot,i_=int(ss[1]),int(ss[2]);require(slot not in slots and 1<=slot<=26 and ((i_==65535 and ss[3]=='none') or (i_==bolt_id and bolt_id!=65535 and slot==6 and ss[3]=='bolt') or actual.get(i_)==ss[3]),'actual baseline slot readback mismatch');slots[slot]={'id':i_,'section':ss[3]}
 require(items==actual and {2,6,14}<=slots.keys() and ((bolt_id==65535 and transient is None and not bolt_item) or (transient and bolt_item and slots[6]=={'id':bolt_id,'section':'bolt'})),'actual persistent/transient baseline item/slot details incomplete');return {'actual_owned':actual,'actual_slots':slots,'snapshot_line':i+1,'native_transient_bolt':transient,'native_transient_bolt_id':bolt_id,'actual_client_count':int(m[1])}

def approve_baseline(dev,a):
 require(a.phase=='create' and a.baseline_signature,'only create explicit root-reviewed extra baseline gate');x,m,_=manifest(dev,a,full=False);log=probe(x).read_text('ascii').splitlines();require(not any(l.startswith(('BASELINE_ACCEPTED ','DISPOSABLE_CREATED ','SLOT14_DONE ','SLOT14_FIXTURE_ERROR ')) for l in log),'baseline no longer awaits a pre-mutation decision');matches=[(i,l) for i,l in enumerate(log) if l.startswith('BASELINE_EXTRA_REVIEW_REQUIRED ')];require(matches,'actual extra baseline review marker absent');i,l=matches[-1];z=re.fullmatch(r'BASELINE_EXTRA_REVIEW_REQUIRED signature=([a-zA-Z0-9_:,]+) baseline_count=(\d+) all_classified=true native_transient_bolt_id=(\d+) before_fixture_mutation=true',l);require(z and a.baseline_signature==z[1] and int(z[2])>3,'exact root-approved actual extra baseline signature differs');snap=validate_snapshot(log,z[1],i);require(snap['native_transient_bolt_id']==int(z[3]) and snap['actual_slots'][14]['id']==65535 and all(sec not in ('wpn_izh43','wpn_izh43_obrez') for sec in snap['actual_owned'].values()),'extra preexisting test section or occupied slot14 incompatible')
 # Refuse if an actual newer snapshot appeared after the pending marker.
 require(not any(l.startswith('BASELINE_NATIVE_SNAPSHOT ') for l in log[i+1:]),'actual baseline changed after reviewed snapshot')
 gate=x['app']/f'op22_slot14_{x["tag"]}_baseline_gate.txt';line=f'{x["tag"]} approve {z[1]}\n'.encode('ascii');h.put_new(gate,line);print(json.dumps({'status':'EXPLICIT_ROOT_REVIEWED_NATIVE_BASELINE_GATE_WRITTEN','signature':z[1],'gate_sha':sha(line),'actual_snapshot':snap},indent=2))

def check_baseline(x,lines,mode,ids):
 k=[(i,l) for i,l in enumerate(lines) if l.startswith('BASELINE_ACCEPTED ')];require(len(k)==1,'actual pre-mutation baseline acceptance absent/repeated');i,l=k[0];z=re.fullmatch(r'BASELINE_ACCEPTED mode=(automatic_exact|root_reviewed|sealed_reload) signature=([a-zA-Z0-9_:,]+) baseline_count=(\d+) raw_required_ids_verified=true native_transient_bolt_id=(\d+)',l);require(z,'invalid actual baseline acceptance marker');base=baseline_map(z[2]);count=len(base);require(int(z[3])==count,'baseline count mismatch');want=dict(base);gate=None
 if mode=='reload':
  require(z[1]=='sealed_reload','reload did not preserve sealed baseline');want.update({ids[0]:'wpn_izh43',ids[1]:'wpn_izh43_obrez'})
 else:
  require(z[1] in ('automatic_exact','root_reviewed'),'create baseline mode mismatch')
  if z[1]=='automatic_exact':require(base==p.BASE,'automatic baseline accepted extra or changed items')
  else:
   require(count>3,'root gate required genuine extra item');g=x['app']/f'op22_slot14_{x["tag"]}_baseline_gate.txt';require(g.read_text('ascii')==f'{x["tag"]} approve {z[2]}\n','actual root-approved baseline gate not exact');require(any(l.startswith('BASELINE_EXTRA_REVIEW_REQUIRED signature='+z[2]+' ') for l in lines[:i]),'actual pre-mutation root review marker absent');gate=hf(g)
 snap=validate_snapshot(lines,baseline_sig(want),i);require(snap['actual_owned']==want and snap['native_transient_bolt_id']==int(z[4]),'actual accepted snapshot differs');require(snap['actual_slots'][14]['id']==(65535 if mode=='create' else ids[0]),'actual accepted slot14 initial state differs')
 return {'mode':z[1],'baseline_owned':base,'count':count,'actual_snapshot':snap,'approval_gate_sha':gate,'accepted_line':i}

def check_diagnostic_markers(x,lines,mode):
 require(not any(l.startswith('SLOT14_FIXTURE_ERROR ') for l in lines),'actual diagnostic fixture error')
 def one(prefix):
  z=[(i,l) for i,l in enumerate(lines) if l.startswith(prefix)];require(len(z)==1,'missing/repeated actual marker '+prefix);return z[0]
 terminal,tl=one('SLOT14_DONE ');require(tl.startswith('SLOT14_DONE PASS mode='+mode+' ') and 'no_story_writes=true no_actor_setters=true no_fire=true' in tl,'actual partial/unsafe')
 ids=re.search(r'full=(\d+) short=(\d+)',tl);require(ids and len(set(ids.groups()))==2,'actual IDs absent/aliased');f,s=map(int,ids.groups());bl=check_baseline(x,lines,mode,(f,s));require(f not in bl['baseline_owned'] and s not in bl['baseline_owned'] and f<65535 and s<65535,'invalid controlled IDs');n=bl['count'];bolt_id=bl['actual_snapshot']['native_transient_bolt_id'];owned=f'exact_persistent_owned=true baseline_count={n} persistent_count={n+2} native_transient_bolt_id={bolt_id} client_count={n+2+(bolt_id!=65535)}'
 if mode=='create':
  d,dl=one('DISPOSABLE_CREATED ');o,ol=one('NATIVE_OWNERSHIP_PASS ');require(f'full={f} short={s}' in dl and f'raw_required_ids_verified=true baseline_count={n}' in dl and f'full={f} short={s} '+owned in ol and bl['accepted_line']<d<o,'actual disposable proof differs')
 else:o,ol=one('RELOAD_NATIVE_SLOT_PASS ');require(f'full={f} slot14={f} short={s} slot2={s} '+owned in ol and bl['accepted_line']<o,'actual sealed reload ownership differs')
 ui,uil=one('NATIVE_LEGACY_UI_OPEN ');cl,cll=one('NATIVE_UI_CLOSE_PASS ');require(o<ui<cl<terminal and f'slot14={f} slot2={s}' in cll,'actual native UI sequence/slots mismatch')
 if mode=='create':
  require('real_ui_full=true real_ui_short=true' in tl,'real UI state proof missing');prior=ui
  for verb,id_,slot in [('equip_full',f,'14'),('equip_short',s,'2')]:
   j,jl=one('NATIVE_UI_ACTION_CLICK action='+verb+' ');k,kl=one('NATIVE_SLOT_CHANGE_PASS action='+verb+' ');require(prior<j<k<cl and f'id={id_} ' in jl and 'actual_native_input=true' in jl and re.search(r'screenshot_sha=[a-f0-9]{64}$',jl) and f'id={id_} ' in kl and f'slot{slot}={id_}' in kl and owned in kl,'actual reviewed native UI proof missing '+verb);prior=k
 matched=[(i,re.fullmatch(r'NATIVE_HOTKEY_PASS action=(kWPN_[24]) active_id=(\d+) slot14=(\d+) slot2=(\d+)',l)) for i,l in enumerate(lines) if l.startswith('NATIVE_HOTKEY_PASS ')]
 require(all(m and cl<i<terminal and int(m[3])==f and int(m[4])==s for i,m in matched),'actual native active slot evidence invalid');seq=[(m[1],int(m[2])) for _,m in matched];require(seq in [[('kWPN_4',f),('kWPN_4',65535),('kWPN_2',s)],[('kWPN_4',65535),('kWPN_4',f),('kWPN_4',65535),('kWPN_2',s)]],'actual native key selection/toggle sequence differs')
 if mode=='create':
  q,ql=one('NATIVE_QUICKSAVE_REQUEST ');require(matched[-1][0]<q<terminal and f'full={f} short={s} active={s}' in ql and 'external_file_verification_required=true' in ql,'actual normal save request differs')
 else:require(not any(l.startswith(('DISPOSABLE_CREATED ','NATIVE_QUICKSAVE_REQUEST ')) for l in lines),'reload must not create/save')
 return {'full':f,'short':s,'mode':mode,'native_key_sequence':seq,'terminal':tl,'baseline_evidence':bl,'scope':'Actual native pre-mutation identity and authority snapshot + reviewed gate for additional baseline, native log proof; screenshot and runner/save file separately required'}

def actual_runner(dev,a,x,m):
 tag=f'wave15-slot14-{a.tag}-{a.phase}';rr=R/'.local/reports/runtime'/(tag+'.json');lg=rr.with_suffix('.log');r=readj(rr);require(r['test']==tag and r['bin']==a.bin and r['engine_sha256'].lower()==m['build']['files']['xrEngine.exe'] and r['exit_code']==0 and r['log_present'] and r['log_sha256'].lower()==hf(lg) and not r['fatal_fields'] and not r['class_registration'] and not r['callbacks'] and r['dltx_errors']==0 and x['fs'].name in r['command'] and x['save']+'/single/alife/load' in r['command'],'actual exact runner/clean exit mismatch')
 text=lg.read_text(encoding='cp1251',errors='replace');require('* Creating new game' not in text and '* Game '+x['save']+' is successfully loaded' in text,'actual named isolated save not loaded')
 for pat in [r'^FATAL ERROR\s*$',r'\[LUA\] Error:',r'!!!DLTX ERROR',r'Cannot register class',r'OP22 missing callback:']:require(not re.search(pat,text,re.M),'actual engine fatal/error '+pat)
 cv=re.findall(r'^~?\s*\[OP22 CONDITION\] actor=0 legacy HUD independent condition-disable=(\d)->0 god=(\d)\s*$',text,re.M);require(cv==[('1','0')],'actual native condition spawn evidence mismatch')
 return {'report_sha':hf(rr),'log_sha':hf(lg),'native_condition_spawn':'1->0 god=0'},text

def native_dispatch_evidence(lines,mode):
 keys=[]
 for i,l in enumerate(lines):
  if l.startswith('NATIVE_KEY '):
   m=re.fullmatch(r'NATIVE_KEY action=(k[A-Z0-9_]+) dik=(\d+) actual_bound=true',l);require(m and int(m[2])>0,'unverified native binding/action');keys.append((i,m[1],int(m[2])))
 names=[k[1] for k in keys];require(names.count('kINVENTORY')==2 and names.count('kWPN_2')==1 and names.count('kWPN_4') in (2,3) and names.count('kQUICK_SAVE')==(1 if mode=='create' else 0) and set(names)<= {'kINVENTORY','kWPN_2','kWPN_4','kQUICK_SAVE'},'unexpected native bound action count')
 actual=[(i,re.match(r'NATIVE_HOTKEY_PASS action=(kWPN_[24]) ',l)[1]) for i,l in enumerate(lines) if l.startswith('NATIVE_HOTKEY_PASS ')]
 wp=[(i,name) for i,name,dik in keys if name in ('kWPN_2','kWPN_4')];require(len(wp)==len(actual) and all(ki<ai and name==an and (k==len(wp)-1 or ai<wp[k+1][0]) for k,((ki,name),(ai,an)) in enumerate(zip(wp,actual))),'actual hotkey observation not after genuine native dispatch')
 return [{'action':n,'dik':d,'line':i+1} for i,n,d in keys]

def ui_evidence(x,a,lines):
 log='\n'.join(lines);rows=screenshot_rows(x,log);opens=[r for r in rows if r['prefix']=='op22_slot14_'+x['tag']+'_0_open_render'];require(len(opens)==1 and digest(a.review_open_sha) and opens[0]['sha256']==a.review_open_sha,'exact visually reviewed inventory-open native render SHA required');gates=[]
 for f in sorted(x['app'].glob('op22_slot14_'+x['tag']+'_step_*.txt')):
  require(f.resolve().parent==x['app'].resolve(),'gate escape');m=re.fullmatch(r'([a-z0-9_]+) (\d+) ([a-z_]+) ([\d.]+) ([\d.]+) ([a-f0-9-]+)\n',f.read_text('ascii'));require(m and m[1]==x['tag'] and int(m[2])==len(gates)+1,'actual gate identity/order mismatch');verb=m[3];d=m[6]
  if verb not in ('capture','close'):
   good=[r for r in rows if r['prefix'].startswith('op22_slot14_'+x['tag']+'_'+str(int(m[2])-1)+'_')];require(good and good[-1]['sha256']==d and digest(d),'reviewed actual PNG prior sequence/hash mismatch')
   prefix='NATIVE_VISUAL_SELECT_EXPECTED action=' if verb.startswith('select_') else 'NATIVE_UI_ACTION_CLICK action='
   require(sum(l.startswith(prefix+verb+' ') and l.endswith('screenshot_sha='+d) for l in lines)==1,'actual native click/select marker not bound to exact screenshot')
  gates.append({'file':f.name,'sha256':hf(f),'verb':verb,'screenshot_sha':d})
 require(gates and gates[-1]['verb']=='close','actual normal UI close gate missing');return {'actual_open_render_review_sha':a.review_open_sha,'actual_pngs':rows,'actual_reviewed_input_gates':gates,'scope':'SHA-guarded actual screenshot evidence and real native inputs; reviewer visually identifies actual item/menu action, legacy selected-item getter absent.'}

def seal_create(dev,a):
 h.no_engine();x,m,_=manifest(dev,a);lines=probe(x).read_text('ascii').splitlines();proof=check_diagnostic_markers(x,lines,'create');proof['native_dispatches']=native_dispatch_evidence(lines,'create');ui=ui_evidence(x,a,lines);rr,text=actual_runner(dev,a,x,m);f,s=proof['full'],proof['short'];q=[l for l in lines if l.startswith('NATIVE_QUICKSAVE_REQUEST ')];require(len(q)==1,'actual sole F5 request missing');epoch=int(re.search(r'epoch=(\d+)',q[0])[1]);found=[]
 for n,rel in re.findall(r"^\* Game (.+?\.scop) is successfully saved to file '([^\r\n]+)'\s*$",text,re.M):
  z=(dev/Path(rel)).resolve(strict=True);require(z.parent==(x['app']/'savedgames').resolve(strict=True) and z.name==n and z.name!=x['save']+'.scop' and z.stat().st_mtime>=epoch-2,'actual native save path/time mismatch');found.append(z)
 require(len(set(found))==1,'actual native output save missing/ambiguous');output=found[0];require({z.resolve() for z in (x['app']/'savedgames').glob('*.scop')}=={output,(x['app']/'savedgames'/(x['save']+'.scop')).resolve()},'unexpected isolated saves')
 oh=hf(output);baseline=proof['baseline_evidence']['baseline_owned'];raw=raw_proof(output,dev/a.bin/'lzo2.dll',oh,[f,s],baseline);z={'status':'ACTUAL_SLOT14_CREATE_NATIVE_UI_KEYS_AND_CANONICAL_SAVE_PASS','genuine_seed_sha':p.SHA,'output_sha':oh,'output_relative':output.relative_to(dev).as_posix(),'ids':[f,s],'baseline_owned':{str(k):v for k,v in baseline.items()},'native_transient_bolt_create':proof['baseline_evidence']['actual_snapshot']['native_transient_bolt'],'raw_output':raw,'manifest_sha':hf(x['app']/MANIFEST),'probe_sha':hf(probe(x)),'runner':rr,'actual_log':proof,'ui':ui,'paired_data_mode':m['paired_data_mode'],'isolated_paired_final_data':m['paired_context']['clone_final_data'],'scope':'Actual inventory and hotkeys, canonical v137 native save CSE ownership. Physical slot persistence needs isolated reload.'};h.put_new(x['app']/SEAL,json.dumps(z,indent=2,ensure_ascii=True).encode('ascii'));print(json.dumps(z,indent=2,ensure_ascii=True))

def check_reload(dev,a):
 h.no_engine();x,m,_=manifest(dev,a);source,z=sealed_source(dev,a);require(hf(source)==m['source_sha'] and m['create_seal_sha']==hf(paths(dev,a,'create')['app']/SEAL),'actual create seal changed');lines=probe(x).read_text('ascii').splitlines();pr=check_diagnostic_markers(x,lines,'reload');pr['native_dispatches']=native_dispatch_evidence(lines,'reload');require([pr['full'],pr['short']]==z['ids']==m['ids'] and {str(k):v for k,v in pr['baseline_evidence']['baseline_owned'].items()}==z['baseline_owned']==m['sealed_input_baseline'],'actual reload exact disposable/baseline IDs differ');ui=ui_evidence(x,a,lines);rr,text=actual_runner(dev,a,x,m);require(not re.search(r"^\* Game .+?\.scop is successfully saved",text,re.M) and len(list((x['app']/'savedgames').glob('*.scop')))==1,'reload must not create another save');out={'status':'ACTUAL_SLOT14_NATIVE_UI_HOTKEYS_AND_SAME_SAVE_RELOAD_PASS','genuine_seed_sha':p.SHA,'sealed_create_output_sha_unchanged':hf(source),'actual_reloaded_copy_sha_unchanged':hf(x['app']/'savedgames'/(x['save']+'.scop')),'ids':z['ids'],'creation_seal_sha':m['create_seal_sha'],'manifest_sha':hf(x['app']/MANIFEST),'probe_sha':hf(probe(x)),'runner':rr,'actual_log':pr,'ui':ui,'native_transient_bolt_create':z['native_transient_bolt_create'],'native_transient_bolt_reload':pr['baseline_evidence']['actual_snapshot']['native_transient_bolt'],'paired_data_mode':m['paired_data_mode'],'isolated_paired_final_data':m['paired_context']['clone_final_data'],'scope':'Controlled virtual full and short sections physical slot14+2, genuine ordinary native input in isolated 1920x1200 profile. Other virtual items, other aspect/skins, controls 5/6/7 and campaign are not claimed.'};h.put_new(x['app']/'slot14_reload_evidence.json',json.dumps(out,indent=2,ensure_ascii=True).encode('ascii'));print(json.dumps(out,indent=2,ensure_ascii=True))

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--game-root',type=Path,required=True);ap.add_argument('--tag',required=True);ap.add_argument('--phase',choices=['create','reload'],default='create');ap.add_argument('--bin',required=True);ap.add_argument('--stage-report',required=True);ap.add_argument('--verified-report',required=True);ap.add_argument('--stage-sha',required=True);ap.add_argument('--verified-sha',required=True);ap.add_argument('--build-patch',required=True);ap.add_argument('--paired-data-mode',choices=['isolated-old','live-final'],required=True);ap.add_argument('--sequence',type=int,default=0);ap.add_argument('--verb');ap.add_argument('--x',type=float);ap.add_argument('--y',type=float);ap.add_argument('--screenshot');ap.add_argument('--review-open-sha');ap.add_argument('--baseline-signature')
 g=ap.add_mutually_exclusive_group(required=True);g.add_argument('--verify-stage',action='store_true');g.add_argument('--prepare',action='store_true');g.add_argument('--ui-step',action='store_true');g.add_argument('--approve-baseline',action='store_true');g.add_argument('--seal',action='store_true');g.add_argument('--check',action='store_true');a=ap.parse_args();dev=a.game_root.resolve(strict=True);require(dev.name.casefold().endswith(' dev') and re.fullmatch(r'[a-z0-9]{1,10}',a.tag),'DEV and safe tag only');require(re.fullmatch(r'WAVE15(?:_[A-Z0-9]+)*_BUILD_STAGE\.json',a.stage_report) and re.fullmatch(r'WAVE15(?:_[A-Z0-9]+)*_BUILD_VERIFIED\.json',a.verified_report),'explicit Wave15 report names only')
 if a.verify_stage:print(json.dumps({'status':'EXACT_ROOT_NEW_STAGE_AND_PAIRED_POSTIMAGES_VERIFIED','build':verify_stage(dev,a),'paired_context':expected_files(dev,a.paired_data_mode)},indent=2));return
 if a.prepare:prepare(dev,a);return
 if a.ui_step:ui_step(dev,a);return
 if a.approve_baseline:approve_baseline(dev,a);return
 if a.seal:require(a.phase=='create','create seal phase only');seal_create(dev,a);return
 require(a.phase=='reload','reload check phase only');check_reload(dev,a)
if __name__=='__main__':main()
