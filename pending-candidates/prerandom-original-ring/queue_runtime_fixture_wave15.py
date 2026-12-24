#!/usr/bin/env python3
"""Root-exclusive, exact Wave15 adaptation of the independent q01 queue probe.
Plan/prepare/gate/check only; never launches an engine or edits live gamedata.
The original Wave14 fixture and mechanics probe remain byte-identical.
"""
from pathlib import Path
import argparse,hashlib,importlib.util,json,re,shutil,subprocess,sys,time
P=Path(__file__).resolve().parent
STAGE='21af6860eb7b87c9041e1995c60111a791fcd2990f4d087b39550950a29fa3d4';VERIFIED='f305f513f404271c59acd33c199089e35ead67320fd778c81a09c35a8897ef52';CHAIN='0611b6fa4ba9a41207b15ed971877b91a0fc547b359b07bb2a7907b39f639ff7';BUILD='wave15-frozen97-native-patch-groups-shotgun-slot14-satiety-outfit-repair';COMMIT='ebfe2458295a73b4e3e1c011576a5f621f629ce4';BIN='bin_ixray_wave15';GAME='0a86a1a3098abc2bdfb567cb5af35f2e737b9d0d88056d66daf3e204a051eaa2';LUA='09fd13282c381f5b9afae3debb986474656d466006c80591e9da251f0ddcc47c';LUA_DEPLOY='87f46652195e4f1fa2c5fe90f6f26ca6f6e938339c99f11d5075989ac39285e5'
BEFORE_SYSTEM='520aa45f9d1115f4077950630dc87e2d0fbb98859dfaa3a7aaaa0e2203f76ef6';SYSTEM='c51d59cabff190899be416dfaefcd06c337fc621f3ee22aa9a6b1577ae523848';SCHEMA='81d29909fbecdc6cabee0b20006425def4c6f7bbe6e2e3dfb957a5d9aa016a3a';REPAIR='fa8df49ae001ec2e5893cf7d55ab8360a3d866d772e82566ad8d145c98e80184'
BASE_FIXTURE='6920cde9a9b8b990ac29201487d2f976f810e293b293d8451db47fa15d604e01';PROBE='b7bd3d85de4b53b3be9fd25b64fd0bf43eb2702b62bb4727c69f7f54dc509b6d';VERIFY='898c328cdcb8588ea0e8e2ca576c98fbd84cb5e92230007b7197ca9993357922'
PAIRS=(
 ('GAMEDATA_SHOTGUN_SLOT14_CONFIG.json','op22-gamedata-shotgun-slot14-config.patch','6025d09e4d508d98a9219160144be2e30eb9aff56ef690218a3493571f822f7f','e2fb08a2e4365fa95dcee664ced0c47a43266c210c0ac60edd0d51b42c6de2fe'),
 ('GAMEDATA_LEGACY_SATIETY_AFTER_SHOTGUN_SLOT14.json','op22-gamedata-legacy-satiety-after-shotgun-slot14.patch','28874222fb3b38bc08f74622ed8f94cbf7b8e052c567064d759a2eb119be0a40','8f4adecf1b4ba97cdaefbab43e43c23bd2a9b93cd9f94c8757dd31f9c0e72c6a'),
 ('GAMEDATA_SHOTGUN_SLOT14_UI.json','op22-gamedata-shotgun-slot14-ui.patch','59cc31fbedce84dcd7e60dc1d38fc5b9cec927af8b723ec5b8ad9b1a8eb228bb','4031034b6c3dfea60e5ecacc5e08ddc9be02ec17c38e012420561ffe1d6ee186'),
 ('GAMEDATA_SHOTGUN_SLOT14_LABELS.json','op22-gamedata-shotgun-slot14-labels.patch','d79099f1c4b4708ee14d0dd7455299a76a1b4334dcd70d35cb3ee267c2e7432e','f9a6aa5167e455f474d5f25f0004b6745a0f6f3c951f177a017db9a220deff07'),
 ('GAMEDATA_LEGACY_OUTFIT_REPAIR_DROP.json','op22-gamedata-legacy-outfit-repair-drop.patch','49fdecb7bddf7c13f1455467147e291d31b2b827f274f53ed70856207fa3378c','6c3b40fc14b073879a55e6cf78e41bd35d1d1832894c8b15b565e5e9e8533f46'))
