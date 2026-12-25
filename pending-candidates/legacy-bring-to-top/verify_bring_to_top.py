#!/usr/bin/env python3
"""Exact original direct-sibling reorder portable native patch and archived/isolated actual Lua caller model. No live edits."""
from pathlib import Path
import argparse,ctypes,difflib,hashlib,itertools,json,re,sys
H=lambda b:hashlib.sha256(b).hexdigest();OUT=Path(__file__).resolve().parent
PREF='src/xrUI/Widgets/';PRE={PREF+'UIWindow.h':'712ab4052773ea4f8451010a72b849793f8ab0162764e13056fc076f50c5bb5a',PREF+'UIWindow.cpp':'de38b9efcea5661a2489ee7508be9a8e48093d5fb069aae3a04772acb5dd33b6',PREF+'UIWindow_script.cpp':'8610e36c5244833138391095f6e95b7ebeff7c2a521ca9d14d786a82eedc1a23'}
ALPHA_PATCH='7390e7648be1b192df3fa6b78957a11562926d42f9bb637e955f9218d90df346';ALPHA_MANIFEST='9e43c329471123d5220978dfb898c4faaed7de07e27ddea0836eb8400a81782d';ALPHA_LIVE='4f8c11b85938af50b2e698519f55890bf630a2eea9b7afd4bee16a7af7c3a326';LUA='09fd13282c381f5b9afae3debb986474656d466006c80591e9da251f0ddcc47c';ORIG='8b5cf8028fd93e4c2a6f79c94a5bdbbe2e55b5524c14f06a9b8e4076828767f0';CUR='d7b51fc75e2f05051853c7f4ce9c79cda07ef023de3dd5659e20c109c59d7905';FRAGMENT='cb2e7df3362b7746a64c39d261238263f8640f31b67a5a9942a40171995a2523';DECOMP='5925245a354098fe92a3f2d4ee57c9bfec131a22bf96c402b940a3169f0b39cb';RETRY='2ccb63082d2b8739e12091776f5604b2cba7eca0504b6616665af60f330ac84e'
PATCH='op22-native-legacy-bring-to-top.patch';MANIFEST='NATIVE_LEGACY_BRING_TO_TOP.json';PROOF='OFFLINE_ACTUAL_STORAGE_SIBLING_REORDER_EVIDENCE.json'
def req(ok,msg):
 if not ok:raise ValueError(msg)

def add(raw,anchor,ins):
 req(raw.count(anchor)==1,'unique source anchor');result=raw.replace(anchor,anchor+ins,1);req(result.replace(ins,b'',1)==raw,'exact addition only');return result

def make_patch(r):
 src=r/'.local/ixray-source';sys.path.insert(0,str(r/'tools'));from verify_native_patch_chain import apply_delta
 patches=[];records=[];live={};base={}
 for k,v in PRE.items():
  raw=(src/k).read_bytes();live[k]=raw
  if k.endswith('_script.cpp'):
   ap=r/'pending-candidates/legacy-subst-alpha';apatch=(ap/'op22-native-legacy-subst-alpha.patch').read_bytes();req(H(apatch)==ALPHA_PATCH and H((ap/'NATIVE_LEGACY_SUBST_ALPHA.json').read_bytes())==ALPHA_MANIFEST,'exact alpha predecessor');
   if H(raw)==ALPHA_LIVE:raw=apply_delta(raw,apatch.split(b'--- a/',1)[1])
  req(H(raw)==v,'exact preimage '+k);base[k]=raw
  if k.endswith('UIWindow.h'):
   anchor=next(l for l in raw.splitlines(keepends=True) if b'virtual bool' in l and b'IsChild' in l);new=add(raw,anchor,b'\tbool\t\t\t\t\tBringToTop(CUIWindow* pChild);\r\n')
  elif k.endswith('UIWindow.cpp'):
   rawinc=add(raw,b'#include "UIWindow.h"\r\n',b'#include <algorithm>\r\n')
   anchor=b'void CUIWindow::DetachChild(CUIWindow* pChild)\r\n';ins=br'''bool CUIWindow::BringToTop(CUIWindow* pChild)
{
	if (!pChild)
		return false;

	xrCriticalSectionGuard guard(csUi);
	const auto found = std::find(m_ChildWndList.begin(), m_ChildWndList.end(), pChild);
	if (found == m_ChildWndList.end())
		return false;

	// Original OP moves an existing direct child to the end of the draw list.
	// Reorder in place: no detach/attach, delete, capture or parent change.
	std::rotate(found, found + 1, m_ChildWndList.end());
	return true;
}

'''.replace(b'\n',b'\r\n');req(rawinc.count(anchor)==1,'unique implementation anchor');new=rawinc.replace(anchor,ins+anchor,1);req(new.replace(ins,b'',1).replace(b'#include <algorithm>\r\n',b'',1)==raw,'two adding hunks only')
  else:
   anchor=next(l for l in raw.splitlines(keepends=True) if b'"DetachChild"' in l);new=add(raw,anchor,b'\t\t.def("BringToTop", &CUIWindow::BringToTop)\r\n')
  patch=b''.join(difflib.diff_bytes(difflib.unified_diff,raw.splitlines(keepends=True),new.splitlines(keepends=True),fromfile=('a/'+k).encode(),tofile=('b/'+k).encode(),n=3));req(apply_delta(raw,patch.split(b'--- a/',1)[1])==new,'shared delta replay '+k);patches.append(patch);records.append({'file':k,'before_sha256':H(raw),'after_sha256':H(new)})
 return b''.join(patches),records,live,base

