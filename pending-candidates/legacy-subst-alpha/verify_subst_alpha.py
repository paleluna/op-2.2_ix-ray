#!/usr/bin/env python3
"""One direct original u32 alpha helper export: exact source replay, original PE and actual Lua DLL model. No live edits."""
from pathlib import Path
import argparse,ctypes,difflib,hashlib,json,re,struct,sys
H=lambda b:hashlib.sha256(b).hexdigest();OUT=Path(__file__).resolve().parent
REL='src/xrUI/Widgets/UIWindow_script.cpp';PRE='4f8c11b85938af50b2e698519f55890bf630a2eea9b7afd4bee16a7af7c3a326';CORE='d32f63ef4408d783844a4403614e89291ef40dbff5f55746397fa727a865458e';LUA='09fd13282c381f5b9afae3debb986474656d466006c80591e9da251f0ddcc47c';ORIGINAL_PE='9ae0ad19a48aeab09e9f78b96dafe72cbbe4543bda2f2221c3f7a30dbfc5fe4d';DECOMP='5925245a354098fe92a3f2d4ee57c9bfec131a22bf96c402b940a3169f0b39cb';RETRY='2ccb63082d2b8739e12091776f5604b2cba7eca0504b6616665af60f330ac84e'
RAW=bytes.fromhex('89542410894c240833c025ff00000033c981e1ff000000c1e10833d281e2ff000000c1e21041b8ff0000004181e0ff00000041c1e018440bc2418bd00bd18bca0bc88bc1f7d08b4c240823c88bc133c981e1ff00000033d281e2ff000000c1e2084533c04181e0ff00000041c1e010448b4c24104181e1ff00000041c1e118450bc8458bc1440bc2418bd00bd18bca0bc1c3')
RECORDS={'scripts/affects/booster.script':('gamedata.dbz_patch',45446195,'d6e11646','65ace76beaa8a894677c099de9685c635db3540648258917b512d781d5bcb52a','8581f459bc776807ef4bfefe22faabac6f2ae130dc38f210e1dc4b68c791204f','00e544d2e5715177a603a8c882182fadd51e75c139ad1e0bd6d442aafad4c53d'),'scripts/affects/sickness.script':('gamedata.db_bdata_0',52009254,'0aafc668','a85493096d907add6b62efd1057bd39112b23538d2fbb32b0e5360fac6744d67','8a71f1e242d2284778527bea5c25bfd98070ad8f52b201514f844c3154964142','1358e10b4bfc20caea7bf1f450f3be095682ae4a88200b6c3f19c36fcb90056a')}
ADD=b'\t\tdef("subst_alpha", &subst_alpha),\r\n';PATCH='op22-native-legacy-subst-alpha.patch';MANIFEST='NATIVE_LEGACY_SUBST_ALPHA.json';PROOF='OFFLINE_ACTUAL_UNSIGNED_ALPHA_EVIDENCE.json'
def req(ok,msg):
 if not ok:raise ValueError(msg)

def raw_original(d):
 b=(d/'bin/xrGame.dll').read_bytes();req(H(b)==ORIGINAL_PE,'legacy DEV binary identity');p=struct.unpack_from('<I',b,60)[0];sig,arch,n,stamp,psym,nsym,opt,flags=struct.unpack_from('<4sHHIIIHH',b,p);base=struct.unpack_from('<Q',b,p+24+24)[0];req(sig==b'PE\x00\x00' and base==0x180000000,'PE mapping');target=0x18008fe70-base
 for i in range(n):
  off=p+24+opt+40*i;name,sz,va,rawsize,raw=struct.unpack_from('<8s4I',b,off)
  if va<=target<va+sz:
   loc=raw+target-va;req(loc==0x8f270 and name.startswith(b'.text') and b[loc:loc+len(RAW)]==RAW and len(RAW)==146,'original actual code bytes');return
 raise ValueError('original function RVA missing')

