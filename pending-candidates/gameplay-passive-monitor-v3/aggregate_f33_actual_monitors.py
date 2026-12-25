"""Read-only multi-case F33 monitor aggregator. Never starts or controls the game."""
import argparse,pathlib,json,hashlib,collections,re
R=pathlib.Path(__file__).resolve().parents[2];P=pathlib.Path(__file__).resolve().parent
BASE='470d09f4dba96c2fb24738d0d2dbbbd13292bbb2751b8636e7d8a56e4bacccc3'
HELPER='91ca09686fb559ce51531722d7df28e3f1fa5455cf3e354afe041e850c915656'
H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def exact(p,h):
 p=pathlib.Path(p);assert p.is_file() and H(p)==h,(p,'exact receipt mismatch');return p
def load_receipt(p,h):
 q=json.loads(exact(p,h).read_bytes());rows=q.get('actual_records',[q]);assert isinstance(rows,list) and rows
 if 'helper_sha256' in q:assert q['helper_sha256']==HELPER
 if 'resource_warning_baseline_sha256' in q:assert q['resource_warning_baseline_sha256']==BASE
 return rows
def check(r):
 assert re.fullmatch(r'F33-\d{2}',r['case']) and isinstance(r['pid'],int) and r['pid']>0
 assert r['warning_baseline_sha256']==BASE and r['counter_order']==['first','last','min','max','last_minus_first']
 assert r['monitor_samples']>0 and r['monitor_elapsed_s']>=0 and r['zero_unread_bytes'] is True and r['natural_exit'] is True
 for k in ('native_log_sha256','actual_probe_sha256','actual_run_status_sha256'):assert re.fullmatch(r'[a-f0-9]{64}',r[k])
 s=(R/r['monitor_session']).resolve();assert s.is_relative_to((R/'.local/reports/runtime/gameplay-monitor').resolve()) and s.name.startswith('ixray-monitor-')
 for k,h in r['monitor_payload_sha256'].items():assert k in ('session.json','summary.json','samples.csv','events.jsonl');exact(s/k,h)
 assert set(r['monitor_payload_sha256'])=={'session.json','summary.json','samples.csv','events.jsonl'}
 ses=json.loads((s/'session.json').read_bytes());sumr=json.loads((s/'summary.json').read_bytes())
 assert ses['pid']==r['pid'] and sumr['status']=='process_exited' and sumr['samples']==r['monitor_samples'] and sumr['authored_abort']['count']==r['authored_abort_count'] and not any(sumr['unread_bytes'].values())
 assert set(r['counter_trends'])=={'private_bytes','working_set_bytes','handles','threads'}
 for v in r['counter_trends'].values():assert len(v)==5 and all(isinstance(z,int) for z in v) and v[2]<=v[0]<=v[3] and v[2]<=v[1]<=v[3] and v[4]==v[1]-v[0]
 return r
def aggregate(receipts,expected):
 allrows=[];inputs=[]
 for p,h in receipts:
  allrows.extend(check(r) for r in load_receipt(p,h));inputs.append({'path':str(pathlib.Path(p).resolve()),'sha256':h})
 assert len({r['pid'] for r in allrows})==len(allrows),'duplicate PID receipt'
 assert len({(r['case'],r['phase']) for r in allrows})==len(allrows),'duplicate case/phase receipt; select authoritative attempt explicitly'
 groups=collections.defaultdict(list)
 for r in allrows:groups[r['case']].append(r)
 cases=sorted(groups);assert set(cases).issubset(set(expected)) if expected else True
 paired=[k for k,rows in groups.items() if {r['phase'] for r in rows}>={'warm','cold_restore'}]
 incomplete=[k for k in cases if k not in paired]
 alerts=[];new={'texture':set(),'shader':set(),'catalog':set()}
 for r in sorted(allrows,key=lambda z:(z['case'],z['phase'])):
  for k,v in r['new_warning_names'].items():new[k].update(v)
  details={k:r[k] for k in ('warning_category_count_deltas','baseline_warning_count_deltas','other_atlas_or_unresolved_warnings','authored_abort_count','native_observer_markers') if (any(r[k].values()) if k=='baseline_warning_count_deltas' else bool(r[k]))}
  if r['native_exit']!=0 or r['native_errors'] or details:alerts.append({'case':r['case'],'phase':r['phase'],'pid':r['pid'],'native_exit':r['native_exit'],'native_errors':r['native_errors'],**details})
 short=[]
 for r in sorted(allrows,key=lambda z:(z['case'],z['phase'])):
  short.append({k:r[k] for k in ('case','phase','pid','native_exit','native_frames','native_errors','monitor_samples','monitor_elapsed_s','counter_trends','actual_atlas_profiles_region_counts','actual_fixture_terminal_markers','actual_run_status_sha256','native_log_sha256','actual_probe_sha256','monitor_session','monitor_payload_sha256')})
 return {'status':'F33_ACTUAL_MONITOR_AGGREGATE_READ_ONLY','input_receipts':inputs,'warning_baseline_sha256':BASE,'per_run_helper_sha256':HELPER,'actual_run_count':len(short),'actual_monitor_case_count':len(cases),'observed_cases':cases,'paired_monitor_cases':sorted(paired),'incomplete_monitor_cases':incomplete,'expected_cases_without_monitor_receipt':sorted(set(expected)-set(cases)) if expected else [],'expected_case_list_supplied':bool(expected),'native_frames_sum':sum(r['native_frames'] for r in allrows),'native_errors_sum':sum(r['native_errors'] for r in allrows),'monitor_samples_sum':sum(r['monitor_samples'] for r in allrows),'observed_sample_window_seconds_sum':round(sum(r['monitor_elapsed_s'] for r in allrows),3),'new_warning_names_union':{k:sorted(v) for k,v in new.items()},'meaningful_alerts_or_count_deltas':alerts,'counter_order':['first','last','min','max','last_minus_first'],'actual_run_records':short,'scope':'Monitor coverage is not native UI/visual/custody/cold gameplay acceptance or 33-profile qualification. Counter windows differ; no union memory max/min or FPS/leak inference. Retain raw receipts/sessions, report meaningful differences only. No game execution or settings/resource changes.'}
def main():
 a=argparse.ArgumentParser();a.add_argument('--receipt',nargs=2,action='append',required=True,metavar=('PATH','SHA256'));a.add_argument('--expected-case',action='append',default=[])
 x=a.parse_args();exact(P/'P1_FULL33_BASELINE_RESOURCE_WARNINGS_SUMMARY.json',BASE);exact(P/'summarize_f33_actual_monitor.py',HELPER)
 assert len(set(x.expected_case))==len(x.expected_case) and all(re.fullmatch(r'F33-\d{2}',k) for k in x.expected_case)
 print(json.dumps(aggregate(x.receipt,x.expected_case),indent=2))
if __name__=='__main__':main()
