from __future__ import annotations
import pathlib,ctypes,hashlib,json,re
P=pathlib.Path(__file__).resolve().parent;D=pathlib.Path('C:/project/\u041e\u041f-2.2. dev')
s=(P/'op22_a55_native_trade.script').read_text(encoding='utf-8');H=lambda b:hashlib.sha256(b).hexdigest()
def block(a,b):return s[s.index(a):s.index(b,s.index(a))]
dll=D/'bin_ixray_wave27b_script_dialog_stop_candidate_a01/lua51.dll';assert H(dll.read_bytes())=='09fd13282c381f5b9afae3debb986474656d466006c80591e9da251f0ddcc47c';L=ctypes.CDLL(str(dll));L.luaL_newstate.restype=ctypes.c_void_p;L.luaL_openlibs.argtypes=[ctypes.c_void_p];L.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];L.luaL_loadbuffer.restype=ctypes.c_int;L.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];L.lua_pcall.restype=ctypes.c_int;L.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];L.lua_tolstring.restype=ctypes.c_char_p;L.lua_close.argtypes=[ctypes.c_void_p]
g=block('local APP=', 'local function emit(')+block('local function finite(', 'local function point(')+block('local function in_panel(', 'local function optional_intent(')
h='local S={}\n'+block('local function rect(', 'local function wallet_text(')
state='local TARGET=39198\n'+block('local function checked_inventory(', 'local function snapshot(')+block('local function state_matches(', 'local function baseline(')
hazard='local S={}\n'+block('local function finite(', 'local function iid(')+block('local function anchor_ok(', 'local function safety(')
receipts={}
for name,src in [('review_gates',g),('native_hover',h),('inventory_money',state),('anchor_hazard',hazard)]:
 test=(P/(name+'.model.lua')).read_text(encoding='utf-8');b=(src+'\n'+test).encode();st=L.luaL_newstate();L.luaL_openlibs(st);rc=L.luaL_loadbuffer(st,b,len(b),name.encode())
 if rc==0:rc=L.lua_pcall(st,0,0,0)
 err=L.lua_tolstring(st,-1,None) if rc else None;L.lua_close(st);assert rc==0,(name,err)
 receipts[name]={'extracted_source_sha256':H(src.encode()),'test_sha256':H(test.encode()),'combined_sha256':H(b),'status':'PASS actual extracted source, mocked host contracts only'}
(P/'A60B_V3_EXTRACTED_MODEL_RECEIPT.json').write_text(json.dumps({'dll_sha256':H(dll.read_bytes()),'controller_sha256':H((P/'op22_a55_native_trade.script').read_bytes()),'models':receipts},indent=2),encoding='utf-8')
