#!/usr/bin/env python3
"""Pure in-memory model of v137 field insertion against exact prior actual v136 bytes; not runtime."""
from pathlib import Path
import argparse, importlib.util, struct, json
s=importlib.util.spec_from_file_location('fixture',Path(__file__).with_name('v137_runtime_fixture.py'));f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
a=argparse.ArgumentParser();a.add_argument('--repo',type=Path,required=True);a.add_argument('--game-root',type=Path,required=True);x=a.parse_args();d=x.game_root;seed=d/'_appdata_ixray_exo_exos04/savedgames/op22_exo_exos04.scop';digest,env,rows=f.records(x.repo,seed,d/'bin_ixray_wave12/lzo2.dll',136);f.require(digest==f.SEED_SHA,'not exact previously verified v136 input');proof=[]
for id,rad in ((1287,.0125),(1473,0),(1369,-.0075)):
 row=rows[id];p=f.base_visual(row['state']);cond=p.p;p.take('f');n=p.take('I')
 for _ in range(n):p.z()
 p.take('Bf');pos=p.p;new=row['state'][:pos]+struct.pack('<f',rad)+row['state'][pos:];new=new[:cond]+struct.pack('<f',.61 if id==1369 else f.item(row)['condition'])+new[cond+4:];r={**row,'version':137,'state':new,'state_sha':f.sha(new)};q=f.item(r);f.require(f.close(q['radiation'],rad),'signed field not exact');f.require(q['mass_flag']==f.item(row)['mass_flag'] and f.close(q['weight'],f.item(row)['weight']),'old mass changed');f.require(id!=1473 or q['q8']==105,'Exo subclass alignment drift');f.require(id!=1369 or f.close(q['condition'],.61),'condition parsing mismatch');
 for corrupt in (new+b'\x00',new[:pos]+new[pos+4:]):
  try:
   bad=f.item({**r,'state':corrupt});f.require(f.close(bad['radiation'],rad) and (id!=1473 or (bad['battery_section']=='akkumulytor' and bad['q8']==105)),'semantic field boundary mismatch');raise AssertionError('malformed field accepted')
  except ValueError:pass
 proof.append({'id':id,'signed_radiation':rad,'radiation_read':q['radiation'],'condition_read':q['condition'],'mass_read':q['weight'],'battery_q8':q.get('q8'),'malformed_trailing_and_missing_rejected':True})
print(json.dumps({'status':'PASS_OFFLINE_MODEL_ONLY','immutable_actual_v136_sha':digest,'cases':proof},indent=2))