def original(r,d):
 f=r/'compatibility-audit/original-actor-health/read_original_archive.py';save=sys.argv;sys.argv=[str(f),str(r),str(d/'op_archives'),str(d)];en={'__name__':'archive_reader'}
 try:exec(compile(f.read_text(encoding='utf-8').split("\nwant=['spawns/all.spawn'")[0],str(f),'exec'),en)
 finally:sys.argv=save
 k='scripts/ui/ui_storage_viewer.script';orig=None
 for n in ('gamedata.db_bdata_0','gamedata.dbz_patch'):
  loc=d/'op_archives'/n;rows,mode,indexsha=en['index'](loc)
  if k in rows:orig=(n,rows[k][3],f'{rows[k][2]:08x}',en['extract'](loc,rows[k]))
 req(orig is not None and (orig[0],orig[1],orig[2],H(orig[3]))==('gamedata.dbz_patch',47826596,'90d8c781',ORIG),'original archive identity');return orig[3]

def fragment(b):
 q=re.search(rb'(?ms)^\s*self\.item_info_frame=self\.xml:InitFrame\("item_info_frame", self\)\r?\n.*?^\s*self\.item_info_frame\.condition:Show\(false\)\r?$',b);req(q and H(q[0])==FRAGMENT,'exact authored fragment');return q[0]

def order_model():
 count=0
 # Direct siblings only; original linked list remove+append versus IX vector rotate.
 for n in range(7):
  for seq in itertools.permutations(range(n)):
   for target in list(range(n))+[None,n]:
    orig=list(seq);cand=list(seq);ownership={v:100 for v in seq};capture=seq[0] if n else None;orig_result=target in orig;candidate_result=target is not None and target in cand
    if orig_result:orig.remove(target);orig.append(target)
    if candidate_result:i=cand.index(target);cand[i:]=cand[i+1:]+cand[i:i+1]
    req(orig_result==candidate_result and orig==cand and list(reversed(orig))==list(reversed(cand)) and set(cand)==set(seq) and all(ownership[v]==100 for v in cand) and capture==(seq[0] if n else None),'order/pointer invariants')
    # Repeated call stays at top; no duplicate, removal, ownership/capture or visibility changes.
    if candidate_result:i=cand.index(target);cand[i:]=cand[i+1:]+cand[i:i+1]
    req(cand==orig,'repeat stability');count+=1
 return count

