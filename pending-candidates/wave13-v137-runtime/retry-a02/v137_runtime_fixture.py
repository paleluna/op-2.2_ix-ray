#!/usr/bin/env python3
"""Isolated actual v136->v137 + signed ruck radiation + ordinary condition test. Root launches game only."""
from pathlib import Path
import argparse, importlib.util, json, re, shutil, struct, hashlib, sys, math
ROOT=Path(__file__).resolve().parent
SEED_SHA='b6843c80f6e7a7ecfb85e5d7b88b87631156fc9b215ae95391beb707713eeaa0'
SEED_SIZE=2141025
BEFORE='a47644b53fd21bd27ad23c2877f0458e63b3e03d82615f1ebf28016efead1409';AFTER='ed00c47735ec6d62f46c8b513766305cfd4183c0f229bab5114585c53107aab8'
PATCH='c9431c4128b9138faab3fa080de98c3b94f1862bd58738dba0ea808818a194c8'
CREATE=['OLD_V136_CONTROLS_PASS','POSTQUEST_HUD_READY','DISPOSABLE_IDS','DEFAULTS_RUCK_PASS','EXPOSURE_BASELINE_TELEMETRY','SAME_CALLBACK_SAVE_ENTER','SAVE_PUBLISHED','V137_CREATE_PASS']
RELOAD=['OLD_V136_CONTROLS_PASS','POSTQUEST_HUD_READY','V137_RELOAD_PASS']
OLD={1287:'bread',1473:'exo_military_outfit',1369:'akkumulytor'}
SECTIONS={'pos':'af_medusa','neg':'af_protomedusa','control':'akkumulytor'}
def load(name,path):
 s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

def require(ok,msg):
 if not ok: raise ValueError(msg)

def sha(b):return hashlib.sha256(b).hexdigest()
def close(a,b,t=2e-6):return math.isfinite(a) and abs(a-b)<=t
class Packet:
 def __init__(self,b):self.b=b;self.p=0
 def take(self,fmt):
  fmt='<'+fmt;n=struct.calcsize(fmt);require(self.p+n<=len(self.b),'packet cursor overrun');v=struct.unpack_from(fmt,self.b,self.p);self.p+=n;return v[0] if len(v)==1 else v
 def z(self):
  i=self.b.find(b'\0',self.p);require(i>=self.p,'unterminated stringZ');v=self.b[self.p:i];self.p=i+1;return v.decode('cp1251',errors='strict')
 def skip(self,n):require(n>=0 and self.p+n<=len(self.b),'packet length overrun');self.p+=n
 def rest(self):return self.b[self.p:]

def records(repo,path,lzo,version):
 a=load('envelope',repo/'tests/audit_save_envelope.py');raw=path.read_bytes();data=a.decode(raw,a.decoder(lzo));env=a.inspect(data);offset,n=a.chunks(data)[2];p=Packet(data[offset:offset+n]);count=p.take('I');rows={}
 for idx in range(count):
  n=p.take('H');sp=p.b[p.p:p.p+n];p.skip(n);m=p.take('H');up=p.b[p.p:p.p+m];p.skip(m);q=Packet(sp);require(q.take('H')==1,'invalid M_SPAWN');sec=q.z();name=q.z();q.skip(26);resp,id,parent,phantom,flags,ver,game,script,cdlen=q.take('9H');require(ver==version,'unexpected canonical CSE version');q.skip(cdlen);spawn=q.take('H');offset=q.p;size=q.take('H');require(size>=2 and offset+size==len(sp),'STATE packet boundary mismatch');require(id not in rows,'duplicate registry ID');rows[id]={'section':sec,'name':name,'id':id,'parent':parent,'version':ver,'state':q.rest(),'update':up,'state_sha':sha(q.rest())}
 require(p.p==len(p.b) and count==env['objects'],'registry/count mismatch');require(sha(path.read_bytes())==sha(raw),'save unexpectedly changed');return sha(raw),env,rows

def base_visual(state):
 p=Packet(state);p.take('HfIII');p.z();p.take('II');p.z();p.take('B');return p

