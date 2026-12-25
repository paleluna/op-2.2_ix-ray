"""Read-only A43 native post-save + separately cold observer compare. Never writes."""
import hashlib,importlib.util,json,math,os,pathlib,re,struct,argparse
R=pathlib.Path('C:/git/op-2.2_ix-ray');D=pathlib.Path('C:/project/\u041e\u041f-2.2. dev')
BROOT=R/'pending-candidates/wave24-questreload-a33-sealed'
A40=R/'pending-candidates/wave24-restrictor-lossdiag-a40/A40_CLIENTDATA_BASELINE.json'
LZO=D/'bin_ixray_wave24_safeui_candidate_a19/lzo2.dll'
F5='60a5e9fe7d0a82a89c8fefbaaeda848ef7618f29377c87c8c05570b4c3d2b3fc'
def h(b):return hashlib.sha256(b).hexdigest()
def load(n,p):
 s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
m=load('baseline',BROOT/'verify_a30_native_packet.py')
base=(BROOT/'A30_NATIVE_PACKET_BASELINE.json').read_bytes();assert h(base)=='8fe1ceb8716256915c6c120bb4f65a55c831a28f1b1119325b0f995b6c2adee5';B=json.loads(base)
SEED=next(p for p in (D/'_appdata_ixray_wave24_questprobe_a30/savedgames').glob('*.scop') if p.stat().st_size==3884061 and h(p.read_bytes())==F5)
P=D/'_appdata_ixray_wave24_questfix_a43';C=D/'_appdata_ixray_wave24_questfix_a43cold'
def labels(b):
 if not b:return []
 a=[];p=0
 for _ in range(4):
  n=b.find(b'\0',p);assert n>=p
  a.append(b[p:n].decode('cp1251'));p=n+1
 return a
def read(path,sha,seed):
 b=path.read_bytes();assert h(b)==sha
 data=m.env.decode(b,m.env.decoder(LZO));e=m.env.inspect(data);ch=m.env.chunks(data);off,n=ch[2];p=m.packet(data[off:off+n]);n=p.take('I');assert n==e['objects']
 rows={}
 for _ in range(n):
  n=p.take('H');sp=p.b[p.p:p.p+n];p.skip(n);n=p.take('H');up=p.b[p.p:p.p+n];p.skip(n)
  q=m.packet(sp);assert q.take('H')==1;sec=q.z();name=q.z();q.skip(2);pos=q.take('3f');angles=q.take('3f')
  resp,i,parent,phantom,flagsv,ver,gtype,script,cdlen=q.take('9H');assert ver==137 and i not in rows
  cd=q.b[q.p:q.p+cdlen];q.skip(cdlen);spawn=q.take('H');start=q.p;size=q.take('H');assert size>=2 and start+size==len(sp)
  rows[i]={'id':i,'section':sec,'name':name,'parent':parent,'pos':pos,'state':q.rest(),'update':up,'client':cd}
 assert not p.rest()
 off,n=ch[9];reg=data[off:off+n];flags=m.flags(reg);task=m.task_registry_record(reg)
 owned={id:r['section'] for id,r in rows.items() if r['parent']==0};assert owned=={1:'device_torch',2:'device_pda',39456:'wpn_pm',39457:'medkit'}
 # Registry task identity/objective details and states must remain, with runtime record SHA separately reported.
 bt=B['f5']['task'];assert task['id']==bt['id'] and task['owner']==bt['owner'] and task['registry_count']==1
 for x,y in zip(task['objectives'],bt['objectives']):
  for key in ('index','state','kind','title','description','article','article_key','map_object','map_type','helper','info_conditions'):assert x[key]==y[key],(key,x[key],y[key])
 allr={i:m.state_restrictor(r) for i,r in rows.items() if r['section']=='space_restrictor'};out={}
 for idx,(marker,expected,pos,node,graph,radius,cond) in enumerate(m.SPECS):
  matches=[(i,s) for i,s in allr.items() if marker in s['ini']]
  if idx==6 and seed:assert not matches;continue
  assert len(matches)==1,(marker,matches)
  i,s=matches[0];r=rows[i]
  if idx<6:assert i==expected
  assert r['name']==f'space_restrictor{i:04d}' and r['parent']==65535
  assert all(m.close(x,y) for x,y in zip(r['pos'],pos))
  assert s['ini']=='[logic]\nactive = sr_idle\n[sr_idle]\n'+cond and s['graph']==graph and s['node']==node
  assert len(s['shapes'])==1 and s['shapes'][0][0]==0 and all(m.close(x,0) for x in s['shapes'][0][1][:3]) and m.close(s['shapes'][0][1][3],radius)
  ref=B['f5']['restrictors'][marker] if idx<6 else B['autosave']['restrictors'][marker]
  assert s['story_id']==ref['story_id'] and s['spawn_story_id']==ref['spawn_story_id'] and s['restrictor_type']==ref['restrictor_type']
  cd=r['client'];cdlabels=labels(cd)
  if i in (39459,39460):
   if seed:assert len(cd)==13 and cdlabels==['','','','']
   else:assert len(cd)>13 and cdlabels==['<customdata>','logic','sr_idle','']
  elif idx==6:assert len(cd)>13 and cdlabels==['<customdata>','logic','sr_idle','']
  out[marker]={'id':i,'state_sha256':s['state_sha256'],'state_exact_prior':s['state_sha256']==ref['state_sha256'],'graph':graph,'node':node,'radius':radius,'client_data_bytes':len(cd),'client_data_sha256':h(cd),'first_four_stringZ':cdlabels}
 off,n=ch[10];mar=data[off:off+n];pending=mar.count(b'spawn_restrictor.sidor_podval_sr()');assert pending==(1 if seed else 0),pending
 assert h(path.read_bytes())==sha
 return {'sha256':sha,'bytes':len(b),'objects':e['objects'],'actor_owned':owned,'actor_flags':flags,'task_id':task['id'],'task_states':[o['state'] for o in task['objectives']],'task_record_sha256':task['record_sha256'],'task_record_exact_baseline':task['record_sha256']==bt['record_sha256'],'restrictors':out,'marshal_delayed_literal_count':pending}
