"""Read-only A64 physical slot/ruck saved identity verification. No writes or game."""
import argparse,hashlib,runpy,os,re,json
from pathlib import Path
P=Path(__file__).resolve().parent;R=P.parents[1];m=runpy.run_path(str(R/'pending-candidates/wave29-a61d-latest-default-ui-source-only/verify_slot14_save.py'))
D=m['D'];APP=D/'_appdata_ixray_wave29_weaponprobe_a64c';H=lambda b:hashlib.sha256(b).hexdigest()
def main():
 a=argparse.ArgumentParser();a.add_argument('--seed-only',action='store_true');a.add_argument('--expected-post-sha');x=a.parse_args()
 os.add_dll_directory(str(m['LZO'].parent));assert H(m['LZO'].read_bytes())=='98d9c51e17402c8b0c04b91d0879915f92fc4f15bb6f9dade1c666f8153eec8b'
 seed=m['SEED'];h,e,r,c=m['decode'](seed);assert h==m['KNOWN'] and m['owned'](r)==m['BASE']
 pm,spare,toz=45821,6033,6034;pre={i:m['slot'](c,i) for i in [pm,spare,toz]};assert [pre[i]['raw_hex'] for i in (pm,spare,toz)]==['0823','0803','0821']
 result={'seed_sha256':h,'seed_objects':e['objects'],'before_slots':pre,'scope':'Native exact PM/TOZ custody and physical slot2/ruck, other non-ammo original IDs exact. Raw ammo/magazine/chamber conservation separately required.'}
 if x.seed_only:result['status']='PASS_NATIVE_SEED_PLACEMENTS';print(json.dumps(result,indent=2));return
 assert re.fullmatch('[a-f0-9]{64}',x.expected_post_sha or '') and H((APP/'savedgames/weapon_probe_seed.scop').read_bytes())==h
 post=APP/'savedgames/weapon_probe_post.scop';ph,pe,pr,pc=m['decode'](post);assert ph==x.expected_post_sha and ph!=h
 owned=m['owned'](pr);base=m['BASE'];cartridge={'ammo_9x18_fmj','ammo_9x18_pmm'}
 assert {i:v for i,v in owned.items() if v not in cartridge}=={i:v for i,v in base.items() if v not in cartridge}
 for i in (pm,spare,toz):
  assert owned.get(i)==base[i] and pr[i]['section']==r[i]['section'] and pr[i]['parent']==0
 after={i:m['slot'](pc,i) for i in (pm,spare,toz)}
 assert after[pm]['raw_hex']=='0821' and after[toz]['type']==3 and after[spare]==pre[spare]
 assert H(seed.read_bytes())==h and H(post.read_bytes())==ph
 result.update(status='PASS_NATIVE_POST_PLACEMENTS',post_sha256=ph,post_objects=pe['objects'],after_slots=after)
 print(json.dumps(result,indent=2))
if __name__=='__main__':main()
