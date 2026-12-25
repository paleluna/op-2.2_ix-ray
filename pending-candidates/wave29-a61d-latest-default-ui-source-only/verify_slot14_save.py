"""Read-only native A39 physical slot and custody verification, no game launch/writes."""
import argparse,hashlib,importlib.util,json,os,pathlib,re,struct
R=pathlib.Path(__file__).resolve().parents[2]
D=pathlib.Path('C:/project/\u041e\u041f-2.2. dev')
APP=D/'_appdata_ixray_wave29_slot14probe_a61d'
SEED=D/'_appdata_ixray_wave20_globalwnd_a04/savedgames/12334.scop'
LZO=D/'bin_ixray_wave29_full33_ui_profiles_v4_candidate_a01/lzo2.dll'
KNOWN='88b691d1b99f849283d31b03549ccd0803f154fef389a941bb109a08128081b9'
BASE={1:'device_torch',2:'device_pda',45821:'wpn_pm',46346:'bandage',46344:'medkit',6099:'ammo_9x18_fmj',6098:'ammo_20x76_buck',46345:'bandage',46343:'ammo_12x70_buck',46848:'medkit',6034:'wpn_toz34_short',6033:'wpn_pm',39194:'ammo_12x76_dart',39193:'ammo_9x18_pmm',39195:'bandage',39196:'energy_drink',39198:'beer_a'}
def load(name,p):
 s=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
m=load('raw_v137',R/'pending-candidates/wave13-v137-runtime/v137_runtime_fixture.py')
a=load('save_envelope',R/'tests/audit_save_envelope.py')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def decode(p):
 h,env,rows=m.records(R,p,LZO,137)
 # independently retain exact SPAWN client data, which the canonical parser discards.
 data=a.decode(p.read_bytes(),a.decoder(LZO));off,n=a.chunks(data)[2];q=m.Packet(data[off:off+n]);count=q.take('I');assert count==env['objects']
 client={}
 for _ in range(count):
  n=q.take('H');sp=q.b[q.p:q.p+n];q.skip(n);n=q.take('H');q.skip(n)
  r=m.Packet(sp);assert r.take('H')==1;sec=r.z();name=r.z();r.skip(26)
  resp,i,parent,phantom,flags,ver,game,script,cdlen=r.take('9H');assert ver==137 and i in rows and i not in client and rows[i]['section']==sec and rows[i]['parent']==parent
  client[i]=r.b[r.p:r.p+cdlen];r.skip(cdlen);r.take('H');offset=r.p;n=r.take('H');assert n>=2 and offset+n==len(sp)
 assert q.p==len(q.b) and len(client)==len(rows) and sha(p)==h
 return h,env,rows,client
def owned(rows):return {i:x['section'] for i,x in rows.items() if x['parent']==0}
def slot(client,i):
 # CPhysicItem::save writes one-byte prefix before CInventoryItem::save
 # u16 SInvItemPlace.value: type4 / slot6 / base6, slot type1.
 assert len(client[i])>=3,(i,len(client[i]))
 v=struct.unpack_from('<H',client[i],1)[0]
 return {'raw_hex':f'{v:04x}','type':v&15,'slot':(v>>4)&63,'base':(v>>10)&63,'client_data_bytes':len(client[i])}
def exact_slot(c,i,n):
 x=slot(c,i);assert x['type']==1 and x['slot']==n and x['base']==n,(i,x,n);return x
def main():
 p=argparse.ArgumentParser();p.add_argument('--seed-only',action='store_true');p.add_argument('--expected-post-sha');x=p.parse_args()
 os.add_dll_directory(str(LZO.parent))
 h,e,r,c=decode(SEED);assert h==KNOWN and owned(r)==BASE
 ss=exact_slot(c,6034,2)
 assert not any(slot(c,i)['type']==1 and slot(c,i)['slot']==14 for i in BASE if len(c[i])>=3)
 seed={'sha256':h,'objects':e['objects'],'actor_owned':owned(r),'short6034':ss}
 if x.seed_only:print(json.dumps({'status':'NATIVE_SEED_EXACT_CUSTODY_SLOT_PASS','seed':seed},indent=2));return
 assert sha(APP/'savedgames/slot14_probe_seed.scop')==KNOWN
 match=re.fullmatch(r'A39 (\d+) (\d+)\s*',(APP/'op22_a39_slot14.expect').read_text(encoding='ascii'));assert match
 full,short=map(int,match.groups());assert short==6034 and full not in BASE and 2<full<65535
 f=APP/'savedgames/slot14_probe_post.scop';ph,pe,pr,pc=decode(f);assert ph!=KNOWN and (not x.expected_post_sha or ph.lower()==x.expected_post_sha.lower())
 assert owned(pr)==BASE|{full:'wpn_izh43'}
 sf=exact_slot(pc,full,14);st=exact_slot(pc,short,2)
 assert sha(SEED)==KNOWN and sha(f)==ph
 print(json.dumps({'status':'NATIVE_POST_CUSTODY_AND_PHYSICAL_SLOT_PASS','seed':seed,'post':{'sha256':ph,'objects':pe['objects'],'full_id':full,'full_slot':sf,'short_id':short,'short_slot':st,'actor_owned':owned(pr)},'note':'Actual native reviewed UI context actions, bound hotkeys, and independent cold runtime readback still separately required.'},indent=2))
if __name__=='__main__':main()
