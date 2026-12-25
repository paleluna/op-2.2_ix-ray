"""Read-only native A34 safe virtual item custody; cold runtime keyvals required separately."""
import pathlib,hashlib,os,importlib.util,argparse,json,re
R=pathlib.Path(__file__).resolve().parents[2];D=pathlib.Path('C:/project/\u041e\u041f-2.2. dev')
APP=D/'_appdata_ixray_wave28_safestorage_a59'
SEED=D/'_appdata_ixray_wave20_globalwnd_a04/savedgames/12334.scop'
KNOWN='88b691d1b99f849283d31b03549ccd0803f154fef389a941bb109a08128081b9'
LZO=D/'bin_ixray_wave27b_script_dialog_stop_candidate_a01/lzo2.dll'
s=importlib.util.spec_from_file_location('raw',R/'pending-candidates/wave13-v137-runtime/v137_runtime_fixture.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m);os.add_dll_directory(str(LZO.parent))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return m.records(R,p,LZO,137)
def owned(r,parent):return {i:x['section'] for i,x in r.items() if x['parent']==parent}
BASE={1:'device_torch',2:'device_pda',45821:'wpn_pm',46346:'bandage',46344:'medkit',6099:'ammo_9x18_fmj',6098:'ammo_20x76_buck',46345:'bandage',46343:'ammo_12x70_buck',46848:'medkit',6034:'wpn_toz34_short',6033:'wpn_pm',39194:'ammo_12x76_dart',39193:'ammo_9x18_pmm',39195:'bandage',39196:'energy_drink',39198:'beer_a'}
p=argparse.ArgumentParser();p.add_argument('--seed-only',action='store_true');p.add_argument('--deposit-only',action='store_true');p.add_argument('--expected-post-sha');p.add_argument('--expected-final-sha');a=p.parse_args()
h,e,r=read(SEED);assert h==KNOWN and owned(r,0)==BASE and m.item(r[39196])['condition']==1 and not any(x['section']=='m_inventory_box' for x in r.values())
if a.seed_only:print(json.dumps({'status':'ACTUAL_SEED_CUSTODY_PASS','sha256':h,'actor_owned':BASE,'target':m.item(r[39196]),'existing_actor_safe_count':0}));raise SystemExit(0)
assert sha(APP/'savedgames/safe_probe_seed.scop')==KNOWN
expect=(APP/'op22_a34_storage.expect').read_text(encoding='ascii')
q=re.fullmatch(r'A34 (\d+) (\d+) (\d+) (\d+)\s*',expect);assert q
safe,old,wallet,group=map(int,q.groups());assert old==39196 and group in (6,9)
post=APP/'savedgames/safe_probe_post.scop';ph,pe,pr=read(post)
assert ph!=KNOWN and (not a.expected_post_sha or ph.lower()==a.expected_post_sha.lower())
expected={i:s for i,s in BASE.items() if i!=old}
assert owned(pr,0)==expected and (old not in pr or pr[old]['section']!='energy_drink') and pr[safe]['section']=='m_inventory_box' and pr[safe]['parent']==65535
assert [i for i,x in pr.items() if x['section']=='m_inventory_box']==[safe]
deposit={'sha256':ph,'objects':pe['objects'],'safe_id':safe,'old_item_absent':True,'actor_owned':owned(pr,0),'wallet_runtime_expected':wallet,'group_runtime_expected':group}
if a.deposit_only:print(json.dumps({'status':'NATIVE_DEPOSIT_PACKET_CUSTODY_PASS','deposit':deposit,'note':'Virtual keyvals must be independently read by actual cold engine; no raw packet assumption.'}));raise SystemExit(0)
out=APP/'savedgames/safe_probe_withdrawn.scop';fh,fe,fr=read(out)
assert fh!=KNOWN and fh!=ph and (not a.expected_final_sha or fh.lower()==a.expected_final_sha.lower())
after=owned(fr,0);new=[i for i,s in after.items() if s=='energy_drink'];assert len(new)==1 and new[0]!=old
new=new[0];assert after==expected|{new:'energy_drink'} and fr[safe]['section']=='m_inventory_box' and fr[safe]['parent']==65535 and m.item(fr[new])['condition']==1
assert sha(SEED)==KNOWN and sha(post)==ph and sha(out)==fh
print(json.dumps({'status':'NATIVE_DEPOSIT_COLD_WITHDRAW_PACKET_CUSTODY_PASS','deposit':deposit,'withdrawal':{'sha256':fh,'objects':fe['objects'],'safe_id':safe,'new_item':m.item(fr[new]),'actor_owned':after},'note':'Actual original registered callback, native virtual state before and after cold load, and original normal UI flags require separate runtime markers.'}))
