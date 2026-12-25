#!/usr/bin/env python3
"""Seal immutable A55b alias-only fixture from exact old candidate; no stage/launch."""
from pathlib import Path
import copy,ctypes,hashlib,json,re,runpy,sys,subprocess
R=Path(r'C:\git\op-2.2_ix-ray')
P=R/'pending-candidates'
OLD=P/'wave27-native-trade-a55'
OUT=P/'wave27-native-trade-a55b'
D=Path('C:/project/\u041e\u041f-2.2. dev')
H=lambda b:hashlib.sha256(b).hexdigest()
prior=OLD/'A55_NATIVE_TRADE_MANIFEST.json'
assert H(prior.read_bytes())=='6a4db3a27c909bfcf6cffcc9a273a742e0a6059f791dcc002ff78e6a05162a11'
j=json.loads(prior.read_bytes())
for n,h in j['artifacts_sha256'].items(): assert H((OLD/n).read_bytes())==h,n
m=copy.deepcopy(j)
changes={b'_appdata_ixray_wave27_tradeprobe_a55':b'_appdata_ixray_wave27_tradeprobe_a55b',
b'_op22_wave24_tradeprobe_scripts_a55':b'_op22_wave27_tradeprobe_scripts_a55b',
b'_op22_wave24_tradeprobe_configs_a55':b'_op22_wave27_tradeprobe_configs_a55b',
b'_op22_wave27_tradeprobe_scripts_a55':b'_op22_wave27_tradeprobe_scripts_a55b',
b'_op22_wave27_tradeprobe_configs_a55':b'_op22_wave27_tradeprobe_configs_a55b'}
def corrected(raw):
    pattern=rb'(?:'+b'|'.join(re.escape(k) for k in changes)+rb')(?![a-zA-Z0-9_])'
    return re.sub(pattern,lambda m: changes[m.group()],raw)
def canon(rows):
    return H(json.dumps(dict(sorted(rows.items())),ensure_ascii=False,separators=(',',':')).encode())
def scan(root):return {f.relative_to(root).as_posix():H(f.read_bytes()) for f in root.rglob('*') if f.is_file()}
ss=scan(Path(j['source_scripts']));cc=scan(Path(j['source_configs']))
assert len(ss)==704 and canon(ss)==j['source_wave26_script_canonical']
assert len(cc)==5270 and canon(cc)==j['source_fast_config_canonical']
seed=Path(j['seed']['source']);assert H(seed.read_bytes())==j['seed']['sha256']
# Native bin exact currently staged candidate; production STOP remains unregistered.
receipt=R/'docs/WAVE27_SCRIPT_DIALOG_STOP_CANDIDATE_BUILD_STAGE_VERIFIED.json'
n=json.loads(receipt.read_bytes())
assert n['stage_receipt_sha256']=='58d85de73203c6448f0cb484c4c7f59cf200570a3be8dbb5f85ad1c6e890d38d'
stage=n['stage'];native=stage['dev_bin_name'];binpath=D/native
assert native=='bin_ixray_wave27_script_dialog_stop_candidate_a01'
binhash={x['name']:x['sha256'] for x in stage['files']}
assert len(binhash)==58 and {f.name for f in binpath.iterdir() if f.is_file()}==set(binhash)
for f,sha in binhash.items():assert H((binpath/f).read_bytes())==sha,f
assert binhash['lua51.dll']=='09fd13282c381f5b9afae3debb986474656d466006c80591e9da251f0ddcc47c'
assert binhash['xrGame.dll']=='c994c8427e0558f50f19580edb3db0ade11e41a9797a3450188ddde263ec53e3'
assert not (D/'_appdata_ixray_wave27_tradeprobe_a55b').exists()
assert not (D/'_op22_wave27_tradeprobe_scripts_a55b').exists()
assert not (D/'_op22_wave27_tradeprobe_configs_a55b').exists()
assert not (D/'fsgame_wave27_tradeprobe_a55b.ltx').exists()
assert not OUT.exists(), 'new immutable output must not exist'
OUT.mkdir()
artifact={}
def write(n,b):
    f=OUT/n;assert not f.exists();f.write_bytes(b);artifact[n]=H(b);return H(b)