def read_orig(r,d):
 f=r/'compatibility-audit/original-actor-health/read_original_archive.py';save=sys.argv;sys.argv=[str(f),str(r),str(d/'op_archives'),str(d)];en={'__name__':'archive_reader'}
 try:exec(compile(f.read_text(encoding='utf-8').split("\nwant=['spawns/all.spawn'")[0],str(f),'exec'),en)
 finally:sys.argv=save
 originals={}
 for n in ('gamedata.db_bdata_0','gamedata.dbz_patch'):
  loc=d/'op_archives'/n;rows,mode,indexsha=en['index'](loc)
  for k in RECORDS:
   if k in rows:originals[k]=(n,rows[k][3],f'{rows[k][2]:08x}',en['extract'](loc,rows[k]))
 req(len(originals)==2,'original archives unavailable');return originals

def helper(k,b):
 patt=rb'(?ms)^function '+(rb'cbooster:anim_start\(\)' if 'booster' in k else rb'update_cure_anim\(\)')+rb'\r?\n.*?^end\s*\r?$';m=re.search(patt,b);req(bool(m),'exact helper missing');return m[0]

def model(luapath,actual):
 req(H(luapath.read_bytes())==LUA,'sealed Lua DLL changed');l=ctypes.CDLL(str(luapath));l.luaL_newstate.restype=ctypes.c_void_p;l.luaL_openlibs.argtypes=[ctypes.c_void_p];l.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];l.luaL_loadbuffer.restype=ctypes.c_int;l.lua_pushlstring.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t];l.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];l.lua_pcall.restype=ctypes.c_int;l.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];l.lua_tolstring.restype=ctypes.c_char_p;l.lua_close.argtypes=[ctypes.c_void_p];l.lua_settop.argtypes=[ctypes.c_void_p,ctypes.c_int]
 # Pure Lua stand-in reconstructs channels as original PE body did. No foreign callback or native game invocation.
 run=br'''
 local function contract_native(c,a)local r=math.floor(c/65536)%256;local g=math.floor(c/256)%256;local b=math.floor(c)%256;return (math.floor(a)%256)*16777216+r*65536+g*256+b end
 local args={...};local colors={0,65280,16711680,305419896,2147483647,2147483648,2158088899,4278255360,4294967295};local alphas={0,.5,1,1.9,127.5,128,254.999,255,255.999,256,511,65535};local direct,missing,normal,terminal,cure,skip=0,0,0,0,0,0
 local function expected(c,a)return (c%16777216)+(math.floor(a)%256)*16777216 end
 local function ui(c)local result={current=c,values={}};function result:GetColor()return self.current end;function result:SetColor(v)assert(type(v)=='number' and v>=0 and v<=4294967295);self.current=v;self.values[#self.values+1]=v end;return result end
 for _,c in ipairs(colors)do for _,a in ipairs(alphas)do local v=contract_native(c,a);assert(v==expected(c,a));if math.floor(a)%256>=128 then assert(v>=2147483648)end;direct=direct+1 end end
 for _,src in ipairs(args)do local booster=src:find('cbooster:anim_start',1,true)~=nil
  local e={cbooster={}};setmetatable(e,{__index=_G});local fn=assert(loadstring(src));setfenv(fn,e);fn();local target=booster and e.cbooster.anim_start or e.update_cure_anim
  local function obj(c,a,steps)local o={ui=ui(c),alpha_step=a,step_speed=3,step_diff=1,step_count=steps};return o end
  if booster then local o=obj(4294967295,128,0);assert(not pcall(target,o) and #o.ui.values==0) else e.ui_mw=ui(4294967295);e.sickness={cure={started=true,alpha_step=128,alpha_speed=2,alpha_direction=1}};assert(not pcall(target) and #e.ui_mw.values==0)end;missing=missing+1;e.subst_alpha=contract_native
  for _,c in ipairs(colors)do for j=1,8 do local a=alphas[j]
   if booster then local o=obj(c,a,0);assert(target(o)==false and #o.ui.values==1 and o.ui.values[1]==expected(c,a));normal=normal+1;o=obj(c,a,11);assert(target(o)==true and #o.ui.values==2 and o.ui.values[1]==expected(c,a) and o.ui.values[2]==expected(c,255) and o.step_count==0);terminal=terminal+1
   else e.ui_mw=ui(c);e.sickness={cure={started=true,alpha_step=a,alpha_speed=2,alpha_direction=1}};target();assert(#e.ui_mw.values==1 and e.ui_mw.values[1]==expected(c,a));cure=cure+1 end
  end end
  if not booster then e.ui_mw=nil;target();skip=skip+1;e.ui_mw=ui(1);e.sickness.cure=nil;target();assert(#e.ui_mw.values==0);skip=skip+1;e.sickness.cure={started=false};target();assert(#e.ui_mw.values==0);skip=skip+1 end
 end
 assert(direct==108 and missing==4 and normal==144 and terminal==144 and cure==144 and skip==6);print('PASS '..(direct+missing+normal+terminal+cure+skip)..' unsigned packed color boundary + original/current actual UI helper model cases; no native UI or DLL execution of original PE')
 '''
 s=l.luaL_newstate();l.luaL_openlibs(s)
 try:
  args=[]
  for k,(o,c) in actual.items():
   for b in (o,c):rc=l.luaL_loadbuffer(s,b,len(b),b'@full-script');req(not rc,str(l.lua_tolstring(s,-1,None)));l.lua_settop(s,0);args.append(helper(k,b))
  rc=l.luaL_loadbuffer(s,run,len(run),b'@unsigned-alpha-model');req(not rc,str(l.lua_tolstring(s,-1,None)))
  for b in args:l.lua_pushlstring(s,b,len(b))
  rc=l.lua_pcall(s,len(args),0,0);req(not rc,str(l.lua_tolstring(s,-1,None)))
 finally:l.lua_close(s)

