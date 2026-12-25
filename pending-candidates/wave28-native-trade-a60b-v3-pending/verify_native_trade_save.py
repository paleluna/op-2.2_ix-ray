#!/usr/bin/env python3
"""Read-only native A55 post-save custody verifier: no raw packet money/condition interpretation."""
from pathlib import Path
import argparse,hashlib,struct,sys,json,re
R=Path(__file__).resolve().parents[2];sys.path.insert(0,str(R/'tests'))
from audit_save_envelope import decoder,decode,inspect,chunks,need
from audit_npc_weapon_ownership import parse_spawn
BASE={1:'device_torch',2:'device_pda',45821:'wpn_pm',46346:'bandage',46344:'medkit',6099:'ammo_9x18_fmj',6098:'ammo_20x76_buck',46345:'bandage',46343:'ammo_12x70_buck',46848:'medkit',6034:'wpn_toz34_short',6033:'wpn_pm',39194:'ammo_12x76_dart',39193:'ammo_9x18_pmm',39195:'bandage',39196:'energy_drink',39198:'beer_a'}
SEED_SHA='88b691d1b99f849283d31b03549ccd0803f154fef389a941bb109a08128081b9';ALIAS='_appdata_ixray_wave28_tradeprobe_a60b_v3'
NPC={5356:('esc_wolf','stalker_antisniper'),5306:('esc_lager1','stalker'),5320:('esc_lager3','stalker')}
def H(b):return hashlib.sha256(b).hexdigest()
def snap(p,lzo,mode='seed',partner=None):
 p=p.resolve(strict=True);need(p.suffix.lower()=='.scop' and p.parent.name=='savedgames' and any(x.name.casefold().endswith(' dev') for x in p.parents),'explicit DEV scoped save expected')
 need(mode=='seed' or (p.parent.parent.name==ALIAS and p.name=='trade_probe_post.scop'),'post must be isolated A55 named save')
 raw=p.read_bytes();sha=H(raw)
 if mode=='seed':need(sha==SEED_SHA and len(raw)==3933410,'exact original seed mismatch')
 data=decode(raw,lzo);envelope=inspect(data);off,n=chunks(data)[2];o=data[off:off+n];count=struct.unpack_from('<I',o)[0];pos=4;rows={};ids=set();target=None;trader=None;npcs={}
 for _ in range(count):
  n=struct.unpack_from('<H',o,pos)[0];pos+=2;pkt=o[pos:pos+n];pos+=n;n=struct.unpack_from('<H',o,pos)[0];pos+=2;upd=o[pos:pos+n];pos+=n
  rec=parse_spawn(pkt,upd);need(rec.id not in ids,'duplicate native ID');ids.add(rec.id)
  if rec.id in NPC:
   need((rec.name,rec.section)==NPC[rec.id] and rec.parent==65535,'native candidate identity changed');npcs[rec.id]=rec.fields()
  if rec.id==39198:target=rec.fields()
  if rec.id==partner:trader=rec.fields()
  if rec.parent==0:
   need(BASE.get(rec.id)==rec.section,f'unexpected native actor-owned ID {rec.id}: {rec.section}')
   a=pkt.find(b'\0',2);b=pkt.find(b'\0',a+1);q=b+27;header=struct.unpack_from('<9H',pkt,q);client=pkt[q+18:q+18+header[-1]]
   need(len(client)>=3 and client[0]==2,'unsupported original inventory client_data layout')
   place=struct.unpack_from('<H',client,1)[0];rows[rec.id]={**rec.fields(),'place_raw':place,'place_type':place&15,'place_slot':(place>>4)&63,'base_slot':(place>>10)&63,'update_prefix_hex':upd[:12].hex()}
 need(pos==len(o) and count==envelope['objects'],'registry mismatch')
 expected=set(BASE)-({39198} if mode=='sale' else set());need(set(rows)==expected,'actor-owned baseline ID absent or unexpected')
 need(target and target['section']=='beer_a' and target['parent']==(partner if mode=='sale' else 0),'target exact native owner mismatch')
 if mode!='sale':need(rows[39198]['place_raw']==3,'beer not exact native ruck')
 if mode!='seed':need(partner in NPC and trader and trader['id']==partner and trader['parent']==65535,'eligible exact trader not recorded in post')
 need(H(p.read_bytes())==sha,'save changed during read')
 return {'path':str(p),'sha256':sha,'bytes':len(raw),'registry_objects':count,'actor_owned':rows,'target':target,'trader':trader,'native_candidates':npcs}
def main():
 a=argparse.ArgumentParser(description=__doc__);a.add_argument('--seed',type=Path,required=True);a.add_argument('--post',type=Path);a.add_argument('--lzo-dll',type=Path,required=True);a.add_argument('--mode',choices=['cancel','sale','buyback'],default='cancel');a.add_argument('--partner-id',type=int);a.add_argument('--expected-post-sha');a.add_argument('--probe',type=Path);v=a.parse_args();lzo=decoder(v.lzo_dll.resolve(strict=True));seed=snap(v.seed,lzo)
 result={'scope':'native saved custody/placement, exact native ID; native UI, money, live condition independently required in probe; no raw packet money/condition interpretation','seed':seed}
 if v.post:
  need(v.expected_post_sha and re.fullmatch('[a-f0-9]{64}',v.expected_post_sha) and v.probe and v.partner_id in NPC,'post needs exact SHA, probe and actual partner ID')
  p=v.probe.resolve(strict=True);need(p.parent.name==ALIAS and p.name=='op22_a55_trade.probe','wrong native probe alias')
  probe=p.read_text(encoding='utf-8');need(probe.count('NATIVE_RUCK_OFFER_CANCEL_PASS')==1 and probe.count('NATIVE_NAMED_SAVE_REQUEST trade_probe_post')==1 and probe.count('NATIVE_TRADE_SAVE_PUBLISHED')==1,'actual cancel/save evidence missing or repeated')
  m=re.search(r'BASELINE native actor_wallet=\d+ partner_wallet=\d+ partner=(\d+)',probe);need(m and int(m.group(1))==v.partner_id,'recorded partner mismatch')
  need(probe.count('NATIVE_REAL_SALE_PASS')==(v.mode!='cancel') and probe.count('NATIVE_REAL_BUYBACK_PASS')==(v.mode=='buyback'),'transaction coverage/mode does not match probe')
  post=snap(v.post,lzo,v.mode,v.partner_id);need(post['sha256']==v.expected_post_sha,'post SHA mismatch')
  for oid,before in seed['actor_owned'].items():
   if v.mode=='sale' and oid==39198:continue
   after=post['actor_owned'][oid]
   for k in ('id','section','name','spawn_id','parent','place_raw'):need(before[k]==after[k],f'ID{oid} saved native custody/placement mismatch: {k}')
  for k in ('id','section','name','spawn_id'):need(seed['target'][k]==post['target'][k],f'target identity changed {k}');need(seed['native_candidates'][v.partner_id][k]==post['trader'][k],f'trader identity changed {k}')
  result.update(post=post,status='PASS_A55_NATIVE_SAVE_CUSTODY_'+v.mode.upper(),probe_sha256=H(p.read_bytes()))
 else:result['status']='PASS_A55_EXACT_NATIVE_SEED'
 print(json.dumps(result,ensure_ascii=True,indent=2))
if __name__=='__main__':main()
