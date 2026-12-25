"""Read-only future IX-Ray steady-frame evaluation. No process control, no settings writes.
Actual mode requires a later independently approved performance manifest. Synthetic model only is safe now."""
import argparse,csv,datetime,hashlib,io,json,math,pathlib,re,statistics
R=pathlib.Path(__file__).resolve().parents[2]
P=pathlib.Path(__file__).resolve().parent
PROTO='979733743668bc8bb251c92141e9b67ce5b9fe74f1d788f44f974f450d01186d'
COLS='frame,calc_ms,dump_ms,total_ms,calls,verts,polys,static_dips,hash,frame_ms,device_frame'.split(',')
NUMS=('calc_ms','dump_ms','total_ms','frame_ms');COUNTS=('calls','verts','polys','static_dips')
BUDGETS=(16.67,33.33,50.,100.)
def need(ok,msg):
 if not ok:raise ValueError(msg)
def sha(b):return hashlib.sha256(b).hexdigest()
def valid_hash(h):return isinstance(h,str) and re.fullmatch(r'[0-9a-f]{64}',h) is not None
def exact(p,h):
 need(valid_hash(h),'invalid sha256');b=pathlib.Path(p).read_bytes();need(sha(b)==h,'exact byte hash mismatch');return b
def canon(o):return sha(json.dumps(o,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False).encode())
def finite(v):return math.isfinite(v)
def parse_csv(raw,n):
 need(1<=n<=100000,'frame count bound')
 rd=csv.DictReader(io.StringIO(raw.decode('utf-8-sig'),newline=''));need(rd.fieldnames==COLS,'native exact CSV header mismatch')
 rows=[]
 for x in rd:
  need(set(x)==set(COLS) and all(v is not None for v in x.values()),'native ragged CSV')
  need(all(re.fullmatch(r'[0-9]+',x[k]) for k in ('frame','device_frame',*COUNTS)),'native integer fields')
  i={k:int(x[k]) for k in ('frame','device_frame',*COUNTS)};need(all(0<=v<=0xffffffff for v in i.values()),'native u32')
  need(i['frame']==len(rows),'native sample sequence gap, duplicate or reordered')
  # A missed device frame means a steady comparison is not proven. Preserve raw and classify partial, never filter stalls.
  if rows:need(i['device_frame']==rows[-1]['device_frame']+1,'device_frame gap/duplicate; steady window invalid')
  v={k:float(x[k]) for k in NUMS};need(all(finite(q) and q>=0 for q in v.values()) and v['frame_ms']>0,'nonfinite, negative or zero actual frame duration')
  need(x['hash']=='00000000','measured run must omit render-target capture/hash readback')
  rows.append(i|v);need(len(rows)<=n,'more actual frames than requested')
 need(len(rows)==n,'actual native sample count differs from requested')
 return rows
def nr(v,p):
 need(bool(v) and 0<p<=1,'nearest rank bounds');return sorted(v)[math.ceil(p*len(v))-1]
def distribution(v):
 return {'min':min(v),'p50_nearest_rank':nr(v,.5),'sample_median':statistics.median(v),'p95_nearest_rank':nr(v,.95),'p99_nearest_rank':nr(v,.99),'max':max(v)}
def frame_metrics(rows):
 f=[x['frame_ms'] for x in rows];n=len(f);total=math.fsum(f);k=math.ceil(.01*n)
 need(total>0,'positive measured duration')
 out={'frames':n,'elapsed_frame_seconds':total/1000,'mean_fps':1000*n/total,'frame_ms':distribution(f),'slowest_1pct_count':k,'slowest_1pct_mean_fps':1000/(math.fsum(sorted(f)[-k:])/k),'inverse_p99_fps_not_slowest_mean':1000/nr(f,.99),'frame_budget_misses':{},'worst_actual_device_frames':[],'native_timer_ms':{},'native_render_counts':{}}
 for budget in BUDGETS:
  count=sum(v>budget for v in f);out['frame_budget_misses'][str(budget)]={'count':count,'per_1000':1000*count/n}
 out['worst_actual_device_frames']=[{'frame':r['frame'],'device_frame':r['device_frame'],'frame_ms':r['frame_ms']} for r in sorted(rows,key=lambda a:(-a['frame_ms'],a['device_frame']))[:min(n,10)]]
 for k in ('calc_ms','dump_ms','total_ms'):out['native_timer_ms'][k]=distribution([x[k] for x in rows])
 for k in COUNTS:out['native_render_counts'][k]=distribution([x[k] for x in rows])
 return out
