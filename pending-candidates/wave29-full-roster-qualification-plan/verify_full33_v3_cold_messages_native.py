#!/usr/bin/env python3
"""Read-only scoped V3 native constructor evidence for F33-08/15 observer runs.
Does not read or synthesize message text, does not call game, and does not prove message pixels.
"""
from pathlib import Path
import argparse,hashlib,json,re,math
R=Path(__file__).resolve().parents[2];D=Path('C:/project/\u041e\u041f-2.2. dev')
M=R/'pending-candidates/wave29-full-roster-qualification-plan/FULL33_NATIVE_SEQUENTIAL_CASES_PENDING.json'
OBS=R/'pending-candidates/wave29-full33-v3-cold-messages-testonly-observer-a01/manifest.sealed.json'
def H(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def need(x,msg):
 if not x:raise ValueError(msg)
def get(p,h):
 need(p.is_file() and re.fullmatch('[a-f0-9]{64}',h) and H(p)==h,'foreign receipt '+str(p));return json.loads(p.read_bytes())
mat=get(M,'584d37306661eb08cb11cad660030f86093e0f861a086fb1b163e5f83f170709')
observer_hash='00d00bc0d22752f9e76b9a8633ad9fed44749cf4707911da0f40ce8a295c31a8'
obs=get(OBS,observer_hash)
need(obs['base_v3_source_manifest_sha256']=='411fd0817ff8331f38805e40a73789464ca7b218b472af79917a7dd8e84c10c6','wrong V3 source ancestry')
overlay=get(R/'pending-candidates/wave29-full33-original-weapon-layer-order-v3-source/config.overlay.sealed.json','0b7ad0a9aab3f4b5bc6bff1bca43e36f71bfa62550d392930ac13c8906a6c7c4')
base_system_hash=overlay['new_v3_system_sha256']
def test_system(b):
 lines=b.splitlines(keepends=True);gate=[x for x in lines if re.match(rb'^\s*legacy_ui_profile_messages_probe\s*=',x,re.I)]
 need(len(gate)==1 and re.fullmatch(rb'\s*legacy_ui_profile_messages_probe\s*=\s*true\s*(?:;[^\r\n]*)?\r?\n?',gate[0],re.I),'isolated V3 message opt-in absent, ambiguous or false')
 need(hashlib.sha256(b.replace(gate[0],b'',1)).hexdigest()==base_system_hash,'fixture system differs beyond exact observer flag')
 return True
def rect(s):
 a=[float(x) for x in s.split(',')];need(len(a)==4 and all(math.isfinite(x) for x in a),'invalid native rectangle');return a
def equal(a,b):return all(abs(x-y)<.01 for x,y in zip(a,b))
def expected(case,mode):
 k=next(x for x in mat['cases'] if x['case_id']==f'F33-{case:02d}')
 if mode=='warm':return 'default_hud','ui/messages_window_16.xml',[15,240,715,768],'3d88e43adb0cf6701b9f3703b938dbb65ad428b43ac367cfffface2a9a5d5f1e'
 m=k['messages_window'];need(m is not None,'not a message case')
 return k['hud'],m['cold_expected_relative_path'],m['native_absolute_rect'],m['actual_xml_sha256']
def parse(rows,case,mode):
 marker=re.compile(r'^~ OP22_FULL33_MESSAGES_NATIVE_COLD_INIT seq=(\d+) frame=(\d+) hud=(\S+) xml=(\S+) parent=(\d+) shown=(\d+) pad=(\d+) local=(\S+) absolute=(\S+)$')
 found=[x for x in rows if 'OP22_FULL33_MESSAGES_NATIVE_COLD_INIT' in x];need(len(found)==1,'expected single actual CUI constructor marker, no hot recreation; got '+str(len(found)))
 m=marker.fullmatch(found[0]);need(m is not None,'invalid actual native constructor marker shape')
 seq,frame,hud,xml,parent,shown,pad,local,absolute=m.groups();xml=xml.replace('\\','/').lower();h,p,exp,x=expected(case,mode)
 need(seq=='1' and int(frame)>=0 and hud==h and xml==p.lower(),'actual resolved native messages profile/path mismatch')
 need((parent,shown,pad)==('1','1','1') and equal(rect(local),exp) and equal(rect(absolute),exp),'actual attached/message scroll geometry mismatch')
 return dict(status='PASS_ACTUAL_NATIVE_MESSAGE_WINDOW_CONSTRUCTOR_EXACT_PATH_AND_RECT',case=f'F33-{case:02d}',mode=mode,frame=int(frame),hud=h,xml=xml,local=rect(local),absolute=rect(absolute),actual_parent=True,actual_shown=True,actual_scroll_pad=True,expected_xml_source_sha256=x,native_visible_message_pixels_verified=False,scope='Original normal SP constructor after InitScrollView. Warm initial default retained: exactly one init marker; cold target path/rect. No message injection, no hot recreation or actual text/pixel proof.')
def selftest(case):
 for mode in ('warm','cold_restore'):
  h,p,r,x=expected(case,mode);s=','.join(str(v) for v in r)
  good=f'~ OP22_FULL33_MESSAGES_NATIVE_COLD_INIT seq=1 frame=120 hud={h} xml={p} parent=1 shown=1 pad=1 local={s} absolute={s}'
  parse([good],case,mode)
  for bad in ([good,good],[good.replace('parent=1','parent=0')],[good.replace(p,'ui/foreign.xml')],[good.replace('absolute='+s,'absolute=0,0,1,1')]):
   try:parse(bad,case,mode)
   except ValueError:pass
   else:raise ValueError('invalid model accepted')
 base=(R/overlay['new_system_payload']).read_bytes();need(hashlib.sha256(base).hexdigest()==base_system_hash,'wrong V3 model base');line=b'legacy_ui_profile_messages_probe = true ; Test-only observer.\r\n';test_system(base+line)
 for bad in (base,base+line+line,base+line.replace(b'true',b'false'),base+line+b'foreign=1\r\n'):
  try:test_system(bad)
  except ValueError:pass
  else:raise ValueError('bad system gate model accepted')
 return dict(status='PASS_PARSER_MODEL_ONLY_NOT_RUNTIME',case=case,checks=15)
def main():
 a=argparse.ArgumentParser();a.add_argument('--case',required=True,type=int,choices=(8,15));a.add_argument('--mode',choices=('warm','cold_restore'));a.add_argument('--selftest',action='store_true');a.add_argument('--native-log',type=Path);a.add_argument('--native-log-sha');a.add_argument('--actual-observer-stage',type=Path);a.add_argument('--actual-observer-stage-sha');a.add_argument('--actual-official-receipt',type=Path);a.add_argument('--actual-official-receipt-sha');a.add_argument('--actual-run-status',type=Path);a.add_argument('--actual-run-status-sha');a.add_argument('--actual-launch',type=Path);a.add_argument('--actual-launch-sha');x=a.parse_args()
 if x.selftest:print(json.dumps(selftest(x.case),indent=2));return
 need(all((x.mode,x.native_log,x.native_log_sha,x.actual_observer_stage,x.actual_observer_stage_sha,x.actual_official_receipt,x.actual_official_receipt_sha,x.actual_run_status,x.actual_run_status_sha,x.actual_launch,x.actual_launch_sha)),'actual stage/log/official/run status/launch exact receipts required')
 suffix=f'f33{x.case:02d}v3a01';app=D/f'_appdata_ixray_wave29_uiprofile_{suffix}';cfg=D/f'_op22_wave29_uiprofile_configs_{suffix}'
 log=x.native_log.resolve();need(log.parent==(app/'logs').resolve() and log.is_file() and H(log)==x.native_log_sha,'not exact isolated actual native log')
 stage=get(x.actual_observer_stage,x.actual_observer_stage_sha);official=get(x.actual_official_receipt,x.actual_official_receipt_sha);run=get(x.actual_run_status,x.actual_run_status_sha);launch=get(x.actual_launch,x.actual_launch_sha)
 # Actual stage schema must explicitly bind observer patch; no accepting a pure binary without it.
 need(observer_hash in (stage.get('observer_manifest_sha256'),stage.get('messages_observer_manifest_sha256'),stage.get('source_candidate_manifest_sha256'),stage.get('manifest_sha256')),'actual native binary not exact messages observer stage')
 need(run.get('natural_exit') is True and run.get('exit_code')==0 and run.get('mode')==x.mode and run.get('remaining_engine_pids')==[],'actual correct isolated natural terminal missing')
 off=official.get('native_official',{});need(off.get('frames')==300 and off.get('errors')==0 and off.get('exit_code')==0 and off.get('natural_exit') is True,'official measured 300/0 natural missing')
 records=official.get('records',[]);needed={x.native_log_sha,x.actual_run_status_sha,x.actual_launch_sha};need(needed <= {r.get('sha256') for r in records},'official receipt does not bind exact actual log/launch/status')
 need(run.get('launch_sha256')==x.actual_launch_sha and launch.get('mode')==x.mode and launch.get('pid')==run.get('pid') and launch.get('no_parallel_engine') is True,'actual process/launch scope mismatch')
 need(x.actual_observer_stage_sha in (launch.get('new_bin_stage_sha256'),launch.get('observer_bin_stage_sha256')),'actual process did not launch exact observer binary stage')
 args=launch.get('args','');need(re.search(r'(?:^|\s)-fsltx\s+fsgame_wave29_uiprofile_'+suffix+r'\.ltx(?:\s|$)',args,re.I) and re.search(r'(?:^|\s)-r2(?:\s|$)',args,re.I),'actual exact V3 isolated R2 alias missing')
 sys_path=cfg/'system.ltx';need(sys_path.is_file(),'actual isolated system missing');test_system(sys_path.read_bytes())
 h,rel,exp,sha=expected(x.case,x.mode);p=cfg/rel;need(p.is_file() and H(p)==sha,'actual staged XML differs from original expected path/bytes')
 b=log.read_bytes();j=parse(b.decode('utf-8',errors='replace').splitlines(),x.case,x.mode);need(H(log)==x.native_log_sha==hashlib.sha256(b).hexdigest(),'actual log mutated during read')
 j.update(native_log_path=str(log),native_log_sha256=x.native_log_sha,actual_observer_stage_sha256=x.actual_observer_stage_sha,actual_official_receipt_sha256=x.actual_official_receipt_sha,actual_run_status_sha256=x.actual_run_status_sha,actual_launch_sha256=x.actual_launch_sha,actual_system_sha256=H(sys_path),actual_system_reverse_exact_v3_gate_only=True,actual_official_measured_frames=300,actual_official_errors=0,actual_selected_config_xml_sha256=H(p),actual_source_observer_manifest_sha256=observer_hash,remaining_scope='F33 actual selected/native atlas/visual/raw/cfg receipts separate; no same-screen text-pixel proof.')
 print(json.dumps(j,ensure_ascii=False,indent=2))
if __name__=='__main__':main()

