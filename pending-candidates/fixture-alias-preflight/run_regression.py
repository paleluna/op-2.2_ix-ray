from pathlib import Path
import runpy,subprocess,sys,json,hashlib
p=Path(r'C:\git\op-2.2_ix-ray\pending-candidates')
d=p/'fixture-alias-preflight'
v=d/'verify_fixture_aliases_v2.py'
f=runpy.run_path(str(v)); H=lambda x:hashlib.sha256(x).hexdigest()
testspec=[
('wave27-a56-safe-close-encoding-diag/manifest.sealed.json',1,2),
('wave27-a56b-safe-close-encoding-diag/manifest.sealed.json',0,0),
('wave27-native-trade-a55/A55_NATIVE_TRADE_MANIFEST.json',1,8),
('wave27-native-trade-a55b/A55B_NATIVE_TRADE_MANIFEST.json',0,0),
('wave25-a48-weapon-ui-sealed/manifest.json',0,0),
('wave25-camera-state-a46/A46_CAMERA_STATE_MANIFEST.json',0,0),
('wave25-completed-nil-cleanup-a52/save/manifest.pending.json',0,0),
('wave25-completed-nil-cleanup-a52/cold/manifest.pending.json',0,0)]
rows=[]
for rel,rc,errs in testspec:
 q=subprocess.run([sys.executable,str(v),str(p/rel)],capture_output=True,check=False)
 assert q.returncode==rc,(rel,q.returncode,q.stderr)
 result=json.loads(q.stdout);assert len(result['errors'])==errs
 rows.append({'relative_manifest':rel,'actual_cli_exit':q.returncode,**result})
invalid=subprocess.run([sys.executable,str(v),str(d/'nonexistent-manifest.json')],capture_output=True,check=False)
assert invalid.returncode==2 and json.loads(invalid.stdout)['status']=='INVALID'

cases=[
('quoted comments', '-- "ignore"\n--[=[ "ignore2" ]=]\nlocal a="abc"',[(3,'abc')]),
('decimal escape',r'local a="\095appdata_ixray_wave1_a01"',[(1,'_appdata_ixray_wave1_a01')]),
('long bracket', 'local a=[==[_op22_wave1_scripts_a01]==]',[(1,'_op22_wave1_scripts_a01')]),
('escaped quote',r"local x='foo\'bar'",[(1,"foo'bar")]),
('empty and multiline','local a=""\nlocal b=[[first\nsecond]]\nlocal c="tail"',[(1,''),(2,'first\nsecond'),(4,'tail')])]
for name,source,expect in cases: assert list(f['strings'](source))==expect,name
for bad in ('--[=[ unterminated','local x="no end','local x=[=[no end'):
 try: list(f['strings'](bad));raise AssertionError(bad)
 except ValueError: pass
out={'status':'PASS_EXACT_STATIC_ALIAS_REGRESSION', 'checker_sha256':H(v.read_bytes()),'v1_sha256':H((d/'verify_fixture_aliases.py').read_bytes()),'cases':rows,'invalid_cli_exit':2,'lexer_checks':8,'caution':'source-only; no active stage, no game launch, no save mutation'}
q=d/'ALIAS_PREFLIGHT_REGRESSION.json';assert not q.exists();q.write_bytes(json.dumps(out,ensure_ascii=True,indent=2).encode()+b'\n')
print(H(q.read_bytes()),len(rows),'manifest cases, 8 lexer checks, invalid exit2')