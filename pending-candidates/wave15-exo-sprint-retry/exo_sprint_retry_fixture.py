#!/usr/bin/env python3
"""Root-exclusive sprint-only retry from report104's exact already-healed v137 checkpoint.
Two explicit source gates, Wave14 or root-confirmed new Wave15. No engine launch or live writes.
"""
from pathlib import Path
import argparse,hashlib,importlib.util,json,os,re,shutil,sys
S=Path(__file__).resolve().parent;R=Path(os.environ.get('OP22_REPO',str(S.parents[1]))).resolve()
def load(n,p):
 spec=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
w=load('exo_sprint_w14',R/'pending-candidates/wave14-exo-movement/wave14_movement_fixture.py');h=w.h;v=w.v;old=w.old;require=w.require;hf=h.hashfile;sha=w.sha
W15=R/'pending-candidates/legacy-shotgun-slot14/slot14_wave15_runtime_fixture.py'
SOURCE_SHA='6d63bfbf98193b8227c500e8e4fea0433874245a6d0834a17053da052853c54c';REPORT_SHA='6b56dab2d46be35f1e60a6c7bde9474ef7908acb65e91dc63be6469cb1513420';HEADER_SHA='8f90580f82214e1a3a83851086387b02a61850029e92af500c899ad6b058dcce';EXPORT_SHA='4b13360fa30562fa7603bb2a25948041c11ad2e9c7f57ef02d06dd961eb5497e';PHASES=('CHARGED_SPRINT','ORDINARY_MASK_SPRINT','DEPLETED_SPRINT');MODULE='op22_exo_sprint_retry_probe.script';BINDER='binders/bind_actor.script';MNAME='sprint_retry_manifest.json'
def readj(p):return json.loads(p.read_text(encoding='utf-8-sig'))

def source_action():
 src=R/'.local/ixray-source/src';head=src/'xrEngine/xr_level_controller.h';export=src/'xrGame/key_binding_registrator_script.cpp';h_=head.read_bytes();e=export.read_bytes();require(sha(h_)==HEADER_SHA and sha(e)==EXPORT_SHA,'native key enum/export source changed; re-audit exact sprint action')
 en=re.search(rb'enum EGameActions\s*\{(.*?)\}',h_,re.S);require(en and re.findall(rb'\bk[A-Z][A-Z_0-9]*\b',en[1])[:8]==[b'kLEFT',b'kRIGHT',b'kUP',b'kDOWN',b'kJUMP',b'kCROUCH',b'kACCEL',b'kSPRINT_TOGGLE'],'native sprint action ordinal no longer 7')
 require(b'value("kSPRINT_TOGGLE"' not in e and b'value("DIK_X", int(SDL_SCANCODE_X))' in e,'native Lua missing sprint export / DIK_X source proof differs')
 return {'ordinal':7,'header_sha':HEADER_SHA,'export_sha':EXPORT_SHA,'native_lua_sprint_name_absent':True,'actual_published_DIK_X':'SDL_SCANCODE_X; numeric value resolved at runtime, never guessed'}

def source(dev,lzo):
 report=R/'docs/RUNTIME_TEST_104_WAVE14_EXO_V137_HEALED_NATIVE_MOVEMENT_PARTIAL.json';require(hf(report)==REPORT_SHA,'report104 exact evidence changed');r=readj(report);s=r['actual_checkpoint_seal'];require(s['status']=='ACTUAL_HEALTHY_CHARGED_CANONICAL_V137_CHECKPOINT_PASS' and s['source_sha']==w.SHA and s['output_sha']==SOURCE_SHA and s['medkit_consumed'] is True,'wrong actual current-v137 checkpoint evidence')
 root=dev/'_appdata_ixray_exo_mv14_mv1401_seed';f=(dev/s['output_relative']).resolve(strict=True);require(f.parent==(root/'savedgames').resolve(strict=True) and f.stat().st_size==2189883 and hf(f)==SOURCE_SHA and hf(root/'movement_checkpoint_seal.json')==r['checkpoint_seal_sha'],'actual source checkpoint seal changed')
 require(hf(w.source(dev))==w.SHA,'historical physical native source changed');require(w.proof(f,lzo,137,SOURCE_SHA,True)==s['raw_output'],'exact raw current-v137 charged/healthy checkpoint mismatch');return f,s['raw_output']

