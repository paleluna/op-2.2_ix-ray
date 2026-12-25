from pathlib import Path
import argparse,hashlib,importlib.util,json,math,re,shutil,struct,time
P=Path(__file__).resolve().parent
SAVE='5f0bb4dee73b1983a7db15bf998aa2f181200be44c989951dc44e064082f81e2';BEFORE='56fb7fea88c131c7515458ca2730659650ba19391adb5b406d44e32385fbeff5';AFTER='a2dbb64d06a46e47716d60eb707e7f11590625af97c66a92fec1166e42179296';PATCH='8bdcc247a6cbe88294b1a97b83d547f877d341a3de12741d034c8ef8fcddbeb5';ACTOR='35899bb363462622fca8607acc449306bedd4a14bbddcf7d35483cbf29310c49';SYSTEM='520aa45f9d1115f4077950630dc87e2d0fbb98859dfaa3a7aaaa0e2203f76ef6';SCHEMAS={'ed00c47735ec6d62f46c8b513766305cfd4183c0f229bab5114585c53107aab8','81d29909fbecdc6cabee0b20006425def4c6f7bbe6e2e3dfb957a5d9aa016a3a'};BIN='bin_ixray_wave14';REL='binders/bind_actor.script';MOD='op22_prerandom_runtime_probe.script'
H=lambda b:hashlib.sha256(b).hexdigest();hf=lambda p:H(p.read_bytes())
def req(c,msg):
 if not c:raise ValueError(msg)
def load(n,p):
 s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def put(p,b):
 req(not p.exists(),'unsafe existing output '+str(p));p.write_bytes(b);req(p.read_bytes()==b,'output mismatch')
class Reader:
 def __init__(self,b,i=0,end=None):self.b=b;self.i=i;self.end=len(b) if end is None else end
 def take(self,n):req(0<=n<=self.end-self.i,'scoped Marshal overflow');v=self.b[self.i:self.i+n];self.i+=n;return v
 def u8(self):return self.take(1)[0]
 def u32(self):return struct.unpack('<I',self.take(4))[0]
 def val(self):
  t=self.u8()
  if t==3:
   x=struct.unpack('<d',self.take(8))[0];req(math.isfinite(x) and x==int(x),'noninteger scoped queue value');return int(x)
  if t==4:return self.take(self.u32())
  if t==5:
   req(self.u8()==2,'unsupported shared/userdata/function in scoped plain table');n=self.u32();req(n<=self.end-self.i,'scoped table length');end=self.i+n;q=Reader(self.b,self.i,end);out={}
   while q.i<end:
    k=q.val();req(isinstance(k,(bytes,int)) and k not in out,'duplicate/nonplain queue key');out[k]=q.val()
   req(q.i==end,'wrong scoped table boundary');self.i=end;return out
  raise ValueError(f'not a scoped plain value type {t}')
def named(m,k):
 needle=b'\x04'+struct.pack('<I',len(k))+k;req(m.count(needle)==1,'not unique scoped table '+str(k));i=m.index(needle)+len(needle);p=Reader(m,i);v=p.val();return v,H(m[i:p.i])
def raw_tables(repo,dev,p):
 e=load('raw_env',repo/'tests/audit_save_envelope.py');raw=p.read_bytes();data=e.decode(raw,e.decoder(dev/BIN/'lzo2.dll'));q,n=e.chunks(data)[0xa];m=data[q+4:q+n];req(struct.unpack_from('<I',data,q)[0]==len(m) and m[0]==0x8e,'wrong Marshal chunk');a,ah=named(m,b'op22_queues');b,bh=named(m,b'rqueues');req(hf(p)==H(raw),'input changed');return a,b,{'save_sha':H(raw),'marshal_sha':H(m),'queues_table_sha':ah,'references_table_sha':bh,'marshal_bytes':len(m)}
def original(repo,dev):
 p=repo/'.local/agent-staging/actor-events/wave14-heal15/healthy_firstquest.scop';req(hf(p)==SAVE,'exact genuine fresh IX source changed');a,b,m=raw_tables(repo,dev,p);req(m['queues_table_sha']=='4232973bd713b2f55394c41a1d738d5c76dfa0384586b335e33d6041803e3275' and m['references_table_sha']=='4cdaf1946de74324dc9019557c6d72a8f95616141a41282cfea028f870a3a048','raw source queue shape changed');req(a[b'last']==882 and set(a[b'items'])==set(b.values())==set(range(1,883)) and len(b)==882,'actual queue IDs differ');req(all(set(v)=={b'lo',b'hi',b'bag'} and not v[b'bag'] for v in a[b'items'].values()),'actual seed old bags differ');return p,a,b,m
