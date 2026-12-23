"""Synthetic exact native PH skeleton wire tests using Wave10 Lua 5.1; no game, no native entity writes."""
from pathlib import Path
import ctypes, hashlib, json, struct, sys
R=Path(__file__).resolve().parent
raw=Path(sys.argv[1]).read_bytes(); dll=Path(sys.argv[2])
manifest=json.loads((R/'SKELETON_MASK_MANIFEST.json').read_text())
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(raw)==manifest['files'][0]['before_sha256']
patch=(R/'m_netpk-skeleton-mask-on-combined.patch').read_bytes();assert sha(patch)==manifest['patch_sha256']
repo=next(x for x in R.parents if (x/'tools/verify_native_patch_chain.py').is_file());sys.path.insert(0,str(repo/'tools'));from verify_native_patch_chain import apply_delta
candidate=apply_delta(raw,patch.split(b'--- a/',1)[1]);assert sha(candidate)==manifest['files'][0]['after_sha256']
def span(b,a,z):
 i=b.index(a);return b[i:b.index(z,i)]
def funcs(b):
 b=b.replace(b'\r\n',b'\n');return span(b,b'_r_u8 =',b'_r_l8szbv')+span(b,b'class "net_cse_ph_skeleton"',b'class "net_cse_alife_dynamic_object"')
sentinel=b'\xbe\xef'
base=b'fixture_skeleton\0'+struct.pack('<BH',4,0xffff)
low=bytes([0xa1,0x82,0x33,0x04,0xa5,0x66,0x17,0xf8]);high=bytes([0x42,0x91,0x65,0xa0,0x7d,0x12,0xff,0x56])
def fixture(n):
 header=base+low+struct.pack('<H6fH',3,-1,-2,-4,1,2,4,n)
 bones=b''.join(bytes([i%256,(i+2)%256,0xc3,0x8c,(i+8)%256,0x47,0x2d,i%2]) for i in range(n))
 return header+(high if n>64 else b'')+bones+sentinel