def emit(n,obj):return write(n,json.dumps(obj,ensure_ascii=True,indent=2).encode()+b'\n')
# Copy exact selected artifact payloads, excluding obsolete builder/pending receipt.
changed=[]
for rec in m['files']:
    fn=rec['postimage'];raw=(OLD/fn).read_bytes();assert H(raw)==rec['after']
    valid_before=(ss if rec['kind']=='scripts' else cc).get(rec['target'])
    assert valid_before==rec['before'],rec['target']
    out=corrected(raw)
    if out!=raw:
        assert fn in ('op22_a55_autopause.script','op22_a55_native_trade.script')
        assert len(out)-len(raw)==3,(fn,len(out)-len(raw))
        changed.append(fn)
    rec['after']=write(fn,out)
assert set(changed)=={'op22_a55_autopause.script','op22_a55_native_trade.script'}
for kind,rec in m['patches'].items():
    raw=(OLD/rec['file']).read_bytes();assert raw==corrected(raw);write(rec['file'],raw)
for fn in ('system.wave27_stop.conditional.postimage.ltx','op22-a55-conditional-stop-config.patch',
    'review_gates.model.lua','native_hover.model.lua','inventory_money.model.lua','anchor_hazard.model.lua'):
    raw=(OLD/fn).read_bytes();assert raw==corrected(raw);write(fn,raw)
oldfs=(OLD/j['fsgame']['file']).read_bytes()
newfs='fsgame_wave27_tradeprobe_a55b.ltx'
m['fsgame']={'file':newfs,'sha256':write(newfs,corrected(oldfs))}
m['aliases']={k:corrected(v.encode()).decode() for k,v in j['aliases'].items()}
for fn in ('A55_NATIVE_TRADE_PLAN.md','verify_native_trade_save.py'):
    raw=(OLD/fn).read_bytes();out=corrected(raw);assert out!=raw;write(fn,out);changed.append(fn)
# Preserve model harness logic; only use exact staged Wave27 Lua DLL instead of previous identical DLL.
model=(OLD/'run_a55_models.py').read_bytes().replace(b'bin_ixray_wave24_safeui_candidate_a19',native.encode())
assert model!=(OLD/'run_a55_models.py').read_bytes()
write('run_a55_models.py',model)
# Actual candidate Lua syntax, 5 full postimages.
L=ctypes.CDLL(str(binpath/'lua51.dll'));L.luaL_newstate.restype=ctypes.c_void_p
L.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];L.luaL_loadbuffer.restype=ctypes.c_int
L.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];L.lua_tolstring.restype=ctypes.c_char_p;L.lua_close.argtypes=[ctypes.c_void_p]
syn={}
for rec in m['files']:
    if rec['kind']!='scripts':continue
    b=(OUT/rec['postimage']).read_bytes();st=L.luaL_newstate();code=L.luaL_loadbuffer(st,b,len(b),rec['target'].encode());err=L.lua_tolstring(st,-1,None) if code else None;L.lua_close(st);assert code==0,(rec['target'],err);syn[rec['target']]=H(b)
assert len(syn)==5
subprocess.run([sys.executable,str(OUT/'run_a55_models.py')],check=True)
model_receipt=OUT/'A55_EXTRACTED_MODEL_RECEIPT.json';artifact[model_receipt.name]=H(model_receipt.read_bytes())
assert json.loads(model_receipt.read_bytes())['controller_sha256']==syn['op22_a55_native_trade.script']
m['guard_tests']['receipt_sha256']=artifact[model_receipt.name]
# Recalculate both exact target canonical sets.
afterS=dict(ss);afterC=dict(cc)
for rec in m['files']:(afterS if rec['kind']=='scripts' else afterC)[rec['target']]=rec['after']
assert len(afterS)==706 and len(afterC)==5270
assert canon(afterC)==j['configs_target_canonical_pre_stop']
m['scripts_target_canonical']=canon(afterS)
stop=dict(afterC);stop['system.ltx']=m['conditional_stop_gate']['after'];assert canon(stop)==j['configs_target_canonical_if_wave27_stop_sealed']
# Replay prior patches against unchanged exact active source snapshots.
sys.path.insert(0,str(R/'tools'));from verify_native_patch_chain import apply_delta
for kind,rec in m['patches'].items():
    patch=(OUT/rec['file']).read_bytes()
    parts=patch.split(b'--- a/')[1:]
    targets=[x for x in m['files'] if x['kind']==kind and x['before'] is not None]
    assert len(parts)==len(targets)
    for sec,row in zip(parts,targets):
        src=(Path(j['source_scripts'] if kind=='scripts' else j['source_configs'])/row['target']).read_bytes()
        assert H(src)==row['before'] and apply_delta(src,sec)==(OUT/row['postimage']).read_bytes(),row