def lua_model(luapath,orig,cur):
 req(H(luapath.read_bytes())==LUA,'sealed Lua DLL');l=ctypes.CDLL(str(luapath));l.luaL_newstate.restype=ctypes.c_void_p;l.luaL_openlibs.argtypes=[ctypes.c_void_p];l.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];l.luaL_loadbuffer.restype=ctypes.c_int;l.lua_pushlstring.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t];l.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];l.lua_pcall.restype=ctypes.c_int;l.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];l.lua_tolstring.restype=ctypes.c_char_p;l.lua_close.argtypes=[ctypes.c_void_p];l.lua_settop.argtypes=[ctypes.c_void_p,ctypes.c_int]
 run=br'''
 local args={...};local function widget(name,parent,available)local w={name=name,parent=parent,children={},auto=true,capture=nil,shown=true};if parent then parent.children[#parent.children+1]=w;parent.capture=parent.capture or w end;function w:Show(v)self.shown=v end
 if available then function w:BringToTop(c)for i,x in ipairs(self.children)do if x==c then table.remove(self.children,i);table.insert(self.children,c);return true end end return false end end;return w end
 local function go(src,available)local self=widget('root',nil,available);self.xml={};for _,method in ipairs({'InitFrame','InitStatic','InitLabel','InitProgressBar'})do self.xml[method]=function(_,name,parent)return widget(name,parent,available)end end;local e=setmetatable({self=self},{__index=_G});local fn=assert(loadstring(src));setfenv(fn,e);local ok,err=pcall(fn);local f=self.item_info_frame;return ok,err,f end
 for _,src in ipairs(args)do
  local ok,err,f=go(src,false);assert(not ok and tostring(err):find('BringToTop',1,true) and #f.children==4)
  ok,err,f=go(src,true);assert(ok,tostring(err));local names={};for _,w in ipairs(f.children)do names[#names+1]=w.name;assert(w.parent==f and w.auto)end
  assert(table.concat(names,'|')=='item_info_frame:item_weight|item_info_frame:item_icon_background|item_info_frame:item_icon|item_info_frame:item_description|item_info_frame:battery_icon|item_info_frame:condition_background|item_info_frame:condition')
  assert(f.capture==f.item_description and f.item_icon.shown==false and f.condition.shown==false and f.battery_icon.shown==false and #f.battery_icon.children==2)
  assert(not f:BringToTop(nil));assert(not f:BringToTop(f.battery_icon.charge));assert(not f:BringToTop(widget('detached',nil,true)));assert(f:BringToTop(f.condition) and #f.children==7 and f.children[7]==f.condition and f.capture==f.item_description)
 end;print('PASS exact archived/current icon UI init fragment with original missing method reproduction and actual expected stable sibling order model')
 '''
 s=l.luaL_newstate();l.luaL_openlibs(s)
 try:
  for b in (orig,cur):rc=l.luaL_loadbuffer(s,b,len(b),b'@full-script');req(not rc,str(l.lua_tolstring(s,-1,None)));l.lua_settop(s,0)
  rc=l.luaL_loadbuffer(s,run,len(run),b'@ordered-storage-fragment');req(not rc,str(l.lua_tolstring(s,-1,None)))
  for b in (fragment(orig),fragment(cur)):l.lua_pushlstring(s,b,len(b))
  rc=l.lua_pcall(s,2,0,0);req(not rc,str(l.lua_tolstring(s,-1,None)))
 finally:l.lua_close(s)

