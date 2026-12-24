#!/usr/bin/env python3
"""Independent actual report93 -> report116 native v137 restriction-save evidence. Read-only unless explicit repo JSON evidence output is requested."""
from pathlib import Path
import argparse,collections,hashlib,importlib.util,json,re
SHA=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
SEED='5f0bb4dee73b1983a7db15bf998aa2f181200be44c989951dc44e064082f81e2'
OUT='513885d7ee0edd8daebfe52eebe46ba96ea25ebe7b8d98359d373c389293849a'
P93='d11421a8386264033838afced507ff8e03570353692e774297460ea96df294df'
P116='f73a93237c1a3bbf13a6bfa225dca97b7054d2ed677663903fb8e04abf627a92'
PREFIX=('dog_','tushkano_','boar_','flesh_','pseudodog_','bloodsucker_','snork_','burer_','chimera_','controller_','poltergeist_','giant_','rat_')
DOGS=(38144,38145,38148);RATS=(38943,38944,38945);NEW=(6330,6331,6332,6336,6338,38946)
def req(ok,msg):
 if not ok: raise ValueError(msg)
def readnative(m,repo,path,lzo,expected):
 h,env,rows=m.records(repo,path,lzo,137);req(h==expected,'unexpected sealed save hash');owners={};refs=[];spec=[];counts=collections.Counter()
 for i,row in rows.items():
  if not row['section'].startswith(PREFIX):continue
  q=m.base_visual(row['state']);health=q.take('BBBf')[-1];n=q.take('I');req(n<=4096,'invalid out-vector');ov=[q.take('H') for _ in range(n)];n=q.take('I');req(n<=4096,'invalid in-vector');iv=[q.take('H') for _ in range(n)];q.skip(10);sout=q.z();sin=q.z();q.skip(3);anim=q.z();flags,source=q.take('BH');counts[row['section']]+=1
  owners[i]={'id':i,'section':row['section'],'name':row['name'],'health':health,'state_sha':row['state_sha'],'out':ov,'in':iv,'static_out':sout,'static_in':sin}
  for kind,vector in [('out',ov),('in',iv)]:
   for target in vector:
    req(target in rows,'dangling actual dynamic restriction ID');tar=rows[target];refs.append({'owner':i,'owner_name':row['name'],'kind':kind,'target':target,'target_section':tar['section'],'target_name':tar['name'],'target_state_sha':tar['state_sha']})
  if flags&4:
   low,root,*bbox,c=q.take('QH6fH');req(0<=c<=128,'invalid skeleton count');high=q.take('Q') if c>64 else None;enabled=[q.take('8B')[-1] for _ in range(c)];req(all(v in (0,1) for v in enabled) and bool(q.rest()),'invalid native recorded bone boundary');spec.append({'id':i,'name':row['name'],'bones':c,'disabled':enabled.count(0),'highmask':high})
 def target(i):return None if i not in rows else {k:rows[i][k] for k in ('id','section','name','state_sha')}
 return {'save_sha':h,'objects':env['objects'],'bounded_creatures':sum(counts.values()),'dynamic_ref_count':len(refs),'dangle_count':0,'raw_refs':refs,'selected_owners':{str(i):owners.get(i)for i in DOGS+RATS+NEW},'targets':{str(i):target(i)for i in (635,6090,1763,1909)},'saved_skeletons':len(spec),'max_bones':max(x['bones']for x in spec),'over64':[x for x in spec if x['bones']>64]}
def pairset(x):return {(r['owner'],r['kind'],r['target']) for r in x['raw_refs']}
def exactlog(path,expected_hash,expected):
 req(SHA(path)==expected_hash,'native log hash changed');lines=path.read_text(encoding='cp1251',errors='replace').splitlines();marks={i:s for i,s in enumerate(lines,1)if '[OP22 RESTRICTOR]' in s};req(marks==expected,'native release marker mismatch');req(not any('missing_dynamic_id=' in s or 'FATAL ERROR'==s or '[LUA] Error:' in s for s in lines),'actual native missing reference/error');return {'sha':expected_hash,'restriction_markers':[{'line':i,'text':s}for i,s in marks.items()],'native_load_and_save_markers':[{'line':i,'text':s}for i,s in enumerate(lines,1)if ' is successfully loaded' in s or 'objects are successfully saved' in s],'missing_dynamic_id_count':0}
