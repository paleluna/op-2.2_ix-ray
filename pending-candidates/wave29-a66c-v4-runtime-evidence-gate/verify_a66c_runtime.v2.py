"""Read-only A66c V4 actual terminal evidence gate; existing raw CSE verifier unchanged."""
import argparse,pathlib,re,json,hashlib,subprocess,sys,struct,math
H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
R=pathlib.Path(__file__).resolve().parents[2]
D=pathlib.Path('C:/project/\u041e\u041f-2.2. dev')
APP=D/'_appdata_ixray_wave29_exoprobe_a66c'
RAW=R/'pending-candidates/wave29-a66c-full33-v4-genuine-exo-lifecycle/verify_exo_save.py'
M=RAW.parent/'manifest.sealed.json';MH='35e676f4483a87ae24ed7d23e01acbbe6175013bdbf2809c4524645e2f93bf68'
DEPS={RAW:'ab8abe2889454aa7c1314a6fdd29b9e60da1dd3aa2e53a2c836984f5c5da2cf4',M:MH,R/'pending-candidates/wave13-v137-runtime/v137_runtime_fixture.py':'d8ba4d1f31ca23ef2623d3c5c3d1971aae467abfc0c2d70e56450b2ba31527be',R/'tests/audit_save_envelope.py':'f8ed2a46b4a2bc45d1c03ede5634633c22df7012e432cc49206b908007383700',D/'bin_ixray_wave29_full33_ui_profiles_v4_candidate_a01/lzo2.dll':'98d9c51e17402c8b0c04b91d0879915f92fc4f15bb6f9dade1c666f8153eec8b'}
SEED='b87201bc93a21386109e525d2ee365c5f40676b21af4b07ae16f3be3fb890634'
CAP=re.compile(r'^NATIVE_UI_CAPTURE expected=([a-z0-9_]+) id=(\d+) frame=(\d+) prefix=\S+ requires_actual_native_visual_review=true$')
CUR=re.compile(r'^REVIEWED_CURSOR_POSITION_ONLY verb=([a-z0-9_]+) frame=(\d+) screenshot_sha=([a-f0-9]{64})$')
ACT=re.compile(r'^REVIEWED_NATIVE_CONTEXT_ACTION verb=([a-z0-9_]+) id=(\d+) screenshot_sha=([a-f0-9]{64}) hover_frame=(\d+)$')
TOK=re.compile(r'^A66:(\d+):(\d+):([a-z0-9_]+):(\d+):([\d.]+):([\d.]+):([a-f0-9]{64})$')
def one(t,s):assert t.count(s)==1,('missing/duplicate actual marker',s)
def rows(t,p):return [(i,m.groups()) for i,l in enumerate(t.splitlines()) if (m:=p.fullmatch(l))]
def protocol(mode,t):
 # Normalize only verified raw Windows CRLF for line-oriented regexes; original evidence SHA is unchanged.
 t=t.replace('\r\n','\n');assert '\r' not in t,'unexpected lone CR in phase probe'
 assert 'INCONCLUSIVE' not in t and 'A66_FAILURE_METADATA_RESTORED' not in t
 one(t,'A66_NATIVE_INVENTORY_IDENTITY_PASS root_nonce=');one(t,'A66_NATIVE_METADATA_RESTORED before_actual_close=true')
 one(t,'A66_NATIVE_NAMED_SAVE_REQUEST cold='+('true' if mode=='cold' else 'false'))
 c,p,a=rows(t,CAP),rows(t,CUR),rows(t,ACT);assert len(c)==len(p)==len(a)
 if mode=='attach':
  for marker in ('A66_GENUINE_PRECOLLECTION_READY hp=','A66_STAGED_ORIGINAL_BOX_TRANSFER id=48228 NOT_natural_UI_pickup','A66_STAGED_ORIGINAL_BOX_TRANSFER id=48157 NOT_natural_UI_pickup','A66_NATIVE_CHARGE_PASS same_exo=48228 old_battery=48157 absent_server_client=true charge=1 mass=18','A66_CHARGED_SAVE_PUBLISHED bytes='):one(t,marker)
  eq=re.findall(r'^A66_NATIVE_CUSTODY_PASS exo=48228 battery=48157 box106=true outfit_equipped=(true|false)$',t,re.M);assert len(eq)==1
  verbs=['select_battery','charge'] if eq[0]=='true' else ['select_exo','equip','select_battery','charge']
  assert t.count('A66_NATIVE_EQUIP_PASS same_exo=48228')==(eq[0]=='false')
  assert 'A66_NATIVE_EJECT_PASS' not in t;new=None
 else:
  verbs=['select_exo_eject','eject'];one(t,'A66_COLD_NATIVE_SAME_EXO_CHARGED_PASS exo=48228 old_battery_absent=true mass=18 charge=1')
  q=re.findall(r'^A66_NATIVE_EJECT_PASS same_exo=48228 new_generation_id=(\d+) parent=0 charge=1 mass=16 old_generation_previously_absent=true$',t,re.M);assert len(q)==1;new=int(q[0]);assert new not in (0,1,2,48228,48149,65535)
  assert re.search(r'^A66_FINAL_SAVE_PUBLISHED bytes=\d+ new_battery='+str(new)+r'$',t,re.M) and 'A66_CHARGED_SAVE_PUBLISHED' not in t
 assert [z[1][0] for z in c]==verbs
 ids={'select_battery':48157,'charge':48157,'select_exo':48228,'equip':48228,'select_exo_eject':48228,'eject':48228};out=[]
 for n,((ci,(v,i,f)),(pi,(pv,pf,pd)),(ai,(av,aid,ad,af))) in enumerate(zip(c,p,a),1):
  assert ci<pi<ai and (n==1 or a[n-2][0]<ci) and v==pv==av and int(i)==int(aid)==ids[v] and pd==ad and int(f)<=int(pf)<int(af)
  out.append({'seq':n,'verb':v,'id':int(i),'capture_frame':int(f),'cursor_frame':int(pf),'hover_frame':int(af),'capture_sha256':pd})
 return out,new
