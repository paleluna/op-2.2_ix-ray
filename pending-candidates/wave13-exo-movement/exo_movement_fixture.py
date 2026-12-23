#!/usr/bin/env python3
"""Read-only plan or prepare a unique isolated Wave13 Exo movement test.
Uses report84 actual sealed physical save, never old OP save, no output save.
No engine launch, no original story flag writes or live source/config changes.
"""
from pathlib import Path
import argparse, importlib.util, json, shutil, re
ROOT=Path(__file__).resolve().parent
REPO=ROOT.parent.parent
SHA='165107c923ee97aedc82ae3341b5b6c64b61a6ef1fd55fb0b79c8a11123640bb'
SIZE=2181000;SCHEMA_BEFORE='a47644b53fd21bd27ad23c2877f0458e63b3e03d82615f1ebf28016efead1409';SCHEMA_AFTER='ed00c47735ec6d62f46c8b513766305cfd4183c0f229bab5114585c53107aab8';SCHEMA_PATCH='c9431c4128b9138faab3fa080de98c3b94f1862bd58738dba0ea808818a194c8'
ACTOR='35899bb363462622fca8607acc449306bedd4a14bbddcf7d35483cbf29310c49';MODULE='op22_exo_movement_probe.script';BINDER='binders/bind_actor.script';PHASES=['CHARGED_WALK','CHARGED_SPRINT','ORDINARY_MASK_JUMP','ORDINARY_MASK_SPRINT','DEPLETED_JUMP','DEPLETED_SPRINT','DEPLETED_WALK','INVENTORY_INFO']
def load(name,p):
 s=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
v=load('v137_movement_parser_reuse',REPO/'pending-candidates/wave13-v137-runtime/v137_runtime_fixture.py');h=load('h_movement',REPO/'tests/timer_pending_isolated/timer_pending_runtime_fixture_v2.py');require=v.require;sha=v.sha;hashfile=h.hashfile

def paths(dev,tag):
 stem='exo_move_'+tag
 return {'app':h.target(dev,'_appdata_ixray_'+stem),'scripts':h.target(dev,'_op22_scripts_'+stem),'configs':h.target(dev,'_op22_configs_'+stem),'fs':h.target(dev,'fsgame_'+stem+'.ltx'),'save':'op22_'+stem+'_input'}

def source(dev):
 p=(dev/'_appdata_ixray_exo_exop01legacy/savedgames/op22_exo_exop01.scop').resolve(strict=True);require(p.is_relative_to(dev) and p.stat().st_size==SIZE and hashfile(p)==SHA,'not exact immutable report84 physical IX save');return p

def input_proof(dev,p,lzo):
 hs,env,rows=v.records(REPO,p,lzo,136);require(hs==SHA,'sealed physical input changed');row=rows[1189];require(row['parent']==0 and row['section']=='exo_military_outfit','native source Exo identity wrong');d=v.item(row)
 require(d['mass_flag']==1 and abs(d['weight']-18)<2e-6 and d['battery_section']=='akkumulytor' and d['q8']==204,'sealed physical Exo mass/charge mismatch')
 require(not any(x['parent']==0 and x['section']=='akkumulytor' for x in rows.values()),'native input has unrelated loose actor battery');retired=rows.get(1127)
 return {'input_sha256':hs,'input_envelope':env,'actual_exo':d,'old_battery_id_history':{'absent':retired is None,'unrelated_section':retired['section'] if retired else None,'unrelated_parent':retired['parent'] if retired else None},'loose_actor_battery_count':0}

def schema_bytes(raw):
 require(sha(raw) in (SCHEMA_BEFORE,SCHEMA_AFTER),'unexpected live m_netpk schema');p=REPO/'pending-candidates/inventory-radiation-wave12/op22-gamedata-inventory-radiation-v137.patch';delta=p.read_bytes();require(sha(delta)==SCHEMA_PATCH,'paired schema patch hash changed')
 out=raw if sha(raw)==SCHEMA_AFTER else load('patch_replay_movement',REPO/'tools/verify_native_patch_chain.py').apply_delta(raw,delta)
 require(sha(out)==SCHEMA_AFTER,'v137 exact schema replay failed');return out

