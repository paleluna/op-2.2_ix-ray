#!/usr/bin/env python3
"""Exact replay of missing native progressbar export and actual archived/isolated storage caller. No source or game writes."""
from pathlib import Path
import argparse,ctypes,difflib,hashlib,json,re,sys
H=lambda b:hashlib.sha256(b).hexdigest()
OUT=Path(__file__).resolve().parent
REL='src/xrUI/Widgets/UIProgressBar_script.cpp';PRE='76de0c43384b9fdfd0709506a479943a0b7343fa5e8d78bfd8ccf212af8a4889';LUA='09fd13282c381f5b9afae3debb986474656d466006c80591e9da251f0ddcc47c';ORIGDECOMP='5925245a354098fe92a3f2d4ee57c9bfec131a22bf96c402b940a3169f0b39cb'
SOURCES={'src/xrUI/Widgets/UIProgressBar.h':'eb4b59435e8194825382b16f2767b758da4eb2d7ec6351bc638be60549d1ea81','src/xrUI/Widgets/UIProgressBar.cpp':'03900a998e2a414bd679b65183f1f50ebb2330150c732f5cf211f14888dd8a86','src/xrGame/ScriptXMLInit.cpp':'9642230b88b84d672ee1850e8d298f020c9374e43895d3d2e3581537b4344fc0'}
RECORDS={'scripts/nsafe/safe_storageviewer.script':('gamedata.db_bdata_0',56893148,'351aa330','8e05fbda91167fb96a69d7e5a83b6c1d726af4d5bb0516f7c42c26c72f0ddc4b','a0a27acbbb83c4221cc359568e0d155d47bdc7958d8a4ba13e8e49272edb4d4f'),'scripts/binders/binder_safe.script':('gamedata.dbz_patch',46183371,'c8623e78','56cda02b644f45816fb4c796145960ebb37e8218a7a7d9f2eff5d75430f3835c','56cda02b644f45816fb4c796145960ebb37e8218a7a7d9f2eff5d75430f3835c')}
ADD=b'\t\t.def("SetRange",\t\t\t\t&CUIProgressBar::SetRange)\r\n'
PATCH='op22-native-legacy-progressbar-setrange.patch';MANIFEST='NATIVE_LEGACY_PROGRESSBAR_SETRANGE.json';PROOF='OFFLINE_ACTUAL_STORAGE_PROGRESS_RANGE_EVIDENCE.json'
def req(ok,msg):
 if not ok:raise ValueError(msg)

def read_orig(r,d):
 f=r/'compatibility-audit/original-actor-health/read_original_archive.py';save=sys.argv;sys.argv=[str(f),str(r),str(d/'op_archives'),str(d)];en={'__name__':'archive_reader'}
 try:exec(compile(f.read_text(encoding='utf-8').split("\nwant=['spawns/all.spawn'")[0],str(f),'exec'),en)
 finally:sys.argv=save
 originals={}
 for n in ('gamedata.db_bdata_0','gamedata.dbz_patch'):
  loc=d/'op_archives'/n;rows,mode,indexsha=en['index'](loc)
  for k in RECORDS:
   if k in rows:originals[k]=(n,rows[k][3],f'{rows[k][2]:08x}',en['extract'](loc,rows[k]))
 req(len(originals)==2,'original archives unavailable')
 return originals

def snippets(b):
 lines=b.splitlines();ranges=[i for i,l in enumerate(lines) if b':SetRange(0,MAXCAPACITY)' in l];req(len(ranges)==1,'unique authored range');n=ranges[0]
 init=b'\n'.join(lines[n-1:n+2]);req(b'InitProgressBar("storage_inv:background_frame:frame_filling",self.storage_inv.background)' in init and b':SetProgressPos(self.binderDataSize)' in init,'range receiver/sequence')
 updates=[l.strip() for i,l in enumerate(lines) if i!=n+1 and b'frame_filling:SetProgressPos(self.binderDataSize)' in l];req(len(updates)==3,'all subsequent fill setters')
 cap=re.search(rb'(?m)^MAXCAPACITY=(\d+)\b',b);req(cap and cap[1]==b'6000','capacity changed')
 return init,updates,cap[1]