def stage(dev,a,previous=None,full=True):
 if a.wave=='14':
  require(a.bin=='bin_ixray_wave14' and not any((a.stage_sha,a.verified_sha,a.stage_report,a.verified_report,a.build_patch)),'Wave14 exact historical stage only; no foreign parameters');b=w.build(dev);require(previous is None or b==previous,'Wave14 actual pinned build changed');return b,w.SYSTEM,w.SCHEMA
 require(a.wave=='15' and all((a.bin,a.stage_sha,a.verified_sha,a.stage_report,a.verified_report,a.build_patch)),'explicit root-confirmed Wave15 stage/build required')
 require(re.fullmatch(r'WAVE15(?:_[A-Z0-9]+)*_BUILD_STAGE\.json',a.stage_report) and re.fullmatch(r'WAVE15(?:_[A-Z0-9]+)*_BUILD_VERIFIED\.json',a.verified_report),'explicit Wave15 actual report names only');z=load('exo_sprint_w15',W15);b=z.verify_stage(dev,a,previous=previous,full=full);z.expected_files(dev);return b,z.SYSTEM,z.SCHEMA

def paths(dev,a):
 stem='exo_sprint_'+a.tag;return {'app':h.target(dev,'_appdata_ixray_'+stem),'scripts':h.target(dev,'_op22_scripts_'+stem),'configs':h.target(dev,'_op22_configs_'+stem),'fs':h.target(dev,'fsgame_'+stem+'.ltx'),'save':'op22_'+stem+'_input','tag':a.tag}
def data(dev,a,x,schema,dll):
 src=(dev/'gamedata/scripts').resolve(strict=True);cfg=(dev/'gamedata/configs').resolve(strict=True);require(src.is_relative_to(dev) and cfg.is_relative_to(dev) and not(src/MODULE).exists(),'test module/source scope')
 b=old.edit_binder((src/BINDER).read_bytes());anchor=b'op22_exo_movement_probe.tick(self.object)';require(b.count(anchor)==1,'exact binder hook mismatch');b=b.replace(anchor,b'op22_exo_sprint_retry_probe.tick(self.object)',1);probe=(S/MODULE).read_bytes()
 for k,val in {'TAG':x['tag'],'APP':x['app'].name,'SCRIPTS':x['scripts'].name,'CONFIG':x['configs'].name}.items():
  t=('@@'+k+'@@').encode('ascii');require(probe.count(t)==1,'probe token '+k);probe=probe.replace(t,val.encode('ascii'),1)
 require(b'@@' not in probe,'unresolved probe token');m=(src/'m_netpk.script').read_bytes();require(sha(m)==schema,'actual canonical native schema differs')
 for z in (b,probe,m):h.compile_only(z,dll)
 fsgame=h.cfg_bytes((dev/'fsgame.ltx').read_bytes(),x['app'].name,x['scripts'].name);n=0;out=[]
 for l in fsgame.splitlines(True):
  if l.startswith(b'$game_config$'):
   require(l.count(b'$game_data$')==1 and l.count(b'configs\\')==1,'config alias mismatch');l=l.replace(b'$game_data$',b'$fs_root$').replace(b'configs\\',x['configs'].name.encode()+b'\\');n+=1
  out.append(l)
 require(n==1,'config alias count');fsgame=b''.join(out);params=(cfg/'op22_params.ltx').read_bytes();rx=rb'(?m)^([ \t]*pause_on_load[ \t]*=[ \t]*)on([ \t]*\r?$)';require(len(re.findall(rx,params))==1,'exact pause setting');new=re.sub(rx,rb'\g<1>off\g<2>',params,count=1)
 return src,cfg,{MODULE:probe,BINDER:b},fsgame,params,new

