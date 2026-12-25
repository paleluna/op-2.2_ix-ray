#!/usr/bin/env python3
"""A36 read-only independent v137 native seed/post inventory-custody proof.
Runtime exact UI, money and condition evidence is required separately; never infer it from unparsed packet tails.
"""
from pathlib import Path
import argparse,hashlib,struct,sys,json
R=Path(__file__).resolve().parents[2];sys.path.insert(0,str(R/'tests'))
from audit_save_envelope import decoder,decode,inspect,chunks,need
from audit_npc_weapon_ownership import parse_spawn
BASE={1:'device_torch',2:'device_pda',45821:'wpn_pm',46346:'bandage',46344:'medkit',6099:'ammo_9x18_fmj',6098:'ammo_20x76_buck',46345:'bandage',46343:'ammo_12x70_buck',46848:'medkit',6034:'wpn_toz34_short',6033:'wpn_pm',39194:'ammo_12x76_dart',39193:'ammo_9x18_pmm',39195:'bandage',39196:'energy_drink',39198:'beer_a'}
SEED_SHA='88b691d1b99f849283d31b03549ccd0803f154fef389a941bb109a08128081b9'
ALIAS='_appdata_ixray_wave24_tradeprobe_a36'
def hash_bytes(b):return hashlib.sha256(b).hexdigest()
def snap(p,lzo,seed=False):
 p=p.resolve(strict=True)
 need(p.suffix.lower()=='.scop' and p.parent.name=='savedgames' and any(x.name.casefold().endswith(' dev') for x in p.parents),'explicit DEV scoped save expected')
 need(seed or p.parent.parent.name==ALIAS,'post must be isolated A36 alias')
 if not seed:need(p.name=='trade_probe_post.scop','unexpected output file')
 raw=p.read_bytes();sha=hash_bytes(raw)
 if seed:need(sha==SEED_SHA and len(raw)==3933410,'exact original seed mismatch')
 data=decode(raw,lzo);envelope=inspect(data);off,n=chunks(data)[2];o=data[off:off+n];count=struct.unpack_from('<I',o)[0];pos=4;rows={};ids=set()
 for _ in range(count):
  n=struct.unpack_from('<H',o,pos)[0];pos+=2;pkt=o[pos:pos+n];pos+=n;n=struct.unpack_from('<H',o,pos)[0];pos+=2;upd=o[pos:pos+n];pos+=n
  rec=parse_spawn(pkt,upd);need(rec.id not in ids,'duplicate native ID');ids.add(rec.id)
  if rec.parent==0:
   need(BASE.get(rec.id)==rec.section,f'unexpected native actor-owned ID {rec.id}: {rec.section}')
   a=pkt.find(b'\0',2);b=pkt.find(b'\0',a+1);q=b+27;header=struct.unpack_from('<9H',pkt,q);client=pkt[q+18:q+18+header[-1]]
   need(len(client)>=3 and client[0]==2,'unsupported original inventory client_data layout')
   place=struct.unpack_from('<H',client,1)[0]
   rows[rec.id]={**rec.fields(),'place_raw':place,'place_type':place&15,'place_slot':(place>>4)&63,'base_slot':(place>>10)&63,'update_prefix_hex':upd[:12].hex()}
 need(pos==len(o) and count==envelope['objects'],'registry mismatch')
 need(set(rows)==set(BASE),'actor-owned baseline ID absent')
 need(rows[39198]['place_raw']==3 and rows[39198]['parent']==0,'beer not exact native ruck')
 need(hash_bytes(p.read_bytes())==sha,'save changed during read')
 return {'path':str(p),'sha256':sha,'bytes':len(raw),'registry_objects':count,'actor_owned':rows}
def main():
 a=argparse.ArgumentParser(description=__doc__);a.add_argument('--seed',type=Path,required=True);a.add_argument('--post',type=Path);a.add_argument('--lzo-dll',type=Path,required=True);v=a.parse_args();lzo=decoder(v.lzo_dll.resolve(strict=True));seed=snap(v.seed,lzo,True)
 result={'scope':'native saved actor custody and SInvItemPlace; no independent money/UI/callback/condition interpretation','seed':seed}
 if v.post:
  post=snap(v.post,lzo);result['post']=post
  for oid,before in seed['actor_owned'].items():
   after=post['actor_owned'][oid]
   for k in ('id','section','name','spawn_id','parent','place_raw'):
    need(before[k]==after[k],f'ID{oid} saved native custody/placement mismatch: {k}')
  result['status']='PASS_A36_NATIVE_SAVE_CUSTODY_17_EXACT_IDS_AND_PLACES'
 else:result['status']='PASS_EXACT_NATIVE_SEED'
 print(json.dumps(result,ensure_ascii=True,indent=2))
if __name__=='__main__':main()
