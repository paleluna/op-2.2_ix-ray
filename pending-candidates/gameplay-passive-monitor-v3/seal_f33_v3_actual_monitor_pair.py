#!/usr/bin/env python3
"""Seal one exact V3 passive monitor record or paired record; no game launching/interaction."""
import argparse,pathlib,json,sys,subprocess,hashlib,re
P=pathlib.Path(__file__).resolve().parent;R=P.parents[1];Q=R/'.local/reports/runtime'
H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
BUILD='b6752266431a93b00ddfd0314bd282ae2d3fcb8d4b6dadc063355f1d52ed7ec0';BASE='470d09f4dba96c2fb24738d0d2dbbbd13292bbb2751b8636e7d8a56e4bacccc3';HELP='91ca09686fb559ce51531722d7df28e3f1fa5455cf3e354afe041e850c915656'
def exact(p,sha):assert p.is_file() and H(p)==sha and p.stat().st_size>0,(p,'exact receipt mismatch');return p
def main():
 a=argparse.ArgumentParser(description=__doc__);a.add_argument('--case',required=True);a.add_argument('--phase',choices=['warm','cold_restore'],required=True);a.add_argument('--session',type=pathlib.Path,required=True)
 for k in ('native-log','phase-probe','official-run-status'):a.add_argument('--'+k,type=pathlib.Path,required=True);a.add_argument('--expected-'+k+'-sha',required=True)
 a.add_argument('--expected-warm-sha');a.add_argument('--seal',action='store_true');x=a.parse_args();assert re.fullmatch(r'F33-\d{2}',x.case)
 case=x.case.replace('-','');lc=case.lower();phase=x.phase;S=x.session.resolve();j=json.loads((S/'session.json').read_bytes());assert pathlib.Path(j['engine']).parent.name=='bin_ixray_wave29_full33_ui_profiles_v3_candidate_a01' and j['actual_fsltx_arg']==f'fsgame_wave29_uiprofile_{lc}v3a01.ltx'
 assert x.official_run_status.name==f'wave29-full33-v3-{lc}-{"warm" if phase=="warm" else "cold"}-a01-run-status.json'
 exact(Q/'wave29-full33-v3-bin-stage-verified.json',BUILD);helper=exact(P/'summarize_f33_actual_monitor.py',HELP)
 args=[sys.executable,'-B',str(helper),'--case',x.case,'--phase',phase,'--session',str(S)]
 for k in ('native_log','phase_probe','official_run_status'):
  p=exact(getattr(x,k),getattr(x,'expected_'+k+'_sha'));args += ['--'+k.replace('_','-'),str(p),'--expected-'+k.replace('_','-')+'-sha',getattr(x,'expected_'+k+'_sha')]
 z=json.loads(subprocess.check_output(args,encoding='utf-8'));z.update(native_build='Full33 V3 exact candidate',native_stage_sha256=BUILD);assert z['warning_baseline_sha256']==BASE
 warm=P/f'F33_ACTUAL_MONITOR_{case}_V3_WARM_SEALED.json'
 if phase=='warm':
  assert not x.expected_warm_sha
  out=warm;d=z
 else:
  assert x.expected_warm_sha
  w=json.loads(exact(warm,x.expected_warm_sha).read_bytes());assert w['case']==z['case']==x.case and w['phase']=='warm' and w['pid']!=z['pid'] and w['native_stage_sha256']==z['native_stage_sha256']==BUILD
  out=P/f'F33_ACTUAL_MONITOR_AGGREGATE_{case}_V3_SEALED.json'
  d={'status':f'ACTUAL_{case}_V3_PAIRED_WARM_COLD_PASSIVE_MONITOR_SUMMARY_ONLY','case':x.case,'native_stage_sha256':BUILD,'helper_sha256':HELP,'prior_warm_single_receipt_sha256':H(warm),'resource_warning_baseline_sha256':BASE,'actual_records':[w,z],'aggregate':{'runs':2,'native_frames_sum':w['native_frames']+z['native_frames'],'native_errors_sum':w['native_errors']+z['native_errors'],'actual_monitor_samples_sum':w['monitor_samples']+z['monitor_samples'],'total_observed_seconds_sum':round(w['monitor_elapsed_s']+z['monitor_elapsed_s'],3),'new_warning_categories':sorted(set(w['warning_category_count_deltas'])|set(z['warning_category_count_deltas'])),'new_exact_resource_or_shader_names':sorted(set(v for rec in (w,z) for l in rec['new_warning_names'].values() for v in l)),'authored_abort_count':w['authored_abort_count']+z['authored_abort_count']},'scope':'Actual independent V3 passive monitor pair only, native/log scope; visual and raw/custody/cold gameplay certification separate by designated reviewers. No performance/leak claim.'}
 content=(json.dumps(d,ensure_ascii=False,indent=2)+'\n').encode('utf-8')
 if x.seal:
  assert not out.exists(),'immutable receipt already exists'
  with out.open('xb') as f:f.write(content)
 print(json.dumps({'status':'SEALED' if x.seal else 'DRY_RUN_NO_WRITE','out':out.name,'sha256':hashlib.sha256(content).hexdigest(),'actual_terminal':{'pid':z['pid'],'native_frames':z['native_frames'],'native_errors':z['native_errors'],'native_exit':z['native_exit'],'actual_samples':z['monitor_samples'],'observed_seconds':z['monitor_elapsed_s'],'counter_trends':z['counter_trends'],'new_warning_names':z['new_warning_names'],'warning_category_count_deltas':z['warning_category_count_deltas'],'actual_atlas':z['actual_atlas_profiles_region_counts'],'atlas_or_unresolved':z['other_atlas_or_unresolved_warnings']},'aggregate':d.get('aggregate')},ensure_ascii=True))
if __name__=='__main__':main()
