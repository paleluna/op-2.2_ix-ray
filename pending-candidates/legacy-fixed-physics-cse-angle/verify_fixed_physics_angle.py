#!/usr/bin/env python3
"""Read exact original binder + raw immutable v137 prop poses and run actual Lua DLL helper with bounded mocks. No game/physics/save writes."""
from pathlib import Path
import argparse,collections,ctypes,hashlib,importlib.util,json,math,re,struct,sys
H=lambda b:hashlib.sha256(b).hexdigest()
PRE='eebf342a011aed4e334fc039cab95021709e814f7ece78481aa48d69a7ce4c8b';POST='95ae56b2c0dd0bdb56e2b8f42d86c721338d40a5b1cbc903cb36977248d176a9';PATCH='e024fa0ba428e8ce10e78416ee585bc32b3844ee44bd21917499be1e82c2382a';ORIG='6dbda574037351bad6290bae613e865f9dd60c3bb7c5c052a90b0ad8390e7e5e';HELPER='5fd2dfffb35546c5aa272bc31352a0713e005a062832ef551a9b6d5f65293fcb';SEED='5f0bb4dee73b1983a7db15bf998aa2f181200be44c989951dc44e064082f81e2';LUA='09fd13282c381f5b9afae3debb986474656d466006c80591e9da251f0ddcc47c';LZO='98d9c51e17402c8b0c04b91d0879915f92fc4f15bb6f9dade1c666f8153eec8b'
SOURCE={'xrServerEntities/xrServer_Objects_script.cpp':'391329a054f0fff082437249c99da614b1df446156e830527769586f565ce916','xrServerEntities/xrServer_Objects_ALife_script.cpp':'c8722096c4e6a99381c9859c55fe806e26c89cf61dc39709c6d396ada8c86359','xrServerEntities/xrServer_Object_Base.cpp':'54ea7722de71cada6beabc12b5a3918238e480bf8e1ece7d5a369c2316dca42e','xrServerEntities/xrServer_Objects_ALife.cpp':'7222e35d4185cccb00a00dc68dcbd31a7a251c5c8c2527ba229bd447d7d93e3e','xrGame/physics_element_scripted.cpp':'3c501d9375155414d176a9d966597f76ef8fbde63bd09b744be14d76220de1d8','xrGame/physics_shell_scripted.cpp':'cbb48e8bbca9db89477984000b73ca4cfb2abd2e44bb19544cc4d4e3c777ef7f','xrGame/script_game_object_script3.cpp':'e06b103bf307a38c7081159cf1a5569366ed4d3432646736dadd3b2818a940ee'}
CONFIG={'gamedata/configs/misc/items.ltx':'4151dace6568a89e93018e1be7141aa1d2278d67afae72617882829e0f4b32c4','gamedata/configs/m_netpk.ltx':'f9d34780f23f022e2db937043c363b2b3bde32512e4f38efed9d623ccb14ab01','gamedata/scripts/cse/se_item.script':'d8dcb8f76c71861aa34f411466dffc60db183205cac730ce46ad0007e4ddfb6d'}

def req(ok,msg):
 if not ok: raise ValueError(msg)

def load(name,p):
 s=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

def helper(b):
 q=re.search(rb'(?ms)^local function physics_position_fix\(obj\)\r?\n.*?^end\s*\r?$',b);req(bool(q),'exact helper missing');return q[0]

