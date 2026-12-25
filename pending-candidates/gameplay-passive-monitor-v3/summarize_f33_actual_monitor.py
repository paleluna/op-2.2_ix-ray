"""Read-only concise F33 actual monitor summary; raw session/log preserved separately."""
import argparse,pathlib,json,csv,hashlib,collections,re,importlib.util
R=pathlib.Path(__file__).resolve().parents[2];P=pathlib.Path(__file__).resolve().parent
BASE=P/'P1_FULL33_BASELINE_RESOURCE_WARNINGS_SUMMARY.json';V3=P/'ixray_runtime_monitor.py'
H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def exact(p,h):
 assert p.is_file() and H(p)==h and p.stat().st_size>0,(p,'exact receipt mismatch')
 return p
def read(p):return json.loads(p.read_bytes())
def diff(a,b):
 return {k:int(a.get(k,0))-int(b.get(k,0)) for k in sorted(set(a)|set(b)) if a.get(k,0)!=b.get(k,0)}
def warnings(raw,patterns):
 lines=raw.decode('cp1251',errors='replace').splitlines();tags=collections.Counter();textures=collections.Counter();shaders=collections.Counter();catalog=collections.Counter();other=[]
 for i,l in enumerate(lines):
  tags.update(k for k,r in patterns if r.search(l))
  if 'texture not found' in l:
   q=next((re.search(r'(?:Bumpmap name|Detail texture name):\s*(.+)',a) for a in lines[i+1:i+4] if re.search(r'(?:Bumpmap name|Detail texture name):\s*(.+)',a)),None)
   if q:textures['textures/'+q.group(1).strip().lower().replace('\\','/')+'.dds']+=1
   else:other.append(f'line {i+1}: {l}')
  if 'Version conflict in shader' in l:shaders[l]+=1
  if 'SpawnManager: failed to spawn' in l:
   q=re.search(r'\[([^\]]+)\].*?gamedata\\(.+)$',l,re.I)
   if q:catalog[q.group(1)+'|'+q.group(2).replace('\\','/').lower()]+=1
   else:other.append(f'line {i+1}: {l}')
  if l.startswith('!') and re.search(r'atlas.*(invalid|bad|reject|failed)|profile.*(invalid|bad|reject|failed)',l,re.I):other.append(f'line {i+1}: {l}')
 return tags,textures,shaders,catalog,other