def utc(s):
 x=datetime.datetime.fromisoformat(s);need(x.tzinfo is not None,'timestamp timezone required');return x
def raw_record(rec):
 p=pathlib.Path(rec['path']).resolve(strict=True);need(p.is_relative_to((R/'.local/reports/performance').resolve()),'performance raw evidence outside dedicated local root')
 return exact(p,rec['sha256'])
def actual_run(run,expected):
 # Schema must be explicitly populated by future authorized runner; no guessing from unrelated UI/autotest captures.
 need(run['run_id'] and run['scenario']==expected['scenario'] and run['control_digest']==canon(expected['controls']),'scenario/identical controls mismatch')
 need(expected['scenario'] in ('steady_idle_uncapped','steady_idle_normal_capped'),'only steady idle performance metrics; reload/movement/visual separately')
 n=expected['controls']['requested_frames'];need(1800<=n<=100000,'requested frames minimum')
 need(run['artifact_id'] in expected['artifact_ids'],'unapproved exact artifact id')
 status=json.loads(raw_record(run['status']));launch=json.loads(raw_record(run['launch']));ready=json.loads(raw_record(run['readiness']));log=raw_record(run['native_log']);rows=parse_csv(raw_record(run['csv']),n)
 need(status['natural_exit'] is True and status['exit_code']==0 and status['remaining_engine_pids']==[] and status['launch_sha256']==run['launch']['sha256'],'official natural terminal')
 need(status['pid']==launch['pid']==ready['pid'] and status['started']==launch['started'] and launch['no_parallel_engine'] is True,'exact process generation')
 need(utc(status['started'])<utc(status['finished']),'actual process interval invalid')
 seed=expected['controls']['seed_sha256'];need(status['source_seed_sha256']==status['copy_seed_sha256']==seed and ready['seed_sha256']==seed,'exact seed custody')
 need(launch['qualified_artifact_sha256']==run['artifact_id'],'actual native manifest not approved')
 args=launch['args'];need(isinstance(args,str) and '-autotest ' in args and re.search(r'(?:^|\s)-autotest_frames '+str(n)+r'(?:\s|$)',args),'actual native frame command')
 need(not re.search(r'(?:^|\s)-(?:autotest_hash|autotest_shot|autotest_post_cmd|silent_error_mode)(?:\s|$)',args),'readback/reload/error-suppression contaminates timed run')
 need(re.findall(rb'\[autotest\] frames=(\d+) errors=(\d+)',log)==[(str(n).encode(),b'0')] and log.count(b'[autotest] RESULT: PASS')==1,'official native verdict/frames')
 need(not re.search(rb'FATAL ERROR|Unknown command: crash|LUA error|\[LUA\]\s*Error|\[autotest\] timed out',log,re.I),'actual fatal/abort/Lua/timeout')
 # Readiness is an independently sealed passive observer aligned to actual native frame IDs.
 need(ready['actual_original_autopause_resumed'] is True and ready['actual_hud_ready'] is True and ready['actual_stationary_safe'] is True and ready['no_measurement_conflict'] is True,'actual normal safe readiness not established')
 need(ready['steady_first_device_frame']==rows[0]['device_frame'] and ready['steady_last_device_frame']==rows[-1]['device_frame'] and ready['control_digest']==run['control_digest'],'readiness frame/controls alignment')
 for k in ('settings','hardware','visual_custody'):
  q=json.loads(raw_record(run[k]));need(q['control_digest']==run['control_digest'] and q['artifact_id']==run['artifact_id'],k+' exact aligned evidence')
  if k=='visual_custody':need(q['separate_capture_not_timed'] is True and q['independent_review_pass'] is True,'separate visual/custody review missing')
 metrics=frame_metrics(rows);need(metrics['elapsed_frame_seconds']>=30,'short actual steady frame window')
 return dict(run_id=run['run_id'],artifact_id=run['artifact_id'],pid=status['pid'],started=status['started'],finished=status['finished'],raw_input_sha256={k:run[k]['sha256'] for k in ('status','launch','readiness','native_log','csv','settings','hardware','visual_custody')},metrics=metrics)