specimens=[b'fixture_skeleton\0'+struct.pack('<BH',0,0xffff)+sentinel,*[fixture(n) for n in (0,1,64,65,128)]]
# Use existing simple in-memory packet methods from the previously proven codec harness, without executing its top-level test.
# Full exact Lua fixture source is self-contained below.
lua=br'''
os=nil;package=nil;require=nil;dofile=nil;loadfile=nil;io=nil
this=_G
function bit_and(x,y)local r,p=0,1 while x>0 and y>0 do if x%2==1 and y%2==1 then r=r+p end;x=math.floor(x/2);y=math.floor(y/2);p=p*2 end return r end
local function only_st(mode)return bit_and(mode,1)end
function vector()return {set=function(self,x,y,z)self.x=x;self.y=y;self.z=z;return self end}end
net_base={}
function super(obj,mode,can,name)local _,s=debug.getlocal(2,1);s.obj=obj;s._mode=mode;s.name=name end
local function class(name)return function(parent)local c={};c.__index=c;setmetatable(c,{__index=parent,__call=function(t,obj,mode)local s=setmetatable({},t);s:__init(obj,mode);return s end});_G[name]=c end end
local function packet(data)
 local p={data=data or '',pos=1};local function get(n)local x=p.data:sub(p.pos,p.pos+n-1);assert(#x==n,'out-of-bounds');p.pos=p.pos+n;return x end
 local function ru(n)local s=get(n);local v=0;for i=n,1,-1 do v=v*256+s:byte(i)end;return v end
 local function wu(v,n)local s='';v=v%(256^n);for i=1,n do s=s..string.char(v%256);v=math.floor(v/256)end;p.data=p.data..s end
 function p:r_u8()return ru(1)end;function p:r_u16()return ru(2)end;function p:r_s32()local x=ru(4);return x>=2^31 and x-2^32 or x end
 function p:w_u8(v)wu(v,1)end;function p:w_u16(v)wu(v,2)end;function p:w_s32(v)wu(v,4)end
 function p:r_bool()return self:r_u8()~=0 end;function p:w_bool(v)assert(type(v)=='boolean');self:w_u8(v and 1 or 0)end
 function p:r_stringZ()local x=assert(self.data:find('\0',self.pos,true),'no terminator');return get(x-self.pos+1):sub(1,-2)end
 function p:w_stringZ(v)self.data=self.data..v..'\0'end
 function p:r_float()local n=ru(4);local sign=n>=2^31 and -1 or 1;n=n%2^31;local e=math.floor(n/2^23);local mant=n%2^23;if n==0 then return sign*0 end;assert(e>0 and e<255,'non-normal');return sign*(1+mant/2^23)*2^(e-127)end
 function p:w_float(v)local sign=v<0 and 2^31 or 0;v=math.abs(v);if v==0 then wu(sign,4);return end;local f,e=math.frexp(v);local n=sign+(e+126)*2^23+math.floor((f*2-1)*2^23+.5);wu(n,4)end
 function p:r_vec3(out)return out:set(self:r_float(),self:r_float(),self:r_float())end
 function p:w_vec3(v)self:w_float(v.x);self:w_float(v.y);self:w_float(v.z)end
 function p:r_eof()return self.pos>#self.data end
 return p
end
local old,new,low,high,flagless,n0,n1,n64,n65,n128=...
local function load_schema(src)local f=assert(loadstring(src));local env=setmetatable({class=class,only_st=only_st},{__index=_G,__newindex=_G});setfenv(f,env);f() end
local function decode(data)
 local c=net_cse_ph_skeleton(nil,3);local p=packet(data);local t={};c:_read_st_props(t,p);return c,p,t
end
local function flags(t,v)assert(t.skeleton_name=='fixture_skeleton' and t.skeleton_flags==v and t.source_id==65535)end
local function tablebytes(t)if not t then return nil end return string.char(unpack(t))end
local function check(data,n)
 local c,p,t=decode(data);flags(t, n==nil and 0 or 4)
 if n~=nil then
  assert(t.bones_count==n and t.root_bone==3 and tablebytes(t.bones_mask)==low and t.bbox_min.x==-1 and t.bbox_max.z==4)
  assert(tablebytes(t.bones_mask_ex)==(n>64 and high or nil))
  assert((t.bones and #t.bones or 0)==n)
  for i=1,n do local b=t.bones[i];local k=i-1;assert(b.ph_position[1]==k%256 and b.ph_position[3]==0xc3 and b.ph_rotation[2]==(k+8)%256 and b.ph_rotation[4]==0x2d and b.enabled==(k%2==1))end
 end
 assert(p:r_u8()==0xbe and p:r_u8()==0xef and p:r_eof(),'shifted following bytes')
 local q=packet();c:_write_st_props(t,q);assert(q.data==data:sub(1,-3),'packet bytes changed')
end
load_schema(old)
local oldc,oldp,oldt=decode(n65);assert(#n65-oldp.pos+1==10 and oldt.bones_mask_ex==nil,'original second mask gap not reproduced')
local c,p,t=decode(n1);local q=packet();assert(t.bones[1].enabled==false);c:_write_st_props(t,q);assert(q.data:byte(-1)==1 and q.data~=n1:sub(1,-3),'old disabled-bone false overwrite not reproduced')
load_schema(new)
check(flagless,nil);check(n0,0);check(n1,1);check(n64,64);check(n65,65);check(n128,128)
local c,p,t=decode(n65);t.bones_mask_ex=nil;assert(not pcall(c._write_st_props,c,t,packet()),'missing extended mask silently fabricated')
print('PASS PH skeleton actual extracted Wave10 Lua functions: old 8-byte gap and disabled=false loss reproduced; flags absent, count 0/1/64/65/128, both raw masks, each bone raw bytes, following sentinel and byte-exact roundtrip; missing extended mask rejected')
'''
l=ctypes.CDLL(str(dll));l.luaL_newstate.restype=ctypes.c_void_p;l.luaL_openlibs.argtypes=[ctypes.c_void_p];l.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];l.luaL_loadbuffer.restype=ctypes.c_int;l.lua_pushlstring.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t];l.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];l.lua_pcall.restype=ctypes.c_int;l.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];l.lua_tolstring.restype=ctypes.c_char_p;l.lua_close.argtypes=[ctypes.c_void_p]
s=l.luaL_newstate();l.luaL_openlibs(s)
args=[funcs(raw),funcs(candidate),low,high,*specimens]
try:
 rc=l.luaL_loadbuffer(s,candidate,len(candidate),b'@m_netpk_skeleton_candidate');assert not rc,l.lua_tolstring(s,-1,None);print('PASS full candidate Lua syntax')
 rc=l.luaL_loadbuffer(s,lua,len(lua),b'@m_netpk_skeleton_fixture');assert not rc,l.lua_tolstring(s,-1,None)
 for a in args:l.lua_pushlstring(s,a,len(a))
 rc=l.lua_pcall(s,len(args),0,0);assert not rc,l.lua_tolstring(s,-1,None)
finally:l.lua_close(s)