def main():
 a=argparse.ArgumentParser();a.add_argument('--case',required=True);a.add_argument('--phase',required=True);a.add_argument('--session',type=pathlib.Path,required=True)
 for n in ('native-log','phase-probe','official-run-status'):a.add_argument('--'+n,type=pathlib.Path,required=True);a.add_argument('--expected-'+n+'-sha',required=True)
 X=a.parse_args();assert re.fullmatch(r'F33-\d{2}',X.case)
 exact(BASE,'470d09f4dba96c2fb24738d0d2dbbbd13292bbb2751b8636e7d8a56e4bacccc3');exact(V3,'416c5a65505c226def0d0a560757902eaba4e32ef1fbb86214cf4b25d49f78a8')
 for n in ('native_log','phase_probe','official_run_status'):exact(getattr(X,n),getattr(X,'expected_'+n+'_sha'))
 S=X.session.resolve();assert S.is_relative_to((R/'.local/reports/runtime/gameplay-monitor').resolve()) and S.name.startswith('ixray-monitor-')
 session=read(S/'session.json');summary=read(S/'summary.json');run=read(X.official_run_status);pid=run['pid']
 assert session['pid']==pid and run['mode']==X.phase and run['natural_exit'] is True and run['remaining_engine_pids']==[] and summary['status']=='process_exited' and summary['exit_code']==0
 assert pathlib.Path(session['engine']).name.lower()=='xrengine.exe' and 'full33' in pathlib.Path(session['engine']).parent.name.lower()
 assert session['actual_fsltx_arg']==pathlib.Path(session['fsgame']).name
 assert pathlib.Path(summary['latest_log']).name==X.native_log.name and summary['latest_log_offset']==X.native_log.stat().st_size and not any(summary['unread_bytes'].values())
 with (S/'samples.csv').open(encoding='utf-8',newline='') as f:rows=list(csv.DictReader(f))
 assert rows and len(rows)==summary['samples'] and all(int(x['pid'])==pid for x in rows)
 cols={}
 for k in ('private_bytes','working_set_bytes','handles','threads'):
  v=[int(x[k]) for x in rows];cols[k]=[v[0],v[-1],min(v),max(v),v[-1]-v[0]]
 spec=importlib.util.spec_from_file_location('v3',V3);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
 raw=X.native_log.read_bytes();tags,texture,shader,catalog,other=warnings(raw,mod.PATTERNS)
 base=read(BASE)['actual_runs'][0]
 bd={'texture':diff(texture,base['texture_exact_request_counts']),'shader':diff(shader,base['shader_descriptor_version_conflict_counts']),'catalog':diff(catalog,collections.Counter(x['section']+'|'+x['path'] for x in base['spawn_catalog_warning_records']))}
 # Only true warning/error categories; save/load count may legitimately differ case to case.
 keys=('error','resource','fatal','lua','stack','authored_abort','fixture_probe')
 cd={k:int(tags.get(k,0))-int(base['V3_classifier_counts'].get(k,0)) for k in keys if tags.get(k,0)!=base['V3_classifier_counts'].get(k,0)}
 assert tags.get('authored_abort',0)==summary['authored_abort']['count']
 p=X.phase_probe.read_bytes().decode('cp1251',errors='replace')
 assert re.search(r'F33_CASE '+X.case+r'\b',p) or re.search(r'F33_ATLAS_REGISTRY case='+X.case+r'\b',p)
 markers=re.findall(r'F33_ATLAS_REGISTRY case='+X.case+r' phase=(\S+) frame=(\d+) profile=(\S+) path=(\S+) count=(\d+) rows=',p)
 atlas={name:sorted({int(z[4]) for z in markers if z[2]==name}) for name in sorted({z[2] for z in markers})}
 done=[l for l in p.splitlines() if l.startswith('P0_UI_DONE') or l.startswith('INCONCLUSIVE')]
 official=re.findall(rb'\[autotest\] frames=(\d+) errors=(\d+)',raw)
 assert len(official)==1 and b'[autotest] RESULT:' in raw
 new_names={k:[name for name,v in vals.items() if v>0 and name not in (base['texture_exact_request_counts'] if k=='texture' else base['shader_descriptor_version_conflict_counts'] if k=='shader' else {x['section']+'|'+x['path'] for x in base['spawn_catalog_warning_records']})] for k,vals in bd.items()}
 print(json.dumps({'case':X.case,'phase':X.phase,'pid':pid,'native_exit':run['exit_code'],'natural_exit':True,'native_frames':int(official[0][0]),'native_errors':int(official[0][1]),'monitor_samples':len(rows),'monitor_elapsed_s':float(rows[-1]['elapsed_s']),'zero_unread_bytes':True,'counter_order':['first','last','min','max','last_minus_first'],'counter_trends':cols,'new_warning_names':new_names,'baseline_warning_count_deltas':bd,'warning_category_count_deltas':cd,'other_atlas_or_unresolved_warnings':other,'authored_abort_count':int(tags.get('authored_abort',0)),'native_observer_markers':sum(raw.count(x) for x in (b'P1_WIDGET_UPDATE',b'A62E_NATIVE_RETURN')),'atlas_phase_count':len(markers),'actual_atlas_profiles_region_counts':atlas,'actual_fixture_terminal_markers':done,'native_log_sha256':H(X.native_log),'actual_probe_sha256':H(X.phase_probe),'actual_run_status_sha256':H(X.official_run_status),'monitor_session':str(S.relative_to(R)),'monitor_payload_sha256':{k:H(S/k) for k in ('session.json','summary.json','samples.csv','events.jsonl')},'warning_baseline_sha256':H(BASE),'scope':'Passive diagnostic, exact actual run only. Raw monitor/log retained. Visual/quest/custody and all33 acceptance separate. No optimization, no FPS/leak inference.'},indent=2))
if __name__=='__main__':main()
