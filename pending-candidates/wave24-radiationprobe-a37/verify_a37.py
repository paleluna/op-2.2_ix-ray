#!/usr/bin/env python3
"""Read-only A37 exact seed and actual native log verifier; no game launch or output edits."""
from pathlib import Path
import argparse,sys,struct,hashlib,math,json,re
P=Path(__file__).resolve().parent
R=P.parents[1];sys.path.insert(0,str(R/'tests'))
from audit_save_envelope import decoder,decode,inspect,chunks,need
from audit_npc_weapon_ownership import parse_spawn
M=json.loads((P/'manifest.json').read_text(encoding='utf-8'))
SHA=lambda x:hashlib.sha256(x).hexdigest()
def seedcheck(dev):
 p=(dev/'_appdata_ixray_wave20_globalwnd_a04/savedgames/12334.scop').resolve(strict=True)
 b=p.read_bytes();need(SHA(b)==M['seed']['sha256'] and len(b)==M['seed']['bytes'],'original seed mismatch')
 graph=(dev/'gamedata/game.graph').read_bytes();need(SHA(graph)=='5c7a14b0797150e1770767b7a02609acc84ca20babfd7acf94a566eed00fc35d','original exact graph hash')
 version,nv,ne,nd=struct.unpack_from('<BHII',graph)
 need((version,nv,ne,nd)==(8,11868,29672,1479496),'graph native header')
 at=27;levels={};n=graph[at];at+=1
 for _ in range(n):
  end=graph.index(0,at);name=graph[at:end].decode('ascii');at=end+13;lid=graph[at];at+=1;end=graph.index(0,at);at=end+17;levels[lid]=name
 need(n==65 and at==3234,'graph level header')
 lvl=lambda v:graph[at+42*v+24] if 0<=v<nv else None
 need(levels[lvl(111)]=='l01_escape','actor graph level')
 lzo=decoder(dev/M['bin']/'lzo2.dll');d=decode(b,lzo);e=inspect(d);offset,n=chunks(d)[2];obj=d[offset:offset+n];pos=4;actor=None;own={};near=[]
 for _ in range(e['objects']):
  n=struct.unpack_from('<H',obj,pos)[0];pos+=2;pkt=obj[pos:pos+n];pos+=n;n=struct.unpack_from('<H',obj,pos)[0];pos+=2;upd=obj[pos:pos+n];pos+=n
  rr=parse_spawn(pkt,upd);a=pkt.index(0,2);z=pkt.index(0,a+1);xyz=struct.unpack_from('<fff',pkt,z+3);h=z+27;f=struct.unpack_from('<9H',pkt,h);state=h+18+f[-1]+4;gv=struct.unpack_from('<H',pkt,state)[0]
  if rr.id==0:actor=(xyz,struct.unpack_from('<f',upd,2)[0],gv,pkt[h+18:h+18+f[-1]])
  if rr.parent==0:own[rr.id]=rr.section
  if rr.section.startswith(('rat','dog','flesh','boar','pseudodog','tushkano','bloodsucker','snork','chimera','controller','burer','poltergeist','cat','fracture','zombie','snp_kordon1')) and len(upd)>=6 and lvl(gv)==1:
   hp=struct.unpack_from('<f',upd,2)[0]
   if math.isfinite(hp) and hp>0:near.append((rr.id,rr.section,rr.name,xyz,gv))
 need(actor and actor[2]==111 and abs(actor[1]-.46146851778030396)<1e-7,'exact actor state')
 need(len(own)==17 and sorted(k for k,v in own.items() if v=='medkit')==[46344,46848] and not {'bread','akkumulytor'}&set(own.values()),'native original inventory state')
 nearest=sorted((math.dist(xyz,actor[0]),oid,sec,name,gv) for oid,sec,name,xyz,gv in near)
 need(nearest and nearest[0][0]>47 and nearest[0][1]==6038,'native same-map static screening mismatch')
 need(SHA(p.read_bytes())==M['seed']['sha256'],'source seed changed')
 return {'seed_sha256':SHA(b),'registry_objects':e['objects'],'actor_position':actor[0],'actor_health':actor[1],'actor_graph':actor[2],'raw_actor_client_prefix':actor[3][:24].hex(),'actor_original_items':own,'graph_sha256':SHA(graph),'same_map_static_known_monsters_nearest':nearest[:4],'limitation':'Native saved positions only, live hazard/hostility/condition gate still mandatory; do not infer safety from static state.'}
