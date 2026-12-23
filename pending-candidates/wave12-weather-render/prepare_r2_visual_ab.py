#!/usr/bin/env python3
"""Prepare paired isolated R2 visual fixtures after root releases runtime slot. No engine launch.
Dry-run and syntax validate only read. Prepare writes exclusively NEW aliases in DEV.
A/B share exact script clone and separate byte-identical config clones with pause_on_load=off only; fresh exact save, same settings, shaders differ only known files.
"""
from pathlib import Path
import argparse,hashlib,json,re,shutil,sys,time,math
HERE=Path(__file__).resolve().parent
P=argparse.ArgumentParser(description=__doc__);P.add_argument('--repo',required=True,type=Path);P.add_argument('--dev',required=True,type=Path);P.add_argument('--pair',required=True);P.add_argument('--baseline-report',required=True,type=Path);P.add_argument('--candidate-report',type=Path);P.add_argument('--shader-stage',required=True,type=Path);P.add_argument('--target',type=int,default=27600);P.add_argument('--reuse-pair',help='reuse previously verified isolated config/shader clones only; new apps/scripts/fsgame required');P.add_argument('--observed-weather',action='store_true',help='record actual native weather rather than require saved WeatherManager name; equality still required across A/B');P.add_argument('--allow-dry-control',action='store_true',help='allow unchanged native renderer ONLY in read-only dry-run control');P.add_argument('--cell',choices=('a','b'));P.add_argument('--engine-log',type=Path);g=P.add_mutually_exclusive_group(required=True);g.add_argument('--syntax-only',action='store_true');g.add_argument('--dry-run',action='store_true');g.add_argument('--prepare',action='store_true');g.add_argument('--release',action='store_true');g.add_argument('--check',action='store_true');a=P.parse_args();repo=a.repo.resolve(strict=True);dev=a.dev.resolve(strict=True);stage=a.shader_stage.resolve(strict=True);assert dev.name.lower().endswith(' dev') and not stage.is_relative_to(dev) and re.fullmatch(r'[a-z0-9_]{1,14}',a.pair) and 27360<=a.target<=28200
sys.path.insert(0,str(repo/'pending-candidates/native-multilingual-projection'));from prepare_loc_runtime import require,put_new,tree_hash,no_engine,require_plain_tree,compile_only,config_bytes
sys.path.insert(0,str(repo/'pending-candidates/isolated-load-option'));from prepare_load_option import config_alias,pause_off,REL as PARAMS,BEFORE as PAUSE_BEFORE
sys.path.insert(0,str(repo/'tools'));from verify_native_patch_chain import apply_delta
from read_pdb_ids import inspect as inspect_pe
from verify_local_build import pdb_id
sha=lambda b:hashlib.sha256(b).hexdigest()
def hf(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
SAVE='e0eb03872fe4f7b68c698bffb47e37078323078d627719b3af87ee634e79c2c0'
ACTOR='35899bb363462622fca8607acc449306bedd4a14bbddcf7d35483cbf29310c49';REL='binders/bind_actor.script';MOD='op22_r2_visual_probe.script'
source_save=(repo/'.local/agent-staging/actor-events/wave11-postquest-source/firstquest_native.scop').resolve(strict=True);require(hf(source_save)==SAVE,'preserved fresh IX save mismatch')
source_actual=dev/'_appdata_ixray_postquest_pq01/savedgames/firstquest_native.scop';require(hf(source_actual)==SAVE,'original pq01 input changed')
base=dev/'_appdata_ixray_postquest_pq01';source_scripts=(dev/'gamedata/scripts').resolve(strict=True);source_configs=(dev/'gamedata/configs').resolve(strict=True);source_shaders=(dev/'gamedata/shaders').resolve(strict=True)
app={cell:dev/f'_appdata_ixray_{a.pair}_{cell}' for cell in ('a','b')};scripts=dev/f'_op22_{a.pair}_scripts';clone_pair=a.reuse_pair or a.pair;require(re.fullmatch(r'[a-z0-9_]{1,14}',clone_pair)!=None and (a.reuse_pair is None or a.reuse_pair!=a.pair),'unsafe clone reuse pair');configs={cell:dev/f'_op22_{clone_pair}_configs_{cell}' for cell in ('a','b')};shaders={cell:dev/f'_op22_{clone_pair}_shaders_{cell}' for cell in ('a','b')};cfg={cell:dev/f'fsgame_{a.pair}_{cell}.ltx' for cell in ('a','b')};aliases=[*app.values(),scripts,*configs.values(),*shaders.values(),*cfg.values()];new_aliases=[*app.values(),scripts,*cfg.values()]+([] if a.reuse_pair else [*configs.values(),*shaders.values()]);require(all(x.resolve().parent==dev for x in aliases),'alias path escape');manifest=scripts/'r2_visual_ab_manifest.json'
def verify_bin(report):
 m=json.loads(report.read_bytes());target=m['target'];require(re.fullmatch(r'dev/bin_ixray_[a-zA-Z0-9_]+',target)!=None,'not staged DEV binary');n=target.split('/')[1];d=(dev/n).resolve(strict=True);require(d.parent==dev,'binary alias escape');by={x['name']:x for x in m['files']};out={}
 cvpairs={}
 for f in ('xrEngine.exe','xrEngineCore.dll','xrGame.dll','xrRender_R2.dll','lua51.dll'):
  x=d/f;require(f in by and hf(x)==by[f]['sha256'] and x.stat().st_size==by[f]['size'],'stage binary changed '+f);out[f]=by[f]['sha256']
  if f=='lua51.dll':continue
  cv=inspect_pe(x)['codeview'];require(len(cv)==1,'ambiguous PE CodeView '+f);entry=cv[0];name=entry['pdb_name'];require(name==f.rsplit('.',1)[0]+'.pdb' and name in by,'unexpected PDB '+f);pdb=d/name;require(hf(pdb)==by[name]['sha256'] and pdb.stat().st_size==by[name]['size'],'staged PDB hash mismatch '+name);guid,age=pdb_id(pdb);require(guid.lower()==entry['guid'].lower() and age==entry['age'],'PE/PDB identity mismatch '+f);out[name]=by[name]['sha256'];cvpairs[f]={'pdb':name,'guid':guid,'age':age}
 return {'bin':n,'report_sha256':hf(report),'files':out,'codeview':cvpairs},d/'lua51.dll'
def header(m,cell):return f'OP22_R2_VISUAL_AB={m["token"]}:{cell}'
def check_aliases(m,full=True):
 require(m['pair']==a.pair and m['dev']==str(dev) and m['target']==a.target and m['reuse_pair']==a.reuse_pair and m['observed_weather']==a.observed_weather,'manifest pair/target/observation mismatch')
 require(hf(source_configs/PARAMS)==PAUSE_BEFORE==m['pause_before_sha'],'live original pause_on_load changed')
 require(sha(pause_off((source_configs/PARAMS).read_bytes()))==m['pause_after_sha'],'pause candidate mismatch')
 require(hf(scripts/REL)==m['binder_clone_sha'] and hf(scripts/MOD)==m['probe_sha'],'isolated observer/binder changed')
 if full:
  for bc in m['bins'].values():
   for n,h in bc['files'].items():require(hf(dev/bc['bin']/n)==h,'staged binary/PDB changed independently '+n)
 for cell in ('a','b'):
  require(hf(cfg[cell])==m['cfg'][cell] and hf(app[cell]/'savedgames/firstquest_native.scop')==SAVE,'alias/save changed')
  require(hf(configs[cell]/PARAMS)==m['pause_after_sha'],'isolated pause_on_load changed')
  for rel,h in m['shader_files'][cell].items():require(hf(shaders[cell]/rel)==h,'target shader changed independently')
  if full:require(tree_hash(shaders[cell])==m['shader_tree'][cell] and tree_hash(configs[cell])==m['configs_tree'][cell],'shader/config clone changed')
 if full:require(tree_hash(scripts,(manifest.name,))==m['scripts_tree'] and m['configs_tree']['a']==m['configs_tree']['b'],'shared scripts or exact config pair changed')
 require(hf(source_save)==hf(source_actual)==SAVE,'original fresh save changed')
def release():
 require(a.cell and a.engine_log,'cell and actual engine log required');m=json.loads(manifest.read_bytes());check_aliases(m,full=False);cell=a.cell;log=a.engine_log.resolve(strict=True);require(log.is_relative_to((app[cell]/'logs').resolve(strict=True)) and log.name.startswith('ixray-') and log.suffix=='.log' and log.stat().st_ctime_ns>=m['prepared_ns']-1000000000,'stale/wrong isolated log');lines=log.read_bytes().splitlines();sync=[i+1 for i,l in enumerate(lines) if l.strip()==b'* End of synchronization A[1] R[1]'];require(len(sync)>=2,'waiting for actual second sync');obs=app[cell]/'r2_visual_ab.probe';require(obs.is_file() and obs.read_bytes().splitlines()[0]==header(m,cell).encode(),'probe header absent/mismatch');put_new(app[cell]/'r2_visual_ab.gate',(header(m,cell)+':SYNC_OK\n').encode());put_new(app[cell]/'sync_gate.json',json.dumps({'log':log.relative_to(dev).as_posix(),'observed_log_sha256':hf(log),'sync_lines':sync,'released_epoch':time.time()},indent=2).encode());print('GATE RELEASED exact actual second synchronization')
def parse_snapshot(s):
 fields=dict(v.split('=',1) for v in s.split()[1:]);require(set(fields)>={'epoch','frame','weather_seconds','weather','past','next','past_cycle','next_cycle','past_sec','next_sec','actor','camera','direction','top','fov','size'},'incomplete native readback');return fields
def check():
 m=json.loads(manifest.read_bytes());check_aliases(m);rows={}
 def vec(s):return [float(v) for v in s.split(',')]
 def dist(x,y):return math.sqrt(sum((a-b)**2 for a,b in zip(vec(x),vec(y))))
 for cell in ('a','b'):
  obs=app[cell]/'r2_visual_ab.probe';require(obs.is_file(),'missing actual proof');lines=obs.read_text(encoding='ascii').splitlines();require(lines[0]==header(m,cell),'wrong evidence token');require(sum(x.startswith('PASS VISUAL_AB ') for x in lines)==1 and not any(x.startswith(('PARTIAL','OBSERVER_ERROR')) for x in lines),'actual visual readiness/capture failed');b=[x for x in lines if x.startswith('CAPTURE_BEFORE ')];after=[x for x in lines if x.startswith('CAPTURE_AFTER ')];settings=[x for x in lines if x.startswith('SETTINGS ')];require(lines.count('PAUSE_OPTION actual=off exact_config_alias=true')==1,'native isolated pause_off not observed');require(len(b)==len(after)==len(settings)==1,'ambiguous actual capture');b=parse_snapshot(b[0]);f=parse_snapshot(after[0]);require(int(f['frame'])>int(b['frame']) and abs(float(b['weather_seconds'])-a.target)<=2 and abs(float(f['weather_seconds'])-float(b['weather_seconds']))<=2.5 and b['size']==f['size']=='1920x1200','native time or frame mismatch');require(all(b[k]==f[k] for k in ('weather','past','next','past_cycle','next_cycle','past_sec','next_sec')) and dist(b['camera'],f['camera'])<=.10 and dist(b['direction'],f['direction'])<=.005,'camera/weather changed across capture');epoch=int(b['epoch']);images=[p for p in (app[cell]/'screenshots').iterdir() if p.is_file() and p.suffix.lower()=='.png' and epoch-1<=p.stat().st_mtime<=epoch+12];require(len(images)==1,'exact native PNG missing/ambiguous');raw=images[0].read_bytes();require(raw[:8]==b'\x89PNG\r\n\x1a\n' and raw[16:24]==bytes.fromhex('00000780000004b0'),'native screenshot resolution mismatch');logs=sorted((app[cell]/'logs').glob('ixray-*.log'));require(len(logs)==1,'one actual isolated log required');l=logs[0].read_bytes();require(b'Loading DLL: xrRender_R2' in l and b'FATAL ERROR' not in l and l.count(b'* End of synchronization A[1] R[1]')>=2,'actual renderer/sync/fatal gate failed');runner_path=repo/f'.local/reports/runtime/{a.pair}-{cell}.json';runner=json.loads(runner_path.read_bytes());require(runner['test']==a.pair+'-'+cell and runner['bin']==m['bins'][cell]['bin'] and runner['engine_sha256'].lower()==m['bins'][cell]['files']['xrEngine.exe'] and runner['exit_code']==0 and runner['natural_exit'] and not runner['ended_by_test'] and not runner['fatal_fields'] and not runner['class_registration'] and runner['dltx_errors']==0 and runner['log_sha256'].lower()==sha(l) and cfg[cell].name in runner['command'] and 'firstquest_native/single/alife/load' in runner['command'],'runner result does not verify same controlled clean native capture');rows[cell]={'runner_sha256':hf(runner_path),'before':b,'after':f,'settings':settings[0],'image':images[0].relative_to(dev).as_posix(),'image_sha256':sha(raw),'probe_sha256':hf(obs),'log_sha256':sha(l)}
 x,y=rows['a']['before'],rows['b']['before'];require(rows['a']['settings']==rows['b']['settings'],'readback settings differ');require(all(x[k]==y[k] for k in ('weather','past','next','past_cycle','next_cycle','past_sec','next_sec','size')) and abs(float(x['weather_seconds'])-float(y['weather_seconds']))<=2 and abs(float(x['fov'])-float(y['fov']))<=.02,'time/weather/FOV readback mismatch')
 for k in ('camera','actor'):require(dist(x[k],y[k])<=.10,'camera/actor position not comparable: '+k)
 for k in ('direction','top'):require(dist(x[k],y[k])<=.005,'camera direction not comparable: '+k)
 print(json.dumps({'status':'PASS comparable real native captures; visual and luminance inspection still required; no fidelity claim','pair':a.pair,'save_sha256':SAVE,'target_seconds':a.target,'cells':rows},indent=2))
if a.release:release();raise SystemExit
if a.check:check();raise SystemExit
bins={};dlls={};bins['a'],dlls['a']=verify_bin(a.baseline_report);require(bins['a']['bin']=='bin_ixray_wave11' and bins['a']['files']['xrEngine.exe']=='cac182da501ede56bbbcc464fdde1241b9e2f320819699baf71f248da4e04b52','actual Wave11 baseline mismatch')
if not a.syntax_only:
 require(a.candidate_report is not None,'candidate stage report needed');bins['b'],dlls['b']=verify_bin(a.candidate_report);require(bins['a']['bin']!=bins['b']['bin'],'same engine bin not candidate');require((bins['a']['files']['xrRender_R2.dll']!=bins['b']['files']['xrRender_R2.dll'] and bins['a']['files']['xrEngineCore.dll']!=bins['b']['files']['xrEngineCore.dll']) or (a.dry_run and a.allow_dry_control),'native engine core/R2 have not changed (launcher may remain identical); only explicit dry control may use pre-patch binaries')
raw=(source_scripts/REL).read_bytes();require(sha(raw)==ACTOR,'clean actor binder hash changed; independently update guard before running');nl=b'\r\n' if b'\r\n' in raw else b'\n';anchor=b'\tamk.oau_watchdog = 0'+nl+b'\tamk.oau_reason=""'+nl+b'end'+nl;destroy=b'function actor_binder:net_destroy()'+nl;require(raw.count(anchor)==raw.count(destroy)==1,'actor binder anchor mismatch');binder=raw.replace(anchor,anchor[:-len(b'end'+nl)]+b'\top22_r2_visual_probe.tick(self.object)'+nl+b'end'+nl).replace(destroy,destroy+b'\top22_r2_visual_probe.stop()'+nl)
token=sha((str(dev)+'|'+a.pair+'|'+SAVE+'|'+str(a.target)).encode())[:24];body=(HERE/MOD).read_bytes();vals={'PAIR':a.pair,'TOKEN':token,'TARGET':str(a.target),'OBSERVED':'true' if a.observed_weather else 'false','APP_A':app['a'].name,'APP_B':app['b'].name,'SCRIPTS':scripts.name,'CONFIG_A':configs['a'].name,'CONFIG_B':configs['b'].name,'SHADER_A':shaders['a'].name,'SHADER_B':shaders['b'].name}
for k,v in vals.items():needle=('@@'+k+'@@').encode();require(body.count(needle)==1,'probe token missing '+k);body=body.replace(needle,v.encode())
require(b'@@' not in body,'unexpanded probe token')
for dll in dlls.values():compile_only(binder,dll);compile_only(body,dll)
print('PASS native Lua syntax only (no game execution)')
if a.syntax_only:raise SystemExit
# Immutable original shader pair from review-stage exact bytes, independent exact replay.
sm=json.loads((HERE/'GAMEDATA_R2_LEGACY_LIGHT.json').read_bytes());patch=(HERE/'op22-gamedata-r2-legacy-light.patch').read_bytes();require(sha(patch)==sm['patch_sha256'],'shader patch changed');sections={s.splitlines()[0].decode():s for s in re.split(rb'(?m)^--- a/',patch)[1:]};payload={}
for f in sm['files']:
 rel=f['file'].removeprefix('gamedata/shaders/');before=(stage/'shader-before'/rel.removeprefix('r2/')).read_bytes();after=apply_delta(before,sections[f['file']]);require(sha(before)==f['before_sha256'] and sha(after)==f['after_sha256'] and hf(source_shaders/rel) in (f['before_sha256'],f['after_sha256']),'foreign shader change');payload[rel]=(before,after)
seed=[base/'user.ltx',base/'ixr_options.ixr',*sorted((base/'settings').glob('*.ltx'))];require(seed[0].is_file() and seed[1].is_file(),'pq01 exact settings absent');settings={p.relative_to(base).as_posix():hf(p) for p in seed};require(all(p.is_file() for p in seed),'bad seed settings file')
raw_cfg=(dev/'fsgame.ltx').read_bytes();cfg_data={}
for cell in ('a','b'):
 v=config_alias(config_bytes(raw_cfg,app[cell].name,scripts.name),configs[cell].name);lines=v.splitlines(True);count=0
 for i,line in enumerate(lines):
  if line.startswith(b'$game_shaders$'):
   require(line.count(b'$game_data$')==line.count(b'shaders\\')==1,'shader alias unexpected');lines[i]=line.replace(b'$game_data$',b'$fs_root$').replace(b'shaders\\',shaders[cell].name.encode()+b'\\');count+=1
 require(count==1,'ambiguous shader alias');cfg_data[cell]=b''.join(lines)
pause_raw=(source_configs/PARAMS).read_bytes();pause_candidate=pause_off(pause_raw)
summary={'pause_before_sha':sha(pause_raw),'pause_after_sha':sha(pause_candidate),'binder_clone_sha':sha(binder),'probe_sha':sha(body),'shader_files':{cell:{rel:sha(values[i]) for rel,values in payload.items()} for i,cell in enumerate(('a','b'))},'pair':a.pair,'reuse_pair':a.reuse_pair,'observed_weather':a.observed_weather,'dev':str(dev),'target':a.target,'token':token,'save_sha256':SAVE,'bins':bins,'cfg':{c:sha(v) for c,v in cfg_data.items()},'seed_settings':settings,'seed_scope':'exact pq01 final user/ixr_options/settings; no saves/cache','prepared_ns':time.time_ns(),'stage_shader_patch_sha256':sm['patch_sha256']}
require(not any(p.exists() for p in new_aliases),'visual alias collision use new pair');require(not (source_scripts/MOD).exists(),'live probe module collision');require_plain_tree(source_configs);require_plain_tree(source_scripts);require_plain_tree(source_shaders)
if a.reuse_pair:
 prior=json.loads((dev/f'_op22_{a.reuse_pair}_scripts/r2_visual_ab_manifest.json').read_bytes());require(prior['pair']==a.reuse_pair and prior['dev']==str(dev) and prior['save_sha256']==SAVE and prior['stage_shader_patch_sha256']==summary['stage_shader_patch_sha256'] and prior['pause_before_sha']==summary['pause_before_sha'] and prior['pause_after_sha']==summary['pause_after_sha'] and prior['shader_files']==summary['shader_files'],'prior clone manifest not same basis')
 require(prior['seed_settings']==summary['seed_settings'],'original pq01 seed differs')
 for cell in ('a','b'):
  require_plain_tree(configs[cell]);require_plain_tree(shaders[cell]);require(tree_hash(configs[cell])==prior['configs_tree'][cell] and tree_hash(shaders[cell])==prior['shader_tree'][cell],'prior config/shader tree changed')
 require(hf(source_configs/PARAMS)==PAUSE_BEFORE,'live pause option changed')
if not a.prepare:print(json.dumps(summary,indent=2));print('DRY RUN ONLY: no writes');raise SystemExit
no_engine();summary['source_configs_tree']=tree_hash(source_configs);summary['source_scripts_tree']=tree_hash(source_scripts);summary['source_shaders_tree']=tree_hash(source_shaders)
if a.reuse_pair:require(all(summary[k]==prior[k] for k in ('source_configs_tree','source_scripts_tree','source_shaders_tree')),'live source changed since verified reusable clones')
shutil.copytree(source_scripts,scripts);(scripts/REL).write_bytes(binder);put_new(scripts/MOD,body);require(tree_hash(scripts,(REL,MOD))==tree_hash(source_scripts,(REL,)),'unrelated script clone differs')
for i,cell in enumerate(('a','b')):
 if not a.reuse_pair:
  shutil.copytree(source_configs,configs[cell]);(configs[cell]/PARAMS).write_bytes(pause_candidate);require(tree_hash(configs[cell],(PARAMS,))==tree_hash(source_configs,(PARAMS,)),'unrelated config clone differs');require(hf(configs[cell]/PARAMS)==sha(pause_candidate),'isolated pause_off mismatch')
  shutil.copytree(source_shaders,shaders[cell]);for_changes=payload.items()
  for rel,values in for_changes:(shaders[cell]/rel).write_bytes(values[i])
  require(tree_hash(shaders[cell],tuple(payload))==tree_hash(source_shaders,tuple(payload)),'unrelated shader differs')
 app[cell].mkdir();[(app[cell]/n).mkdir() for n in ('savedgames','logs','screenshots','settings')]
 for p in seed:target=app[cell]/p.relative_to(base);put_new(target,p.read_bytes());require(hf(target)==settings[p.relative_to(base).as_posix()],'seed changed')
 put_new(app[cell]/'savedgames/firstquest_native.scop',source_save.read_bytes());put_new(cfg[cell],cfg_data[cell]);require(not (app[cell]/'shaders_cache').exists(),'shader cache should start empty')
require(all(tree_hash(x)==summary[k] for x,k in ((source_configs,'source_configs_tree'),(source_scripts,'source_scripts_tree'),(source_shaders,'source_shaders_tree'))),'live source changed independently; stop')
summary['scripts_tree']=tree_hash(scripts);summary['configs_tree']={cell:tree_hash(configs[cell]) for cell in ('a','b')};summary['shader_tree']={cell:tree_hash(shaders[cell]) for cell in ('a','b')};put_new(manifest,json.dumps(summary,indent=2).encode());check_aliases(summary);print(json.dumps(summary,indent=2));print('PREPARED two isolated aliases; no launch')