def native(repo,dev):
 v=load('stage',repo/'pending-candidates/wave15-cse-skeleton/skeleton_runtime_fixture.py');m=v.stage(repo,dev);stage=json.loads((repo/'docs/WAVE14_BUILD_STAGE.json').read_bytes());files={x['name']:x['sha256'] for x in stage['files']};names=('xrEngine.pdb','xrGame.pdb','xrScripts.pdb','xrCore.pdb','xrEngineCore.pdb','xrUI.pdb','xrRender_R2.pdb');req(all(hf(dev/BIN/n)==files[n] for n in names),'actual PE/PDB bytes differ');m['pdbs']={n:files[n] for n in names};return m
def candidate(repo,dev):
 v=load('exact_patch',P/'verify.py');raw,new,delta,manifest=v.patch(dev);req(H(raw)==BEFORE and H(new)==AFTER and H(delta)==PATCH and delta==(P/'op22-gamedata-prerandom-original-ring.patch').read_bytes(),'exact Lua patch mismatch');return new
def names(h,dev,tag):
 app,clone,config,cfg=[h.target(dev,n) for n in ('_appdata_ixray_prerandom_'+tag,'_op22_prerandom_scripts_'+tag,'_op22_prerandom_configs_'+tag,'fsgame_prerandom_'+tag+'.ltx')];return app,clone,config,cfg
def preplan(repo,dev,tag):
 h=load('clone',repo/'tests/timer_pending_isolated/timer_pending_runtime_fixture_v2.py');src=dev/'gamedata/scripts';cs=dev/'gamedata/configs';dll=dev/BIN/'lua51.dll';app,clone,config,cfg=names(h,dev,tag);source,old,refs,rawproof=original(repo,dev);b=native(repo,dev);schema=hf(src/'m_netpk.script');req(schema in SCHEMAS and hf(cs/'system.ltx')==SYSTEM and hf(src/REL)==ACTOR and hf(src/'op22_compat.script')==BEFORE,'live schema/system/binder/compat pairing changed');req(not(src/MOD).exists(),'live probe contamination');compat=candidate(repo,dev);tok=H((str(dev)+'|'+tag+'|'+SAVE+'|'+AFTER+'|'+b['stage_sha']+'|'+schema).encode())[:24]
 expected=b'{'+b','.join(b'['+json.dumps(k.decode('ascii')).encode()+b']='+str(v).encode() for k,v in sorted(refs.items()))+b'}';probe=(P/MOD).read_bytes()
 for k,v in (('TAG',tag.encode()),('APP',app.name.encode()),('SCRIPTS',clone.name.encode()),('CONFIG',config.name.encode()),('TOKEN',tok.encode()),('EXPECTED',expected)):
  x=('@@'+k+'@@').encode();req(probe.count(x)==1,'probe token');probe=probe.replace(x,v,1)
 req(b'@@' not in probe,'unresolved probe token');actor=(src/REL).read_bytes();nl=b'\r\n' if b'\r\n' in actor else b'\n';a=b'function actor_binder:update250(delta)\n\tTimer:update()\nend'.replace(b'\n',nl);z=a[:-len(b'end')]+b'\top22_prerandom_runtime_probe.tick(self.object)'+nl+b'end';req(actor.count(a)==1,'exact binder update250 anchor');payload={REL:actor.replace(a,z,1),MOD:probe,'op22_compat.script':compat}
 for x in payload.values():h.compile_only(x,dll)
 fsgame=h.cfg_bytes((dev/'fsgame.ltx').read_bytes(),app.name,clone.name);lines=[];n=0
 for line in fsgame.splitlines(True):
  if line.startswith(b'$game_config$'):req(line.count(b'$game_data$')==1 and line.count(b'configs\\')==1,'config alias');line=line.replace(b'$game_data$',b'$fs_root$').replace(b'configs\\',config.name.encode()+b'\\');n+=1
  lines.append(line)
 req(n==1,'configuration alias missing');fsgame=b''.join(lines);params=(cs/'op22_params.ltx').read_bytes();rx=rb'(?m)^([ \t]*pause_on_load[ \t]*=[ \t]*)on([ \t]*\r?$)';req(len(re.findall(rx,params))==1,'expected original pause_on_load=on');changed=re.sub(rx,rb'\g<1>off\g<2>',params,count=1)
 m={'scope':'isolated_native_queue_mechanics_only_no_story_or_actor_mutation','tag':tag,'token':tok,'input':'op22_prerandom_'+tag+'_seed','output':'op22_prerandom_'+tag+'_out','appdata':app.name,'clone_scripts':clone.name,'clone_config':config.name,'fsltx':cfg.name,'fsltx_sha':H(fsgame),'live_compat_sha':BEFORE,'candidate_compat_sha':AFTER,'source_save_sha':SAVE,'source_raw_tables':rawproof,'schema_sha':schema,'system_sha':SYSTEM,'native_stage':b,'payload_hashes':{k:H(v) for k,v in payload.items()},'pause_before_sha':H(params),'pause_after_sha':H(changed),'probe_expected_refs':len(refs),'no_game_launch':True};return h,(app,clone,config,cfg),m,payload,fsgame,changed,source,old,refs

