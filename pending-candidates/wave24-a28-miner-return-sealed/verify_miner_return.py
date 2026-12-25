"""Read-only A28 saved native reward/cleanup custody; no game launch or writes."""
import pathlib,hashlib,os,importlib.util,argparse,json
R=pathlib.Path(__file__).resolve().parents[2];D=pathlib.Path('C:/project/\u041e\u041f-2.2. dev')
APP=D/'_appdata_ixray_wave24_minerprobe_a28';SEED=D/'_appdata_ixray_wave24_caveprobe_a25/savedgames/cave_probe_collected.scop'
KNOWN='af2ef53465e16fb53b7882c2c426dc44ae189eb2c897a8200a121912ee7b6ced'
LZO=D/'bin_ixray_wave24_safeui_candidate_a19/lzo2.dll'
s=importlib.util.spec_from_file_location('raw',R/'pending-candidates/wave13-v137-runtime/v137_runtime_fixture.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m);os.add_dll_directory(str(LZO.parent))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return m.records(R,p,LZO,137)
def owned(r,parent):return {i:x['section'] for i,x in r.items() if x['parent']==parent}
STASH={45821:'wpn_pm',46344:'medkit',6098:'ammo_20x76_buck',46345:'bandage',46343:'ammo_12x70_buck',6033:'wpn_pm',39194:'ammo_12x76_dart',39195:'bandage',39196:'energy_drink',39198:'beer_a',39197:'bread',6025:'medkit',5893:'energy_drink',48147:'medkit',48262:'zamok'}
REQ={48150:'af_dik_1',48151:'af_dik_1',48152:'af_dik_1',48153:'af_dik_1',48154:'af_dik_1',48155:'af_power_3',48156:'af_vyvert_green',48228:'exo_military_outfit',48249:'karta_peschera',48256:'wpn_eagle_mark',48257:'wpn_usas20',48258:'af_part_monolit'}
STORIES={17000:'m_teleport_aver_baza_vxod',17001:'m_teleport_land_baza_vuxod',17002:'m_teleport_aver_taynik'}
def base_story(r):
 q=m.Packet(r['state']);q.take('HfIII');custom=q.z();story,spawn=q.take('II');return story,custom
p=argparse.ArgumentParser();p.add_argument('--seed-only',action='store_true');p.add_argument('--expected-post-sha');a=p.parse_args()
h,e,r=read(SEED);assert h==KNOWN and owned(r,0)==({1:'device_torch',2:'device_pda'}|REQ) and owned(r,6137)==STASH
if a.seed_only:print(json.dumps({'status':'SEALED_A25_NATIVE_CUSTODY_PASS','sha256':h,'actor_owned':owned(r,0),'stash':owned(r,6137)}));raise SystemExit(0)
assert sha(APP/'savedgames/miner_probe_seed.scop')==KNOWN
f=APP/'savedgames/miner_probe_return.scop';ph,pe,pr=read(f);assert ph!=KNOWN and (not a.expected_post_sha or ph.lower()==a.expected_post_sha.lower())
assert owned(pr,0)=={1:'device_torch',2:'device_pda'} and owned(pr,6137)==STASH
assert pr[6137]['name']=='l01_escape_inventory_box_0003' and pr[48262]['parent']==6137
assert all(i not in pr or pr[i]['section']!=sec for i,sec in REQ.items())
assert all(x['section'] not in ('af_part_monolit','m_inventory_box16','shaxter_tele','peshera_blok_tp') for x in pr.values())
stories={}
for i,x in pr.items():
 if x['section'] in STORIES.values():
  sid,custom=base_story(x);assert STORIES.get(sid)==x['section'] and sid not in stories;stories[sid]=i
assert set(stories)==set(STORIES)
# Dynamic breakup restrictor may have already triggered; runtime original marker separately required.
print(json.dumps({'status':'NATIVE_POST_RETURN_PACKET_CUSTODY_PASS','sha256':ph,'objects':pe['objects'],'actor_owned':owned(pr,0),'stash':owned(pr,6137),'stories':stories,'note':'native runtime dialogue/render/cleanup markers independently required; not natural route.'}))
assert sha(SEED)==KNOWN and sha(f)==ph
