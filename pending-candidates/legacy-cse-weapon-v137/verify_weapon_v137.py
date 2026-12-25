#!/usr/bin/env python3
"""Read exact isolated canonical v137 records and run extracted native Lua DLL schema with bounded packet mock. No game/save/source edits."""
from pathlib import Path
import argparse, ast, collections, ctypes, hashlib, importlib.util, json, math, re, struct, sys
SHA=lambda b:hashlib.sha256(b).hexdigest()
SEED='5f0bb4dee73b1983a7db15bf998aa2f181200be44c989951dc44e064082f81e2'
PRE='81d29909fbecdc6cabee0b20006425def4c6f7bbe6e2e3dfb957a5d9aa016a3a'
POST='870e34947daaf1b3a1b87b29362285c2a11e85405814789a937139192f42959d'
DIFF='a12333bf74eab5f14f28ca9045ac65f888bf6dc6744255f7bd4a34a6cb498c7c'
LZO='98d9c51e17402c8b0c04b91d0879915f92fc4f15bb6f9dade1c666f8153eec8b'
LUA='09fd13282c381f5b9afae3debb986474656d466006c80591e9da251f0ddcc47c'
CLASSES={'wpn_ak74':('weapon_magazined_w_gl','WP_AK74'),'wpn_ak74u':('weapon_magazined','WP_LR300'),'wpn_bm16':('weapon_shotgun','WP_BM16'),'wpn_groza':('weapon_magazined_w_gl','WP_GROZA'),'wpn_knife':('weapon','WP_KNIFE'),'wpn_l85':('weapon_magazined_w_gl','WP_AK74'),'wpn_pm':('weapon_magazined','WP_PM'),'wpn_spas12':('weapon_shotgun','WP_SHOTG'),'wpn_toz34':('weapon_shotgun','WP_BM16')}
CONTROLS={'bread':'','ammo_9x18_fmj':'_ammo','device_torch':'_torch','device_pda':'_pda'}
CONFIG_SHA={
 'm_netpk.ltx':'f9d34780f23f022e2db937043c363b2b3bde32512e4f38efed9d623ccb14ab01',
 'defines.ltx':'acd47113155a97b566a89f15c36534c52849279fa264bf05fdf055d2f7fc8acf',
 'weapons/w_ak74.ltx':'34bcf4de0cedd8386bdd9689519f01958d217829cbe116fbf980acb501b76c20',
 'weapons/w_ak74u.ltx':'99bb9dabbf1176e2d6e283cce35f1ff5956273f8baac6bd1ba69ea60ab93d67f',
 'weapons/w_bm16.ltx':'1c16911122d62bc59e89b16c4741a244bf69ce33f8cef7efeb40270deddce0ca',
 'weapons/w_groza.ltx':'0015bcc1ab645d2683373f92c7bb00785416c97e8a76ef10d2c6feae7fff8c31',
 'weapons/w_knife.ltx':'799f059bbbfe38c3d2a5eaa0d593f0698a53d60ad2aa871d8539d83b63933b3e',
 'weapons/w_l85.ltx':'a89dc8aa89a2a5c0843593f29d8485146dcde201d95a50c4578851f0de1febdb',
 'weapons/w_pm.ltx':'4e9a3081797fd518d82620e5a23f9c46120cc39a097d4db5ce0c65a865e94fb8',
 'weapons/w_spas12.ltx':'a8504d2c57af3349462beff0266a39ef8f8a25092395bb5d2419b290927be617',
 'weapons/w_toz34.ltx':'9c3d8544dad689ab38fda55514d928d141e780039317bc8706cc58a7269625cc',
}
NATIVE_SHA={'xrServer_Objects_ALife_Items.cpp':'738b7e6a86ac3f0cf836ef85d968f342d12b5e9e21ee107c840ce713025f3bb3','xrServer_Objects.h':'f5675fa0ceefcf3c2eb4c6a2a28429f08c2459534fb7f23c6e55b1a8a9961d67','object_factory_register.cpp':'5630ba469366591a29b984088a672bd26280aa4058dbd73086a9ac0270668bcc'}
FMT_ST='<HHHBBBBBfBBH';FMT_UP='<BBHHBBBBBfBBH';assert struct.calcsize(FMT_ST)==struct.calcsize(FMT_UP)==19

