#!/usr/bin/env python3
"""Build a pending A60 rebase from signed projected Wave28 normal + A55b.
No active source alias, game state, stage or launch. Final acceptance must be a separate seal.
"""
from pathlib import Path
import copy,ctypes,difflib,hashlib,json,re,runpy,subprocess,sys
R=Path(r'C:\git\op-2.2_ix-ray');P=R/'pending-candidates'
D=Path('C:/project/\u041e\u041f-2.2. dev')
OLD=P/'wave27-native-trade-a55b'
NORMAL=P/'wave28-normal-promotion-pending'
OUT=P/'wave28-native-trade-a60-pending'
H=lambda b:hashlib.sha256(b).hexdigest()
prior=OLD/'A55B_NATIVE_TRADE_MANIFEST.json'
plan=NORMAL/'WAVE28_NORMAL_CANDIDATE_PLAN.v3.pending.json'
assert H(prior.read_bytes())=='4b4dbbc50891e1788e4296ae6775f0d782ee60d41c2d509b2f729e6b0468c2a5'
assert H(plan.read_bytes())=='f2291cd8da68477bd191c60245b952e2aee448bcd9ec08ec99a2c638dd159dcd'
a=json.loads(prior.read_bytes());n=json.loads(plan.read_bytes())
for name,sha in a['artifacts_sha256'].items():assert H((OLD/name).read_bytes())==sha,name
assert H((OLD/'A55B_ORIGINAL_TRADE_ACCEPTANCE.md').read_bytes())=='0a3c3c220355848c80c3a820f2e23880a65ddefda2ffad41b7333e465e41b47a'
def canon(rows):return H(json.dumps(dict(sorted(rows.items())),ensure_ascii=False,separators=(',',':')).encode())
def scan(root):return {f.relative_to(root).as_posix():H(f.read_bytes()) for f in root.rglob('*') if f.is_file()}
src=D/n['scripts']['source'];cfg=D/n['config']['source']
ss,cc=scan(src),scan(cfg)
assert len(ss)==704 and canon(ss)==n['scripts']['canonical_before']=='3d89ea925d573637ae8462a664174a6ebab78bff39478fb645633a1f0e6714ef'
assert len(cc)==5270 and canon(cc)==n['config']['canonical_before']=='20be3fb848faaa3aa2f80afbc264f0cba2181bea3d72f3b82bcc0f506cde40c9'
sd=n['scripts']['exact_delta'];assert len(sd)==1 and sd[0]['target']=='nsafe/safe_storageviewer.script'
delta=sd[0];pure=(NORMAL/delta['postimage']).read_bytes()
assert ss[delta['target']]==delta['before'] and H(pure)==delta['after']=='8655ab67646286c4ce5537dab5875242d7fbb7f45fcb991e0d7eca10b67ffb03'
ss[delta['target']]=H(pure)
assert canon(ss)==n['scripts']['canonical_after']=='854422f2adef74a2d2db0a350abfa877688e379601228238ed9d01c9eb221068'
system=(NORMAL/n['config']['system_postimage']).read_bytes()
assert cc['system.ltx']==n['config']['system_before_sha256'] and H(system)==n['config']['system_after_sha256']=='86e47d90911183a96ed823e3a72e6578d2089f1197bc84f7f4e0a4d3f2f8d70b'
cc['system.ltx']=H(system)
assert canon(cc)==n['config']['canonical_after']=='136183e7153c8f0c7eb23a5579bf710c59317e6d2506796c15d98019709f7c23'
required=['legacy_dynamic_restrictor_uninitialized_load','legacy_safe_trader_actor_exclusion','legacy_script_dialog_stop','legacy_safe_text_utf8_permissive']
for gate in required:assert re.search(rb'(?m)^'+gate.encode()+rb'\s*=\s*true(?:\s|;|$)',system),gate
assert b'save_menu_health_diagnostics' not in system
assert cc['op22_params.ltx']==n['config']['pristine_params_sha256']=='f46c0b94fb18a00c53db754d17b3031ede236707b832b23a25e0d7255d6eaaaf'
assert ss['binders/bind_restrictor.script']=='667b7897184500022f6ed2cf4cd0a621dc534442c26dcbfc10ec71fa96a0b75c' and ss['xr_logic.script']=='29612d13b4b2ad928731a4ad257334d0749af05c056fd5cc6e1bd81e5b9df47b'
assert ss['nsafe/safe_stealmanager.script']=='62bc7e83a2529f619e86e5ebded27261916b15d2ed0dfa7ec16a416134cd1748'
aliases={'app':'_appdata_ixray_wave28_tradeprobe_a60','scripts':'_op22_wave28_tradeprobe_scripts_a60','config':'_op22_wave28_tradeprobe_configs_a60','fsgame':'fsgame_wave28_tradeprobe_a60.ltx'}
assert all(not (D/x).exists() for x in aliases.values())
assert not OUT.exists();OUT.mkdir()
artifact={}
def write(name,raw):
 p=OUT/name;assert not p.exists();p.write_bytes(raw);artifact[name]=H(raw);return H(raw)
