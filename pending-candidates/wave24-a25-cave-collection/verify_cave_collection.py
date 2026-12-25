"""Read-only actual A25 native save custody verification; no save edits or game launch."""
import argparse,hashlib,importlib.util,json,os,pathlib
R=pathlib.Path(__file__).resolve().parents[2];D=pathlib.Path('C:/project/\u041e\u041f-2.2. dev'); APP=D/'_appdata_ixray_wave24_caveprobe_a25'; LZO=D/'bin_ixray_wave24_safeui_candidate_a19'/'lzo2.dll'
KNOWN='b87201bc93a21386109e525d2ee365c5f40676b21af4b07ae16f3be3fb890634'
REQ={48150:'af_dik_1',48151:'af_dik_1',48152:'af_dik_1',48153:'af_dik_1',48154:'af_dik_1',48155:'af_power_3',48156:'af_vyvert_green',48228:'exo_military_outfit',48249:'karta_peschera',48256:'wpn_eagle_mark',48257:'wpn_usas20',48258:'af_part_monolit'}
BOX=48149;GROUND=48258;MINER=37620
s=importlib.util.spec_from_file_location('raw_v137',R/'pending-candidates/wave13-v137-runtime/v137_runtime_fixture.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return m.records(R,p,LZO,137)
def owned(rows,parent):return {i:x['section'] for i,x in rows.items() if x['parent']==parent}
def main():
 p=argparse.ArgumentParser();p.add_argument('--seed-only',action='store_true');p.add_argument('--expected-post-sha');a=p.parse_args();os.add_dll_directory(str(LZO.parent))
 paths=[x for x in (D/'_appdata_ixray_wave20_globalwnd_a04'/'savedgames').glob('*.scop') if x.stat().st_size==3939958 and sha(x)==KNOWN];assert len(paths)==1;seed=paths[0];h,e,rows=read(seed);assert h==KNOWN
 assert rows[BOX]['section']=='m_inventory_box16' and rows[BOX]['parent']==65535 and rows[MINER]['section']=='stalker_trader' and rows[MINER]['name']=='peshera_shaxter'
 old_box=owned(rows,BOX);old_actor=owned(rows,0);assert len(old_box)==108 and old_actor=={1:'device_torch',2:'device_pda'} and old_box[48255]=='wpn_addon_scope_cmore'
 for i,sec in REQ.items():assert rows[i]['section']==sec and rows[i]['parent']==(65535 if i==GROUND else BOX)
 initial={'sha256':h,'objects':e['objects'],'actor_owned':old_actor,'box_id':BOX,'box_children':len(old_box),'required_ids':REQ,'loose_id':GROUND,'miner_id':MINER,'miner_name':rows[MINER]['name'],'unselected_addon_id':48255}
 if a.seed_only:print(json.dumps({'status':'GENUINE_SEED_CUSTODY_PASS','seed':initial},indent=2));return
 assert sha(APP/'savedgames/cave_probe_seed.scop')==KNOWN
 post=APP/'savedgames/cave_probe_collected.scop';ph,pe,pr=read(post);assert ph!=KNOWN and (not a.expected_post_sha or ph.lower()==a.expected_post_sha.lower())
 actor=owned(pr,0);box=owned(pr,BOX);assert actor==old_actor|REQ,'actual actor custody differs';assert box=={i:x for i,x in old_box.items()if i not in REQ},'unselected box custody changed';assert pr[MINER]['section']==rows[MINER]['section'] and pr[MINER]['name']==rows[MINER]['name'];assert pr[6137]['name']=='l01_escape_inventory_box_0003' and pr[48262]['parent']==6137,'authored Cordon confiscation box/lock changed'
 print(json.dumps({'status':'ACTUAL_COLLECTION_PACKET_CUSTODY_PASS','seed':initial,'post':{'sha256':ph,'objects':pe['objects'],'actor_owned':actor,'box_children':len(box),'unselected_addon_parent':pr[48255]['parent'],'miner_id':MINER},'scope':'actual custody only, native Lua original predicate/tracker and staged vs ordinary input evidence separately required; no natural Miner route or dialogue claim'},indent=2));assert sha(seed)==KNOWN and sha(APP/'savedgames/cave_probe_seed.scop')==KNOWN and sha(post)==ph
if __name__=='__main__':main()
