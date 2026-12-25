#!/usr/bin/env python3
"""Read-only quickslot one-medkit native raw comparator. Actual test is separate; never stages, runs, or modifies game state."""
from pathlib import Path
import argparse,copy,hashlib,importlib.util,json,math,os,re,struct
R=Path(__file__).resolve().parents[2];D=Path('C:/project/\u041e\u041f-2.2. dev')
QDR=R/'pending-candidates/wave29-native-quickdrag-runtime-source-a02/verify_quickdrag.py';QDR_SHA='34b6b523fbe8f18be34c7435c8bbe1ff721230874ab9d7e73c44d134b0d9375a'
WARM_COLD_REAL=D/'_appdata_ixray_wave29_quickdrag_cold_a01/savedgames/quickdrag_cold_roundtrip.scop'
APP=D/'_appdata_ixray_wave29_quickuse_a01';INPUT=APP/'savedgames/quickuse_seed.scop';POST=APP/'savedgames/quickuse_after.scop'
MED={46344,46848};EXREF=['medkit','bandage','energy_drink','beer_a',None]
def req(x,msg):
 if not x:raise ValueError(msg)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
req(sha(QDR)==QDR_SHA,'Quickdrag verifier exact source mismatch')
spec=importlib.util.spec_from_file_location('quickdrag',QDR);qd=importlib.util.module_from_spec(spec);spec.loader.exec_module(qd)
q=qd.p0.q;BASE=q.BASE

def snapshot(path,lzo,expected,missing=None):
 req(path.is_file() and re.fullmatch('[a-f0-9]{64}',expected) and sha(path)==expected,'native save absent or SHA mismatch')
 q.LZO=lzo;h,e,r,c=q.decode(path);req(h==expected,'raw changed')
 want={i:s for i,s in BASE.items() if i!=missing};own=q.owned(r);req(own==want,'actor ownership diff')
 if missing is not None:req(missing in MED and missing not in r and missing not in c,'consumed item still present native server/client')
 place={str(i):q.slot(c,i)['raw_hex'] for i in want}
 items={str(i):{'section':r[i]['section'],'raw':q.m.item(r[i]),'client':qd.edible_client(c[i])}for i in qd.ELIGIBLE if i!=missing}
 actor=r[0];req(actor['section']=='actor' and actor['id']==0 and len(actor['update'])>=6,'native actor update unavailable');hp=struct.unpack_from('<f',actor['update'],2)[0];req(math.isfinite(hp) and 0<hp<=1.001,'invalid genuine health')
 refs=qd.p0.refs(path,lzo);req(sha(path)==h,'save changed during native readback')
 return {'sha256':h,'bytes':path.stat().st_size,'object_count':e['objects'],'owned':{str(i):v for i,v in own.items()},'placement':place,'eligible':items,'quick':refs,'raw_actor_health':hp,'missing_server_and_client':missing}

def compare(seed,post,selected):
 req(selected in MED,'wrong actual selected ordinary medkit ID');sid=str(selected);want={k:v for k,v in seed['owned'].items()if k!=sid}
 req(seed['quick']['chunk_present'] and seed['quick']['refs']==EXREF and post['quick']==seed['quick'],'five precise serialized refs changed')
 req(post['owned']==want and sid not in post['eligible'] and post['missing_server_and_client']==selected,'not exactly selected native object removed')
 req(post['placement']=={k:v for k,v in seed['placement'].items()if k!=sid},'remaining physical placements changed')
 req(set(post['eligible'])==set(seed['eligible'])-{sid},'non-target eligible item set changed')
 for m in MED:
  x=seed['eligible'][str(m)]
  req(x['section']=='medkit' and x['client']['placement']&15==3 and x['client']['remaining_uses']==1 and abs(x['client']['condition']-1)<.00001,'preexisting useful medkit not exact one-portioned ruck item')
 for k,b in post['eligible'].items():
  a=seed['eligible'][k];req(a['section']==b['section'] and a['client']['placement']==b['client']['placement'] and a['client']['remaining_uses']==b['client']['remaining_uses'] and abs(a['client']['condition']-b['client']['condition'])<.00001,'other actual consumable changed')
  for key in ('condition','weight','radiation'):
   req(abs(a['raw'][key]-b['raw'][key])<.00001,'other actual CSE property changed')
  req(a['raw']['upgrades']==b['raw']['upgrades'] and a['raw']['mass_flag']==b['raw']['mass_flag'],'other actual CSE metadata changed')
 req(.30<=seed['raw_actor_health']<=.54 and .26<=post['raw_actor_health']-seed['raw_actor_health']<=.34,'raw actor health not consistent with one ordinary heal; live need/effect still required')
 return {'consumed_id':selected,'other_medkit':next(iter(MED-{selected})),'refs_unchanged':True,'remaining_original_owned_count':len(want),'raw_health_before':seed['raw_actor_health'],'raw_health_after':post['raw_actor_health'],'scope':'Raw save-only comparator: live first useful native ruck order, exact native key action, one original callback, no retries, natural need and actual heal, HUD visual and official run require separate live evidence.'}