def verify_session(repo,dev,tag):
 h,paths,base,payload,fs,params,source,old,refs=preplan(repo,dev,tag);app,clone,config,cfg=paths;m=json.loads((app/'queue_manifest.json').read_bytes());req(all(m[k]==v for k,v in base.items()),'actual fixture manifest mismatch');req(hf(cfg)==m['fsltx_sha'] and hf(app/'savedgames'/(m['input']+'.scop'))==hf(source)==SAVE and hf(clone/'op22_compat.script')==AFTER and hf(config/'op22_params.ltx')==m['pause_after_sha'],'actual isolated source/patch aliases changed');req(all(hf(clone/k)==v for k,v in m['payload_hashes'].items()),'actual probe/binder changed');return h,paths,m,source,old,refs

def report(repo,dev,m,phase,run):
 p=repo/'.local/reports/runtime'/(run+'.json');l=p.with_suffix('.log');r=json.loads(p.read_bytes());text=l.read_text(encoding='cp1251',errors='replace');save=m['input'] if phase=='create' else m['output'];req(r['engine_sha256'].lower()==m['native_stage']['engine_sha'] and r['exit_code']==0 and r['log_present'] and r['log_sha256'].lower()==hf(l) and r['dltx_errors']==0 and not r['fatal_fields'] and not r['callbacks'] and not r['class_registration'] and '* Game '+save+' is successfully loaded' in text and m['fsltx'] in r['command'],'actual isolated native runner exit/load mismatch');return {'runner_sha':hf(p),'log_sha':hf(l),'elapsed_seconds':r['elapsed_seconds'],'native_runner_exit':r['exit_code']},text

def create_check(repo,dev,paths,m,source,old,refs,run):
 app,clone,config,cfg=paths;prefix=app/('op22_prerandom_'+m['tag']);observe=Path(str(prefix)+'_create.observe');s=observe.read_text(encoding='ascii');rr,log=report(repo,dev,m,'create',run);req(s.splitlines()[0]=='OP22_PRERANDOM_NATIVE='+m['token']+':create','wrong actual header');req('ACTUAL_QUEUE_PARTIAL' not in s and 'ACTUAL_SEED_882_REFERENCES_AND_LEGACY_BAGS_PASS ' in s and 'ACTUAL_ONE_LEGACY_QUEUE_LAZY_MIGRATED id=1 other_881_unchanged=true cursor=1' in s and 'ACTUAL_NATIVE_UUID_AND_2048_FIXED_RING_WRAP_PASS ' in s and 'ACTUAL_GAME_MARSHAL_BINARY_ROUNDTRIP_PASS ' in s,'actual in-game queue proof incomplete');rows=re.findall(r'^ACTUAL_QUEUE_RECORD label=(old|new1|new2) id=([A-Z0-9-]+) lo=(-?\d+) hi=(-?\d+) cursor=(\d+) preview=(-?\d+) binary_bytes=4096$',s,re.M);req([x[0] for x in rows]==['old','new1','new2'],'actual record markers incomplete');records=[];ids=[]
 for label,id,lo,hi,cursor,preview in rows:
  lo,hi,cursor,preview=map(int,(lo,hi,cursor,preview));raw=Path(str(prefix)+'_'+label+'.ring').read_bytes();values=struct.unpack('<1024i',raw);req(all(lo<=x<=hi for x in values) and values[cursor]==preview,'actual ring byte range/cursor mismatch');key=int(id) if label=='old' else id.encode();req((label=='old' and key==1 and (lo,hi)==(old[b'items'][1][b'lo'],old[b'items'][1][b'hi']) and cursor==1) or (label!='old' and re.fullmatch('[A-Z0-9]{8}(?:-[A-Z0-9]{4}){3}-[A-Z0-9]{8}',id) and (lo,hi,cursor)==((0,77,37) if label=='new1' else (2,2,1))),'wrong actual ring identity or bounds');ids.append(key);records.append({'label':label,'id':id,'lo':lo,'hi':hi,'cursor':cursor,'preview':preview,'sequence_sha':H(raw),'distinct_values':len(set(values))})
 req(len(set(ids))==3,'actual duplicate queue IDs');out=app/'savedgames'/(m['output']+'.scop');proof={'status':'ACTUAL_NATIVE_QUEUE_IN_SESSION_PASS_SAVE_NOT_PROVEN','source_unchanged':hf(source)==SAVE,'native_runner':rr,'actual_observe_sha':hf(observe),'records':records,'actual_output_save':None,'actual_saved_raw_proof':None}
 if 'ACTUAL_QUEUE_CREATE_PASS save_requested=true ' in s and out.is_file():
  req('* Game '+m['output']+'.scop is successfully saved' in log,'actual native save log missing');q,ref,p=raw_tables(repo,dev,out);req(ref==refs and q[b'last']==882 and len(q[b'items'])==884 and set(q[b'items'])==set(old[b'items'])|set(ids[1:]),'actual saved references or queue IDs changed');req(all(q[b'items'][i]==old[b'items'][i] for i in range(2,883)),'other 881 persisted old queues changed')
  for rec,key in zip(records,ids):
   row=q[b'items'][key];req(set(row)=={b'lo',b'hi',b'version',b'cursor',b'sequence'} and (row[b'lo'],row[b'hi'],row[b'version'],row[b'cursor'])==(rec['lo'],rec['hi'],2,rec['cursor']) and H(row[b'sequence'])==rec['sequence_sha'],'actual saved ring bytes/cursor differ')
  proof.update(status='ACTUAL_NATIVE_QUEUE_CREATE_AND_CANONICAL_SAVE_PASS_RELOAD_PENDING',actual_output_save=out.name,actual_saved_raw_proof=p)
 return proof