def receipt_file(path,sha):
 p=pathlib.Path(path);assert H(p)==sha and p.stat().st_size>0;return p
def in_evidence(p):
 p=p.resolve();assert p.is_relative_to(APP.resolve()) or p.is_relative_to((R/'.local/reports/runtime').resolve()),('outside isolated evidence roots',p);return p
def review(mode,pid,records,x):
 assert x['source_manifest_sha256']==MH and x['phase']==mode and x['pid']==pid
 items=x['screens'];assert len(items)==len(records);seen=set()
 for r,z in zip(records,items):
  for k in ('seq','verb','id','capture_frame','capture_sha256'):assert z[k]==r[k]
  assert z['visual_reviewed'] is True and isinstance(z['reviewer'],str) and z['reviewer'].strip()
  token=in_evidence(receipt_file(z['token_file'],z['token_sha256']));assert token.name=='op22_a66_'+mode+'_step_'+str(r['seq'])+'.txt'
  raw=token.read_text(encoding='ascii').splitlines();assert len(raw)==1
  m=TOK.fullmatch(raw[0]);assert m;seq,fr,verb,i,x,y,dig=m.groups();x,y=float(x),float(y)
  assert int(seq)==r['seq'] and int(fr)==r['capture_frame'] and verb==r['verb'] and int(i)==r['id'] and dig==r['capture_sha256'] and math.isfinite(x) and math.isfinite(y) and 0<=x<1024 and 0<=y<768
  shot=in_evidence(receipt_file(z['capture_file'],dig));assert shot not in seen;seen.add(shot);b=shot.read_bytes();assert len(b)>10000
  if b[:8]==b'\x89PNG\r\n\x1a\n':w,h=struct.unpack_from('>II',b,16);assert w>=1024 and h>=768
  elif len(b)>=18 and b[2] in (2,10) and b[16] in (24,32):w,h=struct.unpack_from('<HH',b,12);assert w>=1024 and h>=768
  else:assert b[:2]==b'\xff\xd8',('not native capture',shot)
 return len(items)
