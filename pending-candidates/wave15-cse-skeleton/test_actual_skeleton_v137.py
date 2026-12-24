#!/usr/bin/env python3
"""Read immutable actual IX v137 registry, prove current and candidate skeleton codec on real slices and synthetic >64. No engine process, no live write."""
from pathlib import Path
import argparse, ast, ctypes, hashlib, importlib.util, json, struct, sys, collections

def require(ok,msg):
 if not ok: raise ValueError(msg)
sha=lambda b:hashlib.sha256(b).hexdigest()
SEED='5f0bb4dee73b1983a7db15bf998aa2f181200be44c989951dc44e064082f81e2'

def load(name,path):
 s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

def native_samples(repo,seed,lzo):
 m=load('v137_native_registry',repo/'pending-candidates/wave13-v137-runtime/retry-a02/v137_runtime_fixture.py')
 h,env,rows=m.records(repo,seed,lzo,137);require(h==SEED and env['objects']==32844,'wrong immutable seed')
 prefix=('dog_','tushkano_','boar_','flesh_','pseudodog_','bloodsucker_','snork_','burer_','chimera_','controller_','poltergeist_','giant_')
 counts=collections.Counter();samples=[];rows_detail=[]
 for id,row in rows.items():
  if not row['section'].startswith(prefix):continue
  q=m.base_visual(row['state']);health=q.take('BBBf')[-1];n=q.take('I');require(n<=4096,'invalid native out vector');ov=[q.take('H') for _ in range(n)];n=q.take('I');require(n<=4096,'invalid native in vector');iv=[q.take('H') for _ in range(n)];q.skip(10);static_out=q.z();static_in=q.z();q.skip(3)
  start=q.p;anim=q.z();flags,source=q.take('BH');counts[(row['section'],bool(flags&4))]+=1
  if not flags&4:continue
  low,root,*bbox,c=q.take('QH6fH');require(0<=c<=128,'invalid skeleton count');high=q.take('Q') if c>64 else None
  records_start=q.p;enabled=[q.take('8B')[-1] for _ in range(c)];require(all(v in (0,1) for v in enabled),'invalid bone enabled byte')
  end=q.p;data=row['state'][start:end];tail=row['state'][end:];require(len(tail)>0,'no following class data')
  false_offsets=[records_start-start+8*i+7 for i,v in enumerate(enabled) if not v]
  samples.append((data,tail,false_offsets));rows_detail.append({'id':id,'section':row['section'],'name':row['name'],'health':health,'state_sha256':row['state_sha'],'skeleton_offset':start,'skeleton_bytes':len(data),'skeleton_sha256':sha(data),'following_bytes':len(tail),'following_sha256':sha(tail),'flags':flags,'source':source,'bones_count':c,'disabled_bones':enabled.count(0),'enabled_bones':enabled.count(1),'low_mask_hex':f'{low:016x}','high_mask_hex':None if high is None else f'{high:016x}'})
 require(sum(counts.values())==439 and len(samples)==26,'unexpected bounded sample set');dog=next(x for x in rows_detail if x['id']==5701);require(dog['section']=='dog_weak' and dog['health']==0 and dog['bones_count']==dog['disabled_bones']==15,'wrong actual specimen')
 return h,env,counts,samples,rows_detail

