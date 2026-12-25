from pathlib import Path
import hashlib,json,re,sys,math
R=Path(r'C:\git\op-2.2_ix-ray');D=Path(sys.argv[1]).resolve(strict=True);M=json.loads(D.read_bytes());dev=next(x for x in Path(r'C:\project').iterdir()if x.name.endswith('. dev'))
sha=lambda b:hashlib.sha256(b).hexdigest()
original=R/'pending-candidates/wave24-questreload-a33-sealed/A30_NATIVE_PACKET_BASELINE.json'
assert sha(original.read_bytes())=='8fe1ceb8716256915c6c120bb4f65a55c831a28f1b1119325b0f995b6c2adee5'
B=json.loads(original.read_bytes())['f5'];byid={v['id']:v for v in B['restrictors'].values() if v.get('count')==1 and 'id' in v};assert set(byid)==set(range(39458,39464))
mapp=M['target_aliases']['app'];assert mapp.endswith('a42') and mapp.startswith('_appdata_ixray_wave24_')
app=(dev/mapp).resolve(strict=True);assert app.is_relative_to(dev)
def one(pat):
 v=list(app.glob(pat));assert len(v)==1,(pat,v);return v[0]
p=one('*restrictor_diag.probe');s=one('*story.observe');q=one('*questfix*.probe');ap=one('*autopause*.probe')
raw=p.read_bytes();t=raw.decode('utf-8','replace')
rows={}
for line in t.splitlines():
 k=line.split()[0];v=dict(re.findall(r'([A-Za-z0-9_]+)=([^\s]*)',line))
 if 'watch' in v and 'frame' in v:
  a=(k,int(v['watch']));assert a not in rows,a;rows[a]=v
def eq_payload(v,b):
 assert v['server']=='present' and int(v['id'])==b['id']
 assert (v['name'],v['section'],int(v['parent']),int(v['graph']),int(v['node']))==(b['name'],b['section'],b['parent'],b['graph'],b['node'])
 got=tuple(map(float,v['pos'].split(',')));assert all(abs(x-y)<1e-6 for x,y in zip(got,b['position']))
 assert bytes.fromhex(v['ini_hex'])==b['ini'].encode('utf-8') and int(v['ini_n'])==len(b['ini'].encode('utf-8'))
 if v['client']=='present':assert (int(v['client_id']),v['client_name'],v['client_section'])==(b['id'],b['name'],b['section'])
def lookup(label,id):
 assert (label,id) in rows,(label,id,'missing')
 return rows[label,id]
for id in (39459,39460):
 b=byid[id]
 for phase in ('RESTRICTOR_LOAD_EXIT','RESTRICTOR_INIT_ENTER','RECOVERY_EFFECTIVE_FRESH','RESTRICTOR_INIT_EXIT'):
  v=lookup(phase,id);eq_payload(v,b)
  assert v['online']=='true' and v['client']=='present' and v['loaded']=='true'
 a=lookup('RESTRICTOR_LOAD_EXIT',id);b0=lookup('RESTRICTOR_INIT_ENTER',id);c=lookup('RESTRICTOR_INIT_EXIT',id)
 assert all(a[k]=='nil' for k in ('loaded_ini_filename','loaded_section_logic','loaded_active_section','loaded_gulag_name','ini_filename','section_logic','active_section','active_scheme'))
 assert a['initialized']=='false' and b0['initialized']=='false' and c['initialized']=='true'
 assert c['ini_filename']=='<customdata>' and c['section_logic']=='logic' and c['active_section']=='sr_idle' and c['active_scheme']=='sr_idle'
 fresh=lookup('RECOVERY_EFFECTIVE_FRESH',id);assert int(a['frame'])<=int(b0['frame'])<=int(fresh['frame'])<=int(c['frame'])
 print('recovered original initialization',id,'frame',c['frame'],'active',c['active_section'])
for id,b in byid.items():
 st=lookup('HUD_STABLE',id);late=lookup('HUD_LATE',id)
 eq_payload(st,b);eq_payload(late,b)
 assert int(late['frame'])-int(st['frame'])>=120
 for v in (st,late):
  assert v['online'] in ('true','false')
  assert v['client']==('present' if v['online']=='true' else 'absent')
 rel=rows.get(('BEFORE_SCRIPT_RELEASE',id))
 assert rel is None or int(rel['frame'])>int(late['frame']),('early release',id,rel)
 destroy=rows.get(('RESTRICTOR_DESTROY_ENTER',id));assert destroy is None or int(destroy['frame'])>int(late['frame']),('early destroy',id,destroy)
 print('same raw server ID stable+late',id,st['frame'],late['frame'],'online',st['online'],late['online'])
assert 'DIAG_ERROR' not in t
assert {id for (phase,id) in rows if phase=='RECOVERY_EFFECTIVE_FRESH'}=={39459,39460}
obs=s.read_text(encoding='utf-8',errors='replace');assert obs.count('SNAPSHOT_BEGIN=AFTER_RELOAD')==1 and obs.count('SNAPSHOT_END=AFTER_RELOAD')==1
assert 'info.zvezdochet_talk_start=true' in obs and 'task.storyline_eliminate_gunslinger=present objectives=3 [0:in_progress,1:in_progress,2:in_progress]' in obs
assert 'item.medkit=count=1 IDs=39457:39457:medkit:medkit39457:parent=0:client_present' in obs and 'item.wpn_pm=count=1 IDs=39456:39456:wpn_pm:wpn_pm39456:parent=0:client_present' in obs
for k,b in B['restrictors'].items():
 if b.get('count')!=1:continue
 prefix='restrictor.'+k+'=';lines=[l for l in obs.splitlines() if l.startswith(prefix)];assert len(lines)==1 and lines[0].startswith(prefix+f"count=1 IDs={b['id']}:space_restrictor:{b['name']}:parent=65535:")
 assert all(v+'=true' in lines[0] for v in ('pos_exact','ini_exact','graph_exact','node_exact'))
lines=[l for l in obs.splitlines() if l.startswith('restrictor.arhara_dialog.sidor_piyn_sms1=')];assert len(lines)==1
ss=re.match(r'restrictor\.arhara_dialog\.sidor_piyn_sms1=count=1 IDs=(\d+):space_restrictor:',lines[0]);assert ss and int(ss[1]) not in byid and all(k+'=true' in lines[0] for k in ('pos_exact','ini_exact','graph_exact','node_exact'))
assert 'PASS_STRUCTURAL' in q.read_text(encoding='utf-8',errors='replace')
assert 'AUTOPAUSE_REAL_RESUME_PASS' in ap.read_text(encoding='utf-8',errors='replace')
seed=M['seed'];copy=app/'savedgames'/(seed['copy_basename']+'.scop');assert sha(copy.read_bytes())==seed['sha256']=='60a5e9fe7d0a82a89c8fefbaaeda848ef7618f29377c87c8c05570b4c3d2b3fc'
print('INDEPENDENT_A42_NATIVE_RUNTIME_LIFECYCLE_SAME_IDS_PASS',json.dumps({'raw_sha256':sha(raw),'observer_sha256':sha(s.read_bytes()),'driver_sha256':sha(q.read_bytes()),'autopause_sha256':sha(ap.read_bytes()),'seed_sha256':sha(copy.read_bytes()),'sidor_new_id':ss[1],'limitation':'requires independently confirmed official process exit/native frames/fatal absence; structural runtime same IDs only, no completed-nil native disposal test'},ensure_ascii=True))
