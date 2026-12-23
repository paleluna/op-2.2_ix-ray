"""Hash-guarded actual LuaJIT extracted net_base:get + tail_data mocks. No game launch or source writes."""
from pathlib import Path
import argparse,ctypes,hashlib,json,sys,os
R=Path(__file__).resolve().parent;p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo',type=Path);p.add_argument('--script',type=Path,required=True);p.add_argument('--lua-dll',type=Path,required=True);a=p.parse_args();repo=a.repo or next(x for x in R.parents if (x/'tools/verify_native_patch_chain.py').is_file());sys.path.insert(0,str(repo/'tools'));from verify_native_patch_chain import apply_delta
sha=lambda x:hashlib.sha256(x).hexdigest();m=json.loads((R/'GAMEDATA_M_NETPK_MODE_SAFE.json').read_text());rec=m['files'][0];raw=a.script.read_bytes();patch=(R/'op22-gamedata-m-netpk-mode-safe.patch').read_bytes();assert sha(raw)==rec['before_sha256'] and sha(patch)==m['patch_sha256'];new=apply_delta(raw,patch.split(b'--- a/',1)[1]);assert sha(new)==rec['after_sha256']
def excerpt(b,a,z):return b[b.index(a):b.index(z,b.index(a))]
a1=b'function net_base:get()';a2=b'-- Set -----------';a3=b'function net_cse_abstract:get(packet)';a4=b'function net_cse_abstract:set';tail1=b'function tail_data:get_pk()';tail2=b'function tail_data:peekPartFrom'
oldget=excerpt(raw,a1,a2);newget=excerpt(new,a1,a2);tails=excerpt(raw,tail1,tail2)
assert excerpt(raw,a3,a4)==excerpt(new,a3,a4) and excerpt(raw,tail1,tail2)==excerpt(new,tail1,tail2)
assert raw[:raw.index(a1)]==new[:new.index(a1)] and raw[raw.index(a2):]==new[new.index(a2):]
lua=r'''
local oldcode,newcode,tailcode=...
function bit_and(mode,flag) if flag==1 then return mode%2 else return math.floor(mode/2)%2*2 end end
local logs={} function log(fmt,...) logs[#logs+1]=string.format(fmt,...) end
local P={};P.__index=P
function P:w_begin(v)self.bytes={0,0};self.pos=0 end
function P:w_u8(v)self.bytes[#self.bytes+1]=v end
function P:w_tell()return #self.bytes end
function P:r_tell()return self.pos end
function P:r_seek(n)self.pos=n end
function P:r_elapsed()return #self.bytes-self.pos end
function P:r_eof()return self.pos==#self.bytes end
function P:r_u8()assert(self.pos<#self.bytes);self.pos=self.pos+1;return self.bytes[self.pos] end
local packets=0
function net_packet()packets=packets+1;return setmetatable({bytes={},pos=0},P)end
net_base={};assert(loadstring(oldcode))();local oldget=net_base.get
net_base={};assert(loadstring(newcode))();local newget=net_base.get
local T={};T.__index=T;tail_data=setmetatable(T,{__call=function()return setmetatable({},T)end});assert(loadstring(tailcode))();local actualpeek=T.peekFrom
local function obj(mode,readSt,readUp)
 local o={stwrites=0,upwrites=0};function o:name()return 'fixture' end
 function o:STATE_Write(p)self.stwrites=self.stwrites+1;p:w_u8(11);p:w_u8(22);p:w_u8(33) end
 function o:UPDATE_Write(p)self.upwrites=self.upwrites+1;p:w_u8(44);p:w_u8(55) end
 local self={obj=o,_mode=mode,dbg=false,size=-1,size_upd=-1}
 function self:_read(t,st,up)
  assert((st~=nil)==(mode%2==1));assert((up~=nil)==(mode>=2))
  if st then t.state={};for i=1,readSt do t.state[i]=st:r_u8() end end
  if up then assert(type(t.upd)=='table');t.upd.update={};for i=1,readUp do t.upd.update[i]=up:r_u8() end else assert(t.upd==nil) end
 end
 return self
end
local function key(t)
 if type(t)~='table' then return tostring(t) end
 local a={};for k,v in pairs(t) do if k~='pk' then a[#a+1]=tostring(k)..'='..key(v) end end
 table.sort(a);return '{'..table.concat(a,',')..'}'
end
local function run(fn,mode,rs,ru)
 logs={};packets=0;local self=obj(mode,rs,ru);local ok,res=pcall(fn,self)
 return ok,res,self,logs,packets
end
-- Exact old public defect, valid full path, unchanged no-object and base-only mode.
for _,mode in ipairs({1,2}) do local ok,err=run(oldget,mode,3,2);assert(not ok and string.find(err,mode==1 and "uppk" or "stpk",1,true)) end
for _,fn in ipairs({oldget,newget}) do local ok,t,s,l,p=run(fn,0,3,2);assert(ok and next(t)==nil and s.obj.stwrites==0 and s.obj.upwrites==0 and p==0 and #l==0);local x=obj(3,3,2);x.obj=nil;assert(next(fn(x))==nil) end
-- All 3 valid modes, exact native writer count/return fields, no diagnostic noise.
for _,mode in ipairs({1,2,3}) do
 local ok,t,s,l,p=run(newget,mode,3,2);assert(ok and #l==0)
 assert(s.obj.stwrites==(mode%2==1 and 1 or 0) and s.obj.upwrites==(mode>=2 and 1 or 0) and p==(mode==3 and 2 or 1))
 assert((t.state~=nil)==(mode%2==1) and (t.upd~=nil)==(mode>=2))
 if t.state then assert(key(t.state)==key({11,22,33}) and s.size==3) else assert(s.size==-1) end
 if t.upd then assert(key(t.upd.update)==key({44,55}) and s.size_upd==2) else assert(s.size_upd==-1) end
end
-- Actual extracted tail_data get_pk/peekFrom: byte preservation for state/update opaque tails, all modes.
for _,mode in ipairs({1,2,3}) do
 local ok,t,s,l,p=run(newget,mode,1,1);assert(ok and #l==0)
 if mode%2==1 then assert(t.__tail_size==4 and t.__tail.pk.bytes[3]==22 and t.__tail.pk.bytes[4]==33 and s.size==1) else assert(t.__tail==nil) end
 if mode>=2 then assert(t.upd.__tail_size==3 and t.upd.__tail.pk.bytes[3]==55 and s.size_upd==1) else assert(t.upd==nil) end
end
for _,sizes in ipairs({{3,2},{1,1}}) do local a,b,s1,l1,p1=run(oldget,3,sizes[1],sizes[2]);local c,d,s2,l2,p2=run(newget,3,sizes[1],sizes[2]);assert(a and c and key(b)==key(d) and s1.size==s2.size and s1.size_upd==s2.size_upd and key(l1)==key(l2) and p1==p2) end
-- Force a diagnostic only: deliberately fake peekFrom leaving remaining bytes; absent side should be zero.
T.peekFrom=function(self,src)self:get_pk();return self end
for _,mode in ipairs({1,2,3}) do local ok,t,s,l=run(newget,mode,1,1);assert(ok and #l==1 and l[1]==string.format('fixture elapsed std: %i upd:%i',mode%2==1 and 2 or 0,mode>=2 and 1 or 0)) end
T.peekFrom=actualpeek
print('PASS actual extracted v136 net_base:get/tail_data in Wave11 LuaJIT: old mode1/2 nil errors reproduced; 0/1/2/3/no-object, exact writer counts/read fields/size, opaque tails, full-path equivalence, nil-safe residual diagnostics')
'''.encode('ascii')
with os.add_dll_directory(str(a.lua_dll.parent.resolve())):
 l=ctypes.CDLL(str(a.lua_dll.resolve()));l.luaL_newstate.restype=ctypes.c_void_p;l.luaL_openlibs.argtypes=[ctypes.c_void_p];l.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];l.luaL_loadbuffer.restype=ctypes.c_int;l.lua_pushlstring.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t];l.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];l.lua_pcall.restype=ctypes.c_int;l.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];l.lua_tolstring.restype=ctypes.c_char_p;l.lua_close.argtypes=[ctypes.c_void_p];st=l.luaL_newstate();assert st;l.luaL_openlibs(st)
 try:
  # Separate syntax state so full-module compiled closure is not executed or mixed with fixture.
  syn=l.luaL_newstate();assert syn
  try:rc=l.luaL_loadbuffer(syn,new,len(new),b'@m_netpk_mode_safe_full');assert not rc,l.lua_tolstring(syn,-1,None)
  finally:l.lua_close(syn)
  rc=l.luaL_loadbuffer(st,lua,len(lua),b'@m_netpk_modes_fixture');assert not rc,l.lua_tolstring(st,-1,None)
  for b in (oldget,newget,tails):l.lua_pushlstring(st,b,len(b))
  rc=l.lua_pcall(st,3,0,0);assert not rc,l.lua_tolstring(st,-1,None)
 finally:l.lua_close(st)
print('PASS exact v136 a756 source/patch/after hashes and full Lua syntax; abstract mode0 getter byte-identical')
