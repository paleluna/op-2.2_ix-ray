#!/usr/bin/env python3
"""Read-only scoped fresh V4 msg01 cold-observe constructor evidence for F33-08/15 only.
Does not read or synthesize message text, does not call game, and does not prove message pixels.
"""
from pathlib import Path
import argparse,hashlib,json,re,math
R=Path(__file__).resolve().parents[2];D=Path('C:/project/\u041e\u041f-2.2. dev')
M=R/'pending-candidates/wave29-full-roster-qualification-plan/FULL33_NATIVE_SEQUENTIAL_CASES_PENDING.json'
OBS=R/'pending-candidates/wave29-full33-v4-cold-messages-testonly-observer-v4msg01/manifest.sealed.json'
def H(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def need(x,msg):
 if not x:raise ValueError(msg)
def get(p,h):
 need(p.is_file() and re.fullmatch('[a-f0-9]{64}',h) and H(p)==h,'foreign receipt '+str(p));return json.loads(p.read_bytes())
mat=get(M,'584d37306661eb08cb11cad660030f86093e0f861a086fb1b163e5f83f170709')
observer_hash='6aeb42346d77a933d6afff06c0da88bc40f1304a170d805d881ae5b4e6dde796'
obs=get(OBS,observer_hash)
need(obs['base_v4_source_manifest_sha256']=='bcb3abd5ed010933646d3ef9ad2e67fca9ac490bc157d61180f74294003b107a' and obs['actual_pure_v4_base_bin_stage_sha256']=='96b5199f49d9786062419811c3ac9855d3386ecd6cd5e625cf76b42222021fc5','wrong V4 source ancestry')
overlay=get(R/'pending-candidates/wave29-full33-original-navigation-order-v4-source/config.overlay.sealed.json','964fcc5140deb48e366f39515f2157b3c4228b9d79e2be9c2aff5f5e4615dcc5')
base_system_hash=overlay['new_v4_system_sha256']
S=R/'pending-candidates/wave29-full33-v4-msg01-cold-only-fixture-plan';idx=get(S/'MSG01_COLD_ONLY_SOURCE_PLANS_INDEX.json','9364aa741a4a21707b0b6a0d72beda626dd5862ca6e8dd18a0f1beffa133940f')
def tree(p):
 return {x.relative_to(p).as_posix():H(x) for x in p.rglob('*') if x.is_file()}
def canon(d):return hashlib.sha256(json.dumps(dict(sorted(d.items())),ensure_ascii=False,separators=(',',':')).encode('utf-8')).hexdigest()
def cfg_values(b):
 found={};keys={'g_current_hud','g_current_inventory','hud_art_panel_visible','g_artefacts_on_hud','hud_qs_panel_visible','hud_qsp_empty_slot_visible','hud_qspanel_anim_time'}
 for l in b.splitlines():
  z=l.split()
  if len(z)==2:
   k=z[0].decode('ascii','ignore')
   if k in keys:need(k not in found,'duplicate cfg key');found[k]=z[1].decode('ascii','strict')
 return found
def test_system(b):
 lines=b.splitlines(keepends=True);gate=[x for x in lines if re.match(rb'^\s*legacy_ui_profile_messages_probe\s*=',x,re.I)]
 need(len(gate)==1 and re.fullmatch(rb'\s*legacy_ui_profile_messages_probe\s*=\s*true\s*(?:;[^\r\n]*)?\r?\n?',gate[0],re.I),'isolated V4 message opt-in absent, ambiguous or false')
 need(hashlib.sha256(b.replace(gate[0],b'',1)).hexdigest()==base_system_hash,'fixture system differs beyond exact observer flag')
 return True
def rect(s):
 a=[float(x) for x in s.split(',')];need(len(a)==4 and all(math.isfinite(x) for x in a),'invalid native rectangle');return a
def equal(a,b):return all(abs(x-y)<.01 for x,y in zip(a,b))
def expected(case,mode):
 k=next(x for x in mat['cases'] if x['case_id']==f'F33-{case:02d}')
 need(mode=='cold_observe','fresh msg01 actual cold-only scope')
 m=k['messages_window'];need(m is not None,'not a message case')
 return k['hud'],m['cold_expected_relative_path'],m['native_absolute_rect'],m['actual_xml_sha256']
def parse(rows,case,mode):
 marker=re.compile(r'^~ OP22_FULL33_MESSAGES_NATIVE_COLD_INIT seq=(\d+) frame=(\d+) hud=(\S+) xml=(\S+) parent=(\d+) shown=(\d+) pad=(\d+) local=(\S+) absolute=(\S+)$')
 found=[x for x in rows if 'OP22_FULL33_MESSAGES_NATIVE_COLD_INIT' in x];need(len(found)==1,'expected single actual CUI constructor marker, no hot recreation; got '+str(len(found)))
 m=marker.fullmatch(found[0]);need(m is not None,'invalid actual native constructor marker shape')
 seq,frame,hud,xml_raw,parent,shown,pad,local,absolute=m.groups();xml=xml_raw.replace('\\','/');h,p,exp,x=expected(case,mode)
 need(seq=='1' and int(frame)>=0 and hud==h and xml==p,'actual resolved native messages profile/path mismatch')
 need((parent,shown,pad)==('1','1','1') and equal(rect(local),exp) and equal(rect(absolute),exp),'actual attached/message scroll geometry mismatch')
 return dict(status='PASS_ACTUAL_NATIVE_MESSAGE_WINDOW_CONSTRUCTOR_EXACT_PATH_AND_RECT',case=f'F33-{case:02d}',mode=mode,frame=int(frame),hud=h,xml=xml,xml_raw=xml_raw,path_separator_only_normalization=True,local=rect(local),absolute=rect(absolute),actual_parent=True,actual_shown=True,actual_scroll_pad=True,expected_xml_source_sha256=x,native_visible_message_pixels_verified=False,scope='Original normal SP constructor after InitScrollView. Fresh isolated cold selected target path/rect; exactly one real constructor marker. No warm actual observer claim. No message injection, no hot recreation or actual text/pixel proof.')
def selftest(case):
 for mode in ('cold_observe',):
  h,p,r,x=expected(case,mode);s=','.join(str(v) for v in r)
  good=f'~ OP22_FULL33_MESSAGES_NATIVE_COLD_INIT seq=1 frame=120 hud={h} xml={p} parent=1 shown=1 pad=1 local={s} absolute={s}'
  parse([good],case,mode)
  raw_windows=p.replace('/','\\');w=parse([good.replace(p,raw_windows)],case,mode);need(w['xml']==p and w['xml_raw']==raw_windows,'actual Windows separator equivalence')
  for wrong in (p.upper(),p.replace('/','//',1),p.replace('/','/../',1)):
   try:parse([good.replace(p,wrong)],case,mode)
   except ValueError:pass
   else:raise ValueError('case/repeated separator/traversal path accepted')
  for bad in ([good,good],[good.replace('parent=1','parent=0')],[good.replace(p,'ui/foreign.xml')],[good.replace('absolute='+s,'absolute=0,0,1,1')]):
   try:parse(bad,case,mode)
   except ValueError:pass
   else:raise ValueError('invalid model accepted')
 base=(R/overlay['new_system_payload']).read_bytes();need(hashlib.sha256(base).hexdigest()==base_system_hash,'wrong V4 model base');line=b'legacy_ui_profile_messages_probe = true ; Test-only observer.\r\n';test_system(base+line)
 for bad in (base,base+line+line,base+line.replace(b'true',b'false'),base+line+b'foreign=1\r\n'):
  try:test_system(bad)
  except ValueError:pass
  else:raise ValueError('bad system gate model accepted')
 return dict(status='PASS_PARSER_MODEL_ONLY_NOT_RUNTIME',case=case,checks=14)
def main():
 a=argparse.ArgumentParser();a.add_argument('--case',required=True,type=int,choices=(8,15));a.add_argument('--mode',choices=('cold_observe',));a.add_argument('--selftest',action='store_true');a.add_argument('--native-log',type=Path);a.add_argument('--native-log-sha');a.add_argument('--actual-observer-stage',type=Path);a.add_argument('--actual-observer-stage-sha');a.add_argument('--actual-official-receipt',type=Path);a.add_argument('--actual-official-receipt-sha');a.add_argument('--actual-run-status',type=Path);a.add_argument('--actual-run-status-sha');a.add_argument('--actual-launch',type=Path);a.add_argument('--actual-launch-sha');a.add_argument('--actual-cfg-bound-fixture',type=Path);a.add_argument('--actual-cfg-bound-fixture-sha');x=a.parse_args()
 if x.selftest:print(json.dumps(selftest(x.case),indent=2));return
 need(all((x.mode,x.native_log,x.native_log_sha,x.actual_observer_stage,x.actual_observer_stage_sha,x.actual_official_receipt,x.actual_official_receipt_sha,x.actual_run_status,x.actual_run_status_sha,x.actual_launch,x.actual_launch_sha,x.actual_cfg_bound_fixture,x.actual_cfg_bound_fixture_sha)),'actual stage/log/official/run status/launch/committed fixture exact receipts required')
 suffix=f'f33{x.case:02d}v4msg01';app=D/f'_appdata_ixray_wave29_uiprofile_{suffix}';cfg=D/f'_op22_wave29_uiprofile_configs_{suffix}'
 row=next(y for y in idx['cases'] if y['case']==f'F33-{x.case:02d}')
 plan=get(R/row['path'],row['sha256']);bound=get(x.actual_cfg_bound_fixture,x.actual_cfg_bound_fixture_sha);need(bound['source_plan_sha256']==row['sha256'] and bound['case']==plan['case'] and bound['aliases']==plan['aliases'] and bound['target_pair']==plan['target_pair'] and plan['source_msg01_observer_sha256']==bound['source_msg01_observer_sha256']==observer_hash and plan['actual_pure_v4_base_native_stage_sha256']==obs['actual_pure_v4_base_bin_stage_sha256'],'foreign cfg-bound plan')
 c=bound['committed_warm_cfg'];w=get(R/c['pure_warm_visual_receipt']['path'],c['pure_warm_visual_receipt']['sha256']);cold=get(R/c['pure_cold_visual_receipt']['path'],c['pure_cold_visual_receipt']['sha256']);nw=get(R/c['pure_warm_native_receipt']['path'],c['pure_warm_native_receipt']['sha256']);need(w['status'].startswith('PASS_F33_'+f'{x.case:02d}'+'_WARM_') and cold['status'].startswith('PASS_F33_'+f'{x.case:02d}'+'_COLD_') and cold['warm_visual_receipt']['sha256']==c['pure_warm_visual_receipt']['sha256'] and w['native_receipt']['sha256']==c['pure_warm_native_receipt']['sha256'],'pure pair actual receipt scope mismatch')
 original_cfg=R/c['path'];need(original_cfg.is_file() and H(original_cfg)==c['sha256']==w['cfg_result']['sha256']==nw['cfg_native_final_sha256'] and original_cfg.stat().st_size==c['bytes'],'archived committed actual warm cfg differs')
 actual=cfg_values(original_cfg.read_bytes());need([actual.get('g_current_hud'),actual.get('g_current_inventory')]==plan['target_pair'] and all(actual.get(k)==v for k,v in {'hud_art_panel_visible':'on','g_artefacts_on_hud':'true','hud_qs_panel_visible':'on','hud_qsp_empty_slot_visible':'on','hud_qspanel_anim_time':'2000'}.items()),'archived native cfg selected pair/settings mismatch')
 log=x.native_log.resolve();need(log.parent==(app/'logs').resolve() and log.is_file() and H(log)==x.native_log_sha,'not exact isolated actual native log')
 stage=get(x.actual_observer_stage,x.actual_observer_stage_sha);official=get(x.actual_official_receipt,x.actual_official_receipt_sha);run=get(x.actual_run_status,x.actual_run_status_sha);launch=get(x.actual_launch,x.actual_launch_sha)
 # Actual stage schema must explicitly bind observer patch; no accepting a pure binary without it.
 need(observer_hash in (stage.get('observer_manifest_sha256'),stage.get('messages_observer_manifest_sha256'),stage.get('source_candidate_manifest_sha256'),stage.get('manifest_sha256')),'actual native binary not exact messages observer stage')
 need(run.get('natural_exit') is True and run.get('exit_code')==0 and run.get('mode')==x.mode and run.get('remaining_engine_pids')==[],'actual correct isolated natural terminal missing')
 off=official.get('native_official',{});need(off.get('frames')==300 and off.get('errors')==0 and off.get('exit_code')==0 and off.get('natural_exit') is True,'official measured 300/0 natural missing')
 records=official.get('records',[]);needed={x.native_log_sha,x.actual_run_status_sha,x.actual_launch_sha};need(needed <= {r.get('sha256') for r in records},'official receipt does not bind exact actual log/launch/status')
 need(run.get('launch_sha256')==x.actual_launch_sha and launch.get('mode')==x.mode and launch.get('pid')==run.get('pid') and launch.get('no_parallel_engine') is True,'actual process/launch scope mismatch')
 need(x.actual_observer_stage_sha in (launch.get('new_bin_stage_sha256'),launch.get('observer_bin_stage_sha256')),'actual process did not launch exact observer binary stage')
 args=launch.get('args','');need(re.search(r'(?:^|\s)-fsltx\s+fsgame_wave29_uiprofile_'+suffix+r'\.ltx(?:\s|$)',args,re.I) and re.search(r'(?:^|\s)-r2(?:\s|$)',args,re.I),'actual exact V4 isolated R2 alias missing')
 sys_path=cfg/'system.ltx';need(sys_path.is_file() and H(sys_path)==plan['config']['sole_delta_system']['post_sha256'],'actual exact isolated system missing');test_system(sys_path.read_bytes())
 ac=tree(cfg);ss=tree(D/plan['aliases']['scripts']);need(len(ac)==5675 and canon(ac)==plan['config']['target_canonical_sha256'] and len(ss)==704 and canon(ss)==plan['scripts']['canonical_sha256'],'actual pure configs/scripts changed')
 seed=app/'savedgames/ui_profile_seed.scop';need(H(seed)==plan['seed']['sha256']==run.get('source_seed_sha256')==run.get('copy_seed_sha256')==launch.get('source_seed_sha256') and list((app/'savedgames').glob('*.scop'))==[seed],'actual original seed changed or new saves')
 user=app/'user.ltx';need(launch.get('user_seed_sha256')==c['sha256']==run.get('user_final_sha256')==H(user),'actual committed cfg not exact or changed during cold-observe')
 need(not (app/'op22_uiprofile_p0.probe').exists(),'unexpected active selector fixture')
 h,rel,exp,sha=expected(x.case,x.mode);p=cfg/rel;need(p.is_file() and H(p)==sha,'actual staged XML differs from original expected path/bytes')
 b=log.read_bytes();lines=b.decode('utf-8',errors='replace').splitlines();need(any('[autotest]' in line.lower() and 'frames=300' in line and 'errors=0' in line for line in lines),'actual native log missing official 300/0');need(any('RESULT: PASS' in line for line in lines),'actual native log missing result PASS');j=parse(lines,x.case,x.mode);need(H(log)==x.native_log_sha==hashlib.sha256(b).hexdigest(),'actual log mutated during read')
 j.update(native_log_path=str(log),native_log_sha256=x.native_log_sha,actual_observer_stage_sha256=x.actual_observer_stage_sha,actual_official_receipt_sha256=x.actual_official_receipt_sha,actual_run_status_sha256=x.actual_run_status_sha,actual_launch_sha256=x.actual_launch_sha,actual_system_sha256=H(sys_path),actual_system_reverse_exact_v4_gate_only=True,actual_cfg_bound_fixture_sha256=x.actual_cfg_bound_fixture_sha,actual_pure_v3_warm_and_cold_visual_receipts_exact=True,actual_pure_v4_base_native_stage_sha256=obs['actual_pure_v4_base_bin_stage_sha256'],actual_committed_native_cfg_sha256=c['sha256'],actual_pure_scripts_canonical_sha256=canon(ss),actual_pure_message_config_canonical_sha256=canon(ac),actual_seed_sha256=H(seed),no_selected_profile_change_no_new_saves=True,actual_official_measured_frames=300,actual_official_errors=0,actual_selected_config_xml_sha256=H(p),actual_source_observer_manifest_sha256=observer_hash,remaining_scope='F33 actual selected/native atlas/visual/raw/cfg receipts separate; no same-screen text-pixel proof.')
 print(json.dumps(j,ensure_ascii=False,indent=2))
if __name__=='__main__':main()