def summary(v):
 return {'median':statistics.median(v),'min':min(v),'max':max(v),'IQR_nearest_rank':nr(v,.75)-nr(v,.25)}
def paired_results(pairs):
 need(3<=len(pairs)<=5,'require 3-5 independently matched actual pairs')
 fields={'p95_frame_ms':lambda x:x['metrics']['frame_ms']['p95_nearest_rank'],'p99_frame_ms':lambda x:x['metrics']['frame_ms']['p99_nearest_rank'],'mean_fps':lambda x:x['metrics']['mean_fps'],'slowest_1pct_mean_fps':lambda x:x['metrics']['slowest_1pct_mean_fps']}
 out={}
 for name,get in fields.items():
  a=[get(x[0]) for x in pairs];b=[get(x[1]) for x in pairs];need(all(x>0 for x in a+b),'positive pairing metric')
  pct=[100*(y-x)/x for x,y in zip(a,b)]
  out[name]={'baseline':summary(a),'candidate':summary(b),'paired_percent_change_candidate_minus_baseline':summary(pct),'all_pair_percent_changes':pct}
 return out
def actual(path,h):
 m=json.loads(exact(path,h));need(m['schema']=='IXRAY_FUTURE_PERF_V1' and m['mandatory_migration_ACCEPTED'] is True,'actual mandatory validation/authorization absent')
 # These two durable receipts must be explicitly supplied by parent after acceptance; no normal-stage or current UI receipt alone qualifies.
 for k in ('mandatory_completion_receipt','performance_run_approval_receipt'):
  q=json.loads(raw_record(m[k]));need(q['status']==('MANDATORY_MIGRATION_ACCEPTED' if k.startswith('mandatory') else 'PERFORMANCE_BASELINE_RUNS_AUTHORIZED'),'explicit future root approval receipt missing')
 controls=m['controls'];need({'seed_sha256','requested_frames','native_renderer','native_resolution','game_cap','menu_cap','vsync','quality_settings_sha256','hardware_snapshot_sha256','asset_scope_sha256','ready_control_sha256'}<=set(controls),'exact comparison control set incomplete')
 need(all(valid_hash(controls[k]) for k in ('seed_sha256','quality_settings_sha256','hardware_snapshot_sha256','asset_scope_sha256','ready_control_sha256')),'exact control hashes')
 need(controls['native_renderer']=='R2' and valid_hash(m['baseline_artifact']) and valid_hash(m['candidate_artifact']) and m['baseline_artifact']!=m['candidate_artifact'],'renderer or artifact identities')
 expected=dict(controls=controls,scenario=m['scenario'],artifact_ids={m['baseline_artifact'],m['candidate_artifact']})
 if m['scenario']=='steady_idle_uncapped':need(controls['game_cap']==controls['menu_cap']==0,'uncapped command expected')
 else:need(controls['game_cap']>0 and controls['menu_cap']>=0,'actual capped settings required')
 pairs=[];times=[];identities=set()
 for pair in m['pairs']:
  a=actual_run(pair['baseline'],expected);b=actual_run(pair['candidate'],expected);need(a['artifact_id']==m['baseline_artifact'] and b['artifact_id']==m['candidate_artifact'],'paired artifact order')
  for x in (a,b):
   ident=(x['pid'],x['started']);need(ident not in identities,'duplicate process generation');identities.add(ident);times.append(x)
  pairs.append((a,b))
 need(len({x['run_id'] for x in times})==len(times),'duplicate run identity')
 times.sort(key=lambda x:utc(x['started']))
 for a,b in zip(times,times[1:]):need(utc(a['finished'])<utc(b['started']),'overlap between native runs')
 return dict(status='ACTUAL_STEADY_NUMERIC_EVIDENCE_ONLY_NO_PROMOTION',actual_manifest_sha256=h,controls=controls,scenario=m['scenario'],paired_metrics=paired_results(pairs),actual_pairs=pairs,scope='Frame pacing numerical summary only; no automatic optimization decision or memory/GPU/load claim. Native hidden offscreen frame_ms includes waits, timer metrics are not a GPU breakdown; raw stalls retained.')
