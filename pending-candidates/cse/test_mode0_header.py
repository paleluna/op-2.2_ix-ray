"""Read-only actual Lua source mode0 header codec/static callback fixture."""
from pathlib import Path
import hashlib,json,struct,ctypes,sys
r=Path(__file__).parent;m=json.loads((r/'MODE0_MANIFEST.json').read_text());raw=Path(sys.argv[1]).read_bytes();candidate=(r/'m_netpk-mode0-candidate.script').read_bytes();assert hashlib.sha256(raw).hexdigest()==m['source_sha256'];assert hashlib.sha256(candidate).hexdigest()==m['after_sha256']
def source(b):
 b=b.replace(b'\r\n',b'\n');a=b.index(b'_r_u8 =');z=b.index(b'_r_l8szbv',a);i=b.index(b'function tail_data:__init()');j=b.index(b'-- Helper: switchings',i);k=b.index(b'class "net_cse_abstract"');l=b.index(b'class "net_cse_alife_object"',k);return b[a:z]+b[i:j]+b[k:l]
# Reuse tested exact in-memory packet methods from sibling test; no game/files in Lua.
s= (r/'test_m_netpk_schema.py').read_text(encoding='utf-8');start=s.index("lua=br'''")+len("lua=br'''");end=s.index('local old,new,trader',start);pre=s[start:end].encode('ascii')
pre=pre.replace(b'return p\nend',b'''function p:r_tell()return self.pos-1 end
 function p:w_tell()return #self.data end
 function p:r_elapsed()return #self.data-self.pos+1 end
 function p:r_seek(pos)assert(pos<#self.data);self.pos=pos+1 end
 function p:w_begin(id)self.data='';self:w_u16(id)end
 return p
end''')
lua=pre+br'''
function net_packet()return packet()end
local bits_mode={[0]=0};local tail_data={};tail_data.__index=tail_data;setmetatable(tail_data,{__call=function(c)local x=setmetatable({},c);x:__init();return x end});_G.tail_data=tail_data
function log()end
local function load(src)local f=assert(loadstring(src));local env=setmetatable({class=class,can_ver=can_ver,bits_mode=bits_mode,script_version=7},{__index=_G,__newindex=_G});setfenv(f,env);f()end
local old,new,c135,c118,full135,expected135,expected118,expectedfull=...
local function apply(data,expected,src)
 load(src);local p=packet(data);local obj={online=false};local o=net_cse_abstract(obj,0,nil,nil);o:setCallback({direction=vector():set(1,2,3)});assert(obj.cb_netpk);obj.cb_netpk(obj,p);assert(p.data==expected,'header mutation corrupted bytes or failed');assert(obj.cb_netpk==nil)
end
assert(not pcall(apply,c135,expected135,old),'baseline fresh native packet erroneously passed')
apply(c135,expected135,new);apply(c118,expected118,new);apply(full135,expectedfull,new)
print('PASS actual Lua mode0 callback: old fresh cursor failure; current v135/script7 and legacy v118, opaque nonempty client bytes and state tail retained; exact direction-only byte change')
'''
def build(version,tail):
 prefix=struct.pack('<H',1)+b'aem_lamp\0fixture\0'+bytes([0,254])+struct.pack('<3f',4,5,6)
 rest=struct.pack('<6H',0,42,65535,65535,33,version)+(struct.pack('<H',3) if version>120 else b'')+struct.pack('<HH',7,5)+b'\x11\x00\xff\x20\x80'+struct.pack('<HH',65535,len(tail)+2 if tail else 0)+tail
 return prefix+struct.pack('<3f',0,0,0)+rest,prefix+struct.pack('<3f',1,2,3)+rest
c135,e135=build(135,b'');c118,e118=build(118,b'');f135,efull=build(135,b'\x01\x22\xff\x00')
l=ctypes.CDLL(sys.argv[2]);l.luaL_newstate.restype=ctypes.c_void_p;l.luaL_openlibs.argtypes=[ctypes.c_void_p];l.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];l.luaL_loadbuffer.restype=ctypes.c_int;l.lua_pushlstring.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t];l.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];l.lua_pcall.restype=ctypes.c_int;l.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];l.lua_tolstring.restype=ctypes.c_char_p;l.lua_close.argtypes=[ctypes.c_void_p];state=l.luaL_newstate();l.luaL_openlibs(state);args=[source(raw),source(candidate),c135,c118,f135,e135,e118,efull]
try:
 rc=l.luaL_loadbuffer(state,lua,len(lua),b'@mode0_test');assert not rc,l.lua_tolstring(state,-1,None)
 for a in args:l.lua_pushlstring(state,a,len(a))
 rc=l.lua_pcall(state,len(args),0,0);assert not rc,l.lua_tolstring(state,-1,None)
finally:l.lua_close(state)
