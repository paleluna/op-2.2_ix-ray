#!/usr/bin/env python3
"""Read-only independent A30 exact native F5 and later autosave packet baseline."""
import hashlib, importlib.util, json, math, os, pathlib, struct, sys
sys.dont_write_bytecode=True
R=pathlib.Path('C:/git/op-2.2_ix-ray')
D=pathlib.Path('C:/project/\u041e\u041f-2.2. dev')
APP=D/'_appdata_ixray_wave24_questprobe_a30'
LZO=D/'bin_ixray_wave24_safeui_candidate_a19'/'lzo2.dll'
F5='60a5e9fe7d0a82a89c8fefbaaeda848ef7618f29377c87c8c05570b4c3d2b3fc'
AUTO='838d8fd54b009165d561d8a1a3bbecb90fbfef7d4968ed01991ab1c87ce7aba3'
RECEIPT='d55bda63f06470eea50a34fd4753992e72cc689cd0a2cacbff4284ad678dd347'
OBS='051a14f905d2f13e7797f314d41bacaaf3390714374d5f0d0df36d1d795025b4'
SPECS=[
('buusty_dialog.koshmar_peshera',39458,(-136.4626464,2.6658339,27.6743106),7033,2866,8.0,'on_actor_inside = {+zvezdochet_talk_start} nil %=buusty_dialog.koshmar_peshera%'),
('arhara_dialog.moroz_sms',39459,(-225.412872314453,-20.2424755096436,-147.42),29122,47,10.35,'on_actor_inside = nil %=arhara_dialog.moroz_sms%'),
('arhara_dialog.kanal_sms',39460,(88.9789886474609,-7.53719186782837,305.2),385782,190,20.05,'on_actor_inside = nil %=arhara_dialog.kanal_sms%'),
('arhara_dialog.garbage_adren_sms',39461,(-159.426651000977,.0154429972171783,2.05),59896,318,12.05,'on_actor_inside = nil %=arhara_dialog.garbage_adren_sms%'),
('arhara_dialog.gar_naemn_grup1_sms',39462,(144.31184387207,-3.50784492492676,146.11),301238,374,8.75,'on_actor_inside = nil %=arhara_dialog.gar_naemn_grup1_sms +sval_naem_grup1%'),
('arhara_dialog.lysyi_sms',39463,(27.4400005340576,1.11000001430511,231.35),200762,359,20.05,'on_actor_inside = nil %=arhara_dialog.lysyi_sms%'),
('arhara_dialog.sidor_piyn_sms1',39680,(-249.147430419922,-24.8009071350098,-134.543884277344),10444,7,2.2,'on_actor_inside = {-arhara_shaxter_start} nil %=arhara_dialog.sidor_piyn_sms1%')]
TASK='storyline_eliminate_gunslinger'
GIFTS={39456:'wpn_pm',39457:'medkit'}
def sha(b):return hashlib.sha256(b).hexdigest()
def load(n,p):
 s=importlib.util.spec_from_file_location(n,p); m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
os.add_dll_directory(str(LZO.parent))
env=load('envelope',R/'tests/audit_save_envelope.py')
packet=load('packets',R/'pending-candidates/wave13-v137-runtime/v137_runtime_fixture.py').Packet
def findall(b,word):
 i=-1
 while True:
  i=b.find(word,i+1)
  if i<0:return
  yield i
def vec(p):
 n=p.take('I');assert n<=10000;return [p.z() for _ in range(n)]
def objective(p):
 st,kind,recv,finish,total,timer,idx=p.take('IIQQQQH')
 title,desc,article,article_key=(p.z() for _ in range(4))
 helper=[vec(p) for _ in range(4)]
 rect=p.take('4f');icon=p.z();enabled=p.take('B');hint=p.z();loc=p.z();mid=p.take('H')
 info=[vec(p) for _ in range(4)]
 assert st in (0,1,2,65535) and kind in (0,1,2,65535) and enabled in (0,1) and all(math.isfinite(x) for x in rect)
 return dict(index=idx,state=st,kind=kind,receive_time=recv,finish_time=finish,title=title,description=desc,article=article,article_key=article_key,map_object=mid,map_type=loc,helper=helper,info_conditions=info)