def prepare(dev,a,plan=False):
 if not plan:h.no_engine()
 x=paths(dev,a);require(not any(x[k].exists() for k in ('app','scripts','configs','fs')),'fresh isolated alias only');b,system,schema=stage(dev,a);native=source_action();source_file,pr=source(dev,dev/a.bin/'lzo2.dll');src,cfg,files,fs,params,changed=data(dev,a,x,schema,dev/a.bin/'lua51.dll')
 template=w.source(dev).parent.parent;u=template/'user.ltx';require(hf(u)==w.USER and b'bind sprint_toggle kX' in u.read_bytes(),'exact actual original native control profile or sprint binding changed');require(hf(cfg/'system.ltx')==system,'exact paired live system mismatch')
 m={'tag':x['tag'],'wave':a.wave,'save_name':x['save'],'source_sha':SOURCE_SHA,'source_proof':pr,'report104_sha':REPORT_SHA,'native_action_proof':native,'files':{k:sha(z) for k,z in files.items()},'fsgame_sha':sha(fs),'pause_live_sha':sha(params),'pause_isolated_sha':sha(changed),'build':b,'system_sha':system,'schema_sha':schema,'profile_sha':w.USER}
 if plan:print(json.dumps({'status':'EXACT_SOURCE_GATED_SPRINT_ONLY_PLAN_NO_RUNTIME',**m},indent=2));return
 h.require_plain_tree(src);h.require_plain_tree(cfg);m['live_scripts_sha']=h.tree_hash(src);m['live_configs_sha']=h.tree_hash(cfg);shutil.copytree(src,x['scripts']);shutil.copytree(cfg,x['configs'])
 for f,z in files.items():
  q=(x['scripts']/f).resolve();require(q.is_relative_to(x['scripts']),'payload escape');q.write_bytes(z);require(q.read_bytes()==z,'payload write mismatch')
 (x['configs']/'op22_params.ltx').write_bytes(changed);require(h.tree_hash(x['scripts'],tuple(files))==h.tree_hash(src,tuple(files)) and h.tree_hash(x['configs'],('op22_params.ltx',))==h.tree_hash(cfg,('op22_params.ltx',)),'unexpected clone differences')
 m['clone_scripts_sha']=h.tree_hash(x['scripts']);m['clone_configs_sha']=h.tree_hash(x['configs']);app=x['app'];app.mkdir();[(app/k).mkdir() for k in ('savedgames','logs','screenshots','settings')]
 for name in ('user.ltx','ixr_options.ixr','ixr_options.ltx'):
  q=template/name
  if q.is_file():shutil.copy2(q,app/name)
 for q in (template/'settings').glob('*.ltx'):shutil.copy2(q,app/'settings'/q.name)
 shutil.copy2(source_file,app/'savedgames'/(x['save']+'.scop'));require(hf(app/'savedgames'/(x['save']+'.scop'))==hf(source_file)==SOURCE_SHA and hf(app/'user.ltx')==w.USER,'source/profile copy differs');h.put_new(x['fs'],fs);require(h.tree_hash(src)==m['live_scripts_sha'] and h.tree_hash(cfg)==m['live_configs_sha'],'live tree changed');h.put_new(app/MNAME,json.dumps(m,indent=2).encode('ascii'));print(json.dumps({'status':'PREPARED_SPRINT_ONLY_NO_ENGINE_LAUNCH','manifest_sha':hf(app/MNAME),'runner_command':{'GameRoot':str(dev),'Bin':a.bin,'Tag':f'wave{a.wave}-exo-sprint-{a.tag}','LoadSave':x['save'],'FsLtx':x['fs'].name,'AppDataName':x['app'].name,'TimeoutSeconds':240,'StopOnFatal':True,'Execute':True},'manifest':m},indent=2,ensure_ascii=True))

