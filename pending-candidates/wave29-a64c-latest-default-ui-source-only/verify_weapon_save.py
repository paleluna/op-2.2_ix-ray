"""Read-only exact native A24B weapon STATE/UPDATE verification, no writes or game launch."""
import argparse,hashlib,importlib.util,json,os,pathlib,re,struct
R=pathlib.Path(__file__).resolve().parents[2]
D=pathlib.Path('C:/project/\u041e\u041f-2.2. dev')
APP=D/'_appdata_ixray_wave29_weaponprobe_a64c'
LZO=D/'bin_ixray_wave29_full33_ui_profiles_v4_candidate_a01'/'lzo2.dll'
KNOWN='88b691d1b99f849283d31b03549ccd0803f154fef389a941bb109a08128081b9'
def load(name,path):
 s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
m=load('raw_v137',R/'pending-candidates/wave13-v137-runtime/v137_runtime_fixture.py')
w=load('v137_weapon',R/'pending-candidates/legacy-cse-weapon-v137/verify_weapon_v137.py')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(path):return m.records(R,path,LZO,137)
def weapon(rows,id):
 q=rows[id];assert q['section']=='wpn_pm' and q['parent']==0
 _,_,mode,mask,st,up=w.native_packet(m,q,'weapon_magazined')
 assert mode is None and len(st)==19 and len(up)==20
 stv=struct.unpack_from(w.FMT_ST,st);upv=struct.unpack_from(w.FMT_UP,up)
 assert stv[1]==upv[2] and stv[4]==upv[4] and stv[5]==upv[5] and stv[-1]==upv[-1],(stv,upv)
 return dict(id=id,section=q['section'],parent=q['parent'],mag=stv[1],combined=stv[1]+stv[-1],typ=stv[5],state_addon=stv[4],update_addon=upv[4],state_hex=st.hex(),update_hex=up.hex())
def ammo(rows):
 counts={'ammo_9x18_fmj':0,'ammo_9x18_pmm':0};ids=[]
 for id,q in rows.items():
  if q['parent']!=0 or q['section'] not in counts:continue
  _,_,mode,mask,st,up=w.native_packet(m,q,'')
  assert mode is None and len(st)==len(up)==2
  n=struct.unpack('<H',st)[0];assert struct.unpack('<H',up)[0]==n
  counts[q['section']]+=n;ids.append((id,q['section'],n))
 return counts,ids
def seed_path():
 paths=[x for x in (D/'_appdata_ixray_wave20_globalwnd_a04'/'savedgames').glob('*.scop') if x.stat().st_size==3933410 and sha(x)==KNOWN]
 assert len(paths)==1;return paths[0]
def main():
 p=argparse.ArgumentParser();p.add_argument('--seed-only',action='store_true');p.add_argument('--expected-post-sha');a=p.parse_args();os.add_dll_directory(str(LZO.parent))
 seed=seed_path();h,e,rows=read(seed);assert h==KNOWN;ac,ai=ammo(rows);initial={'sha256':h,'objects':e['objects'],'weapons':[weapon(rows,i)for i in(6033,45821)],'reserves':ac,'ammo_ids':ai}
 if a.seed_only:print(json.dumps({'status':'GENUINE_SEED_READ_ONLY','seed':initial},indent=2));return
 assert sha(APP/'savedgames/weapon_probe_seed.scop')==KNOWN
 expected=(APP/'op22_a24b_weapon.expected').read_text(encoding='ascii');q=re.fullmatch(r'A24B (\d+) (\d+) (\d+) (\d+) (\d+) (\d+) (\d+) (\d+)\s*',expected);assert q
 id,mag,combined,typ,l0,l1,sa,ua=map(int,q.groups());assert id==45821
 post=APP/'savedgames/weapon_probe_post.scop';ph,pe,pr=read(post);assert a.expected_post_sha and re.fullmatch('[a-f0-9]{64}',a.expected_post_sha) and ph!=KNOWN and ph==a.expected_post_sha
 after=weapon(pr,id);before=weapon(rows,id);res,ri=ammo(pr)
 assert (after['mag'],after['combined'],after['typ'],after['state_addon'],after['update_addon'])==(mag,combined,typ,sa,ua)
 assert (res['ammo_9x18_fmj'],res['ammo_9x18_pmm'])==(l0,l1)
 assert mag>before['mag'] and combined>before['combined'] and sa==before['state_addon']==before['update_addon']==ua
 assert combined+l0+l1==before['combined']+sum(ac.values()),'native reserve conservation failed'
 print(json.dumps({'status':'POST_NATIVE_PACKET_PASS','seed':initial,'post':{'sha256':ph,'objects':pe['objects'],'weapon':after,'reserves':res,'ammo_ids':ri},'note':'actual cold runtime marker separately required; parser never loads/mutates game'},indent=2))
 assert sha(seed)==KNOWN and sha(APP/'savedgames/weapon_probe_seed.scop')==KNOWN and sha(post)==ph
if __name__=='__main__':main()