def task_registry_record(reg):
 # Exact single-owner, one-task registry prefix, followed by CGameTask::save
 needle=struct.pack('<IHI',1,0,1)+TASK.encode()+b'\0'
 offsets=list(findall(reg,needle));assert len(offsets)==1, offsets
 p=packet(reg[offsets[0]:]);assert p.take('IHI')==(1,0,1);assert p.z()==TASK
 pri=p.take('I');objs=[objective(p)];n=p.take('I');assert n==2
 objs += [objective(p) for _ in range(n)];active=p.take('H');active_names=[p.z() for _ in range(3)]
 assert [o['index'] for o in objs]==[0,1,2] and all(o['state']==1 for o in objs)
 assert active in (1,2) and active_names[0]==TASK and active_names[1:]==['',''], (active,active_names)
 # There are two task-ID occurrences: one real task, one active task; reject duplicates.
 assert len(list(findall(reg,TASK.encode()+b'\0')))==2
 return dict(id=TASK,owner=0,registry_count=1,priority=pri,objectives=objs,active_objective=active,active_task_names=active_names,record_offset=offsets[0],record_bytes=p.p,record_sha256=sha(p.b[:p.p]))
def flags(reg):
 p=packet(reg);n=p.take('I');assert n<10000
 out={}
 for _ in range(n):
  owner,c=p.take('HI');assert owner not in out and c<10000
  q={}
  for k in range(c):
   f,t=p.z(),p.take('Q');assert f not in q;q[f]=t
  out[owner]=q
 assert set(('x_first_run','global_dialogs','zvezdochet_talk_start'))<=out[0].keys()
 assert not set(('helping_fox','kordon_doctor_dialog_start','peshera_go','arhara_shaxter_start','encyclopedy','open_door_sidor','save_prohibited','teleport_started','biznes_remove_special_item','agroprom_military_case'))&out[0].keys()
 return out[0]
def close(a,b,t=.00004):return math.isfinite(a) and abs(a-b)<t
def state_restrictor(row):
 p=packet(row['state']);graph,dist,direct,node,flags=p.take('HfIII');ini=p.z();sid,spawn_sid=p.take('II');n=p.take('B');shapes=[]
 for _ in range(n):
  typ=p.take('B')
  if typ==0:shapes.append((typ,p.take('4f')))
  elif typ==1:shapes.append((typ,p.take('12f')))
  else:raise ValueError('bad shape')
 rt=p.take('B');assert not p.rest()
 return dict(graph=graph,node=node,ini=ini,story_id=sid,spawn_story_id=spawn_sid,shapes=shapes,restrictor_type=rt,state_sha256=sha(row['state']))