def alias_only(raw,old,new):
 table={old[k].encode():new[k].encode() for k in ('app','scripts','config')}
 pat=rb'(?:'+b'|'.join(re.escape(x) for x in table)+rb')(?![a-zA-Z0-9_])'
 return re.sub(pat,lambda m:table[m.group()],raw)
files=[];patch_sections={'scripts':[],'configs':[]}
sys.path.insert(0,str(R/'tools'));from verify_native_patch_chain import apply_delta
def add(kind,target,pre,post,name):
 rec={'kind':kind,'target':target,'before':H(pre) if pre is not None else None,'after':write(name,post),'postimage':name};files.append(rec)
 if pre is not None:
  f=('gamedata/'+kind+'/'+target).encode()
  diff=b''.join(difflib.diff_bytes(difflib.unified_diff,pre.splitlines(True),post.splitlines(True),fromfile=b'a/'+f,tofile=b'b/'+f,n=3,lineterm=b'\n'))
  assert diff and apply_delta(pre,diff.split(b'--- a/',1)[1])==post,target
  patch_sections[kind].append(diff)
for row in a['files']:
 kind,target=row['kind'],row['target']
 if target=='system.ltx':continue # accepted projected NORMAL retains all 4 exact gates; no old FAST diagnostic flag.
 pre=(src if kind=='scripts' else cfg)/target
 before=pre.read_bytes() if pre.exists() else None
 assert (ss if kind=='scripts' else cc).get(target)==row['before']
 assert H(before)==row['before'] if before is not None else row['before'] is None
 old=(OLD/row['postimage']).read_bytes();assert H(old)==row['after']
 new=alias_only(old,a['aliases'],aliases)
 if row['before'] is not None:assert new==old,(target,'unexpected alias in old hook/UI')
 else:
  assert target in ('op22_a55_autopause.script','op22_a55_native_trade.script')
  assert alias_only(new,aliases,a['aliases'])==old
 add(kind,target,before,new,row['postimage'])
# Exactly one isolated FAST cinematic config; do not inherit stale A19 op22_params
# or its save_menu_health_diagnostics flag.
old=(cfg/'ui/ui_movies.xml').read_bytes();fast=(D/'_op22_wave24_safeuiprobe_configs_a19/ui/ui_movies.xml').read_bytes()
assert H(old)==cc['ui/ui_movies.xml']=='9132f50b29600b093cfe468d35f70799b105ffdbdf8f844d7b8e64989cccb44f'
assert H(fast)=='c666a6d5675323dc0d5422f4b406ff8f0be38d1622c941ed8ecb67c39ee863c7'
add('configs','ui/ui_movies.xml',old,fast,'ui_movies.fast.postimage.xml')
for kind,parts in patch_sections.items():
 assert len(parts)==(3 if kind=='scripts' else 5)
 write('op22-a60-'+kind+'.patch',b''.join(parts))