def require(ok,msg):
 if not ok: raise ValueError(msg)

def load(name,p):
 s=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

def span(b,a,z):
 i=b.index(a);return b[i:b.index(z,i+len(a))]

def funcs(b):
 b=b.replace(b'\r\n',b'\n')
 return (span(b,b'local script_version =',b'-- HELPERs functions')+span(b,b'_r_u8 =',b'_r_l8szbv')+span(b,b'function net_base:__init',b'-- Get -----------')+span(b,b'class "net_cse_alife_item" (net_base)',b'class "net_dummy"'))

def native_packet(m,row,variant):
 q=m.base_visual(row['state']);q.take('f');n=q.take('I');require(n<=1024,'upgrade vector');[q.z() for _ in range(n)];flag,weight,rad=q.take('Bff');require(flag in (0,1) and math.isfinite(rad) and math.isfinite(weight),'invalid v137 base');stbase=q.p;stail=q.rest()
 u=m.Packet(row['update']);require(u.take('H')==0,'bad UPDATE');wgl=variant=='weapon_magazined_w_gl';mode=u.take('B') if wgl else None;require(mode is None or mode in (0,1),'invalid WGL prefix');upstart=u.p;mask=u.take('B')
 if mask:
  u.skip(3*12+16+(0 if mask&64 else 12)+(0 if mask&128 else 12));require(u.take('B')==1,'native not frozen marker')
 upbase=u.p-upstart;utail=u.rest()
 return stbase,upbase,mode,mask,stail,utail

def specimens(m,r,d,seed,lzo):
 h,env,rows=m.records(r,seed,lzo,137);require(h==SEED and env['objects']==32844,'seed identity mismatch');out=[];counts=collections.Counter();details=[];ctrl={}
 for i,row in rows.items():
  sec=row['section']
  if sec not in CLASSES and (sec not in CONTROLS or sec in ctrl):continue
  kind,cfg=CLASSES.get(sec,('',None));stbase,upbase,mode,mask,stail,utail=native_packet(m,row,kind)
  if cfg is None:
   # Unaffected actual item class controls (exact native known suffix only).
   variant='net_cse_alife_item'+CONTROLS[sec];types={'bread':(0,0),'ammo_9x18_fmj':(2,2),'device_torch':(0,1),'device_pda':(None,0)};stn,upn=types[sec];require(stn is None or len(stail)==stn,'unaffected STATE boundary');require(len(utail)==upn,'unaffected UPDATE boundary')
   if sec=='device_pda':z=m.Packet(stail);z.take('H');z.z();z.z();require(not z.rest(),'PDA native suffix')
   ctrl[sec]={'id':i,'state_sha':row['state_sha'],'variant':variant,'state_suffix_bytes':len(stail),'update_suffix_bytes':len(utail)};out.append((variant,row,stbase,upbase,None,None));continue
  variant='net_cse_alife_item_'+kind;st=struct.unpack_from(FMT_ST,stail);up=struct.unpack_from(FMT_UP,utail)
  require(st[6]==0 and all(math.isfinite(x) for x in (st[8],up[9])) and st[4]==up[4],'native base consistency')
  require(len(stail)==19+(mode is not None),'STATE variant EOF');require(mode is None or stail[-1]==mode,'WGL STATE/UPDATE mode mismatch')
  if kind=='weapon':require(len(utail)==19,'base UPDATE EOF')
  elif kind=='weapon_shotgun':require(len(utail)>=21 and len(utail)==21+utail[20],'shotgun variable suffix EOF')
  else:require(len(utail)==20,'magazined UPDATE EOF')
  old=stail[5];counts[(sec,st[4]!=old)]+=1;out.append((variant,row,stbase,upbase,st[4],up[4]))
  if st[4]!=old or (sec=='wpn_pm' and i==39450):
   details.append({'id':i,'parent':row['parent'],'section':sec,'config_class':cfg,'state_sha':row['state_sha'],'state_suffix_offset':stbase,'state_suffix_hex':stail.hex(),'update_item_suffix_hex':utail.hex(),'wgl_mode':mode,'native_addon_offset7':st[4],'obsolete_addon_offset5':old,'native_state_offset6':st[3],'obsolete_state_offset4':stail[4]})
 require(sum(counts.values())==414 and sum(n for (_,bad),n in counts.items() if bad)==42,'unexpected actual corpus');require(set(ctrl)==set(CONTROLS),'missing unaffected control')
 return out,{ 'seed_sha':h,'objects':env['objects'],'affected_specimens':sum(counts.values()),'native_wrong_addon_reads':sum(n for (_,bad),n in counts.items() if bad),'by_section':{sec:{'count':sum(n for (s,_),n in counts.items() if s==sec),'wrong_addon_reads':counts[sec,True],'config_class':cfg,'variant':kind}for sec,(kind,cfg)in CLASSES.items()},'selected_native_evidence':details,'unaffected_controls':ctrl}

