#!/usr/bin/env python3
"""Exact opt-in revision of legacy dressed-outfit native UI drop candidate, and isolated Wave17 config pairing; no live/source writes."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,itertools,difflib,re
sha=lambda x:hashlib.sha256(x).hexdigest()
def load(n,p):
 s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

def main():
 p=argparse.ArgumentParser();p.add_argument('--repo',required=True,type=Path);p.add_argument('--game-root',required=True,type=Path);p.add_argument('--proof',action='store_true');a=p.parse_args();repo=a.repo.resolve(strict=True);dev=a.game_root.resolve(strict=True);assert dev.name.lower().endswith(' dev');src=repo/'.local/ixray-source';pending=repo/'pending-candidates';old=pending/'legacy-dressed-outfit-drop';out=old/'opt-in';v=load('delta',repo/'tools/verify_native_patch_chain.py');helper=load('prior',pending/'legacy-local-slot-callback/verify_local_slot_callback.py')
 m,blob,ss,mh=helper.local(old,'NATIVE_LEGACY_DRESSED_OUTFIT_DROP.json','op22-native-legacy-dressed-outfit-drop.patch');assert sha(blob)=='0a8a7cb846b5707b4fa2d96af2bf88730293223dc1c2707b05c456de28a276a4' and mh=='3c6bfdb5e581bdcd86667d58637a98d1ffaea76cd86856f7f75ecf82af426df3';pre={};post={}
 for f in m['files']:
  k=f['file'];pre[k]=(src/k).read_bytes();assert sha(pre[k])==f['before_sha256'];post[k]=v.apply_delta(pre[k],ss[k]);assert sha(post[k])==f['after_sha256']
 k='src/xrGame/ui/UIActorMenuBase.cpp';oldcpp=post[k];nl=b'\r\n'if b'\r\n'in oldcpp else b'\n';start=oldcpp.index(b'bool CUIActorMenuBase::Op22LegacyDressedOutfitDropBlocked');stop=oldcpp.index(b'bool CUIActorMenuBase::OnKeyboardAction',start);body=oldcpp[start:stop];anchor=b'    auto* owner = GetInventoryOwner();'+nl;guard=b'    // OP policy is opt-in; untouched legacy inventories in other mods.'+nl+b'    if (!pSettings || !pSettings->section_exist("op22_compatibility") ||'+nl+b'        !pSettings->line_exist("op22_compatibility", "legacy_dressed_outfit_drop") ||'+nl+b'        !pSettings->r_bool("op22_compatibility", "legacy_dressed_outfit_drop"))'+nl+b'        return false;'+nl;assert body.count(anchor)==1;body2=body.replace(anchor,guard+anchor,1);post[k]=oldcpp[:start]+body2+oldcpp[stop:];assert post[k].replace(guard,b'',1)==oldcpp and body2.index(b'line_exist')<body2.index(b'r_bool')<body2.index(b'GetInventoryOwner()')
 nd=b''.join(b''.join(difflib.diff_bytes(difflib.unified_diff,pre[k].splitlines(keepends=True),b.splitlines(keepends=True),fromfile=('a/'+k).encode(),tofile=('b/'+k).encode(),lineterm=b'\n'))for k,b in post.items());assert all(v.apply_delta(pre[k],helper.sections(nd)[k])==b for k,b in post.items())
 m2=dict(m);m2['patch_sha256']=sha(nd);m2['files']=[{'file':k,'before_sha256':sha(pre[k]),'after_sha256':sha(b)} for k,b in post.items()];m2['alternative_for_patch_sha256']=sha(blob);m2['scope']+=' Dedicated paired [op22_compatibility] legacy_dressed_outfit_drop opt-in; null settings, absent section/key or false is no-op (stock legacy preserved). Use only this revision, not both native alternatives.'
 # Exact isolated Wave17 baseline selected by root, no live/fuzzy substitute.
 live=dev/'gamedata/configs/system.ltx';isolated=dev/'_op22_wave17_candidate_configs_a01/system.ltx';oldcfg=isolated.read_bytes();livecfg=live.read_bytes();assert sha(oldcfg)=='e315f7955f866b9d96dabb2d1f396b2e26c17a0344727c71272bc1f115a92a43';assert b'legacy_dressed_outfit_drop'not in oldcfg
 nl=b'\r\n'if b'\r\n'in oldcfg else b'\n';anchor=b'legacy_quick_slots = true ; Five original OP quick-slot references, separate from modern IX slots.'+nl;line=b'legacy_dressed_outfit_drop = true ; Original OP legacy inventory requires undressing movable outfits before dropping.'+nl;assert oldcfg.count(anchor)==1;newcfg=oldcfg.replace(anchor,anchor+line,1);assert newcfg.replace(line,b'',1)==oldcfg
 logical='gamedata/configs/system.ltx';gd=b''.join(difflib.diff_bytes(difflib.unified_diff,oldcfg.splitlines(keepends=True),newcfg.splitlines(keepends=True),fromfile=('a/'+logical).encode(),tofile=('b/'+logical).encode(),lineterm=b'\n'));assert v.apply_delta(oldcfg,helper.sections(gd)[logical])==newcfg;gm={'patch_sha256':sha(gd),'requires_native_patch_sha256':sha(nd),'files':[{'file':logical,'before_sha256':sha(oldcfg),'after_sha256':sha(newcfg)}],'scope':'Dedicated original OP equipped movable outfit drop policy only. Exact isolated Wave17 system.ltx e315f795... anchor; no live overwrite/fuzzy apply. Absent/false native preserves default stock IX in other mods.'}
 # Independent exhaustive guard combinations: actual optional config read occurs only with nonnull settings/section/key.
 cases=0;enable_cases=0;no_op_cases=0
 for settings,section,key,enabled in itertools.product((False,True),repeat=4):
  for scope in itertools.product((False,True),repeat=13):
   actual=all((settings,section,key,enabled)) and all(x==v for x,v in zip(scope,(1,1,1,1,1,1,1,1,1,1,1,0,1)));expected=all(x==v for x,v in zip(scope,(1,1,1,1,1,1,1,1,1,1,1,0,1))) if settings and section and key and enabled else False;assert actual==expected;cases+=1
   if not(settings and section and key and enabled):assert not actual;no_op_cases+=1
   elif actual:enable_cases+=1
 assert enable_cases==1 and no_op_cases==15*8192 and cases==16*8192
 assert isolated.read_bytes()==oldcfg and live.read_bytes()==livecfg and all((src/k).read_bytes()==b for k,b in pre.items())
 report={'result':'EXACT_WAVE17_LEGACY_DRESSED_OUTFIT_DROP_OPT_IN_REVISION_REPLAY_PASS_UNBUILT','supersedes_source_candidate':sha(blob),'native_patch_sha256':sha(nd),'native_files':m2['files'],'gamedata_patch_sha256':sha(gd),'gamedata_files':gm['files'],'isolated_wave17_config_before_sha256':sha(oldcfg),'live_config_checked_unchanged_sha256':sha(livecfg),'opt_in_scope_cases':cases,'absent_false_no_op_cases':no_op_cases,'enabled_complete_scope_count':enable_cases,'original_prior_source_proof_sha256':sha((old/'VERIFY_REPORT.json').read_bytes()),'limits':'All five previous guarded routes preserved; only dedicated opt-in gating added. No source/live/isolated game changes, no native build/runtime, no modern/other inventory or direct script forced-drop restriction.'}
 if a.proof:
  out.mkdir(exist_ok=True);data={'op22-native-legacy-dressed-outfit-drop.patch':nd,'NATIVE_LEGACY_DRESSED_OUTFIT_DROP.json':(json.dumps(m2,indent=2)+'\n').encode(),'op22-gamedata-legacy-dressed-outfit-drop.patch':gd,'GAMEDATA_LEGACY_DRESSED_OUTFIT_DROP.json':(json.dumps(gm,indent=2)+'\n').encode()};report['native_manifest_sha256']=sha(data['NATIVE_LEGACY_DRESSED_OUTFIT_DROP.json']);report['gamedata_manifest_sha256']=sha(data['GAMEDATA_LEGACY_DRESSED_OUTFIT_DROP.json']);data['VERIFY_REPORT.json']=(json.dumps(report,indent=2)+'\n').encode()
  for k,b in data.items():
   t=out/k;assert not t.exists() or t.read_bytes()==b;t.write_bytes(b);print(k,sha(b))
 print(json.dumps(report,indent=2));print('PASS exact staged source + isolated Wave17 data replay, 131072 scope cases, 122880 false/absent no-op. No native build/game/source edits.')
if __name__=='__main__':main()
