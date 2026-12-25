from __future__ import annotations
"""Build a pending A55 source-only candidate; exact read-only base, no active staging/launch."""
import pathlib,hashlib,json,re,sys,difflib,ctypes
R=pathlib.Path(__file__).resolve().parents[2];O=pathlib.Path(__file__).resolve().parent;D=pathlib.Path('C:/project/\u041e\u041f-2.2. dev')
A36=R/'pending-candidates/wave24-native-trade-a36';A51=R/'pending-candidates/wave25-a51-safe-native-hover'
SRC=D/'_op22_wave26_normal_scripts_a01';CFG=D/'_op22_wave24_safeuiprobe_configs_a19';DLL=D/'bin_ixray_wave24_safeui_candidate_a19/lua51.dll'
H=lambda b:hashlib.sha256(b).hexdigest()
M=json.loads((A36/'A36_NATIVE_TRADE_MANIFEST.json').read_bytes());assert H((A36/'A36_NATIVE_TRADE_MANIFEST.json').read_bytes())=='bec303e07b2883d913d53635c28de772002ca5d343a2cc7d11588b71c8d07f68'
def canonical(root):
 rows={f.relative_to(root).as_posix():H(f.read_bytes()) for f in root.rglob('*') if f.is_file()};return rows,H(json.dumps(dict(sorted(rows.items())),ensure_ascii=False,separators=(',',':')).encode())
ss,sc=canonical(SRC);cc,co=canonical(CFG);assert len(ss)==704 and sc=='3d89ea925d573637ae8462a664174a6ebab78bff39478fb645633a1f0e6714ef' and len(cc)==5270
assert ss['binders/bind_restrictor.script']=='667b7897184500022f6ed2cf4cd0a621dc534442c26dcbfc10ec71fa96a0b75c' and ss['xr_logic.script']=='29612d13b4b2ad928731a4ad257334d0749af05c056fd5cc6e1bd81e5b9df47b' and ss['nsafe/safe_stealmanager.script']=='62bc7e83a2529f619e86e5ebded27261916b15d2ed0dfa7ec16a416134cd1748'
seed=pathlib.Path(M['seed']['source']);assert H(seed.read_bytes())==M['seed']['sha256'] and seed.stat().st_size==M['seed']['bytes']
def replace_alias(b):
 return b.replace(b'wave24_tradeprobe_a36',b'wave27_tradeprobe_a55').replace(b'a36',b'a55').replace(b'A36',b'A55')
def once(s,a,b):
 assert s.count(a)==1,(a,s.count(a));return s.replace(a,b)
def cut(s,a,b,new):
 st=s.index(a);end=s.index(b,st);return s[:st]+new.rstrip()+'\n'+s[end:]
def write(n,b):(O/n).write_bytes(b);return H(b)
def fragment(n):return (O/n).read_text(encoding='utf-8')
controller=replace_alias((A36/'op22_a36_native_trade.script').read_bytes()).decode('utf-8').replace('\r\n','\n')
controller=once(controller,'-- A55 isolated native ordinary-ruck trade offer/cancel. No sale, flags or item/wallet setters.','-- A55 isolated native ordinary-ruck offer/cancel, optional separately reviewed sale and same-ID buyback. No direct callbacks or flags/item/wallet setters.')
controller=once(controller,'local STEPS={"select_bag","offer","select_offer","cancel","confirm","leave"}','local STEPS={"select_bag","offer","select_offer","cancel","confirm","sale_select_bag","sale_offer","sale_perform","sale_confirm","select_partner_bag","buy_offer","buy_perform","buy_confirm","leave"}')
controller=once(controller,'emit(label.." "..table.concat(rows,","))','local s=table.concat(rows,",");emit(label.." "..s);return s')
controller=cut(controller,'local function snapshot(a)','local function safety(a)',fragment('identity_inventory.fragment'))
controller=cut(controller,'local function rect(w)','local function gate_parse',fragment('native_hover_trade.fragment'))
controller=controller[:controller.index('local function gate_parse')]+fragment('controller_phases.fragment').rstrip()+'\n'
controller=once(controller,'or not sha or #sha~=64 or not our','or not finite(x) or not finite(y) or not sha or #sha~=64 or not our')
# If a stale prior receipt already exists, refuse fixture reuse.
controller=once(controller,'assert(size(APP.."/savedgames/trade_probe_seed.scop")==3933410 and not size(SAVE),"genuine seed or output guard")','assert(size(APP.."/savedgames/trade_probe_seed.scop")==3933410 and not size(SAVE) and not size(MARK),"genuine seed or stale output guard")')
controller=once(controller,' local ok,err=xpcall(function()step(a)end,(debug and debug.traceback) or tostring)',' local ok,err=xpcall(function()step(a)end,(debug and debug.traceback) or tostring)')
files=[];patch_sections={'scripts':[],'configs':[]}
sys.path.insert(0,str(R/'tools'));from verify_native_patch_chain import apply_delta
def add(kind,target,old,new,name):
 # Diff emits LF only for diff markers; body carries exact source EOL.
 post=write(name,new);files.append({'kind':kind,'target':target,'before':H(old) if old is not None else None,'after':post,'postimage':name})
 if old is not None:
  f=('gamedata/'+kind+'/'+target).encode()
  diff=b''.join(difflib.diff_bytes(difflib.unified_diff,old.splitlines(True),new.splitlines(True),fromfile=b'a/'+f,tofile=b'b/'+f,n=3,lineterm=b'\n'))
  assert diff, target;_,section=diff.split(b'--- a/',1);assert apply_delta(old,section)==new,target
  patch_sections[kind].append(diff)
