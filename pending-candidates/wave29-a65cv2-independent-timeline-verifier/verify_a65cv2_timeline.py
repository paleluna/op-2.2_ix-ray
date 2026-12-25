#!/usr/bin/env python3
"""Independent raw fictional game radiation timing verifier; no writes or engine control."""
import argparse,csv,hashlib,io,json,math,re,struct,subprocess,sys
from pathlib import Path
H=lambda b:hashlib.sha256(b).hexdigest()
F=lambda x:struct.unpack('<f',struct.pack('<f',x))[0]
def need(ok,msg):
 if not ok: raise ValueError(msg)
def checked(p,sha):
 b=p.read_bytes();need(H(b)==sha,'hash mismatch '+str(p));return b
def fit(rows,decay):
 need(3<=len(rows)<=512 and math.isfinite(decay),'timing count/decay')
 states=[(F(ms/1000),0.,0.,rows[0]['rad'],0,0,0.,0.,0.,0.) for ms in range(101)]
 for i,(s,n) in enumerate(zip(rows,rows[1:]),1):
  dt=F(s['dt']);src=F(s['source']);tol=2e-6+i*1e-8;nexts={}
  need(0<=dt<=1.5 and all(math.isfinite(x) for x in (dt,src,s['rad'],n['rad'])),'invalid timing')
  for acc,pending,ptime,r,pc,nc,pt,nt,ds,err in states:
   dec=F(F(decay)*dt) if r>0 else 0.
   nr=max(0.,min(1.,F(r+F(pending-dec))));error=abs(nr-n['rad'])
   if error>tol:continue
   pc2=pc+int(pending>0);nc2=nc+int(pending<0);pt2=pt+(ptime if pending>0 else 0);nt2=nt+(ptime if pending<0 else 0)
   options=[]
   if acc<F(.1)+5e-8:options.append((F(acc+dt),0.,0.))
   if acc>=F(.1)-5e-8:options.append((0.,F(acc*src),acc if src else 0.))
   for a,p,t in options:
    q=(a,p,t,nr,pc2,nc2,pt2,nt2,ds+dec,max(err,error))
    key=tuple(round(x,10) if isinstance(x,float) else x for x in q[:-1])
    nexts.setdefault(key,q)
  need(0<len(nexts)<=512,'no bounded native timing fit at sample '+str(i));states=list(nexts.values())
 def rg(k):return [min(s[k] for s in states),max(s[k] for s in states)]
 return {'solutions':len(states),'min_positive_impulses':min(s[4] for s in states),'min_negative_impulses':min(s[5] for s in states),'positive_applied_game_seconds_range':rg(6),'negative_applied_game_seconds_range':rg(7),'natural_decay_delta_range':rg(8),'max_abs_model_error':max(s[9] for s in states),'tolerance':2e-6+(len(rows)-1)*1e-8}
def fields(line):
 return dict(re.findall(r'(\w+)=([^\s]+)',line))
def native_rows(txt):
 records=[]
 for line in txt.splitlines():
  if not line.startswith('A65CV2_TIMING '):continue
  t=fields(line);need(set(t)=={'n','frame','wall_ms','dt','rad','pos','neg','source','owned','phase','after'},'timing field set')
  r={k:int(t[k]) for k in ('n','frame','wall_ms','owned')};r.update({k:float(t[k]) for k in ('dt','rad','pos','neg','source')});r.update({k:t[k] for k in ('phase','after')})
  need(r['n']==len(records)+1 and 0<=r['rad']<.12 and 0<=r['dt']<=1.5 and 1<=r['owned']<=64,'timing order/range')
  need(all(math.isfinite(r[k]) for k in ('dt','rad','pos','neg','source')) and abs(r['source']-r['pos']-r['neg'])<1e-8,'source arithmetic')
  expected={'zero':(0,0),'positive':(.0035,0),'negative':(0,-.0025)}
  need(r['after'] in expected and r['phase'] in expected and all(abs(r[k]-v)<1e-8 for k,v in zip(('pos','neg'),expected[r['after']])),'actual authored fixture source mismatch')
  if records:
   prev=records[-1];need(r['frame']>=prev['frame'] and r['wall_ms']>=prev['wall_ms'] and r['phase']==prev['after'] and r['owned']==prev['owned'],'timing continuity/ownership')
  records.append(r)
 return records