def model(luapath,original,current,origbinder,curbinder,osnip,csnip):
 req(H(luapath.read_bytes())==LUA,'sealed Lua DLL changed');l=ctypes.CDLL(str(luapath));l.luaL_newstate.restype=ctypes.c_void_p;l.luaL_openlibs.argtypes=[ctypes.c_void_p];l.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];l.luaL_loadbuffer.restype=ctypes.c_int;l.lua_pushlstring.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t];l.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];l.lua_pcall.restype=ctypes.c_int;l.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];l.lua_tolstring.restype=ctypes.c_char_p;l.lua_close.argtypes=[ctypes.c_void_p];l.lua_settop.argtypes=[ctypes.c_void_p,ctypes.c_int]
 # Stand-ins reflect only existing native range fields/position clamping. The patch itself is a real native binding, not this model.
 run=br'''
 local args={...};local cases={0,1,100,1024,5999,6000,7000,-1,50.5};local count,missing,success,updates=0,0,0,0
 local function newbar(hasRange) local bar={lo=0,hi=100,pos=0,order={}}
   if hasRange then function bar:SetRange(lo,hi) assert(type(lo)=='number' and type(hi)=='number'); self.lo,self.hi=lo,hi;self.order[#self.order+1]='range' end end
   function bar:SetProgressPos(p) self.pos=math.max(self.lo,math.min(self.hi,p));self.order[#self.order+1]='pos' end
   return bar end
 local function execute(src,v,hasRange)
   local bar=newbar(hasRange);local self={xml={},storage_inv={background={}},binderDataSize=v}
   function self.xml:InitProgressBar(path,background) assert(path=='storage_inv:background_frame:frame_filling' and background==self_owner.storage_inv.background);bar.order[#bar.order+1]='init';return bar end
   local env=setmetatable({self=self,MAXCAPACITY=6000,self_owner=self},{__index=_G}); setfenv(self.xml.InitProgressBar,env)
   local fn=assert(loadstring(src));setfenv(fn,env);local ok,err=pcall(fn);return ok,err,bar,env
 end
 for i=1,2 do local src=args[i];for _,v in ipairs(cases)do
   local ok,err,b,env=execute(src,v,false);assert(not ok and tostring(err):find('SetRange',1,true) and table.concat(b.order,',')=='init');count=count+1;missing=missing+1
   ok,err,b,env=execute(src,v,true);assert(ok,tostring(err));assert(b.lo==0 and b.hi==6000 and b.pos==math.max(0,math.min(6000,v)) and table.concat(b.order,',')=='init,range,pos');count=count+1;success=success+1
   for j=3,5 do local fn=assert(loadstring(args[j]));setfenv(fn,env);env.self.binderDataSize=cases[(j-3)%#cases+1]+1234.5;fn();assert(b.lo==0 and b.hi==6000 and b.pos==env.self.binderDataSize);count=count+1;updates=updates+1 end
 end end
 assert(count==90 and missing==18 and success==18 and updates==54);print('PASS '..count..' exact archived/isolated storage call model cases, missing export reproduces, native-contract stand-in only; no actual UI/native execution')
 '''
 s=l.luaL_newstate();l.luaL_openlibs(s)
 try:
  for b in (original,current,origbinder,curbinder):rc=l.luaL_loadbuffer(s,b,len(b),b'@full-script');req(not rc,str(l.lua_tolstring(s,-1,None)));l.lua_settop(s,0)
  rc=l.luaL_loadbuffer(s,run,len(run),b'@storage-progress-range-model');req(not rc,str(l.lua_tolstring(s,-1,None)))
  args=[osnip[0],csnip[0]]+list(csnip[1]);
  for b in args:l.lua_pushlstring(s,b,len(b))
  rc=l.lua_pcall(s,len(args),0,0);req(not rc,str(l.lua_tolstring(s,-1,None)))
 finally:l.lua_close(s)