# Same original seed decoder read using current exact native DLL.
seedout=subprocess.check_output([sys.executable,str(OUT/'verify_native_trade_save.py'),'--seed',str(seed),'--lzo-dll',str(binpath/'lzo2.dll')])
assert json.loads(seedout)['status']=='PASS_A55_EXACT_NATIVE_SEED'
m['post_verifier']['sha256']=artifact['verify_native_trade_save.py'];m['post_verifier']['seed_actual_readonly']='PASS exact native v137 seed; actual Wave27 lzo; no output, no stage'
m['review_plan']['sha256']=artifact['A55_NATIVE_TRADE_PLAN.md']
m['native_bin']=native;m['native_hashes']=binhash
m['conditional_stop_gate'].update(status='READY_FOR_ROOT_EXACT_TEST_ONLY_GATE_APPROVAL; CANONICAL_REGISTRATION_PENDING',native_bin=native,native_hashes=binhash)
m['pending_build_bind']={'native_bin':native,'native_hashes':binhash,'required_stage':'Root approval of isolated exact native Wave27 test-only STOP config, production registration not implied.'}
m['status']='PENDING_EXACT_A55B_ALIAS_ONLY_SEAL_ACTUAL_WAVE27_BIN_58_LUA_SYNTAX_AND_MODELS_PASS_NO_STAGE_NO_LAUNCH'
m['source_a55_manifest_sha256']=H(prior.read_bytes())
m['actual_wave27_candidate_stage_doc_sha256']=H(receipt.read_bytes());m['actual_native_stage_receipt_sha256']=n['stage_receipt_sha256']
m['actual_new_bin_lua_syntax']={'dll_sha256':binhash['lua51.dll'],'exact_source_chunks':syn,'count':len(syn)}
m['alias_only_changes']={'lua_postimages':['op22_a55_autopause.script','op22_a55_native_trade.script'],'fsgame':newfs,'runtime_protocol_and_module_names':'A55 unchanged','verifier_and_plan':'APP alias only','source_a55_immutable':True,'utility':'pending-candidates/fixture-alias-preflight/verify_fixture_aliases.py'}
# Temporary manifest belongs only to new pending folder; check exact aliases before final seal.
m.pop('artifacts_sha256');m['artifacts_sha256']=dict(sorted(artifact.items()))
pre=OUT/'A55B_NATIVE_TRADE_MANIFEST.preflight.json'
pre.write_bytes(json.dumps(m,ensure_ascii=True,indent=2).encode()+b'\n')
checker=runpy.run_path(str(P/'fixture-alias-preflight/verify_fixture_aliases.py'))
audit=checker['check'](pre);assert audit['status']=='PASS' and len(audit['triple_guard_modules'])==2,audit
emit('A55B_ALIAS_PREFLIGHT_RECEIPT.json',audit)
m['alias_preflight_receipt_sha256']=artifact['A55B_ALIAS_PREFLIGHT_RECEIPT.json']
m['preflight_manifest_sha256']=H(pre.read_bytes());artifact[pre.name]=H(pre.read_bytes())
m['artifacts_sha256']=dict(sorted(artifact.items()))
final=OUT/'A55B_NATIVE_TRADE_MANIFEST.json';final.write_bytes(json.dumps(m,ensure_ascii=True,indent=2).encode()+b'\n')
assert checker['check'](final)['status']=='PASS'
print(json.dumps({'manifest':str(final),'sha256':H(final.read_bytes()),'controller':syn['op22_a55_native_trade.script'],'autopause':syn['op22_a55_autopause.script'],'fsgame':m['fsgame'],'scripts_canonical':m['scripts_target_canonical'],'config_pre_stop':m['configs_target_canonical_pre_stop'],'config_stop':m['configs_target_canonical_if_wave27_stop_sealed'],'model_receipt':artifact[model_receipt.name],'alias_receipt':artifact['A55B_ALIAS_PREFLIGHT_RECEIPT.json'],'verifier':m['post_verifier']['sha256'],'plan':m['review_plan']['sha256'],'new_bin_58':True,'actual_stage':False,'actual_launch':False},indent=2,ensure_ascii=True))