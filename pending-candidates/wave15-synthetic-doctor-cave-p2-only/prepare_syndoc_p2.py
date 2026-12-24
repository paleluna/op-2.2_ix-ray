#!/usr/bin/env python3
"""Prepare/check stationary original quick-medkit + healthy native checkpoint retry exclusively; no engine launch."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,math,re,shutil,sys,time
H=Path(__file__).resolve().parent;R=H.parent.parent;BASE=H.parent/'wave12-intended-route';PREVIOUS=H.parent/'wave13-intended-route'
sys.path.insert(0,str(R/'pending-candidates/wave11-postquest-load'));from prepare_postquest_load import require,put_new,tree_hash,no_engine,require_plain_tree,compile_only,config_bytes,config_alias,pause_off,PARAMS,PAUSE_BEFORE,ACTOR,SAVE,source_save,SAVE_ASCII
sys.path.insert(0,str(BASE));from soc_ai_route import Graph
sys.path.insert(0,str(PREVIOUS));sys.path.insert(0,str(H.parent/"wave14-stationary-heal-checkpoint"))
from verify_wave14_gate import verify_native,verify_cse_evidence,verify_pair_sources,assets as base_assets,SCHEMA,BIN,native_condition_log,SYSTEM,SYSTEM_AFTER
WEATHER_OBSERVER="913409fd877b4434bb3d15da28baad0fbf253b667249515a5fd063428e6ef037"
BASE_CONTROLLER="a16ed88d60c1ec7274fa669f3bd21eebc75de3210da515c2c47f47a0a40ccc1d"
SYNDOC_PROBE="9ebdd385b5c73edb8e07a33e080c387f91aa3f52457ff1b719ef3219c7c3e4f5"
SAVE="5f0bb4dee73b1983a7db15bf998aa2f181200be44c989951dc44e064082f81e2"
ORIGINAL_HEALTHY_PROOF="a8250de2676c42843e0efffcc83f3597b24720cdcf0ee902edbd647c6c7b5f8e"
REPORT93="d11421a8386264033838afced507ff8e03570353692e774297460ea96df294df"
ATLAS_REPORT="98436d8830da66bce8e831a5dc cfaac460e88b37719c74c83386076b1f500d60".replace(" ","")
SOURCES={
'gamedata/configs/gameplay/dialogs_arhara.xml':'274dca5b9d9313c3c7a24d6fd4dfe80a685466ce01eeb55b26e958e5de210b39',
'gamedata/scripts/sak.script':'2ea14a0f4352e61e557ed02c7f02cc7c82528b6831ed492aaca7032bd2561bf8',
'gamedata/scripts/arhara_dialog.script':'0cf6c3105fd0f396a5a520df33c14d6cb34fae5a37708d8f28b5dd3bf9c4c1fe',
'gamedata/scripts/spawn_restrictor.script':'5eee7fc74809f27e48bf4970c3eaa0ddee2cddd8c76b02d34a89c7ef22a98377',
'gamedata/scripts/kostya_dialog.script':'715ef93d2a65e232f07846258e100d15ec774e0ec1c4098d585569f7e12c1201',
'gamedata/scripts/spawn_level_changer.script':'2f2a1de07c9903e21d22e3e831c9b731c935aa3b8733c5298ff11cba08187cc3',
'gamedata/scripts/callbacks/callback_use.script':'385683c22e81cf5acc6c20d4493e85997e2516385d879d10837a7eab0909332f',
'gamedata/scripts/protected_items.script':'cd6b7f6ce91c5a225cce40236d06d5c17e6d6b3c4d1e6a4115b1e864730daf62',
'gamedata/configs/scripts/treasure/m_inventory_box16.ltx':'19d10c239307fb3db2f87a028c95058e14ffd03d98eb5fd3da42b97f838b49c6',
'gamedata/configs/scripts/val/bandit_krisyk_done_sr.ltx':'3efbd061b3fa2b9b5cd1fc8aa9448345796ffc869ae31f4e38eef81bdc7c5edd',
'gamedata/scripts/hide_wpn.script':'e25588a44243e43da609fcd3998626c3f3f30fa7e007f19d508f0a87a4db6dbc',
'gamedata/scripts/_g.script':'82f703aaec32582441c11fa4d034e048ab9a13b6ed2891dd804f04a98777729d',
'gamedata/scripts/snp.script':'f8b058bb110c29bcb283486056b639e816423385ba55c010c6ec751d8c949b6f'}
NATIVE_SOURCE={'src/xrGame/PhraseScript.cpp':'5e566785e1bb138d813af1d6e965698628639a95b4b3a959fac24caaae50bbf4','src/xrGame/PhraseDialog.cpp':'ca5509b261142273fbcbc61c7fbce3dc9b0100856ae0970856c4b6384a5bc6a3','src/xrGame/script_game_object2.cpp':'11d1b64f574ac7b81a1bfc10d0c620ce1c39612e404404f28b123f40c0509ffc','src/xrEngine/xr_level_controller.cpp':'1f6ffdbaa8e668a7a696765160969a3153c36593e816d7e6ea6e7ac27b280995','src/xrGame/level_script.cpp':'4f3f309dbde76a458f73bebc89b73f5eb21b955d269b1a746341be656ef18d1f','src/xrGame/xrServer.cpp':'79ccba797396666d545298c67b56086a2c70ce08a920f7e1b4e4a986dc17fb77','src/xrGame/game_sv_single.cpp':'16d16f10226b6f05b4abf63be4e8ad5fcb7b6bf055a04c8a8f0d546d6b8429bf','src/xrGame/script_game_object_inventory_owner.cpp':'3dc2531f8193348de8e7e704827af4652e16c2a9540aaac885242e83d3734445','src/xrGame/InventoryBox.cpp':'06e7840da1d99c6574ebc42415346b83dccac142b45a6ba84b0a62fff036d4c3'}
def exact_synthetic_sources(dev,clone_scripts=None,clone_configs=None):
 for rel,h in SOURCES.items():
  require(hf(dev/rel)==h,'exact original synthetic dependency changed '+rel)
  if clone_scripts is not None and rel.startswith('gamedata/scripts/'):require(hf(clone_scripts/rel[len('gamedata/scripts/'):])==h,'clone original quest dependency changed '+rel)
  if clone_configs is not None and rel.startswith('gamedata/configs/'):require(hf(clone_configs/rel[len('gamedata/configs/'):])==h,'clone original quest config changed '+rel)
 require(all(hf(R/'.local/ixray-source'/k)==v for k,v in NATIVE_SOURCE.items()),'exact native phrase/teleport contract changed');return {'gamedata':SOURCES,'native':NATIVE_SOURCE,'two_speaker_native_order':'TransferInfo before Actions, PhraseScript.cpp','synthetic_scope':'phrase0 helping_fox; phrase3 kordon_doctor_dialog_start and exact XML actions once; original potion callback target under test'}

def healthy_proof():
 q=R/'.local/agent-staging/actor-events/wave14-heal15/checkpoint_proof.json';report=R/'docs/RUNTIME_TEST_93_WAVE14_LEGACY_HUD_CONDITION_NATIVE_HEAL_QUICKSAVE_PASS.json';require(hf(q)==ORIGINAL_HEALTHY_PROOF and hf(report)==REPORT93,'actual healthy checkpoint proof changed');x=json.loads(q.read_bytes());y=json.loads(report.read_bytes());require(x['checkpoint_sha256']==SAVE and x['checkpoint_bytes']==2150016 and abs(x['raw_saved']['health']-.39644449949264526)<1e-8 and x['raw_medkit_id_absent']==39451 and y['sealed_checkpoint_verifier_sha']==ORIGINAL_HEALTHY_PROOF,'not actual healed native F5 checkpoint');return x

def source_save(dev):
 x=healthy_proof();q=(dev/x['checkpoint_save']).resolve(strict=True);require(q.is_relative_to((dev/'_appdata_ixray_early_heal15/savedgames').resolve(strict=True)) and q.is_file() and hf(q)==SAVE,'actual original F5 output changed');return q

def candidate_config(dev,clone=None):
 q=R/'docs/WAVE14_GAMEDATA_PAIRED_DEPLOYMENT.json';require(hf(q)=='9ea7b60e34e9ec93489c46e3af388d263d962e7cee3647e322be81dd412e4d03','exact Wave14 paired deployment proof changed');m=json.loads(q.read_bytes());p=dev/'gamedata/configs'/SYSTEM;b=p.read_bytes();require(sha(b)==SYSTEM_AFTER==m['final_system_sha256'] and m['healthy_save_sha256']==SAVE and m['health_canonical_proof_sha256']==ORIGINAL_HEALTHY_PROOF,'wrong root deployed Wave14 paired system.ltx');
 if clone is not None:require(hf(clone/SYSTEM)==SYSTEM_AFTER,'isolated paired system changed')
 return b,{'live_system_sha':SYSTEM_AFTER,'isolated_system_sha':SYSTEM_AFTER,'paired_deployment_sha':hf(q)}

def verify_seed_records(dev,copy):
 spec=importlib.util.spec_from_file_location('v137_route15_reader',R/'pending-candidates/wave13-v137-runtime/retry-a02/v137_runtime_fixture.py');f=importlib.util.module_from_spec(spec);spec.loader.exec_module(f);h,e,rows=f.records(R,copy,dev/BIN/'lzo2.dll',137);require(h==SAVE,'raw actual healthy save hash mismatch');a=f.base_visual(rows[0]['state']);_,_,_,hp=a.take('BBBf');require(abs(hp-.39644449949264526)<1e-7 and 39451 not in rows and {i:x['section'] for i,x in rows.items() if x['parent']==0}=={1:'device_torch',2:'device_pda',39450:'wpn_pm'},'raw healthy actor baseline changed');expected={6032:('stalker','esc_stalker_0000',65535),6036:('wpn_izh43_obrez','wpn_izh43_obrez6036',6032),39197:('ammo_410_dart','ammo_410_dart39197',6032),39198:('device_pda_npc','device_pda_npc39198',6032),6423:('physic_destroyable_object','esc_box_arhara',65535),5536:('stalker_antisniper','esc_bridge_soldier5',65535),6138:('inventory_box','l01_escape_inventory_box_0003',65535)};require(all((rows[i]['section'],rows[i]['name'],rows[i]['parent'])==v for i,v in expected.items()),'actual original corpse/loot/farm/bridge targets differ');return {'actual_seed_sha':h,'raw_health':hp,'raw_corpse_and_targets':{str(i):{k:rows[i][k] for k in ('section','name','parent','state_sha')} for i in expected},'medkit_absent':39451,'original_live_story_scope':'unchanged verified report93'}

def assets(dev,clone_scripts=None,clone_configs=None,strict_schema=True):
 m=base_assets(dev,clone_scripts,clone_configs,strict_schema);_,pair=candidate_config(dev,clone_configs);m['wave14_isolated_config_pair']=pair;p=R/'pending-candidates/wave13-ui-chain/viewer-fonts/VIEWER_FONTS.json';font=json.loads(p.read_bytes());require(font['patch_sha256']=='e11a69b77bef2d8595f343cfee18914ed203475185e87c49f8db7aef0fa4bdcb' and len(font['files'])==4,'exact viewer font delta changed');files={}
 for x in font['files']:
  name=x['file'];require(name.startswith('gamedata/configs/ui/') and hf(dev/name)==x['after_sha256'],'root has not applied exact verified viewer font-only patch '+name)
  if clone_configs is not None:require(hf(clone_configs/name[len('gamedata/configs/'):])==x['after_sha256'],'isolated viewer font clone changed '+name)
  files[name]=x['after_sha256']
 m['verified_viewer_font_after']=files
 aq=R/'docs/WAVE14_CHARGER_ATLAS_DEPLOYMENT.json';ar=R/'docs/RUNTIME_TEST_94_WAVE14_NATIVE_CHARGER_QUIT_ATLAS_PASS_CONTAINER_SAFETY_ABORT.json';require(hf(aq)=='45ce4dedac70940b632caf312adf07c38fb7b180ffcdf2bf9390d5a3ecb02bca' and hf(ar)==ATLAS_REPORT,'exact actual atlas deployment and report changed');az=json.loads(aq.read_bytes());at={}
 for x in az['files']:
  name=x['file'];require(hf(dev/name)==x['sha256'],'current live actual atlas descriptor differs')
  if clone_configs is not None:require(hf(clone_configs/name[len('gamedata/configs/'):])==x['sha256'],'isolated atlas descriptor differs')
  at[name]=x['sha256']
 require(len(at)==2,'unexpected atlas descriptor scope');m['wave14_atlas_after']=at;m['synthetic_source_contract']=exact_synthetic_sources(dev,clone_scripts,clone_configs);return m
REL='binders/bind_actor.script';MOD='op22_syndoc_p2_probe.script'
ROUTES={'l01_escape': ('CORDON_FARM_AI_ROUTE.json', '7f1afef19416a687b60be5bf564ea3e40e721f880ad0cba724678f7e23255e5a', '26b13aa78aad4f745187286535301b965f811481ed6c26c019a451afc4b9f234'), 'farm': ('CORDON_FARM_AI_ROUTE.json', '7f1afef19416a687b60be5bf564ea3e40e721f880ad0cba724678f7e23255e5a', '26b13aa78aad4f745187286535301b965f811481ed6c26c019a451afc4b9f234'), 'bridge': ('CORDON_FARM_BRIDGE_AI_ROUTE.json', '621c8c557a2eabd040dd31554805f5ccbfa67d61ee089d03b74ed7111c73779f', '26b13aa78aad4f745187286535301b965f811481ed6c26c019a451afc4b9f234'), 'doctor': ('CORDON_BRIDGE_DOCTOR_AI_ROUTE.json', '8dcadb921f6d576a7907e58c496baf5a0a4febb4e312d31b97afc6fff395457f', '26b13aa78aad4f745187286535301b965f811481ed6c26c019a451afc4b9f234'), 'stash': ('CORDON_DOCTOR_STASH_AI_ROUTE.json', '2f5255293cbd49a0403781a7e6f7ada5cdbbd3a11cf40aa15a5a670642246b09', '26b13aa78aad4f745187286535301b965f811481ed6c26c019a451afc4b9f234'), 'peshera': ('PESHERA_MINER_AI_ROUTE.json', '8758a6786a23b5b66028434f8ddef8c3087d9359d5ce9f6a78987f3057c785a6', 'fd6a24d9d8fcb3e0c03769af444b665cf46ff31962e43cc317dca29d2d67fde0')}
SUPPLIES=H.parent/'original-early-supplies-audit';MAP='26b13aa78aad4f745187286535301b965f811481ed6c26c019a451afc4b9f234'
ROUTES['l01_escape']=ROUTES['corpse']=('OP22_START_FARM_CORPSE_AI_ROUTE.json','7e0afd306256ae803cedb9f67ce45ebf513c7c61f1d47f699399ea2d19d39faa',MAP)
ROUTES['farm']=('OP22_FARM_CORPSE_CACHE_AI_ROUTE.json','e587fe3abe0d846306888fee8340839c7798421d588cd882fbe477daeda940c8',MAP)
sha=lambda b:hashlib.sha256(b).hexdigest();hf=lambda p:sha(p.read_bytes())
def paths(dev,tag):
 out=[dev/('_appdata_ixray_early_'+tag),dev/('_op22_early_scripts_'+tag),dev/('_op22_early_configs_'+tag),dev/('fsgame_early_'+tag+'.ltx')]
 for p in out:require(p.resolve().parent==dev,'fixture path escape')
 return out
def route_literal(dev):
 g=Graph(dev/'gamedata/levels/l01_escape/level.ai');v=Graph(dev/'gamedata/levels/peshera/level.ai');require(g.sha==MAP and v.sha=='fd6a24d9d8fcb3e0c03769af444b665cf46ff31962e43cc317dca29d2d67fde0','original native AI map identity changed');q=v.pos(32280);require(math.dist(q,(-.0678484,-2.0694215,-12.2943668))<1.5,'original Cave entry native vertex mismatch');data={'source_current_actual_actor_nav_only':{'cordon_map_sha':g.sha,'fixture_relocation':False,'original_stash_client_required':6138,'report100_relocation_partial':True},'actual_quest_transition_target_only':{'id':32280,'pos':q,'map_sha':v.sha,'no_fixture_level_transfer':True}};return json.dumps(data,ensure_ascii=True,separators=(',',':')).encode('ascii'),data

def edit(raw,body,tag,app,scripts,configs,token,route,drive=False):
 require(drive,'explicit synthetic pilot arm required');body=(H/MOD).read_bytes();require(sha(body)==SYNDOC_PROBE,'reviewed synthetic probe changed');weather=(PREVIOUS/'cave_weather_observer.lua').read_bytes();require(sha(weather)==WEATHER_OBSERVER,'reviewed passive cave weather observer changed')
 nl=b'\r\n' if b'\r\n' in raw else b'\n';a=b'\tamk.oau_watchdog = 0'+nl+b'\tamk.oau_reason=""'+nl+b'end'+nl;require(raw.count(a)==1,'binder update anchor')
 b=raw.replace(a,a[:-len(b'end'+nl)]+b'\top22_syndoc_p2_probe.tick(self.object)'+nl+b'end'+nl,1);a=b'function actor_binder:net_destroy()'+nl;require(b.count(a)==1,'binder destroy anchor');b=b.replace(a,a+b'\top22_syndoc_p2_probe.stop()'+nl,1)
 for k,v in (('TAG',tag.encode()),('APP',app.encode()),('SCRIPTS',scripts.encode()),('CONFIGS',configs.encode()),('TOKEN',token.encode()),('WEATHER',weather)):
  a=('@@'+k+'@@').encode();require(body.count(a)==1,'bad fixture token');body=body.replace(a,v,1)
 require(b'@@' not in body,'unexpanded synthetic token');return b,body

def session(dev,tag,source_copy,full=False):
 app,scripts,configs,cfg=paths(dev,tag);m=json.loads((app/'early_manifest.json').read_bytes());require(m['tag']==tag and m['game_root']==str(dev) and m['native_bin_name']==BIN and m['schema_sha']==SCHEMA,'wrong Wave14 session')
 require(verify_pair_sources(m['native_pair_sources']['chain_sha'])==m['native_pair_sources'],'native source pairing changed')
 native,_=verify_native(dev,R/'docs/WAVE14_BUILD_STAGE.json',BIN,m['native_stage'],full,expected=m['expected_native_reports']);require(native==m['native_stage'],'native exact stage changed')
 require(verify_cse_evidence(dev,dev/m['schema_evidence']['proof']['path'])==m['schema_evidence'],'historical actual Wave13 v137 evidence changed')
 require(assets(dev,scripts,configs)==m['paired_assets'],'live or isolated weather/shader/legacy prerequisites changed')
 ev=app/('op22_syndoc_'+tag+'.observe');gate=ev.with_suffix('.gate');header='OP22_SYNTHETIC_DOCTOR_CAVE='+m['token'];require(m['scope']=='synthetic_Doctor_prerequisites_actual_potion_Cave_target_only_no_relocation' and m['explicit_synthetic_arm'] is True,'not explicit synthetic manifest');require(ev.is_file() and ev.read_bytes().splitlines()[0]==header.encode(),'actual session header mismatch')
 src=source_save(dev);require(hf(src)==hf(source_copy)==hf(app/'savedgames'/(SAVE_ASCII+'.scop'))==SAVE,'source or isolated input changed')
 live=(dev/'gamedata/scripts').resolve(strict=True);require(hf(live/REL)==ACTOR and hf(live/'m_netpk.script')==m['live_schema_sha'],'live scripts changed')
 require(hf(dev/'gamedata/configs'/PARAMS)==PAUSE_BEFORE and hf(configs/PARAMS)==m['pause_after_sha'] and hf(scripts/REL)==m['actor_clone_sha'] and hf(scripts/MOD)==m['probe_sha'] and hf(scripts/'m_netpk.script')==SCHEMA and hf(cfg)==m['config_sha'],'live/clone exact hash mismatch')
 return app,m,ev,gate,header

def actual_r2_cache(app):
 root=app/'shaders_cache/r2';rows=[]
 for x in sorted(root.glob('combine_1_*.ps/*')):
  if not x.is_file():continue
  q=x.resolve(strict=True);require(q.is_relative_to(root.resolve(strict=True)),'unsafe native shader cache');b=q.read_bytes();rows.append({'file':q.relative_to(app).as_posix(),'sha256':sha(b),'legacy_uniform':b'L_soc_legacy_environment\x00' in b,'native_ps_bytecode':b[8:12]==bytes.fromhex('0003ffff')})
 require(rows and all(x['native_ps_bytecode'] for x in rows) and any(x['legacy_uniform'] for x in rows),'actual paired R2 deferred shader bytecode absent or ambiguous')
 return rows

def release(dev,tag,copy,log):
 app,m,ev,gate,header=session(dev,tag,copy,True);require(not gate.exists(),'gate already released');log=log.resolve(strict=True);require(log.is_relative_to((app/'logs').resolve(strict=True)) and log.name.startswith('ixray-') and log.suffix.lower()=='.log' and log.stat().st_ctime_ns>=m['prepared_ns']-1000000000,'wrong actual log')
 b=log.read_bytes();rows=[i+1 for i,l in enumerate(b.splitlines()) if l.strip()==b'* End of synchronization A[1] R[1]'];require(len(rows)>=2,'waiting for actual second sync');require(b'Loading DLL: xrRender_R2' in b and b'FATAL ERROR' not in b,'actual native R2 load not proven');caches=actual_r2_cache(app);native_condition=native_condition_log(b);require(native_condition['line']<rows[-1],'condition clear was not within actual native spawn before second sync');g=(header+':ACTUAL_SYNC_AND_EXPLICIT_SYNTHETIC_ARM\n').encode();put_new(gate,g);out={'native_condition_spawn':native_condition,'r2_active_cache':caches,'engine_log':log.relative_to(dev).as_posix(),'observed_log_sha256':sha(b),'sync_marker_lines':rows,'gate_sha256':sha(g),'released_epoch':time.time()};put_new(app/'sync_gate.json',json.dumps(out,indent=2).encode('ascii'));print(json.dumps(out,indent=2))

def check(dev,tag,copy):
 app,m,ev,gate,header=session(dev,tag,copy,True);require(gate.read_bytes()==(header+':ACTUAL_SYNC_AND_EXPLICIT_SYNTHETIC_ARM\n').encode(),'actual sync gate not accepted');text=ev.read_text(encoding='ascii');points=re.findall(r'^MILESTONE label=(\w+).+$',text,re.M);proof={'status':'Actual native milestones read; inspect screenshots separately, do not claim full campaign','source_and_copy_unchanged':True,'proof_sha256':hf(ev),'actual_milestones':points,'stationary_safety':re.findall(r'^INTENDED_STATIONARY_SAFETY .+$',text,re.M),'quick_medkit_eligible':re.findall(r'^INTENDED_QUICK_MEDKIT_.+$',text,re.M),'native_heal_evidence':re.findall(r'^INTENDED_HEAL_.+$',text,re.M),'actual_native_weather':re.findall(r'^WEATHER_NATIVE .+$',text,re.M),'weather_observer_errors':re.findall(r'^WEATHER_OBSERVER_ERROR .+$',text,re.M),'actual_native_renderer':re.findall(r'^WAVE14_NATIVE_RENDER .+$',text,re.M),'actual_r2_cache':actual_r2_cache(app),'schema_evidence':m['schema_evidence'],'native_stage':m['native_stage'],'native_map_matches':re.findall(r'^ROUTE_NATIVE_MAP_MATCH .+$',text,re.M),'observer_errors':re.findall(r'^(?:PARTIAL|OBSERVER_ERROR|CAPTURE_PARTIAL|ROUTE_VERIFY_FAIL).+$',text,re.M),'controller_terminal':re.findall(r'^(?:CONTROL_PASS|CONTROL_PARTIAL).+$',text,re.M),'intended_reviewed_press':re.findall(r'^INTENDED_REVIEWED_COMMAND .+$',text,re.M),'intended_native_input':re.findall(r'^INTENDED_NORMAL(?:_UI)?_INPUT .+$',text,re.M),'intended_native_events':re.findall(r'^INTENDED_(?:SEGMENT_START|FARM_LOOT|BRIDGE_PASS|DOCTOR_NATIVE_REWARD|CAVE_NATIVE_CHECKPOINT_READY|NATIVE_QUICKSAVE_REQUESTED) .+$',text,re.M),'capture_requests':re.findall(r'^CAPTURE .+$',text,re.M),'screenshots':[{'file':p.relative_to(dev).as_posix(),'sha256':hf(p),'bytes':p.stat().st_size} for p in (app/'screenshots').iterdir() if p.is_file() and p.suffix.lower() in ('.png','.jpg','.tga')],'visual_inspection_required':True};print(json.dumps(proof,indent=2,ensure_ascii=True))

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',type=Path,required=True);p.add_argument('--source-copy',type=Path,required=True);p.add_argument('--stage-report',type=Path,required=True);p.add_argument('--bin',required=True,choices=(BIN,));p.add_argument('--chain-sha');p.add_argument('--stage-sha');p.add_argument('--verified-sha');p.add_argument('--build-patch');p.add_argument('--schema-proof',type=Path,help='actual CSE final create/resave/reload evidence JSON under isolated DEV appdata, required for prepare/dry-run');p.add_argument('--tag',required=True);p.add_argument('--engine-log',type=Path);p.add_argument('--seed-settings',action='store_true');p.add_argument('--allow-synthetic',action='store_true');g=p.add_mutually_exclusive_group(required=True);g.add_argument('--dry-run',action='store_true');g.add_argument('--prepare',action='store_true');g.add_argument('--release',action='store_true');g.add_argument('--check',action='store_true');a=p.parse_args();dev=a.game_root.resolve(strict=True);require(dev.name.casefold().endswith(' dev') and re.fullmatch(r'[a-z0-9_]{1,16}',a.tag),'unsafe DEV/tag');copy=a.source_copy.resolve(strict=True);require(not copy.is_relative_to(dev) and copy.is_file() and hf(copy)==SAVE,'preserved exact IX source required')
 if a.release:require(a.engine_log is not None and a.allow_synthetic,'root explicit synthetic arm plus actual log required');release(dev,a.tag,copy,a.engine_log);return
 if a.check:check(dev,a.tag,copy);return
 app,scripts,configs,cfg=paths(dev,a.tag);require(all(not p.exists() for p in (app,scripts,configs,cfg)),'existing targets; choose new tag')
 src=source_save(dev);b=src.read_bytes();require(len(b)==2150016 and sha(b)==SAVE and copy.read_bytes()==b,'exact actual IX save required')
 require(a.schema_proof is not None and a.seed_settings and a.allow_synthetic,'historical actual Wave13 v137 proof and exact R2 seed settings required');expected={'stage_sha':a.stage_sha,'verified_sha':a.verified_sha,'patch':a.build_patch};pair_sources=verify_pair_sources(a.chain_sha);paired_assets=assets(dev);native,dll=verify_native(dev,a.stage_report,a.bin,expected=expected);schema_evidence=verify_cse_evidence(dev,a.schema_proof);src_s=(dev/'gamedata/scripts').resolve(strict=True);src_c=(dev/'gamedata/configs').resolve(strict=True);require(src_s.is_relative_to(dev) and src_c.is_relative_to(dev),'unsafe sources');actor=(src_s/REL).read_bytes();require(sha(actor)==ACTOR,'clean binder required');raw_schema=(src_s/'m_netpk.script').read_bytes();schema=raw_schema;mode='live_exact_v137_item_fields_verified_exposure_inconclusive_client_restrictor_partial';require(sha(schema)==SCHEMA,'exact root-deployed v137 required')
 raw_seed=verify_seed_records(dev,copy);params=pause_off((src_c/PARAMS).read_bytes());system,system_pair=candidate_config(dev);raw_cfg=(dev/'fsgame.ltx').read_bytes();conf=config_alias(config_bytes(raw_cfg,app.name,scripts.name),configs.name);stage_sha=native['stage_sha'];route,route_m=route_literal(dev);token=sha((str(dev)+'|'+a.tag+'|'+SAVE+'|'+SCHEMA+'|'+ACTOR+'|'+sha(route)+'|'+stage_sha+'|'+schema_evidence['proof']['sha256']+'|'+WEATHER_OBSERVER+'|'+str(a.allow_synthetic)).encode())[:24];binder,body=edit(actor,(H/MOD).read_bytes(),a.tag,app.name,scripts.name,configs.name,token,route,a.allow_synthetic)
 for candidate in (binder,body,schema):compile_only(candidate,dll)
 m={'game_root':str(dev),'tag':a.tag,'token':token,'prepared_ns':time.time_ns(),'source_save_sha':SAVE,'source_save':src.relative_to(dev).as_posix(),'binder_source_sha':ACTOR,'actor_clone_sha':sha(binder),'probe_sha':sha(body),'live_schema_sha':sha(raw_schema),'schema_sha':sha(schema),'schema_mode':mode,'native_stage_sha':stage_sha,'native_bin_name':a.bin,'native_bin':native['files'],'native_stage':native,'expected_native_reports':expected,'native_pair_sources':pair_sources,'wave14_config_pair':system_pair,'schema_evidence':schema_evidence,'paired_assets':paired_assets,'weather_observer_sha':WEATHER_OBSERVER,'config_sha':sha(conf),'source_cfg_sha':sha(raw_cfg),'pause_before_sha':PAUSE_BEFORE,'pause_after_sha':sha(params),'routes':route_m,'passive_only':not a.allow_synthetic,'drive_intended_route':a.allow_synthetic,'controller_sha':hf(H/MOD) if a.allow_synthetic else None,'scope':'synthetic_Doctor_prerequisites_actual_potion_Cave_target_only_no_relocation','explicit_synthetic_arm':True,'target_under_test':'actual original sleeping potion Use and native Cave transition; no fixture relocation due original stash client requirement only; report100 relocation partial separately','raw_healthy_seed':raw_seed,'proof93_sha':REPORT93};print(json.dumps(m,indent=2,ensure_ascii=True))
 if a.dry_run:print('DRY_RUN PASS exact fresh IX seed, historical actual-v137-verified live Lua ed00, actual Wave14 PE/PDB+paired isolated config identity, paired weather/R2+legacy config, directed native map sources and actual Wave14 Lua syntax; NO GAME WRITES');return
 no_engine();require_plain_tree(src_s);require_plain_tree(src_c);hs=tree_hash(src_s);hc=tree_hash(src_c);app.mkdir();[(app/k).mkdir() for k in ('savedgames','logs','screenshots','settings')]
 if a.seed_settings:
  base=(dev/'_appdata_ixray_').resolve(strict=True);require(base.is_relative_to(dev),'unsafe settings source')
  for k in ('user.ltx','ixr_options.ixr','ixr_options.ltx'):
   f=base/k
   if f.is_file():require(f.resolve().is_relative_to(base),'settings escape');shutil.copy2(f,app/k)
  if (base/'settings').is_dir():
   for f in (base/'settings').glob('*.ltx'):require(f.resolve().is_relative_to(base/'settings'),'settings escape');shutil.copy2(f,app/'settings'/f.name)
 require(hf(app/'user.ltx')==paired_assets['source_settings']['sha256'],'isolated exact R2 settings copy differs');put_new(app/'savedgames'/(SAVE_ASCII+'.scop'),b);require(not (src_s/MOD).exists(),'live probe collision');shutil.copytree(src_s,scripts);shutil.copytree(src_c,configs);(scripts/REL).write_bytes(binder);put_new(scripts/MOD,body);(configs/PARAMS).write_bytes(params);require(hf(configs/SYSTEM)==SYSTEM_AFTER,'exact cloned live Wave14 paired config differs');put_new(cfg,conf)
 require(tree_hash(scripts,(REL,MOD))==tree_hash(src_s,(REL,)) and tree_hash(configs,(PARAMS,))==tree_hash(src_c,(PARAMS,)) and tree_hash(src_s)==hs and tree_hash(src_c)==hc and hf(src)==hf(copy)==SAVE and hf(dev/'fsgame.ltx')==sha(raw_cfg),'unrelated clone/live source changed');require(assets(dev,scripts,configs)==paired_assets,'live/clone paired weather/legacy assets differ');m['source_scripts_tree_sha']=hs;m['source_configs_tree_sha']=hc;put_new(app/'early_manifest.json',json.dumps(m,indent=2,ensure_ascii=True).encode('ascii'));print('PREPARE PASS; no game launch, exact synthetic Doctor-to-actual potion test observer/controller isolated only')
if __name__=='__main__':main()