def item(row):
 p=base_visual(row['state']);cond=p.take('f');n=p.take('I');require(n<=1000,'bad upgrade count');upgrades=[p.z() for _ in range(n)];flag,weight=p.take('Bf');require(flag in (0,1) and math.isfinite(weight),'invalid mass');r=p.take('f') if row['version']==137 else None
 require(math.isfinite(cond) and (r is None or math.isfinite(r)),'nonfinite item STATE')
 out={'id':row['id'],'section':row['section'],'condition':cond,'upgrades':upgrades,'mass_flag':flag,'weight':weight,'radiation':r,'state_sha':row['state_sha']}
 if row['section']=='exo_military_outfit':
  sec=p.z();q8=p.take('B');require(row['update'] and row['update'][-1]==q8,'STATE/UPDATE Exo battery mismatch');out.update(battery_section=sec,q8=q8)
 require(not p.rest(),'unexpected item subclass STATE tail');return out

def old_items(rows):
 out={str(id):item(rows[id]) for id,sec in OLD.items() if rows[id]['section']==sec and rows[id]['parent']==0};require(len(out)==3,'old controls missing')
 b,e,c=[out[str(i)] for i in OLD];require(b['mass_flag']==1 and close(b['weight'],.675) and e['mass_flag']==1 and close(e['weight'],16.375) and e['battery_section']=='akkumulytor' and e['q8']==105 and c['mass_flag']==0 and close(c['condition'],1),'old v136 sealed control mismatch');return out

def restrictors(rows):
 dogids=[38145,38147,38148,38150];rats=[38943,38944,38945];out={}
 for id in dogids+rats:
  if id not in rows: out[str(id)]={'present':False};continue
  q=rows[id];same_class=q['section'].startswith('dog_') if id in dogids else q['section'].startswith('rat_');same_name=q['name']==q['section']+str(id)
  if not (same_class and same_name):out[str(id)]={'present':False,'reused_section':q['section'],'reused_name':q['name']};continue
  p=base_visual(q['state']);p.take('BBBf');n=p.take('I');require(n<=4096,'invalid out dynamic vector');ov=[p.take('H') for _ in range(n)];n=p.take('I');require(n<=4096,'invalid in dynamic vector');iv=[p.take('H') for _ in range(n)];out[str(id)]={'present':True,'section':q['section'],'name':q['name'],'out':ov,'in':iv}
 return out

def parse_report(p,markers):
 s=p.read_text(encoding='ascii');lines=s.splitlines();pos=-1
 for marker in markers:
  loc=[i for i,l in enumerate(lines) if l.startswith(marker)];require(len(loc)==1 and loc[0]>pos,'missing, duplicated or out-of-order marker '+marker);pos=loc[0]
 require('ERROR' not in s,'fixture error');return s

def runtime_logs(repo,tag,expected,engine_sha):
 folder=repo/'.local/reports/runtime';p=folder/(tag+'.json');l=folder/(tag+'.log');r=json.loads(p.read_text(encoding='utf-8-sig'));text=l.read_text(encoding='cp1251',errors='replace')
 require(r['engine_sha256'].lower()==engine_sha and r['exit_code']==0 and r['log_present'] and sha(l.read_bytes()).lower()==r['log_sha256'].lower(),'runner hash/exit mismatch')
 require('* Creating new game' not in text and '* Game '+expected+' is successfully loaded' in text,'not actual exact named IX save load')
 for pat in [r'^FATAL ERROR\s*$',r'\[LUA\] Error:',r'!!!DLTX ERROR',r'Cannot register class',r'OP22 missing callback:']:
  require(not re.search(pat,text,re.M),'engine error: '+pat)
 return {'runtime_report':str(p),'log_sha':sha(l.read_bytes()),'source_save':expected,'release_cleanup_logs':[x for x in text.splitlines() if '[OP22 RESTRICTOR]' in x]}

