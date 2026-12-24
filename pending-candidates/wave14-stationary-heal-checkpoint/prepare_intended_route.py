#!/usr/bin/env python3
"""Prepare/check stationary original quick-medkit + healthy native checkpoint retry exclusively; no engine launch."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,math,re,shutil,sys,time
H=Path(__file__).resolve().parent;R=H.parent.parent;BASE=H.parent/'wave12-intended-route';PREVIOUS=H.parent/'wave13-intended-route'
sys.path.insert(0,str(R/'pending-candidates/wave11-postquest-load'));from prepare_postquest_load import require,put_new,tree_hash,no_engine,require_plain_tree,compile_only,config_bytes,config_alias,pause_off,PARAMS,PAUSE_BEFORE,ACTOR,SAVE,source_save,SAVE_ASCII
sys.path.insert(0,str(BASE));from soc_ai_route import Graph
sys.path.insert(0,str(PREVIOUS));from verify_wave14_gate import verify_native,verify_cse_evidence,verify_pair_sources,assets as base_assets,SCHEMA,BIN,candidate_config,native_condition_log,SYSTEM,SYSTEM_AFTER
WEATHER_OBSERVER="913409fd877b4434bb3d15da28baad0fbf253b667249515a5fd063428e6ef037"
BASE_CONTROLLER="a16ed88d60c1ec7274fa669f3bd21eebc75de3210da515c2c47f47a0a40ccc1d"
HEAL15_CONTROLLER="153731179b0db26d19c308b4fa175f31c006b149e27fe64d9f7bb2c1776f809f"
def assets(dev,clone_scripts=None,clone_configs=None,strict_schema=True):
 m=base_assets(dev,clone_scripts,clone_configs,strict_schema);_,pair=candidate_config(dev,clone_configs);m['wave14_isolated_config_pair']=pair;p=R/'pending-candidates/wave13-ui-chain/viewer-fonts/VIEWER_FONTS.json';font=json.loads(p.read_bytes());require(font['patch_sha256']=='e11a69b77bef2d8595f343cfee18914ed203475185e87c49f8db7aef0fa4bdcb' and len(font['files'])==4,'exact viewer font delta changed');files={}
 for x in font['files']:
  name=x['file'];require(name.startswith('gamedata/configs/ui/') and hf(dev/name)==x['after_sha256'],'root has not applied exact verified viewer font-only patch '+name)
  if clone_configs is not None:require(hf(clone_configs/name[len('gamedata/configs/'):])==x['after_sha256'],'isolated viewer font clone changed '+name)
  files[name]=x['after_sha256']
 m['verified_viewer_font_after']=files;return m
REL='binders/bind_actor.script';MOD='op22_early_route_probe.script'
ROUTES={'l01_escape': ('CORDON_FARM_AI_ROUTE.json', '7f1afef19416a687b60be5bf564ea3e40e721f880ad0cba724678f7e23255e5a', '26b13aa78aad4f745187286535301b965f811481ed6c26c019a451afc4b9f234'), 'farm': ('CORDON_FARM_AI_ROUTE.json', '7f1afef19416a687b60be5bf564ea3e40e721f880ad0cba724678f7e23255e5a', '26b13aa78aad4f745187286535301b965f811481ed6c26c019a451afc4b9f234'), 'bridge': ('CORDON_FARM_BRIDGE_AI_ROUTE.json', '621c8c557a2eabd040dd31554805f5ccbfa67d61ee089d03b74ed7111c73779f', '26b13aa78aad4f745187286535301b965f811481ed6c26c019a451afc4b9f234'), 'doctor': ('CORDON_BRIDGE_DOCTOR_AI_ROUTE.json', '8dcadb921f6d576a7907e58c496baf5a0a4febb4e312d31b97afc6fff395457f', '26b13aa78aad4f745187286535301b965f811481ed6c26c019a451afc4b9f234'), 'stash': ('CORDON_DOCTOR_STASH_AI_ROUTE.json', '2f5255293cbd49a0403781a7e6f7ada5cdbbd3a11cf40aa15a5a670642246b09', '26b13aa78aad4f745187286535301b965f811481ed6c26c019a451afc4b9f234'), 'peshera': ('PESHERA_MINER_AI_ROUTE.json', '8758a6786a23b5b66028434f8ddef8c3087d9359d5ce9f6a78987f3057c785a6', 'fd6a24d9d8fcb3e0c03769af444b665cf46ff31962e43cc317dca29d2d67fde0')}
sha=lambda b:hashlib.sha256(b).hexdigest();hf=lambda p:sha(p.read_bytes())
def paths(dev,tag):
 out=[dev/('_appdata_ixray_early_'+tag),dev/('_op22_early_scripts_'+tag),dev/('_op22_early_configs_'+tag),dev/('fsgame_early_'+tag+'.ltx')]
 for p in out:require(p.resolve().parent==dev,'fixture path escape')
 return out
def route_literal(dev):
 chunks=[];manifest={}
 for level,(fname,expected,maphash) in ROUTES.items():
  b=(BASE/fname).read_bytes();require(sha(b)==expected,'route artifact mismatch');x=json.loads(b);g=Graph(dev/'gamedata/levels'/('peshera' if level=='peshera' else 'l01_escape')/'level.ai');require(g.sha==maphash==x['sha256'],'actual map hash mismatch')
  ids=x['full_path_node_ids'];pts=x['full_path_points'];require(len(ids)==len(pts)==x['path_vertices'] and len(ids)==len(set(ids)),'bad route cardinality')
  require(all(b in tuple(g.neighbors(a)) for a,b in zip(ids,ids[1:])),'bad directed path adjacency')
  require(all(math.dist(g.pos(i),p)<.0002 for i,p in zip(ids,pts)),'route position decode mismatch')
  rows=['{%d,%.4f,%.4f,%.4f}'%(i,*p) for i,p in zip(ids,pts)];chunks.append(level+'={'+','.join(rows)+'}')
  manifest[level]={'route_sha256':expected,'map_sha256':maphash,'vertex_count':len(ids),'path_length_m':x['path_length_m']}
 return ('{'+','.join(chunks)+'}').encode('ascii'),manifest

def edit(raw,body,tag,app,scripts,configs,token,route,drive=False):
 require(sha(body)=="0a41fd0c37964c4b7b8a746f1f452ef3304cb5f870b2817a86fdc6615d60ca33","reviewed historical passive body changed");body=body.replace(b"\r\n",b"\n")
 weather=(PREVIOUS/'cave_weather_observer.lua').read_bytes();require(sha(weather)==WEATHER_OBSERVER and hf(BASE/'intended_nav_controller.lua')==BASE_CONTROLLER and hf(H/'stationary_heal15_controller.lua')==HEAL15_CONTROLLER,'reviewed base/Wave13 controller or weather observer changed')
 anchor=b'local function danger(actor)';require(body.count(anchor)==1,'passive weather insertion anchor mismatch');body=body.replace(anchor,weather+b'\nlocal weather_cordon_until\n'+anchor,1)
 anchor=b'last=now\n local f=info(actor)';require(body.count(anchor)==1,'passive weather call anchor mismatch');body=body.replace(anchor,b'last=now\n if levelname=="l01_escape" and not weather_cordon_until then weather_cordon_until=now+12000 end\n if levelname=="peshera" or (levelname=="l01_escape" and now<=weather_cordon_until) then cave_weather_observe(actor,now) end\n local f=info(actor)',1)
 anchor=b'and exact("$game_config$",CONFIGS)';require(body.count(anchor)==1,'shader alias guard anchor mismatch');body=body.replace(anchor,anchor+b' and exact("$game_shaders$","gamedata/shaders")',1)
 anchor=b'local setting=op22_compat.param_get("pause_on_load");';require(body.count(anchor)==1,'native renderer gate anchor mismatch');body=body.replace(anchor,b'local c=get_console();local renderer=c:get_string("renderer");local vmode=c:get_string("vid_mode");emit("WAVE14_NATIVE_RENDER renderer="..tostring(renderer).." mode="..tostring(vmode).." width="..device().width.." height="..device().height);if renderer~="renderer_r2" or device().width~=1920 or device().height~=1200 then emit("PARTIAL WRONG_ACTUAL_NATIVE_RENDERER_OR_RESOLUTION");active=false;return end;'+anchor,1)
 nl=b'\r\n' if b'\r\n' in raw else b'\n';a=b'\tamk.oau_watchdog = 0'+nl+b'\tamk.oau_reason=""'+nl+b'end'+nl;require(raw.count(a)==1,'binder update anchor')
 b=raw.replace(a,a[:-len(b'end'+nl)]+b'\top22_early_route_probe.tick(self.object)'+nl+b'end'+nl,1);a=b'function actor_binder:net_destroy()'+nl;require(b.count(a)==1,'binder destroy anchor');b=b.replace(a,a+b'\top22_early_route_probe.stop()'+nl,1)
 for k,v in (('TAG',tag.encode()),('APP',app.encode()),('SCRIPTS',scripts.encode()),('CONFIGS',configs.encode()),('TOKEN',token.encode()),('ROUTES',route),('DRIVE',b'true' if drive else b'false'),('CONTROLLER',(H/'stationary_heal15_controller.lua').read_bytes() if drive else b'')):
  a=('@@'+k+'@@').encode();require(body.count(a)==1,'bad fixture token');body=body.replace(a,v,1)
 require(b'@@' not in body,'unexpanded token');return b,body

def session(dev,tag,source_copy,full=False):
 app,scripts,configs,cfg=paths(dev,tag);m=json.loads((app/'early_manifest.json').read_bytes());require(m['tag']==tag and m['game_root']==str(dev) and m['native_bin_name']==BIN and m['schema_sha']==SCHEMA,'wrong Wave14 session')
 require(verify_pair_sources(m['native_pair_sources']['chain_sha'])==m['native_pair_sources'],'native source pairing changed')
 native,_=verify_native(dev,R/'docs/WAVE14_BUILD_STAGE.json',BIN,m['native_stage'],full,expected=m['expected_native_reports']);require(native==m['native_stage'],'native exact stage changed')
 require(verify_cse_evidence(dev,dev/m['schema_evidence']['proof']['path'])==m['schema_evidence'],'historical actual Wave13 v137 evidence changed')
 require(assets(dev,scripts,configs)==m['paired_assets'],'live or isolated weather/shader/legacy prerequisites changed')
 ev=app/('op22_early_'+tag+'.observe');gate=ev.with_suffix('.gate');header='OP22_EARLY_ROUTE_SESSION='+m['token'];require(ev.is_file() and ev.read_bytes().splitlines()[0]==header.encode(),'actual session header mismatch')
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
 b=log.read_bytes();rows=[i+1 for i,l in enumerate(b.splitlines()) if l.strip()==b'* End of synchronization A[1] R[1]'];require(len(rows)>=2,'waiting for actual second sync');require(b'Loading DLL: xrRender_R2' in b and b'FATAL ERROR' not in b,'actual native R2 load not proven');caches=actual_r2_cache(app);native_condition=native_condition_log(b);require(native_condition['line']<rows[-1],'condition clear was not within actual native spawn before second sync');g=(header+':SYNC_OK\n').encode();put_new(gate,g);out={'native_condition_spawn':native_condition,'r2_active_cache':caches,'engine_log':log.relative_to(dev).as_posix(),'observed_log_sha256':sha(b),'sync_marker_lines':rows,'gate_sha256':sha(g),'released_epoch':time.time()};put_new(app/'sync_gate.json',json.dumps(out,indent=2).encode('ascii'));print(json.dumps(out,indent=2))

def check(dev,tag,copy):
 app,m,ev,gate,header=session(dev,tag,copy,True);require(gate.read_bytes()==(header+':SYNC_OK\n').encode(),'actual sync gate not accepted');text=ev.read_text(encoding='ascii');points=re.findall(r'^MILESTONE label=(\w+).+$',text,re.M);proof={'status':'Actual native milestones read; inspect screenshots separately, do not claim full campaign','source_and_copy_unchanged':True,'proof_sha256':hf(ev),'actual_milestones':points,'stationary_safety':re.findall(r'^INTENDED_STATIONARY_SAFETY .+$',text,re.M),'quick_medkit_eligible':re.findall(r'^INTENDED_QUICK_MEDKIT_.+$',text,re.M),'native_heal_evidence':re.findall(r'^INTENDED_HEAL_.+$',text,re.M),'actual_native_weather':re.findall(r'^WEATHER_NATIVE .+$',text,re.M),'weather_observer_errors':re.findall(r'^WEATHER_OBSERVER_ERROR .+$',text,re.M),'actual_native_renderer':re.findall(r'^WAVE14_NATIVE_RENDER .+$',text,re.M),'actual_r2_cache':actual_r2_cache(app),'schema_evidence':m['schema_evidence'],'native_stage':m['native_stage'],'native_map_matches':re.findall(r'^ROUTE_NATIVE_MAP_MATCH .+$',text,re.M),'observer_errors':re.findall(r'^(?:PARTIAL|OBSERVER_ERROR|CAPTURE_PARTIAL|ROUTE_VERIFY_FAIL).+$',text,re.M),'controller_terminal':re.findall(r'^(?:CONTROL_PASS|CONTROL_PARTIAL).+$',text,re.M),'intended_reviewed_press':re.findall(r'^INTENDED_REVIEWED_COMMAND .+$',text,re.M),'intended_native_input':re.findall(r'^INTENDED_NORMAL(?:_UI)?_INPUT .+$',text,re.M),'intended_native_events':re.findall(r'^INTENDED_(?:SEGMENT_START|FARM_LOOT|BRIDGE_PASS|DOCTOR_NATIVE_REWARD|CAVE_NATIVE_CHECKPOINT_READY|NATIVE_QUICKSAVE_REQUESTED) .+$',text,re.M),'capture_requests':re.findall(r'^CAPTURE .+$',text,re.M),'screenshots':[{'file':p.relative_to(dev).as_posix(),'sha256':hf(p),'bytes':p.stat().st_size} for p in (app/'screenshots').iterdir() if p.is_file() and p.suffix.lower() in ('.png','.jpg','.tga')],'visual_inspection_required':True};print(json.dumps(proof,indent=2,ensure_ascii=True))

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',type=Path,required=True);p.add_argument('--source-copy',type=Path,required=True);p.add_argument('--stage-report',type=Path,required=True);p.add_argument('--bin',required=True,choices=(BIN,));p.add_argument('--chain-sha');p.add_argument('--stage-sha');p.add_argument('--verified-sha');p.add_argument('--build-patch');p.add_argument('--schema-proof',type=Path,help='actual CSE final create/resave/reload evidence JSON under isolated DEV appdata, required for prepare/dry-run');p.add_argument('--tag',required=True);p.add_argument('--engine-log',type=Path);p.add_argument('--seed-settings',action='store_true');p.add_argument('--drive-intended-route',action='store_true');g=p.add_mutually_exclusive_group(required=True);g.add_argument('--dry-run',action='store_true');g.add_argument('--prepare',action='store_true');g.add_argument('--release',action='store_true');g.add_argument('--check',action='store_true');a=p.parse_args();dev=a.game_root.resolve(strict=True);require(dev.name.casefold().endswith(' dev') and re.fullmatch(r'[a-z0-9_]{1,16}',a.tag),'unsafe DEV/tag');copy=a.source_copy.resolve(strict=True);require(not copy.is_relative_to(dev) and copy.is_file() and hf(copy)==SAVE,'preserved exact IX source required')
 if a.release:require(a.engine_log is not None,'actual log required');release(dev,a.tag,copy,a.engine_log);return
 if a.check:check(dev,a.tag,copy);return
 app,scripts,configs,cfg=paths(dev,a.tag);require(all(not p.exists() for p in (app,scripts,configs,cfg)),'existing targets; choose new tag')
 src=source_save(dev);b=src.read_bytes();require(len(b)==2123606 and sha(b)==SAVE and copy.read_bytes()==b,'exact actual IX save required')
 require(a.schema_proof is not None and a.seed_settings and a.drive_intended_route,'historical actual Wave13 v137 proof and exact R2 seed settings required');expected={'stage_sha':a.stage_sha,'verified_sha':a.verified_sha,'patch':a.build_patch};pair_sources=verify_pair_sources(a.chain_sha);paired_assets=assets(dev);native,dll=verify_native(dev,a.stage_report,a.bin,expected=expected);schema_evidence=verify_cse_evidence(dev,a.schema_proof);src_s=(dev/'gamedata/scripts').resolve(strict=True);src_c=(dev/'gamedata/configs').resolve(strict=True);require(src_s.is_relative_to(dev) and src_c.is_relative_to(dev),'unsafe sources');actor=(src_s/REL).read_bytes();require(sha(actor)==ACTOR,'clean binder required');raw_schema=(src_s/'m_netpk.script').read_bytes();schema=raw_schema;mode='live_exact_v137_item_fields_verified_exposure_inconclusive_client_restrictor_partial';require(sha(schema)==SCHEMA,'exact root-deployed v137 required')
 params=pause_off((src_c/PARAMS).read_bytes());system,system_pair=candidate_config(dev);raw_cfg=(dev/'fsgame.ltx').read_bytes();conf=config_alias(config_bytes(raw_cfg,app.name,scripts.name),configs.name);stage_sha=native['stage_sha'];route,route_m=route_literal(dev);token=sha((str(dev)+'|'+a.tag+'|'+SAVE+'|'+SCHEMA+'|'+ACTOR+'|'+sha(route)+'|'+stage_sha+'|'+schema_evidence['proof']['sha256']+'|'+WEATHER_OBSERVER+'|'+str(a.drive_intended_route)).encode())[:24];binder,body=edit(actor,(BASE/MOD).read_bytes(),a.tag,app.name,scripts.name,configs.name,token,route,a.drive_intended_route)
 for candidate in (binder,body,schema):compile_only(candidate,dll)
 m={'game_root':str(dev),'tag':a.tag,'token':token,'prepared_ns':time.time_ns(),'source_save_sha':SAVE,'source_save':src.relative_to(dev).as_posix(),'binder_source_sha':ACTOR,'actor_clone_sha':sha(binder),'probe_sha':sha(body),'live_schema_sha':sha(raw_schema),'schema_sha':sha(schema),'schema_mode':mode,'native_stage_sha':stage_sha,'native_bin_name':a.bin,'native_bin':native['files'],'native_stage':native,'expected_native_reports':expected,'native_pair_sources':pair_sources,'wave14_config_pair':system_pair,'schema_evidence':schema_evidence,'paired_assets':paired_assets,'weather_observer_sha':WEATHER_OBSERVER,'config_sha':sha(conf),'source_cfg_sha':sha(raw_cfg),'pause_before_sha':PAUSE_BEFORE,'pause_after_sha':sha(params),'routes':route_m,'passive_only':not a.drive_intended_route,'drive_intended_route':a.drive_intended_route,'controller_sha':hf(H/'stationary_heal15_controller.lua') if a.drive_intended_route else None,'scope':'wave14_stationary_heal15_only_no_travel'};print(json.dumps(m,indent=2,ensure_ascii=True))
 if a.dry_run:print('DRY_RUN PASS exact fresh IX seed, historical actual-v137-verified live Lua ed00, actual Wave14 PE/PDB+paired isolated config identity, paired weather/R2+legacy config, directed native map sources and actual Wave14 Lua syntax; NO GAME WRITES');return
 no_engine();require_plain_tree(src_s);require_plain_tree(src_c);hs=tree_hash(src_s);hc=tree_hash(src_c);app.mkdir();[(app/k).mkdir() for k in ('savedgames','logs','screenshots','settings')]
 if a.seed_settings:
  base=(dev/'_appdata_ixray_').resolve(strict=True);require(base.is_relative_to(dev),'unsafe settings source')
  for k in ('user.ltx','ixr_options.ixr','ixr_options.ltx'):
   f=base/k
   if f.is_file():require(f.resolve().is_relative_to(base),'settings escape');shutil.copy2(f,app/k)
  if (base/'settings').is_dir():
   for f in (base/'settings').glob('*.ltx'):require(f.resolve().is_relative_to(base/'settings'),'settings escape');shutil.copy2(f,app/'settings'/f.name)
 require(hf(app/'user.ltx')==paired_assets['source_settings']['sha256'],'isolated exact R2 settings copy differs');put_new(app/'savedgames'/(SAVE_ASCII+'.scop'),b);require(not (src_s/MOD).exists(),'live probe collision');shutil.copytree(src_s,scripts);shutil.copytree(src_c,configs);(scripts/REL).write_bytes(binder);put_new(scripts/MOD,body);(configs/PARAMS).write_bytes(params);(configs/SYSTEM).write_bytes(system);put_new(cfg,conf)
 require(tree_hash(scripts,(REL,MOD))==tree_hash(src_s,(REL,)) and tree_hash(configs,(PARAMS,SYSTEM))==tree_hash(src_c,(PARAMS,SYSTEM)) and tree_hash(src_s)==hs and tree_hash(src_c)==hc and hf(src)==hf(copy)==SAVE and hf(dev/'fsgame.ltx')==sha(raw_cfg),'unrelated clone/live source changed');require(assets(dev,scripts,configs)==paired_assets,'live/clone paired weather/legacy assets differ');m['source_scripts_tree_sha']=hs;m['source_configs_tree_sha']=hc;put_new(app/'early_manifest.json',json.dumps(m,indent=2,ensure_ascii=True).encode('ascii'));print('PREPARE PASS; no game launch, exact stationary heal15 observer/controller isolated only')
if __name__=='__main__':main()
