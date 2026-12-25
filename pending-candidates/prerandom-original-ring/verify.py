from pathlib import Path
import argparse,ctypes,difflib,hashlib,importlib.util,json,struct,os
P=Path(__file__).resolve().parent
H=lambda b:hashlib.sha256(b).hexdigest()
BEFORE='56fb7fea88c131c7515458ca2730659650ba19391adb5b406d44e32385fbeff5'
LUA='09fd13282c381f5b9afae3debb986474656d466006c80591e9da251f0ddcc47c'
MSRC='66f05a5b25a93cb36ab7830b5288476be011d2bf8ecc9aa7ca7ff9d4c56dc7eb'
SAVE='5f0bb4dee73b1983a7db15bf998aa2f181200be44c989951dc44e064082f81e2'
def load(name,p):
 s=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def patch(g):
 p=g/'gamedata/scripts/op22_compat.script';raw=p.read_bytes();assert H(raw)==BEFORE
 start=b'local manager = {}\n';end=b'function queues() return manager end\r\n';assert raw.count(start)==raw.count(end)==1
 i=raw.index(start);j=raw.index(end)+len(end);old=raw[i:j];assert b'math.random' in old and b'table.remove(a)' in old
 new=(P/'queue_block.lua').read_bytes().replace(b'\r\n',b'\n');assert new.endswith(b'\n');new=new[:-1]+b'\r\n'
 candidate=raw[:i]+new+raw[j:];diff=b''.join(difflib.diff_bytes(difflib.unified_diff,raw.splitlines(keepends=True),candidate.splitlines(keepends=True),fromfile=b'a/gamedata/scripts/op22_compat.script',tofile=b'b/gamedata/scripts/op22_compat.script',n=3));assert candidate.replace(new,old,1)==raw
 return raw,candidate,diff,{'before_sha256':H(raw),'after_sha256':H(candidate),'patch_sha256':H(diff),'file':'gamedata/scripts/op22_compat.script','changed_scope':'exact manager block only; all unrelated compatibility code byte-identical','old_block_sha':H(old),'new_block_sha':H(new),'status':'OFFLINE_NATIVE_LUA_DLL_AND_ACTUAL_MARSHAL_SOURCE_HARNESS_ONLY_RUNTIME_UNTESTED'}
def native_raw(repo,g):
 e=load('envelope',repo/'tests/audit_save_envelope.py');raw=(repo/'.local/agent-staging/actor-events/wave14-heal15/healthy_firstquest.scop').read_bytes();assert H(raw)==SAVE;d=e.decode(raw,e.decoder(g/'bin_ixray_wave14/lzo2.dll'));q,n=e.chunks(d)[0xa];m=d[q+4:q+n];reader=load('raw_evidence',P/'raw_queue_evidence.py');out=[]
 for name in (b'op22_queues',b'rqueues'):
  v,i,j,digest=reader.named(m,name);out.append(b'\x8e'+m[i:j]);assert H(m[i:j])==digest
 return out

def test(repo,g,marshal,raw,candidate):
 p=g/'bin_ixray_wave14/lua51.dll';assert H(p.read_bytes())==LUA and H((repo/'.local/ixray-source/src/xrScripts/lmarshal.c').read_bytes())==MSRC
 os.add_dll_directory(str(p.parent));l=ctypes.CDLL(str(p));m=ctypes.CDLL(str(marshal));l.luaL_newstate.restype=ctypes.c_void_p;l.luaL_openlibs.argtypes=[ctypes.c_void_p];l.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];l.luaL_loadbuffer.restype=ctypes.c_int;l.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];l.lua_pcall.restype=ctypes.c_int;l.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];l.lua_tolstring.restype=ctypes.c_char_p;l.lua_settop.argtypes=[ctypes.c_void_p,ctypes.c_int];l.lua_pushlstring.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t];l.lua_setfield.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_char_p];l.lua_close.argtypes=[ctypes.c_void_p];m.luaopen_marshal.argtypes=[ctypes.c_void_p];m.luaopen_marshal.restype=ctypes.c_int;s=l.luaL_newstate();assert s
 try:
  l.luaL_openlibs(s);assert m.luaopen_marshal(s)==1;l.lua_settop(s,0)
  for k,v in zip((b'BASELINE',b'CANDIDATE',b'RAW_OLD_IX_QUEUES',b'RAW_OLD_IX_RQUEUES'),(raw,candidate,*native_raw(repo,g))):l.lua_pushlstring(s,v,len(v));l.lua_setfield(s,-10002,k)
  b=(P/'queue_selftest.lua').read_bytes();rc=l.luaL_loadbuffer(s,b,len(b),b'@op22-prerandom-queue-regression');assert rc==0,l.lua_tolstring(s,-1,None);rc=l.lua_pcall(s,0,0,0);assert rc==0,l.lua_tolstring(s,-1,None)
 finally:l.lua_close(s)
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--repo',required=True,type=Path);a.add_argument('--game',required=True,type=Path);a.add_argument('--marshal-dll',required=True,type=Path);a.add_argument('--write',action='store_true');x=a.parse_args();raw,candidate,diff,manifest=patch(x.game);test(x.repo,x.game,x.marshal_dll,raw,candidate);manifest.update({'actual_wave14_lua_dll_sha':LUA,'actual_marshaled_source_sha':MSRC,'isolated_marshaler_dll_sha':H(x.marshal_dll.read_bytes()),'actual_healthy_source_sha':SAVE});q=P/'op22-gamedata-prerandom-original-ring.patch';m=P/'PRERANDOM_ORIGINAL_RING.json';
 if x.write:
  assert not q.exists() and not m.exists();q.write_bytes(diff);m.write_text(json.dumps(manifest,indent=2),encoding='utf-8')
 else:
  assert q.read_bytes()==diff;prior=json.loads(m.read_text(encoding='utf-8'));assert {k:v for k,v in prior.items() if k!='isolated_marshaler_dll_sha'}=={k:v for k,v in manifest.items() if k!='isolated_marshaler_dll_sha'}
 print(json.dumps(manifest,indent=2))