def verify_trace(txt):
 need(txt.count('SIGNED_EXPOSURE_PASS reason=both_signed_native_actor_effects sources_zeroed=true no_save=true no_actor_setters=true')==1,'actual signed/cleanup success absent')
 need('SIGNED_EXPOSURE_PARTIAL' not in txt and 'NATIVE_VICTIM_HIT' not in txt and 'A65CV2_CADENCE_PARTIAL' not in txt,'actual safety/cadence failure')
 for marker in ('A65C_NATIVE_OUTSIDE_WATCHDOG actual=0 original_250ms_cadence=true','GENUINE_MEDKIT_NATIVE_CONSUMED','GENUINE_MEDKIT_STABLE','HEALTHY_NATIVE_GATE_PASS','DEFAULT_ZERO_RUCK_PASS actual_raw_typed_client=true','ACTUAL_POSITIVE_NATIVE_ITEM_SET value=.0035 raw_typed_client=true','ACTUAL_NEGATIVE_NATIVE_ITEM_SET value=-.0025 raw_typed_client=true','CLEANUP_ORDINARY_TEST_ITEMS created=2 exact_zero_readback=2 no_save=true'):
  need(txt.count(marker)==1,'missing/duplicate '+marker)
 med=fields(next(x for x in txt.splitlines() if x.startswith('GENUINE_MEDKIT_NATIVE_CONSUMED ')));need({int(med['id']),int(med['remaining_id'])}=={46344,46848} and med['absent_inventory']==med['absent_server']==med['no_actor_setters']=='true','medkit actual provenance');need(.285<=float(med['delta'])<=.325 and float(med['actor_hp_after'])>.52 and abs(float(med['actor_hp_after'])-float(med['actor_hp_before'])-float(med['delta']))<1e-5,'native medkit delta')
 rows=native_rows(txt);need(3<=len(rows)<=512 and rows[0]['phase']==rows[0]['after']=='zero' and rows[0]['rad']==0,'zero start')
 ws=[fields(x) for x in txt.splitlines() if x.startswith('EXPOSURE_WINDOW ')];claims=[fields(x) for x in txt.splitlines() if x.startswith('A65CV2_CADENCE_FIT ')]
 need([w['phase'] for w in ws]==[w['phase'] for w in claims]==['zero','positive','negative'],'three windows/model claims')
 idx=[int(c['samples'])-1 for c in claims];need(0<idx[0]<idx[1]<idx[2]==len(rows)-1,'model endpoint indexing')
 transitions=[(i,r['phase'],r['after']) for i,r in enumerate(rows) if r['phase']!=r['after']]
 need(transitions==[(idx[0],'zero','positive'),(idx[1],'positive','negative')],'exact actual phase transitions')
 out=[]
 for k,(w,c,e) in enumerate(zip(ws,claims,idx)):
  a=0 if k==0 else idx[k-1];start,end=rows[a],rows[e]
  dt=sum(r['dt'] for r in rows[a+1:e+1]);wall=(end['wall_ms']-start['wall_ms'])/1000;dr=end['rad']-start['rad']
  need(8<=float(w['game_seconds'])<=16 and abs(dt-float(w['game_seconds']))<2e-5 and abs(wall-float(w['wall_seconds']))<2e-6,'actual time mismatch')
  need(abs(dr-float(w['delta']))<2e-7 and abs(start['rad']-float(w['start_rad']))<2e-7 and abs(end['rad']-float(w['end_rad']))<2e-7 and abs(dr/dt-float(w['rate']))<2e-7,'actual observed window mismatch')
  need(float(w['hp_before'])>.5 and float(w['hp_after'])>.5 and abs(float(c['authored_decay'])-.0001)<1e-10,'actual original safety / decay')
  f=fit(rows[:e+1],.0001);tol=f['tolerance']
  need(abs(float(c['tolerance'])-tol)<1e-10 and float(c['max_error'])<=float(c['tolerance']),'native model claim tolerance')
  need((k==0 and abs(dr)<=tol and abs(float(w['rate']))<=.0008) or (k==1 and dr>tol and f['min_positive_impulses']>=2 and int(c['min_positive_impulses'])>=2) or (k==2 and dr<-tol and f['min_negative_impulses']>=2 and int(c['min_negative_impulses'])>=2),'actual signed response / independent cadence fit')
  out.append({'phase':w['phase'],'game_seconds':dt,'wall_seconds':wall,'actual_delta':dr,'actual_rate':dr/dt,'native_model_claim':c,'independent_float32_model':f})
 return {'sample_count':len(rows),'windows':out,'medkit':med,'scope':'Same actual disposable in-game item IDs and signed ordinary inventory native condition effect; no broad story or save/load proof.'}