def main():
 p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--game-root',type=Path,required=True);p.add_argument('--stage',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();repo=a.repo;d=a.game_root;stage=a.stage
 schema=d/'gamedata/scripts/m_netpk.script';dll=d/'bin_ixray_wave14/lua51.dll';lzo=d/'bin_ixray_wave14/lzo2.dll';seed=repo/'.local/agent-staging/actor-events/wave14-heal15/healthy_firstquest.scop';raw=schema.read_bytes();sys.path.insert(0,str(repo/'tools'));from verify_native_patch_chain import apply_delta
 def apply(b,slug,title):
  m=json.loads((stage/('GAMEDATA_'+title+'.json')).read_text());diff=(stage/('op22-gamedata-'+slug+'.patch')).read_bytes();require(sha(diff)==m['patch_sha256'] and sha(b)==m['files'][0]['before_sha256'],'patch baseline');n=apply_delta(b,diff.split(b'--- a/',1)[1]);require(sha(n)==m['files'][0]['after_sha256'],'patch output');return n,m
 false,fm=apply(raw,'skeleton-disabled-bones','SKELETON_DISABLED_BONES');full,hm=apply(false,'skeleton-extended-mask','SKELETON_EXTENDED_MASK')
 h,env,counts,samples,details=native_samples(repo,seed,lzo)
 def span(b,start,end):i=b.index(start);return b[i:b.index(end,i)]
 def funcs(b):b=b.replace(b'\r\n',b'\n');return span(b,b'_r_u8 =',b'_r_l8szbv')+span(b,b'class "net_cse_ph_skeleton"',b'class "net_cse_alife_dynamic_object"')
 prev=ast.parse((repo/'pending-candidates/cse/test_skeleton_mask.py').read_text(encoding='utf-8'));harness=next(ast.literal_eval(x.value) for x in prev.body if isinstance(x,ast.Assign) and [t.id for t in x.targets if isinstance(t,ast.Name)]==['lua']);mock=harness.split(b'local old,new,low,high,flagless,n0,n1,n64,n65,n128=...',1)[0];require(b'local function packet(data)' in mock,'missing model harness')
 mock=mock.replace(b'local sign=v<0 and 2^31 or 0;',b'local sign=(v<0 or (v==0 and 1/v<0)) and 2^31 or 0;')
 low=bytes([0xa1,0x82,0x33,4,0xa5,0x66,0x17,0xf8]);high=bytes([0x42,0x91,0x65,0xa0,0x7d,0x12,0xff,0x56])
 def synthetic(n):return b'fixture\0'+struct.pack('<BH',4,0xffff)+low+struct.pack('<H6fH',3,-1,-2,-4,1,2,4,n)+(high if n>64 else b'')+b''.join(bytes([i%256,(i+2)%256,0xc3,0x8c,(i+8)%256,0x47,0x2d,i%2]) for i in range(n))
 synth=[synthetic(n) for n in (0,1,64,65,128)]
 body=br'''
 local args={...};local old,correct,full,low,high=args[1],args[2],args[3],args[4],args[5]
 local function load_schema(src)local f=assert(loadstring(src));local env=setmetatable({class=class,only_st=only_st},{__index=_G,__newindex=_G});setfenv(f,env);f() end
 local function decode(data)local c=net_cse_ph_skeleton(nil,3);local p=packet(data);local t={};c:_read_st_props(t,p);return c,p,t end
 local function reencode(data,tail,change)
  local c,p,t=decode(data..tail);assert(p.pos==#data+1,'actual following boundary was shifted');assert(p.data:sub(p.pos)==tail)
  if change then change(t) end
  local q=packet();c:_write_st_props(t,q);return q.data,t
 end
 local function bytes(x)return string.char(unpack(x))end
 local tail='\190\239';local n0,n1,n64,n65,n128=unpack(args,6,10)
 load_schema(old);local c,p,t=decode(n65..tail);assert(p.pos==#n65-7 and not t.bones_mask_ex,'original extended mask bug not reproduced')
 local oldout,t=reencode(n1,tail);assert(t.bones[1].enabled==false and oldout:byte(-1)==1 and oldout~=n1,'original false bug not reproduced')
 load_schema(correct);for _,s in ipairs({n0,n1,n64})do assert(reencode(s,tail)==s,'false-only candidate changed synthetic state')end
 local defaulted=reencode(n1,tail,function(t)t.bones[1].enabled=nil end);assert(defaulted:byte(-1)==1,'nil default not preserved')
 local c,p,t=decode(n65..tail);assert(p.pos==#n65-7 and not t.bones_mask_ex,'false-only delta unexpectedly changed extended mask behavior')
 load_schema(full);for _,s in ipairs({n0,n1,n64,n65,n128})do local out,t=reencode(s,tail);assert(out==s);assert(bytes(t.bones_mask)==low);if t.bones_count>64 then assert(bytes(t.bones_mask_ex)==high)end end
 local c,p,t=decode(n65..tail);t.bones_mask_ex=nil;assert(not pcall(c._write_st_props,c,t,packet()),'missing extended mask silently written')
 local total,loss,controls=0,0,0
 for i=11,#args,3 do
  local data,after,expected=args[i],args[i+1],args[i+2]
  load_schema(old);local o,t=reencode(data,after);assert(o==expected,'unexpected original change beyond explicit disabled bytes');if o~=data then loss=loss+1 else controls=controls+1 end
  load_schema(correct);local c,t=reencode(data,after);assert(c==data,'false-only actual native specimen changed')
  load_schema(full);local f,t=reencode(data,after);assert(f==data,'optional full actual native specimen changed');total=total+1
 end
 assert(total==26 and loss>0 and controls>0);print('PASS '..total..' actual saved native PH specimen slices; old false loss '..loss..', old unchanged '..controls..'; both candidates preserve exact all bytes and following boundaries; synthetic >64 separate')
 '''
 args=[funcs(raw),funcs(false),funcs(full),low,high,*synth]
 for data,tail,offsets in samples:
  old=bytearray(data)
  for i in offsets:require(old[i]==0,'false-offset was not disabled');old[i]=1
  args.extend([data,tail,bytes(old)])
 l=ctypes.CDLL(str(dll));l.luaL_newstate.restype=ctypes.c_void_p;l.luaL_openlibs.argtypes=[ctypes.c_void_p];l.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];l.luaL_loadbuffer.restype=ctypes.c_int;l.lua_pushlstring.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t];l.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];l.lua_pcall.restype=ctypes.c_int;l.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];l.lua_tolstring.restype=ctypes.c_char_p;l.lua_close.argtypes=[ctypes.c_void_p];l.lua_settop.argtypes=[ctypes.c_void_p,ctypes.c_int];l.lua_checkstack.argtypes=[ctypes.c_void_p,ctypes.c_int];l.lua_checkstack.restype=ctypes.c_int
 s=l.luaL_newstate();l.luaL_openlibs(s)
 try:
  for b in (false,full):
   rc=l.luaL_loadbuffer(s,b,len(b),b'@candidate');require(not rc,str(l.lua_tolstring(s,-1,None)));l.lua_settop(s,0)
  lua=mock+body;rc=l.luaL_loadbuffer(s,lua,len(lua),b'@actual_saved_bone_test');require(not rc,str(l.lua_tolstring(s,-1,None)));require(l.lua_checkstack(s,len(args)+10),'Lua stack capacity')
  for b in args:l.lua_pushlstring(s,b,len(b))
  rc=l.lua_pcall(s,len(args),0,0);require(not rc,str(l.lua_tolstring(s,-1,None)))
 finally:l.lua_close(s)
 require(schema.read_bytes()==raw and sha(seed.read_bytes())==SEED,'live schema or seed changed')
 rep={'status':'standalone_actual_native_saved_packet_slices_verified','scope':'actual immutable save raw PH slices tested with real current extracted Lua codec methods in standalone actual Wave14 Lua DLL mock packet, not actual native game callback or STATE_Read; >64 only synthetic','seed_sha256':h,'seed_objects':env['objects'],'bounded_monster_prefix_candidates':sum(counts.values()),'saved_data_specimens':len(samples),'old_disabled_byte_loss_specimens':sum(bool(x[2]) for x in samples),'old_unchanged_control_specimens':sum(not x[2] for x in samples),'actual_disabled_bone_count':sum(len(x[2]) for x in samples),'actual_max_bones_count':max(x['bones_count'] for x in details),'actual_over64_count':sum(x['bones_count']>64 for x in details),'lua_sha256':sha(dll.read_bytes()),'false_patch':fm,'optional_extended_mask_patch':hm,'specimens':details,'live_schema_unchanged':True,'seed_unchanged':True}
 a.output.write_text(json.dumps(rep,indent=2)+'\n');print(json.dumps({k:v for k,v in rep.items() if k!='specimens'},indent=2))
if __name__=='__main__':main()