def markers(lines):
 require(not any(l.startswith('MOVEMENT_FIXTURE_ERROR ') for l in lines),'actual fixture error');term=[(i,l) for i,l in enumerate(lines) if l.startswith('SPRINT_RETRY_DONE ')];require(len(term)==1,'actual sprint-only terminal missing/repeated');ti,t=term[0];require('native_action_ordinal=7 no_story_writes=true source_save_read_only=true original_mask_restore=true' in t,'scope/ordinal evidence missing')
 ip=[(i,l) for i,l in enumerate(lines) if l.startswith('MOVEMENT_INPUT_PASS ')];bp=[(i,l) for i,l in enumerate(lines) if l.startswith('SPRINT_BINDING_PROVEN ')];require(len(ip)<=1 and len(bp)<=1,'duplicate genuine input/binding marker');dk=None
 if bp:
  j,l=bp[0];m=re.fullmatch(r'SPRINT_BINDING_PROVEN action_ordinal=7 dik=(\d+) reverse_action=7 actual_DIK_X=true native_export_absent=true actual_binding_unblocked=true physical_key_clear=true',l);require(m and int(m[1])>0 and len(ip)==1 and ip[0][0]<j<ti and 'exo=1189 native_q8=204 ' in ip[0][1],'native genuine binding/charged input differs');dk=int(m[1])
 out={};details={};native=[];prior=bp[0][0] if bp else -1;missing=False
 for phase in PHASES:
  f=[(i,l) for i,l in enumerate(lines) if l.startswith(phase+'_PASS ') or l.startswith(phase+'_INCONCLUSIVE ')];require(len(f)<=1,'duplicate phase '+phase)
  status='PASS' if f and f[0][1].startswith(phase+'_PASS ') else 'INCONCLUSIVE' if f else 'NOT_RUN';out[phase]=status;details[phase]=f[0][1] if f else None;require(f'{phase}={status}' in t,'terminal status mismatch')
  if not f:missing=True;continue
  k,line=f[0];require(not missing and prior<k<ti,'actual phase order mismatch');n=int(re.search(r'pulses=(\d+)',line)[1]);inputs=[]
  for i,l in enumerate(lines):
   if l.startswith('SPRINT_NATIVE_INPUT phase='+phase+' '):
    z=re.fullmatch(r'SPRINT_NATIVE_INPUT phase=([A-Z_]+) pulse=(\d+) action_ordinal=7 sprint_dik=(\d+) forward_dik=(\d+) toggle_sent=(true|false) forward_pressed=true forward_held=true',l);require(z and prior<i<k and dk is not None and int(z[3])==dk and int(z[4])>0 and int(z[4])!=dk and int(z[2])==len(inputs)+1,'actual native sprint/forward dispatch evidence differs');inputs.append({'pulse':int(z[2]),'toggle_sent':z[5]=='true','sprint_dik':int(z[3]),'forward_dik':int(z[4]),'line':i+1})
  require(len(inputs)==n and (not inputs or inputs[0]['toggle_sent'] is True),'no actual sprint toggle for first input or incomplete pulse evidence');native.extend({'phase':phase,**x} for x in inputs)
  if status=='PASS':require(len(inputs)>0 and dk is not None,'false actual sprint PASS without native input');old.check_actual_pass(phase,line)
  prior=k
 require(t.startswith('SPRINT_RETRY_DONE '+('PASS' if all(x=='PASS' for x in out.values()) else 'PARTIAL')+' '),'false claimed terminal status')
 if out['DEPLETED_SPRINT']=='PASS':require(sum(l.startswith('DEPLETED_FIXTURE_SETUP ') and 'native_state_update_q8=0 installed_section_retained=true public_update_charge_only=true no_story_writes=true' in l for l in lines)==1,'actual fixture-only depletion evidence absent')
 require(not any('NATIVE_INVENTORY_OPEN_REQUEST' in l or 'NATIVE_KEY action=kQUICK_SAVE' in l for l in lines),'unrelated test action present');return {'results':out,'details':details,'terminal':t,'actual_sprint_bound_dik':dk,'native_dispatches':native,'status':'ACTUAL_SPRINT_ONLY_RETRY_PASS' if all(x=='PASS' for x in out.values()) else 'ACTUAL_SPRINT_ONLY_RETRY_PARTIAL'}