def raw_props(r,d):
 m=load('reg',r/'pending-candidates/wave13-v137-runtime/retry-a02/v137_runtime_fixture.py');a=m.load('env',r/'tests/audit_save_envelope.py');lzo=d/'bin_ixray_wave15/lzo2.dll';req(H(lzo.read_bytes())==LZO,'sealed native decoder changed');p=r/'.local/agent-staging/actor-events/wave14-heal15/healthy_firstquest.scop';raw=p.read_bytes();req(H(raw)==SEED,'actual report93 immutable save changed');dat=a.decode(raw,a.decoder(lzo));env=a.inspect(dat);o,n=a.chunks(dat)[2];q=m.Packet(dat[o:o+n]);count=q.take('I');c=collections.Counter();samples=[]
 for _ in range(count):
  n=q.take('H');sp=q.b[q.p:q.p+n];q.skip(n);n=q.take('H');q.skip(n);v=m.Packet(sp);req(v.take('H')==1,'M_SPAWN');sec,name=v.z(),v.z();v.skip(2);pos=v.take('3f');ang=v.take('3f');resp,i,parent,phantom,flags,ver,game,script,cdlen=v.take('9H');req(ver==137,'v137 only');v.skip(cdlen);v.skip(2);off=v.p;size=v.take('H');req(off+size==len(sp),'packet bounds')
  if sec not in ('physic_object','physic_destroyable_object'):continue
  st=v.rest();s=m.base_visual(st);anim=s.z();fl,source=s.take('BH');c[sec,'total']+=1
  if fl&4:c[sec,'saved_skeleton_not_audited']+=1;continue
  typ,mass=s.take('If');fixed=s.z();req(not s.rest() and math.isfinite(mass) and all(math.isfinite(x) for x in ang),'known prop suffix/pose');c[sec,'no_skeleton']+=1
  if fixed:
   c[sec,'has_fixed_bones']+=1
   if any(x!=0 for x in ang):c[sec,'fixed_nonzero_angle']+=1
   if any(x<0 for x in ang) and any(x>0 for x in ang):
    c[sec,'fixed_mixed_sign_angle']+=1
    if len(samples)<5:samples.append({'id':i,'section':sec,'name':name,'state_sha':H(st),'angle':ang,'angle_hex':struct.pack('<3f',*ang).hex(),'mass':mass,'physic_type':typ,'fixed_bones':fixed,'flags':fl,'native_version':ver})
 req(q.p==len(q.b) and H(p.read_bytes())==SEED and env['objects']==32844 and sum(c[s,'total'] for s in ('physic_object','physic_destroyable_object'))==8828 and c['physic_object','fixed_mixed_sign_angle']==156 and c['physic_destroyable_object','fixed_mixed_sign_angle']==137,'actual scope changed');return {'seed_sha':SEED,'objects':env['objects'],'counts':{f'{k[0]}:{k[1]}':v for k,v in c.items()},'selected_actual_mixed_poses':samples}