def inspect(path,wanted,objects,include7):
 blob=path.read_bytes();assert sha(blob)==wanted
 data=env.decode(blob,env.decoder(LZO));e=env.inspect(data);assert e['objects']==objects
 chunks=env.chunks(data);off,n=chunks[2];p=packet(data[off:off+n]);assert p.take('I')==objects
 rows={}
 for _ in range(objects):
  n=p.take('H');sp=p.b[p.p:p.p+n];p.skip(n);m=p.take('H');up=p.b[p.p:p.p+m];p.skip(m)
  q=packet(sp);assert q.take('H')==1;sec=q.z();name=q.z();q.skip(2);pos=q.take('3f');angles=q.take('3f')
  resp,id,parent,phantom,flagsv,ver,gtype,script,cdlen=q.take('9H');assert ver==137 and id not in rows
  q.skip(cdlen);spawn=q.take('H');start=q.p;size=q.take('H');assert start+size==len(sp)
  rows[id]=dict(id=id,section=sec,name=name,parent=parent,pos=pos,state=q.rest(),update=up)
 assert not p.rest()
 off,n=chunks[9];reg=data[off:off+n];actorflags=flags(reg);task=task_registry_record(reg)
 owned={id:r['section'] for id,r in rows.items() if r['parent']==0};assert owned=={1:'device_torch',2:'device_pda',**GIFTS},owned
 all_restr={id:state_restrictor(r) for id,r in rows.items() if r['section']=='space_restrictor'}
 checked={}
 for k,(marker,id,pos,node,graph,radius,cond) in enumerate(SPECS):
  matches=[(rid,st) for rid,st in all_restr.items() if marker in st['ini']]
  if k==6 and not include7:
   assert not matches;checked[marker]=dict(count=0,expected_delayed=True);continue
  assert [rid for rid,st in matches]==[id],(marker,matches)
  st=matches[0][1];r=rows[id];assert r['name']==f'space_restrictor{id}' and r['parent']==65535
  assert all(close(x,y) for x,y in zip(r['pos'],pos)),(marker,r['pos'],pos)
  assert st['ini']=='[logic]\nactive = sr_idle\n[sr_idle]\n'+cond and st['graph']==graph and st['node']==node
  assert len(st['shapes'])==1 and st['shapes'][0][0]==0 and all(close(x,0) for x in st['shapes'][0][1][:3]) and close(st['shapes'][0][1][3],radius),(marker,st['shapes'])
  checked[marker]=dict(count=1,id=id,section=r['section'],name=r['name'],parent=r['parent'],position=r['pos'],**st)
 off,n=chunks[0xa];marshal=data[off:off+n];pend=b'spawn_restrictor.sidor_podval_sr()';marks=list(findall(marshal,pend))
 assert sha(path.read_bytes())==wanted
 return dict(filename=path.name,sha256=wanted,bytes=len(blob),objects=objects,registry_sha256=sha(reg),actor_flags=actorflags,task=task,actor_owned=owned,gift_records={str(i):dict(section=rows[i]['section'],name=rows[i]['name'],parent=rows[i]['parent'],state_sha256=sha(rows[i]['state'])) for i in GIFTS},restrictors=checked,marshal_delayed_callback_literal_count=len(marks),scope='Exact authored marker/shape geometry and task record, actor info registry and persisted custody; no native load or full Marshal decoding.')
def main():
 receipt=R/'docs/WAVE24_A30_GENUINE_QUEST_SAVE_RUNTIME_VERIFIED.json';observer=APP/'op22_a30_story.observe'
 assert sha(receipt.read_bytes())==RECEIPT and sha(observer.read_bytes())==OBS
 rr=json.loads(receipt.read_text(encoding='utf-8-sig'));assert rr['exit_code']==0 and rr['natural_exit']
 files={sha(p.read_bytes()):p for p in (APP/'savedgames').glob('*.scop') if p.stat().st_size in (3884061,3884114)}
 assert files.keys()=={F5,AUTO}
 f=inspect(files[F5],F5,32708,False);a=inspect(files[AUTO],AUTO,32709,True);assert f['registry_sha256']==a['registry_sha256']
 assert f['marshal_delayed_callback_literal_count']==1 and a['marshal_delayed_callback_literal_count']==0
 src=D/'_op22_wave23_npcprobe_scripts_a13'/'spawn_restrictor.script'; text=src.read_bytes();assert text.count(b'timer("run", 2, "spawn_restrictor.sidor_podval_sr()")')==1
 assert f['actor_flags']==a['actor_flags'] and f['task']==a['task'] and f['actor_owned']==a['actor_owned']
 for marker,*_ in SPECS[:6]:
  assert f['restrictors'][marker]==a['restrictors'][marker]
 return dict(status='A30_EXACT_F5_PACKET_BASELINE_PASS',receipt_sha256=RECEIPT,story_observer_sha256=OBS,f5=f,autosave=a,delayed_sidor='Absent in F5, exact separate authored restrictor 39680 in later autosave. Callback scheduled by original two-second timer; do not require its later ID on reloading F5. Literal count informative only, no Marshal semantic decoding.')
if __name__=='__main__':print(json.dumps(main(),indent=2,ensure_ascii=True))

