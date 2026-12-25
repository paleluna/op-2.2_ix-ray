#!/usr/bin/env python3
"""Read-only aggregate of exact authored zero/OOB atlas native evidence, with visual scope separate."""
from pathlib import Path
import hashlib,json,re
R=Path(__file__).resolve().parents[2];Q=Path(__file__).resolve().parent;h=lambda b:hashlib.sha256(b).hexdigest();fh=lambda p:h(p.read_bytes());j=lambda p:json.loads(p.read_bytes())
def main():
 p=Q/'ORIGINAL_PROFILE_33_EXPECTED_NATIVE_MATRIX.json';assert fh(p)=='a2b544c1149d51fd3f0bc06517b44fddadb4ebf971c96d299b498d959cd70a8c';atlas={a['profile']:a['atlas'] for a in j(p)['profiles'] if a['kind']=='huds'};idx=Q/'FULL33_V3_ALL16_SOURCE_ONLY_FIXTURE_INDEX.json';assert fh(idx)=='26ab5d0170fe554cbaf73fc992b9f5ab75a359e8b18d2ffa3543224d6dc08d08';cases={a['case']:a['target_pair'][0] for a in j(idx)['cases']};special={name:{k:dict(rect=x['rect'],kind=kind) for kind,items in [('zero',a['zero_placeholders']),('positive_original_OOB',a['positive_out_of_bounds'])] for x in items for k in [x['id']]} for name,a in atlas.items() if a['zero_placeholders'] or a['positive_out_of_bounds']};assert sum(len(v) for v in special.values())==35 and sum(x['kind']=='zero' for v in special.values() for x in v.values())==34
 matrix=Q/'FULL33_ACTUAL_RUNTIME_MATRIX.jsonl';rows=[json.loads(l)for l in matrix.read_bytes().splitlines()];out=[];coverage={name:{} for name in special}
 for row in rows:
  if row.get('variant')!='V3' or row.get('event') not in ('ACTUAL_PHASE_PASS','ACTUAL_PHASE_PARTIAL_VISUAL'):continue
  case=row['case'];target=cases.get(case)
  if target not in special:continue
  probe=R/row['probe_archive']['path'];b=probe.read_bytes();assert h(b)==row['probe_archive']['sha256'];phase=row['phase'];visual=R/row['visual']['path'];assert fh(visual)==row['visual']['sha256'];v=j(visual);assert len(v['captures'])==(10 if phase=='warm' else 6)
  if phase=='cold':warm=R/f'.local/reports/runtime/wave29-full33-v3-{case.replace("-","").lower()}-warm-a01-evidence/op22_uiprofile_p0.probe';w=warm.read_bytes();assert b.startswith(w) and len(w)==row['warm_prefix_bytes'];b=b[len(w):]
  samples=[]
  for line in b.decode('ascii').splitlines():
   if not line.startswith('F33_ATLAS_REGISTRY') or f'profile={target} ' not in line:continue
   m=re.fullmatch(r'F33_ATLAS_REGISTRY case=(F33-\d\d) phase=(\w+) frame=(\d+) profile=(\w+) path=([^ ]+) count=(\d+) rows=(.+)',line);assert m;cid,ph,frame,pf,path,nn,data=m.groups();assert cid==case and pf==target and path==atlas[target]['actual_expected_unique'].lower();d={}
   for item in data.split(';'):
    k,q=item.split(':');assert k not in d;d[k]=[float(y)for y in q.split(',')]
   assert d==atlas[target]['all_original_rects'] and len(d)==int(nn);assert all(d[k]==x['rect'] for k,x in special[target].items());samples.append(dict(frame=int(frame),phase=ph,atlas_path=path,actual_special_rects={k:d[k] for k in special[target]}))
  assert samples and len(samples)==row['native_registry_profiles'][target];assert phase not in coverage[target];coverage[target][phase]={'native_exact':True,'visual_event':row['event']};out.append(dict(case=case,profile=target,phase=phase,visual_event=row['event'],visual_scope=v['scope'],visual_receipt=row['visual'],native_receipt=row['native'],probe_archive=row['probe_archive'],actual_target_observations=len(samples),actual_special_rows=len(samples)*len(special[target]),samples=samples))
 complete=[name for name,c in coverage.items() if set(c)=={'warm','cold'}];visual_complete=[name for name in complete if all(x['visual_event']=='ACTUAL_PHASE_PASS' for x in coverage[name].values())];ret=dict(status='ACTUAL_V3_NATIVE_ATLAS_EXCEPTION_EVIDENCE_WITH_VISUAL_SCOPE_SEPARATE',matrix_sha256=fh(matrix),matrix_source_sha256=fh(p),native_exact_distinct_slots_both_phases=sum(len(special[x])for x in complete),fully_visual_verified_distinct_slots_both_phases=sum(len(special[x])for x in visual_complete),native_exact_individual_observations=sum(x['actual_special_rows']for x in out),expected_total_distinct_slots=35,expected_zero_slots=34,expected_positive_original_OOB_slots=1,remaining_native_cases=sorted(set(special)-set(complete)),partial_visual_cases=sorted(set(complete)-set(visual_complete)),coverage=coverage,actual_phases=out,scope='Actual exact registry paths and serialized rects incl native zero-size/OOB, no fallback/clamp. Visual receipt scope separate; does not prove all game states, actual old positive contact or full normal qualification.')
 print(json.dumps(ret,ensure_ascii=True,indent=2))
if __name__=='__main__':main()