def main():
 q=argparse.ArgumentParser();q.add_argument('--repo',type=Path,required=True);q.add_argument('--game-root',type=Path,required=True);q.add_argument('--output',type=Path);a=q.parse_args();d=a.game_root.resolve(strict=True);r=a.repo.resolve(strict=True);req(d.name.lower().endswith(' dev'),'DEV only');out=Path(__file__).resolve().parent;p=d/'gamedata/scripts/binders/bind_physic_object.script';cur=p.read_bytes();patch=(out/'op22-gamedata-legacy-fixed-physics-cse-angle.patch').read_bytes();req(H(cur)==PRE and H(patch)==PATCH,'preimage/patch identity');sys.path.insert(0,str(r/'tools'));from verify_native_patch_chain import apply_delta;new=apply_delta(cur,patch.split(b'--- a/',1)[1]);req(H(new)==POST,'patch replay')
 src=r/'.local/ixray-source/src';req(all(H((src/k).read_bytes())==v for k,v in SOURCE.items()),'actual native binding changed');req(all(H((d/k).read_bytes())==v for k,v in CONFIG.items()),'actual configured classes changed')
 native=(src/'xrServerEntities/xrServer_Objects_script.cpp').read_bytes();req(re.search(rb'\.def_readwrite\s*\("angle",\s*&BaseType::o_Angle\)',native) and b'abstract->o_Angle.set(x, y, z)' in native and not re.search(rb'\.def(?:_readwrite|_readonly)?\s*\("direction"',native),'CSE angle/setter alias contract changed');origdecomp=d/'bin_decompiled/modules/xrGame.dll/pseudocode.c';req(H(origdecomp.read_bytes())=='5925245a354098fe92a3f2d4ee57c9bfec131a22bf96c402b940a3169f0b39cb','original CSE decomp changed')
 # Original effective archive copy inside DEV, not original installation.
 f=r/'compatibility-audit/original-actor-health/read_original_archive.py';save=sys.argv;sys.argv=[str(f),str(r),str(d/'op_archives'),str(d)];en={'__name__':'archive_reader'}
 try:exec(compile(f.read_text(encoding='utf-8').split("\nwant=['spawns/all.spawn'")[0],str(f),'exec'),en)
 finally:sys.argv=save
 k='scripts/binders/bind_physic_object.script';original=None
 for name in ('gamedata.db_bdata_0','gamedata.dbz_patch'):
  loc=d/'op_archives'/name;rows,mode,indexsha=en['index'](loc)
  if k in rows:original=(name,rows[k],en['extract'](loc,rows[k]))
 req(original is not None and (original[0],original[1][3],f'{original[1][2]:08x}',H(original[2]))==('gamedata.dbz_patch',46219819,'40af4bd7',ORIG),'original effective archive changed');req(H(helper(original[2]))==HELPER and helper(original[2])==helper(cur) and helper(cur).replace(b'old_obj.direction',b'old_obj.angle')==helper(new),'exact original helper or one-line-only candidate mismatch')
 rep=raw_props(r,d);dll=d/'bin_ixray_wave15/lua51.dll';req(H(dll.read_bytes())==LUA,'sealed native Lua DLL changed');l=ctypes.CDLL(str(dll));l.luaL_newstate.restype=ctypes.c_void_p;l.luaL_openlibs.argtypes=[ctypes.c_void_p];l.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];l.luaL_loadbuffer.restype=ctypes.c_int;l.lua_pushlstring.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t];l.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];l.lua_pcall.restype=ctypes.c_int;l.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];l.lua_tolstring.restype=ctypes.c_char_p;l.lua_close.argtypes=[ctypes.c_void_p];l.lua_settop.argtypes=[ctypes.c_void_p,ctypes.c_int]
 model=br'''
 local args={...};local orig,current,updated=args[1],args[2],args[3];local poses={};for i=4,#args,3 do poses[#poses+1]={x=tonumber(args[i]),y=tonumber(args[i+1]),z=tonumber(args[i+2])}end;poses[#poses+1]={x=-0.0,y=0,z=-2.5};poses[#poses+1]={x=2.8,y=-3.0,z=1.5}
 local function eq(x,y)return x==y and (x~=0 or 1/x==1/y)end
 local function clone(t)local v={};for k,x in pairs(t)do v[k]=type(x)=='table' and clone(x) or x end;return v end
 local function run(code,contract,pose,case)
  local e={};setmetatable(e,{__index=_G});e._G=e;e.skip_level={[18]=true};local actions={};local oldpos={x=0,y=0,z=0};function oldpos:distance_to(v)return math.sqrt((v.x-self.x)^2+(v.y-self.y)^2+(v.z-self.z)^2)end;local oldCSE={id=10,position=oldpos,m_level_vertex_id=20,m_game_vertex_id=30};oldCSE[contract]=pose;local moved={x=case.dist or .2,y=0,z=0};local fixed={is_fixed=function()return case.fixed~=false end};local shell={get_elements_number=function()return case.empty and 0 or 2 end,get_element_by_order=function(_,i)if i==0 then return nil end;return fixed end};local obj={id=function()return 10 end,name=function()return 'fixed_prop_fixture' end,position=function()return moved end,section=function()return 'fixed_prop' end,get_physics_shell=function()return case.noShell and nil or shell end};if case.noShell then obj.get_physics_shell=function()return nil end end;e.object_level=function()return case.skip and 18 or 1 end
  local f={visual_name='original_visual',object_flags=165,mass=10,physic_type=3,fixed_bones='link,korpus',custom_data={getTable=function()return {ph_heavy={flag='true'}}end}};local fresh={visual_name='new_visual',object_flags=0,mass=0,physic_type=0,fixed_bones='',custom_data={setTable=function(self,t)self.data=t end}};local newCSE={id=11,set_direction=function(self,x,y,z)actions[#actions+1]='angle';self.angle={x=x,y=y,z=z} end};e.ai={object=function(_,id)assert(id==10);if case.noOld then return nil end;return oldCSE end,create=function(_,sec,pos,lv,gv)assert(sec=='fixed_prop' and pos==oldpos and lv==20 and gv==30);actions[#actions+1]='create';return newCSE end};e.m_netpk={get=function(o)actions[#actions+1]=o==oldCSE and 'old_packet' or 'new_packet';return {get=function()return o==oldCSE and f or fresh end,set=function(_,data)assert(o==newCSE and data==fresh);actions[#actions+1]='set';assert(data.visual_name=='original_visual' and data.object_flags==37 and data.mass==10 and data.physic_type==3 and data.fixed_bones=='link,korpus' and data.custom_data.data.ph_heavy.flag=='true')end}end};e.bit_and=function(a,b)assert(a==165 and b==127);return 37 end;e.bit_not=function(x)assert(x==128);return 127 end;e.table=setmetatable({deep_copy=clone},{__index=table});e.log=function()end;e.release=function(id)assert(id==10);actions[#actions+1]='release'end
  local fn=assert(loadstring(code..'\nreturn physics_position_fix'));setfenv(fn,e);local h=fn();local ok,err=pcall(h,obj);local seq=table.concat(actions,',');return ok,seq,newCSE.angle,err
 end
 local count,missing,copy,noops=0,0,0,0
 for _,pose in ipairs(poses) do
  local ok,s,v,err=run(orig,'direction',pose,{});assert(ok and s=='old_packet,create,angle,new_packet,set,release' and eq(v.x,pose.x) and eq(v.y,pose.y) and eq(v.z,pose.z),'original fixture: '..tostring(s)..':'..tostring(err));count=count+1;copy=copy+1
  ok,s,v=run(current,'angle',pose,{});assert(not ok and s=='old_packet,create' and not v);count=count+1;missing=missing+1
  ok,s,v=run(updated,'angle',pose,{});assert(ok and s=='old_packet,create,angle,new_packet,set,release' and eq(v.x,pose.x) and eq(v.y,pose.y) and eq(v.z,pose.z));count=count+1;copy=copy+1
  for _,case in ipairs({{skip=true},{noShell=true},{empty=true},{fixed=false},{noOld=true},{dist=0},{dist=.05},{dist=.1}})do for i,code in ipairs({orig,current,updated})do ok,s,v=run(code,i==1 and 'direction' or 'angle',pose,case);assert(ok and s=='' and not v);count=count+1;noops=noops+1 end end
 end
 assert(#poses==7 and count==189 and missing==7 and copy==14 and noops==168);print('PASS '..count..' exact original/current/candidate helper model cases; '..missing..' current missing property branch repro before target pose/set/release; '..copy..' exact Euler copies including 5 real poses + 2 synthetic; '..noops..' guarded no-op cases; no real object or physics mutation')
 '''
 s=l.luaL_newstate();l.luaL_openlibs(s)
 try:
  for b in (original[2],cur,new):rc=l.luaL_loadbuffer(s,b,len(b),b'@full-script');req(not rc,str(l.lua_tolstring(s,-1,None)));l.lua_settop(s,0)
  rc=l.luaL_loadbuffer(s,model,len(model),b'@fixed-prop-pose-model');req(not rc,str(l.lua_tolstring(s,-1,None)));args=[helper(original[2]),helper(cur),helper(new)]
  for sample in rep['selected_actual_mixed_poses']:args.extend(str(v).encode() for v in sample['angle'])
  for b in args:l.lua_pushlstring(s,b,len(b))
  rc=l.lua_pcall(s,len(args),0,0);req(not rc,str(l.lua_tolstring(s,-1,None)))
 finally:l.lua_close(s)
 req(p.read_bytes()==cur,'live mutation');rep.update(status='ACTUAL_FIXED_PROP_RAW_EULER_AND_STANDALONE_LUA_DLL_HELPER_MODEL_PASS',scope='Actual report93 canonical v137 raw fixed-prop metadata and exact original/candidate Lua helper with bounded stand-ins using real Lua DLL; no actual native scene alteration, no real clone or save write.',original_archive={'archive':original[0],'offset':46219819,'crc':'40af4bd7','sha':ORIG,'helper_sha':HELPER},pre=PRE,post=POST,patch=PATCH,lua=LUA,source_hashes=SOURCE,config_hashes=CONFIG,model_cases=189,missing_property_repro_cases=7,exact_angle_copy_cases=14,guarded_noop_cases=168,no_game_or_save_or_live_mutation=True)
 if a.output:
  x=a.output.resolve();req(x.parent==out and not x.exists(),'new portable evidence output only');x.write_text(json.dumps(rep,indent=2)+'\n');print('evidence_sha',H(x.read_bytes()))
 print(json.dumps(rep,indent=2))
if __name__=='__main__':main()