def readprobe(app,name):
 q=app/f'op22_questfix_{name}.probe';t=q.read_text(encoding='ascii');assert 'PARTIAL' not in t and t.count('A43_PERSISTENCE_DONE PASS')==1
 return t
def marker(t,phase,i):
 assert t.count(f'A43_EXACT_STATE phase={phase} six=39458,39459,39460,39461,39462,39463 sidor={i} delayed_count=1 gifts=39456,39457 task=1,1,1 actual_flags=true')==1
def mode():
 a=argparse.ArgumentParser();a.add_argument('--baseline-only',action='store_true');a.add_argument('--phase',choices=['post','cold']);a.add_argument('--expected-post-sha');x=a.parse_args()
 seed=read(SEED,F5,True)
 if x.baseline_only:print(json.dumps({'status':'A43_REAL_A30_BASELINE_PACKET_PASS','seed':seed},indent=2));return
 assert x.phase and x.expected_post_sha and re.fullmatch('[a-f0-9]{64}',x.expected_post_sha)
 assert h((P/'savedgames/quest43.scop').read_bytes())==F5
 post=P/'savedgames/quest43_persisted.scop';v=read(post,x.expected_post_sha,False);sid=v['restrictors']['arhara_dialog.sidor_piyn_sms1']['id']
 t=readprobe(P,'a43');marker(t,'BEFORE_SAVE',sid);marker(t,'AFTER_SAVE',sid)
 assert t.count('A43_NATIVE_NAMED_SAVE_REQUEST quest43_persisted')==1 and t.count('A43_SAVE_PUBLISHED')==1 and f'sidor={sid} one_native_save=true' in t
 assert len(list((P/'savedgames').glob('*.scop')))==2
 for k in (39459,39460,sid):assert t.count(f'A43_ACTIVE_NATIVE_BINDER id={k} client=true inside=false ini=<customdata> logic=logic active_section=sr_idle active_scheme=sr_idle')==2
 if x.phase=='cold':
  copy=C/'savedgames/quest43_persisted.scop';assert h(copy.read_bytes())==x.expected_post_sha
  ct=readprobe(C,'a43cold');marker(ct,'AFTER_RELOAD',sid)
  assert ct.count(f'A43_COLD_SAME_IDS_ACTIVE_PASS sidor={sid} no_save=true')==1 and 'A43_NATIVE_NAMED_SAVE_REQUEST' not in ct
  assert (C/'quest43_expected.txt').read_text(encoding='ascii').strip()==f'A43 {sid} {x.expected_post_sha}' and len(list((C/'savedgames').glob('*.scop')))==1
  for k in (39459,39460,sid):assert ct.count(f'A43_ACTIVE_NATIVE_BINDER id={k} client=true inside=false ini=<customdata> logic=logic active_section=sr_idle active_scheme=sr_idle')==1
  assert h(copy.read_bytes())==x.expected_post_sha
 assert h(post.read_bytes())==x.expected_post_sha and h(SEED.read_bytes())==F5
 print(json.dumps({'status':'A43_POST_PACKET_AND_NATIVE_PROBE_PASS' if x.phase=='post' else 'A43_POST_AND_SEPARATE_COLD_SAME_ID_NATIVE_PROBE_PASS','seed_sha256':F5,'post':v,'expected_cold_token':f'A43 {sid} {x.expected_post_sha}','limitations':'Runtime official clean exits and staged exact v2 fix verified separately. Marshal callback literal count is evidence only; original actual Sidor count and same ID across cold independently checked.'},indent=2))
if __name__=='__main__':mode()