def model_test():
 for variable in (False,True):
  rows=[];acc=pending=rad=0.
  for i in range(151):
   dt=F([.05,.08,.17,.12,.19,.09][i%6] if variable else .16);src=F(0 if i<50 else .0035 if i<100 else -.0025)
   rows.append({'dt':dt,'rad':rad,'source':src})
   rad=max(0.,F(rad+F(pending-(F(F(.0001)*dt) if rad>0 else 0.))))
   if acc<F(.1):acc=F(acc+dt);pending=0.
   else:pending=F(acc*src);acc=0.
  r=fit(rows,.0001);need(r['min_positive_impulses']>=2 and r['min_negative_impulses']>=2,'model positive/negative')
  corrupted=[dict(x) for x in rows];corrupted[85]['rad']+=.001
  try:fit(corrupted,.0001)
  except ValueError:pass
  else:raise ValueError('tamper accepted')
 return {'status':'PASS independent float32 cadence models fixed+variable and corrupt rejection'}
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--model-only',action='store_true');p.add_argument('--game-root',type=Path);p.add_argument('--final-manifest',type=Path)
 for k in ('final-manifest','probe','autopause','log','csv','status'):p.add_argument('--expected-'+k+'-sha')
 p.add_argument('--status',type=Path);p.add_argument('--log',type=Path);a=p.parse_args()
 if a.model_only:print(json.dumps(model_test()));return
 need(all((a.game_root,a.final_manifest,a.status,a.log,a.expected_final_manifest_sha,a.expected_probe_sha,a.expected_autopause_sha,a.expected_log_sha,a.expected_csv_sha,a.expected_status_sha)),'actual evidence arguments required')
 m=json.loads(checked(a.final_manifest,a.expected_final_manifest_sha));need(m['source_A65c_manifest_sha256']=='cb6f7b64634f0e21130a9c488902e46ed9b3357880134c881f80965cb2ffe839' and m['target_aliases']['app']=='_appdata_ixray_wave29_radiationprobe_a65cv2' and m.get('bin'),'actual manifest alias/bin')
 dev=a.game_root.resolve(strict=True);app=dev/m['target_aliases']['app'];probe=app/'op22_ordinary_radiation_a37.probe';pause=app/'op22_a37_autopause.probe';csvp=app/'logs/autotest.csv'
 need(a.log.resolve().parent==csvp.parent.resolve(),'exact isolated native log')
 txt=checked(probe,a.expected_probe_sha).decode('utf-8');ap=checked(pause,a.expected_autopause_sha).decode('utf-8')
 need(ap.count('AUTOPAUSE_REAL_RESUME_PASS')==1,'actual original autopause')
 log=checked(a.log,a.expected_log_sha).decode('utf-8',errors='replace');need(re.search(r'\[autotest\] frames=300 errors=0',log) and '[autotest] RESULT: PASS' in log,'native official result')
 need(not re.search(r'FATAL ERROR|Unknown command: crash|LUA error',log,re.I),'actual fatal/abort/Lua error')
 rr=list(csv.DictReader(io.StringIO(checked(csvp,a.expected_csv_sha).decode('utf-8-sig'))));need([int(x['frame']) for x in rr]==list(range(300)),'native exact official frames CSV')
 st=json.loads(checked(a.status,a.expected_status_sha));need(st['exit_code']==0 and st['natural_exit'] is True and st['source_seed_sha256']==st['copy_seed_sha256']==m['seed']['sha256'] and not st['remaining_engine_pids'],'native terminal/seed receipt')
 saves=list((app/'savedgames').glob('*.scop'));need(len(saves)==1 and saves[0].name==m['seed']['name'] and H(saves[0].read_bytes())==m['seed']['sha256'],'sole exact unchanged copied game seed')
 orig=dev/'_appdata_ixray_wave20_globalwnd_a04/savedgames/12334.scop';need(H(orig.read_bytes())==m['seed']['sha256'],'original seed mutated')
 strict=a.final_manifest.parent/'verify_a37.py';need(H(strict.read_bytes())==m['verification']['sha256'],'exact existing native raw seed verifier');seed=json.loads(subprocess.check_output([sys.executable,'-B',str(strict),'--game-root',str(dev),'--seed-only'],encoding='utf-8'))
 o=verify_trace(txt);o.update({'status':'PASS actual independent signed native timing and medkit','native':{'pid':st['pid'],'exit':0,'frames':300,'errors':0,'natural_exit':True},'source_seed_raw':seed,'exact_final_manifest_sha256':a.expected_final_manifest_sha,'probe_sha256':a.expected_probe_sha,'autopause_sha256':a.expected_autopause_sha,'log_sha256':a.expected_log_sha,'csv_sha256':a.expected_csv_sha,'status_sha256':a.expected_status_sha})
 print(json.dumps(o,indent=2,ensure_ascii=True))
if __name__=='__main__':main()
