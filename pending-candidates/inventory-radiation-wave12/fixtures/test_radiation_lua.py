"""Run exact staged Lua schema codec in original IX Lua DLL with wire-byte packet stand-ins."""
from pathlib import Path
import ctypes as c,hashlib,struct,sys
root=Path(__file__).resolve().parent.parent
raw=Path(sys.argv[2]).read_bytes() if len(sys.argv)>2 else (root/'lua_work/gamedata/scripts/m_netpk.script').read_bytes()
src=raw.replace(b'\r\n',b'\n')
assert hashlib.sha256(raw).hexdigest() in ('8821bd286a683b88e83ea1ec3c8248edadfcbeae2ff76e3a8fb0e834837f31d0','ed00c47735ec6d62f46c8b513766305cfd4183c0f229bab5114585c53107aab8')
def span(a,z): i=src.index(a); return src[i:src.index(z,i)]
schema=span(b'_r_u8 =',b'_r_l8szbv')+span(b'function net_base:_read_st_props',b'function net_base:_read_up_props')+span(b'function net_cse_alife_inventory_item:_write_st_props',b'function net_cse_alife_inventory_item:_read_up_props')
# Extract the exact read/write field list, no full original script copied to fixture source.
i=src.index(b'class "net_cse_alife_inventory_item"'); a=src.index(b'\tself.st_props = {',i); z=src.index(b'\n\tself.up_props',a); props=src[a:z]
fixture=br'''
os=nil;package=nil;require=nil;dofile=nil;loadfile=nil;io=nil
this=_G; net_base={}; net_cse_alife_inventory_item={}; local self={}
function can_ver(ver)return true end
local function packet(data)
 local p={data=data or '',pos=1};local function get(n)local x=p.data:sub(p.pos,p.pos+n-1);assert(#x==n,'out of bounds');p.pos=p.pos+n;return x end
 local function ru(n)local s=get(n);local v=0;for i=n,1,-1 do v=v*256+s:byte(i)end;return v end
 local function wu(v,n)local s='';v=v%(256^n);for i=1,n do s=s..string.char(v%256);v=math.floor(v/256)end;p.data=p.data..s end
 function p:r_u8()return ru(1)end;function p:r_s32()local x=ru(4);return x>=2^31 and x-2^32 or x end
 function p:w_u8(v)wu(v,1)end;function p:w_s32(v)wu(v,4)end
 function p:r_bool()return self:r_u8()~=0 end;function p:w_bool(v)assert(type(v)=='boolean');self:w_u8(v and 1 or 0)end
 function p:r_stringZ()local x=assert(self.data:find('\0',self.pos,true),'no terminator');return get(x-self.pos+1):sub(1,-2)end
 function p:w_stringZ(v)self.data=self.data..v..'\0'end
 function p:r_float()local n=ru(4);local sign=n>=2^31 and -1 or 1;n=n%2^31;local e=math.floor(n/2^23);local mant=n%2^23;if n==0 then return sign*0 end;assert(e>0 and e<255,'non-normal');return sign*(1+mant/2^23)*2^(e-127)end
 function p:w_float(v)local sign=v<0 and 2^31 or 0;v=math.abs(v);if v==0 then wu(sign,4);return end;local f,e=math.frexp(v);local n=sign+(e+126)*2^23+math.floor((f*2-1)*2^23+.5);wu(n,4)end
 function p:r_eof()return self.pos>#self.data end
 return p
end
'''+schema+b'\n'+props+br'''
local cases={...}
for i,data in ipairs(cases) do
 local p=packet(data);local t={};net_base._read_st_props(self,t,p)
 assert(t.condition==.75 and t.upgrades[1]=='x' and t.upgrades[2]=='y' and t.weight==19.25)
 assert(type(t.weight_override)=='boolean' and t.weight_override==(i%2==0))
 if i<=2 then assert(t.radiation<0)elseif i<=4 then assert(t.radiation==0)else assert(t.radiation>0)end
 assert(p:r_u8()==190 and p:r_u8()==239 and p:r_eof())
 local q=packet();net_cse_alife_inventory_item._write_st_props(self,t,q);assert(q.data==data:sub(1,-3))
end
print('RADIATION_LUA_LOGIC PASS: all signed f32 bytes and false/true mass flags roundtrip before subclass sentinel')
'''
lib=c.CDLL(str(Path(sys.argv[1])));lib.luaL_newstate.restype=c.c_void_p
lib.luaL_loadbuffer.argtypes=[c.c_void_p,c.c_char_p,c.c_size_t,c.c_char_p];lib.luaL_loadbuffer.restype=c.c_int
lib.lua_tolstring.argtypes=[c.c_void_p,c.c_int,c.c_void_p];lib.lua_tolstring.restype=c.c_char_p
lib.lua_close.argtypes=[c.c_void_p];lib.luaL_openlibs.argtypes=[c.c_void_p]
lib.lua_pushlstring.argtypes=[c.c_void_p,c.c_char_p,c.c_size_t];lib.lua_pcall.argtypes=[c.c_void_p,c.c_int,c.c_int,c.c_int]
s=lib.luaL_newstate();assert s
try:
 rc=lib.luaL_loadbuffer(s,raw,len(raw),b'@m_netpk-v137');assert rc==0,lib.lua_tolstring(s,-1,None);print('RADIATION_LUA_SYNTAX PASS')
finally:lib.lua_close(s)
s=lib.luaL_newstate();assert s
try:
 lib.luaL_openlibs(s);rc=lib.luaL_loadbuffer(s,fixture,len(fixture),b'@radiation_fixture');assert rc==0,lib.lua_tolstring(s,-1,None)
 cases=[struct.pack('<fI',.75,2)+b'x\0y\0'+struct.pack('<Bff',w,19.25,r)+b'\xbe\xef' for r in (-.025,0,.09) for w in (0,1)]
 for b in cases:lib.lua_pushlstring(s,b,len(b))
 rc=lib.lua_pcall(s,len(cases),0,0);assert rc==0,lib.lua_tolstring(s,-1,None)
finally:lib.lua_close(s)