for f in M['files']:
 kind=f['kind'];target=f['target'];path=(SRC if kind=='scripts' else CFG)/target
 if f['before'] is None:
  n=target.replace('a36','a55');new=(controller.encode('utf-8') if 'native_trade' in target else replace_alias((A36/f['postimage']).read_bytes()));assert not (SRC/n).exists();add(kind,n,None,new,n);continue
 old=path.read_bytes();assert H(old)==f['before'],target
 new=replace_alias((A36/f['postimage']).read_bytes())
 if target.startswith('ui/trade'):
  source=new.decode('utf-8')
  # Parent statics support window_name via InitStatic/InitWindow. DragDropListEx bypasses it!
  pairs=[('our_bag_static','actor_bag_panel'),('others_bag_static','partner_bag_panel')]
  for tag,name in pairs:
   source,n=re.subn(r'(<'+tag+r'\b[^>]*>)',r'\1<window_name>op22_a55_'+name+r'</window_name>',source,count=1);assert n==1
  pos=[m.end() for m in re.finditer(r'<static x="[^"]+" y="[^"]+"[^>]*>',source)];assert len(pos)==2
  for i,name in reversed(list(enumerate(('actor_offer_panel','partner_offer_panel')))):source=source[:pos[i]]+'<window_name>op22_a55_'+name+'</window_name>'+source[pos[i]:]
  source,n=re.subn(r'(<button\b[^>]*>)',r'\1<window_name>op22_a55_trade_perform</window_name>',source,count=1);assert n==1
  new=source.encode('utf-8')
 add(kind,target,old,new,f['postimage'])
base=CFG/'system.ltx';old=base.read_bytes();with_existing=(A51/'system.opt-in.postimage.ltx').read_bytes();assert H(old)=='fe95650d6ac3b50ef8ceeaafc211099f9bbf4865ace973c8c1cd6e4de87637e9' and H(with_existing)=='2ff27320b358e843dfc16ae3ea83497b35a85ffa1d3cf42698ba124c4f5f9f33'
assert re.sub(rb'(?m)^legacy_(?:dynamic_restrictor_uninitialized_load|safe_trader_actor_exclusion) = true[^\r\n]*\r?\n',b'',with_existing)==old
add('configs','system.ltx',old,with_existing,'system.pre_stop.opt-in.postimage.ltx')
# STOP opt-in is AND-gated by later exact native build seal, not a permission to use it now.
assert b'legacy_script_dialog_stop' not in with_existing
eol=b'\r\n' if b'\r\n' in with_existing else b'\n'
after_stop=re.sub(rb'(?m)^(legacy_safe_trader_actor_exclusion = true[^\r\n]*\r?\n)',lambda m:m.group()+b'legacy_script_dialog_stop = true ; Wave27 sealed native STOP compatibility only.'+eol,with_existing)
assert after_stop!=with_existing and re.sub(rb'(?m)^legacy_script_dialog_stop = true[^\r\n]*\r?\n',b'',after_stop)==with_existing
stopsha=write('system.wave27_stop.conditional.postimage.ltx',after_stop)
stopdiff=b''.join(difflib.diff_bytes(difflib.unified_diff,with_existing.splitlines(True),after_stop.splitlines(True),fromfile=b'a/gamedata/configs/system.ltx',tofile=b'b/gamedata/configs/system.ltx',n=3,lineterm=b'\n'));assert apply_delta(with_existing,stopdiff.split(b'--- a/',1)[1])==after_stop
stop_patch=write('op22-a55-conditional-stop-config.patch',stopdiff)
fsgame=replace_alias((A36/M['fsgame']['file']).read_bytes());fsgame_sha=write('fsgame_wave27_tradeprobe_a55.ltx',fsgame)
patches={k:{'file':f'op22-a55-{k}.patch','sha256':write(f'op22-a55-{k}.patch',b''.join(v))} for k,v in patch_sections.items()}
# Syntax using actual shipped Lua only; not a new binary claim.
assert H(DLL.read_bytes())==M['dll_sha256'];L=ctypes.CDLL(str(DLL));L.luaL_newstate.restype=ctypes.c_void_p;L.luaL_openlibs.argtypes=[ctypes.c_void_p];L.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];L.luaL_loadbuffer.restype=ctypes.c_int;L.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];L.lua_tolstring.restype=ctypes.c_char_p;L.lua_close.argtypes=[ctypes.c_void_p]
for rec in files:
 if rec['kind']!='scripts':continue
 b=(O/rec['postimage']).read_bytes();st=L.luaL_newstate();code=L.luaL_loadbuffer(st,b,len(b),rec['target'].encode());err=L.lua_tolstring(st,-1,None) if code else None;L.lua_close(st);assert code==0,(rec['target'],err)