def edit_binder(raw):
 require(sha(raw)==ACTOR,'actor source hash changed');nl=b'\r\n' if b'\r\n' in raw else b'\n'
 # Tail of original per-scheduled-update call, after original hunger and timer logic.
 a=b'\t\tself:update10m(delta)\n\tend\n\tamk.oau_watchdog = 0\n\tamk.oau_reason=""\nend'.replace(b'\n',nl)
 b=b'\t\tself:update10m(delta)\n\tend\n\tamk.oau_watchdog = 0\n\tamk.oau_reason=""\n\top22_exo_movement_probe.tick(self.object)\nend'.replace(b'\n',nl)
 require(raw.count(a)==1,'binder tail exact anchor mismatch');return raw.replace(a,b,1)

def payload(dev,x,tag,dll):
 src=(dev/'gamedata/scripts').resolve(strict=True);require(src.is_relative_to(dev),'script source escaped DEV')
 require(not (src/MODULE).exists(),'test module exists in live scripts')
 raw=(src/'m_netpk.script').read_bytes();schema=schema_bytes(raw);binder=edit_binder((src/BINDER).read_bytes());script=(ROOT/MODULE).read_bytes()
 for key,val in {'TAG':tag,'APP':x['app'].name,'SCRIPTS':x['scripts'].name,'CONFIG':x['configs'].name}.items():
  tok=('@@'+key+'@@').encode('ascii');require(script.count(tok)==1,'probe token count');script=script.replace(tok,val.encode('ascii'),1)
 require(b'@@' not in script,'unresolved probe token');files={'m_netpk.script':schema,BINDER:binder,MODULE:script}
 for b in files.values():h.compile_only(b,dll)
 fsgame=h.cfg_bytes((dev/'fsgame.ltx').read_bytes(),x['app'].name,x['scripts'].name);rows=[];n=0
 for line in fsgame.splitlines(True):
  if line.startswith(b'$game_config$'):
   require(line.count(b'$game_data$')==1 and line.count(b'configs\\')==1,'config alias mismatch');line=line.replace(b'$game_data$',b'$fs_root$').replace(b'configs\\',x['configs'].name.encode()+b'\\');n+=1
  rows.append(line)
 require(n==1,'config alias count');fsgame=b''.join(rows)
 cfg=(dev/'gamedata/configs').resolve(strict=True);require(cfg.is_relative_to(dev),'config source escaped DEV');params=(cfg/'op22_params.ltx').read_bytes();rx=rb'(?m)^([ \t]*pause_on_load[ \t]*=[ \t]*)on([ \t]*\r?$)';require(len(re.findall(rx,params))==1,'native config live pause setting changed');changed=re.sub(rx,rb'\g<1>off\g<2>',params,count=1)
 return src,cfg,files,fsgame,params,changed,sha(raw)

def check_actual_pass(phase,line):
 f=dict(re.findall(r"([a-zA-Z_0-9]+)=([^\s]+)",line));b=lambda k:f.get(k)=='true';num=lambda k:float(f[k]);tol=0.000000152
 if phase=='INVENTORY_INFO':
  require('native inventory close returned real info false' in line and 'not proved' in line,'natural inventory info scope mismatch');return
 require(1<=int(f['pulses'])<=14 and num('distance')<=1.7,'unbounded native movement pulse proof')
 require(f['section']=='akkumulytor' and num('expected_moving_cost')>0 and num('expected_additive_sprint_floor')>num('expected_moving_cost'),'invalid original charge rates')
 if phase.startswith('ORDINARY_MASK_'):require(int(f['mask_set_count'])==int(f['mask_restore_count'])==int(f['pulses']),'public mask setup/restore counts mismatch')
 else:require(int(f['mask_set_count'])==int(f['mask_restore_count'])==0,'mask unexpectedly changed in native Exo phase')
 if phase=='CHARGED_WALK':require(b('real_move') and not b('real_sprint') and b('real_walk_cost_match') and abs(num('walk_matched_delta')-num('expected_moving_cost'))<=tol,'actual charged real walk cost evidence mismatch')
 elif phase=='CHARGED_SPRINT':require(b('real_move') and b('real_sprint') and b('real_sprint_additive_seen') and num('sprint_observed_delta')>=num('expected_additive_sprint_floor')-tol,'actual charged real sprint additive evidence mismatch')
 elif phase=='ORDINARY_MASK_JUMP':require(b('warning_seen') and not b('real_jump') and abs(num('delta'))<=0.000000202,'actual ordinary jump mask denial evidence mismatch')
 elif phase=='ORDINARY_MASK_SPRINT':require(b('warning_seen') and b('real_move') and not b('real_sprint') and num('max_pulse_delta')<=num('expected_moving_cost')+tol,'actual ordinary sprint mask denial evidence mismatch')
 elif phase.startswith('DEPLETED_'):
  require(num('native_raw_q8')==0 and num('charge_after')==0,'depleted actual native battery not zero')
  if phase=='DEPLETED_JUMP':require(b('warning_seen') and not b('real_jump'),'depleted native jump denial mismatch')
  if phase=='DEPLETED_SPRINT':require(b('warning_seen') and b('real_move') and not b('real_sprint'),'depleted native sprint denial mismatch')
  if phase=='DEPLETED_WALK':require(b('real_move') and not b('real_sprint') and num('power_delta')>0,'depleted real walk/power observation mismatch')
 return f