def main():
 p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--game',type=Path,required=True);p.add_argument('--write',action='store_true');a=p.parse_args();r=a.repo.resolve(strict=True);d=a.game.resolve(strict=True);req(d.name.lower().endswith(' dev'),'DEV only');src=r/'.local/ixray-source';g=d/'_op22_wave18_candidate_scripts_a01';q=d/'_op22_wave18_candidate_configs_a01';patch,records,live,base=make_patch(r)
 rep=(d/'bin_decompiled/retry/xrGame.dll/180b21d00/pseudocode.c').read_bytes();db=(d/'bin_decompiled/modules/xrGame.dll/pseudocode.c').read_bytes();req(H(rep)==RETRY and all(x in rep for x in (b'local_f98 = FUN_180b1eed0;',b'local_128 = local_f98;',b'"BringToTop",&local_128')) and H(db)==DECOMP and all(x in db for x in (b'bool FUN_180b1eed0',b'FUN_18054a650(param_1,local_res10[0]);',b'FUN_18054ae80(param_1 + 6,param_1[6],local_res10);',b'"!IsChild(pChild)"',b'bool FUN_180b20660',b'return local_10[0] != *(longlong *)(param_1 + 0x30);',b'*(longlong *)(param_2 + 8) = lVar1;',b'*(undefined8 *)(lVar1 + 0x10) = *param_4;')),'original bool direct member remove+append evidence')
 cpp=base[PREF+'UIWindow.cpp'];head=base[PREF+'UIWindow.h'];req(b'for (CUIWindow* W : m_ChildWndList)' in cpp and b'childrenSnapshot.size() - 1' in cpp and b'std::find(m_ChildWndList.begin(), m_ChildWndList.end(), pPossibleChild) != m_ChildWndList.end()' in cpp and b'using WINDOW_LIST = xr_vector<CUIWindow*>' in head and b'xrCriticalSection csUi;' in head,'current child vector draw/input membership/lock')
 xml=(src/'src/xrGame/ScriptXMLInit.cpp').read_bytes();req(H(xml)=='9642230b88b84d672ee1850e8d298f020c9374e43895d3d2e3581537b4344fc0' and xml.count(b'_attach_child(pWnd, parent)')>=4,'actual XML child initializer');cur=(g/'ui/ui_storage_viewer.script').read_bytes();req(H(cur)==CUR,'exact current isolated UI');orig=original(r,d);req(fragment(orig)==fragment(cur),'original/current fragment identical');binder=(g/'binders/binder_safe.script').read_bytes();cfg=(q/'misc/devices.ltx').read_bytes();req(H(binder)=='56cda02b644f45816fb4c796145960ebb37e8218a7a7d9f2eff5d75430f3835c' and b'storageViewer=ui_storage_viewer.UIStorageViewer(self)' in binder and H(cfg)=='11d962e942911a7c13a831fd9f22dea86f6a8ade766479c5e69b99f2d324c7ff' and re.search(rb'script_binding\s*=\s*binder_safe\.init',cfg),'actual configured icon UI route');cases=order_model();lua_model(d/'bin_ixray_wave15/lua51.dll',orig,cur)
 manifest={'source_commit':'ebfe2458295a73b4e3e1c011576a5f621f629ce4','patch_sha256':H(patch),'requires_native_patches':[{'name':'legacy-subst-alpha','manifest_sha256':ALPHA_MANIFEST,'patch_sha256':ALPHA_PATCH}],'files':records,'scope':'Original bool direct-sibling BringToTop only; lock existing child vector, rotate known existing pointer to end; no attach/detach, allocation, delete, capture, parent/group mutation. Source only, native UI untested.','status':'OFFLINE_EXACT_SEQUENTIAL_SOURCE_REPLAY_ORIGINAL_DIRECT_SIBLING_ORDER_MODEL_PASS_UNBUILT_NOT_RUNTIME_VERIFIED'}
 proof={'status':'OFFLINE_NATIVE_DIRECT_SIBLING_ORDER_AND_ACTUAL_ARCHIVED_ISOLATED_STORAGE_FRAGMENT_MODEL_PASS','manifest_sha':None,'original_retry_sha':RETRY,'original_decomp_sha':DECOMP,'original_method':'FUN180b1eed0 bool requires IsChild vslot +0x78; FUN18054ad60 pointer list search, FUN18054a650 remove node only, FUN18054ae80 append tail node; no detach side effects','original_archive':{'name':'gamedata.dbz_patch','offset':47826596,'crc':'90d8c781','sha':ORIG},'current_isolated_script':CUR,'exact_fragment_sha':FRAGMENT,'actual_model_permutation_cases':cases,'lua_dll_sha':LUA,'full_script_syntax_pass':2,'actual_lua_fragment_models':2,'missing_binding_repro_cases':2,'scope':'Read-only exact original/current source + archived/isolated actual three calls through Lua DLL stand-in; no native UI/game execution.','source_live_game_save_untouched':True}
 mb=(json.dumps(manifest,indent=2)+'\n').encode();proof['manifest_sha']=H(mb);pb=(json.dumps(proof,indent=2)+'\n').encode()
 for name,data in ((PATCH,patch),(MANIFEST,mb),(PROOF,pb)):
  path=OUT/name
  if a.write:req(not path.exists(),'candidate deliverable already exists');path.write_bytes(data)
  else:req(path.read_bytes()==data,'sealed candidate/proof replay differs: '+name)
 req(all((src/k).read_bytes()==v for k,v in live.items()),'native source changed');print(json.dumps({'patch_sha':H(patch),'manifest_sha':H(mb),'proof_sha':H(pb),'files':records,'permutation_cases':cases},indent=2))
if __name__=='__main__':main()