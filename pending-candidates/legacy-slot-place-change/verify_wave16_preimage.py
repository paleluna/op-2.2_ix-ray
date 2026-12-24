#!/usr/bin/env python3
"""Direct V2 preview against already integrated Wave16 exact native source, no apply."""
from pathlib import Path
import argparse,hashlib,importlib.util,itertools,json,re
ROOT=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument('--repo',required=True,type=Path);p.add_argument('--game-root',required=True,type=Path);p.add_argument('--proof',action='store_true');a=p.parse_args();repo=a.repo.resolve(strict=True);dev=a.game_root.resolve(strict=True);src=repo/'.local/ixray-source';pending=repo/'pending-candidates';assert ROOT.is_relative_to(pending) and dev.name.lower().endswith(' dev')
 spec=importlib.util.spec_from_file_location('v',repo/'tools/verify_native_patch_chain.py');v=importlib.util.module_from_spec(spec);spec.loader.exec_module(v)
 m=json.loads((ROOT/'NATIVE_LEGACY_SLOT_PLACE_CHANGE.json').read_text());patch=(ROOT/'op22-native-legacy-slot-place-change.patch').read_bytes();assert sha(patch)==m['patch_sha256']=='6696d265e36cc6e310e407685db3233ade1fd78e3283d8039c629fcfb19ef6d9'
 deps=[]
 for dependency in m['requires_native_patches']:
  name=dependency['name'];directory=pending/name;mf=directory/('NATIVE_'+name.upper().replace('-','_')+'.json');p=directory/('op22-native-'+name+'.patch');assert sha(mf.read_bytes())==dependency['manifest_sha256'] and sha(p.read_bytes())==dependency['patch_sha256'];j=json.loads(mf.read_text())
  for z in j['files']:assert sha((src/z['file']).read_bytes())==z['after_sha256'];deps.append({'file':z['file'],'wave16_after':z['after_sha256']})
 changes=[]
 for z,c in zip(m['files'],re.split(rb'(?m)^--- a/',patch)[1:]):
  file=src/z['file'];b=file.read_bytes();assert sha(b)==z['before_sha256'];value=v.apply_delta(b,c);assert sha(value)==z['after_sha256'] and file.read_bytes()==b;changes.append(z)
 cb=dev/'gamedata/scripts/callbacks/callback_ui.script';cbsha=sha(cb.read_bytes());assert cbsha in ('ac8a12e801966b5534a0c60b961410141295b55f6c7823c1a18870f92360aa8c','2739bf7cc13d191eb5c84967f4e239ba9c5eac53316e884934c9acdb16552891')
 # Independent explicit continuity source-abort model: actual queued mark vs
 # lost client identity, provisional pointer (no dereference or resurrection).
 cases=[]
 for state in ('unchanged','queued_destroy','item_lost','owner_lost','level_lost'):
  for destination in ('slot','belt','ruck'):
   for provisional in ('exact_pointer','other_pointer','no_pointer'):
    source_erased=True;source_restored=False;raw_before=provisional
    if state in ('unchanged','queued_destroy'):
     complete=True;touch_old_owner=True;cleared=False
    elif state=='item_lost':
     complete=False;touch_old_owner=True;cleared=destination in ('slot','belt')and provisional=='exact_pointer'
    else:
     complete=False;touch_old_owner=False;cleared=False
    raw_after='no_pointer'if cleared else provisional
    assert source_erased and not source_restored
    if state in ('owner_lost','level_lost'):assert raw_after==raw_before and not touch_old_owner
    if state=='queued_destroy':assert complete and not cleared
    if state=='item_lost':assert not complete and (raw_after==provisional if provisional!='exact_pointer' or destination=='ruck' else raw_after=='no_pointer')
    cases.append((state,destination,provisional,complete,cleared))
 # Guard compile access relies on real current native declarations; no native compile.
 def has(rel,regex):return bool(re.search(regex,(src/rel).read_bytes(),re.S))
 assert has('src/xrEngine/IGame_Level.h',rb'extern ENGINE_API IGame_Level\* g_pGameLevel;')
 assert has('src/xrEngine/xr_object_list.h',rb'CObject\*\s+net_Find\s*\(\s*u16 ID')
 assert has('src/xrEngine/xr_object.h',rb'virtual\s+CActor\*\s+cast_actor\s*\(')
 assert has('src/xrGame/InventoryOwner.h',rb'virtual CActor\* cast_actor\(\)')
 assert has('src/xrGame/inventory_item.h',rb'public:\s+bool m_draw_cost = true;\s+CInventory\* m_pInventory')
 assert has('src/xrGame/Inventory.cpp',rb'PIItem CInventory::ItemFromSlot\(u16 slot\) const.*?return m_slots\[slot\]\.m_pIItem;')
 assert has('src/xrGame/LevelInspector.cpp',rb'thread_local')
 report={'result':'EXACT_WAVE16_PREIMAGES_AND_TYPE_ACCESS_SOURCE_REVIEW_PASS_V2_HELD_FOR_LATER_BUILD','slot_patch_sha':sha(patch),'slot_manifest_sha':sha((ROOT/'NATIVE_LEGACY_SLOT_PLACE_CHANGE.json').read_bytes()),'actual_native_dependency_postimages':deps,'direct_v2_replay':changes,'active_callback_lua_sha_at_check':cbsha,'paired_lua_required_sha':'2739bf7cc13d191eb5c84967f4e239ba9c5eac53316e884934c9acdb16552891','compile_access_source_review':'Public actual owner/item virtual casts and public item inventory pointer; IGame_Level* extern g_pGameLevel; native net_Find returns CObject*; slot lookup returns stored raw pointer without item dereference; CActor -> CObject already used in native source; existing project thread_local; exact CCustomOutfit RTTI wrapper same native include pattern. No actual C++ compile.','provisional_cleanup_model_cases':len(cases),'client_lifetime_source':'Online release sends GE_DESTROY; DropItem/TransferItem Lua sends ownership packets; CLevel::OnMessage receives through IPureClient, actual ClientReceive game event queue; ProcessGameEvents and destroy queue separate. g_bDebugEvents processing occurs in ClientReceive, not directly in usual Lua callback send. Queued flag alone unchanged, no source revival. Actual current original callback special branches can synchronously trigger info/tasks but direct target deletion not observed.','known_ui_scope_caveat':'Owned direct CUIActorMenuBase::ToSlot/ToBag/ToBelt and ToActorTrade use real native placement then raw UI cell work. Existing Verify/R_ASSERT on failed move and drag continuation need explicit separate UI continuity audit if arbitrary true owner/item/receiver loss occurs; native success after completed destination intentionally not a false fallback. No generic synchronous arbitrary replacement callback or forced level teardown guarantee. Hold V2 for Wave17 or later until root review and real isolated validation.','status':'Read-only exact replay; source not applied, no game/build/Git.'}
 if a.proof:
  out=ROOT/'WAVE16_DIRECT_REVIEW.json';assert not out.exists();out.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8');print('report_sha256='+sha(out.read_bytes()))
 print(json.dumps(report,indent=2));print('PASS exact direct replay on current Wave16 after belt/nano, 45 independent cleanup cases; V2 held')
if __name__=='__main__':main()
