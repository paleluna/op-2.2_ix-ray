"""Read-only A62e exact native-call diagnostic. No game state writes, no save or cold."""
import argparse,pathlib,json,re,hashlib
H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
SEED='b87201bc93a21386109e525d2ee365c5f40676b21af4b07ae16f3be3fb890634'
STAGES=['wrapper_enter','before_can_attach','after_can_attach','wrapper_before_attach','native_attach_enter','native_result','before_destroy','after_destroy','before_UpdateAltScope','after_UpdateAltScope','before_UpdateAddonsVisibility','after_UpdateAddonsVisibility','before_UpdateHUDAddonsVisibility','after_UpdateHUDAddonsVisibility','before_ProcessScope','after_ProcessScope','before_InitAddons','after_InitAddons','native_return_true','wrapper_after_attach','wrapper_return']
M=re.compile(r'~ A62E_NATIVE_RETURN seq=(\d+) frame=(\d+) weapon=(\d+) item=(\d+) stage=([A-Za-z_]+) value=(-?\d+)')
def classify(native,probe,diag):
 rows=[(int(a),int(b),int(w),int(i),tag,int(v)) for a,b,w,i,tag,v in M.findall(native)]
 # Reject any malformed/truncated marker; never silently drop diagnostic records.
 assert native.count('A62E_NATIVE_RETURN seq=')==len(rows) and len(rows)<=32
 assert all(s==n+1 and w==48257 and i==48255 for n,(s,f,w,i,t,v) in enumerate(rows))
 assert all(rows[i][1]<=rows[i+1][1] for i in range(len(rows)-1))
 names=[x[4] for x in rows]
 assert len(names)==len(set(names))
 values={x[4]:x[5] for x in rows}
 assert 'A62D_NATIVE_OUTSIDE_WATCHDOG actual=0 original_reason=' in probe
 assert probe.count('A62D_NATIVE_OUTSIDE_WATCHDOG actual=0 original_reason=')==1
 assert probe.count('A62C_NATIVE_SP_ATTACH_REQUEST')==1
 assert 'A62C_NATIVE_TRANSFER_CUSTODY_PASS id=48257 parent=0 actor_owned=true original_slot14=true' in probe
 assert 'A62C_NATIVE_TRANSFER_CUSTODY_PASS id=48255 parent=0 actor_owned=true' in probe
 tags=re.findall(r'A62C_DIAG tag=([A-Za-z_]+)',diag)
 assert tags.count('native_attach_before')==1
 assert len(tags)<=32
 drop=['callback_drop','level_tasks','amk_drop','inventory_drop','sak_drop','chess_drop']
 expected_drop=['actor_drop_enter']+[pre+'_'+tag for tag in drop for pre in ('before','after')]
 d=[t for t in tags if t in expected_drop]
 assert d==expected_drop[:len(d)]
 lua_return=probe.count('A62C_NATIVE_ATTACH_CALL_RETURNED')==1
 state_readback=probe.count('A62C_DIAGNOSTIC_NATIVE_ATTACH_STATE_PASS weapon=48257 scope=true old_addon_absent=true no_save_no_cold')==1
 assert not state_readback or lua_return
 assert 'Unknown command: crash' not in native and 'original_abort' not in tags
 # CanAttach false is a genuine refusal, not a missing return. After native_result false
 # the inherited original Attach path may return; do not assert undocumented internals.
 refusal=(values.get('after_can_attach')==0)
 inherited=(values.get('native_result')==0)
 if refusal:
  branch=STAGES[:3]+['wrapper_return']
 elif inherited:
  branch=STAGES[:6]+['wrapper_after_attach','wrapper_return']
 else:
  branch=STAGES
 assert names==branch[:len(names)],('unexpected marker order',names,branch)
 ones={'wrapper_enter','native_attach_enter','native_return_true','wrapper_return'}
 booleans={'after_can_attach','native_result','wrapper_after_attach'}
 assert all((v==1 if t in ones else v in (0,1) if t in booleans else v==-1) for _,_,_,_,t,v in rows)
 if not rows: status='PARTIAL_EXACT_NATIVE_PROBE_GATE_NOT_ADMITTED_OR_BINDING_NOT_REACHED'
 elif refusal:status='PARTIAL_NATIVE_CANATTACH_REFUSED_ORIGINAL_CALL'
 elif inherited:status='PARTIAL_NATIVE_SCOPE_PATH_NOT_SELECTED'
 elif names==STAGES:
  assert values['wrapper_after_attach']==1
  if state_readback and lua_return:status='PASS_SCOPED_NATIVE_BINDING_RETURN_AND_ACTUAL_INSTALLED_CUSTODY_NO_SAVE'
  elif lua_return:status='PARTIAL_NATIVE_AND_LUA_RETURNED_NO_INSTALLED_READBACK'
  else:status='PARTIAL_NATIVE_CPP_RETURNED_LUA_RETURN_UNOBSERVED'
 else:status='PARTIAL_NATIVE_CALL_BOUNDARY_PREFIX_ONLY'
 assert not lua_return or 'wrapper_return' in names
 return {'status':status,'native_marker_count':len(rows),'last_native_marker':names[-1] if names else None,'next_expected_native_marker':branch[len(names)] if len(names)<len(branch) else None,'native_cpp_return_observed':'wrapper_return' in names,'lua_return_observed':lua_return,'installed_readback_observed':state_readback,'original_drop_pairs_completed':d==expected_drop,'raw_marker_frames':rows,'scope':'Test-only exact marker protocol. No named save, cold, production fix, physical drag or campaign implication.'}
def main():
 a=argparse.ArgumentParser()
 for n in ('native-log','lua-probe','diag-probe','official-run-status','seed-copy'):
  a.add_argument('--'+n,type=pathlib.Path,required=True)
 for n in ('native-log','lua-probe','diag-probe','official-run-status'):
  a.add_argument('--expected-'+n+'-sha',required=True)
 q=a.parse_args()
 for n in ('native_log','lua_probe','diag_probe','official_run_status'):
  p=getattr(q,n);assert H(p)==getattr(q,'expected_'+n+'_sha') and p.stat().st_size>0
 assert H(q.seed_copy)==SEED
 st=json.loads(q.official_run_status.read_bytes())
 assert st['exit_code']==0 and st['natural_exit'] is True and st['remaining_engine_pids']==[] and st['source_seed_sha256']==st['copy_seed_sha256']==SEED
 assert len(st['save_files'])==1 and st['save_files'][0]['name']=='addon_probe_seed.scop' and st['save_files'][0]['sha256']==SEED and st['save_files'][0]['bytes']==3939958
 native=q.native_log.read_bytes().decode('cp1251',errors='replace')
 probe=q.lua_probe.read_bytes().decode('cp1251',errors='replace')
 diag=q.diag_probe.read_bytes().decode('cp1251',errors='replace')
 assert '[autotest] frames=300 errors=0' in native and '[autotest] RESULT: PASS' in native and 'FATAL ERROR' not in native and '[LUA] Error' not in native
 result=classify(native,probe,diag)
 print(json.dumps({**result,'natural_exit':True,'native_frames':300,'native_errors':0,'raw_receipt_sha256':H(q.official_run_status),'seed_sha256':SEED,'native_log_sha256':H(q.native_log),'lua_probe_sha256':H(q.lua_probe),'diag_probe_sha256':H(q.diag_probe)},indent=2))
if __name__=='__main__':main()