def main():
 a=argparse.ArgumentParser();a.add_argument('--repo',required=True,type=Path);a.add_argument('--game',required=True,type=Path);a.add_argument('--tag',required=True);a.add_argument('--phase',choices=('create','reload'),default='create');a.add_argument('--engine-log',type=Path);a.add_argument('--run-tag');g=a.add_mutually_exclusive_group(required=True);g.add_argument('--plan',action='store_true');g.add_argument('--prepare',action='store_true');g.add_argument('--release',action='store_true');g.add_argument('--check-create',action='store_true');g.add_argument('--prepare-reload',action='store_true');g.add_argument('--check-reload',action='store_true');x=a.parse_args();repo=x.repo.resolve(strict=True);dev=x.game.resolve(strict=True);tag=x.tag;req(dev.name.casefold().endswith(' dev') and re.fullmatch('[a-z0-9_]{1,14}',tag),'unsafe DEV/tag')
 if x.plan or x.prepare:
  h,paths,m,payload,fs,params,source,old,refs=preplan(repo,dev,tag);app,clone,config,cfg=paths;req(all(not p.exists() for p in paths),'existing isolated alias');print(json.dumps(m,indent=2));
  if x.plan:return
  h.no_engine();src=dev/'gamedata/scripts';cs=dev/'gamedata/configs';h.require_plain_tree(src);h.require_plain_tree(cs);template=dev/'_appdata_ixray_';h.require_plain_tree(template/'settings');m.update(prepared_ns=time.time_ns(),live_scripts_tree_sha=h.tree_hash(src),live_config_tree_sha=h.tree_hash(cs));app.mkdir();[(app/k).mkdir() for k in ('savedgames','logs','screenshots')];shutil.copytree(template/'settings',app/'settings')
  for k in ('user.ltx','ixr_options.ixr'):
   if(template/k).is_file():shutil.copy2(template/k,app/k)
  put(app/'savedgames'/(m['input']+'.scop'),source.read_bytes());shutil.copytree(src,clone);shutil.copytree(cs,config)
  for k,b in payload.items():p=(clone/k).resolve();req(p.is_relative_to(clone),'clone path escape');p.write_bytes(b)
  (config/'op22_params.ltx').write_bytes(params);put(cfg,fs);req(h.tree_hash(clone,tuple(payload))==h.tree_hash(src,tuple(payload)) and h.tree_hash(config,('op22_params.ltx',))==h.tree_hash(cs,('op22_params.ltx',)) and h.tree_hash(src)==m['live_scripts_tree_sha'] and h.tree_hash(cs)==m['live_config_tree_sha'],'unexpected unrelated clone/live diff');m.update(clone_scripts_tree_sha=h.tree_hash(clone),clone_config_tree_sha=h.tree_hash(config));put(app/'queue_manifest.json',json.dumps(m,indent=2).encode());put(app/('op22_prerandom_'+tag+'.phase'),('OP22_PRERANDOM_NATIVE='+m['token']+':create\n').encode());print('PREPARE PASS; no game launch');return
 h,paths,m,source,old,refs=verify_session(repo,dev,tag);app,clone,config,cfg=paths;prefix=app/('op22_prerandom_'+tag);phase=x.phase;head='OP22_PRERANDOM_NATIVE='+m['token']+':'+phase
 if x.release:
  req(x.engine_log is not None,'actual log required');l=x.engine_log.resolve(strict=True);req(l.is_relative_to((app/'logs').resolve(strict=True)) and l.name.startswith('ixray-') and l.stat().st_ctime_ns>=m['prepared_ns']-1000000000,'wrong actual log');text=l.read_text(encoding='cp1251',errors='replace');req(text.count('* End of synchronization A[1] R[1]')>=2 and 'FATAL ERROR' not in text and '[OP22 CONDITION] actor=0 legacy HUD independent condition-disable=1->0 god=0' in text and 'Loading DLL: xrRender_R2' in text,'actual native load/condition/R2 incomplete');obs=Path(str(prefix)+'_'+phase+'.observe');req(obs.read_bytes().splitlines()[0]==head.encode(),'actual phase header absent');req(Path(str(prefix)+'.phase').read_bytes()==(head+'\n').encode(),'actual phase mismatch');put(Path(str(prefix)+'_'+phase+'.gate'),(head+':ACTUAL_SYNC\n').encode());print('ACTUAL_NATIVE_QUEUE_GATE_RELEASED '+phase);return
 h.no_engine();req(h.tree_hash(dev/'gamedata/scripts')==m['live_scripts_tree_sha'] and h.tree_hash(dev/'gamedata/configs')==m['live_config_tree_sha'] and h.tree_hash(clone)==m['clone_scripts_tree_sha'] and h.tree_hash(config)==m['clone_config_tree_sha'],'unrelated live/clone data changed during run');cr=x.run_tag or 'wave14-queue-'+tag+'-create';crp=app/'queue_create_evidence.json'
 if x.check_create:
  result=create_check(repo,dev,paths,m,source,old,refs,cr);put(crp,json.dumps(result,indent=2).encode());print(json.dumps(result,indent=2));return
 if x.prepare_reload:
  result=json.loads(crp.read_bytes());req(result['status']=='ACTUAL_NATIVE_QUEUE_CREATE_AND_CANONICAL_SAVE_PASS_RELOAD_PENDING' and hf(app/'savedgames'/result['actual_output_save'])==result['actual_saved_raw_proof']['save_sha'],'actual raw create proof not accepted');p=Path(str(prefix)+'.phase');req(p.read_bytes()==('OP22_PRERANDOM_NATIVE='+m['token']+':create\n').encode(),'phase already changed');p.write_bytes(('OP22_PRERANDOM_NATIVE='+m['token']+':reload\n').encode());print('RELOAD PHASE PREPARED; no game launch');return
 result=json.loads(crp.read_bytes());req(result['status']=='ACTUAL_NATIVE_QUEUE_CREATE_AND_CANONICAL_SAVE_PASS_RELOAD_PENDING' and hf(app/'savedgames'/result['actual_output_save'])==result['actual_saved_raw_proof']['save_sha'],'actual canonical save changed');rr,log=report(repo,dev,m,'reload',x.run_tag or 'wave14-queue-'+tag+'-reload');obs=Path(str(prefix)+'_reload.observe');s=obs.read_text(encoding='ascii');req('ACTUAL_QUEUE_RELOAD_PASS all_original_references_and_other_881_exact=true three_binary_rings_exact=true no_further_save=true' in s and 'ACTUAL_QUEUE_PARTIAL' not in s and s.splitlines()[0]=='OP22_PRERANDOM_NATIVE='+m['token']+':reload','actual reload incomplete');rows=re.findall(r'^ACTUAL_RELOAD_RING_EXACT label=(old|new1|new2) id=([A-Z0-9-]+) cursor=(\d+) preview=(-?\d+)$',s,re.M);req(rows==[(a['label'],a['id'],str(a['cursor']),str(a['preview'])) for a in result['records']],'actual reload identities/cursor differ');result.update(status='ACTUAL_NATIVE_QUEUE_CREATE_SAVE_RELOAD_PASS',native_reload_runner=rr,actual_reload_observe_sha=hf(obs));put(app/'queue_final_evidence.json',json.dumps(result,indent=2).encode());print(json.dumps(result,indent=2))
if __name__=='__main__':main()