def delta(rows,kind,stop=False):
 r=dict(rows)
 for x in files:
  if x['kind']==kind:r[x['target']]=x['after']
 if stop:r['system.ltx']=stopsha
 return len(r),H(json.dumps(dict(sorted(r.items())),ensure_ascii=False,separators=(',',':')).encode())
scripts_count,scripts_after=delta(ss,'scripts');config_count,config_pre=delta(cc,'configs');_,config_stop=delta(cc,'configs',True)
manifest={'status':'PENDING_SOURCE_ONLY_ACTUAL_LUA_SYNTAX_AND_EXACT_REPLAY_PASS_WAIT_WAVE27_NEW_BIN_AND_PARENT_APPROVAL','scope':'genuine 12334 ordinary native ruck beer39198 offer/cancel; optional separately explicit real sale then optional same-ID buyback on actual finite eligible trader with exact positive prices <=250 each; no direct callback/fake wallet/item/flag; one explicitly staged same-level validated approach at most; no active staging or launch. Test-only aliases and name-only UI annotations. Panel hover is not direct native cell getter; screenshot exact selection and both totals independently reviewed. No equipped-cancel claim.','source_wave26_stage_receipt_sha256':'ee05ca5782503c27f12f7f98d2204abef8ccb9d70f290337a5fa871d7f739148','source_wave26_script_canonical':sc,'source_fast_config_canonical':co,'seed':M['seed'],'source_scripts':str(SRC),'source_configs':str(CFG),'source_script_count':len(ss),'source_config_count':len(cc),'aliases':{'app':'_appdata_ixray_wave27_tradeprobe_a55','scripts':'_op22_wave27_tradeprobe_scripts_a55','config':'_op22_wave27_tradeprobe_configs_a55'},'scripts_target_count':scripts_count,'scripts_target_canonical':scripts_after,'configs_target_count':config_count,'configs_target_canonical_pre_stop':config_pre,'configs_target_canonical_if_wave27_stop_sealed':config_stop,'fsgame':{'file':'fsgame_wave27_tradeprobe_a55.ltx','sha256':fsgame_sha},'files':files,'patches':patches,'conditional_stop_gate':{'status':'NOT_ACTIVATED_WAIT_NEW_WAVE27_BIN_EXACT_SEAL','file':'system.wave27_stop.conditional.postimage.ltx','before':H(with_existing),'after':stopsha,'patch_sha256':stop_patch,'gate':'legacy_script_dialog_stop = true','native_bin':None,'native_hashes':None,'requires_parent_verified_new_native_binary':True},'native_bin':None,'native_hashes':None,'actual_shipped_wave24_lua_syntax_dll_sha256':H(DLL.read_bytes()),'guard_tests':'pending actual extracted model before seal','review_protocol':'A55:seq:frame:verb:39198:x:y:<actual SHA256>:actor_offer:partner_offer. Native screenshots actual PNG review, exact unique beer cell and selected Pivo tooltip, both offers; externally hash-verified. Distinct-frame panel/control hover and native click, two clicks in separate frames within <200ms. 1..5 cancellation. Optional exact A55:sale_only:<seed SHA> or A55:sale_buyback:<seed SHA> intent file, cancel PASS required. 6..9 separate sale, 10..13 same actual item optional buyback, 14 Leave. No guessed gate.','native_cmd':'start server(trade_probe_seed/single/alife/load) client(localhost)','runtime_budget':'R2 verified isolated profile, native real game; 45s per reviewed screenshot, no concurrent engine. For optional 14-step use sufficient autotest warmup/timeout; no forced completion.','pending_model_and_post_verifier':True}
write('A55_NATIVE_TRADE_MANIFEST.pending.json',json.dumps(manifest,ensure_ascii=True,indent=2).encode()+b'\n')
print(json.dumps({'status':manifest['status'],'manifest_sha256':H((O/'A55_NATIVE_TRADE_MANIFEST.pending.json').read_bytes()),'controller_sha256':H((O/'op22_a55_native_trade.script').read_bytes()),'script_files':scripts_count,'script_canonical':scripts_after,'config_count':config_count,'config_pre_stop':config_pre,'config_stop_conditional':config_stop,'lua_syntax':5},indent=2))
