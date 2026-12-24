#!/usr/bin/env python3
"""Seal money01 actual scoped payout proof despite authored automatic inventory close; never launch or edit live."""
from pathlib import Path
import argparse,importlib.util,json,re,hashlib
ROOT=Path(__file__).resolve().parent
def load(name,path):
 s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--repo',type=Path,required=True);ap.add_argument('--game-root',type=Path,required=True);ap.add_argument('--seal',action='store_true');a=ap.parse_args();repo=a.repo.resolve(strict=True);dev=a.game_root.resolve(strict=True)
 assert ROOT.is_relative_to(repo/'pending-candidates') and dev.name.lower().endswith(' dev')
 f=load('moneyfixture',ROOT/'money_context_fixture.py');h=load('helper',repo/'tests/timer_pending_isolated/timer_pending_runtime_fixture_v2.py');tag='money01';app=dev/'_appdata_ixray_grid_money01'
 # Read-only verification may run while root owns another isolated game slot.
 mf=app/'op22_grid_manifest.json';m=json.loads(mf.read_text(encoding='utf-8'));runfile=app/'op22_grid_run.json';run=json.loads(runfile.read_text(encoding='utf-8-sig'))
 assert m['tag']==run['tag']==tag and m['bin']==run['bin']==f.BIN and run['pid']==21756 and run['reason']=='probe_inconclusive' and run['exit_code']==0
 assert run['engine_sha'].lower()==m['engine_sha']==f.BIN_SHA['xrEngine.exe'] and run['game_sha'].lower()==m['game_sha']==f.BIN_SHA['xrGame.dll']
 src=dev/'gamedata/scripts';conf=dev/'gamedata/configs';clone=dev/m['scripts'];config_clone=dev/m['config_clone_alias']
 assert h.hashfile(dev/m['fsgame'])==m['config_sha'] and h.tree_hash(src)==m['live_scripts_sha'] and h.tree_hash(conf)==m['config_live_tree_sha'] and h.tree_hash(clone)==m['clone_scripts_sha'] and h.tree_hash(config_clone)==m['config_clone_tree_sha']
 for k,v in f.BIN_SHA.items():assert h.hashfile(dev/f.BIN/k)==v
 for k,v in f.EXACT_SCRIPT.items():assert h.hashfile(src/k)==v
 for k,v in f.EXACT_CONFIG.items():assert h.hashfile(conf/k)==v
 payload,meta=f.payloads(h,repo,src,tag,m['appdata'],m['scripts'],m['config_clone_alias'],dev/f.BIN/'lua51.dll')
 assert meta['after_sha256']==m['production_candidate_sha']
 for k,b in payload.items():assert (clone/k).read_bytes()==b and h.sha(b)==m['payloads'][k]['after']
 assert h.hashfile(conf/'op22_params.ltx')==m['config_param_before_sha'] and h.hashfile(config_clone/'op22_params.ltx')==m['config_param_after_sha']
 seed=repo/f.HEALED_DIR/'healthy_firstquest.scop';seedcopy=app/'savedgames'/(m['seed_name']+'.scop')
 assert h.hashfile(seed)==h.hashfile(seedcopy)==f.HEALED_SHA and seedcopy.stat().st_size==f.HEALED_SIZE and set(x.name for x in (app/'savedgames').iterdir())=={seedcopy.name}
 assert h.hashfile(repo/f.HEALED_DIR/'checkpoint_proof.json')==f.PROOF_SHA and h.hashfile(repo/f.REPORT)==f.REPORT_SHA
 probe=app/'op22_money_context_money01.probe';report=probe.read_text(encoding='ascii');lines=report.splitlines()
 expected_terminal='INCONCLUSIVE MONEY_CONTEXT [string "op22_money_context_probe"]:65: capture not actual inventory top'
 assert lines[-1]==expected_terminal and report.count('INCONCLUSIVE')==1 and 'MONEY_CONTEXT_ACTUAL_PASS' not in report
 pos=-1
 for marker in ['ACTOR_SAMPLE label=healed_seed','SEED_POSTQUEST_CONFIRMED','BASELINE','NATIVE_INVENTORY_KEY_OPEN','ACTUAL_NATIVE_INVENTORY_RECEIVER','SINGLE_PASS','CANCEL_PASS','ALL_PASS',expected_terminal]:
  pos=next(i for i in range(pos+1,len(lines)) if lines[i].startswith(marker))
 spawn=re.findall(r'^DISPOSABLE_PACK id=(\d+) section=(\w+)$',report,re.M)
 assert [s for _,s in spawn]==['money_loot']*3+['money_usa'] and len(set(i for i,_ in spawn))==4
 loot=set(i for i,s in spawn if s=='money_loot');other=spawn[-1][0]
 base=re.search(r'^BASELINE wallet=(\d+) loot_count=3 other_id=(\d+)$',report,re.M);single=re.search(r'^SINGLE_PASS wallet=(\d+) delta=(\d+) gone=(\d+) remain=([0-9,]+) other_id=(\d+)$',report,re.M);cancel=re.search(r'^CANCEL_PASS wallet=(\d+) loot_count=2 other_id=(\d+)$',report,re.M);allp=re.search(r'^ALL_PASS wallet=(\d+) delta=(\d+) all_gone=([0-9,]+) other_id=(\d+)$',report,re.M)
 assert base and single and cancel and allp and 100<=int(single[2])<=400 and 200<=int(allp[2])<=800 and int(single[1])-int(base[1])==int(single[2]) and int(allp[1])-int(cancel[1])==int(allp[2]) and single[1]==cancel[1] and single[3]in loot and set(single[4].split(','))==loot-{single[3]} and set(allp[3].split(','))==loot and (base[2],single[5],cancel[2],allp[4])==(other,)*4
 clicks=re.findall(r'^ACTUAL_NATIVE_CLICK id=(\d+) section=money_loot mode=1 tag=(\d+) action=(single|all)$',report,re.M);focus=re.findall(r'^NATIVE_ROW_FOCUS action=(single|all) tag=(\d+) frame=(\d+)$',report,re.M)
 fills=re.findall(r'^ACTUAL_NATIVE_FILL id=(\d+) section=money_loot mode=1 tags=([0-9,]+) single=(\d+) all=(\d+) drop_count=(\d+) eat_count=0 intention=(single|cancel|all)$',report,re.M)
 assert len(clicks)==2 and len(focus)==2 and len(fills)==3 and [x[5]for x in fills]==['single','cancel','all'] and [x[2]for x in clicks]==['single','all']and clicks[0][0]==single[3] and clicks[1][0]in loot-{single[3]} and [(a,t)for _,t,a in clicks]==[(a,t)for a,t,_ in focus] and all(x[1].split(',')[:2]==[x[2],x[3]] and x[2]!=x[3] and int(x[4])>=1 for x in fills)and len({t for x in fills for t in (x[2],x[3])})==6 and clicks[0][:2]==(fills[0][0],fills[0][2])and clicks[1][:2]==(fills[2][0],fills[2][3])
 inputs=re.findall(r'^NATIVE_INPUT label=(\w+) dik=(\d+) x=([0-9.]+) y=([0-9.]+) frame=(\d+)$',report,re.M)
 assert [x[0]for x in inputs]==['right_single','single','right_cancel','cancel_all','right_all','all']and [int(x[1])for x in inputs]==[613,612,613,612,613,612]and all(int(x[4])<int(y[4])for x,y in zip(inputs,inputs[1:]))
 samples=re.findall(r'^ACTOR_SAMPLE label=(\w+) hp=([0-9.]+) radiation=([-0-9.]+) bleeding=([-0-9.]+) wallet=(\d+)$',report,re.M)
 assert len(samples)==1 and samples[0][0]=='healed_seed'and float(samples[0][1])>=.35 and samples[0][4]==base[1]
 keys=re.findall(r'^NATIVE_INVENTORY_KEY_(OPEN|CLOSE) dik=(\d+)$',report,re.M);assert keys==[('OPEN','12')]
 logs=list((app/'logs').glob('*.log'));assert len(logs)==1;log=logs[0];data=log.read_text(encoding='cp1251',errors='replace')
 assert '* Creating new game'not in data and '* Game '+m['seed_name']+' is successfully loaded'in data and '- Disconnect'in data and 'Destroying Direct3D...'in data
 for pattern in [r'^FATAL ERROR\s*$',r'\[LUA\] Error:',r'!!!DLTX ERROR',r'Cannot register class',r'OP22 missing callback:']:
  assert not re.search(pattern,data,re.M),pattern
 cap=load('capture',repo/'pending-candidates/wave9-native-hud/collect-native-hud-captures.py')
 rows=[(n,int(t),int(frame),u)for n,t,frame,u in re.findall(r'CAPTURE_REQUEST phase=(\w+) epoch=(\d+) frame=(\d+) tag=(\w+)',report)]
 shots=sorted((p for p in (app/'screenshots').iterdir()if p.is_file()and p.name.startswith('ss_')and p.suffix.lower()=='.png'),key=lambda p:(p.stat().st_ctime_ns,p.name))
 assert [n for n,*_ in rows]==['INVENTORY_BEFORE','SINGLE_CONTEXT','ALL_CONTEXT']and all(u==tag for *_,u in rows)and all(x[1]<=y[1]and x[2]<y[2]for x,y in zip(rows,rows[1:]))and len(shots)==3 and all(x.stat().st_ctime_ns<y.stat().st_ctime_ns and x.stat().st_mtime_ns<=y.stat().st_mtime_ns for x,y in zip(shots,shots[1:]))and all(p.stem.endswith('_'+str(i))for i,p in enumerate(shots,1))
 entries=[]
 for (phase,t,frame,u),shot in zip(rows,shots):
  b=shot.read_bytes();s=shot.stat();dims=cap.image_dimensions(b,shot.suffix.lower());assert t-1<=s.st_ctime_ns/1e9<=t+11 and dims==(1920,1200)
  entries.append({'phase':phase,'file':shot.name,'sha256':h.sha(b),'bytes':len(b),'dimensions':dims,'request_epoch':t,'native_frame':frame,'creation_ns':s.st_ctime_ns})
 archive_file=ROOT/'ORIGINAL_MONEY_SOUND_CLOSE.json';arc=json.loads(archive_file.read_text(encoding='utf-8-sig'))
 snd=arc['scripts/zvuki.script'];cb=arc['scripts/callbacks/callback_ui.script']
 assert snd['whole_file_byte_exact']and snd['active_dev_function_exact']and snd['money_sound_mapping_exact'] and h.hashfile(src/'zvuki.script')==snd['active_dev_sha256']==snd['sha256']
 assert h.hashfile(src/'callbacks/callback_ui.script')==cb['active_dev_sha256'] and cb['original_all_sound_calls']==cb['dev_all_sound_calls']==2 and cb['original_single_sound_calls']==cb['dev_single_sound_calls']==0
 original=(src/'zvuki.script').read_bytes();assert b'if has_info("ui_inventory") then' in original and b'level.start_stop_menu(level.main_input_receiver(), true)'in original
 out={'result':'ACTUAL_NATIVE_MONEY_CONTEXT_SINGLE_CANCEL_ALL_PAYOUT_PASS_ORIGINAL_AUTO_CLOSE_SCOPED','scope':'Actual native physical legacy money pack single, cancel, all payout and exact client/CSE release of correct same-section IDs, unrelated foreign currency preserved, visual context rows verified. Original all lets authored zvuki automatically close inventory: original fixture expected menu still open and aborted before final screenshot/HUD/position/health check. No full terminal PASS or final HUD screenshot claim, no new save, no wallet or health setter, no campaign payout persistence claim.','actual_run':{'tag':tag,'pid':run['pid'],'reason':run['reason'],'elapsed_seconds':run['elapsed_seconds'],'exit_code':run['exit_code'],'command':run['command'],'log_relative':m['appdata']+'/logs/'+log.name,'probe_relative':m['appdata']+'/'+probe.name},'actual_immutable_seed_sha256':f.HEALED_SHA,'seed_copy_sha256':h.hashfile(seedcopy),'seed_proof_sha256':f.PROOF_SHA,'bin_sha256':f.BIN_SHA,'production_candidate_actor_menu_sha256':m['production_candidate_sha'],'exact_live_scripts_sha256':m['live_scripts_sha'],'exact_live_configs_sha256':m['config_live_tree_sha'],'exact_clone_scripts_sha256':m['clone_scripts_sha'],'exact_clone_configs_sha256':m['config_clone_tree_sha'],'actual_fixture_payloads':m['payloads'],'base_wallet':int(base[1]),'after_single_wallet':int(single[1]),'cancel_wallet':int(cancel[1]),'after_all_wallet':int(allp[1]),'single_delta':int(single[2]),'all_delta':int(allp[2]),'actual_disposable_loot_ids':sorted(map(int,loot)),'actual_single_released_id':int(single[3]),'actual_after_single_remaining_ids':list(map(int,single[4].split(','))),'actual_all_released_ids':list(map(int,allp[3].split(','))),'actual_other_currency_untouched_id':int(other),'actual_native_input':[list(x)for x in inputs],'actual_native_context_fills':[{'intention':x[5],'id':int(x[0]),'native_tags':x[1],'single':int(x[2]),'all':int(x[3]),'drop_count':int(x[4]),'eat_count':0}for x in fills],'actual_original_native_clicks':[list(x)for x in clicks],'actual_initial_health':float(samples[0][1]),'actual_terminal':expected_terminal,'original_closure':{'classification':'Original expected inventory close on unpack-all sound, not demonstrated native menu failure. Original archive byte-exact zvuki.script and actual callback original two use_snd calls all vs zero single. The top receiver was not the prior live inventory after all; exact actual HUD receiver/position was not logged because original fixture stopped.','source_locations':['gamedata/scripts/zvuki.script:61 (money_loot sound mapping)','gamedata/scripts/zvuki.script:77-104 (sound routine, lines100-102 inventory auto-close)','gamedata/scripts/callbacks/callback_ui.script:65-87 (unpack-all original two use_snd calls)'],'archive_record_proof_sha256':h.hashfile(archive_file),'archive_records':arc},'screenshots':entries,'visual_inspection':'Actual 1920x1200 native PNG contact sheet manually inspected: BEFORE ruble stack x3 plus US pack and wallet40 RU; SINGLE_CONTEXT shows Cyrillic original single/all entries plus three native Drop rows, no stock Use, 40 RU; ALL_CONTEXT shows same actual two money entries plus native drop rows, x2 ruble stack and retained foreign currency, 173 RU. No after-all screenshot because original inventory auto-close triggered terminal test assertion.','proof_lines':lines,'artifacts':{'probe_sha256':h.hashfile(probe),'log_sha256':h.hashfile(log),'manifest_sha256':h.hashfile(mf),'run_sha256':h.hashfile(runfile),'original_closure_sha256':h.hashfile(archive_file),'fixture_verifier_sha256':h.hashfile(Path(__file__))}}
 if a.seal:
  dest=repo/'docs/RUNTIME_TEST_105_WAVE15_MONEY_CONTEXT_SINGLE_CANCEL_ALL_ORIGINAL_AUTOCLOSE.json'
  assert not dest.exists();dest.write_text(json.dumps(out,indent=2,ensure_ascii=True)+'\n',encoding='utf-8')
  print('SEALED '+dest.relative_to(repo).as_posix()+' '+h.hashfile(dest))
 print('PASS scoped actual native money payout/cancel/render; original authored closure, not full final HUD proof.')
if __name__=='__main__':main()


