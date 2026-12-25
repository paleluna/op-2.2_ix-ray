"""Read-only actual fictional game item custody and CSE STATE/UPDATE/client data proof."""
import argparse,hashlib,importlib.util,json,os,pathlib,re,struct,math
R=pathlib.Path(__file__).resolve().parents[2]
D=pathlib.Path('C:/project/\u041e\u041f-2.2. dev')
APP=D/'_appdata_ixray_wave28_addonprobe_a62'
SEED=D/'_appdata_ixray_wave24_caveprobe_a25/savedgames/cave_probe_collected.scop'
LZO=D/'bin_ixray_wave27b_script_dialog_stop_candidate_a01/lzo2.dll'
KNOWN='af2ef53465e16fb53b7882c2c426dc44ae189eb2c897a8200a121912ee7b6ced'
W=48257;E=48256;OLD=48255;BOX=48149;SECTION='wpn_addon_scope_cmore'
BASE={1:'device_torch',2:'device_pda',48150:'af_dik_1',48151:'af_dik_1',48152:'af_dik_1',48153:'af_dik_1',48154:'af_dik_1',48155:'af_power_3',48156:'af_vyvert_green',48228:'exo_military_outfit',48249:'karta_peschera',48256:'wpn_eagle_mark',48257:'wpn_usas20',48258:'af_part_monolit'}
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
def weapon(r,c,i):
 x=r[i];assert x['section']==BASE[i] and x['parent']==0;v=m.base_visual(x['state']);cond=v.take('f');n=v.take('I');assert n<=1000;up=[v.z() for _ in range(n)];mass,weight=v.take('Bf');rad=v.take('f');assert len(v.rest())==19;state=v.rest();a_cur,mag,gren,wpnstate,flags,ammo,res,misfire,zoom,scope,chamber_type,chamber=struct.unpack('<HHHBBBBBfBBH',state)
 u=x['update'];assert len(u)==23 and u[:3]==b'\0\0\0';uc,uf,um,ug,ua,uat,us,uz,umi,urz,usc,uct,uce,fire=struct.unpack('<BBHHBBBBBfBBHB',u[3:]);assert (mag,gren,flags,ammo,scope,chamber_type,chamber)==(um,ug,ua,uat,usc,uct,uce) and uc==255
 p=m.Packet(c[i]);assert p.take('B')==2;slot=p.take('H');co=p.take('f');draw=p.take('B');names=[p.z() for _ in range(4)];assert p.take('B')==0 and len(p.rest())==32;addon_offset=p.p+5;pk,ch,sc,ad,at,ct=p.take('HHBBBB');assert (pk&255,pk>>8,ch,sc,ad,at,ct)==(mag,gren,chamber,scope,flags,ammo,chamber_type) and math.isfinite(cond) and math.isfinite(co) and abs(cond-co)<3e-6
 return {'id':i,'condition':cond,'client_condition':co,'slot_raw':slot,'magazine':mag,'grenades':gren,'ammo_type':ammo,'chamber':chamber,'chamber_type':chamber_type,'scope_index':scope,'addon_flags':flags,'state_tail_hex':state.hex(),'update_tail_hex':u[3:].hex(),'client_addon_offset':addon_offset,'client_addon_flags':ad,'state_sha':x['state_sha'],'client_sha':hashlib.sha256(c[i]).hexdigest()}
def equivalent(w,b,flag):
 for k in ('id','slot_raw','magazine','grenades','ammo_type','chamber','chamber_type','scope_index'):assert w[k]==b[k],(k,w[k],b[k])
 assert abs(w['condition']-b['condition'])<3e-6 and abs(w['client_condition']-b['client_condition'])<3e-6 and w['addon_flags']==flag and w['client_addon_flags']==flag
def main():
 p=argparse.ArgumentParser();p.add_argument('--seed-only',action='store_true');p.add_argument('--attach-only',action='store_true');p.add_argument('--expected-attached-sha');p.add_argument('--expected-final-sha');p.add_argument('--expected-new-id',type=int);x=p.parse_args()
 h,e,r,c=decode(SEED);assert h==KNOWN and own(r,0)==BASE and r[OLD]['section']==SECTION and r[OLD]['parent']==BOX and len(own(r,BOX))==97;scope=m.item(r[OLD]);assert abs(scope['condition']-1)<3e-6;bw=weapon(r,c,W);be=weapon(r,c,E);assert bw['magazine']==20 and bw['chamber']==0 and be['magazine']==7 and bw['addon_flags']==be['addon_flags']==0 and bw['slot_raw']==0x38e1;result={'seed':{'sha256':h,'objects':e['objects'],'actor_owned':own(r,0),'box_count':97,'scope':scope,'weapon':bw,'negative':be}}
 if x.seed_only:result['status']='A62_ACTUAL_SEED_NATIVE_ADDON_BASELINE_PASS';print(json.dumps(result,indent=2));return
 assert sha(APP/'savedgames/addon_probe_seed.scop')==KNOWN and re.fullmatch(r'A62 48257 48255\s*',(APP/'op22_a62_addon.expect').read_text(encoding='ascii'))
 post=APP/'savedgames/addon_probe_attached.scop';ph,pe,pr,pc=decode(post);assert x.expected_attached_sha and ph==x.expected_attached_sha and own(pr,0)==BASE and own(pr,BOX)=={i:s for i,s in own(r,BOX).items() if i!=OLD} and OLD not in pr;pw=weapon(pr,pc,W);pn=weapon(pr,pc,E);equivalent(pw,bw,bw['addon_flags']|1);equivalent(pn,be,be['addon_flags']);result['attach']={'sha256':ph,'objects':pe['objects'],'weapon':pw,'negative':pn,'old_addon_absent':True,'actor_owned':own(pr,0),'box_count':96}
 if x.attach_only:result['status']='A62_ACTUAL_NATIVE_ATTACH_PACKET_PASS';print(json.dumps(result,indent=2));return
 final=APP/'savedgames/addon_probe_detached.scop';fh,fe,fr,fc=decode(final);assert x.expected_final_sha and fh==x.expected_final_sha and fh!=ph;new=[i for i,s in own(fr,0).items() if s==SECTION];assert len(new)==1 and (not x.expected_new_id or new[0]==x.expected_new_id);new=new[0];assert own(fr,0)==BASE|{new:SECTION} and own(fr,BOX)==own(pr,BOX);ns=m.item(fr[new]);assert abs(ns['condition']-scope['condition'])<3e-6;fw=weapon(fr,fc,W);fn=weapon(fr,fc,E);equivalent(fw,bw,bw['addon_flags']);equivalent(fn,be,be['addon_flags']);assert sha(SEED)==KNOWN and sha(post)==ph and sha(final)==fh;result['detach']={'sha256':fh,'objects':fe['objects'],'weapon':fw,'negative':fn,'new_native_generation_id':new,'old_numeric_id_reuse':new==OLD,'scope':ns,'actor_owned':own(fr,0),'box_count':96};result['status']='A62_ACTUAL_NATIVE_ATTACH_COLD_DETACH_PACKET_PASS';print(json.dumps(result,indent=2))
if __name__=='__main__':main()