def main():
 p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--game-root',type=Path,required=True);p.add_argument('--output',type=Path);a=p.parse_args();r=a.repo.resolve(strict=True);d=a.game_root.resolve(strict=True);req(d.name.lower().endswith(' dev'),'DEV only');p93=r/'docs/RUNTIME_TEST_93_WAVE14_LEGACY_HUD_CONDITION_NATIVE_HEAL_QUICKSAVE_PASS.json';p116=r/'docs/RUNTIME_TEST_116_WAVE15_PRERANDOM_RING_NATIVE_SAVE_RELOAD_PASS.json';req(SHA(p93)==P93 and SHA(p116)==P116,'sealed source report changed');j=json.loads(p116.read_text());req(j['status']=='ACTUAL_NATIVE_QUEUE_CREATE_SAVE_RELOAD_PASS' and j['source_raw_tables']['save_sha']==SEED and j['actual_saved_raw_tables']['save_sha']==OUT,'report116 source/output identity mismatch');lzo=d/'bin_ixray_wave15/lzo2.dll';req(SHA(lzo)=='98d9c51e17402c8b0c04b91d0879915f92fc4f15bb6f9dade1c666f8153eec8b','native decoder hash changed');schema=d/'gamedata/scripts/m_netpk.script';req(SHA(schema)=='81d29909fbecdc6cabee0b20006425def4c6f7bbe6e2e3dfb957a5d9aa016a3a','schema changed')
 sp=importlib.util.spec_from_file_location('registry',r/'pending-candidates/wave13-v137-runtime/retry-a02/v137_runtime_fixture.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);source=r/'.local/agent-staging/actor-events/wave14-heal15/healthy_firstquest.scop';output=d/'_appdata_ixray_prerandom_q1501/savedgames/op22_prerandom_q1501_out.scop';before=readnative(m,r,source,lzo,SEED);after=readnative(m,r,output,lzo,OUT)
 req(before['objects']==32844 and after['objects']==32843 and before['bounded_creatures']==after['bounded_creatures']==448 and before['dynamic_ref_count']==6 and after['dynamic_ref_count']==10,'actual specimen scope changed')
 req(pairset(before)=={(i,'in',635)for i in DOGS}|{(i,'in',6090)for i in RATS},'unexpected original vectors')
 req(pairset(after)=={(i,'in',6090)for i in RATS}|{(i,'in',1909)for i in NEW}|{(38946,'in',1763)},'unexpected saved vectors')
 req(before['targets']['635']['name']=='amk_zone_zavesa_average0635' and after['targets']['635'] is None,'released 635 still registered or source mismatch');req(before['targets']['6090']==after['targets']['6090'] and after['targets']['6090']['name']=='esc_zone_radioactive_weak','unrelated native valid restriction changed')
 for i in DOGS+RATS:
  x,y=before['selected_owners'][str(i)],after['selected_owners'][str(i)];req(x['section']==y['section'] and x['name']==y['name']==x['section']+str(i) and x['health']==y['health']==1.0 and x['static_out']==y['static_out']==x['static_in']==y['static_in']=='','owner replaced, condition or base reference changed')
 for i in NEW:req(after['selected_owners'][str(i)]['health']==1.0,'new cleanup subject not living')
 req(before['saved_skeletons']==after['saved_skeletons']==29 and before['max_bones']==after['max_bones']==15 and not before['over64'] and not after['over64'],'unexpected actual skeleton bound')
 prefix='~ [OP22 RESTRICTOR] ';create={570:'release id=635 name=amk_zone_zavesa_average0635 removed dynamic refs owners=3 out=0 in=3',667:'creature=38148 name=dog_weak38148 authoritative online dynamic refs replace queued spawn snapshot out=0->0 in=1->0',680:'creature=38144 name=dog_weak38144 authoritative online dynamic refs replace queued spawn snapshot out=0->0 in=1->0',681:'creature=38145 name=dog_weak38145 authoritative online dynamic refs replace queued spawn snapshot out=0->0 in=1->0'}
 reload={573:'release id=1763 name=amk_zone_zavesa_strong1763 removed dynamic refs owners=1 out=0 in=1',574:'release id=1909 name=amk_zone_smallrain_strong1909 removed dynamic refs owners=6 out=0 in=6'}
 for line,i in [(677,6332),(680,6336),(683,6338),(684,6330),(685,6331),(687,38946)]:
  x=after['selected_owners'][str(i)];reload[line]=f"creature={i} name={x['name']} authoritative online dynamic refs replace queued spawn snapshot out=0->0 in={len(x['in'])}->0"
 folder=r/'.local/reports/runtime';logs={}
 for mode,matches in [('create',create),('reload',reload)]:
  key=j['native_'+mode+'_runner'];runner=folder/f'wave15-queue-q1501-{mode}.json';log=folder/f'wave15-queue-q1501-{mode}.log';req(SHA(runner)==key['runner_sha'] and key['native_runner_exit']==0,'runner identity not sealed');rr=json.loads(runner.read_text(encoding='utf-8-sig'));req(rr['exit_code']==0 and not rr['fatal_fields'] and not rr['stack'] and not rr['callbacks'] and not rr['dltx_errors'],'native run errors');logs[mode]=exactlog(log,key['log_sha'],{k:prefix+v for k,v in matches.items()});logs[mode]['runner_sha']=key['runner_sha']
 req(any('op22_prerandom_q1501_seed is successfully loaded' in x['text']for x in logs['create']['native_load_and_save_markers']) and any('32843 objects are successfully saved' in x['text']for x in logs['create']['native_load_and_save_markers']) and any('op22_prerandom_q1501_out is successfully loaded' in x['text']for x in logs['reload']['native_load_and_save_markers']),'actual load/save markers missing')
 req(SHA(source)==SEED and SHA(output)==OUT and SHA(schema)=='81d29909fbecdc6cabee0b20006425def4c6f7bbe6e2e3dfb957a5d9aa016a3a','immutable source/save/schema changed')
 result={'status':'ACTUAL_WAVE15_NATIVE_REFERENCE_RELEASE_SAVE_RELOAD_SCOPED_PASS','scope':'actual immutable report93 canonical native seed and report116 exact Wave15 legitimate save/reload fixture. Native release 635 removed three matching owner references and target, saved raw unrelated rats retain valid 6090 exact target. On reload native release of 1763/1909 clears seven references in six matched client owners. Zero missing IDs in bounded raw corpus and logs. No new runtime or source/live change. Raw output is pre-reload, no post-reload save/client surviving valid vector readback/offline-online claim.','reports':{p93.name:P93,p116.name:P116},'schema_sha':SHA(schema),'stage_sha':j['native_stage']['stage_sha'],'verified_sha':j['native_stage']['verified_sha'],'native_chain_sha':j['native_stage']['chain_sha'],'before':before,'after':after,'native_logs':logs,'remaining_gaps':['actual valid client dynamic restriction readback on same surviving identity across natural offline then online transitions','actual 65+ bone native specimen not encountered in 29 saved skeletons from either seed','ordinary signed actor radiation strict safety >=30m still inconclusive after report107, use independent genuinely safe seed','unobserved native satiety power below cap/starvation/bleeding/harmfalse cases from report115'],'no_game_launch_or_live_mutation':True}
 if a.output:
  q=a.output.resolve();req(q.is_relative_to(r/'pending-candidates/wave15-cse-skeleton') and not q.exists(),'new evidence output only');q.write_text(json.dumps(result,indent=2)+'\n');print('evidence_sha',SHA(q))
 print(json.dumps({k:result[k]for k in ('status','scope','remaining_gaps')},indent=2))
if __name__=='__main__':main()