def model_on_real_seed(s):
 # Real seed provenance/input, synthetic dict edits below are in RAM only; no native game or file mutation.
 x=copy.deepcopy(s);x['quick']={'chunk_present':True,'refs':EXREF,'raw_hex':'MODEL_ONLY'};y=copy.deepcopy(x);sid='46344'
 for k in ('owned','eligible','placement'):del y[k][sid]
 y['missing_server_and_client']=46344;y['raw_actor_health']+=.3
 p=compare(x,y,46344);tests={}
 for n,fn in [('wrong_selected',lambda z:z.update(missing_server_and_client=46848)),('retained_consumable',lambda z:z['owned'].update({sid:'medkit'})),('ref_reset',lambda z:z['quick'].update(refs=[None]*5)),('extra_other_portion',lambda z:z['eligible']['46848']['client'].update(remaining_uses=0)),('other_placement',lambda z:z['placement'].update({'46848':'DEAD'})),('other_condition',lambda z:z['eligible']['46848']['raw'].update(condition=.5)),('no_heal',lambda z:z.update(raw_actor_health=x['raw_actor_health']))]:
  z=copy.deepcopy(y);fn(z)
  try:compare(x,z,46344)
  except ValueError as ex:tests[n]=str(ex)
  else:raise ValueError('model incorrectly accepted: '+n)
 return {'model_only':True,'model_pass':p,'model_negative':tests}

def main():
 p=argparse.ArgumentParser();p.add_argument('--bin',required=True);p.add_argument('--phase',required=True,choices=('seed-model','post-raw'));p.add_argument('--cold-proof');p.add_argument('--cold-proof-sha');p.add_argument('--post-sha');p.add_argument('--selected-id',type=int);a=p.parse_args()
 req(re.fullmatch(r'bin_ixray_[A-Za-z0-9_]+',a.bin),'exact native DEV bin required');lzo=D/a.bin/'lzo2.dll';req(lzo.is_file() and sha(lzo)==qd.LZO_SHA,'foreign LZO');os.add_dll_directory(str(lzo.parent))
 if a.phase=='seed-model':
  s=snapshot(qd.SEED,lzo,qd.KNOWN);req(s['quick']['refs']==[None]*5 and not s['quick']['chunk_present'],'original seed no longer empty');print(json.dumps({'status':'ACTUAL_ORIGINAL_SEED_RAW_READ_AND_SYNTHETIC_MODEL_ONLY_NO_QUICK_USE','actual_seed':s,'model':model_on_real_seed(s)},ensure_ascii=True,indent=2));return
 req(a.cold_proof and a.cold_proof_sha and a.post_sha and a.selected_id in MED,'actual qualified cold proof and exact target selected live ID/post SHA mandatory')
 cp=Path(a.cold_proof);req(cp.is_file() and sha(cp)==a.cold_proof_sha,'actual cold readback receipt hash mismatch');r=json.loads(cp.read_text(encoding='utf-8-sig'));req(r.get('status')=='PASS_ACTUAL_NATIVE_FOUR_REFS_COLD_ROUNDTRIP_NO_USE','actual Quickdrag cold proof missing')
 result=r['result'];cold=result['cold'];cold_sha=cold['sha256'];req(cold['quick']['refs']==EXREF and cold['quick']['chunk_present'] and result['warm_official']['natural_exit'] is True and result['cold_official']['natural_exit'] is True,'actual official warm/cold not proven');req(WARM_COLD_REAL.is_file() and sha(WARM_COLD_REAL)==cold_sha and sha(INPUT)==cold_sha,'actual qualified cold input copy mismatch')
 seed=snapshot(INPUT,lzo,cold_sha);post=snapshot(POST,lzo,a.post_sha,a.selected_id);out=compare(seed,post,a.selected_id);req(sha(INPUT)==cold_sha and sha(WARM_COLD_REAL)==cold_sha and sha(POST)==a.post_sha,'source or output modified during verification')
 print(json.dumps({'status':'RAW_SAVE_ONLY_PASS_EXACT_ONE_ORDINARY_QUICK_MEDKIT_ID_AND_FIVE_REFS','qualified_cold_proof_sha256':a.cold_proof_sha,'seed':seed,'post':post,'comparison':out},indent=2,ensure_ascii=True))
if __name__=='__main__':main()