def result(dev):
 app=(dev/M['target_aliases']['app']).resolve(strict=True)
 need(app.is_relative_to(dev),'isolated appdata only')
 copy=app/'savedgames'/M['seed']['name'];need(SHA(copy.read_bytes())==M['seed']['sha256'],'isolated seed changed')
 proof=app/'op22_ordinary_radiation_a37.probe'; txt=proof.read_text(encoding='utf-8',errors='replace')
 ap=(app/'op22_a37_autopause.probe').read_text(encoding='utf-8',errors='replace')
 terms=[x for x in txt.splitlines() if x.startswith('SIGNED_EXPOSURE_')]; need(len(terms)==1,'native terminal count must be exactly one')
 passed=terms[0].startswith('SIGNED_EXPOSURE_PASS ')
 rx=r'^EXPOSURE_WINDOW phase=(\w+) game_seconds=([0-9.]+) wall_seconds=([0-9.]+) start_rad=([-0-9.]+) end_rad=([-0-9.]+) delta=([-0-9.]+) rate=([-0-9.]+) hp_before=([0-9.]+) hp_after=([0-9.]+)$'
 windows=[]
 for m in re.finditer(rx,txt,re.M):
  phase,*v=m.groups();dt,wall,start,end,delta,rate,hp0,hp1=map(float,v)
  need(8<=dt<=16 and wall>0 and abs(delta-(end-start))<1e-5 and abs(rate-delta/dt)<1e-5,'native window arithmetic')
  windows.append(dict(phase=phase,game_seconds=dt,wall_seconds=wall,start_rad=start,end_rad=end,delta=delta,rate=rate,hp_before=hp0,hp_after=hp1))
 action=re.findall(r'^GENUINE_MEDKIT_BOUND_INPUT known_ids=46344,46848 action=kUSE_MEDKIT dik=(\d+) press_ok=true release_ok=true hp_before=([0-9.]+)$',txt,re.M)
 consumed=re.findall(r'^GENUINE_MEDKIT_NATIVE_CONSUMED id=(\d+) remaining_id=(\d+) actor_hp_before=([0-9.]+) actor_hp_after=([0-9.]+) delta=([0-9.]+) absent_inventory=true absent_server=true no_actor_setters=true$',txt,re.M)
 need(len(action)<=1 and len(consumed)<=1,'native medkit repeated')
 if consumed:
  a,b,h0,h1,dh=consumed[0];need({int(a),int(b)}=={46344,46848} and len(action)==1 and .285<=float(dh)<=.325 and float(h1)>.52 and abs(float(h1)-float(h0)-float(dh))<1e-5,'native genuine medkit contract')
 if passed:
  need('AUTOPAUSE_REAL_RESUME_PASS' in ap,'native load pause restoration')
  need([w['phase'] for w in windows]==['zero','positive','negative'],'exact three signed proof windows')
  z,p,n=windows;need(abs(z['rate'])<=.0008 and p['delta']>=.012 and p['rate']-z['rate']>=.0018 and n['delta']<=-.008 and n['rate']-z['rate']<=-.001,'signed gameplay response thresholds')
  need(all(w['hp_before']>.5 and w['hp_after']>.5 and max(w['start_rad'],w['end_rad'])<.12 for w in windows),'safety threshold recorded')
  need('NATIVE_VICTIM_HIT' not in txt and 'CLEANUP_ORDINARY_TEST_ITEMS created=2 exact_zero_readback=2 no_save=true' in txt and 'sources_zeroed=true' in terms[0],'native zero cleanup/hit proof')
  need(bool(consumed) or 'GENUINE_MEDKIT_SKIPPED already_healthy=true' in txt,'medkit provenance')
  for marker in ('HEALTHY_NATIVE_GATE_PASS','SYNTHETIC_ORDINARY_NON_ARTIFACT_DISPOSABLE_IDS','DEFAULT_ZERO_RUCK_PASS','ACTUAL_POSITIVE_NATIVE_ITEM_SET','ACTUAL_NEGATIVE_NATIVE_ITEM_SET'):need(marker in txt,'missing '+marker)
  match=re.search(r'SYNTHETIC_ORDINARY_NON_ARTIFACT_DISPOSABLE_IDS bread=(\d+) akkumulytor=(\d+)',txt)
  need(match and match[1]!=match[2],'synthetic exact distinct IDs')
 return {'status':'PASS actual signed ordinary-inventory effect' if passed else 'PARTIAL fixture not conclusive','native_medkit_consumption_pass':bool(consumed),'medkit_readback':consumed,'windows':windows,'terminal':terms,'probe_sha256':SHA(proof.read_bytes()),'autopause_sha256':SHA((app/'op22_a37_autopause.probe').read_bytes()),'original_seed_unchanged':True,'isolated_seed_unchanged':True,'files_in_isolated_save_dir':[x.name for x in (app/'savedgames').glob('*.scop')],'limitations':'Require root independently verified natural process exit and real game log; scripted synthetic in-game source identities only, not story acquisition, broad radiation, or save-load contract. Fixture issues no save command; any authored autosave remains isolated.'}
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',required=True,type=Path);p.add_argument('--seed-only',action='store_true');a=p.parse_args();dev=a.game_root.resolve(strict=True);need(dev.name.casefold().endswith(' dev'),'DEV only');out=seedcheck(dev)
 if not a.seed_only:out.update(result(dev))
 print(json.dumps(out,indent=2,ensure_ascii=True))
