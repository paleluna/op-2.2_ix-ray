"""Read-only actual fictional game item custody and CSE STATE/UPDATE/client data proof."""
import argparse,hashlib,importlib.util,json,os,pathlib,re,struct,math
R=pathlib.Path(__file__).resolve().parents[2]
D=pathlib.Path('C:/project/\u041e\u041f-2.2. dev')
APP=D/'_appdata_ixray_wave29_exoprobe_a66c'
SEED=D/'_appdata_ixray_wave24_caveprobe_a25/savedgames/cave_probe_seed.scop'
LZO=D/'bin_ixray_wave29_full33_ui_profiles_v4_candidate_a01/lzo2.dll'
KNOWN='b87201bc93a21386109e525d2ee365c5f40676b21af4b07ae16f3be3fb890634'
EXO=48228;BAT=48157;BOX=48149;EXSEC='exo_military_outfit';BATSEC='akkumulytor'
BASE={1:'device_torch',2:'device_pda'}
EXBASE=BASE|{EXO:EXSEC}
def load(name,p):
 s=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
m=load('raw_v137',R/'pending-candidates/wave13-v137-runtime/v137_runtime_fixture.py')
a=load('save_envelope',R/'tests/audit_save_envelope.py');os.add_dll_directory(str(LZO.parent))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def decode(p):
 h,e,r=m.records(R,p,LZO,137);data=a.decode(p.read_bytes(),a.decoder(LZO));off,n=a.chunks(data)[2];q=m.Packet(data[off:off+n]);count=q.take('I');assert count==e['objects'];cd={}
 for _ in range(count):
  n=q.take('H');sp=q.b[q.p:q.p+n];q.skip(n);n=q.take('H');q.skip(n);v=m.Packet(sp);assert v.take('H')==1;sec=v.z();name=v.z();v.skip(26);resp,i,parent,phantom,flags,ver,game,script,cdlen=v.take('9H');assert ver==137 and i in r and i not in cd and r[i]['section']==sec and r[i]['parent']==parent;cd[i]=v.b[v.p:v.p+cdlen];v.skip(cdlen);v.take('H');off2=v.p;n=v.take('H');assert n>=2 and off2+n==len(sp)
 assert q.p==len(q.b) and len(cd)==len(r) and sha(p)==h;return h,e,r,cd
def own(r,p):return {i:x['section'] for i,x in r.items() if x['parent']==p}
def close(a,b,t=3e-6):return math.isfinite(a) and abs(a-b)<t

def slot(c,i):
 assert len(c[i])>=3;v=struct.unpack_from('<H',c[i],1)[0];return {'raw_hex':f'{v:04x}','type':v&15,'slot':(v>>4)&63,'base':(v>>10)&63,'client_bytes':len(c[i])}

def exo(r,c,owner,charged,initial=False):
 x=r[EXO];assert x['section']==EXSEC and x['parent']==owner;y=m.item(x);assert close(y['condition'],1) and not y['upgrades'] and close(y['radiation'],0)
 if charged:assert y['battery_section']==BATSEC and y['q8']==255 and y['mass_flag']==1 and close(y['weight'],18)
 else:assert y['battery_section']=='' and y['q8']==0 and close(y['weight'],16)
 if initial:assert not c[EXO] and y['mass_flag']==0
 else:
  z=slot(c,EXO);assert z['type']==1 and z['slot']==7 and z['base']==7; y['client_slot']=z
 y['update_raw_hex']=x['update'].hex();return y

def battery(r,i,owner):
 x=r[i];assert x['section']==BATSEC and x['parent']==owner;y=m.item(x);assert close(y['condition'],1,1/255+3e-6) and close(y['weight'],2) and close(y['radiation'],0) and not y['upgrades'];return y

def main():
 p=argparse.ArgumentParser();p.add_argument('--seed-only',action='store_true');p.add_argument('--attach-only',action='store_true');p.add_argument('--expected-attached-sha');p.add_argument('--expected-final-sha');p.add_argument('--expected-new-id',type=int);a0=p.parse_args()
 h,e,r,c=decode(SEED);assert h==KNOWN and own(r,0)==BASE and len(own(r,BOX))==108;hp=m.base_visual(r[0]['state']).take('BBBf')[-1];assert close(hp,.6027538776397705,1e-7)
 seed={'sha256':h,'objects':e['objects'],'actor_hp':hp,'actor_owned':own(r,0),'box_count':108,'exo':exo(r,c,BOX,False,True),'battery':battery(r,BAT,BOX)};assert not c[BAT] and seed['battery']['condition']==1 and seed['battery']['mass_flag']==0
 target={i:v for i,v in own(r,BOX).items() if i not in (EXO,BAT)};result={'seed':seed}
 if a0.seed_only:result['status']='A66_NATIVE_GENUINE_EXO_BATTERY_SEED_PASS';print(json.dumps(result,indent=2));return
 assert sha(APP/'savedgames/exo_probe_seed.scop')==KNOWN and re.fullmatch(r'A66 48228 48157\s*',(APP/'op22_a66_exo.expect').read_text(encoding='ascii'))
 post=APP/'savedgames/exo_probe_charged.scop';ph,pe,pr,pc=decode(post);assert a0.expected_attached_sha and ph==a0.expected_attached_sha and BAT not in pr and own(pr,0)==EXBASE and own(pr,BOX)==target
 result['attach']={'sha256':ph,'objects':pe['objects'],'exo':exo(pr,pc,0,True),'old_battery_absent':True,'actor_owned':own(pr,0),'box_count':106}
 if a0.attach_only:result['status']='A66_NATIVE_CHARGED_PACKET_PASS';print(json.dumps(result,indent=2));return
 final=APP/'savedgames/exo_probe_ejected.scop';fh,fe,fr,fc=decode(final);assert a0.expected_final_sha and fh==a0.expected_final_sha and fh!=ph;new=[i for i,v in own(fr,0).items() if v==BATSEC];assert len(new)==1 and a0.expected_new_id is not None and new[0]==a0.expected_new_id;new=new[0];assert own(fr,0)==EXBASE|{new:BATSEC} and own(fr,BOX)==target
 result['eject']={'sha256':fh,'objects':fe['objects'],'exo':exo(fr,fc,0,False),'new_battery':battery(fr,new,0),'new_generation_id':new,'old_numeric_id_reuse':new==BAT,'actor_owned':own(fr,0),'box_count':106};assert sha(SEED)==KNOWN and sha(post)==ph and sha(final)==fh
 result['status']='A66_NATIVE_CHARGE_COLD_EJECT_PACKET_PASS';print(json.dumps(result,indent=2))
if __name__=='__main__':main()