def main():
 p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--game',type=Path,required=True);p.add_argument('--write',action='store_true');a=p.parse_args();r=a.repo.resolve(strict=True);d=a.game.resolve(strict=True);req(d.name.lower().endswith(' dev'),'DEV only');src=r/'.local/ixray-source';g=d/'_op22_wave18_candidate_scripts_a01';q=d/'_op22_wave18_candidate_configs_a01';req(g.is_dir() and q.is_dir(),'exact isolated Wave18 alias required')
 raw=(src/REL).read_bytes();req(H(raw)==PRE and b'"SetRange"' not in raw and ADD not in raw,'candidate preimage');anchor=next(l for l in raw.splitlines(keepends=True) if b'"GetRange_max"' in l);req(raw.count(anchor)==1,'unique insertion anchor');new=raw.replace(anchor,anchor+ADD,1);req(new.replace(ADD,b'',1)==raw,'exact one added line');patch=b''.join(difflib.diff_bytes(difflib.unified_diff,raw.splitlines(keepends=True),new.splitlines(keepends=True),fromfile=('a/'+REL).encode(),tofile=('b/'+REL).encode(),n=3));sys.path.insert(0,str(r/'tools'));from verify_native_patch_chain import apply_delta;req(apply_delta(raw,patch.split(b'--- a/',1)[1])==new,'shared exact patch replay');req(all(H((src/k).read_bytes())==v for k,v in SOURCES.items()),'actual native source drift');head=(src/'src/xrUI/Widgets/UIProgressBar.h').read_bytes();cpp=(src/'src/xrUI/Widgets/UIProgressBar.cpp').read_bytes();xml=(src/'src/xrGame/ScriptXMLInit.cpp').read_bytes();req(re.search(rb'SetRange\s*\(float _Min, float _Max\)\s*\{ m_MinPos = _Min;\s*m_MaxPos = _Max; UpdateProgressBar\(\);\}',head) and b'clamp(m_ProgressPos.y,m_MinPos,m_MaxPos)' in cpp and b'"InitProgressBar"' in xml,'existing native method semantics');dp=d/'bin_decompiled/modules/xrGame.dll/pseudocode.c';db=dp.read_bytes();req(H(db)==ORIGDECOMP,'original native decomp identity');req(all(x in db for x in (b'"CUIProgressBar"',b'"SetRange",&local_38',b'local_38 = FUN_180523270',b'*(undefined4 *)(param_1 + 0x94) = param_2;',b'*(undefined4 *)(param_1 + 0x98) = param_3;',b'FUN_180b281b0(param_1);',b'dVar1 = (double)lua_tonumber(param_3,3);',b'dVar2 = (double)lua_tonumber(param_3,2);',b'(lVar5 + *(int *)(param_1 + 1),(float)dVar2,(float)dVar1)')),'original float argument/setter evidence')
 originals=read_orig(r,d);actual={}
 for k,(archive,offset,crc,old_sha,cur_sha) in RECORDS.items():
  og=originals[k];cb=(g/k.removeprefix('scripts/')).read_bytes();req((og[0],og[1],og[2],H(og[3]),H(cb))==(archive,offset,crc,old_sha,cur_sha),'original/isolated script identity');actual[k]=(og[3],cb)
 ov,cv=actual['scripts/nsafe/safe_storageviewer.script'];ob,cb=actual['scripts/binders/binder_safe.script'];osnip=snippets(ov);csnip=snippets(cv);req(osnip==csnip,'authored call fragment changed');req(b'safe_StorageViewer.StorageViewer(self)' in cb and b'function SafeBinder:use_callback(obj, who)' in cb and cb.count(b'safe_StorageViewer.StorageViewer(self)')==2,'active string UI binder path');cfg=q/'misc/devices.ltx';req(H(cfg.read_bytes())=='11d962e942911a7c13a831fd9f22dea86f6a8ade766479c5e69b99f2d324c7ff' and re.search(rb'script_binding\s*=\s*binder_safe\.init',cfg.read_bytes()),'actual configured route');model(d/'bin_ixray_wave15/lua51.dll',ov,cv,ob,cb,osnip,csnip)
 manifest={'source_commit':'ebfe2458295a73b4e3e1c011576a5f621f629ce4','patch_sha256':H(patch),'files':[{'file':REL,'before_sha256':PRE,'after_sha256':H(new)}],'scope':'One native Lua CUIProgressBar::SetRange(float,float) direct registration only, existing native implementation, no behavior edits; active ordinary storage capacity UI. Existing exports unchanged.','status':'OFFLINE_EXACT_SOURCE_REPLAY_ACTUAL_LUA_DLL_CALL_MODEL_PASS_UNBUILT_NOT_RUNTIME_VERIFIED'}
 proof={'status':'OFFLINE_ACTUAL_ARCHIVED_AND_ISOLATED_STORAGE_CALL_MODEL_PASS','manifest_sha':None,'native_preimages':SOURCES,'original_decomp_sha':ORIGDECOMP,'original_float_conversion':'FUN_180582b24 lines835025-835032 lua_tonumber index2/3 cast float,float','original_registration':'lines1374914-1374930 CUIProgressBar.SetRange -> FUN_180523270 lines772679-772685 sets f32 min/max and calls update; FUN_180b281b0 line1374740 subtracts float fields','original_isolated_identity':RECORDS,'fragment_sha':H(osnip[0]),'capacity':6000,'actual_update_setters':3,'lua_dll_sha':LUA,'full_script_syntax_pass':4,'model_cases':90,'missing_export_repro_cases':18,'range_init_cases':18,'subsequent_fill_cases':54,'scope':'Archived and current ordinary storage fragment exact; real Lua DLL with explicit stand-in for existing native min/max and SetProgressPos contract. No native build or real UI test.','source_live_game_save_untouched':True}
 mb=(json.dumps(manifest,indent=2)+'\n').encode();proof['manifest_sha']=H(mb);pb=(json.dumps(proof,indent=2)+'\n').encode()
 for name,data in ((PATCH,patch),(MANIFEST,mb),(PROOF,pb)):
  path=OUT/name
  if a.write:req(not path.exists(),'candidate deliverable already exists');path.write_bytes(data)
  else:req(path.read_bytes()==data,'sealed candidate/proof replay differs: '+name)
 req((src/REL).read_bytes()==raw,'native source changed');print(json.dumps({'patch_sha':H(patch),'manifest_sha':H(mb),'proof_sha':H(pb),'before':PRE,'after':H(new)},indent=2))
if __name__=='__main__':main()