# Fresh fsgame only exact 3 alias replacements, from NORMAL projected bytes.
fs0=(NORMAL/n['fsgame']['file']).read_bytes();assert H(fs0)==n['fsgame']['after_sha256']
fs=alias_only(fs0,n['aliases'],aliases);assert alias_only(fs,aliases,n['aliases'])==fs0
fsha=write(aliases['fsgame'],fs)
# Source-only check copies exact previous actor/group/custody models. Same A55
# marker protocol and module names intentional; no game state or fictitious results.
for name in ('review_gates.model.lua','native_hover.model.lua','inventory_money.model.lua','anchor_hazard.model.lua','A55B_ORIGINAL_TRADE_ACCEPTANCE.md'):
 write(name,(OLD/name).read_bytes())
oldver=(OLD/'verify_native_trade_save.py').read_bytes();newver=alias_only(oldver,a['aliases'],aliases)
assert alias_only(newver,aliases,a['aliases'])==oldver
write('verify_native_trade_save.py',newver)
oldplan=(OLD/'A55_NATIVE_TRADE_PLAN.md').read_bytes();write('A55_NATIVE_TRADE_PLAN.historical.md',alias_only(oldplan,a['aliases'],aliases))
# Use current actual staged Wave27b Lua library only to validate source/model.
# Native final binding intentionally null until accepted Wave28 NORMAL stage.
observed_bin=n['bin']['alias'];assert observed_bin=='bin_ixray_wave27b_script_dialog_stop_candidate_a01'
dll=D/observed_bin/'lua51.dll';assert H(dll.read_bytes())==a['actual_shipped_wave24_lua_syntax_dll_sha256']=='09fd13282c381f5b9afae3debb986474656d466006c80591e9da251f0ddcc47c'
harness=(OLD/'run_a55_models.py').read_bytes().replace(b'bin_ixray_wave27_script_dialog_stop_candidate_a01',observed_bin.encode())
write('run_a55_models.py',harness)
L=ctypes.CDLL(str(dll));L.luaL_newstate.restype=ctypes.c_void_p
L.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];L.luaL_loadbuffer.restype=ctypes.c_int
L.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];L.lua_tolstring.restype=ctypes.c_char_p;L.lua_close.argtypes=[ctypes.c_void_p]
syn={}
for row in files:
 if row['kind']!='scripts':continue
 b=(OUT/row['postimage']).read_bytes();st=L.luaL_newstate();code=L.luaL_loadbuffer(st,b,len(b),row['target'].encode());err=L.lua_tolstring(st,-1,None) if code else None;L.lua_close(st);assert code==0,(row['target'],err);syn[row['target']]=H(b)