def main():
 a=argparse.ArgumentParser();a.add_argument('--mode',choices=('attach','cold'),required=True)
 for n in ('native-log','phase-probe','official-run-status','review-manifest'):a.add_argument('--'+n,type=pathlib.Path,required=True);a.add_argument('--expected-'+n+'-sha',required=True)
 a.add_argument('--expected-attached-sha',required=True);a.add_argument('--expected-final-sha');a.add_argument('--prior-attach-evidence',type=pathlib.Path);a.add_argument('--expected-prior-attach-evidence-sha');X=a.parse_args()
 for p,h in DEPS.items():receipt_file(p,h)
 for n in ('native_log','phase_probe','official_run_status','review_manifest'):in_evidence(receipt_file(getattr(X,n),getattr(X,'expected_'+n+'_sha')))
 st=json.loads(X.official_run_status.read_bytes())
 assert st['exit_code']==0 and st['natural_exit'] is True and st['remaining_engine_pids']==[] and st['source_seed_sha256']==st['copy_seed_sha256']==SEED
 saves={v['name']:v for v in st['save_files']};expected={'exo_probe_seed.scop','exo_probe_charged.scop'}
 if X.mode=='cold':expected.add('exo_probe_ejected.scop')
 assert set(saves)==expected and saves['exo_probe_seed.scop']['sha256']==SEED and saves['exo_probe_seed.scop']['bytes']==3939958 and saves['exo_probe_charged.scop']['sha256']==X.expected_attached_sha
 for name,o in saves.items():
  p=APP/'savedgames'/name;assert p.is_file() and p.stat().st_size==o['bytes'] and H(p)==o['sha256']
 native=X.native_log.read_bytes().decode('cp1251',errors='replace');probe=X.phase_probe.read_bytes().decode('cp1251',errors='replace')
 assert '[autotest] frames=300 errors=0' in native and '[autotest] RESULT: PASS' in native and all(s not in native for s in ('FATAL ERROR','[LUA] Error','Unknown command: crash'))
 records,new=protocol(X.mode,probe);count=review(X.mode,st['pid'],records,json.loads(X.review_manifest.read_bytes()))
 assert (APP/'op22_a66_exo.expect').read_bytes() in (b'A66 48228 48157\n',b'A66 48228 48157\r\n')
 cmd=[sys.executable,'-B',str(RAW),'--expected-attached-sha',X.expected_attached_sha]
 if X.mode=='attach':assert not X.expected_final_sha and not X.prior_attach_evidence and new is None;cmd+=['--attach-only']
 else:
  assert X.prior_attach_evidence and X.expected_prior_attach_evidence_sha and X.expected_final_sha and new is not None
  prior=json.loads(in_evidence(receipt_file(X.prior_attach_evidence,X.expected_prior_attach_evidence_sha)).read_bytes())
  assert prior['status']=='A66C_ACTUAL_ATTACH_VISUAL_AND_RAW_PACKET_PASS_COLD_PENDING' and prior['source_manifest_sha256']==MH and prior['attached_sha256']==X.expected_attached_sha and prior['seed_sha256']==SEED and prior['pid']!=st['pid']
  assert saves['exo_probe_ejected.scop']['sha256']==X.expected_final_sha and X.expected_final_sha!=X.expected_attached_sha
  cmd+=['--expected-final-sha',X.expected_final_sha,'--expected-new-id',str(new)]
 result=json.loads(subprocess.run(cmd,check=True,capture_output=True,text=True,encoding='utf-8').stdout)
 assert result['status']==('A66_NATIVE_CHARGED_PACKET_PASS' if X.mode=='attach' else 'A66_NATIVE_CHARGE_COLD_EJECT_PACKET_PASS') and result['seed']['sha256']==SEED and result['attach']['sha256']==X.expected_attached_sha
 if X.mode=='cold':assert result['eject']['sha256']==X.expected_final_sha and result['eject']['new_generation_id']==new
 for name,o in saves.items():assert H(APP/'savedgames'/name)==o['sha256']
 print(json.dumps({'status':'A66C_ACTUAL_ATTACH_VISUAL_AND_RAW_PACKET_PASS_COLD_PENDING' if X.mode=='attach' else 'A66C_ACTUAL_CHARGE_COLD_EJECT_VISUAL_AND_RAW_PACKET_PASS','source_manifest_sha256':MH,'pid':st['pid'],'native_frames':300,'native_errors':0,'natural_exit':True,'actual_reviewed_actions':count,'actual_action_records':records,'seed_sha256':SEED,'attached_sha256':X.expected_attached_sha,'final_sha256':X.expected_final_sha,'actual_new_generation_id':new,'raw_packet_verifier_output':result,'official_run_status_sha256':H(X.official_run_status),'phase_probe_sha256':H(X.phase_probe),'native_log_sha256':H(X.native_log),'review_manifest_sha256':H(X.review_manifest),'scope':'Actual original native UI context actions + exact custody/STATE/UPDATE/physical slot7, not natural quest acquisition or physical Windows SDL input. No firing, condition/charge setters or game state forced.'},indent=2))
if __name__=='__main__':main()