LIVE_LUA={'gamedata/scripts/m_netpk.script':SCHEMA,'gamedata/scripts/actor_menu.script':'fa0f8dcd95d3dce625ce32e8d8642578bb33b4cd88e2de7c5322d9cdc7c9cdb2','gamedata/scripts/pda_addons.script':'7d6731d16988e8541c4debbd2721cd50da81647260d926173c97b13ac17a98d1'}
PE=('xrEngine.exe','xrGame.dll','xrScripts.dll','xrCore.dll','xrEngineCore.dll','xrUI.dll','xrRender_R2.dll');EXTRA=('lua51.dll','lzo2.dll')
H=lambda b:hashlib.sha256(b).hexdigest()
def hf(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def req(ok,msg):
 if not ok:raise ValueError(msg)
def readj(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def load(name,p):
 s=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

def native(repo,dev,a):
 req((a.stage_sha,a.verified_sha,a.build_patch)==(STAGE,VERIFIED,BUILD),'explicit root confirmed Wave15 exact identity required')
 st=repo/'docs/WAVE15_BUILD_STAGE.json';vr=repo/'docs/WAVE15_BUILD_VERIFIED.json';ch=repo/'docs/WAVE15_NATIVE_CHAIN_DEPLOYMENT.json'
 req((hf(st),hf(vr),hf(ch))==(STAGE,VERIFIED,CHAIN),'root Wave15 stage/build/source chain report changed');j=readj(st);k=readj(vr);c=readj(ch);build=k['build']
 req(j['target']=='dev/'+BIN and j['existing_bin_unchanged'] is True and j['file_count']==58 and j['build_directory']==k['directory'] and build['status']=='success' and build['commit']==COMMIT and build['configuration']=='RelWithDebInfo' and build['patch']==BUILD,'wrong root Wave15 stage/build')
 req(c['status']=='verified' and c['source_commit']==COMMIT and c['patch_count']==97 and c['source_file_count']==167 and len({x['patch'] for x in c['steps']})==97,'wrong root native chain scope')
 source=(repo/'.local/ixray-source').resolve(strict=True);req(subprocess.check_output(['git','-C',str(source),'rev-parse','HEAD']).decode().strip()==COMMIT,'pinned native source moved');final={x['canonical_git_file']:x['after_sha256'] for x in c['steps']};req(len(final)==167,'wrong final native source count')
 for n,expected in final.items():
  p=(source/n).resolve(strict=True);req(p.is_relative_to(source/'src') and hf(p)==expected,'actual native97 source postimage differs '+n)
 files={x['name']:x for x in j['files']};pairs={x['binary']:x for x in k['verified_module_pdb_pairs']};req(len(files)==58 and set(pairs)==set(PE) and set((*PE,*EXTRA))<=files.keys(),'incomplete stage file/PE set');d=(dev/BIN).resolve(strict=True);req(d.parent==dev and files['xrGame.dll']['sha256']==GAME and files['lua51.dll']['sha256']==LUA,'foreign native binary hashes');actual={};pdbs={};codeview={}
 def exact(n):
  p=(d/n).resolve(strict=True);req(p.parent==d and p.stat().st_size==files[n]['size'] and hf(p)==files[n]['sha256'],'actual staged file changed '+n);actual[n]=files[n]['sha256'];return p
 for n in (*PE,*EXTRA):exact(n)
 sys.path.insert(0,str(repo/'tools'));from read_pdb_ids import inspect as inspect_pe;from verify_local_build import pdb_id
 for n in PE:
  x=pairs[n];req(x['sha256']==files[n]['sha256'] and x['bytes']==files[n]['size'] and len(x['matching_pdbs'])==1,'PE record mismatch '+n);m=x['matching_pdbs'][0];pn=m['name'];req(pn==n.rsplit('.',1)[0]+'.pdb' and pn in files and m['sha256']==files[pn]['sha256'] and m['bytes']==files[pn]['size'],'PDB report identity mismatch '+pn);p=exact(pn);cv=inspect_pe(d/n)['codeview'];guid,age=pdb_id(p)
  req(len(cv)==1 and cv[0]['pdb_name']==pn and guid.lower()==cv[0]['guid'].lower()==m['guid'].lower() and age==cv[0]['age']==m['age'],'actual PE/PDB GUID/age mismatch '+n);pdbs[pn]=actual[pn];codeview[n]={'pdb':pn,'guid':guid,'age':age}
 return {'bin':BIN,'chain_sha':CHAIN,'stage_sha':STAGE,'verified_sha':VERIFIED,'build_patch':BUILD,'engine_sha':actual['xrEngine.exe'],'game_sha':actual['xrGame.dll'],'lua_sha':actual['lua51.dll'],'pdbs':pdbs,'codeview':codeview,'checked_files':actual}

def paired(repo,dev,mode):
 req(mode in ('clone-old-all','clone-repair-only','live-final'),'explicit paired mode required');rp=repo/'docs/WAVE15_VERIFIED_LUA_DEPLOYMENT.json';req(hf(rp)==LUA_DEPLOY,'root verified Lua report differs');lr=readj(rp);req(lr['status']=='deployed_exact_on_dev','root verified Lua not deployed');req({x['file']:x['sha256'] for g in lr['groups'] for x in g['files']}==LIVE_LUA,'root verified Lua report files differ')
 for n,d in LIVE_LUA.items():
  p=(dev/n).resolve(strict=True);req(p.is_relative_to(dev/'gamedata/scripts') and hf(p)==d,'actual verified deployed Lua changed '+n)
 delta=load('queue_delta',repo/'tools/verify_native_patch_chain.py');steps={}
 for mn,pn,mh,ph in PAIRS:
  m=repo/'patches'/mn;p=repo/'patches'/pn;req(hf(m)==mh and hf(p)==ph,'root exact paired patch/manifest changed '+mn);j=readj(m);req(j['patch_sha256']==ph,'manifest/patch hash mismatch '+mn)
  chunks={x.splitlines()[0].decode():re.split(rb'(?m)^diff --git ',x,1)[0] for x in re.split(rb'(?m)^--- a/',p.read_bytes())[1:]};req(set(chunks)=={z['file'] for z in j['files']} and len(chunks)==len(j['files']),'patch paths mismatch '+mn)
  for z in j['files']:
   n=z['file'];req(n.startswith(('gamedata/configs/','gamedata/scripts/')),'unsafe paired path '+n);seq=steps.setdefault(n,[])
   if seq:req(seq[-1]['after']==z['before_sha256'],'paired sequence discontinuity '+n)
   seq.append({'before':z['before_sha256'],'after':z['after_sha256'],'patch_sha':ph,'section':chunks[n]})
 req(len(steps)==8 and len(steps['gamedata/configs/system.ltx'])==2 and steps['gamedata/configs/system.ltx'][0]['before']==BEFORE_SYSTEM and steps['gamedata/configs/system.ltx'][-1]['after']==SYSTEM and steps['gamedata/scripts/repair_check.script'][-1]['after']==REPAIR,'unexpected paired configuration/repair group')
 live={};clone={};audit={};out={}
 for n,seq in steps.items():
  p=(dev/n).resolve(strict=True);req(p.is_relative_to(dev/'gamedata'),'unsafe paired path '+n);b=p.read_bytes();is_old=(mode=='clone-old-all' or (mode=='clone-repair-only' and n=='gamedata/scripts/repair_check.script'));req(H(b)==(seq[0]['before'] if is_old else seq[-1]['after']),'explicit '+mode+' exact live hash mismatch '+n);live[n]=H(b)
  if is_old:
   for e in seq:req(H(b)==e['before'],'paired clone preimage differs '+n);b=delta.apply_delta(b,e['section']);req(H(b)==e['after'],'paired clone postimage differs '+n)
   out[n]=b
  clone[n]=H(b);req(clone[n]==seq[-1]['after'],'clone final not exact '+n);audit[n]=[{k:v for k,v in e.items() if k!='section'} for e in seq]
 req(len(out)=={'clone-old-all':8,'clone-repair-only':1,'live-final':0}[mode],'coherent clone paired overlay set mismatch');return {'mode':mode,'native_chain_sha':CHAIN,'verified_live_lua':LIVE_LUA,'verified_lua_deployment_sha':LUA_DEPLOY,'live_data_preimages':live,'clone_final_data':clone,'delta_audit':audit},out

def adapt(repo,dev,a):
 for n,h in (('queue_runtime_fixture.py',BASE_FIXTURE),('op22_prerandom_runtime_probe.script',PROBE),('verify.py',VERIFY)):req(hf(P/n)==h,'exact original queue fixture component changed '+n)
 b=load('q01_mechanics',P/'queue_runtime_fixture.py');pair,overlays=paired(repo,dev,a.pair_mode);stage=native(repo,dev,a)
 b.BIN=BIN;b.SCHEMAS={SCHEMA};b.SYSTEM=pair['live_data_preimages']['gamedata/configs/system.ltx'];b.native=lambda r,d:stage
 orig_report=b.report
 def stage_report(r,d,m,phase,run):
  rr=readj(r/'.local/reports/runtime'/(run+'.json'));req(rr['bin']==BIN,'native runner did not launch exact Wave15 bin');ev,log=orig_report(r,d,m,phase,run);return dict(ev,actual_bin=rr['bin'],exact_stage_sha=STAGE,exact_game_sha=GAME),log
 b.report=stage_report
 h,paths,m,payload,fs,params,source,old,refs=b.preplan(repo,dev,a.tag);config_payload={}
 for n,v in overlays.items():
  if n.startswith('gamedata/scripts/'):
   rel=n.removeprefix('gamedata/scripts/');req(rel not in payload,'overlap with test payload '+n);h.compile_only(v,dev/BIN/'lua51.dll');payload[rel]=v
  else:config_payload[n.removeprefix('gamedata/configs/')]=v
 # Even live-final exact repair bytes must parse under the target native Lua DLL.
 h.compile_only(overlays.get('gamedata/scripts/repair_check.script',(dev/'gamedata/scripts/repair_check.script').read_bytes()),dev/BIN/'lua51.dll')
 m.update(wave15_exact_variant=True,paired_data_context=pair,live_system_sha=b.SYSTEM,clone_system_sha=SYSTEM,payload_hashes={k:H(v) for k,v in payload.items()},paired_config_payload_hashes={k:H(v) for k,v in config_payload.items()})
 return b,h,paths,m,payload,config_payload,fs,params,source,old,refs

def verify_aliases(repo,dev,info):
 b,h,paths,base,payload,cp,fs,params,source,old,refs=info;app,clone,config,cfg=paths;m=readj(app/'queue_manifest.json');req(all(m[k]==v for k,v in base.items()),'actual fixture manifest mismatch');req(hf(cfg)==m['fsltx_sha'] and hf(app/'savedgames'/(m['input']+'.scop'))==hf(source)==b.SAVE and hf(clone/'op22_compat.script')==b.AFTER and hf(config/'op22_params.ltx')==m['pause_after_sha'],'actual isolated source/patch aliases changed');req(all(hf(clone/k)==v for k,v in m['payload_hashes'].items()) and all(hf(config/k)==v for k,v in m['paired_config_payload_hashes'].items()),'actual probe/binder/paired payload changed')
 for n,v in {**m['paired_data_context']['clone_final_data'],**m['paired_data_context']['verified_live_lua']}.items():
  p=clone/n.removeprefix('gamedata/scripts/') if n.startswith('gamedata/scripts/') else config/n.removeprefix('gamedata/configs/');req(hf(p)==v,'actual paired cloned data changed '+n)
 return m

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo',required=True,type=Path);p.add_argument('--game',required=True,type=Path);p.add_argument('--tag',required=True);p.add_argument('--pair-mode',required=True,choices=('clone-old-all','clone-repair-only','live-final'));p.add_argument('--stage-sha',required=True);p.add_argument('--verified-sha',required=True);p.add_argument('--build-patch',required=True);p.add_argument('--phase',choices=('create','reload'),default='create');p.add_argument('--engine-log',type=Path);p.add_argument('--run-tag');g=p.add_mutually_exclusive_group(required=True);g.add_argument('--plan',action='store_true');g.add_argument('--prepare',action='store_true');g.add_argument('--release',action='store_true');g.add_argument('--check-create',action='store_true');g.add_argument('--prepare-reload',action='store_true');g.add_argument('--check-reload',action='store_true');a=p.parse_args();repo=a.repo.resolve(strict=True);dev=a.game.resolve(strict=True);req(dev.name.casefold().endswith(' dev') and re.fullmatch('q15[a-z0-9_]{1,11}',a.tag),'unsafe DEV/tag; dedicated q15 alias required')
 info=adapt(repo,dev,a);b,h,paths,m,payload,cp,fs,params,source,old,refs=info;app,clone,config,cfg=paths
 if a.plan or a.prepare:
  req(all(not q.exists() for q in paths),'existing isolated alias');print(json.dumps(m,indent=2))
  if a.plan:return
  h.no_engine();src=dev/'gamedata/scripts';cs=dev/'gamedata/configs';h.require_plain_tree(src);h.require_plain_tree(cs);template=dev/'_appdata_ixray_';h.require_plain_tree(template/'settings');m.update(prepared_ns=time.time_ns(),live_scripts_tree_sha=h.tree_hash(src),live_config_tree_sha=h.tree_hash(cs));app.mkdir();[(app/k).mkdir() for k in ('savedgames','logs','screenshots')];shutil.copytree(template/'settings',app/'settings')
  for k in ('user.ltx','ixr_options.ixr'):
   if (template/k).is_file():shutil.copy2(template/k,app/k)
  b.put(app/'savedgames'/(m['input']+'.scop'),source.read_bytes());shutil.copytree(src,clone);shutil.copytree(cs,config)
  for base,items in ((clone,payload),(config,cp)):
   for k,v in items.items():
    q=(base/k).resolve();req(q.is_relative_to(base),'isolated alias path escape');q.write_bytes(v);req(q.read_bytes()==v,'isolated payload postimage mismatch '+k)
  (config/'op22_params.ltx').write_bytes(params);b.put(cfg,fs);req(h.tree_hash(clone,tuple(payload))==h.tree_hash(src,tuple(payload)) and h.tree_hash(config,('op22_params.ltx',*cp))==h.tree_hash(cs,('op22_params.ltx',*cp)) and h.tree_hash(src)==m['live_scripts_tree_sha'] and h.tree_hash(cs)==m['live_config_tree_sha'],'unexpected unrelated clone/live diff');req(hf(config/'system.ltx')==SYSTEM and hf(clone/'m_netpk.script')==SCHEMA and hf(clone/'repair_check.script')==REPAIR,'exact final paired clone invalid');m.update(clone_scripts_tree_sha=h.tree_hash(clone),clone_config_tree_sha=h.tree_hash(config));b.put(app/'queue_manifest.json',json.dumps(m,indent=2).encode());b.put(app/('op22_prerandom_'+a.tag+'.phase'),('OP22_PRERANDOM_NATIVE='+m['token']+':create\n').encode());print('PREPARE PASS; no game launch');return
 m=verify_aliases(repo,dev,info);prefix=app/('op22_prerandom_'+a.tag);phase=a.phase;head='OP22_PRERANDOM_NATIVE='+m['token']+':'+phase
 if a.release:
  req(a.engine_log is not None,'actual log required');l=a.engine_log.resolve(strict=True);req(l.is_relative_to((app/'logs').resolve(strict=True)) and l.name.startswith('ixray-') and l.stat().st_ctime_ns>=m['prepared_ns']-1000000000,'wrong actual log');text=l.read_text(encoding='cp1251',errors='replace');req(text.count('* End of synchronization A[1] R[1]')>=2 and 'FATAL ERROR' not in text and '[OP22 CONDITION] actor=0 legacy HUD independent condition-disable=1->0 god=0' in text and 'Loading DLL: xrRender_R2' in text,'actual native sync/condition/R2 incomplete');obs=Path(str(prefix)+'_'+phase+'.observe');req(obs.read_bytes().splitlines()[0]==head.encode(),'actual phase header absent');req(Path(str(prefix)+'.phase').read_bytes()==(head+'\n').encode(),'actual phase mismatch');b.put(Path(str(prefix)+'_'+phase+'.gate'),(head+':ACTUAL_SYNC\n').encode());print('ACTUAL_WAVE15_NATIVE_QUEUE_GATE_RELEASED '+phase);return
 h.no_engine();req(h.tree_hash(dev/'gamedata/scripts')==m['live_scripts_tree_sha'] and h.tree_hash(dev/'gamedata/configs')==m['live_config_tree_sha'] and h.tree_hash(clone)==m['clone_scripts_tree_sha'] and h.tree_hash(config)==m['clone_config_tree_sha'],'unrelated live/clone data changed during run');cr=a.run_tag or 'wave15-queue-'+a.tag+'-create';crp=app/'queue_create_evidence.json'
 if a.check_create:
  result=b.create_check(repo,dev,paths,m,source,old,refs,cr);result.update(wave15_exact_stage=m['native_stage'],paired_mode=a.pair_mode,clone_system_sha=SYSTEM,manifest_sha=hf(app/'queue_manifest.json'));b.put(crp,json.dumps(result,indent=2).encode());print(json.dumps(result,indent=2));return
 if a.prepare_reload:
  result=readj(crp);req(result['status']=='ACTUAL_NATIVE_QUEUE_CREATE_AND_CANONICAL_SAVE_PASS_RELOAD_PENDING' and hf(app/'savedgames'/result['actual_output_save'])==result['actual_saved_raw_proof']['save_sha'] and result['manifest_sha']==hf(app/'queue_manifest.json'),'actual raw create proof not accepted');p=Path(str(prefix)+'.phase');req(p.read_bytes()==('OP22_PRERANDOM_NATIVE='+m['token']+':create\n').encode(),'phase already changed');p.write_bytes(('OP22_PRERANDOM_NATIVE='+m['token']+':reload\n').encode());print('RELOAD PHASE PREPARED; no game launch');return
 result=readj(crp);req(result['status']=='ACTUAL_NATIVE_QUEUE_CREATE_AND_CANONICAL_SAVE_PASS_RELOAD_PENDING' and hf(app/'savedgames'/result['actual_output_save'])==result['actual_saved_raw_proof']['save_sha'] and result['manifest_sha']==hf(app/'queue_manifest.json'),'actual canonical save changed');rr,log=b.report(repo,dev,m,'reload',a.run_tag or 'wave15-queue-'+a.tag+'-reload');obs=Path(str(prefix)+'_reload.observe');s=obs.read_text(encoding='ascii');req('ACTUAL_QUEUE_RELOAD_PASS all_original_references_and_other_881_exact=true three_binary_rings_exact=true no_further_save=true' in s and 'ACTUAL_QUEUE_PARTIAL' not in s and s.splitlines()[0]=='OP22_PRERANDOM_NATIVE='+m['token']+':reload','actual reload incomplete');rows=re.findall(r'^ACTUAL_RELOAD_RING_EXACT label=(old|new1|new2) id=([A-Z0-9-]+) cursor=(\d+) preview=(-?\d+)$',s,re.M);req(rows==[(a['label'],a['id'],str(a['cursor']),str(a['preview'])) for a in result['records']],'actual reload identities/cursor differ');result.update(status='ACTUAL_NATIVE_QUEUE_CREATE_SAVE_RELOAD_PASS',native_reload_runner=rr,actual_reload_observe_sha=hf(obs));b.put(app/'queue_final_evidence.json',json.dumps(result,indent=2).encode());print(json.dumps(result,indent=2))
if __name__=='__main__':main()
