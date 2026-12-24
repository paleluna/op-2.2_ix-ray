#!/usr/bin/env python3
"""Read immutable report93 seed and independently hash/validate report94 native log; output portable citations only."""
from pathlib import Path
import argparse, importlib.util, hashlib, json, math

def require(ok,msg):
 if not ok: raise ValueError(msg)
sha=lambda b:hashlib.sha256(b).hexdigest()
SEED='5f0bb4dee73b1983a7db15bf998aa2f181200be44c989951dc44e064082f81e2'
LOG='7922eb0d3179ef4230907cc451ccb0adc49622afa4438d704414ef8f2fcaa72b'

def main():
 p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--seed',type=Path,required=True);p.add_argument('--lzo',type=Path,required=True);p.add_argument('--log',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();r=a.repo
 sp=importlib.util.spec_from_file_location('fixture',r/'pending-candidates/wave13-v137-runtime/retry-a02/v137_runtime_fixture.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);h,env,rows=m.records(r,a.seed,a.lzo,137);require(h==SEED and env['objects']==32844,'wrong seed')
 p93=r/'docs/RUNTIME_TEST_93_WAVE14_LEGACY_HUD_CONDITION_NATIVE_HEAL_QUICKSAVE_PASS.json';p94=r/'docs/RUNTIME_TEST_94_WAVE14_NATIVE_CHARGER_QUIT_ATLAS_PASS_CONTAINER_SAFETY_ABORT.json';f=json.loads(p94.read_text());log=a.log.read_bytes();require(sha(log)==LOG and len(log)==37860,'wrong native log');require(f['immutable_ix_seed_sha256']==SEED,'report seed mismatch');require(f['artifacts'][next(k for k in f['artifacts'] if k.endswith('.log'))]['sha256']==LOG,'report log mismatch')
 dogs=[38144,38145,38148];rats=[38943,38944,38945];targets=[635,6090];details={}
 for i in dogs+rats+targets:
  row=rows[i];d={'id':i,'section':row['section'],'name':row['name'],'state_sha256':row['state_sha']}
  if i in dogs+rats:
   require(row['name']==row['section']+str(i),'owner identity mismatch');q=m.base_visual(row['state']);q.take('BBBf');n=q.take('I');require(n<=4096,'invalid out dynamic vector');ov=[q.take('H') for _ in range(n)];n=q.take('I');require(n<=4096,'invalid in dynamic vector');iv=[q.take('H') for _ in range(n)];require(not ov and iv==([635] if i in dogs else [6090]),'unexpected immutable vector');d.update(out=ov,**{'in':iv})
  details[str(i)]=d
 require(details['635']['name']=='amk_zone_zavesa_average0635' and details['6090']['name']=='esc_zone_radioactive_weak','target identity mismatch')
 lines=log.decode('cp1251',errors='replace').splitlines();matches=[{'line':i,'text':s}for i,s in enumerate(lines,1) if '[OP22 RESTRICTOR]' in s];expected={570:'release id=635 name=amk_zone_zavesa_average0635 removed dynamic refs owners=3 out=0 in=3',667:'creature=38148 name=dog_weak38148 authoritative online dynamic refs replace queued spawn snapshot out=0->0 in=1->0',680:'creature=38144 name=dog_weak38144 authoritative online dynamic refs replace queued spawn snapshot out=0->0 in=1->0',681:'creature=38145 name=dog_weak38145 authoritative online dynamic refs replace queued spawn snapshot out=0->0 in=1->0'}
 require({x['line'] for x in matches}==set(expected),'unexpected native restriction diagnostics');require(all(x['text']=='~ [OP22 RESTRICTOR] '+expected[x['line']] for x in matches),'log marker mismatch');require(not any('missing_dynamic_id=' in s for s in lines),'unexpected missing runtime ID marker')
 envmod=m.load('save_envelope',r/'tests/audit_save_envelope.py');raw=envmod.decode(a.seed.read_bytes(),envmod.decoder(a.lzo));offset,n=envmod.chunks(raw)[2];q=m.Packet(raw[offset:offset+n]);count=q.take('I');positions={}
 for _ in range(count):
  size=q.take('H');sp=q.b[q.p:q.p+size];q.skip(size);q.skip(q.take('H'));p=m.Packet(sp);p.take('H');p.z();p.z();p.skip(2);pos=p.take('3f');p.skip(12);resp,i,parent=p.take('3H');positions[i]=pos
 for i in dogs+rats+targets:details[str(i)]['seed_position']=positions[i];details[str(i)]['seed_distance_from_actor_m']=math.dist(positions[0],positions[i])
 out={'status':'ACTUAL_WAVE14_AUTHORITATIVE_QUEUED_CLIENT_RESTRICTIONS_635_PASS','scope':'one actual report94 load of immutable report93 fresh IX v137 seed; three exact transient owner replacements. No post-test save, current unrelated valid client vectors not observed, no general online/offline or cross-level claim.','graph_linkable_source_reports':[{'file':p93.name,'sha256':sha(p93.read_bytes())},{'file':p94.name,'sha256':sha(p94.read_bytes())}], 'seed_sha256':SEED,'seed_objects':env['objects'],'log_sha256':LOG,'log_bytes':len(log),'native_log_citations':matches,'missing_dynamic_id_count':0,'raw_seed_records':details,'actor_seed_position':positions[0],'health_telemetry_scope':{'observed_native_loaded_hp':0.40375691652298,'log_line_loaded_health':720,'log_line_safety_abort':766,'final_exact_hp_not_logged':True,'damage_source_unproven':True,'plausible_hazard_only':'rat_strong38943 and rat_weak38945 initially within 26m in raw seed; report89 actually observed rat_weak38945 within 30m. A seed position is not a report94 live attack. No positive test sample was spawned.'},'new_save_claimed':False}
 require(sha(a.seed.read_bytes())==SEED and sha(a.log.read_bytes())==LOG,'unexpected artifact mutation');a.output.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'status':out['status'],'log':LOG,'cited_lines':list(expected),'raw_seed_records':len(details),'output_sha256':sha(a.output.read_bytes())},indent=2))
if __name__=='__main__':main()
