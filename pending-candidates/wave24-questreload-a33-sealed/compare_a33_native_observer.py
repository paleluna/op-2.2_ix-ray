#!/usr/bin/env python3
"""Read-only compare A33 actual observer with exact A30 sealed native packet. No game launch."""
import hashlib,json,pathlib,re,sys
D=pathlib.Path(__file__).resolve().parent
M=json.loads((D/'A33_QUESTRELOAD_MANIFEST.json').read_text(encoding='utf-8'))
BASE=(D/'A30_NATIVE_PACKET_BASELINE.json').read_bytes()
sh=lambda b:hashlib.sha256(b).hexdigest()
assert sh(BASE)==M['seed']['packet_baseline_sha256']
B=json.loads(BASE)['f5']
DEV=pathlib.Path('C:/project/\u041e\u041f-2.2. dev')
APP=DEV/M['target_aliases']['app']
source=DEV/M['source_aliases']['app']/'savedgames'/M['seed']['source_filename']
copy=APP/'savedgames'/'quest33.scop'
assert source.stat().st_size==copy.stat().st_size==M['seed']['bytes']
assert sh(source.read_bytes())==sh(copy.read_bytes())==M['seed']['sha256']
obs=APP/'op22_a33_story.observe'
raw=obs.read_bytes();text=raw.decode('ascii')
assert text.count('SNAPSHOT_BEGIN=AFTER_RELOAD ')==1 and text.count('SNAPSHOT_END=AFTER_RELOAD')==1
lines=text.splitlines()
fields={}
for l in lines:
 k,v=l.split('=',1);assert k not in fields,k;fields[k]=v
assert fields['info.zvezdochet_talk_start']=='true'
for k in ('helping_fox','kordon_doctor_dialog_start','peshera_go','arhara_shaxter_start','encyclopedy','open_door_sidor','save_prohibited','teleport_started','biznes_remove_special_item','agroprom_military_case'):
 assert fields['info.'+k]=='false',k
assert fields['task.storyline_eliminate_gunslinger']=='present objectives=3 [0:in_progress,1:in_progress,2:in_progress]'
for i,section in B['actor_owned'].items():
 expected=f'count=1 IDs={i}:{i}:{section}:{section}{int(i):04d}:parent=0:client_present'
 assert fields['item.'+section]==expected,(section,fields['item.'+section],expected)
for name,entry in B['restrictors'].items():
 s=fields['restrictor.'+name]
 if entry['count']==0:
  if s=='count=0 IDs=': delayed={'status':'NOT_OBSERVED_AT_SNAPSHOT','reason':'original pending callback may not yet be due'}
  else:
   m=re.fullmatch(r'count=1 IDs=(\d+):space_restrictor:space_restrictor(\d+):parent=65535:(server_only|client_present):actual_pos=([^:]+):expected_pos=([^:]+):pos_tolerance=\.03:pos_exact=true:ini_exact=true:graph_exact=true:node_exact=true',s)
   assert m and m[1]==m[2],s
   delayed={'status':'OBSERVED_EXACTLY_ONCE','new_runtime_id':int(m[1])}
  continue
 prefix=f"count=1 IDs={entry['id']}:space_restrictor:{entry['name']}:parent=65535:"
 assert s.startswith(prefix),s
 assert s.endswith(':pos_exact=true:ini_exact=true:graph_exact=true:node_exact=true'),s
 v=re.search(r':actual_pos=([^:]+):expected_pos=',s)
 assert v and all(abs(float(a)-float(b))<.03 for a,b in zip(v[1].split(','),entry['position'])),(name,s)
probe=(APP/'op22_questreload_a33.probe').read_text(encoding='ascii')
assert probe.count('A33_RELOAD_DONE PASS_STRUCTURAL')==1 and probe.count('A33_NATIVE_HUD_RESTORED')==1 and 'PARTIAL' not in probe
out={'status':'A33_SAME_ID_STRUCTURAL_OBSERVER_PASS','seed_sha256':M['seed']['sha256'],'observer_sha256':sh(raw),'gift_ids':M['seed']['expected_gift_ids'],'restrictor_ids':M['seed']['expected_restrictor_ids'],'delayed_sidor':delayed,'scope':'Same six registry IDs and live exact INI/graph/node/position, actor custody/task/flag. Actual official native clean exit and native rendered HUD validated separately by stage runner. Geometry radii verified in A30 input packet, not directly re-read after load.'}
print(json.dumps(out,indent=2,ensure_ascii=True))