def mock_code(r):
 prev=ast.parse((r/'pending-candidates/cse/test_skeleton_mask.py').read_text(encoding='utf-8'));h=next(ast.literal_eval(x.value) for x in prev.body if isinstance(x,ast.Assign) and [t.id for t in x.targets if isinstance(t,ast.Name)]==['lua']);m=h.split(b'local old,new,low,high,flagless,n0,n1,n64,n65,n128=...',1)[0];require(b'local function packet(data)' in m,'prior actual Lua packet harness missing');m=m.replace(b'local sign=v<0 and 2^31 or 0;',b'local sign=(v<0 or (v==0 and 1/v<0)) and 2^31 or 0;');m=m.replace(b' function p:r_eof()return self.pos>#self.data end',b' function p:r_eof()return self.pos>#self.data end\n function p:readRaw(n)return get(n)end\n function p:writeRaw(s)self.data=self.data..s end')
 return m+br'''
 local ST,UP=0,0
 function script_server_object_version() return 7 end
 function super(obj,mode,can,name)local _,s=debug.getlocal(2,1);net_base.__init(s,obj,mode,can,name) end
 function net_cse_alife_inventory_item(obj,mode)
  return {_read=function(self,t,s,u) if mode==0 then t.base=s:readRaw(ST)else if s then t.base=s:readRaw(ST)end;if u then t.upbase=u:readRaw(UP)end end end,
   _write=function(self,t,s,u)if mode==0 then s:writeRaw(t.base)else if s then s:writeRaw(t.base)end;if u then u:writeRaw(t.upbase)end end end}
 end
 local function schema(src)local f=assert(loadstring('local bits_mode={[0]=0,[1]=1,[2]=2,[3]=3};local log=function()end;\n'..src));local env=setmetatable({class=class},{__index=_G,__newindex=_G});setfenv(f,env);f()end
 local function rd(name,mode,s,u,sn,un)
  ST,UP=sn,un;local c=_G[name](nil,mode);local st=s and packet(s);local up=u and packet(u);local t={upd={}};c:_read(t,st,up);return c,t,st,up
 end
 local function wr(c,t,s,u)local st=s and packet();local up=u and packet();c:_write(t,st,up);return st and st.data,up and up.data end
 local function round(name,mode,s,u,sn,un)
  local c,t,st,up=rd(name,mode,s,u,sn,un);assert(not st or st:r_eof(),'STATE tail remaining '..name);assert(not up or up:r_eof(),'UPDATE tail remaining '..name);local a,b=wr(c,t,s,u);assert(a==s and b==u,'byte roundtrip '..name..' mode '..mode);return c,t
 end
 local args={...};local old,new=args[1],args[2];local total,wrong,controls=0,0,0
 for i=3,#args,7 do
  local name,s,u,sn,un,expected,expected_up=unpack(args,i,i+6);sn=tonumber(sn);un=tonumber(un);expected=tonumber(expected);expected_up=tonumber(expected_up)
  schema(old);if expected~=nil then local c,t=rd(name,1,s,nil,sn,un);if t.addon_flags~=expected then wrong=wrong+1 end else round(name,3,s,u,sn,un)end
  schema(new);local c,t=round(name,3,s,u,sn,un);round(name,1,s,nil,sn,un);round(name,2,nil,u,sn,un)
  if expected~=nil then assert(t.addon_flags==expected and t.upd.addon_flags==expected_up,'native semantic addon');total=total+1 else controls=controls+1 end
 end
 assert(total==414 and wrong==42 and controls==4)
 -- Synthetic nonzero independent fields and every variant beyond encountered values.
 local function bytes(vals)return string.char(unpack(vals))end
 local shared=bytes({0x11,0,0x32,0,0x45,0,7,5,4,0,1,0,0,0x80,0x3f,3,2,1,0})
 local update=bytes({193,6,0x32,0,0x45,0,5,4,7,1,1,0,0,0x80,0x3f,3,2,1,0})
 local base='\170\187';local phys='\221';local n=0
 for _,spec in ipairs({{'weapon','', ''},{'weapon_magazined','', '\003'},{'weapon_magazined_w_gl','\001','\003'},{'weapon_shotgun','','\003\003\000\001\002'},{'weapon_auto_shotgun','','\003\003\000\001\002'}})do
  local name='net_cse_alife_item_'..spec[1];local wgl=spec[1]=='weapon_magazined_w_gl';local s=base..shared..spec[2];local u=(wgl and '\001' or '')..phys..update..spec[3];local c,t=round(name,3,s,u,#base,#phys);round(name,1,s,nil,#base,#phys);round(name,2,nil,u,#base,#phys);n=n+3
  assert(t.grenades_elapsed==0x45 and t.upd.grenades_elapsed==0x45 and t.rt_zoom_factor==1 and t.upd.rt_zoom_factor==1)
  if wgl then assert(t.grenade_mode==1 and t.upd.grenade_mode==1)end
  if spec[1]:find('shotgun',1,true)then assert(#t.upd.ammo_ids==3)end
  -- A STATE-only table edit must be independent of UPDATE; no global mirroring.
  t.addon_flags=2;local x,y=wr(c,t,s,u);assert(x==s:sub(1,#base+7)..'\002'..s:sub(#base+9) and y==u,'STATE edit offset or unexpected UPDATE mutation');n=n+1
  t.upd.addon_flags=2;x,y=wr(c,t,s,u);local pre=#phys+(wgl and 1 or 0);assert(y==u:sub(1,pre+6)..'\002'..u:sub(pre+8),'UPDATE edit offset');n=n+1
  -- Original client_data mode0 remains exactly equivalent. Compare old/new on real extracted fields.
  local client=base..bytes({21,5,4,1,0,0,0x80,0x3f,5})..(spec[1]~='weapon' and '\003\001\002' or '')..(wgl and '\001\000\002' or '')
  schema(old);round(name,0,client,nil,#base,0);schema(new);round(name,0,client,nil,#base,0);n=n+1
 end
 print('PASS 414 actual v137 affected STATE+UPDATE and independent modes, 42 old wrong addon reads, 4 unaffected actual item controls, '..n..' synthetic mode/field/byte-change checks; no native callback or combat invoked.')
 '''