def verify(dev,x,tag,run_tag):
 app=x['app'];mp=app/'op22_exo_movement_manifest.json';m=json.loads(mp.read_text('ascii'));require(m['tag']==tag and m['save_name']==x['save'],'manifest alias mismatches');sourcep=source(dev);inp=app/'savedgames'/(x['save']+'.scop');require(hashfile(inp)==hashfile(sourcep)==SHA,'exact input changed');require(v.build_stage(REPO,dev,'bin_ixray_wave13')==m['build'],'native stage changed')
 require(hashfile(x['fs'])==m['fsgame_sha'] and h.tree_hash(x['scripts'])==m['clone_scripts_sha'] and h.tree_hash(x['configs'])==m['clone_config_sha'],'isolated test payload/config changed')
 for name,expected in m['files'].items():require(hashfile(x['scripts']/name)==expected,'payload changed '+name)
 require(h.tree_hash(dev/'gamedata/scripts')==m['live_scripts_sha'] and h.tree_hash(dev/'gamedata/configs')==m['live_configs_sha'],'live scripts/config changed during isolated test')
 p=app/f'op22_exo_move_{tag}.probe';lines=p.read_text('ascii').splitlines();terminal=[l for l in lines if l.startswith('MOVEMENT_TEST_DONE ')];require(len(terminal)==1 and not any(l.startswith('MOVEMENT_FIXTURE_ERROR ') for l in lines),'missing terminal actual proof or probe exception')
 require(sum(l.startswith('MOVEMENT_INPUT_PASS ') for l in lines)==1,'actual old equipped Exo v137 input not proven')
 require(sum(l.startswith('NATIVE_INVENTORY_INFO_SET ') for l in lines)<=1,'duplicate natural inventory info set evidence')
 results={};details={}
 for phase in PHASES:
  found=[l for l in lines if l.startswith(phase+'_PASS ') or l.startswith(phase+'_INCONCLUSIVE ')];require(len(found)<=1,'duplicate movement result '+phase)
  status=('PASS' if found[0].startswith(phase+'_PASS ') else 'INCONCLUSIVE') if found else 'NOT_RUN';results[phase]=status;details[phase]=found[0] if found else None
  require(f'{phase}={status}' in terminal[0],'terminal status inconsistent '+phase)
  if status=='PASS':check_actual_pass(phase,found[0])
 ispass=all(x=='PASS' for x in results.values());require(terminal[0].startswith('MOVEMENT_TEST_DONE '+('PASS' if ispass else 'PARTIAL')+' '),'incorrect claimed terminal result')
 if results['DEPLETED_JUMP']=='PASS' or results['DEPLETED_WALK']=='PASS' or results['DEPLETED_SPRINT']=='PASS':require(sum(l.startswith('DEPLETED_FIXTURE_SETUP ') for l in lines)==1,'depleted fixture setup not documented')
 if results['INVENTORY_INFO']=='PASS':require(sum(l.startswith('NATIVE_INVENTORY_INFO_SET ') for l in lines)==1,'natural ui_inventory info set not proved')
 require('ACTOR_CANT_MOVE_NATIVE_GATE_INDEPENDENT_NOT_PROVED' in terminal[0] and 'source_save_read_only=true' in terminal[0],'missing scope limit')
 runner=v.runtime_logs(REPO,run_tag or 'wave13-exomove-'+tag,x['save'],m['build']['engine_sha']);out={'status':'ACTUAL_SCOPED_NATIVE_MOVEMENT_PASS' if ispass else 'ACTUAL_NATIVE_MOVEMENT_PARTIAL','scope':'Real movement controls only; original natural inventory info lifecycle observed independently, modal prevents direct native CanMove freeze claim. Public movement mask/depletion setup fixture-only; no story mutation or output save. Exact charge per control not measured by scheduler.','results':results,'details':details,'terminal':terminal[0],'actual_probe_sha256':hashfile(p),'seed_input_sha256':SHA,'source_name':sourcep.name,'runner':runner,'actual_probe':lines,'additional_isolated_save_files':[q.name for q in (app/'savedgames').glob('*.scop') if q!=inp]}
 report=app/'movement_evidence.json';h.put_new(report,json.dumps(out,indent=2).encode('ascii'));print(json.dumps(out,indent=2))

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',type=Path,required=True);p.add_argument('--tag',required=True);p.add_argument('--lua-dll',type=Path,help='plan only can use exact previous Wave12 DLL for Lua syntax');p.add_argument('--run-tag');g=p.add_mutually_exclusive_group(required=True);g.add_argument('--plan',action='store_true');g.add_argument('--prepare',action='store_true');g.add_argument('--check',action='store_true');a=p.parse_args();dev=a.game_root.resolve(strict=True);require(dev.name.casefold().endswith(' dev') and re.fullmatch(r'[a-z0-9_]{1,14}',a.tag),'DEV and safe unique tag required');x=paths(dev,a.tag)
 if a.check:verify(dev,x,a.tag,a.run_tag);return
 require(not any(x[k].exists() for k in ('app','scripts','configs','fs')),'fresh aliases only');p=source(dev)
 bin_dir=dev/('bin_ixray_wave12' if a.plan else 'bin_ixray_wave13');dll=(a.lua_dll if a.plan and a.lua_dll else bin_dir/'lua51.dll').resolve(strict=True);lzo=bin_dir/'lzo2.dll';proof=input_proof(dev,p,lzo)
 src,cfg,files,fs,params,changed,schema=payload(dev,x,a.tag,dll)
 m={'tag':a.tag,'app':x['app'].name,'scripts':x['scripts'].name,'configs':x['configs'].name,'fs':x['fs'].name,'save_name':x['save'],'source_sha256':SHA,'source_path':str(p),'input_proof':proof,'schema_source_sha':schema,'files':{k:sha(b) for k,b in files.items()},'fsgame_sha':sha(fs),'pause_live_sha':sha(params),'pause_isolated_sha':sha(changed)}
 if a.plan:print(json.dumps(m,indent=2));print('PLAN only: exact sealed report84 v136 input raw Exo, paired v137 schema, actual Lua syntax and FS alias. No prepare or game launch.');return
 require(a.lua_dll is None,'alternate Lua DLL plan-only');h.no_engine();m['build']=v.build_stage(REPO,dev,'bin_ixray_wave13');h.require_plain_tree(src);h.require_plain_tree(cfg);m['live_scripts_sha']=h.tree_hash(src);m['live_configs_sha']=h.tree_hash(cfg)
 shutil.copytree(src,x['scripts']);shutil.copytree(cfg,x['configs']);require(h.tree_hash(x['scripts'])==m['live_scripts_sha'] and h.tree_hash(x['configs'])==m['live_configs_sha'],'base clone mismatch')
 for name,b in files.items():q=(x['scripts']/name).resolve();require(q.is_relative_to(x['scripts']),'payload path escape');q.write_bytes(b);require(q.read_bytes()==b,'payload write mismatch')
 (x['configs']/'op22_params.ltx').write_bytes(changed);require(h.tree_hash(x['scripts'],tuple(files))==h.tree_hash(src,tuple(files)) and h.tree_hash(x['configs'],('op22_params.ltx',))==h.tree_hash(cfg,('op22_params.ltx',)),'unrelated cloned bytes changed');m['clone_scripts_sha']=h.tree_hash(x['scripts']);m['clone_config_sha']=h.tree_hash(x['configs'])
 app=x['app'];app.mkdir();[(app/k).mkdir() for k in ('savedgames','logs','screenshots','settings')];template=p.parent.parent
 for name in ('user.ltx','ixr_options.ixr','ixr_options.ltx'):
  q=template/name
  if q.is_file():shutil.copy2(q,app/name)
 for q in (template/'settings').glob('*.ltx'):shutil.copy2(q,app/'settings'/q.name)
 shutil.copy2(p,app/'savedgames'/(x['save']+'.scop'));require(hashfile(app/'savedgames'/(x['save']+'.scop'))==hashfile(p)==SHA,'source/input copy changed');h.put_new(x['fs'],fs);require(h.tree_hash(src)==m['live_scripts_sha'] and h.tree_hash(cfg)==m['live_configs_sha'],'live source changed independently');h.put_new(app/'op22_exo_movement_manifest.json',json.dumps(m,indent=2).encode('ascii'));print(json.dumps(m,indent=2));print('PREPARED only unique isolated native Wave13 movement fixture. No engine launch.')
if __name__=='__main__':main()