assert len(syn)==5
subprocess.run([sys.executable,str(OUT/'run_a55_models.py')],check=True)
receipt=OUT/'A55_EXTRACTED_MODEL_RECEIPT.json';artifact[receipt.name]=H(receipt.read_bytes())
assert json.loads(receipt.read_bytes())['controller_sha256']==syn['op22_a55_native_trade.script']
seed=Path(a['seed']['source']);assert H(seed.read_bytes())==a['seed']['sha256']
seedout=subprocess.check_output([sys.executable,str(OUT/'verify_native_trade_save.py'),'--seed',str(seed),'--lzo-dll',str(dll.parent/'lzo2.dll')]);assert json.loads(seedout)['status']=='PASS_A55_EXACT_NATIVE_SEED'
afterS=dict(ss);afterC=dict(cc)
for row in files:(afterS if row['kind']=='scripts' else afterC)[row['target']]=row['after']
assert len(afterS)==706 and len(afterC)==5270 and afterC['system.ltx']==H(system) and afterC['op22_params.ltx']==cc['op22_params.ltx']
manifest={
 'status':'PENDING_A60_PROJECTED_WAVE28_NORMAL_REBASE_SOURCE_EXACT_NO_ACTUAL_NORMAL_BIND_NO_STAGE_LAUNCH',
 'scope':'Actual ordinary legacy ruck beer39198 offer/cancel default, optional isolated native sale/buyback only after separately verified cancel and explicit root intent. Same A55 markers/module names; A60 new alias only. No direct callback, fake wallet/item/flag or stage/launch.',
 'source_a55b_manifest_sha256':H(prior.read_bytes()),'source_wave28_prospective_plan_sha256':H(plan.read_bytes()),
 'source_wave28_actual_stage_receipt_sha256':None,'source_wave28_actual_stage_doc_sha256':None,
 'source_wave28_actual_normal_manifest_sha256':None,'required_actual_source_before_final_seal':True,
 'source_scripts':str(D/n['aliases']['scripts']),'source_configs':str(D/n['aliases']['config']),
 'source_script_count':704,'source_config_count':5270,
 'source_projected_scripts_canonical':canon(ss),'source_projected_configs_canonical':canon(cc),
 'source_actual_scripts_canonical':None,'source_actual_configs_canonical':None,
 'source_projected_pure_script_delta':delta,'source_projected_normal_system_sha256':H(system),
 'source_normal_pristine_params_sha256':cc['op22_params.ltx'],
 'normal_four_gates_true':required,'no_a19_save_menu_health_diagnostics':True,
 'aliases':aliases,'scripts_target_count':len(afterS),'scripts_target_canonical':canon(afterS),
 'configs_target_count':len(afterC),'configs_target_canonical':canon(afterC),
 'fsgame':{'file':aliases['fsgame'],'sha256':fsha,'projected_normal_fsgame_sha256':H(fs0),'exact_alias_only_reverse':True},
 'files':files,'patches':{kind:{'file':'op22-a60-'+kind+'.patch','sha256':artifact['op22-a60-'+kind+'.patch']} for kind in patch_sections},
 'native_bin':None,'native_hashes':None,'required_actual_native_stage_receipt_sha256':None,
 'source_only_actual_lua_library':{'bin':observed_bin,'dll_sha256':H(dll.read_bytes()),'full_exact_chunks':syn,'count':5},
 'actual_extracted_models':{'receipt':receipt.name,'sha256':artifact[receipt.name],'assertions':85,'scope':'mock host contracts only, no game'},
 'seed':a['seed'],'seed_actual_readonly':'PASS exact native v137 seed using byte-identical actual Wave27b lzo; no output, no stage',
 'review_protocol':a['review_protocol'],'native_cmd':a['native_cmd'],'runtime_budget':a['runtime_budget'],
 'original_trade_acceptance':{'file':'A55B_ORIGINAL_TRADE_ACCEPTANCE.md','sha256':artifact['A55B_ORIGINAL_TRADE_ACCEPTANCE.md']},
 'post_verifier':{'file':'verify_native_trade_save.py','sha256':artifact['verify_native_trade_save.py']},
 'fast_intro_only':{'file':'ui_movies.fast.postimage.xml','sha256':H(fast),'normal_before':H(old),'preserve_pristine_op22_params':True,'normal_system_no_delta':True},
 'artifacts_sha256':dict(sorted(artifact.items()))}
pending=OUT/'A60_NATIVE_TRADE_MANIFEST.pending.json';pending.write_bytes(json.dumps(manifest,ensure_ascii=True,indent=2).encode()+b'\n')
checker=runpy.run_path(str(P/'fixture-alias-preflight/verify_fixture_aliases_v2.py'))
proof=checker['check'](pending);assert proof['status']=='PASS' and len(proof['triple_guard_modules'])==2,proof
p=OUT/'A60_ALIAS_PREFLIGHT_RECEIPT.json';p.write_bytes(json.dumps(proof,ensure_ascii=True,indent=2).encode()+b'\n')
print(json.dumps({'manifest':str(pending),'sha256':H(pending.read_bytes()),'alias_receipt':H(p.read_bytes()),
 'source_projected_scripts':canon(ss),'source_projected_config':canon(cc),
 'target_scripts':manifest['scripts_target_canonical'],'target_configs':manifest['configs_target_canonical'],
 'controller':syn['op22_a55_native_trade.script'],'autopause':syn['op22_a55_autopause.script'],
 'fsgame':fsha,'model_receipt':artifact[receipt.name],'actual_source_bin_bound':False,'stage':False,'launch':False},indent=2))