def runlua(r,dll,raw,new,samples):
 l=ctypes.CDLL(str(dll));l.luaL_newstate.restype=ctypes.c_void_p;l.luaL_openlibs.argtypes=[ctypes.c_void_p];l.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];l.luaL_loadbuffer.restype=ctypes.c_int;l.lua_pushlstring.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t];l.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];l.lua_pcall.restype=ctypes.c_int;l.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];l.lua_tolstring.restype=ctypes.c_char_p;l.lua_close.argtypes=[ctypes.c_void_p];l.lua_settop.argtypes=[ctypes.c_void_p,ctypes.c_int];l.lua_checkstack.argtypes=[ctypes.c_void_p,ctypes.c_int];l.lua_checkstack.restype=ctypes.c_int
 args=[funcs(raw),funcs(new)];
 for name,row,sn,un,a,b in samples:args.extend([name.encode(),row['state'],row['update'][2:],str(sn).encode(),str(un).encode(),str(a).encode(),str(b).encode()])
 s=l.luaL_newstate();require(bool(s),'Lua allocation');l.luaL_openlibs(s)
 try:
  for b in (raw,new):rc=l.luaL_loadbuffer(s,b,len(b),b'@full-schema');require(rc==0,str(l.lua_tolstring(s,-1,None)));l.lua_settop(s,0)
  b=mock_code(r);rc=l.luaL_loadbuffer(s,b,len(b),b'@native-saved-item-fixture');require(rc==0,str(l.lua_tolstring(s,-1,None)));require(l.lua_checkstack(s,len(args)+10)>0,'Lua stack capacity')
  for b in args:l.lua_pushlstring(s,b,len(b))
  rc=l.lua_pcall(s,len(args),0,0);require(rc==0,str(l.lua_tolstring(s,-1,None)))
 finally:l.lua_close(s)