def synthetic():
 def raw(ms,indices=None,h='00000000'):
  ind=list(range(100,100+len(ms))) if indices is None else indices
  return (','.join(COLS)+'\n'+''.join(f'{i},1.0000,2.0000,3.0000,4,5,6,7,{h},{t},{ind[i]}\n' for i,t in enumerate(ms))).encode()
 q=frame_metrics(parse_csv(raw([10]*99+[100]),100));need(q['frame_ms']['p99_nearest_rank']==10 and q['slowest_1pct_mean_fps']==10 and abs(q['mean_fps']-100000/1090)<1e-10 and q['frame_budget_misses']['100.0']['count']==0,'exact nearest rank/tail/strict budget')
 need(q['frame_budget_misses']['50.0']['count']==1 and q['worst_actual_device_frames'][0]['device_frame']==199,'worst actual frame')
 cases={'zero':raw([0]),'nan':raw(['nan']),'negative':raw([-1]),'gap':raw([10,10],[100,102]),'hash':raw([10],h='01abcdef'),'count':raw([10,10])}
 for k,x in cases.items():
  try:parse_csv(x,2 if k=='gap' else 1)
  except (ValueError,TypeError):pass
  else:raise ValueError('bad model accepted '+k)
 a={'metrics':frame_metrics(parse_csv(raw([10]*10),10))};b={'metrics':frame_metrics(parse_csv(raw([9]*10),10))}
 p=paired_results([(a,b)]*3);need(p['p95_frame_ms']['paired_percent_change_candidate_minus_baseline']['median']==-10 and p['mean_fps']['paired_percent_change_candidate_minus_baseline']['median']>11,'paired numerical model')
 return {'status':'PASS_SYNTHETIC_IN_MEMORY_ONLY','checks':['nearest_rank', 'slowest_1pct','mean_fps','strict_budget','worst_exact_frame','zero_rejected','nan_rejected','negative_rejected','device_gap_rejected','readback_hash_rejected','frame_count_rejected','paired_percent_change'],'no_actual_game_metrics':True}
def main():
 a=argparse.ArgumentParser(description=__doc__);a.add_argument('--model-only',action='store_true');a.add_argument('--manifest',type=pathlib.Path);a.add_argument('--expected-manifest-sha');x=a.parse_args();exact(P/'PERFORMANCE_BASELINE_PROTOCOL_RU.md',PROTO)
 if x.model_only:need(x.manifest is None and x.expected_manifest_sha is None,'no actual files in model mode');print(json.dumps(synthetic()));return
 need(x.manifest and x.expected_manifest_sha,'actual manifest and exact hash mandatory');print(json.dumps(actual(x.manifest,x.expected_manifest_sha),indent=2))
if __name__=='__main__':main()