def build_stage(repo,dev,bin):
 st=repo/'docs/WAVE13_BUILD_STAGE.json';vr=repo/'docs/WAVE13_BUILD_VERIFIED.json';s=json.loads(st.read_text(encoding='utf-8-sig'));v=json.loads(vr.read_text(encoding='utf-8-sig'));require(s['target']=='dev/'+bin and s['existing_bin_unchanged'] is True and s['build_directory']==v['directory'] and v['build']['status']=='success' and v['build']['patch']=='wave13-frozen89-native-patch-groups-v137-grid-condition-release' and v['build']['commit']=='ebfe2458295a73b4e3e1c011576a5f621f629ce4','not independently verified frozen 89-group Wave13 build')
 files={x['name']:x for x in s['files']};pairs={x['binary']:x for x in v['verified_module_pdb_pairs']};expected={'xrEngine.exe','xrGame.dll','xrScripts.dll','xrCore.dll','xrEngineCore.dll','xrUI.dll','xrRender_R2.dll'};required=expected|{'lua51.dll','lzo2.dll'};require(len(files)==s['file_count']==len(s['files']) and expected==pairs.keys() and required<=files.keys(),'incomplete Wave13 stage / seven PDB pair manifest')
 for name in required:
  p=dev/bin/name;require(p.stat().st_size==files[name]['size'] and sha(p.read_bytes())==files[name]['sha256'],'Wave13 staged binary mismatch '+name)
 for name,mod in pairs.items():
  require(mod['sha256']==files[name]['sha256'] and mod['bytes']==files[name]['size'] and mod['matching_pdbs'],'PDB-verified binary differs from staged '+name)
  for pdb in mod['matching_pdbs']:
   # stage_local_build already hash-verified every copied PDB; additionally bind
   # CodeView GUID/age evidence and exact name/hash/size to that stage report.
   p=pdb['name'];require(p in files and pdb['sha256']==files[p]['sha256'] and pdb['bytes']==files[p]['size'] and (dev/bin/p).stat().st_size==pdb['bytes'] and pdb['guid'] and pdb['age']>0,'verified debug identity differs from stage '+p)
 header=repo/'.local/ixray-source/src/xrServerEntities/xrServer_Objects.h';require(re.search(rb'#define SPAWN_VERSION\s+u16\(137\)',header.read_bytes()),'native v137 source not integrated')
 return {'engine_sha':files['xrEngine.exe']['sha256'],'game_sha':files['xrGame.dll']['sha256'],'lua_sha':files['lua51.dll']['sha256'],'lzo_sha':files['lzo2.dll']['sha256'],'stage_manifest_sha':sha(st.read_bytes()),'build_verification_sha':sha(vr.read_bytes())}

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--repo',type=Path,required=True);ap.add_argument('--game-root',type=Path,required=True);ap.add_argument('--tag',required=True);ap.add_argument('--bin',default='bin_ixray_wave13');ap.add_argument('--lua-dll',type=Path);ap.add_argument('--create-run');ap.add_argument('--reload-run');g=ap.add_mutually_exclusive_group(required=True);g.add_argument('--plan',action='store_true');g.add_argument('--prepare',action='store_true');g.add_argument('--seal',action='store_true');g.add_argument('--check',action='store_true');a=ap.parse_args()
 repo=a.repo.resolve(strict=True);dev=a.game_root.resolve(strict=True);h=load('helper',repo/'tests/timer_pending_isolated/timer_pending_runtime_fixture_v2.py');require(dev.name.lower().endswith(' dev') and re.fullmatch(r'[a-z0-9_]{1,24}',a.tag) and a.bin=='bin_ixray_wave13','unsafe root/tag or not Wave13');require(not a.lua_dll or a.plan,'old Lua DLL only permitted for syntax-only plan')
 tag=a.tag;appname='_appdata_ixray_v137_'+tag;scriptname='_op22_v137_scripts_'+tag;configname='_op22_v137_configs_'+tag;cfgname='fsgame_v137_'+tag+'.ltx';inputname='op22_v137_'+tag+'_input';outputname='op22_v137_'+tag+'_output'
 app=h.target(dev,appname);clone=h.target(dev,scriptname);config=h.target(dev,configname);cfg=h.target(dev,cfgname);source=(dev/'gamedata/scripts').resolve(strict=True);config_source=(dev/'gamedata/configs').resolve(strict=True)
 seed=(dev/'_appdata_ixray_exo_exos04/savedgames/op22_exo_exos04.scop').resolve(strict=True);require(seed.is_relative_to(dev) and seed.stat().st_size==SEED_SIZE and h.hashfile(seed)==SEED_SHA,'sealed actual v136 input not exact')
 manifest_path=app/'op22_v137_manifest.json';seedcopy=app/'savedgames'/(inputname+'.scop');outcopy=app/'savedgames'/(outputname+'.scop');ready=app/('op22_v137_'+tag+'_reload.ready');evidence=app/'op22_v137_seal.json'
 dll=(a.lua_dll or dev/a.bin/'lua51.dll').resolve(strict=True);lzo=dll.with_name('lzo2.dll')
 if a.seal or a.check:
  h.no_engine();m=json.loads(manifest_path.read_text(encoding='utf-8'));require(m['tag']==tag and m['bin']==a.bin and m['game_root']==str(dev) and m['build']==build_stage(repo,dev,a.bin),'fixture/build identity mismatch');require(h.hashfile(cfg)==m['fsgame_sha'] and h.tree_hash(source)==m['live_scripts_sha'] and h.tree_hash(clone)==m['clone_scripts_sha'] and h.tree_hash(config_source)==m['live_config_sha'] and h.tree_hash(config)==m['clone_config_sha'],'live/clone scripts or config changed');require(h.hashfile(seedcopy)==SEED_SHA and h.hashfile(seed)==SEED_SHA,'sealed input mutated');thumb=app/'savedgames'/(outputname+'.dds');require(set(f.name for f in (app/'savedgames').iterdir())=={inputname+'.scop',outputname+'.scop',outputname+'.dds'} and thumb.read_bytes().startswith(b'DDS '),'unexpected save/thumbnail files')
  cp=app/('op22_v137_'+tag+'_create.probe');txt=parse_report(cp,CREATE)
  telemetry=re.search(r'^EXPOSURE_BASELINE_TELEMETRY actual_health=([-0-9.]+) actual_radiation=([-0-9.]+)$',txt,re.M);require(telemetry,'missing actor telemetry')
  inc=re.findall(r'^EXPOSURE_INCONCLUSIVE reason=(\w+) actual_health=([-0-9.]+) actual_radiation=([-0-9.]+) no_actor_setters=true$',txt,re.M)
  effmarkers=['ZERO_RUCK_BASELINE','POSITIVE_RUCK_EFFECT_PASS','NEGATIVE_RUCK_EFFECT_PASS'];exposure={'initial_health':float(telemetry[1]),'initial_radiation':float(telemetry[2]),'actor_setters':False}
  if inc:
   require(len(inc)==1 and inc[0][0] in ('unsafe_baseline','unsafe_positive','unsafe_negative','unstable_background','positive_not_observed','negative_not_observed'),'unexpected exposure inconclusive marker');exposure.update(status='INCONCLUSIVE_ACTOR_EXPOSURE',reason=inc[0][0],observed_health=float(inc[0][1]),observed_radiation=float(inc[0][2]),completed_markers=[name for name in effmarkers if name in txt])
  else:
   parse_report(cp,['EXPOSURE_BASELINE_TELEMETRY',*effmarkers,'SAME_CALLBACK_SAVE_ENTER']);exposure.update(status='ACTUAL_POSITIVE_NEGATIVE_RUCK_EFFECT_PASS')
  r=re.search(r'^DISPOSABLE_IDS pos=(\d+) neg=(\d+) control=(\d+)$',txt,re.M);require(r is not None,'missing IDs');ids={k:int(r[i+1]) for i,k in enumerate(SECTIONS)};require(len(set(ids.values()))==3 and not set(ids.values())&set(OLD),'disposable/old ID overlap')
  ss,se,sr=records(repo,seedcopy,lzo,136);ds,de,dr=records(repo,outcopy,lzo,137);require(ss==SEED_SHA and ds!=ss,'not distinct v137 resave');oi=old_items(sr);oo=old_items(dr)
  reused_id_history={k:{'prior_section':sr[id]['section'],'prior_name':sr[id]['name'],'prior_parent':sr[id]['parent']} for k,id in ids.items() if id in sr}
  require(all(sr[id]['parent']!=0 or sr[id]['section']!=SECTIONS[k] for k,id in ids.items() if id in sr),'fixture could be confused with original actor-owned same-section identity')
  new={k:item(dr[id]) for k,id in ids.items() if dr[id]['parent']==0 and dr[id]['section']==SECTIONS[k]};require(len(new)==3 and all(x['mass_flag']==0 for x in new.values()) and close(new['pos']['radiation'],.0075) and close(new['neg']['radiation'],-.0125) and close(new['control']['radiation'],0) and close(new['control']['condition'],.61),'actual raw persisted v137 item fields wrong')
  require(all(close(x['radiation'],0) for x in oo.values()),'old v136 config radiation default expected zero on v137 resave')
  cre=runtime_logs(repo,a.create_run or 'wave13-v137-'+tag+'-create',inputname,m['build']['engine_sha']);before_refs=restrictors(sr);after_refs=restrictors(dr)
  # The exact known transient AMK zone is intentionally removed during load.
  # Prove lifecycle cleanup independently from item persistence, not by accepting
  # the Wave12 guard. Correct log, zero unresolved ID, preserved unrelated target.
  cleanup=[x for x in cre['release_cleanup_logs'] if 'release id=778 name=amk_zone_smallrain_average0778 removed dynamic refs owners=4 out=0 in=4' in x];missing=[x for x in cre['release_cleanup_logs'] if 'missing_dynamic_id=778' in x]
  require(len(cleanup)==1,'Wave13 exact AMK release cleanup marker absent')
  missing_owners=[int(x[1]) for line in missing if (x:=re.search(r'creature=(\d+) name=dog_weak\d+ direction=in missing_dynamic_id=778',line))]
  require(not missing or (len(missing)==4 and sorted(missing_owners)==[38145,38147,38148,38150]),'unexpected missing dynamic ref beyond proven queued snapshot')
  require(sr[778]['name']=='amk_zone_smallrain_average0778' and sr[6090]['section']=='zone_radioactive_average' and sr[6090]['name']=='esc_zone_radioactive_weak','sealed restriction targets differ')
  require(6090 in dr and dr[6090]['section']==sr[6090]['section'] and dr[6090]['name']==sr[6090]['name'],'unrelated valid radiation restrictor did not retain identity; test inconclusive')
  dogs=[str(id) for id in (38145,38147,38148,38150)];rats=[str(id) for id in (38943,38944,38945)]
  require(all(before_refs[id]['present'] and before_refs[id]['in']==[778] and not before_refs[id]['out'] for id in dogs),'sealed dog refs differ')
  require(all(before_refs[id]['present'] and before_refs[id]['in']==[6090] and not before_refs[id]['out'] for id in rats),'sealed rat refs differ')
  dog_survivors=[id for id in dogs if after_refs[id]['present'] and after_refs[id]['name']==before_refs[id]['name']];rat_survivors=[id for id in rats if after_refs[id]['present'] and after_refs[id]['name']==before_refs[id]['name']]
  require(dog_survivors and rat_survivors,'no surviving original dog or rat reference controls; persistence cleanup inconclusive')
  require(all(778 not in after_refs[id]['in'] and 778 not in after_refs[id]['out'] for id in dog_survivors),'released anomaly ID still in surviving dog vectors')
  require(all(6090 in after_refs[id]['in'] for id in rat_survivors),'valid unrelated radioactivity ref lost in surviving rat')
  res={'status':'ACTUAL_V137_NATIVE_RESAVE_ITEM_FIELDS_PASS_PARTIAL_CLASSIFIED','exposure':exposure,'restrictor_lifecycle_status':('PARTIAL_CLIENT_SPAWN_SNAPSHOT_STALE_AUTHORITATIVE_CSE_CLEAN' if missing else 'ACTUAL_RELEASE_CLEANUP_PASS'),'input_sha':ss,'output_sha':ds,'native_output_thumbnail_sha':h.hashfile(thumb),'output_envelope':de,'old_input':oi,'old_v137':oo,'new_v137':new,'ids':ids,'reused_id_history':reused_id_history,'create_probe_sha':h.hashfile(cp),'create_runtime':cre,'restrictor_evidence':{'v136':before_refs,'v137':after_refs,'cleanup_logs':cleanup,'missing_logs':missing,'dog_survivors_verified':dog_survivors,'rat_survivors_verified':rat_survivors,'actual_target6090_identity':dr[6090]['name']}}
  if a.seal:
   require(not evidence.exists() and not ready.exists(),'fixture already sealed');evidence.write_text(json.dumps(res,indent=2),encoding='utf-8');ready.write_text(tag+'\n',encoding='ascii');print(json.dumps(res,indent=2));return
  sealed=json.loads(evidence.read_text(encoding='utf-8'));require(sealed==res and ready.read_text(encoding='ascii').strip()==tag,'sealed runtime evidence/output changed')
  rp=app/('op22_v137_'+tag+'_reload.probe');txt=parse_report(rp,RELOAD);rx=re.search(r'^V137_RELOAD_PASS pos=(\d+) positive=([-0-9.]+) neg=(\d+) negative=([-0-9.]+) control=(\d+) condition=([-0-9.]+) raw_eof=true ruck=true$',txt,re.M);require(rx and [int(rx[i]) for i in (1,3,5)]==[ids[k] for k in SECTIONS] and close(float(rx[2]),.0075) and close(float(rx[4]),-.0125) and close(float(rx[6]),.61),'actual reload proof mismatched')
  relrun=runtime_logs(repo,a.reload_run or 'wave13-v137-'+tag+'-reload',outputname,m['build']['engine_sha']);require(not any('missing_dynamic_id=778' in x for x in relrun['release_cleanup_logs']),'reloaded raw-clean v137 save still shows old stale restriction: separate unresolved blocker');res.update(status='ACTUAL_V137_ITEM_FIELDS_CREATE_RESAVE_RELOAD_PASS_EXPOSURE_AND_RESTRICTIONS_SEPARATELY_CLASSIFIED',reload_probe_sha=h.hashfile(rp),reload_runtime=relrun);p=app/'op22_v137_evidence.json';require(not p.exists(),'evidence already exists');p.write_text(json.dumps(res,indent=2),encoding='utf-8');print(json.dumps(res,indent=2));return
 require(not any(p.exists() for p in (app,clone,config,cfg)),'fresh aliases required');require(source.is_relative_to(dev) and config_source.is_relative_to(dev),'live source outside DEV')
 patch_dir=repo/'pending-candidates/inventory-radiation-wave12';patch=(patch_dir/'op22-gamedata-inventory-radiation-v137.patch').read_bytes();require(sha(patch)==PATCH,'schema patch exact hash mismatch')
 schema=(source/'m_netpk.script').read_bytes();require(sha(schema) in (BEFORE,AFTER),'unexpected live schema');schema_after=schema if sha(schema)==AFTER else load('patch',repo/'tools/verify_native_patch_chain.py').apply_delta(schema,patch);require(sha(schema_after)==AFTER,'v137 schema replay mismatch')
 binder=(source/'binders/bind_actor.script').read_bytes();require(sha(binder)==h.KNOWN_ACTOR,'actor binder differs from verified anchor');raw=binder;nl=b'\r\n' if b'\r\n' in raw else b'\n';old=b'function actor_binder:update250(delta)\n\tTimer:update()\nend'.replace(b'\n',nl);new=b'function actor_binder:update250(delta)\n\tTimer:update()\n\top22_v137_runtime_probe.tick(self.object)\nend'.replace(b'\n',nl);require(raw.count(old)==1,'binder anchor mismatch');binder=raw.replace(old,new,1)
 t=(ROOT/'op22_v137_runtime_probe.script').read_bytes()
 for k,v in {'TAG':tag,'APP':appname,'SCRIPTS':scriptname,'CONFIG':configname,'OUTPUT':outputname}.items():
  tok=('@@'+k+'@@').encode();require(t.count(tok)==1,'probe token count');t=t.replace(tok,v.encode())
 require(b'@@' not in t and not (source/'op22_v137_runtime_probe.script').exists(),'probe unresolved/live contamination');payload={'m_netpk.script':schema_after,'binders/bind_actor.script':binder,'op22_v137_runtime_probe.script':t}
 for b in payload.values():h.compile_only(b,dll)
 fsgame=h.cfg_bytes((dev/'fsgame.ltx').read_bytes(),appname,scriptname);out=[];n=0
 for line in fsgame.splitlines(True):
  if line.startswith(b'$game_config$'):require(line.count(b'$game_data$')==1 and line.count(b'configs\\')==1,'config alias mismatch');line=line.replace(b'$game_data$',b'$fs_root$').replace(b'configs\\',configname.encode()+b'\\');n+=1
  out.append(line)
 require(n==1,'config alias count');fsgame=b''.join(out);params=(config_source/'op22_params.ltx').read_bytes();rx=rb'(?m)^([ \t]*pause_on_load[ \t]*=[ \t]*)on([ \t]*\r?$)';require(len(re.findall(rx,params))==1,'expected single live pause_on_load=on');changed=re.sub(rx,rb'\g<1>off\g<2>',params,count=1)
 ss,se,sr=records(repo,seed,lzo,136);require(ss==SEED_SHA,'v136 sealed input changed');oi=old_items(sr);refs=restrictors(sr)
 m={'tag':tag,'game_root':str(dev),'bin':a.bin,'appdata':appname,'scripts':scriptname,'config':configname,'fsgame':cfgname,'fsgame_sha':sha(fsgame),'input':inputname,'output':outputname,'input_sha':SEED_SHA,'seed_controls':oi,'seed_restrictors':refs,'payload_hashes':{k:sha(v) for k,v in payload.items()},'schema_source_sha':sha(schema)}
 if a.plan:print(json.dumps(m,indent=2));print('PLAN only: exact sealed v136 input decoded, v137 schema delta replayed, Lua syntax compiled. No build/launch or game writes.');return
 h.no_engine();m['build']=build_stage(repo,dev,a.bin);h.require_plain_tree(source);h.require_plain_tree(config_source);template=(dev/'_appdata_ixray_').resolve(strict=True);require(template.is_relative_to(dev),'profile escaped DEV');h.require_plain_tree(template/'settings');m['live_scripts_sha']=h.tree_hash(source);m['live_config_sha']=h.tree_hash(config_source)
 shutil.copytree(source,clone);shutil.copytree(config_source,config)
 for k,b in payload.items():dst=(clone/k).resolve();require(dst.is_relative_to(clone),'unsafe cloned payload');dst.write_bytes(b);require(dst.read_bytes()==b,'payload write failed')
 (config/'op22_params.ltx').write_bytes(changed);require(h.tree_hash(clone,tuple(payload))==h.tree_hash(source,tuple(payload)) and h.tree_hash(config,('op22_params.ltx',))==h.tree_hash(config_source,('op22_params.ltx',)) and h.tree_hash(source)==m['live_scripts_sha'] and h.tree_hash(config_source)==m['live_config_sha'],'unrelated cloned or live bytes changed');m['clone_scripts_sha']=h.tree_hash(clone);m['clone_config_sha']=h.tree_hash(config)
 app.mkdir();[(app/k).mkdir() for k in ('savedgames','logs','screenshots')];shutil.copytree(template/'settings',app/'settings')
 for name in ('user.ltx','ixr_options.ixr'):
  src=(template/name).resolve(strict=True);require(src.is_relative_to(template),'profile file escaped DEV');shutil.copy2(src,app/name)
 shutil.copy2(seed,seedcopy);require(h.hashfile(seedcopy)==SEED_SHA and h.hashfile(seed)==SEED_SHA,'seed copy mismatch');cfg.write_bytes(fsgame);require(h.hashfile(cfg)==m['fsgame_sha'],'fsgame write mismatch');manifest_path.write_text(json.dumps(m,indent=2),encoding='utf-8');print(json.dumps(m,indent=2));print('PREPARED isolated exact staged native v137 + paired Lua and sealed fresh IX v136 seed. No game launched.')
if __name__=='__main__':main()







