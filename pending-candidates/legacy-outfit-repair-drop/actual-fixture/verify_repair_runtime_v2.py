#!/usr/bin/env python3
"""Check completed isolated native outfit repair runtime; no game/input/live writes."""
from pathlib import Path
import argparse,importlib.util,json,re,math
ROOT=Path(__file__).resolve().parent
def load(n,p):
 s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--repo',type=Path,required=True);ap.add_argument('--game-root',type=Path,required=True);ap.add_argument('--tag',required=True);a=ap.parse_args()
 repo=a.repo.resolve(strict=True);dev=a.game_root.resolve(strict=True);h=load('helper',repo/'tests/timer_pending_isolated/timer_pending_runtime_fixture_v2.py');f=load('plan',ROOT/'repair_fixture_plan_v2.py')
 h.require(ROOT.is_relative_to(repo/'pending-candidates')and dev.name.lower().endswith(' dev')and re.fullmatch(r'repair[a-z0-9_]{1,18}',a.tag),'unsafe fixture identity')
 x=f.aliases(h,dev,a.tag);app=x['app'];mf=app/'op22_grid_manifest.json';m=f.readj(mf);rr=f.readj(app/'op22_grid_run.json')
 h.require(m['tag']==rr['tag']==a.tag and rr['bin']==m['bin'] and rr['reason']=='probe_pass_request'and rr['exit_code']==0,'actual native repair not clean PASS')
 h.require(rr['engine_sha'].lower()==m['engine_sha']and rr['game_sha'].lower()==m['game_sha']and h.hashfile(dev/m['bin']/'xrEngine.exe')==m['engine_sha']and h.hashfile(dev/m['bin']/'xrGame.dll')==m['game_sha']and h.hashfile(dev/m['bin']/'lua51.dll')==m['lua_sha'],'native stage identity changed')
 stage=m['build'];slot=load('stage',repo/'pending-candidates/legacy-shotgun-slot14/slot14_wave15_runtime_fixture.py')
 for k in ('bin','stage_report','verified_report','stage_sha','verified_sha','build_patch'):setattr(a,k,stage[k])
 h.require(slot.verify_stage(dev,a,previous=stage,full=True)==stage and f.native_and_lua_postimages(h,repo,dev)==m['stage_paired_postimages'],'exact root native stage evidence changed')
 source,proof=f.common(h,repo,dev);pair=f.paired(h,repo,dev,False,m['pair_mode']);config_bytes,config_proof=f.config_pair(h,repo,dev,m['pair_mode']);h.require(config_proof==m['exact_config_pair'],'explicit config pairing changed');payload=f.payloads(h,dev,pair,a.tag,x,dev/m['bin']/'lua51.dll')
 h.require(h.tree_hash(dev/'gamedata/scripts')==m['live_scripts_sha']and h.tree_hash(dev/'gamedata/configs')==m['config_live_tree_sha']and h.tree_hash(x['scripts'])==m['clone_scripts_sha']and h.tree_hash(x['config'])==m['config_clone_tree_sha']and h.hashfile(x['fs'])==m['config_sha'],'live/clone state differs')
 for k,b in payload.items():h.require((x['scripts']/k).read_bytes()==b and h.sha(b)==m['payloads'][k]['after'],'clone payload changed '+k)
 for rel,z in config_proof.items():h.require(h.hashfile(dev/'gamedata/configs'/rel)==z['live_before'] and h.hashfile(x['config']/rel)==z['clone_after'],'actual paired config changed '+rel)
 seedcopy=app/'savedgames'/(m['seed_name']+'.scop');h.require(h.hashfile(source)==h.hashfile(seedcopy)==f.HEALED_SHA and set(z.name for z in (app/'savedgames').iterdir())=={seedcopy.name},'unexpected new/changed save')
 probe=app/('op22_outfit_repair_'+a.tag+'.probe');report=probe.read_text(encoding='ascii');lines=report.splitlines();h.require('INCONCLUSIVE'not in report and lines[-1].startswith('OUTFIT_REPAIR_ACTUAL_PASS')and report.count('OUTFIT_REPAIR_ACTUAL_PASS')==1,'actual test inconclusive')
 ids={k:(int(i),s)for k,i,s in re.findall(r'^DISPOSABLE key=(\w+) id=(\d+) section=(\w+)$',report,re.M)}
 h.require(set(ids)=={'kit','denial','success'}and len({i for i,_ in ids.values()})==3 and [ids[k][1]for k in ('kit','denial','success')]==['repair_item_outfit','novice_outfit','bandit_outfit'],'actual original disposable samples mismatch')
 setup=re.search(r'^DISPOSABLE_SETUP_PASS denial_client=([0-9.]+) denial_cse=([0-9.]+) success_client=([0-9.]+) success_cse=([0-9.]+) original_threshold=([0-9.]+) original_gain=([0-9.]+) difficulty=(\d+)$',report,re.M)
 h.require(setup is not None,'actual native client/CSE setup missing');dn,dc,su,sc,threshold,gain=map(float,setup.groups()[:6]);difficulty=int(setup[7]);h.require(0<=difficulty<=3 and abs(dn-.5)<.001 and abs(su-.85)<.001 and abs(dc-dn)<1/255+.0002 and abs(sc-su)<1/255+.0002 and abs(threshold-(.75*(3-difficulty)+.8*difficulty)/3)<.00001 and abs(gain-(.1*(3-difficulty)+.05*difficulty)/3)<.00001,'actual original difficulty/condition setup mismatch')
 gate_rows=re.findall(r'^VISUAL_GATE phase=(denial|success) screenshot_sha=([a-f0-9]{64}) source=([0-9.]+),([0-9.]+) target=([0-9.]+),([0-9.]+)$',report,re.M);h.require([z[0]for z in gate_rows]==['denial','success'],'actual visual gates missing')
 identities=re.findall(r'^ACTUAL_NATIVE_IDENTIFY phase=(denial|success) key=(kit|denial|success) id=(\d+) section=(\w+) mode=1$',report,re.M)
 h.require([(z[0],z[1])for z in identities]==[('denial','kit'),('denial','denial'),('success','kit'),('success','success')]and all((int(z[2]),z[3])==ids[z[1]]for z in identities),'actual native right-click ID identification mismatch')
 holds=re.findall(r'^ACTUAL_PHYSICAL_HELD_(SOURCE|TARGET) phase=(denial|success) frame=(\d+) time_ms=(\d+) x=([0-9.]+) y=([0-9.]+)$',report,re.M)
 h.require([(z[0],z[1])for z in holds]==[('SOURCE','denial'),('TARGET','denial'),('SOURCE','success'),('TARGET','success')],'genuine physical held state missing')
 for gate,src,dst in zip(gate_rows,holds[::2],holds[1::2]):
  h.require(src[1]==dst[1]==gate[0]and int(dst[2])>int(src[2])and int(dst[3])-int(src[3])>=250 and abs(float(src[4])-float(gate[2]))<=8 and abs(float(src[5])-float(gate[3]))<=8 and abs(float(dst[4])-float(gate[4]))<=8 and abs(float(dst[5])-float(gate[5]))<=8,'actual held native coordinate or duration mismatch')
 entries=re.findall(r'^ACTUAL_NATIVE_REPAIR_ENTRY phase=(denial|success) kit=(\d+) outfit=(\d+) condition=([0-9.]+) held_state_released=true ui_inventory=(true|false)$',report,re.M)
 exits=re.findall(r'^ACTUAL_NATIVE_REPAIR_EXIT phase=(denial|success) kit=(\d+) outfit=(\d+) condition=([0-9.]+)$',report,re.M)
 h.require([z[0]for z in entries]==[z[0]for z in exits]==['denial','success']and all(int(z[1])==ids['kit'][0]and int(z[2])==ids[z[0]][0]for z in entries+exits),'actual native drop callback identity/ordinal mismatch')
 h.require(abs(float(entries[0][3])-dn)<.001 and abs(float(exits[0][3])-dn)<.001 and abs(float(entries[1][3])-su)<.001 and abs(float(exits[1][3])-(su+gain))<.001,'actual original repair condition difference not proven')
 deny=re.search(r'^DENIAL_PASS kit_id=(\d+) target_id=(\d+) condition=([0-9.]+) cse=([0-9.]+) original_threshold=([0-9.]+) kit_retained=true$',report,re.M)
 success=re.search(r'^SUCCESS_PASS kit_id=(\d+) target_id=(\d+) condition=([0-9.]+) cse=([0-9.]+) gain=([0-9.]+) exact_kit_client_and_cse_absent=true$',report,re.M)
 h.require(deny and success and int(deny[1])==int(success[1])==ids['kit'][0]and int(deny[2])==ids['denial'][0]and int(success[2])==ids['success'][0]and abs(float(deny[3])-dn)<.001 and abs(float(deny[4])-dn)<1/255+.0002 and abs(float(success[3])-(su+gain))<.001 and abs(float(success[4])-float(success[3]))<1/255+.0002 and abs(float(success[5])-gain)<.001,'actual scoped denial/success native ownership mismatch')
 pos=-1
 for name in ['SEED_POSTQUEST_CONFIRMED','DISPOSABLE_SETUP_PASS','NATIVE_INVENTORY_KEY_OPEN','WAIT_VISUAL_GATE phase=denial','VISUAL_GATE phase=denial','ACTUAL_NATIVE_IDENTIFY phase=denial key=kit','ACTUAL_NATIVE_IDENTIFY phase=denial key=denial','DRAG_READY phase=denial','ACTUAL_PHYSICAL_HELD_SOURCE phase=denial','ACTUAL_PHYSICAL_HELD_TARGET phase=denial','ACTUAL_NATIVE_REPAIR_ENTRY phase=denial','ACTUAL_NATIVE_REPAIR_EXIT phase=denial','DENIAL_PASS','WAIT_VISUAL_GATE phase=success','VISUAL_GATE phase=success','ACTUAL_NATIVE_IDENTIFY phase=success key=kit','ACTUAL_NATIVE_IDENTIFY phase=success key=success','DRAG_READY phase=success','ACTUAL_PHYSICAL_HELD_SOURCE phase=success','ACTUAL_PHYSICAL_HELD_TARGET phase=success','ACTUAL_NATIVE_REPAIR_ENTRY phase=success','ACTUAL_NATIVE_REPAIR_EXIT phase=success','SUCCESS_PASS','FINAL_ACTOR','OUTFIT_REPAIR_ACTUAL_PASS']:
  pos=next(i for i in range(pos+1,len(lines))if lines[i].startswith(name))
 final=re.search(r'^FINAL_ACTOR hp=([0-9.]+) position_delta=([0-9.eE+-]+) no_movement_input no_health_setter$',report,re.M);h.require(final and float(final[1])>.25 and float(final[2])<.05,'actual final actor safety/position missing')
 logs=list((app/'logs').glob('*.log'));h.require(len(logs)==1,'native log ambiguous');log=logs[0];data=log.read_text(encoding='cp1251',errors='replace')
 h.require('* Creating new game'not in data and '* Game '+m['seed_name']+' is successfully loaded'in data,'not immutable actual IX postquest load')
 for pattern in [r'^FATAL ERROR\s*$',r'\[LUA\] Error:',r'!!!DLTX ERROR',r'Cannot register class',r'OP22 missing callback:']:h.require(not re.search(pattern,data,re.M),'actual engine error: '+pattern)
 cap=load('capture',repo/'pending-candidates/wave9-native-hud/collect-native-hud-captures.py');rows=[(n,int(t),int(frame),u)for n,t,frame,u in re.findall(r'CAPTURE_REQUEST phase=(\w+) epoch=(\d+) frame=(\d+) tag=(\w+)',report)]
 expected=['DENIAL_BEFORE','DENIAL_DRAG_READY','SUCCESS_BEFORE','SUCCESS_DRAG_READY','SUCCESS_HUD_AFTER'if entries[-1][4]=='true'else'SUCCESS_INVENTORY_AFTER']
 shots=sorted((z for z in (app/'screenshots').iterdir()if z.is_file()and z.suffix.lower()=='.png'),key=lambda z:(z.stat().st_ctime_ns,z.name))
 h.require([n for n,*_ in rows]==expected and all(u==a.tag for *_,u in rows)and all(x[1]<=y[1]and x[2]<y[2]for x,y in zip(rows,rows[1:]))and len(shots)==5 and all(x.stat().st_ctime_ns<y.stat().st_ctime_ns and x.stat().st_mtime_ns<=y.stat().st_mtime_ns for x,y in zip(shots,shots[1:]))and all(z.stem.endswith('_'+str(i))for i,z in enumerate(shots,1)),'actual native screenshot evidence/order mismatch')
 renders=[]
 for (phase,t,frame,u),shot in zip(rows,shots):
  b=shot.read_bytes();s=shot.stat();dim=cap.image_dimensions(b,'.png');h.require(dim==(1920,1200)and t-1<=s.st_ctime_ns/1e9<=t+11,'actual native screenshot timing/resolution mismatch')
  renders.append({'phase':phase,'file':shot.name,'sha256':h.sha(b),'dimensions':dim,'bytes':len(b),'frame':frame,'request_epoch':t,'creation_ns':s.st_ctime_ns})
 h.require(gate_rows[0][1]==renders[0]['sha256']and gate_rows[1][1]==renders[2]['sha256'],'actual reviewed gate screenshot hash mismatch')
 out={'result':'ACTUAL_NATIVE_OUTFIT_REPAIR_PHYSICAL_DRAG_PASS_VISUAL_INSPECTION_REQUIRED','immutable_seed_sha':f.HEALED_SHA,'paired_native_repair_patch_sha':f.NATIVE_PATCH,'paired_repair_lua_sha':m['paired_repair_lua_sha'],'engine_sha':m['engine_sha'],'game_sha':m['game_sha'],'actual_ids':ids,'actual_setup':{'denial':dn,'success':su,'difficulty':difficulty,'threshold':threshold,'expected_gain':gain},'native_identity_gates':identities,'actual_held_samples':holds,'native_drop_entries':entries,'native_drop_exits':exits,'actual_denial_kit_retained':True,'actual_success_kit_client_cse_absent':True,'actual_success_condition':float(success[3]),'actual_other_outfit_unchanged':True,'actual_original_auto_close':entries[-1][4]=='true','actual_final_actor_health':float(final[1]),'actual_position_delta':float(final[2]),'screenshots':renders,'probe_sha':h.hashfile(probe),'log_sha':h.hashfile(log),'manifest_sha':h.hashfile(mf),'run_sha':h.hashfile(app/'op22_grid_run.json'),'scope':'Real native legacy physical held mouse drag→release and exact native callback pair for original nonweapon outfit denied/successful repairs. Actual client/CSE kit ownership and target conditions. No production save, fake drag, direct original callback invocation, health setter, campaign or unrelated repair claims.'}
 dest=app/'op22_grid_evidence.json';h.require(not dest.exists(),'existing evidence');dest.write_text(json.dumps(out,indent=2),encoding='utf-8');print(json.dumps(out,indent=2));print('ACTUAL CHECK PASS; inspect actual native PNGs before sealing scoped report.')
if __name__=='__main__':main()