def main():
 p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--game-root',type=Path,required=True);p.add_argument('--output',type=Path);a=p.parse_args();r=a.repo.resolve(strict=True);d=a.game_root.resolve(strict=True);require(d.name.lower().endswith(' dev'),'DEV only');out=Path(__file__).resolve().parent;schema=d/'gamedata/scripts/m_netpk.script';raw=schema.read_bytes();diff=(out/'op22-gamedata-legacy-cse-weapon-v137.patch').read_bytes();require(SHA(raw)==PRE and SHA(diff)==DIFF,'exact live v137 paired preimage');sys.path.insert(0,str(r/'tools'));from verify_native_patch_chain import apply_delta;new=apply_delta(raw,diff.split(b'--- a/',1)[1]);require(SHA(new)==POST,'candidate replay');src=r/'.local/ixray-source/src/xrServerEntities';require(re.search(rb'#define SPAWN_VERSION\s+u16\(137\)',(src/'xrServer_Objects.h').read_bytes()),'native v137 only');require(all(SHA((src/k).read_bytes())==v for k,v in NATIVE_SHA.items()),'native writer/class source changed');require(all(SHA((d/'gamedata/configs'/k).read_bytes())==v for k,v in CONFIG_SHA.items()),'actual authored class config changed');require(SHA((d/'gamedata/scripts/cse/se_item.script').read_bytes())=='d8dcb8f76c71861aa34f411466dffc60db183205cac730ce46ad0007e4ddfb6d','scripted subclass definitions changed');lzo=d/'bin_ixray_wave15/lzo2.dll';dll=d/'bin_ixray_wave15/lua51.dll';require(SHA(lzo.read_bytes())==LZO and SHA(dll.read_bytes())==LUA,'sealed native DLL identities');seed=r/'.local/agent-staging/actor-events/wave14-heal15/healthy_firstquest.scop';m=load('raw_v137',r/'pending-candidates/wave13-v137-runtime/retry-a02/v137_runtime_fixture.py');samples,rep=specimens(m,r,d,seed,lzo);runlua(r,dll,raw,new,samples);require(SHA(seed.read_bytes())==SEED and schema.read_bytes()==raw,'seed/live mutation')
 rep.update(status='ACTUAL_V137_SAVED_ITEM_SLICES_STANDALONE_LUA_DLL_REGRESSION_PASS',scope='Actual immutable report93 v137 save specimen slices; actual original/candidate extracted Lua schema in genuine Lua DLL with bounded in-memory packet stand-ins and exact passed-through previously audited item base bytes; not actual native game calls or combat. Separate mode0 synthetic parity. No raw saves copied.',native_wire_version=137,pre=PRE,post=POST,patch=DIFF,lzo_sha=LZO,lua_sha=LUA,config_hashes=CONFIG_SHA,native_hashes=NATIVE_SHA,no_game_or_save_or_live_mutation=True)
 if a.output:
  q=a.output.resolve();require(q.parent==out and not q.exists(),'new portable evidence only');q.write_text(json.dumps(rep,indent=2)+'\n');print('evidence_sha',SHA(q.read_bytes()))
 print(json.dumps({k:v for k,v in rep.items() if k!='selected_native_evidence'},indent=2))
if __name__=='__main__':main()