def check(dev,a):
 h.no_engine();x=paths(dev,a);m=readj(x['app']/MNAME);require(m['tag']==a.tag and m['wave']==a.wave and m['source_sha']==SOURCE_SHA and m['report104_sha']==REPORT_SHA,'exact fixture manifest differs');b,system,schema=stage(dev,a,m['build']);require(m['native_action_proof']==source_action() and m['system_sha']==system and m['schema_sha']==schema,'actual source gate changed');source_file,pr=source(dev,dev/a.bin/'lzo2.dll');require(pr==m['source_proof'],'actual immutable source evidence differs');inp=x['app']/'savedgames'/(x['save']+'.scop');require(hf(inp)==hf(source_file)==SOURCE_SHA and {z.resolve() for z in (x['app']/'savedgames').glob('*.scop')}=={inp.resolve()},'sprint-only isolated save changed/new save present')
 require(hf(x['fs'])==m['fsgame_sha'] and h.tree_hash(x['scripts'])==m['clone_scripts_sha'] and h.tree_hash(x['configs'])==m['clone_configs_sha'] and h.tree_hash(dev/'gamedata/scripts')==m['live_scripts_sha'] and h.tree_hash(dev/'gamedata/configs')==m['live_configs_sha'],'actual live/clone tree changed')
 for f,z in m['files'].items():require(hf(x['scripts']/f)==z,'fixture payload changed')
 tag=f'wave{a.wave}-exo-sprint-{a.tag}';rr=R/'.local/reports/runtime'/(tag+'.json');lg=rr.with_suffix('.log');r=readj(rr);require(r['test']==tag and r['bin']==a.bin and r['engine_sha256'].lower()==b['files']['xrEngine.exe'] and r['exit_code']==0 and r['log_present'] and r['log_sha256'].lower()==hf(lg) and not r['fatal_fields'] and not r['class_registration'] and not r['callbacks'] and r['dltx_errors']==0 and x['fs'].name in r['command'] and x['save']+'/single/alife/load' in r['command'],'actual exact runner/clean exit mismatch');text=lg.read_text(encoding='cp1251',errors='replace');require('* Creating new game' not in text and '* Game '+x['save']+' is successfully loaded' in text and not re.search(r"^\* Game .+?\.scop is successfully saved",text,re.M),'actual named load/output scope differs');condition=w.gate.native_condition_log(lg.read_bytes())
 p=x['app']/('op22_exo_move_'+a.tag+'.probe');lines=p.read_text('ascii').splitlines();z=markers(lines);z.update({'actual_source_sha':SOURCE_SHA,'actual_probe_sha':hf(p),'manifest_sha':hf(x['app']/MNAME),'runner_sha':hf(rr),'runner_log_sha':hf(lg),'native_condition_spawn':condition,'actual_scope':'Only three sprint cases not sent in report104, same actual healed charged canonical v137 save. Actual ordinal 7 DIK_X native control only, public ordinary movement mask restored, installed depletion on test-only copy, no new save. No independent direct actor_cant_move freeze or campaign proof.'});h.put_new(x['app']/'sprint_retry_evidence.json',json.dumps(z,indent=2).encode('ascii'));print(json.dumps(z,indent=2))

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',type=Path,required=True);p.add_argument('--tag',required=True);p.add_argument('--wave',choices=('14','15'),required=True);p.add_argument('--bin',required=True);p.add_argument('--stage-report');p.add_argument('--verified-report');p.add_argument('--stage-sha');p.add_argument('--verified-sha');p.add_argument('--build-patch');g=p.add_mutually_exclusive_group(required=True);g.add_argument('--plan',action='store_true');g.add_argument('--prepare',action='store_true');g.add_argument('--check',action='store_true');a=p.parse_args();dev=a.game_root.resolve(strict=True);require(dev.name.casefold().endswith(' dev') and re.fullmatch(r'[a-z0-9]{1,10}',a.tag),'DEV and safe tag only');
 if a.check:check(dev,a)
 else:prepare(dev,a,a.plan)
if __name__=='__main__':main()