def main():
 p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--game',type=Path,required=True);p.add_argument('--write',action='store_true');a=p.parse_args();r=a.repo.resolve(strict=True);d=a.game.resolve(strict=True);req(d.name.lower().endswith(' dev'),'DEV only');src=r/'.local/ixray-source';g=d/'_op22_wave18_candidate_scripts_a01';q=d/'_op22_wave18_candidate_configs_a01';req(g.is_dir() and q.is_dir(),'exact isolated Wave18 alias required')
 raw=(src/REL).read_bytes();req(H(raw)==PRE and b'"subst_alpha"' not in raw and ADD not in raw,'candidate preimage');anchor=next(l for l in raw.splitlines(keepends=True) if b'def("SetARGB", &SetARGB)' in l);req(raw.count(anchor)==1,'unique global insertion anchor');new=raw.replace(anchor,anchor+ADD,1);req(new.replace(ADD,b'',1)==raw,'exact one added line');patch=b''.join(difflib.diff_bytes(difflib.unified_diff,raw.splitlines(keepends=True),new.splitlines(keepends=True),fromfile=('a/'+REL).encode(),tofile=('b/'+REL).encode(),n=3));sys.path.insert(0,str(r/'tools'));from verify_native_patch_chain import apply_delta;req(apply_delta(raw,patch.split(b'--- a/',1)[1])==new,'shared exact patch replay');head=(src/'src/xrCore/_color.h').read_bytes();req(H(head)==CORE and b'constexpr u32 subst_alpha(u32 rgba, u32 a)' in head and b'return rgba & ~color_rgba(0, 0, 0, 0xff) | color_rgba(0, 0, 0, a);' in head and b'((a & 0xff) << 24)' in head and b'int SetARGB(u32 rgba, u32 a)' in raw,'actual native unsigned method/signed alternate')
 rep=(d/'bin_decompiled/retry/xrGame.dll/180b21d00/pseudocode.c').read_bytes();db=(d/'bin_decompiled/modules/xrGame.dll/pseudocode.c').read_bytes();req(H(rep)==RETRY and b'"subst_alpha",&LAB_18008fe70' in rep and H(db)==DECOMP and b'function_commiter<unsigned_int_(__cdecl*)(unsigned_int,unsigned_int),luabind::detail::null_type>' in db,'original global registration & unsigned signature');raw_original(d)
 originals=read_orig(r,d);actual={}
 for k,(archive,offset,crc,old_sha,cur_sha,helper_sha) in RECORDS.items():
  og=originals[k];cb=(g/k.removeprefix('scripts/')).read_bytes();req((og[0],og[1],og[2],H(og[3]),H(cb))==(archive,offset,crc,old_sha,cur_sha),'original/isolated script identity');req(helper(k,og[3])==helper(k,cb) and H(helper(k,cb))==helper_sha,'exact authored helper changed');actual[k]=(og[3],cb)
 actor=(g/'binders/bind_actor.script').read_bytes();use=(g/'callbacks/callback_use.script').read_bytes();cfg=(q/'misc/items.ltx').read_bytes();req(H(actor)=='35899bb363462622fca8607acc449306bedd4a14bbddcf7d35483cbf29310c49' and b'sickness.update_cure_anim()' in actor and b'booster.apply_boosters(delta)' in actor and H(use)=='385683c22e81cf5acc6c20d4493e85997e2516385d879d10837a7eab0909332f' and b'booster.add_booster("drug_booster","ui_hud_icon_hercules")' in use and b'sickness.clear_sickness()' in use and H(cfg)=='4151dace6568a89e93018e1be7141aa1d2278d67afae72617882829e0f4b32c4' and b'[drug_booster]' in cfg,'active isolated original caller routes');model(d/'bin_ixray_wave15/lua51.dll',actual)
 manifest={'source_commit':'ebfe2458295a73b4e3e1c011576a5f621f629ce4','patch_sha256':H(patch),'files':[{'file':REL,'before_sha256':PRE,'after_sha256':H(new)}],'scope':'One direct original global subst_alpha(u32,u32)->u32 registration of existing constexpr native color helper. Preserve existing signed SetARGB and all others. No color/render/gameplay implementation changes.','status':'OFFLINE_EXACT_SOURCE_REPLAY_ACTUAL_LUA_DLL_UNSIGNED_COLOR_CALL_MODEL_PASS_UNBUILT_NOT_RUNTIME_VERIFIED'}
 proof={'status':'OFFLINE_ORIGINAL_ACTUAL_PE_AND_ARCHIVED_ISOLATED_COLOR_HELPERS_MODEL_PASS','manifest_sha':None,'native_color_header':CORE,'original_decomp_sha':DECOMP,'original_retry_sha':RETRY,'original_pe_sha':ORIGINAL_PE,'original_pe_va':'0x18008fe70','original_file_offset':'0x8f270','original_body_length':146,'original_body_sha':H(RAW),'original_signature':'retry line2796 registration -> FUN18054c320 lines797380-385 function_commiter<unsigned_int (*)(unsigned_int,unsigned_int)>','original_decoded_operation':'build 0xff000000 via channels; NOT AND input RGB; build (alpha & 0xff)<<24, OR and return unsigned 32-bit','original_isolated_identity':RECORDS,'lua_dll_sha':LUA,'full_script_syntax_pass':4,'model_cases':550,'direct_colors_alpha_boundary':108,'missing_export_repro_cases':4,'normal_booster_cases':144,'booster_terminal_cases':144,'cure_cases':144,'guarded_noop_cases':6,'scope':'Actual original PE bytes read only, exact current/archive helper and real Lua DLL with explicit original/current channel-operation Lua stand-in. No original PE function or native actual UI runtime execution.','source_live_game_save_untouched':True}
 mb=(json.dumps(manifest,indent=2)+'\n').encode();proof['manifest_sha']=H(mb);pb=(json.dumps(proof,indent=2)+'\n').encode()
 for name,data in ((PATCH,patch),(MANIFEST,mb),(PROOF,pb)):
  path=OUT/name
  if a.write:req(not path.exists(),'candidate deliverable already exists');path.write_bytes(data)
  else:req(path.read_bytes()==data,'sealed candidate/proof replay differs: '+name)
 req((src/REL).read_bytes()==raw,'native source changed');print(json.dumps({'patch_sha':H(patch),'manifest_sha':H(mb),'proof_sha':H(pb),'before':PRE,'after':H(new)},indent=2))
if __name__=='__main__':main()