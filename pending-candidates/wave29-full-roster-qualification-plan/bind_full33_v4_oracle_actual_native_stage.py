#!/usr/bin/env python3
"""Bind a prepared F33 source fixture to a real exact native stage only on explicit root GO.
Read-only by default; --emit writes only a new manifest.binary_bound.sealed.json beside frozen source.
No build, copy, stage, game launch, source modification, or user profile activation.
"""
from pathlib import Path
import argparse,ctypes,hashlib,json,os,re,struct,subprocess,sys
R=Path(__file__).resolve().parents[2];D=Path('C:/project/\u041e\u041f-2.2. dev')
FULL33='bcb3abd5ed010933646d3ef9ad2e67fca9ac490bc157d61180f74294003b107a'
PATCH='af6721d1a4a5bb27d7e16556793c2ca80dbb8bdebaf859c99a7e42e53438bce4'
INDEX=R/'pending-candidates/wave29-full-roster-qualification-plan/FULL33_V4_ORACLE_TARGETED_SOURCE_ONLY_FIXTURE_INDEX.json'
def need(x,msg):
 if not x:raise ValueError(msg)
def H(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def get(p,h):
 need(p.is_file() and re.fullmatch('[a-f0-9]{64}',h) and H(p)==h,'foreign/missing exact receipt '+str(p));return json.loads(p.read_bytes())
def exact_repo(p,roots):
 q=p.resolve();need(any(q.is_relative_to(x.resolve()) for x in roots),'receipt outside approved repo evidence directories');return q
def tree(d):return {p.relative_to(d).as_posix():H(p) for p in d.rglob('*') if p.is_file()}
def canonical(t):return hashlib.sha256(json.dumps(dict(sorted(t.items())),ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
def pe(p):
 b=p.read_bytes();need(len(b)>64 and b[:2]==b'MZ','native binary not MZ '+str(p));off=struct.unpack_from('<I',b,60)[0]
 need(off+24<len(b) and b[off:off+4]==b'PE\0\0','native binary not PE '+str(p));machine=struct.unpack_from('<H',b,off+4)[0]
 need(machine==0x8664,'native binary not x64 '+str(p));return {'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b),'machine':'AMD64'}
def check_lua(bin_dir,payload_dir,m):
 os.add_dll_directory(str(bin_dir));L=ctypes.CDLL(str(bin_dir/'lua51.dll'))
 L.luaL_newstate.restype=ctypes.c_void_p;L.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];L.luaL_loadbuffer.restype=ctypes.c_int
 L.lua_close.argtypes=[ctypes.c_void_p];L.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];L.lua_tolstring.restype=ctypes.c_char_p
 L.luaL_openlibs.argtypes=[ctypes.c_void_p];L.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];L.lua_pcall.restype=ctypes.c_int
 result={}
 for n in m['payloads']:
  model=n.endswith('_native_atlas_extracted_model.lua')
  if not model and not n.endswith('.script'):continue
  b=(payload_dir/n).read_bytes();state=L.luaL_newstate();need(state,'Lua state allocation')
  try:
   if model:L.luaL_openlibs(state)
   rc=L.luaL_loadbuffer(state,b,len(b),n.encode());need(rc==0,'actual native Lua syntax '+n+' '+str(L.lua_tolstring(state,-1,None)))
   if model:rc=L.lua_pcall(state,0,0,0);need(rc==0,'actual native Lua extracted model '+n+' '+str(L.lua_tolstring(state,-1,None)))
  finally:L.lua_close(state)
  result[n]={'sha256':hashlib.sha256(b).hexdigest(),'syntax':True,'executed_model':model}
 need(sum(n.endswith('.script') for n in result)==9 and sum(z['executed_model'] for z in result.values())==1,'exact Lua payload count differs')
 return result
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--case',type=int,choices=(11,),required=True);ap.add_argument('--stage-json',type=Path,required=True);ap.add_argument('--stage-sha',required=True)
 ap.add_argument('--p1-qualification-json',type=Path,required=True);ap.add_argument('--p1-qualification-sha',required=True)
 ap.add_argument('--full33-gateoff-json',type=Path);ap.add_argument('--full33-gateoff-sha');ap.add_argument('--emit',action='store_true');x=ap.parse_args()
 roots=[R/'docs',R/'.local/reports/runtime',R/'.local/reports/build']
 stage_path=exact_repo(x.stage_json,[R/'.local/reports/runtime']);stage=get(stage_path,x.stage_sha)
 p1_path=exact_repo(x.p1_qualification_json,roots);p1=get(p1_path,x.p1_qualification_sha)
 need('P1' in p1_path.name.upper(),'not an actual P1 qualification receipt')
 # Parent must independently approve the real P1 qualification status and scope; exact receipt is bound rather than guessed.
 need(not any(k in str(p1.get('status','')).upper() for k in ('PENDING','INCONCLUSIVE','HOLD','NO_RUNTIME')),'P1 qualification receipt status not qualified')
 need(stage.get('source_candidate_manifest_sha256')==FULL33 and stage.get('source_patch_sha256')==PATCH,'native stage not exact full33 source/patch')
 need(stage.get('game_launched') is False and stage.get('file_count')==58 and len(stage['files'])==58,'native stage does not represent fresh exact 58-file build')
 bin_name=stage['dev_bin_name'];need(re.fullmatch('bin_ixray_[A-Za-z0-9_]+',bin_name) and 'full33' in bin_name.lower() and 'v4' in bin_name.lower(),'native stage bin alias not unique full33')
 bin_dir=(D/bin_name).resolve();need(bin_dir.parent==D.resolve() and Path(stage['dev_target']).resolve()==bin_dir,'actual native target outside exact DEV bin')
 files={}
 for z in stage['files']:
  n=z['name'];need(Path(n).name==n and n not in files,'invalid native file name');p=bin_dir/n
  need(p.is_file() and p.stat().st_size==z['size'] and H(p)==z['sha256'],'native file differs '+n);files[n]=z['sha256']
 need(set(p.name for p in bin_dir.iterdir() if p.is_file())==set(files) and stage['binary_hashes']==files and sum(z['size'] for z in stage['files'])==stage['bytes'],'actual native bin file set/count/byte receipt mismatch')
 native_pe={n:pe(bin_dir/n) for n in ('xrEngine.exe','xrGame.dll','xrUI.dll','lua51.dll')}
 if x.full33_gateoff_json or x.full33_gateoff_sha:
  need(x.full33_gateoff_json and x.full33_gateoff_sha,'both gateoff path/hash required');gate_path=exact_repo(x.full33_gateoff_json,roots);gate=get(gate_path,x.full33_gateoff_sha)
  need('FULL33' in gate_path.name.upper() and 'V4' in gate_path.name.upper() and 'GATE' in gate_path.name.upper(),'not a full33 gate-off receipt')
  need(not any(k in str(gate.get('status','')).upper() for k in ('PENDING','INCONCLUSIVE','HOLD','NO_RUNTIME')),'full33 gateoff not qualified')
 else:gate_path=None;gate=None
 need(not x.emit or gate_path is not None,'final seal requires actual full33 gate-off qualification and parent GO')
 index=get(INDEX,'7838d5b17b578a349bac571481cfdc29143d94268c8deb7774578abd4d341243');case=next(z for z in index['cases'] if z['case']==f'F33-{x.case:02d}')
 mpath=R/case['manifest'];m=get(mpath,case['sha256']);pd=mpath.parent
 need(m['source_exact_full33_seal_sha256']==FULL33 and m['future_actual_full33_bin'] is None,'prior source stage binding changed')
 for n,z in m['payloads'].items():need(H(pd/n)==z['sha256'] and (pd/n).stat().st_size==z['bytes'],'source fixture payload mismatch '+n)
 for alias in m['aliases'].values():need(not (D/alias).exists(),'fixture already staged or alias exists '+alias)
 script_src=Path(m['source_actual_scripts']['path']);st=tree(script_src);need(len(st)==704 and canonical(st)==m['source_actual_scripts']['canonical_sha256'],'prior exact pure script base changed')
 for z in m['script_delta']:
  need(st.get(z['target'])==z['pre_sha256'],'script source preimage mismatch');st[z['target']]=z['post_sha256']
 need(len(st)==706 and canonical(st)==m['target_scripts']['canonical_sha256'],'expected target script canonical mismatch')
 lua=check_lua(bin_dir,pd,m)
 verifier=next(n for n in m['payloads'] if n.endswith('_native_custody.py'))
 q=subprocess.run([sys.executable,str(pd/verifier),'--seed-only','--bin',bin_name],capture_output=True,check=True,env=dict(os.environ,PYTHONUTF8='1',PYTHONDONTWRITEBYTECODE='1'))
 seed=json.loads(q.stdout);need(seed['status']=='PASS_GENUINE_SEED_CUSTODY_QUICK_REFERENCE_READONLY' and seed['models']==8 and seed['seed']['sha256']==m['seed']['sha256'],'actual native raw seed verifier failed')
 result=dict(m);result['status']='SEALED_ACTUAL_NATIVE_FULL33_BIN_BOUND_PENDING_ROOT_GO_NO_STAGE_NO_LAUNCH'
 result['source_only_manifest_sha256']=H(mpath);result['all16_source_index_sha256']=H(INDEX);result['targeted_v4_source_index_sha256']=H(INDEX)
 result['future_actual_full33_bin']=bin_name;result['future_actual_full33_stage_receipt_sha256']=H(stage_path);result['future_actual_P1_qualification_receipt']={'path':str(p1_path),'sha256':H(p1_path)}
 result['actual_full33_native_stage']={'path':str(stage_path),'sha256':H(stage_path),'file_count':len(files),'bytes':stage['bytes'],'all58_rehashed':True,'exact_source_manifest_sha256':FULL33,'exact_patch_sha256':PATCH,'PE':native_pe}
 result['actual_full33_gateoff_receipt']=None if gate_path is None else {'path':str(gate_path),'sha256':H(gate_path)}
 result['actual_full33_Lua_syntax_and_model']=lua;result['actual_full33_native_raw_seed']=seed
 result['stage_limits']='Only source/actual binary prerequisites bound. Exact target config tree and test metadata must be independently preflighted at new fixture stage; no stage/launch or runtime PASS.'
 if x.emit:
  out=pd/'manifest.binary_bound.sealed.json';need(not out.exists(),'refusing to overwrite prior binary-bound seal');out.write_text(json.dumps(result,ensure_ascii=True,indent=2)+'\n',encoding='ascii')
  print(json.dumps({'status':result['status'],'path':str(out),'sha256':H(out),'target_scripts':result['target_scripts'],'target_config':result['target_config'],'actual_bin':bin_name},ensure_ascii=False,indent=2))
 else: print(json.dumps({'status':'PASS_EXACT_NATIVE_BINDING_PREFLIGHT_ONLY_NOT_EMITTED','actual_bin':bin_name,'case':case['case'],'gateoff_bound':gate_path is not None,'all58_rehashed':True,'actual_lua_checks':len(lua),'raw_seed_models':seed['models']},ensure_ascii=False,indent=2))
if __name__=='__main__':main()

