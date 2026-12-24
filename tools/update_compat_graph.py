#!/usr/bin/env python3
"""Add the deployed dev patchset and confirmed runtime evidence to the repository's focused graph."""
from pathlib import Path
import collections,csv,json,hashlib,re
ROOT=Path(__file__).resolve().parents[1]
A=ROOT/'compatibility-audit'/'graphify-out'
G=A/'graph.json'
g=json.loads(G.read_text(encoding="utf-8-sig"))
g["nodes"]=[n for n in g["nodes"] if not n['id'].startswith('op22patch_')]
g["links"]=[e for e in g["links"] if not e["source"].startswith("op22patch_") and not e["target"].startswith("op22patch_")]
nodes={n['id']:n for n in g['nodes']};links=g['links'];com=max(n['community'] for n in g['nodes'])+1
def add(key,label,source,**kwargs):
 i='op22patch_'+key
 nodes[i]={'id':i,'label':label,'source_file':source,'source_location':'','file_type':'document','community':com,'community_name':'Lua/DLTX patch — deployed in dev, partially runtime verified','norm_label':label.casefold(),'kind':'proposed_patch','status':'dev_deployed_partially_runtime_verified',**kwargs};return i
def edge(a,b,how='references',why='Patch evidence; runtime partially verified'):
 if a in nodes and b in nodes and a!=b:links.append({'source':a,'target':b,'relation':how,'confidence':'EXTRACTED','confidence_score':1,'source_file':'patches/op22-lua-dltx.patch','source_location':'','weight':1,'rationale':why})
hub=add('hub','OP-2.2 dev patchset: Lua + DLTX','patches/PATCHSET.json')
root=next(k for k,n in nodes.items() if n['label']=='OP-2.2 → IX-Ray compatibility audit')
edge(root,hub,'contains')
spec=[
('ini','save_as: preserve resolved filename with empty string','save_as','gamedata/scripts/op22_compat.script'),
('matrix','r_matrix: pass matrix() output object','r_matrix','gamedata/scripts/binders/bind_ggun.script'),
('keyboard','Keyboard events: IX key_press / key_release + dik_to_bind','keyboard','gamedata/scripts/binders/bind_actor.script'),
('dltx','DLTX: disable 17 absent-base override blocks','DLTX','gamedata/configs/mod_system_ixray.ltx')]
for key,label,needle,file in spec:
 n=add(key,label,'patches/op22-lua-dltx.patch',patch_file=file);edge(hub,n,'contains')
 if key=='dltx':
  for k,o in list(nodes.items()):
   if o.get('community_name')=='Config schema candidates':edge(n,k,'addresses','Observed absent-base sections; comments disable overrides already ignored, no dummy definitions')
 elif key=='keyboard':
  for k,o in list(nodes.items()):
   if o['label'] in ('Lua API: on_keyboard_press','Lua API: on_keyboard_release','Lua API: dik_to_bind','Lua API: key_press','Lua API: key_release'):edge(n,k,'addresses')
  for nm in ['on_keyboard_press','on_keyboard_release','key_press','key_release','dik_to_bind']:
   if not any(o['label']=='Lua API: '+nm for o in nodes.values()):
    v=add('key_'+nm,'Lua API: '+nm,'docs/CODEX_HANDOFF.md');edge(n,v)
 else:
  for k,o in list(nodes.items()):
   if o['label']=='Lua API: '+needle:edge(n,k,'addresses')
with (ROOT/'compatibility-audit/FACTORY_CALLBACK_GAPS.csv').open(encoding='utf-8-sig',newline='') as ff:
 for row in csv.DictReader(ff):
  q=add('factory_'+row['name'],'Observed: '+row['name'],'compatibility-audit/FACTORY_CALLBACK_GAPS.csv',finding=row,status=row['status'])
  edge(root,q,'references',row['finding'])
  if row['name'].startswith('on_keyboard_'):edge(hub,q,'addresses','Deployed keyboard bridge; missing-callback messages absent in tests; behavior still needs play test')
t=add('tests' ,'11 passed patch checks: Lua syntax / mock behavior / hashes','docs/PATCH_TEST_RESULTS.json');edge(hub,t,'references')
# Runtime evidence stays separate from the historical static priority classification.
rt_source='docs/RUNTIME_TEST_02.json'
runtime_com=com+1
runtime_group='Confirmed runtime evidence — local IX-Ray RelWithDebInfo'
def runtime_edge(a,b,how,why):
 n=len(links);edge(a,b,how,why)
 if len(links)>n:links[-1]['source_file']=rt_source
def rt(key,label,source=rt_source,**extra):
 return add('runtime_'+key,label,source,community=runtime_com,community_name=runtime_group,kind='runtime_evidence',status='observed_runtime',**extra)
run=rt('hub','IX-Ray local runtime test 02: symbolized stack');runtime_edge(root,run,'contains','Local C++ build and matching PDB; observed new-game test')
runtime_edge(hub,run,'tested_by','Four dev patch files; 15→0 DLTX and 4→2 callback gaps')
first=rt('story_id','P0 runtime: cse_alife_object::story_id()', 'compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv',status_note='First runtime script exception at cse/smart_terrain.script:318; 98 log records',source_location='L2')
runtime_edge(run,first,'observed','First runtime Lua error; method missing on server class, not client game_object')
api=next(k for k,n in nodes.items() if n['label']=='Lua API: story_id')
nodes[api]['runtime_status']='P0_confirmed_missing_server_getter';nodes[api]['runtime_evidence']=rt_source;nodes[api]['static_priority_preserved']=True
runtime_edge(first,api,'confirms','Static owner mismatch verified by actual new-game error')
call=next(k for k,n in nodes.items() if n['label']=='smart_terrain.script: story_id');runtime_edge(first,call,'observed_at','gamedata/scripts/cse/smart_terrain.script:318, fill_npc_info')
field=rt('m_story_id','CSE_ALifeObject::m_story_id','graphify-op22/ixray-source/src/xrServerEntities/xrServer_Objects_ALife_script.cpp',status_note='Existing server field export at line 59; candidate getter must preserve actual value')
nodes[field]['source_location']='L59';runtime_edge(first,field,'candidate_implementation','Native server class already has u32 field and Lua read/write property')
orig=rt('op_getter','OP-2.2 xrGame.dll FUN_1809afaf0','compatibility-audit/OP22_BINARY_REGISTRATIONS_REVIEWED.csv',status_note='Original getter reads 32-bit field at object+0x100');runtime_edge(first,orig,'compares_to','Original cse_alife_object binding at 1809b4efc')
assign=next(k for k,n in nodes.items() if n['label']=='Lua API: assign_story_id');runtime_edge(first,assign,'related','Preserve numeric story registry and getter consistency; not the same method')
registration=next(k for k,n in nodes.items() if n['label']=='Observed: obj_breakable_s');runtime_edge(run,registration,'still_observed','Early CBreakableObject registration failure persists separately')
for key,label,description in [('jobpath','xr_gulag::ObjectJobPathName','Later nil field; 46 reports; retest after story_id'),('respawn','se_respawn::actor','Later nil actor; 14 reports'),('lc','bind_lc::actor','Later nil actor; 10 reports'),('global','_G::obj1','Later nil object; 4 reports')]:
 n=rt(key,label,'compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv',status_note=description);runtime_edge(run,n,'later_observed',description);runtime_edge(first,n,'retest_before_fix','Potential downstream error; causal relation not yet established')
# Test 03: fixed native getter, preserve test 02 as historical evidence.
rt3='docs/RUNTIME_TEST_03_STORY_ID.json'
def runtime3_edge(a,b,how,why):
 n=len(links);edge(a,b,how,why)
 if len(links)>n:links[-1]['source_file']=rt3
run3=rt('storyid_test03','IX-Ray runtime test 03: story_id signed getter verified',rt3,status_note='Two runs: story_id 98→0, ObjectJobPathName 46→0; live -1 and 30190')
runtime3_edge(root,run3,'contains','Native getter deployed in separate dev bin_ixray_storyid; both prior bin folders preserved')
fix=rt('storyid_fix','CSE_ALifeObject::story_id() — native signed getter','patches/op22-native-story-id.patch',status_note='Reads actual m_story_id field; OP Lua thunk converts signed int; exactly two changed build files')
runtime3_edge(run3,fix,'verified','Live tests confirmed signed sentinel -1 and valid ID 30190')
runtime3_edge(fix,first,'resolves','Previously observed missing server getter no longer reproduces')
runtime3_edge(fix,api,'implements','Correct server class method; client export unchanged')
nodes[api]['runtime_status']='RESOLVED_RUNTIME_TEST_03';nodes[api]['runtime_evidence']=rt3
runtime3_edge(fix,orig,'matches_contract','OP thunk 1803ed9c8 uses signed int to Lua number')
runtime3_edge(fix,field,'reads','m_story_id actual field; no synthetic ID')
job=next(k for k,n in nodes.items() if n['label']=='xr_gulag::ObjectJobPathName');nodes[job]['status']='not_reproduced_after_story_id_fix';runtime3_edge(run3,job,'not_reproduced','46→0 in two repeated tests; full gameplay remains unverified')
next_api=next(k for k,n in nodes.items() if n['label']=='Lua API: get_table')
next_call=next(k for k,n in nodes.items() if n['label']=='timers.script: get_table')
next_issue=rt('get_table','P0 runtime: CTime::get_table()','compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv',status_note='timers.script:395; 50 reports each test; 8 call sites in 7 files')
runtime3_edge(run3,next_issue,'observed','Newly confirmed missing native API after story_id fix');runtime3_edge(next_issue,next_api,'confirms','Previously static missing export candidate');runtime3_edge(next_issue,next_call,'observed_at','timers.script:395 expects msec field')
nodes[next_api]['runtime_status']='P0_confirmed_missing_ctime_get_table';nodes[next_api]['runtime_evidence']=rt3
# Test 04: CTime and actor lifecycle/zoom bridge.
rt4='docs/RUNTIME_TEST_04_TIME_ACTOR_ZOOM.json'
def runtime4_edge(a,b,how,why):
 n=len(links);edge(a,b,how,why)
 if len(links)>n:links[-1]['source_file']=rt4
run4=rt('time_actor_zoom_test','IX-Ray runtime test 04: CTime, actor reinit and spawn',rt4,status_note='Actor registered ID 0, CTime 50→0; gameplay update not yet reached')
runtime4_edge(root,run4,'contains','Separate bin_ixray_time; CTime and actor/zoom patches verified')
time_fix=rt('time_table_fix','xrTime::get_table() — 14 OP table keys','patches/op22-native-time-table.patch',status_note='Verified 14 aliases, live msec, leap day midnight rollover, independent table')
runtime4_edge(run4,time_fix,'verified','Runtime probe passed; prior get_table errors no longer reproduce')
runtime4_edge(time_fix,next_issue,'resolves','Previously observed CTime:get_table absence corrected')
runtime4_edge(time_fix,next_api,'implements','Uses native xrTime::get for actual fields');nodes[next_api]['runtime_status']='RESOLVED_RUNTIME_TEST_04';nodes[next_api]['runtime_evidence']=rt4
lifecycle=rt('actor_lifecycle','actor lifecycle: defer on_actor_* until actor exists','patches/op22-actor-lifecycle.patch',status_note='Three observed callbacks guarded, existing non-actor timing and present-actor behavior preserved; 9 checks')
runtime4_edge(run4,lifecycle,'tested','Three guards prepared and applied; subsequent actor registration successful')
for key in ('respawn','lc','global'):
 n=next(k for k in nodes if k=='op22patch_runtime_'+key);nodes[n]['status']='not_reproduced_after_lifecycle_and_zoom';runtime4_edge(run4,n,'not_reproduced','Not observed in latest spawn test; gameplay still unverified')
zoom=rt('zoom_bridge','actor_binder::reinit — weapon_zoom_in/out bridge','patches/op22-zoom-bridge.patch',status_note='IX owner+weapon → OP active_item; same enum ids unbound; reinit trace complete')
runtime4_edge(run4,zoom,'verified','All callback before/after markers complete; actor net_spawn entered')
zoom_callback=rt('zoom_native','CWeaponMagazined::OnZoomIn/OnZoomOut','graphify-op22/ixray-source/src/xrGame/WeaponMagazined.cpp',status_note='Native dispatch owner, weapon; lines 3591/3624');runtime4_edge(zoom,zoom_callback,'bridges','Adapt actual native argument shape')
actor=rt('actor_registered','db.actor — actor registered id=0',rt4,status_note='Actual net_spawn entered and db.add_actor completed, first update not yet observed');runtime4_edge(zoom,actor,'unblocks','Confirmed actor registration after reinit fix')
item=rt('item_in_belt','P0 runtime: game_object::item_in_belt()', 'compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv',status_note='inventory:279, after actor registered; original 3 overloads object, substring, ID')
item_api=next(k for k,n in nodes.items() if n['label']=='Lua API: item_in_belt');item_call=next(k for k,n in nodes.items() if n['label']=='inventory.script: item_in_belt');nodes[item_api]['runtime_status']='P0_confirmed_missing_item_in_belt';nodes[item_api]['runtime_evidence']=rt4
runtime4_edge(run4,item,'observed','Missing method during actor net_spawn weather selection');runtime4_edge(item,item_api,'confirms','Runtime mismatch');runtime4_edge(item,item_call,'observed_at','inventory.script:279')
# Test 05: item_in_belt no longer blocks spawn; positive belt membership still pending.
rt5='docs/RUNTIME_TEST_05_ITEM_BELT.json'
def runtime5_edge(a,b,how,why):
 n=len(links);edge(a,b,how,why)
 if len(links)>n:links[-1]['source_file']=rt5
run5=rt('item_belt_test','IX-Ray runtime test 05: item_in_belt negative live checks',rt5,status_note='Actor registered; empty belt negative string/id pass; positive checks pending')
runtime5_edge(root,run5,'contains','Separate bin_ixray_belt and matching PDB')
beltfix=rt('item_belt_fix','game_object::item_in_belt() — 3 original overloads','patches/op22-native-item-in-belt.patch',status_note='Object membership, string substring, actual object ID; no missing method in test')
runtime5_edge(run5,beltfix,'verified','Live negative string/id and missing method absent; positive belt gameplay unverified')
runtime5_edge(beltfix,item,'resolves','Previous missing getter no longer reproduces');runtime5_edge(beltfix,item_api,'implements','Preserves bool and original three overloads');nodes[item_api]['runtime_status']='RESOLVED_RUNTIME_TEST_05_PARTIAL';nodes[item_api]['runtime_evidence']=rt5
ms_api=next(k for k,n in nodes.items() if n['label']=='Lua API: diffMSec');ms_call=next(k for k,n in nodes.items() if n['label']=='horrortime.script: diffMSec');ms=rt('diffmsec','P0 runtime: CTime::diffMSec()','compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv',status_note='horrortime:93; OP signed raw float milliseconds 18099d660; native patch compiling')
runtime5_edge(run5,ms,'observed','First runtime failure after belt fix');runtime5_edge(ms,ms_api,'confirms','Static missing export verified');runtime5_edge(ms,ms_call,'observed_at','horrortime.script:93');nodes[ms_api]['runtime_status']='P0_confirmed_missing_diffMSec';nodes[ms_api]['runtime_evidence']=rt5
# Test 06: signed diffMSec and actual anomaly shape creation barrier.
rt6='docs/RUNTIME_TEST_06_DIFFMSEC.json'
def runtime6_edge(a,b,how,why):
 n=len(links);edge(a,b,how,why)
 if len(links)>n:links[-1]['source_file']=rt6
run6=rt('diffmsec_test','IX-Ray runtime test 06: diffMSec live verified',rt6,status_note='Actor registered; signed +1,-1,0,+1234,-1234 and real live interval verified')
runtime6_edge(root,run6,'contains','Separate bin_ixray_diffmsec with matching PDB')
msfix=rt('diffmsec_fix','xrTime::diffMSec() — signed float milliseconds','patches/op22-native-time-diffmsec.patch',status_note='Exact signed interval arithmetic on u64 time, original semantics; test passed')
runtime6_edge(run6,msfix,'verified','Live probe passed');runtime6_edge(msfix,ms,'resolves','Previous diffMSec missing method no longer observed');runtime6_edge(msfix,ms_api,'implements','Preserves signed float');nodes[ms_api]['runtime_status']='RESOLVED_RUNTIME_TEST_06';nodes[ms_api]['runtime_evidence']=rt6
shape_api=next(k for k,n in nodes.items() if n['label']=='Lua API: add_shape');shape_call=next(k for k,n in nodes.items() if n['label']=='amk_anoms.script: add_shape');shape=rt('add_shape','P0 runtime: CSE_Shape::add_shape()','compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv',status_note='amk_anoms:499; original sphere append, type 0, radius; native patch compiled, testing')
runtime6_edge(run6,shape,'observed','First runtime failure after diffMSec fix');runtime6_edge(shape,shape_api,'confirms','Static absent export verified live');runtime6_edge(shape,shape_call,'observed_at','amk_anoms.script:499');nodes[shape_api]['runtime_status']='P0_confirmed_missing_add_shape';nodes[shape_api]['runtime_evidence']=rt6
# Test 07: actual server sphere append state-packet verification.
rt7='docs/RUNTIME_TEST_07_ADD_SHAPE.json'
def runtime7_edge(a,b,how,why):
 n=len(links);edge(a,b,how,why)
 if len(links)>n:links[-1]['source_file']=rt7
run7=rt('shape_test','IX-Ray runtime test 07: anomaly sphere state packet verified',rt7,status_note='Actual append count 0 to 1; radius 4, local origin zero, type 0')
runtime7_edge(root,run7,'contains','Separate bin_ixray_shape and PDB')
shapefix=rt('add_shape_fix','CSE_Shape::add_shape() - native sphere append','patches/op22-native-add-shape.patch',status_note='Readback verified from actual anomaly packet; save/load and multiple shapes still pending')
runtime7_edge(run7,shapefix,'verified','Live anomaly state packet');runtime7_edge(shapefix,shape,'resolves','No missing add_shape error');runtime7_edge(shapefix,shape_api,'implements','Shared CSE_Shape; native append and u8 limit');nodes[shape_api]['runtime_status']='RESOLVED_RUNTIME_TEST_07';nodes[shape_api]['runtime_evidence']=rt7
# Test 08: real actor update after namespace correction.
rt8='docs/RUNTIME_TEST_08_NSAFE.json'
def runtime8_edge(a,b,how,why):
 n=len(links);edge(a,b,how,why)
 if len(links)>n:links[-1]['source_file']=rt8
run8=rt('nsafe_test','IX-Ray runtime test 08: actor update entered',rt8,status_note='Three real nsafe init calls completed, actor first update entered but failed in id_cleaner')
runtime8_edge(root,run8,'contains','Same shape binary with Lua namespace bridge')
nsafe=rt('nsafe_alias','_G lazy lookup: five nsafe mixed-case aliases','patches/op22-nsafe-aliases.patch',status_note='All three actually used init calls resolved to canonical tables; two other aliases mock-tested; timer strings preserved')
runtime8_edge(run8,nsafe,'verified','Actual canonical identity and init calls verified');runtime8_edge(nsafe,actor,'unblocks','Actor update entered after namespace fix');nodes[actor]['status_note']='Actor ID 0 registered and first update entered in test 08, completion not reached'
for name,canonical in [('safe_ArtefactInformer','safe_artefactinformer'),('safe_ItemElector','safe_itemelector'),('safe_StealManager','safe_stealmanager'),('safe_StorageViewer','safe_storageviewer'),('safe_StealLogic','safe_steallogic')]:
 n=rt('nsafe_'+canonical,name+' -> '+canonical,'patches/NSAFE_ALIASES.json',status_note='Exact case alias; same table; no eager load');runtime8_edge(nsafe,n,'aliases','Narrow canonical namespace redirect')
spawn_api=next(k for k,n in nodes.items() if n['label']=='Lua API: valid_spawn_id');spawn_call=next(k for k,n in nodes.items() if n['label']=='id_cleaner.script: valid_spawn_id');spawnb=rt('validspawn','P0 runtime: alife_simulator::valid_spawn_id()','compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv',status_note='id_cleaner:86; original 180647710 queries the spawn graph; quiet suppresses diagnostics')
runtime8_edge(run8,spawnb,'observed','Missing method during first_update');runtime8_edge(spawnb,spawn_api,'confirms','Previously static candidate');runtime8_edge(spawnb,spawn_call,'observed_at','id_cleaner.script:86');nodes[spawn_api]['runtime_status']='P0_confirmed_missing_valid_spawn_id';nodes[spawn_api]['runtime_evidence']=rt8
spawnfix=rt('validspawn_fix','CALifeSimulator::valid_spawn_id() - native graph query','patches/op22-native-valid-spawn-id.patch',status_note='Actual spawn graph vertex; same lookup as existing create. Built; runtime verification pending')
runtime8_edge(spawnb,spawnfix,'candidate_fix','Native implementation based on original binary contract')
# Test 09: actual spawn graph query and next A-Life traversal blocker.
rt9='docs/RUNTIME_TEST_09_VALID_SPAWN.json'
def runtime9_edge(a,b,how,why):
 n=len(links);edge(a,b,how,why)
 if len(links)>n:links[-1]['source_file']=rt9
run9=rt('validspawn_test','IX-Ray runtime test 09: valid_spawn_id live true/false',rt9,status_note='ID 2906 true, 65535 false; first_update proceeded from id_cleaner to all_spawn_fix')
runtime9_edge(root,run9,'contains','Separate bin_ixray_validspawn with matching PDB');runtime9_edge(run9,spawnfix,'verified','Actual spawn graph positive and invalid ID tested');runtime9_edge(spawnfix,spawnb,'resolves','Previous missing method not reproduced');runtime9_edge(spawnfix,spawn_api,'implements','Actual graph vertex lookup, quiet flag');nodes[spawn_api]['runtime_status']='RESOLVED_RUNTIME_TEST_09';nodes[spawn_api]['runtime_evidence']=rt9;nodes[spawnfix]['status_note']='Built, verified 2906 true and 65535 false in actual id_cleaner'
iterate_api=next(k for k,n in nodes.items() if n['label']=='Lua API: iterate_alife_objects');iterate_call=next(k for k,n in nodes.items() if n['label']=='all_spawn_fix.script: iterate_alife_objects');iterate=rt('iterate','P0 runtime: alife_simulator::iterate_alife_objects()','compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv',status_note='all_spawn_fix:38; callback releases crows, original native callback ignores return')
runtime9_edge(run9,iterate,'observed','Missing method during first_update after id_cleaner');runtime9_edge(iterate,iterate_api,'confirms','Previously static candidate');runtime9_edge(iterate,iterate_call,'observed_at','all_spawn_fix.script:38');nodes[iterate_api]['runtime_status']='P0_confirmed_missing_iterate_alife_objects';nodes[iterate_api]['runtime_evidence']=rt9
iteratefix=rt('iterate_fix','CALifeSimulator::iterate_alife_objects() - native mutation-safe traversal','patches/op22-native-iterate-alife-objects.patch',status_note='Map order, void callback, upper_bound after callback to prevent invalid iterator. Runtime pending')
runtime9_edge(iterate,iteratefix,'candidate_fix','Original 180647ec0/1800dc3e0 contract')
breakfix=rt('breakable_fix','CBreakableObject - real Lua client export','patches/op22-native-breakable-object.patch',status_note='Original CGameObject base and default constructor, no custom methods. Runtime pending')
runtime9_edge(registration,breakfix,'candidate_fix','Actual C++ class in existing registration unit')
# Test 10: actual traversal with removal and confirmed client class export.
rt10='docs/RUNTIME_TEST_10_ITERATE.json'
def runtime10_edge(a,b,how,why):
 n=len(links);edge(a,b,how,why)
 if len(links)>n:links[-1]['source_file']=rt10
run10=rt('iterate_test','IX-Ray runtime test 10: 32827 objects / 197 release calls',rt10,status_note='Original registry iteration order verified, actual crow release calls completed, no CBreakableObject registration failure')
runtime10_edge(root,run10,'contains','Separate bin_ixray_iterate with matching PDB');runtime10_edge(run10,iteratefix,'verified','Live callback completed in increasing ID order, 197 actual release calls');runtime10_edge(iteratefix,iterate,'resolves','Previous missing method not reproduced');runtime10_edge(iteratefix,iterate_api,'implements','Real asynchronous/synchronous-safe traversal');nodes[iterate_api]['runtime_status']='RESOLVED_RUNTIME_TEST_10';nodes[iterate_api]['runtime_evidence']=rt10;nodes[iteratefix]['status_note']='Verified 32827 real server objects, 197 release calls'
runtime10_edge(run10,breakfix,'verified','Previous 2 registration errors absent');runtime10_edge(breakfix,registration,'resolves','Native client class now registered; breakable physics still untested');nodes[registration]['runtime_status']='RESOLVED_RUNTIME_TEST_10';nodes[breakfix]['status_note']='Registration errors absent; actual physics untested'
level_iter_api=next((k for k,n in nodes.items() if n['label']=='Lua API: iterate_level_objects'),None)
if not level_iter_api:level_iter_api=rt('level_iter_api','Lua API: iterate_level_objects','compatibility-audit/OP22_BINARY_STRING_XREFS.csv',status_note='Original native global level export 1807dfa4c, implementation 1807dbb20; static name matched Lua helper (different scope)')
level_iter_call=rt('level_iter_call','crow_manager.script:15 level.iterate_level_objects','compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv',status_note='Actual client game_object callback during first_update')
level_iter=rt('level_iter','P0 runtime: level.iterate_level_objects()','compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv',status_note='Original client object registry distinct from server A-Life; callback receives game_object wrapper')
runtime10_edge(run10,level_iter,'observed','Missing method near end of first_update');runtime10_edge(level_iter,level_iter_api,'confirms','Original registration found in binary');runtime10_edge(level_iter,level_iter_call,'observed_at','crow_manager.script:15');nodes[level_iter_api]['runtime_status']='P0_confirmed_missing_iterate_level_objects';nodes[level_iter_api]['runtime_evidence']=rt10
level_iterfix=rt('level_iterfix','level.iterate_level_objects - native client registry lookup','patches/op22-native-iterate-level-objects.patch',status_note='Real get_object_by_id over dense net ID array, ascending IDs, only game_object wrappers; runtime pending')
runtime10_edge(level_iter,level_iterfix,'candidate_fix','Original map traversal adapted to IX dense array')
# Test 11: actual client iteration and complete first_update; handoff numeric story assignment.
rt11='docs/RUNTIME_TEST_11_ITERATE_LEVEL.json'
def runtime11_edge(a,b,how,why):
 n=len(links);edge(a,b,how,why)
 if len(links)>n:links[-1]['source_file']=rt11
run11=rt('level_iter_test','IX-Ray runtime test 11: actor first_update completed',rt11,status_note='823 actual client objects, ascending IDs and real object_by_id identity; actor seen; first_update fully completed')
runtime11_edge(root,run11,'contains','Separate bin_ixray_iteratelevel with matching PDB');runtime11_edge(run11,level_iterfix,'verified','823 client game objects and actor verified in actual crow_manager');runtime11_edge(level_iterfix,level_iter,'resolves','Missing method no longer observed');runtime11_edge(level_iterfix,level_iter_api,'implements','Actual net object lookup, client wrapper');nodes[level_iter_api]['runtime_status']='RESOLVED_RUNTIME_TEST_11';nodes[level_iter_api]['runtime_evidence']=rt11;nodes[level_iterfix]['status_note']='Verified 823 real client objects, actor seen'
firstdone=rt('firstdone','actor_binder::first_update() - completed',rt11,status_note='Real probe confirmed completion; ordinary update then fails on assign_story_id')
runtime11_edge(run11,firstdone,'verified','Completed first_update marker, not stable play yet');runtime11_edge(level_iterfix,firstdone,'unblocks','Completed original first_update');nodes[actor]['status_note']='Actor ID 0 registered; first_update fully completed in test 11'
assign_call=next((k for k,n in nodes.items() if n['label']=='aem_manager.script: assign_story_id'),None)
if not assign_call:assign_call=rt('assign_call','aem_manager.script:829 assign_story_id','compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv',status_note='Actual creation aem_arny then assign(obj.id,571)')
assignissue=rt('assign_issue','P0 complex: alife_simulator::assign_story_id()','compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv',status_note='Actual failure after first_update; 186 calls, numeric registry and persisted field; conditional virtual branch must be understood')
runtime11_edge(run11,assignissue,'observed','Missing method in normal actor update');runtime11_edge(assignissue,assign,'confirms','Previously static candidate, now actual P0');runtime11_edge(assignissue,assign_call,'observed_at','aem_manager:829');nodes[assign]['runtime_status']='P0_confirmed_complex_assign_story_id';nodes[assign]['runtime_evidence']=rt11
handoff=rt('assign_handoff','Codex High: numeric story assignment and save/load','docs/CODEX_ASSIGN_STORY_ID.md',status_note='Original 180646270/180660520; 180663940 virtual branch unresolved; verify reassignment and registry lifetimes')
runtime11_edge(assignissue,handoff,'handoff','Complex semantic compatibility; do not use fake ID or string StoryIDManager')
chain=rt('native_chain','Nine native patches: exact source reconstruction','docs/NATIVE_PATCH_CHAIN_VERIFIED.json',status_note='Verified 9 patches, 7 C++ files, all before/after hashes and actual working source matches pinned commit')
runtime11_edge(run11,chain,'verified','Reproducible patch chain')
# Test 12: numeric ALife keys, server lifecycle and the next observed failure.
rt12='docs/RUNTIME_TEST_12_ASSIGN_STORY_ID.json'
def runtime12_edge(a,b,how,why):
 n=len(links)
 edge(a,b,how,why)
 if len(links)>n:links[-1]['source_file']=rt12
run12=rt('assign_test','IX-Ray runtime test 12: numeric ALife story IDs',rt12)
assignfix=rt('assign_fix','alife_simulator::assign_story_id — numeric registry','patches/op22-native-assign-story-id.patch',status_note='Reject invalid/duplicate before switching offline. Erase previous owned key to avoid dangling aliases.')
switch=rt('assign_switch','Original +0x1f0: switch_offline (18064a810)','docs/CODEX_ASSIGN_STORY_ID.md',status_note='CSE_ALifeDynamicObject vftable 180c25a18, m_bOnline at +0xf4')
life=rt('assign_life','CALifeStoryRegistry: release and save/load',rt12,status_note='Duplicate on live bread leaves it online. Free key switches offline. After loading 32576 objects, 571 and 1900000571 restored, old key absent, release verified.')
chain12=rt('native_chain12','Ten native patches: exact source reconstruction','docs/NATIVE_PATCH_CHAIN_VERIFIED.json')
runtime12_edge(root,run12,'contains','Dev bin_ixray_storyassign with matching PDBs')
runtime12_edge(run12,chain12,'verified','10 incremental patches, 7 C++ files')
runtime12_edge(run12,assignfix,'verified','Actual aem_arny creation and ID 571')
runtime12_edge(assignfix,assignissue,'resolves','aem_manager:829 passed')
runtime12_edge(assignfix,assign,'implements','u16 object id and signed story id, void return')
runtime12_edge(assignfix,switch,'uses','Only for online objects after validation')
runtime12_edge(assignfix,field,'writes','Existing numeric u32 field, not script story ID')
runtime12_edge(assignfix,life,'tested_by','Isolated actor update, real ALife objects')
runtime12_edge(handoff,run12,'completed_by','See checkpoint 12 for scope and limits')
for k in (assign,assignissue,handoff):
 nodes[k].update(runtime_status='RESOLVED_RUNTIME_TEST_12',runtime_evidence=rt12)
nodes[assignissue]['status_note']='Resolved in test 12. Original missing export in test 11.'
nodes[handoff]['status_note']='Virtual call identified via original RTTI and assertion; see test 12.'
nodes[field].update(source_location='L68',status_note='Server u32 m_story_id with signed getter. STATE_Write/Read use u32.')
slot=rt('inventory_slots','P0 runtime: inventory_slots is nil','compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv',status_note='First runtime Lua error after Arena:update(), lookup of inventory_slots.DETECTOR_ARTS')
slot_call=rt('slot_call','bind_det_arts.script:49 inventory_slots.DETECTOR_ARTS','graphify-op22/op22-dev/gamedata/scripts/bind_det_arts.script',source_location='L49')
runtime12_edge(run12,slot,'observed','Clean new game after assign_story_id')
runtime12_edge(slot,slot_call,'observed_at','bind_actor:277 -> bind_det_arts:49')
# Test 13: actual detector slot, next original belt-immunity API.
rt13='docs/RUNTIME_TEST_13_DETECTOR_SLOT.json'
def runtime13_edge(a,b,how,why):
 n=len(links);edge(a,b,how,why)
 if len(links)>n:links[-1]['source_file']=rt13
run13=rt('detector_slot_test','IX-Ray runtime test 13: detector slot 8 -> 9',rt13,status_note='3 actual configs and live empty slot; mock positive/negative; equipped detector not tested')
slotfix=rt('detector_slot_fix','op22_compat.slots.DETECTOR_ARTS = 9','patches/op22-detector-slot.patch',status_note='OP numeric 8, D_SIMDET config slot 8, IX inventory_item.cpp +1 maps to DEVICE_SLOT 9; only 3 actual callsites')
runtime13_edge(root,run13,'contains','Retained Astra bin_ixray_storyassign');runtime13_edge(run13,slotfix,'verified','Actual configs and live slot lookup');runtime13_edge(slotfix,slot,'resolves','No missing inventory_slots for the three detector calls');runtime13_edge(slotfix,slot_call,'implements','Explicit central mapping; no blanket slot alias');nodes[slot]['runtime_status']='RESOLVED_RUNTIME_TEST_13_PARTIAL';nodes[slot]['runtime_evidence']=rt13
imm_api=next(k for k,n in nodes.items() if n['label']=='Lua API: get_immunities_from_belt');imm_call=next(k for k,n in nodes.items() if n['label']=='inventory.script: get_immunities_from_belt');imm_issue=rt('beltimm_issue','P0 runtime: get_immunities_from_belt()','compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv',status_note='inventory:269 during update200; OP sparse table sum 1 - immunity')
runtime13_edge(run13,imm_issue,'observed','Missing method after detector update succeeded');runtime13_edge(imm_issue,imm_api,'confirms','Previously static candidate');runtime13_edge(imm_issue,imm_call,'observed_at','inventory:269');nodes[imm_api]['runtime_status']='P0_confirmed_missing_belt_immunities';nodes[imm_api]['runtime_evidence']=rt13
imm_fix=rt('beltimm_fix','game_object: get_immunities_from_belt / get_immunities','patches/op22-native-belt-immunities.patch',status_note='Original 1805de750/180052d50/1805deb20; sparse actual 1-immunity; explicit OP enum translation, no gameplay formula modification')
runtime13_edge(imm_issue,imm_fix,'candidate_fix','Paired tables use same real coefficients, native build and runtime testing')
# Test 14/15: empty belt, confirmed third slot, next movement integration handoff.
rt14='docs/RUNTIME_TEST_14_BELT_IMMUNITIES.json';rt15='docs/RUNTIME_TEST_15_BELT_SLOTS.json'
def runtime15_edge(a,b,how,why):
 n=len(links);edge(a,b,how,why)
 if len(links)>n:links[-1]['source_file']=rt15
run14=rt('beltimm_initial_test','IX-Ray runtime test 14: empty belt, probe flaw',rt14,status_note='First probe used absent is_artefact; many errors were diagnostic only. Real subsequent error SHOTGUN')
run15=rt('beltimm_slots_test','IX-Ray runtime test 15: update200 reaches hunger',rt15,status_note='Corrected probe; actual empty belt and SHOTGUN no longer block; real equipped artefact values not tested')
runtime15_edge(root,run14,'contains','Separate bin_ixray_beltimm, matching PDB');runtime15_edge(root,run15,'contains','Same bin with shotgun slot Lua patch');runtime15_edge(run15,imm_fix,'verified','Empty real belt table; no missing method; nonempty test pending');runtime15_edge(imm_fix,imm_issue,'resolves','Previous get_immunities_from_belt absent no longer occurs');runtime15_edge(imm_fix,imm_api,'implements','Actual sparse table');nodes[imm_api]['runtime_status']='RESOLVED_RUNTIME_TEST_15_PARTIAL';nodes[imm_api]['runtime_evidence']=rt15
shot=rt('shotgun_slot','P0 runtime: inventory_slots.SHOTGUN','compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv',status_note='Actual inventory:148 nil; mapped OP LTX 13 -> IX runtime 14; equip/UI pending (IX POWER_BANK_SLOT)')
shot_fix=rt('shotgun_slot_fix','op22_compat.slots.SHOTGUN=14','patches/op22-shotgun-slot.patch',status_note='15 references across 5 scripts; known config number, no actual UI/activation claim')
runtime15_edge(run14,shot,'observed','Actual failure after immunity call');runtime15_edge(run15,shot_fix,'verified','Missing inventory_slots.SHOTGUN absent in clean corrected probe');runtime15_edge(shot_fix,shot,'resolves','update200 proceeded to hunger');nodes[shot]['runtime_status']='RESOLVED_RUNTIME_TEST_15_PARTIAL';nodes[shot]['runtime_evidence']=rt15
move_api=next(k for k,n in nodes.items() if n['label']=='Lua API: set_actor_movement_restriction');move_call=next((k for k,n in nodes.items() if n['label']=='hunger.script: set_actor_movement_restriction'),None)
if not move_call:move_call=rt('move_call','hunger.script:74 set_actor_movement_restriction','compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv')
move=rt('movement','P0 complex: set_actor_movement_restriction / EActorMovementRestrictions','compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv',status_note='Original mask and three direct bit checks proven, bit 8 and lifecycle need verification; affects movement paths')
runtime15_edge(run15,move,'observed','Actual missing method during update200');runtime15_edge(move,move_api,'confirms','Previously static candidate');runtime15_edge(move,move_call,'observed_at','hunger:74');nodes[move_api]['runtime_status']='P0_confirmed_complex_movement_restriction';nodes[move_api]['runtime_evidence']=rt15
move_handoff=rt('movement_handoff','Astra High: actor movement mask semantics','docs/CODEX_ACTOR_MOVEMENT_RESTRICTION.md',status_note='Original 180772370, 180809470, 180809650, 18080a260; avoid cumulative sprint counter; real movement tests')
runtime15_edge(move,move_handoff,'handoff','Complex actor behavior; exact jump/sprint/walk predicates and reset')
# Test 16: OP movement restrictions and the first subsequent clean error.
rt16='docs/RUNTIME_TEST_16_MOVEMENT.json'
def runtime16_edge(a,b,how,why):
 n=len(links)
 edge(a,b,how,why)
 if len(links)>n:links[-1]['source_file']=rt16
run16=rt('movement_test','IX-Ray runtime test 16: actor movement',rt16,status_note='Clean new game passes hunger update200. See separate control and save probes for coverage.')
movefix=rt('movement_fix','game_object::set_actor_movement_restriction — transient mask','patches/op22-native-movement-restriction.patch',status_note='CActorCondition u32, independent of the counted GEG_PLAYER_DISABLE_SPRINT lock')
moveenum=rt('movement_enum','EActorMovementRestrictions: 0 / 1 / 2 / 4 / 8','docs/CODEX_ACTOR_MOVEMENT_RESTRICTION.md',status_note='Jump, sprint, inverted mcAccel. No bit 8 check found in CanMove or its virtual condition calls.')
movementcontrols=rt('movement_controls','CActor::g_cl_CheckControls — jump, sprint, walk','graphify-op22/ixray-source/src/xrGame/Actor_Movement.cpp',source_location='L166')
chain16=rt('native_chain16','Twelve native patches: exact source reconstruction','docs/NATIVE_PATCH_CHAIN_VERIFIED.json')
runtime16_edge(root,run16,'contains','Separate dev bin_ixray_movement and five matching PDBs')
runtime16_edge(run16,chain16,'verified','12 patches in 11 source files')
runtime16_edge(run16,movefix,'verified','Real hunger call, game_object receiver')
runtime16_edge(movefix,move,'resolves','hunger:74 completed')
runtime16_edge(movefix,move_api,'implements','Replace rather than accumulate, non-actor diagnostic')
runtime16_edge(movefix,moveenum,'exports','Exact OP values')
runtime16_edge(movefix,movementcontrols,'implements','Requested jump and sprint, real mcAccel before speed calculation')
runtime16_edge(move_handoff,run16,'completed_by','See scope in checkpoint 16')
for k in (move,move_api,move_handoff):
 nodes[k].update(runtime_status='RESOLVED_RUNTIME_TEST_16',runtime_evidence=rt16)
nodes[move]['status_note']='Test 15 failure resolved. Mask and bit 8 investigation in checkpoint 16.'
wnd_api=next(k for k,n in nodes.items() if n['label']=='Lua API: get_mainwnd')
wnd_call=next(k for k,n in nodes.items() if n['label']=='sleepless.script: get_mainwnd')
wnd=rt('get_mainwnd','P0 runtime: get_mainwnd is nil','compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv',status_note='First failure in clean new game during update2m, after hunger')
runtime16_edge(run16,wnd,'observed','Missing global get_mainwnd in clean run')
runtime16_edge(wnd,wnd_api,'confirms','Previously static candidate, now observed')
runtime16_edge(wnd,wnd_call,'observed_at','bind_actor:347 -> update2m:447 -> sleepless:57')
nodes[wnd_api].update(runtime_status='P0_confirmed_missing_get_mainwnd',runtime_evidence=rt16)
# Test 17: real HUD icons with non-owning Lua windows, then two confirmed failures.
rt17='docs/RUNTIME_TEST_17_HUD_ICONS.json'
def runtime17_edge(a,b,how,why):
 n=len(links);edge(a,b,how,why)
 if len(links)>n:links[-1]['source_file']=rt17
run17=rt('hud_test','IX-Ray runtime test 17: real HUD icon lifecycle',rt17,status_note='First update done; real HUD Add/Remove idempotence and reuse; visual texture still pending')
hudfix=rt('hud_native','get_mainwnd / GetIconsView - native main window','patches/op22-native-hud-icons.patch',status_note='Original mainwnd pointer; native CUIMainIngameWnd.m_UIIcons, existing ActorMenu.get_maingame')
hudlua=rt('hud_lua','op22_compat.show_hud_icon / hide_hud_icon','patches/op22-hud-icons.patch',status_note='8 original view accesses; non-owning AddWindow(false), HasWindow guard, real membership and safe removal')
icons_api=next(k for k,n in nodes.items() if n['label']=='Lua API: GetIconsView')
runtime17_edge(root,run17,'contains','Separate bin_ixray_hudicons');runtime17_edge(run17,hudfix,'verified','Actual native view matches ActorMenu alias');runtime17_edge(run17,hudlua,'verified','Repeated add/remove and reattach live widget');runtime17_edge(hudfix,wnd,'resolves','Previous global nil absent');runtime17_edge(hudfix,wnd_api,'implements','Actual main window');runtime17_edge(hudfix,icons_api,'implements','Actual native CUIScrollView');runtime17_edge(hudlua,hudfix,'uses','Existing native view, no artificial widget');nodes[wnd_api]['runtime_status']='RESOLVED_RUNTIME_TEST_17_PARTIAL';nodes[icons_api]['runtime_status']='RESOLVED_RUNTIME_TEST_17_PARTIAL';nodes[wnd_api]['runtime_evidence']=rt17;nodes[icons_api]['runtime_evidence']=rt17
bio=rt('biodev','P0 runtime: inventory_slots.BIODEV','compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv',status_note='biodetector:313, original 14 -> IX runtime 15; NVG_SLOT semantics/UI unverified')
bio_call=rt('biodev_call','biodetector.script:313 inventory_slots.BIODEV','graphify-op22/op22-dev/gamedata/scripts/biodetector.script',source_location='L313')
biofix=rt('biodev_fix','op22_compat.slots.BIODEV=15','patches/op22-biodev-slot.patch',status_note='3 actual references, runtime pending')
addon_api=next(k for k,n in nodes.items() if n['label']=='Lua API: has_scope');addon_call=next(k for k,n in nodes.items() if n['label']=='rx_wmgr.script: has_scope');addon=rt('addon','P0 runtime: game_object.has_scope','compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv',status_note='Real NPC update after HUD; formerly isolated observation in test 12')
addonfix=rt('addon_fix','has_scope / has_silencer / has_grenadelauncher - native aliases','patches/op22-native-addon-query.patch',status_note='Existing IX checks match OP permanent or attached addon semantics; no behavior change')
runtime17_edge(run17,bio,'observed','Missing BIODEV in periodic update');runtime17_edge(bio,bio_call,'observed_at','biodetector:313');runtime17_edge(bio,biofix,'candidate_fix','Actual LTX slot+1 mapping');runtime17_edge(run17,addon,'observed','NPC update actually reproduces has_scope');runtime17_edge(addon,addon_api,'confirms','Previously isolated observation');runtime17_edge(addon,addon_call,'observed_at','rx_wmgr:654');runtime17_edge(addon,addonfix,'candidate_fix','Original and current semantics coincide');nodes[addon_api]['runtime_status']='P0_confirmed_missing_has_scope';nodes[addon_api]['runtime_evidence']=rt17
# Test 18: actual BIODEV config and NPC aliases; no Lua errors, native HUD resource blocker.
rt18='docs/RUNTIME_TEST_18_BIODEV_ADDON.json'
def runtime18_edge(a,b,how,why):
 n=len(links);edge(a,b,how,why)
 if len(links)>n:links[-1]['source_file']=rt18
run18=rt('biodev_addon_test','IX-Ray runtime test 18: 0 Lua errors / 0 DLTX',rt18,status_note='First update complete, live BIODEV empty and NPC addon queries verified; native OGF failure after that')
runtime18_edge(root,run18,'contains','Separate bin_ixray_addonquery with matching PDB');runtime18_edge(run18,biofix,'verified','Three real loaded configs, live slot 15');runtime18_edge(biofix,bio,'resolves','Previous nil global absent');nodes[bio]['runtime_status']='RESOLVED_RUNTIME_TEST_18_PARTIAL';nodes[bio]['runtime_evidence']=rt18
runtime18_edge(run18,addonfix,'verified','Actual NPC three module combinations match existing IX methods');runtime18_edge(addonfix,addon,'resolves','Previous has_scope failure absent');runtime18_edge(addonfix,addon_api,'implements','Original alias, same underlying methods');nodes[addon_api]['runtime_status']='RESOLVED_RUNTIME_TEST_18';nodes[addon_api]['runtime_evidence']=rt18
for label in ('Lua API: has_silencer','Lua API: has_grenadelauncher'):
 n=next((k for k,v in nodes.items() if v['label']==label),None)
 if n:runtime18_edge(addonfix,n,'implements','Exact original query contract');nodes[n]['runtime_status']='RESOLVED_RUNTIME_TEST_18';nodes[n]['runtime_evidence']=rt18
motion_issue=rt('motion_issue','P0 resource: ak74_stick_noz absent from OGF','compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv',status_note='Native fatal player_hud_motion_container::load_default_motions:309; no Luo errors')
motion_cfg=rt('motion_cfg','wpn_aks74m_hud: anim_attack','graphify-op22/op22-dev/gamedata/configs/weapons/w_aks74m.ltx',source_location='L189',status_note='Optional alias absent; 26 other aliases exist')
motion_model=rt('motion_model','wpn_ak74m_hud.ogf (aks74): 19 actual cycles','patches/HUD_MOTION_CONFIG.json',status_note='Actual OGF chunk 0xE parsed; original mesh unchanged')
motion_fix=rt('motion_fix','wpn_aks74m_hud: disable only absent optional alias','patches/op22-hud-motion-config.patch',status_note='No invented motion; no global assertion suppression; runtime pending')
runtime18_edge(run18,motion_issue,'observed','Native assertion after first update');runtime18_edge(motion_issue,motion_cfg,'observed_at','Actual LTX');runtime18_edge(motion_cfg,motion_model,'refers_to','Actual visual model, 19 motions');runtime18_edge(motion_issue,motion_fix,'candidate_fix','Only optional invalid alias commented')
# Test 19: exact OGF compatibility; actual first normal update; next native INI setter.
rt19='docs/RUNTIME_TEST_19_HUD_MOTION.json'
def runtime19_edge(a,b,how,why):
 n=len(links);edge(a,b,how,why)
 if len(links)>n:links[-1]['source_file']=rt19
run19=rt('motion_test','IX-Ray runtime test 19: first complete normal actor update',rt19,status_note='Missing OGF cycle no longer fatal; one normal update completed; next respawn set_ini_lua_string')
runtime19_edge(root,run19,'contains','Same bin_ixray_addonquery with exact config patch');runtime19_edge(run19,motion_fix,'verified','Actual motion fatal absent');runtime19_edge(motion_fix,motion_issue,'resolves','Only absent optional animation alias removed');nodes[motion_issue]['runtime_status']='RESOLVED_RUNTIME_TEST_19';nodes[motion_issue]['runtime_evidence']=rt19
ini_api=next(k for k,n in nodes.items() if n['label']=='Lua API: set_ini_lua_string');ini_call=next((k for k,n in nodes.items() if n['label']=='amk_mod.script: set_ini_lua_string'),None)
if not ini_call:ini_call=rt('ini_call','amk_mod.script:2479 set_ini_lua_string','compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv')
ini_issue=rt('ini_issue','P0 runtime: cse_abstract::set_ini_lua_string','compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv',status_note='16 repeats of actual missing method during creature respawn; 488 static calls now confirmed runtime')
inifix=rt('ini_fix','cse_abstract::set_ini_lua_string - actual custom data & cache','patches/op22-native-set-ini-lua-string.patch',status_note='Original 1809a2b60 length <=4096, replace stored data and reset cache; rejected input unchanged. Built, runtime pending.')
runtime19_edge(run19,ini_issue,'observed','Missing method during respawn after normal update');runtime19_edge(ini_issue,ini_api,'confirms','Previously static candidate');runtime19_edge(ini_issue,ini_call,'observed_at','amk_mod:2479');runtime19_edge(ini_issue,inifix,'candidate_fix','Original actual cache/serialized custom_data contract');nodes[ini_api]['runtime_status']='P0_confirmed_missing_set_ini_lua_string';nodes[ini_api]['runtime_evidence']=rt19
# Test 20: real INI setter and server visual owner mismatch.
rt20='docs/RUNTIME_TEST_20_INI_STRING.json'
def runtime20_edge(a,b,how,why):
 n=len(links);edge(a,b,how,why)
 if len(links)>n:links[-1]['source_file']=rt20
run20=rt('ini_test','IX-Ray runtime test 20: custom data and cache verified',rt20,status_note='4096 accepted; 4097 rejected; real rat respawn; 100 actor update entries, not completed; save/load pending')
runtime20_edge(root,run20,'contains','Actual bin_ixray_inistring');runtime20_edge(run20,inifix,'verified','Live respawn and boundary/cache probe');runtime20_edge(inifix,ini_issue,'resolves','Previous missing method absent');runtime20_edge(inifix,ini_api,'implements','Original actual string and cache contract');nodes[inifix]['status_note']='Actual runtime verified; save/load untested';nodes[ini_api]['runtime_status']='RESOLVED_RUNTIME_TEST_20';nodes[ini_api]['runtime_evidence']=rt20
vis_api=next(k for k,n in nodes.items() if n['label']=='Lua API: get_visual_name');vis_call=next(k for k,n in nodes.items() if n['label']=='death_manager.script: get_visual_name');vis_issue=rt('visual_issue','P0 runtime: cse_alife_dynamic_object_visual::get_visual_name','compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv',status_note='2 errors at death_manager:434; actual server owner mismatch');vis_fix=rt('visual_fix','CSE_ALifeDynamicObjectVisual::get_visual_name','patches/op22-native-visual-name.patch',status_note='Original shared_str read; IX CSE_Visual::get_visual, runtime pending');runtime20_edge(run20,vis_issue,'observed','Actual NPC death_manager');runtime20_edge(vis_issue,vis_call,'observed_at','death_manager:434');runtime20_edge(vis_issue,vis_api,'confirms','Server owner mismatch');runtime20_edge(vis_issue,vis_fix,'candidate_fix','Native server alias, no client changes');nodes[vis_api]['runtime_status']='P0_confirmed_server_owner_mismatch';nodes[vis_api]['runtime_evidence']=rt20
# Test 21: server visual name and actual INI table pair.
rt21='docs/RUNTIME_TEST_21_VISUAL_NAME.json'
def runtime21_edge(a,b,how,why):
 n=len(links);edge(a,b,how,why)
 if len(links)>n:links[-1]['source_file']=rt21
run21=rt('visual_test','IX-Ray runtime test 21: 100 completed actor updates',rt21,status_note='Actual NPC server/client visual identical; probe restored; next INI table getter')
runtime21_edge(root,run21,'contains','Actual bin_ixray_visualname');runtime21_edge(run21,vis_fix,'verified','Live NPC full path matched client');runtime21_edge(vis_fix,vis_issue,'resolves','Previous missing method absent');runtime21_edge(vis_fix,vis_api,'implements','Original server shared string');nodes[vis_api]['runtime_status']='RESOLVED_RUNTIME_TEST_21';nodes[vis_api]['runtime_evidence']=rt21
it_api=next(k for k,n in nodes.items() if n['label']=='Lua API: get_ini_lua_table');it_set=next(k for k,n in nodes.items() if n['label']=='Lua API: set_ini_lua_table');it_call=next(k for k,n in nodes.items() if n['label']=='death_manager.script: get_ini_lua_table');it_issue=rt('ini_table_issue','P0 runtime: cse_abstract::get_ini_lua_table','compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv',status_note='2 errors at death_manager:757 start_rotting; matching setter used in next branch');it_fix=rt('ini_table_fix','CSE_Abstract::get/set_ini_lua_table - actual INI data','patches/op22-native-ini-table.patch',status_note='Original two-level string table; writer uses INI setter; runtime pending');runtime21_edge(run21,it_issue,'observed','NPC corpse initialization');runtime21_edge(it_issue,it_call,'observed_at','death_manager:757');runtime21_edge(it_issue,it_api,'confirms','Actual missing getter');runtime21_edge(it_issue,it_set,'requires','Paired writer in same real branch');runtime21_edge(it_issue,it_fix,'candidate_fix','Native INI conversion');runtime21_edge(it_fix,inifix,'depends_on','Actual serialized INI data/cache');nodes[it_api]['runtime_status']='P0_confirmed_missing';nodes[it_api]['runtime_evidence']=rt21
# Test 22: actual INI table round-trip; virtual NPC loot method.
rt22='docs/RUNTIME_TEST_22_INI_TABLE.json'
def runtime22_edge(a,b,how,why):
 n=len(links);edge(a,b,how,why)
 if len(links)>n:links[-1]['source_file']=rt22
run22=rt('ini_table_test','IX-Ray runtime test 22: INI table round-trip and four NPCs',rt22,status_note='Actual fresh string table, bool/numeric/key conversion, cache and clear; 100 completed updates; save/load pending')
runtime22_edge(root,run22,'contains','Actual bin_ixray_initab');runtime22_edge(run22,it_fix,'verified','Live offline entity and 4 NPC getters');runtime22_edge(it_fix,it_issue,'resolves','Previous missing getter absent');runtime22_edge(it_fix,it_api,'implements','Original parsed string table');runtime22_edge(it_fix,it_set,'implements','Original INI writer');nodes[it_api]['runtime_status']='RESOLVED_RUNTIME_TEST_22';nodes[it_api]['runtime_evidence']=rt22;nodes[it_set]['runtime_status']='RESOLVED_RUNTIME_TEST_22';nodes[it_set]['runtime_evidence']=rt22
loot_api=next(k for k,n in nodes.items() if n['label']=='Lua API: full_unload_weapon');loot_call=next(k for k,n in nodes.items() if n['label']=='death_manager.script: full_unload_weapon');loot_issue=rt('loot_issue','P0 runtime: game_object::full_unload_weapon','compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv',status_note='2 errors at death_manager:379; virtual NPC loot processing');loot_fix=rt('loot_fix','game_object::full_unload_weapon - NPC inventory bridge','patches/op22-native-npc-loot-unload.patch',status_note='Original simulated inventory behavior restored using existing IX operations; runtime pending');runtime22_edge(run22,loot_issue,'observed','NPC drop processing');runtime22_edge(loot_issue,loot_call,'observed_at','death_manager:379');runtime22_edge(loot_issue,loot_api,'confirms','Actual missing Lua method');runtime22_edge(loot_issue,loot_fix,'candidate_fix','Existing game inventory operations');nodes[loot_api]['runtime_status']='P0_confirmed_missing';nodes[loot_api]['runtime_evidence']=rt22
# Test 23: actual NPC loot callback; next read-only flag getter.
rt23='docs/RUNTIME_TEST_23_NPC_LOOT.json'
def runtime23_edge(a,b,how,why):
 n=len(links);edge(a,b,how,why)
 if len(links)>n:links[-1]['source_file']=rt23
run23=rt('loot_test','IX-Ray runtime test 23: actual NPC loot callback returned',rt23,status_note='100 completed updates; previous missing method absent; alternate option/banks not separately tested')
runtime23_edge(root,run23,'contains','Actual bin_ixray_npcloot');runtime23_edge(run23,loot_fix,'verified','Live NPC callback returned');runtime23_edge(loot_fix,loot_issue,'resolves','Previous missing method absent');runtime23_edge(loot_fix,loot_api,'implements','Original inventory bridge');nodes[loot_api]['runtime_status']='RESOLVED_RUNTIME_TEST_23_PARTIAL';nodes[loot_api]['runtime_evidence']=rt23
as_api=next(k for k,n in nodes.items() if n['label']=='Lua API: get_addon_state');as_call=next(k for k,n in nodes.items() if n['label']=='rx_utils.script: get_addon_state');as_issue=rt('addon_state_issue','P0 runtime: game_object::get_addon_state','compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv',status_note='4 errors at rx_utils:328, actual NPC AI evaluator');as_fix=rt('addon_state_fix','game_object::get_addon_state - actual raw byte','patches/op22-native-addon-state.patch',status_note='Read-only actual byte, original masks match; runtime pending');runtime23_edge(run23,as_issue,'observed','NPC AI evaluator');runtime23_edge(as_issue,as_call,'observed_at','rx_utils:328');runtime23_edge(as_issue,as_api,'confirms','Actual missing Lua method');runtime23_edge(as_issue,as_fix,'candidate_fix','Existing read-only native getter');nodes[as_api]['runtime_status']='P0_confirmed_missing';nodes[as_api]['runtime_evidence']=rt23
# Test 24: actual addon getter and 2000 completed updates; monster ruck.
rt24='docs/RUNTIME_TEST_24_ADDON_STATE.json'
def runtime24_edge(a,b,how,why):
 n=len(links);edge(a,b,how,why)
 if len(links)>n:links[-1]['source_file']=rt24
run24=rt('addon_state_test','IX-Ray runtime test 24: 2000 completed actor updates',rt24,status_note='5 actual NPC getter calls; zero flag observed; next periodic monster cleanup; no stable game claim')
runtime24_edge(root,run24,'contains','Actual bin_ixray_addonstate');runtime24_edge(run24,as_fix,'verified','Actual NPC calls returned valid raw flag');runtime24_edge(as_fix,as_issue,'resolves','Previous missing method absent');runtime24_edge(as_fix,as_api,'implements','Original raw byte');nodes[as_api]['runtime_status']='RESOLVED_RUNTIME_TEST_24_PARTIAL';nodes[as_api]['runtime_evidence']=rt24
ruck_api=next(k for k,n in nodes.items() if n['label']=='Lua API: is_empty_ruck');ruck_call=next(k for k,n in nodes.items() if n['label']=='bind_monster.script: is_empty_ruck');ruck_issue=rt('ruck_issue','P0 runtime: game_object::is_empty_ruck','compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv',status_note='2 errors at bind_monster:418 during periodic creature cleanup');ruck_fix=rt('ruck_fix','game_object::is_empty_ruck - actual ruck vector','patches/op22-native-empty-ruck.patch',status_note='Original actual ruck vector emptiness; runtime pending');runtime24_edge(run24,ruck_issue,'observed','Periodic monster callback');runtime24_edge(ruck_issue,ruck_call,'observed_at','bind_monster:418');runtime24_edge(ruck_issue,ruck_api,'confirms','Actual missing Lua method');runtime24_edge(ruck_issue,ruck_fix,'candidate_fix','Existing inventory container');nodes[ruck_api]['runtime_status']='P0_confirmed_missing';nodes[ruck_api]['runtime_evidence']=rt24
# Test 25: earlier inventory functor<bool> exception; exact Lua return contract.
rt25='docs/RUNTIME_TEST_25_INVENTORY_CALLBACK.json'
def runtime25_edge(a,b,how,why):
 n=len(links);edge(a,b,how,why)
 if len(links)>n:links[-1]['source_file']=rt25
run25=rt('ruck_first_test','IX-Ray runtime test 25: early inventory C++ exception',rt25,status_note='Built is_empty_ruck, actual probe not reached; 100 completed updates; StopOnFatal captured stack at 43.3s')
inv_issue=rt('inventory_bool_issue','P0 runtime: IterateInventory callback C++ exception','compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv',status_note='Luabind functor<bool> in real NPC inventory; wrapper omitted bool. Runtime causality pending')
inv_fix=rt('inventory_bool_fix','op22_compat.each_item - explicit false return','patches/op22-each-item-bool.patch',status_note='Lua 5.1 mock fails before passes after; no errors swallowed')
runtime25_edge(root,run25,'contains','Actual bin_ixray_emptyruck');runtime25_edge(run25,inv_issue,'observed','Actual exception in bool callback');runtime25_edge(inv_issue,inv_fix,'candidate_fix','Explicit false to continue all items');runtime25_edge(run25,ruck_fix,'build_verified','Runtime monster probe not reached');nodes[ruck_fix]['status_note']='Built; actual monster probe pending due earlier inventory callback exception'
# Test 26: dedicated GBOX factory class, real storage, and unresolved intermittent callback.
rt26='docs/RUNTIME_TEST_26_GBOX_CLASS_GAP.json'
def runtime26_edge(a,b,how,why):
 n=len(links);edge(a,b,how,why)
 if len(links)>n:links[-1]['source_file']=rt26
run26=rt('gbox_gap_test','IX-Ray runtime test 26: missing CL_GBOX at trader',rt26,status_note='117.2 seconds until native factory failure; earlier callback exception did not recur')
gbox_issue=rt('gbox_issue','P0 runtime: CL_GBOX server/client class missing','compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv',status_note='arc_art_box_8basic trader supply; original factory ID 434c5f47424f5820 game_box')
gbox_config=rt('gbox_cfg','arc_art_box_8basic / container_basic: CL_GBOX','graphify-op22/op22-dev/gamedata/configs/misc/arc.ltx',source_location='L2')
gbox_charge=rt('gbox_charger','portable_charger: CL_GBOX','graphify-op22/op22-dev/gamedata/configs/misc/portable_charger.ltx',source_location='L2')
gbox_fix=rt('gbox_fix','CGBox / CSE_ALifeItemGameBox - actual persistent payload','patches/op22-native-gbox.patch',status_note='Original state u32 length plus opaque bytes, two Lua classes and exact game_box factory; build verified, runtime pending')
runtime26_edge(root,run26,'contains','Actual bin_ixray_emptyruck');runtime26_edge(run26,gbox_issue,'observed','Trader actual class factory fatal');runtime26_edge(gbox_issue,gbox_config,'observed_at','Actual configured class');runtime26_edge(gbox_issue,gbox_charge,'affects','Same configured class');runtime26_edge(gbox_issue,gbox_fix,'candidate_fix','Dedicated classes and original packet state');nodes[inv_issue]['status_note']='Same C++ exception reproduced after bool fix, then did not recur during trace run; unresolved intermittent';nodes[inv_fix]['status_note']='Correct independently verified bool contract, not sufficient to resolve exception'
for label in ('Lua API: get_gbox','Lua API: get_user_data','Lua API: set_user_data'):
 n=next((k for k,v in nodes.items() if v['label']==label),None)
 if n:runtime26_edge(gbox_fix,n,'implements','Original dedicated GBOX server/client owner')
# Test 28: actual GBOX binder and proven uninitialized NET_Packet length.
rt28='docs/RUNTIME_TEST_28_NET_PACKET_INIT.json'
def runtime28_edge(a,b,how,why):
 n=len(links);edge(a,b,how,why)
 if len(links)>n:links[-1]['source_file']=rt28
run28=rt('gbox_packet_test','IX-Ray runtime test 28: real GBOX, garbage packet length',rt28,status_note='Actual binder PushItem/save, fresh size 55 and payload 266; malformed values; probes restored')
packet_issue=rt('packet_init_issue','P0 runtime: NET_Packet::B.count uninitialized','compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv',status_note='Fresh net_packet() w_tell=55; GBOX payload 266 vs 18. Actual constructor omission.')
packet_fix=rt('packet_init_fix','NET_Packet constructor - initialize B.count=0','patches/op22-native-net-packet-init.patch',status_note='Exact initialization only; recompilation pending')
runtime28_edge(root,run28,'contains','Actual bin_ixray_gbox');runtime28_edge(run28,gbox_fix,'partially_verified','Actual class/binder creation and save reached');runtime28_edge(run28,packet_issue,'observed','Real garbage packet length and values');runtime28_edge(packet_issue,packet_fix,'candidate_fix','Initialize omitted count');runtime28_edge(gbox_fix,packet_issue,'depends_on','Correct opaque payload length');nodes[gbox_fix]['status_note']='Built; actual class/binder construction passed, data readback invalid due packet count bug; save/load pending'
# Test 29: actual GBOX binder and packet fix verified, intermittent callback remains.
rt29='docs/RUNTIME_TEST_29_GBOX_PACKET_VERIFIED.json'
def runtime29_edge(a,b,how,why):
 n=len(links);edge(a,b,how,why)
 if len(links)>n:links[-1]['source_file']=rt29
run29=rt('gbox_verified_test','IX-Ray runtime test 29: actual GBOX exact 18-byte payload',rt29,status_note='16 fresh packets zero, real binder writes 18 bytes exact contents, clear verified; save/load pending')
runtime29_edge(root,run29,'contains','Actual bin_ixray_packetinit');runtime29_edge(run29,gbox_fix,'verified','Actual client binder and authoritative server payload');runtime29_edge(gbox_fix,gbox_issue,'resolves','Original class and real payload now working; save/load pending');runtime29_edge(run29,packet_fix,'verified','Fresh count 0 and exact 18 bytes');runtime29_edge(packet_fix,packet_issue,'resolves','Original corrupt packet size absent');runtime29_edge(run29,inv_issue,'reproduced','Earlier C++ exception remains; exact action trace underway');nodes[gbox_fix]['runtime_status']='RESOLVED_RUNTIME_TEST_29_PARTIAL';nodes[packet_fix]['runtime_status']='RESOLVED_RUNTIME_TEST_29';nodes[inv_issue]['status_note']='Same NPC inventory callback error recurred after GBOX success; actual action trace pending'
# Test 30: actual missing fourth alife.object overload inside NPC inventory.
rt30='docs/RUNTIME_TEST_30_ALIFE_OBJECT_CLIENT_GAP.json'
def runtime30_edge(a,b,how,why):
 n=len(links);edge(a,b,how,why)
 if len(links)>n:links[-1]['source_file']=rt30
run30=rt('alife_client_gap_test','IX-Ray runtime test 30: inventory exception localized',rt30,status_note='Actual NPC trace before release(server_object(rel_item)); ID path worked earlier')
client_issue=rt('alife_client_issue','P0 runtime: alife_simulator::object(game_object)','compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv',status_note='Original fourth overload 180647d60, missing in IX; game_object pointer to ID lookup')
client_fix=rt('alife_client_fix','alife_simulator::object - original client overload','patches/op22-native-alife-object-client.patch',status_note='Exact registry ID, true/no_assert; leaves existing 3 overloads unchanged')
client_call=rt('alife_client_call','death_manager.script:384 release(server_object(rel_item))','graphify-op22/op22-dev/gamedata/scripts/death_manager.script',source_location='L384')
runtime30_edge(root,run30,'contains','Actual bin_ixray_packetinit');runtime30_edge(run30,client_issue,'observed','Per-operation trace');runtime30_edge(inv_issue,client_issue,'localizes_to','Exact missing overload, not bool return');runtime30_edge(client_issue,client_call,'observed_at','Actual release call');runtime30_edge(client_issue,client_fix,'candidate_fix','Original client object overload');nodes[inv_issue]['status_note']='Localized to death_manager:384, missing alife.object(client) overload; runtime retest pending'
# Test 31: 5000 normal updates, zero Lua errors, map resource next.
rt31='docs/RUNTIME_TEST_31_ALIFE_CLIENT_VERIFIED.json'
def runtime31_edge(a,b,how,why):
 n=len(links);edge(a,b,how,why)
 if len(links)>n:links[-1]['source_file']=rt31
run31=rt('alife_client_test','IX-Ray runtime test 31: 5000 completed updates, zero Lua errors',rt31,status_note='Actual actor ID and NPC release verified, 3 empty rucks match iteration; native map spot missing')
map_issue=rt('map_spot_issue','P0 resource: deadbody_monster_location XML spot','compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv',status_note='Native CMapLocation::LoadSpot fatal from PDA scheduler after 5000 updates')
runtime31_edge(root,run31,'contains','Actual bin_ixray_alifeclient');runtime31_edge(run31,client_fix,'verified','Actual actor ID matches; NPC release returned');runtime31_edge(client_fix,client_issue,'resolves','Original missing overload absent');runtime31_edge(client_fix,inv_issue,'resolves','Actual inventory callback passed');runtime31_edge(run31,ruck_fix,'verified','Three real empty ruck cases match iteration');runtime31_edge(ruck_fix,ruck_issue,'resolves','Previous missing method absent, nonempty pending');runtime31_edge(run31,map_issue,'observed','Native missing XML spot');nodes[ruck_api]['runtime_status']='RESOLVED_RUNTIME_TEST_31_PARTIAL';nodes[ruck_api]['runtime_evidence']=rt31;nodes[inv_issue]['status_note']='Resolved by original client overload; 5000 updates and zero Lua errors'
# Test 33: real save/load deserialization; map fix, key aliases and GBOX offline registry.
rt33='docs/RUNTIME_TEST_33_GBOX_INI_LOAD_BLOCKED.json'
def runtime33_edge(a,b,how,why):
 n=len(links);edge(a,b,how,why)
 if len(links)>n:links[-1]['source_file']=rt33
run33=rt('gbox_save_reload_test','IX-Ray runtime test 33: 32724 objects saved and reloaded',rt33,status_note='Actual save & object deserialization; key table index nil after sync; GBOX readback not reached')
map_fix=rt('map_spot_fix','deadbody_monster_location - exact stock XML nodes','patches/op22-map-monster-spot.patch',status_note='Two stock nodes; existing same SVG and atlas; OP markers untouched; runtime pending')
key_issue=rt('dik_alt_issue','P0 runtime: DIK_keys.DIK_LALT / DIK_RALT','compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv',status_note='Actual load key_handlers table index nil, only two of 40 used names missing')
key_fix=rt('dik_alt_fix','DIK_LALT/RALT - SDL aliases','patches/op22-native-dik-alt.patch',status_note='Exact existing SDL Alt scan codes; runtime pending')
offline_fix=rt('gbox_offline_fix','CGBox resolve persistent ALife registry','patches/op22-native-gbox-offline-registry.patch',status_note='Original registry lookup and same ID across offline; no shadow data. Runtime pending.')
nv_issue=rt('nv_bad_issue','P0 resource: D_NVP / nv_bad incorrect class binding','compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv',status_note='Actual CPda::Load requires radius for non-PDA section; resource agent investigating exact class')
runtime33_edge(root,run33,'contains','Actual save and load via bin_ixray_alifeclient');runtime33_edge(run33,key_issue,'observed','Missing Lua Alt enum');runtime33_edge(key_issue,key_fix,'candidate_fix','Existing SDL aliases');runtime33_edge(map_fix,map_issue,'candidate_fix','Exact native stock XML nodes');runtime33_edge(gbox_fix,offline_fix,'extends','Original registry lookup during offline net_destroy');runtime33_edge(run33,nv_issue,'observed_in_save_run','Native nv_bad failure after successful save')
# Independent five-agent verified review (not all candidates are runtime faults).
parallel_doc='compatibility-audit/PARALLEL_REVIEW_01.md'
def parallel_edge(a,b,how,why):
 n=len(links);edge(a,b,how,why)
 if len(links)>n:links[-1]['source_file']=parallel_doc
parallel_review=rt('parallel_review_01','Independent parallel review: five completed agents',parallel_doc,status_note='Actual five inherited agents; Astra override unavailable; read-only evidence and verified roadmap')
parallel_edge(root,parallel_review,'contains','Five independent evidence sets')
for name,title,note in [('parallel_cb','Actor callback pair: infoportion_disable / on_object_hit','Original event semantics, exact addresses; metadata required for second'),('parallel_level','Level transition callback pair + enemys_see_actor','Original gate before UI; real visibility table dependency'),('parallel_gbox','GBOX lifecycle persistence review','Actual registry lookup, ID remains, dirty offline tests; patch integrated'),('parallel_res','Resource review: map, NVP, DDS and UI','Canonical map XML integrated; NVP class/slot/payload distinct'),('parallel_api','Remaining API shortlist and false positives','Prioritized 12 static candidates, not runtime confirmed')]:
 n=rt(name,title,parallel_doc,status_note=note);parallel_edge(parallel_review,n,'contains','Evidence and test design')
 if name=='parallel_gbox':parallel_edge(n,offline_fix,'informs','Exact original registry lookup')
 if name=='parallel_res':parallel_edge(n,map_fix,'informs','Exact stock XML nodes');parallel_edge(n,nv_issue,'informs','Class mismatch not missing radius')
# Test 34: actual GBOX/INI save-load verified; next optional bolt HUD debug bone.
rt34='docs/RUNTIME_TEST_34_GBOX_INI_SAVE_LOAD_VERIFIED.json'
def runtime34_edge(a,b,how,why):
 n=len(links);edge(a,b,how,why)
 if len(links)>n:links[-1]['source_file']=rt34
run34=rt('gbox_load_verified','IX-Ray runtime test 34: real GBOX and INI persisted after reload',rt34,status_note='32724 objects, actual ID39206 readback, 0 Lua/DLTX; dirty flush and offline still pending')
bolt_issue=rt('bolt_bone_issue','P0 resource: bolt_hud bolt_0 nonexistent debug bone','compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv',status_note='Native debug_draw_firedeps assertion after verified load; OGF has 44 bones')
bolt_fix=rt('bolt_bone_fix','bolt_hud optional debug bone/point removed','patches/op22-bolt-hud-debug-bone.patch',status_note='Only invalid pair in bolt_hud, original throw fields and other sections unchanged')
runtime34_edge(root,run34,'contains','Actual bin_ixray_savefix load');runtime34_edge(run34,key_fix,'verified','Actual load passed prior key_handlers error');runtime34_edge(key_fix,key_issue,'resolves','Previous Lua nil index absent');runtime34_edge(run34,gbox_fix,'verified','Actual saved data persisted after load');runtime34_edge(run34,bolt_issue,'observed','Native debug firedeps assert');runtime34_edge(bolt_issue,bolt_fix,'candidate_fix','Actual model lacks optional bolt_0 bone');nodes[gbox_fix]['runtime_status']='RESOLVED_RUNTIME_TEST_34_PARTIAL';nodes[key_fix]['runtime_status']='RESOLVED_RUNTIME_TEST_34'
# Test 35: actual dirty/empty GBOX offline cycles; new inventory API.
rt35='docs/RUNTIME_TEST_35_GBOX_OFFLINE_VERIFIED.json'
def runtime35_edge(a,b,how,why):
 n=len(links);edge(a,b,how,why)
 if len(links)>n:links[-1]['source_file']=rt35
run35=rt('gbox_offline_test','IX-Ray runtime test 35: GBOX dirty and empty offline cycles',rt35,status_note='Actual loose ID39168 retained, dirty unsaved content restored, cleared second offline cycle no stale data')
artifact_issue=rt('is_artefact_issue','P0 runtime: game_object::is_artefact','compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv',status_note='Actual inventory:178 client item nil; exact native alias agent assigned')
runtime35_edge(root,run35,'contains','Actual bin_ixray_savefix');runtime35_edge(run35,offline_fix,'verified','Real dirty and empty offline→online rounds');runtime35_edge(run35,gbox_fix,'verified','Real dirty content retained');runtime35_edge(run35,artifact_issue,'observed','Missing method after normal play');nodes[offline_fix]['runtime_status']='RESOLVED_RUNTIME_TEST_35';nodes[gbox_fix]['runtime_status']='RESOLVED_RUNTIME_TEST_35_PARTIAL'
# Test 36 and staged wave 2, distinction between actual and candidate.
rt36='docs/RUNTIME_TEST_36_IS_ARTEFACT_VERIFIED.json'
run36=rt('is_artefact_runtime','IX-Ray runtime test 36: is_artefact verified',rt36,status_note='Actual af_medusa true, actor false, 6000 actor updates before next missing Lua API')
artefact_fix=rt('is_artefact_native','Native is_artefact', 'patches/op22-native-is-artefact.patch',status_note='RESOLVED_RUNTIME_TEST_36')
ammo_issue=rt('current_ammo_section_issue','P0 runtime: current_ammo_section', 'compatibility-audit/CURRENT_AMMO_SECTION_EVIDENCE.md',status_note='Actual rx_ff:160 nil, candidate integrated; runtime pending')
edge(root,run36,'contains','Actual DEV game test');edge(run36,artefact_fix,'verified','Actual positive and negative receiver');edge(artefact_fix,artifact_issue,'resolves','Recovered original Lua getter');edge(run36,ammo_issue,'observed','Missing Lua API at 6000 completed updates')
for key,label,path in [('ammo_metadata','current_ammo_section native getter','current-ammo-section'),('info_disable','infoportion_disable event','infoportion-disable'),('visibility','enemys_see_actor visibility snapshot','visibility'),('transitions','set_callback_ex and level events','level-callbacks'),('nvp_legacy','D_NVP native legacy class','legacy-nvp'),('object_hit','on_object_hit original game event','on-object-hit')]:
 n=rt('wave2_'+key,label,'patches/op22-native-'+path+'.patch',status_note='Integrated and static verified; actual build/runtime pending');edge(root,n,'contains','Internal agent candidate independently checked');
 if key=='ammo_metadata':edge(n,ammo_issue,'candidate_fix','Original game Lua metadata getter')
 if key=='nvp_legacy':edge(n,nv_issue,'candidate_fix','Actual distinct D_NVP class')
# Test 37: dirty real save and load; independent keyboard error.
rt37='docs/RUNTIME_TEST_37_GBOX_DIRTY_SAVE_LOAD.json'
run37=rt('gbox_dirty_save_load','IX-Ray runtime: dirty GBOX save/load',rt37,status_note='Actual .scop ID39202, no manual flush; full binder and packet recovered')
key_name_issue=rt('id_to_action_name_issue','P0 runtime: id_to_action_name','compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv',status_note='Actual keyboard callback after successful load; missing global')
edge(root,run37,'contains','Actual DEV save/load proof');edge(run37,gbox_fix,'verified','Dirty save/load and binder restored');edge(run37,key_name_issue,'observed','Independent missing keyboard global');nodes[gbox_fix]['runtime_status']='RESOLVED_RUNTIME_TEST_37_DIRTY_SAVE_LOAD'
# Test 38: controlled new game, charger save with zero fatal Lua/DLTX.
rt38='docs/RUNTIME_TEST_38_CHARGER_SAVE_160S.json'
run38=rt('charger_save_160s','IX-Ray controlled 160s new game and charger save',rt38,status_note='Clean exit 0 at timeout, 0 Lua/DLTX, real charger save ID39213; reload pending')
key_name_fix=rt('id_to_action_name_native','Native id_to_action_name and kNOTBINDED','patches/op22-native-id-to-action-name.patch',status_note='Integrated exact original lookup semantics; compilation/runtime pending')
edge(root,run38,'contains','Controlled DEV new game with clean exit');edge(run38,gbox_fix,'verified','Real charger save path dirty flush');edge(key_name_fix,key_name_issue,'candidate_fix','Original action lookup and current engine binding ID')
# Test 39-41, real charger cycle, static disk payload and independent wave2 regression.
rt39='docs/RUNTIME_TEST_39_CHARGER_OFFLINE_VERIFIED.json'
run39=rt('charger_offline_verified','Portable charger actual filled + cleared offline cycles',rt39,status_note='ID39168, exact CTime, 0 Lua/DLTX, clean exit0')
charger_disk=rt('charger_disk_payload','Portable charger exact stored .scop payload','docs/CHARGER_ACTUAL_SAVE_PAYLOAD.json',status_note='ID39213, 64 byte payload, same CTime and source states, live binder reload still pending')
regress=rt('wave2_layout_regression','P0 wave2 C++ object attach access violation 0x1','docs/RUNTIME_TEST_41_WAVE2_CLEAN_REPRO.json',status_note='Same crash with and without passive observer; inspect native layout/incremental link')
edge(root,run39,'contains','Actual DEV offline cycle');edge(run39,gbox_fix,'verified','Filled and cleared charger persisted');edge(root,charger_disk,'contains','Safe read-only decode actual save');edge(root,regress,'observed','Independent two reproductions on wave2; source patch cause not isolated')
# Test 42-43: real loaded charger and full-link regression fix.
run42=rt('charger_live_load_verified','Portable charger actual binder and authoritative payload loaded','docs/RUNTIME_TEST_42_CHARGER_LIVE_LOAD_VERIFIED.json',status_note='Five live PASS markers, input save SHA unchanged; independent key error on old bin')
run43=rt('wave2_full_link_clean','Wave2 clean full LTCG controlled new game','docs/RUNTIME_TEST_43_WAVE2_FULL_LINK_CLEAN.json',status_note='160s clean exit0, 0 Lua/DLTX, missing callback notices 0')
linkfix=rt('wave2_fresh_ltcg','Fresh xrGame LTCG fixes stale object layout','compatibility-audit/WAVE2_INCREMENTAL_ABI_EVIDENCE.md',status_note='Old machine instruction +0x230 versus actual +0x238; full linker corrected stale member offsets')
edge(root,run42,'contains','Actual save reload proof');edge(run42,charger_disk,'verified','Live binder and authoritative payload match stored bytes');edge(root,run43,'contains','Actual DEV clean wave2 game');edge(run43,linkfix,'verified','Same source fresh link passed previous fault and completed timed run');edge(linkfix,regress,'resolves','Stale LTCG object offset proven by direct binary diff')
for key,label,path in [('api_wave3','Wave3 exact small Lua API aliases','api-wave3'),('nvp_lua','Legacy NVP Lua view and PPE profile','nvp-lua'),('save_metadata','Save SII metadata and dev mode','save-ui-metadata')]:
 n=rt(key,label,'patches/op22-native-'+path+'.patch',status_note='Integrated hash verified, full link build pending');edge(root,n,'contains','Independent agent candidate integrated')
# Test 44: actual native callback startup and exact info removal event.
run44=rt('actor_events_info_verified','Wave2 native callback registration and info disable verified','docs/RUNTIME_TEST_44_ACTOR_EVENTS_INFO_VERIFIED.json',status_note='4 unique exports/real setters; enable1/disable1/repeat suppressed; no natural hit, partial; controlled exit0')
edge(root,run44,'contains','Actual DEV game test')
for k in ('info_disable','object_hit','transitions'):
 n=next((x for x in nodes if x.endswith('wave2_'+k)),None)
 if n:edge(run44,n,'verified' if k=='info_disable' else 'registered','Actual info event or native registration; behavior separate')
# Test 45: four actual D_NVP classes and current wave4 integration.
run45=rt('nvp_spawn_verified','Actual Wave3 D_NVP four section spawn and slots','docs/RUNTIME_TEST_45_WAVE3_NVP_SPAWN_VERIFIED.json',status_note='4 real server/client device_nvp, is_pnv true, all slots unchanged, controlled exit0')
edge(root,run45,'contains','Actual DEV PNV spawn test')
for k in ('nvp_legacy','nvp_lua'):
 n=next((x for x in nodes if x.endswith(k)),None)
 if n:edge(run45,n,'verified','Four real classes and Lua predicate; equip still pending')
for k,label,path in [('uuid','OP UUID format native generator','generate-uuid'),('custom_spin','Original custom spin text UI','custom-spin-text'),('enemy_see','Singular actor visibility game API','enemy-see-actor'),('tiny_bc','DX9 tiny BC original pixel fallback','tiny-bc-dx9')]:
 n=rt('wave4_'+k,label,'patches/op22-native-'+path+'.patch',status_note='Integrated exact candidate, full link build pending');edge(root,n,'contains','Wave4 verified patches')
# Test 46–47: actual GPU fallback, keyboard API, NVP UI P0, exact resources.
run46=rt('wave4_textures_keyboard_verified','Wave4 tiny DDS GPU fallback and keyboard registration','docs/RUNTIME_TEST_46_WAVE4_TINY_BC_KEYBOARD_VERIFIED.json',status_note='Both exact original pixels on actual DX9; native registration pass; physical input pending; exit0')
run47=rt('nv_equip_ui_p0','Actual legacy PNV equip: IX-only tunnel mask fatal','docs/RUNTIME_TEST_47_NVP_EQUIP_BLOCKED.json',status_note='Real nv_bad slot13, disabled gate pass, native nv_tunnel XML P0')
maskfix=rt('nvp_mask_fix','Legacy PNV bypasses IX-only nv_tunnel','patches/op22-native-nvp-mask.patch',status_note='Exact original PPE behavior recovered; integrated Wave5, actual retest pending')
hd=rt('hd_detail_resources','46 exact missing original HD detail resources restored','compatibility-audit/ORIGINAL_HD_DETAIL_RESTORE_MANIFEST.json',status_note='16,260,176 bytes, exact archive CRC/SHA, no overwrites; warning retest pending')
edge(root,run46,'contains','Actual DEV renderer and Lua check');edge(root,run47,'observed','Native fatal after actual equip');edge(maskfix,run47,'candidate_fix','Original does not show IX exclusive mask');edge(root,hd,'contains','Exact original archived assets restored')
for k,label,path in [('packet_vec3','OP explicit r_vec3 and IX overload','netpacket-r-vec3'),('inventory','Narrow RUCK/iteration/slot clear','inventory-narrow'),('autosave','Native safe fresh IX autosave archive','safe-autosave-archive')]:
 n=rt('wave5_'+k,label,'patches/op22-native-'+path+'.patch',status_note='Integrated exact candidate, full link build pending');edge(root,n,'contains','Wave5 verified patch')
# Test 48-49: actual fresh IX save create/load/resave, resource warning delta.
run48=rt('ix_save_create_verified','Wave4 actual fresh IX save and UI metadata','docs/RUNTIME_TEST_48_SAVE_METADATA_CREATE_VERIFIED.json',status_note='Fresh .scop ID39205, SII 01 01, exit0; resource warnings 100→4,14→6')
run49=rt('ix_save_reload_verified','Fresh IX actual save reload and resave','docs/RUNTIME_TEST_49_SAVE_METADATA_RELOAD_VERIFIED.json',status_note='Both real save metadata pass; marker same ID; later independent clear_blocked_slots nil on wave4')
clear_issue=rt('clear_blocked_slots_issue','P0 runtime missing clear_blocked_slots','docs/RUNTIME_TEST_49_SAVE_METADATA_RELOAD_VERIFIED.json',status_note='Actual hide_wpn:13 after save/load; exact mapped Wave5 candidate integrated')
edge(root,run48,'contains','Actual fresh IX save');edge(root,run49,'contains','Actual fresh IX reload and resave');edge(run49,run48,'verified','Same marker restored and saved again');edge(run49,clear_issue,'observed','Independent UI callback missing native API');edge(run48,hd,'verified','Actual warning reduction after exact archive restoration')
# Test 50: real equipped legacy PNV and native effect status.
run50=rt('nvp_equip_verified','Wave5 actual legacy PNV equip and native effect','docs/RUNTIME_TEST_50_WAVE5_NVP_EQUIP_VERIFIED.json',status_note='Real nv_bad slot13, gate/activate/disable/restart/off; other slots unchanged; exit0')
edge(root,run50,'contains','Actual DEV PNV equip proof');edge(run50,maskfix,'verified','Original PPE path no longer requests native-only tunnel UI');edge(run50,run47,'resolves','Previous actual equip UI fatal')
for k,label,path in [('article_family','Per-instance article texts, UI and IX save sidecar','article-family'),('inventory_snapshot','Safe all-inventory snapshot and OP one-arg callback','inventory-snapshot')]:
 n=rt('wave6_'+k,label,'patches/op22-native-'+path+'.patch',status_note='Integrated hash verified, full link build pending');edge(root,n,'contains','Wave6 staged native changes')
# Test 51-53: article actual save/reload and real restored ALife callback.
run51=rt('article_creation_save_verified','Actual article creation and IX sidecar saved','docs/RUNTIME_TEST_51_ARTICLE_CREATE_VERIFIED.json',status_note='Actual story_06 orders 0/1/2, real .scop new article sidecar 93 bytes; exit0')
run53=rt('article_reload_alife_verified','Actual article reload and original ALife hook','docs/RUNTIME_TEST_53_ARTICLE_LOAD_ALIFE_VERIFIED.json',status_note='Readback 0/1/2 preserved; configured after_objs callback completed; later independent native UI fatal')
ui_renderer=rt('ui_frameline_p0','P0 native UI frame-line render access violation','compatibility-audit/CHECKPOINT_53.md',status_note='dxUIRender::PushPoint, UIFrameLineWnd DrawElements; after successful article/ALife checks')
edge(root,run51,'contains','Actual DEV article data created and saved');edge(root,run53,'contains','Actual DEV article load');edge(run53,run51,'verified','Saved article priorities restored');edge(run53,ui_renderer,'observed','Independent subsequent UI render failure')
# Test 54-55: verified live Wave7 API and inventory behavior, exact P0 cause.
run54=rt('wave7_native_armor_suite','Wave7 actual UUID, metadata, owned UI and armor INI suite','docs/RUNTIME_TEST_54_WAVE7_NATIVE_ARMOR_SUITE_VERIFIED.json',status_note='1024 UUIDs, 227 armor sections, 2 hidden UI trees; real packet and active dialogue pending; exit0')
run55=rt('wave7_inventory_positive','Wave7 actual belt-to-ruck inventory move','docs/RUNTIME_TEST_55_WAVE7_INVENTORY_POSITIVE_VERIFIED.json',status_note='Item ID37383 owner/condition retained; existing items untouched; natural exit0')
scrollfix=rt('wave7_scrollbar_atlas','Dialogue answers scrollbar exact atlas correction','patches/op22-gamedata-scrollbar-atlas-ids.patch',status_note='Applied to DEV; actual dialogue retest and native guard pending')
audio=rt('audio_particle_resource_audit','Original audio and particle dependencies verified','compatibility-audit/AUDIO_PARTICLE_RESOURCE_AUDIT.md',status_note='Actual archived resources intact; no replacement required')
edge(root,run54,'contains','Actual DEV suite');edge(root,run55,'contains','Actual DEV disposable inventory test');edge(scrollfix,ui_renderer,'candidate_fix','Exact dump geometry and atlas references identified');edge(root,audio,'contains','Static original resource evidence')
for k,label,path in [('packet_exact_arity','Exact original r_vec3 overload arity','netpacket-r-vec3-exact-arity'),('spawn_missing','Missing spawn ID sentinel','spawn-id-missing-sentinel'),('personal_relation','Personal relation server ID','personal-relation-server-id'),('fake_death_distance','Fake-death distance config/API','fake-death-distance')]:
 n=rt('wave8_'+k,label,'patches/op22-native-'+path+'.patch',status_note='Source-only; Wave8 build and real game pending');edge(root,n,'contains','Hash-verified source candidate')
# Wave8 actual packet and ALife helper tests on full fresh LTCG build.
run56=rt('wave8_native_suite','Wave8 actual packet r_vec3 both arities and regression suite','docs/RUNTIME_TEST_56_WAVE8_NATIVE_SUITE_VERIFIED.json',status_note='163s exit0, no fatal Lua DLTX; original placeholder retained, both reads12, sentinel and EOF pass')
run57=rt('wave8_world_helpers','Wave8 actual spawn ID, level name, death-time lookup','docs/RUNTIME_TEST_57_WAVE8_WORLD_HELPERS_VERIFIED.json',status_note='Valid/missing sentinel; level name valid/wrap/nil/literal; live+3 natural corpses, expected original diagnostic, exit0')
frameguard=rt('wave8_frameline_guard','Exact frame-line vertex walk and guard','patches/op22-native-frameline-exact-vertex-count.patch',status_note='Full compile; exact crash geometry rejected, 80 valid cases unchanged in model; real dialog retest pending')
ogf=rt('wave8_ogf_resource_audit','6587 original OGF assets, format4 headers present','compatibility-audit/OGF_RESOURCE_WAVE7_AUDIT.md',status_note='All exact archived paths present, size and format headers valid; remaining warnings traced to original references')
edge(root,run56,'contains','Actual DEV full-link new game');edge(root,run57,'contains','Actual DEV positive and absent getter validation');edge(run56,run54,'verified','Selected Wave7 regressions pass again');edge(frameguard,ui_renderer,'candidate_fix','Compiled exact preflight plus geometry model; real render pending');edge(root,ogf,'contains','Read-only resource check')
for k,label,path in [('alife_level_name','Original ALife level_name sentinel behavior','alife-level-name'),('level_death_time','Legacy native level_death_time alias','level-death-time')]:
 n=rt('wave8_'+k,label,'patches/op22-native-'+path+'.patch',status_note='Compiled and real actual test PASS');edge(root,n,'contains','Wave8 exact native patch');edge(run57,n,'verified','Actual DEV test')
# Wave8 actual scrollbar rendering, timer save/load and safe archive.
run60=rt('wave8_timer_pending','Actual durable due timer batch save/load','docs/RUNTIME_TEST_60_TIMER_PENDING_PERSISTENCE_VERIFIED.json',status_note='Real synchronous save in callback and exact native Marshal reload, source SHA unchanged, old then new exactly once; separate video menu XML fatal')
run61=rt('wave8_scroll_render','Actual default and PDA native scrollbar rendering','docs/RUNTIME_TEST_61_WAVE8_SCROLL_RENDER_VERIFIED.json',status_note='5 visible native 1920x1200 PNG, complete scroll state, exit0, no guard error; real input/quest dialog pending')
run62=rt('wave8_archive','Actual Unicode fresh IX save archive and immediate index','docs/RUNTIME_TEST_62_ARCHIVE_FRESH_IX_VERIFIED.json',status_note='2 exact copies, collision suffix, retry idempotent, source and previews SHA unchanged, actual B reload')
options=rt('options_aspect_shadow','Original OP options base resolves stock IX aspect XML shadow','compatibility-audit/OPTIONS_ASPECT_BRIDGE_EVIDENCE.md',status_note='75/86 active old path literals missing in stock wide; exact original all 86 restored DEV, runtime menu retest pending')
exo=rt('exo_charge_abi','Exoskeleton battery state and CSE versioned ABI','compatibility-audit/EXO_CHARGE_ABI_AUDIT.md',status_note='Exact original v118 preplaced, v124+ battery fields, IX135 fresh protocol integration pending; no server-only deployment')
edge(root,run60,'contains','Actual isolated timer test');edge(root,run61,'contains','Actual native rendered game UI');edge(run61,frameguard,'verified','Actual scroll default/PDA, visible thumb movement, no native overflow');edge(root,run62,'contains','Actual source SHA proof and byte copy');edge(run60,options,'observed','Independent later options XML fatal');edge(root,exo,'contains','Exact original and IX ABI audit')
for k,label,path in [('ruck_count','Ruck item condition count','ruck-condition-count'),('dialog_priority','Dynamic phrase dialog priority','dialog-priority'),('custom_hud','Static hints and custom HUD text','ui-hint-custom-hud'),('pda_button','Plain PDA button factory','pda-plain-button'),('force_reload','Force reload dynamic dialog safe snapshot','dialog-force-reload'),('xml_load','Exact public dialog XML loader','dialog-public-xml-load')]:
 n=rt('wave9_'+k,label,'patches/op22-native-'+path+'.patch',status_note='Source chain verified and first build passed; full UI/game fresh-link and actual runtime pending');edge(root,n,'contains','Wave9 integrated candidate')
# Final afternoon checkpoint: actual Wave9/10 proof, pending next-session candidates.
run63=rt('storage_timed_verified','Actual object-local INI and timed-input save/load','docs/RUNTIME_TEST_63_OBJECT_INI_TIMED_INPUT_VERIFIED.json',status_note='two real object IDs; native 9-byte timed packet, natural expiry, exact source SHA')
run64=rt('wave9_native_ui','Wave9 actual hidden native hints and PDA button','docs/RUNTIME_TEST_64_WAVE9_NATIVE_UI_VERIFIED.json',status_note='Live hidden setters and ownership PASS, language fixture failed old API; corrected Wave10')
run66=rt('wave9_ruck_positive','Actual ruck condition count on disposable item','docs/RUNTIME_TEST_66_WAVE9_RUCK_CONDITION_POSITIVE.json',status_note='0.567 condition truncated, inclusive0.56 count1 excluded0.57 count0; original untouched')
run67=rt('wave9_pda_seven_tabs','Actual native PDA 7 tabs open/render/close','docs/RUNTIME_TEST_67_WAVE9_PDA_SEVEN_TABS_VERIFIED.json',status_note='7 actual rendered PNG, geometry in bounds; raw localized identifiers found, child visual parity pending')
run68=rt('cse_baseline_candidate_partial','Actual story NPC CSE packet offsets and read-only candidate','docs/RUNTIME_TEST_68_CSE_BASELINE_CANDIDATE_PARTIAL.json',status_note='both vendor gap2→0, full actual vendor/box read proof; bread fixture assertion before write; live m_netpk unchanged')
run70=rt('wave10_checkpoint','Wave10 fresh link and actual option widgets/locale suite','docs/RUNTIME_TEST_70_WAVE10_CHECKPOINT_VERIFIED.json',status_note='exit0, 30 exact localized keys and rus native return, hidden label/track/list/renderer actual PASS; full visible options pending')
textproject=rt('native_multilingual_projection','63,362 native OP localization rows verified dry-only','pending-candidates/native-multilingual-projection/README.md',status_note='129 reproducible chunks; no bulk game resources committed; runtime deployment pending')
for n in (run63,run64,run66,run67,run68,run70,textproject):edge(root,n,'contains','Verified or explicitly pending end-of-day evidence')
edge(run70,run64,'verified','Selected Wave9 APIs and exact actual native locale pass');edge(run67,run61,'verified','Actual native full PDA navigation after scrollbar repair');edge(run68,exo,'related','CSE schema evidence; full Exo weight and ownership still separate')
for k,label,path in [('list_selection','Native list/combo row selection','options-list-row-selection'),('custom_track','Original native custom track','options-custom-trackbar'),('renderer','Actual available renderer choices','options-renderer-choices'),('cycle','PDA repeatable quest filtering','pda-cycle-filter'),('lang','Native current_language lifetime fix','current-language-lifetime'),('label','Native CUILabel frame and independent caption','ui-label')]:
 n=rt('wave10_'+k,label,'patches/op22-native-'+path+'.patch',status_note='Full fresh UI/game build and selected real smoke; broader visual/gameplay pending');edge(root,n,'contains','Wave10 exact integrated candidate')
# Wave11 actual evidence and scoped pending work (not a claim of full campaign).
w11=rt('wave11_hub','Wave11: CSE packets and native multilingual strings','compatibility-audit/CURRENT_WORK.md',status_note='CSE and active Russian localization actual PASS; story/Exo pending')
edge(root,w11,'contains','Wave11 focused evidence')
cse=rt('wave11_m_netpk','m_netpk.script: current native CSE STATE/UPDATE schema','patches/GAMEDATA_CSE_CURRENT_SCHEMA.json',status_note='Exact deployed c9bdc3bd; actual vendors/cave box read-only and disposable bread roundtrip PASS')
edge(w11,cse,'contains','Actual CSE report71')
cv=rt('wave11_cse_rt','m_netpk: Zvezdochet/Shaxter cursor and bread roundtrip','docs/RUNTIME_TEST_71_CSE_CANDIDATE_VERIFIED.json',status_note='Native vendor offsets 70/70, 69/69; exact byte roundtrip')
edge(cse,cv,'tested_by','Actual engine fixture: no quest writes; reversible disposable item only')
for k,n in list(nodes.items()):
 if n['label']=='Actual story NPC CSE packet offsets and read-only candidate': edge(cv,k,'references','Prior actual baseline gap 2; current exact gap 0')
loc=rt('wave11_localization','game.translate_string: native OP multilingual projection','docs/WAVE11_NATIVE_LOCALIZATION_DEPLOYED.json',status_note='141 new files, 69133 original exact rows; existing native entries kept')
edge(w11,loc,'contains','Exact strict and fragment projection on DEV')
lrt=rt('wave11_loc_rt','game.translate_string: all 34794 Russian entries verified','docs/RUNTIME_TEST_73_NATIVE_LOCALIZATION_VERIFIED.json',status_note='34786 byte-perfect, 8 dynamic bind substitutions; zero bad/duplicate. English parser proof only')
edge(loc,lrt,'tested_by','Actual engine active language rus, 3 PDA, 10 Zvez, 4 Exo UI, 9 Exo dialog entries')
z=rt('wave11_zvez','esc_zvezdochet: intro gate before real talk','docs/RUNTIME_TEST_72_ZVEZ_APPROACH_PARTIAL.json',status_note='Actual input not attempted; native intro blocked UI; extended ordinary use pending')
edge(w11,z,'contains','Partial runtime actual task; no story mutation')
nd=rt('wave11_npc_dir','CScriptGameObject::set_desired_direction: OP displacement compatibility','patches/NATIVE_NPC_DIRECTION_COMPAT.json',status_note='Applied exact source, isolated 4109 vector byte identity; native build/runtime pending')
edge(w11,nd,'contains','Original semantics and IX normalizing conversion retained')
intro=rt('wave11_intro','intro_dream.show / game.start_tutorial: native loading gate','patches/GAMEDATA_INTRO_NATIVE_GATE.json',status_note='Exact deployed a239f832; real native tutorial, original stop callbacks and restored HUD PASS')
edge(w11,intro,'contains','Native start_tutorial suppresses registration during load; defer via actual named timer')
intro_rt=rt('wave11_intro_rt','intro_dream2: native stop timers and ordinary Zvezdochet interaction','docs/RUNTIME_TEST_74_INTRO_NATIVE_GATE_VERIFIED.json',status_note='Actual HUD restored, 47 paired normal movement inputs, native use/talk and localized visible UI. Quest flags/items/task/autosave observed, attribution of choice and full quest unresolved')
edge(intro,intro_rt,'tested_by','Native lifecycle and no bypass, actual original timer chain')
edge(intro_rt,z,'addresses','Prior partial black screen reproduced and resolved')
exo=rt('wave11_exo_mass','CSE_ALifeItemExoOutfit / CInventoryItem::setWeight v136','patches/NATIVE_EXO_RUNTIME_MASS.json',status_note='Exact current source deployed; isolated MSVC + Lua proofs; full build and runtime pending')
edge(w11,exo,'contains','Persistent actual mass override, battery section/charge, ordinary inventory ownership')
for k,n in list(nodes.items()):
 if n['label']=='Lua API: get_exo_outfit': edge(exo,k,'addresses','Real native class and published API')
 if n['label']=='Exoskeleton battery state and CSE versioned ABI': edge(exo,k,'references','Prior original ABI evidence')
mapnode=rt('wave11_map_authority','CUICustomMap::Initialize: original SoC global map authority','patches/NATIVE_MAP_AUTHORITY.json',status_note='7 exact stale references, static 7+133 verification; full actual render pending')
edge(w11,mapnode,'contains','Original maps or existing intentional no-map fallback')
ui=rt('wave11_ui_null','CUIKeyBinding / CUIEditKeyBind: unsupported action null guard','patches/NATIVE_KEYBINDING_NULL_GUARDS.json',status_note='Source applied and MSVC extracted checks; full UI runtime pending')
edge(w11,ui,'contains','No fake actions; protect invalid native binding')
maprt=rt('wave11_map_runtime','CUICustomMap: seven original map choices / NPC diagnostic regression','docs/RUNTIME_TEST_75_MAP_AUTHORITY_NPC_DIAGNOSTICS_VERIFIED.json',status_note='Actual seven native fallback choices, no missing map textures; old direction warnings 7→0. Visual map still pending')
edge(mapnode,maprt,'tested_by','Actual Wave11 engine startup and two synchronization markers')
edge(nd,maprt,'tested_by','Actual former valid direction warnings absent; normalization exact in isolated test')
mrt=rt('wave11_mass_rt','CInventoryItem::setWeight + CSE_ALifeItem: v136 default/override roundtrip','docs/RUNTIME_TEST_76_CSE_V136_MASS_VERIFIED.json',status_note='Actual v118 map object read, two vendors and cave box read-only, real bread 0.3→5.25 kg; only mass flag+float changed, exact STATE/UPDATE roundtrips and paired Lua deployed')
edge(exo,mrt,'tested_by','Actual engine with paired schema; Exo charge/physical UI still pending')
edge(cse,mrt,'references','Prior actual v135 cursor zero gap retained')
opt=rt('wave11_options_rt','CUIKeyBinding / ui_mm_opt: seven actual options panels and native bind preservation','docs/RUNTIME_TEST_77_WAVE11_VISIBLE_OPTIONS_VERIFIED.json',status_note='Actual seven native renders visually verified. 6 custom aliases and 11 explicit unavailable, Default disabled safe; 153 actions x4 bindings unchanged around Cancel. Apply option changes and true default transaction pending.')
edge(ui,opt,'tested_by','Actual Wave11 combined isolated candidate, visual and console proof')
pq=rt('wave11_postquest_restore','Zvezdochet autosave: real first task, seven CSE restrictors and HUD reload','docs/RUNTIME_TEST_78_POSTQUEST_NATIVE_LOAD_VERIFIED.json',status_note='Fresh IX v135 to v136 actual load: 7 raw native packets exact, task three objectives, items retained, actual HUD/window; optional public mode1 Lua diagnostic nil issue, overall partial')
edge(intro_rt,pq,'tested_by','Actual fresh IX autosave copy preserved byte-exact, no original OP save import')
edge(cse,pq,'references','Actual native restrictor spheres correct; public m_netpk STATE-only diagnostic bug identified')
modes=rt('wave11_mode_safe','m_netpk.get: actual STATE-only mode on saved restrictors','docs/RUNTIME_TEST_82_POSTQUEST_STATE_ONLY_MODE_SAFE_VERIFIED.json',status_note='Exact deployed a476. Fresh IX load native raw 7 and typed mode1 7; actor/task/items/HUD exact, clean exit0')
edge(pq,modes,'addresses','Prior genuine nil debug diagnostic fixed without packet changes')
edge(cse,modes,'tested_by','Documented STATE-only API independent of full mode')
exort=rt('wave12_exo_reload','CExoOutfit::SetBatteryCharge / DischargeBattery: actual native save/reload/ejection','docs/RUNTIME_TEST_83_WAVE12_EXO_V136_RELOAD_EJECTION_VERIFIED.json',status_note='Native published API battery0.61→0.41, saved raw q8 105 and mass16.375, actual Wave12 reload0.411765 and true ejection one ID2463, no physical menu proof')
edge(exo,exort,'tested_by','Actual same-callback save and same-sealed-source reload, no original OP save migration')
reloadfix=rt('wave12_restrictor_reload','CRestrictedObject::net_Spawn: AMK missing dynamic ID on reload','patches/NATIVE_RESTRICTOR_MISSING_RUNTIME_ID.json',status_note='Prior native crash; Wave12 guard only resolves absent name, all four predicted missing ID778 dog IN refs actual logged; durable cleanup still pending')
edge(w11,reloadfix,'contains','Original latent registry lookup null, actual generated anomaly deleted during load')
edge(reloadfix,exort,'tested_by','Actual sealed save crossed prior AV with 4 precise diagnostics, successful native Exo reload')
wx85=rt('wave12_weather_wrong_cycle','CEnvironment::SelectEnvs: true wrong underground keyframes on Cordon','docs/RUNTIME_TEST_85_R2_VISUAL_AB_PARTIAL.json',status_note='Both actual same-save native runs: cloudy_dark_rain name, real NPP_ugrnd descriptor ownership 06:30–12:00. Actual screenshots unequal camera, visual causality PARTIAL; shader baseline live.')
edge(w11,wx85,'tested_by','Actual Wave11/Wave12 same save and natural 07:40; native keyframe pointer-owner readback proves mismatch independently of image comparison')
wxfix=rt('wave12_weather_reset_candidate','WeatherManager::reset: initialize native weather cycle only','patches/GAMEDATA_WEATHER_RESET.json',status_note='Exact original archive script, Lua VM 24 controls and actual corrected native cycle verified, exact DEV patch deployed. Preserves timed transitions, blowout/horror, native WFX and saved counters; wider weather still pending.')
edge(wx85,wxfix,'candidate_implementation','Initial explicit reset triggers native forced selection only if not active WFX; original dynamic selection untouched')
exophys=rt('wave12_exo_physical','CUIInventoryWnd / CUIActorMenuBase: real Exo physical equipment, battery, jump, save/reload/eject','docs/RUNTIME_TEST_84_WAVE12_EXO_V136_PHYSICAL_ATTACH_MOVEMENT_RELOAD_EJECTION_VERIFIED.json',status_note='Actual unique Exo1189; native reviewed charge consumes battery1127, q8 255 mass18, real jump cost0.000450015, saved raw204; actual same sealed reload/eject one battery3791 charge0.8, Exo raw0 mass16. Legacy inventory not CoP; all 5 runner exits0. Campaign not tested.')
edge(exort,exophys,'tested_by','Actual legacy native menu and six screenshot-reviewed click coordinates, ordinary bound inventory and jump, exact same sealed save')
edge(exo,exophys,'tested_by','Actual physical UI and native inventory/CSE effects independent of absent modern selected-ID getter')
wx86=rt('wave12_weather_visual_verified','WeatherManager::reset and R2 authored legacy environment: controlled actual corrected-weather rendering','docs/RUNTIME_TEST_86_CORRECTED_WEATHER_VISUAL.json',status_note='Both true native cloudy_dark_rain 07→08; 19 same-view gates PASS, identical flashlight off/settings, position delta.0163m/time.0352s; road luma24.934→101.722 without notable clipping. Both exact weather reset+R2 shader deployed in DEV, no gamma changes; wider weather/campaign pending.')
edge(wxfix,wx86,'tested_by','Actual corrected native pointer-owner and clean baseline screenshot, then same-view candidate bytecode uniform proven')
r2fix=rt('wave12_r2_shader_live','R2 deferred combine_1/hmodel: original authored legacy environment units','patches/GAMEDATA_R2_LEGACY_LIGHT.json',status_note='Native C++ Wave12 matching uniform, exact two shader files deployed after controlled comparison; old-style R2 deferred only, nonlegacy unaffected')
edge(wx86,r2fix,'verifies','Actual same-camera screenshot and active shader cache comparison')
w13=add('wave13_build','IX-Ray Wave13 v137: compiled native 89 groups / 159 source files','docs/WAVE13_BUILD_VERIFIED.json',community=runtime_com,community_name=runtime_group,kind='build_evidence',status='compiled_not_runtime_verified',status_note='Full fresh xrUI21262 and xrGame237488 LTCG, seven matching PE/PDB, separate stage58. Actual isolated schema and functional testing pending.')
edge(root,w13,'contains','Pinned cumulative exact native source, compiled verified')
edge(w13,wx86,'inherits','Matching native legacy R2 and live exact weather/shader pair already actually verified')
wave13_components=[
 ('radiation','CSE_ALifeItem / CInventoryItem: signed active inventory radiation v137','NATIVE_INVENTORY_RADIATION.json','Native state f32 after v136 mass, old defaults retained; native actual v137 save/load pending'),
 ('condition','CInventoryItem::SetCondition / CSE same-callback sync','NATIVE_ITEM_CONDITION_SYNC.json','Updates actual server inventory condition immediately, preserves normal client condition; actual save/load test pending'),
 ('health','CSE_ALifeCreatureAbstract::set_health','NATIVE_CSE_SET_HEALTH.json','Real native clamp/health/killer semantics; compiled, actual positive and edge tests pending'),
 ('species','CSE and game_object monster_species registry','NATIVE_MONSTER_SPECIES.json','Actual original engine registry ownership and matching native binding; actual runtime pending'),
 ('use','CUIActorMenuBase / actor item-use-only event','NATIVE_ITEM_USE_ONLY.json','Native unique event72 and actual actor ownership; no silent consumption; actual physical charger/container pending'),
 ('grid','CScriptXmlInit::InitDragDropListEx / script-owned real cells','NATIVE_SCRIPT_GRID_CORE.json','V4 exact ownership/grouping/virtual cell and native callbacks, no CoP-only gate; actual runtime pending'),
 ('tombstone','CUIInventoryCellItem::IsHelper: grouped script tombstone safety','NATIVE_SCRIPT_GRID_TOMBSTONE_GUARD.json','Narrow invalidation guard, extracted multi-child model PASS; actual runtime pending'),
 ('layout','CUICellItem: original adjust_cells and show_condition_bar','NATIVE_SCRIPT_GRID_LEGACY_LAYOUT.json','Actual 1x1 charger XML + 2x1 battery stretch full UV without crop, preserving native unrelated grids; actual runtime pending'),
 ('release','CSE_ALifeSpaceRestrictor permanent unregister dynamic reference cleanup','NATIVE_RESTRICTOR_RELEASE_CLEANUP.json','Remove exact released restrictor ID before reuse, retain valid unrelated targets; actual dog/rat current fixture pending'),
 ('pda','CUIDialogHolder / CUIPdaWnd original addon lifecycle','NATIVE_PDA_ADDON_LIFECYCLE.json','Native show/hide callbacks and actual holder logic; paired Lua and real PDA test pending'),
 ('defaults','CUIOptionsManager: transactional default key controls','NATIVE_DEFAULT_CONTROLS_TRANSACTION.json','Actual full 153x4 model and exact conflict behavior; native physical Apply/Cancel/default UI pending'),
 ('actorfreeze','CActor::CanMove / g_cl_CheckControls: SP actor_cant_move and lone jump','NATIVE_ACTOR_INFO_MOVE_GATE.json','Original actual info gate; MP unchanged, exact model; native ordinary input proof pending')]
w13nodes={}
for key,label,manifest,note in wave13_components:
 n=add('wave13_'+key,label,'patches/'+manifest,community=runtime_com,community_name=runtime_group,kind='native_patch',status='compiled_not_runtime_verified',status_note=note);w13nodes[key]=n;edge(w13,n,'contains','Exact cumulative source chain and verified native build; actual contract test pending')
edge(w13nodes['radiation'],mrt,'extends','Versioned v137 appends signed f32 after v136 mass')
edge(w13nodes['condition'],exophys,'addresses','Prior ordinary battery client/server same-callback condition divergence; no change to physical Exo virtual q8 proof')
edge(w13nodes['release'],reloadfix,'addresses','Durable cleanup, prior runtime guard retained')
edge(w13nodes['grid'],w13nodes['tombstone'],'depends_on','Actual grouped invalidation safety')
edge(w13nodes['grid'],w13nodes['layout'],'depends_on','Actual original 1x1 charger adjusted cells / condition visibility')
edge(w13nodes['grid'],w13nodes['use'],'related','Native owner/use-only contract for actual charger and container')
edge(w13nodes['defaults'],opt,'extends','Actual UI showed safe disabled default; true native transaction compiled')
v137rt=rt('wave13_v137_item_fields','CSE_ALifeItem v137: actual signed inventory radiation and ordinary item condition save/reload','docs/RUNTIME_TEST_87_WAVE13_V137_SIGNED_ITEM_CONDITION_RELOAD_VERIFIED.json',status_note='Actual immutable v136 controls restored, new signed f32 .0075/-.0125 and ordinary condition .61 same callback saved, whole canonical v137 registry 32838 records then actual reload raw EOF and ruck exact; both exits0. Active actor exposure separately INCONCLUSIVE low health, queued client warnings separately PARTIAL. Paired Lua live ed00.')
edge(w13nodes['radiation'],v137rt,'tested_by','Actual raw and client typed signed item fields, real native save and reload; environmental effect not claimed')
edge(w13nodes['condition'],v137rt,'tested_by','Same-callback actual condition .61 client and native CSE, persisted raw float and actual reload')
relrt=rt('wave13_release_authoritative','CSE permanent transient ID778 restriction cleanup: actual canonical registry proof','docs/RUNTIME_TEST_87_WAVE13_V137_SIGNED_ITEM_CONDITION_RELOAD_VERIFIED.json',status_note='All four surviving dog IN vectors empty, three rats exact IN6090 retained; target778 absent, actual resaved reload no missing778. Initial queued snapshot warnings separate; next transient1779 reproduces same client lane.')
edge(w13nodes['release'],relrt,'tested_by','Actual independent sealed native registry and reload, unrelated valid target identity preserved')
edge(relrt,v137rt,'same_actual_save','Both contracts checked in same immutable native v137 published save')
snapshot=add('wave14_restrictor_client_candidate','CRestrictedObject::net_Spawn: identity-matched authoritative SP dynamic restrictions','pending-candidates/restrictor-authoritative-client-spawn/NATIVE_RESTRICTOR_AUTHORITATIVE_CLIENT_SPAWN.json',community=runtime_com,community_name=runtime_group,kind='proposed_patch',status='candidate_not_built',status_note='Source proves queued temporary Spawn packet predates original actor release; exact SP native identity matched current ALife lookup uses authoritative dynamic vectors only, fallbacks and guard unchanged. Static/model proof only.')
edge(relrt,snapshot,'candidate_implementation','Actual queued old snapshot warnings separate from proven authoritative server cleanup; future Wave14, not live')
gridpartial=rt('wave13_grid_event_partial','CActor::OnEvent native use-only: actual legacy portable charger constructor font blocker','docs/RUNTIME_TEST_88_SCRIPT_GRID_LEGACY_UI_PARTIAL.json',status_note='Direct fresh IX v135 to native v137 read actual PASS; real native bound inventory legacy receiver, actual event72 reaches original charger constructor. Real CUIXmlInit::InitText fatal pTmpFont charge_timer text; native transfers not tested.')
edge(w13nodes['use'],gridpartial,'tested_by','Actual real native event/actor callback, no fake item use')
edge(w13nodes['grid'],gridpartial,'blocked_by','Original UI XML missing font inline; no grid lifetime/transfer result yet')
fontfix=add('wave13_viewer_fonts_candidate','CUIXmlInit::InitText: original implicit default font in charger/container statics','patches/GAMEDATA_VIEWER_FONTS.json',community=runtime_com,community_name=runtime_group,kind='gamedata_patch',status='actual_charger_runtime_verified',status_note='Exact 4 XML/5 attrs ui_font_letterica16_russian; original sibling ignored by original native static init, original default white/font retained; actual charger corrected, guarded exact patch deployed. Container actual pending.')
edge(gridpartial,fontfix,'candidate_implementation','Preserve actual original default font, no global fake; runtime retry pending')
routepartial=rt('wave13_intended_route_partial','Original intended route: genuine postquest health and native Cordon weather observed','docs/RUNTIME_TEST_89_WAVE13_INTENDED_ROUTE_NATIVE_HEALTH_HAZARD_PARTIAL.json',status_note='Actual unique Zvez medkit, health0.0581548, PM rounds0/knife0; corrected actual Cordon weather and R2 cache. Native rat proximity crossed conservative fixture guard before input; no damage, zero pulses, clean exit0. No farm/bridge/Doctor reached.')
edge(pq,routepartial,'tested_by','Actual fresh IX v135 postquest seed direct v137 native load and genuine passive state')
edge(wx86,routepartial,'tested_by','Actual live deployed weather/R2 same authored Cordon descriptors, native renderer cache')
grid90=rt('wave13_charger_actual_partial','CScriptXmlInit / portable_charger: real battery and fuel native physical transfers','docs/RUNTIME_TEST_90_SCRIPT_GRID_CHARGER_ACTUAL_PARTIAL.json',status_note='Actual original native charger opens after exact font patch, 4 real timed physical double-click transfers: battery/fuel insert/eject, new actual IDs1735/1763 condition+mass. Three native screenshots, exit0. Quit receiver assumption inconclusive, container not visited, texture aliases under audit.')
edge(fontfix,grid90,'tested_by','Actual original timer/font and charger UI constructed in exact isolated config')
edge(w13nodes['grid'],grid90,'tested_by','Four real native physical grid insert/eject actions, synthetic section-only cell and actual ownership; remaining Quit/container pending')
edge(w13nodes['layout'],grid90,'tested_by','Original adjusted charger cells accept actual battery icon and physical transfer')
heal91=rt('wave13_medkit_no_health','CActorCondition / original medkit: actual consumed item without health change','docs/RUNTIME_TEST_91_WAVE13_STATIONARY_HEAL_NATIVE_CONSUMPTION_HEALTH_UNCHANGED_PARTIAL.json',status_note='Native unique medkit39451 one bound use, inventory count1→0, actual HP.0581548 unchanged ~59s no received damage, no F5/save; exact CSE absence not logged. Real original HUD-condition coupling source candidate, not runtime-confirmed cause yet.')
edge(routepartial,heal91,'tested_by','Actual legitimate stationary original quick-medkit, no injected healing or travel')
hudcondition=add('wave14_hud_condition','CActor::net_Spawn / level.hide/show indicators: OP original independent actor conditions','patches/NATIVE_LEGACY_HUD_CONDITION.json',community=runtime_com,community_name=runtime_group,kind='native_patch',status='source_verified_build_pending',status_note='Original native HUD-only and GodMode bit0; current default flag can freeze condition on cold reload. Explicit SP pSettings opt-in default false, clear only real local successful spawn, preserve AF_GOD_MODE. Actual healing retest pending.')
edge(heal91,hudcondition,'candidate_implementation','Source-proven original HUD/condition difference, actual medkit effect verification needed')
quit92=rt('wave13_grid_focused_quit','CUI3tButton / ScriptXMLInit original charger focused Quit runtime failure','docs/RUNTIME_TEST_92_SCRIPT_GRID_FOCUSED_QUIT_PARTIAL.json',status_note='Actual physical focused Quit enters original Lua callback then generic runtime fatal; four charger transfers again PASS. Original three atlas texture IDs active and visual bar/scale proven. No container proof.')
edge(grid90,quit92,'tested_by','Actual focus wait distinguishes earlier fixture click from actual original Quit entry')
callbackfix=add('wave14_grid_callback_lifetime','CUIOp22ScriptDragDropList::ClearCallback: actual luabind nil unregister lifetime','patches/NATIVE_SCRIPT_GRID_CALLBACK_LIFETIME.json',community=runtime_com,community_name=runtime_group,kind='native_patch',status='source_verified_build_pending',status_note='Default invalid luabind object assignment pushes nonexistent state/ref; optional reset/emplace and active valid copies, actual linked Lua/luabind harness PASS nil/self-clear/GC. Real original Quit retest pending.')
edge(quit92,callbackfix,'candidate_implementation','Exact original nil-unregister semantics and actual native Lua reference lifetime model')
w14=add('wave14_build','IX-Ray Wave14: compiled 94 native groups / 162 source paths','docs/WAVE14_BUILD_VERIFIED.json',community=runtime_com,community_name=runtime_group,kind='build_evidence',status='compiled_partially_runtime_verified',status_note='Full fresh xrUI21262 and xrGame237518 native LTCG, seven matching PE/PDB, separate58 native stage. Actual actor condition/medkit verified; remaining callback/UI/psy/active radiation scopes pending.')
edge(root,w14,'contains','Pinned cumulative exact native source, compiled verified')
edge(w14,hudcondition,'contains','Explicit OP-only active condition fix')
edge(w14,callbackfix,'contains','Actual linked luabind harness tested; real original Quit still pending')
edge(w14,snapshot,'contains','Previously candidate identity matched authoritative dynamic vectors compiled; actual old/new queued warnings retest pending')
heal93=rt('wave14_native_heal_verified','CActorCondition original independent HUD: actual condition recovery and real medkit + native quicksave','docs/RUNTIME_TEST_93_WAVE14_LEGACY_HUD_CONDITION_NATIVE_HEAL_QUICKSAVE_PASS.json',status_note='Actual local spawn disable1→0 god0, passive health .091376→.091828, real bound medkit39451 health .091828→.391861 (+.300033) and absent both native inventory and server. Genuine F5 stationary v137 save raw HP.396444499, original torch/PDA/PM only, medkit absent, quest state intact. Exact paired config live, actual healthy route not completed.')
edge(hudcondition,heal93,'tested_by','Actual native flag cleared under OP opt-in without true god mode change, legitimate ordinary input and raw save proof')
edge(heal91,heal93,'resolves','Previously actual medkit consumed with no HP change, exact ordinary real effect now present')
edge(w14,heal93,'tested_by','Actual same fresh IX v135 seed, correct paired Wave14 clone, native full behavior and save')
grid94=rt('wave14_charger_native_pass','CUIOp22ScriptDragDropList: real original charger physical transfer and focused Quit restored','docs/RUNTIME_TEST_94_WAVE14_NATIVE_CHARGER_QUIT_ATLAS_PASS_CONTAINER_SAFETY_ABORT.json',status_note='Actual matched Wave14 on genuine healed native checkpoint: battery/fuel 4 physical transfers exact; focused original Quit entry+exit, prior legacy inventory restored, child hidden disabled detached, no fatal. Actual 4 original texture IDs rendered. Container positive sample declined by health safety after HP drop/unknown exact terminal; no container claim.')
edge(callbackfix,grid94,'tested_by','Actual original native Quit previously fatal; nil callback fix now causal physical PASS')
edge(grid90,grid94,'extends','Four transfers regressions retained, actual original close now passes')
edge(w14,grid94,'tested_by','Actual paired source/config on genuine native v137 healed checkpoint')
atlas94=rt('wave14_charger_atlas','Original ui_inventory2 DDS: four exact charger and charge-meter texture descriptors','docs/WAVE14_CHARGER_ATLAS_DEPLOYMENT.json',status_note='Actual original DDS byte-identical; add two small descriptor XML only with four exact original IDs/rects, no DDS copy/overwrite. Grid04 actual visual all case/background/green gauge restored, zero missing4 warnings; exact DEV deployment after sealed proof.')
edge(grid94,atlas94,'verifies','Actual native charger visual screenshot and no missing texture warnings, then exact descriptor-only deploy')
# Wave15 targeted real quest dependencies, source-proven static only.
quest_source='compatibility-audit/WAVE15_EARLY_ROUTE_DOCTOR_MINER_ANCHORS.json'
quest_report='compatibility-audit/WAVE15_EARLY_ROUTE_DOCTOR_MINER_LOCALIZATION.md'
quest=json.loads((ROOT/quest_source).read_text(encoding='utf-8'))
assert quest['status']=='static verified; no runtime claim' and len(quest['edges'])==289 and len(quest['localization'])==119
quest_com=runtime_com+1
quest_group='Doctor / Cave / Miner - real quest dependency anchors (static)'
questhub=add('wave15_quest_hub','Doctor / Cave / Miner: targeted dependency audit',quest_report,community=quest_com,community_name=quest_group,kind='quest_audit',status='static_verified_not_played',status_note='119 localization IDs in RU/EN, real profiles/dialogues/items/articles, actual 289 explicit relationships; no quest progression claim.')
edge(root,questhub,'contains','Source-backed quest closure for targeted tests; standalone ordinary route remains separate')
links[-1]['source_file']=quest_report
quest_nodes={}
category_fields={'profile':'profiles','dialog':'dialogs','info':'infos','article':'articles','item':'items','callback':'callbacks','text':'localization'}
relation_targets={'name_key':'text','group_key':'text','text_key':'text','inv_name_key':'text','description_key':'text','portrait_id':'portrait','dialog_ref':'dialog','has_phrase':'phrase','grant_article':'article','give_info':'info','has_info':'info','dont_has_info':'info','action':'callback','precondition':'callback','init_func':'callback','visual':'visual','texture':'texture','atlas':'texture'}
def quest_node(kind,name):
 key=(kind,name)
 if key in quest_nodes:return quest_nodes[key]
 data=quest.get(category_fields.get(kind,''),{}).get(name,{})
 if kind=='phrase':
  dialog,phrase=name.rsplit(':',1);v=quest['dialogs'][dialog];row=next(q for q in v['phrases'] if q['id']==phrase);data={'file':v['file'],'line':v['line'],'phrase_id':phrase,'next':row['next']}
 elif kind=='portrait':data=next((x for x in quest['portraits'].values() if x['id']==name),{})
 elif isinstance(data,list):data=data[0] if data else {}
 anchor_path=data.get('file') or data.get('path') or ''
 anchor_line=data.get('line') or (data.get('lines') or [''])[0]
 if anchor_path and not anchor_path.startswith('scripts/'):anchor_path='gamedata/configs/'+anchor_path
 elif anchor_path:anchor_path='gamedata/'+anchor_path
 if kind=='text':anchor_path='RU: '+data.get('rus',{}).get('native_file','')+'; EN: '+data.get('eng',{}).get('native_file','')
 label=name+' ('+kind+')'
 nid=add('wave15_quest_'+hashlib.sha256((kind+':'+name).encode()).hexdigest()[:20],label,quest_source,community=quest_com,community_name=quest_group,kind='quest_'+kind,status='static_verified_not_played',source_location=(anchor_path+(':'+str(anchor_line) if anchor_line else '')),source_anchor=anchor_path,status_note='Actual named '+kind+'; exact source evidence is in anchor JSON; runtime not implied.')
 quest_nodes[key]=nid
 return nid
def quest_edge(a,b,how,why):
 edge(a,b,how,why);links[-1]['source_file']=quest_source
unique_quest_edges=set()
for row in quest['edges']:
 kind,name=row['from'].split(':',1);rel=row['relationship'];targetkind=relation_targets[rel];dst=row['to'];k=(kind,name,rel,targetkind,dst);assert k not in unique_quest_edges;unique_quest_edges.add(k)
 quest_edge(quest_node(kind,name),quest_node(targetkind,dst),rel,'Exact active original/source-backed relationship, verified statically')
for dialog,data in quest['dialogs'].items():
 for phrase in data['phrases']:
  for next_id in phrase['next']:
   assert any(q['id']==next_id for q in data['phrases'])
   quest_edge(quest_node('phrase',dialog+':'+phrase['id']),quest_node('phrase',dialog+':'+next_id),'next_phrase','Explicit source declaration, not a completed dialogue')
for kind,name in list(quest_nodes):
 if kind in ('profile','item') or (kind=='dialog' and quest['dialogs'].get(name,{}).get('core')):
  quest_edge(questhub,quest_nodes[kind,name],'contains','Named active source anchor for the targeted quest audit')
for source,native_name in quest['native_anchors'].items():
 native=add('wave15_quest_native_'+hashlib.sha256(source.encode()).hexdigest()[:20],native_name+' ('+source.rsplit(':',1)[0].split('/')[-1]+')',quest_source,community=quest_com,community_name=quest_group,kind='native_anchor',status='static_verified_not_played',source_location=source)
 quest_edge(questhub,native,'native_path_reference','Current verified native display path; actual render test is separate')
assert len(unique_quest_edges)==289
# Wave15 CSE, container, movement and money candidates, exact scope.
proof635='pending-candidates/wave15-cse-skeleton/WAVE14_CSE_RESTRICTOR_635_PROOF.json'
proofx=json.loads((ROOT/proof635).read_text(encoding='utf-8'))
assert proofx['status']=='ACTUAL_WAVE14_AUTHORITATIVE_QUEUED_CLIENT_RESTRICTIONS_635_PASS' and proofx['missing_dynamic_id_count']==0 and not proofx['new_save_claimed']
nodes[snapshot]['status']='actual_scoped_runtime_verified';nodes[snapshot]['status_note']='Wave14 native compiled; report94 actual ID635 release and three exact authoritative client owners replaced, zero missing_dynamic_id. No post-test save or repeated online/offline claim.'
snap635=rt('wave15_snapshot635','CRestrictedObject::net_Spawn: actual three queued authoritative snapshot replacements (ID635)',proof635,status_note='Actual report94 log proof on immutable report93 seed; three dog owners, native ID635 cleanup, no unresolved missing_dynamic_id; unrelated valid current client vectors and repeated lifecycle still pending.')
edge(snapshot,snap635,'tested_by','Real matching native snapshot replacement under Wave14; no post-test save')
links[-1]['source_file']=proof635
edge(grid94,snap635,'same_actual_run','Independent exact raw seed and runtime log evidence')
links[-1]['source_file']=proof635
skproof='pending-candidates/wave15-cse-skeleton/ACTUAL_SKELETON_SPECIMENS_VERIFIED.json'
skx=json.loads((ROOT/skproof).read_text(encoding='utf-8'))
assert skx['saved_data_specimens']==26 and skx['old_disabled_byte_loss_specimens']==19 and skx['actual_disabled_bone_count']==33 and skx['actual_over64_count']==0
skproblem=add('wave15_cse_skeleton_false','m_netpk::_write_st_props: false disabled bone overwritten by default true',skproof,community=runtime_com,community_name=runtime_group,kind='actual_specimen_defect',status='actual_saved_specimen_standalone_verified',status_note='26 native saved skeleton samples from actual fresh IX v137 registry; current codec mutates 33 false bytes across 19 real specimens; seven controls unchanged. Standalone Wave14 Lua DLL plus mock NET_Packet, not game callback.')
edge(root,skproblem,'contains','Actual specimen-based defect, native game callback verification pending');links[-1]['source_file']=skproof
skcandidate=add('wave15_cse_skeleton_disabled_candidate','m_netpk::_write_st_props: retain explicit false, default nil only','pending-candidates/wave15-cse-skeleton/GAMEDATA_SKELETON_DISABLED_BONES.json',community=runtime_com,community_name=runtime_group,kind='proposed_patch',status='standalone_actual_specimens_pass_not_deployed',status_note='Narrow exact ed00 to 81d2 Lua-only patch preserves every byte in 26 actual saved native skeleton slices and next field boundary; native STATE_Read / codec:set / real game lifecycle pending.')
edge(skproblem,skcandidate,'candidate_implementation','Actual 26 real specimen regression PASS in standalone Lua DLL, not native runtime')
links[-1]['source_file']=skproof
skextended=add('wave15_cse_skeleton_mask_candidate','m_netpk: optional second u64 mask for more than 64 bones','pending-candidates/wave15-cse-skeleton/GAMEDATA_SKELETON_EXTENDED_MASK.json',community=runtime_com,community_name=runtime_group,kind='proposed_patch',status='synthetic_only_not_deployed',status_note='Separate sequential optional patch; no actual >64 specimen seen (max15), synthetic evidence only.')
edge(skcandidate,skextended,'optional_followup','Do not conflate actual disabled-bone proof and synthetic mask boundary')
links[-1]['source_file']=skproof
contplan=add('wave15_container_plan','Container viewer: isolated native physical insert/eject/reseal and actor-hit telemetry','pending-candidates/wave15-container-only-runtime/CONTAINER_ONLY_PLAN_PROOF.json',community=runtime_com,community_name=runtime_group,kind='test_fixture',status='actual_native_lua_compile_only',status_note='Exact Wave14 Lua payload syntax and actual healed seed verified, physical transfers and causal telemetry still require real native run.')
edge(grid94,contplan,'followup_test','Real charger PASS, container safety abort separately tested next')
links[-1]['source_file']='pending-candidates/wave15-container-only-runtime/CONTAINER_ONLY_PLAN_PROOF.json'
money=add('wave15_money_context','actor_menu.prop_box_add_items / prop_box_clicked: original single/all money pack actions','pending-candidates/legacy-money-context/GAMEDATA_LEGACY_MONEY_CONTEXT.json',community=runtime_com,community_name=runtime_group,kind='proposed_patch',status='native_lua_compile_mock_dispatch_pass_not_deployed',status_note='Narrow Lua candidate assigns actual native tags via existing CUIPropertiesBox hooks, actor-owned online CSE identity recheck and duplicate claim guard, original payout routines retained; actual game test pending.')
edge(root,money,'contains','Candidate for original legacy context contract; no real payout result yet')
links[-1]['source_file']='pending-candidates/legacy-money-context/GAMEDATA_LEGACY_MONEY_CONTEXT.json'
r95='docs/RUNTIME_TEST_95_WAVE15_ROUTE15_ORDINARY_BASELINE_BINDING_PARTIAL.json'
route95=rt('wave15_route95','Wave15 real native healed v137 HUD / ordinary route input contaminated',r95,status_note='Actual normal HUD/R2 and health .418975, clean exit0. User manual inputs/spawn, separate fixture kFWD guard failure, no ordinary traversal claim.')
edge(heal93,route95,'tested_by','Actual healed native checkpoint reused; no route completion claim');links[-1]['source_file']=r95
r96='docs/RUNTIME_TEST_96_WAVE15_CONTAINER_SAFETY_ABORT_ORIGINAL_PICKUP_EFFECT.json'
art96=rt('wave15_art_hit_original','art_hit.hit_by_art: original af_medusa no-outfit pickup clamps health to .05',r96,status_note='Actual exact original archive parity and on_item_take callback; additive native health property 0.402801 to .05010776 in 265ms, rad .000127, bleed0, no native hit observed. Intended mechanic, not engine defect. Container positive sample not transferred.')
edge(contplan,art96,'tested_by','Actual short native container fixture preserved original hazard, guard stopped before positive transfer');links[-1]['source_file']=r96
edge(grid94,art96,'explains','Original no-outfit artifact branch explains corresponding earlier health safety effect, exact Grid04 hit source remains unobserved');links[-1]['source_file']=r96
r97='docs/RUNTIME_TEST_97_WAVE15_CSE_SKELETON_DETACHED_STATE_PASS_EXISTING_INCONCLUSIVE.json'
rt97=rt('wave15_cse_skeleton_disposable_native','m_netpk.get(o,1):set: actual detached native full STATE identity',r97,status_note='Actual Wave14 candidate81d2, offline disposable dog2476 seeded with genuine historical dog5702 PH subspan, own prefix/tail exact, disabled false retained after native same-callback empty IN set, entire STATE identical and released. Original existing samples unavailable after load, natural lifecycle INCONCLUSIVE. Live ed00 unchanged.')
edge(skcandidate,rt97,'tested_by','Real detached native scoped roundtrip and exact release, no natural callback claim');links[-1]['source_file']=r97
nodes[skcandidate]['status']='isolated_native_detached_pass_not_deployed';nodes[skcandidate]['status_note']+=' Actual report97 detached native STATE identity and retained false confirmed; natural existing sample unobserved.'
# Synthetic quest prerequisite pilot: explicit classifications, no campaign claim.
pilot_source='compatibility-audit/WAVE15_SYNTHETIC_QUEST_PREREQUISITE_GRAPH.json'
pilot=json.loads((ROOT/pilot_source).read_text(encoding='utf-8'));assert len(pilot['nodes'])==32 and len(pilot['edges'])==38
pc=quest_com+1;pg='Synthetic quest test prerequisites - R retain, S synthetic, C actual target, U unresolved'
pilothub=add('wave15_synthetic_pilot_hub','Doctor / Cave / Miner: isolated prerequisite test DAG',pilot_source,community=pc,community_name=pg,kind='quest_test_plan',status='static_plan_verified_not_executed',status_note='32 explicit nodes, 38 relationships, 72 checked anchors. Synthetic preparation is distinct from actual target under test and ordinary progression.')
edge(questhub,pilothub,'test_plan','Graph-backed closure for bounded synthetic teleport and prerequisite pilot');links[-1]['source_file']=pilot_source
pid={}
for row in pilot['nodes']:
 ident=row['id'];cls=row['classification'];assert cls in ('R','S','C','U')
 anchors='; '.join(x['path']+(':'+str(x['verified_lines'][0]) if x.get('verified_lines') else '') for x in row['source_anchors'][:3])
 pid[ident]=add('wave15_pilot_'+ident,ident+' ['+cls+']',pilot_source,community=pc,community_name=pg,kind='quest_test_step',status='classified_static_plan',source_location=anchors,status_note=row['description'],classification=pilot['classification'][cls])
for row in pilot['edges']:
 edge(pid[row['from']],pid[row['to']],row['kind'],'Explicit classified prerequisite relationship, not a passed runtime step');links[-1]['source_file']=pilot_source
edge(pilothub,pid['checkpoint'],'contains','Genuine native source copy is the initial dependency');links[-1]['source_file']=pilot_source
for ident,kind,name in [('doctor_identity','profile','doktor1'),('doctor_dialog','dialog','kordon_doctor_dialog'),('doctor_info_dispatch','info','kordon_doctor_dialog_start'),('miner_dialog','dialog','arhara_shaxter'),('miner_info_dispatch','info','arhara_shaxter_start'),('miner_placement','profile','peshera_shaxter')]:
 edge(pid[ident],quest_nodes[(kind,name)],'source_anchor','Exact original active named entity or declaration');links[-1]['source_file']=pilot_source
r98='docs/RUNTIME_TEST_98_WAVE15_ORIGINAL_BENIGN_CONTAINER_INSERT_EJECT_PARTIAL.json'
rt98=rt('wave15_container_benign_partial','Original container viewer: actual benign artifact insert/eject, reseal timing inconclusive',r98,status_note='Actual benign af_gnilec, native .0002 and .67 mass, no art_hit exposure effect, real insert/eject; third click could intersect prior double-click timer. No final reseal or Quit claim.')
edge(contplan,rt98,'tested_by','Actual native physical first two transfers; timing fixture corrected separately');links[-1]['source_file']=r98
r99='docs/RUNTIME_TEST_99_WAVE15_ORIGINAL_BENIGN_CONTAINER_FULL_SCOPED_PASS.json'
rt99=rt('wave15_container_actual_pass','Original CAViewer: actual physical insert/eject/reseal and focused Quit',r99,status_note='Real af_gnilec .67/.0002, actual ID2467 gone -> ID2810 -> gone, three physical double-clicks, exact binder mass/radiation, HP .40213 to .403638, final rad0, no bleeding/hit/movement/no positive ruck; native Quit restore and inventory close actual. No save or full campaign claim.')
nodes[contplan]['status']='actual_scoped_runtime_verified';nodes[contplan]['status_note']='Actual report99 native physical insert/eject/reseal and focused Quit PASS, safe original artifact only. Native Lua syntax checked. No live patch needed.'
edge(contplan,rt99,'tested_by','Actual full scoped native physical UI contract with safe original artifact');links[-1]['source_file']=r99
edge(rt98,rt99,'extends','Exact test-only timing spacing eliminates inconclusive prior click; no engine patch');links[-1]['source_file']=r99
edge(art96,rt99,'separate_original_mechanic','No-outfit hazardous Medusa behavior preserved; container test used original benign af_gnilec');links[-1]['source_file']=r99
# Wave15 actual quest prerequisite, native PDA and physical Exo reports.
r100='docs/RUNTIME_TEST_100_WAVE15_SYNDOC_ORIGINAL_PREREQUISITE_CLOSURE_RELOCATION_PARTIAL.json'
closure100=rt('wave15_synDoc100','Doctor original synthetic phrase prerequisite closure: native items and restrictors',r100,status_note='Original phrase info+explicit actions actual native medkit2474, potion2394, cave box2476, art3884 and three raw+mode1 CSE restrictors. One explicit same-level position request, readback unverified, no potion input or transition/save. Not ordinary progression.')
edge(pilothub,closure100,'tested_by','Actual synthetic prerequisite closure, not actual target transition');links[-1]['source_file']=r100
for ident in ('doctor_phrase_inputs','doctor_info_dispatch','doctor_reward','cave_box_spawn','cave_art_val_restrictors'):
 edge(pid[ident],closure100,'actual_scoped_result','Native original side effects observed in isolated synthetic setup');links[-1]['source_file']=r100
r103='docs/RUNTIME_TEST_103_WAVE15_SYNDOC_P2_ONLY_NATIVE_INVENTORY_SAFETY_PARTIAL.json'
closure103=rt('wave15_synDoc103','Doctor synthetic closure repeated; original potion inventory actual, target safety partial',r103,status_note='Actual repeated original native Doctor rewards, box, artifact, three dynamic restrictors; native original stash client6138 already present and genuine unique Doctor potion visible. Native safety guard stopped before physical potion selection; no consumption, level change or new save. Further traversal left manual by user direction.')
edge(closure100,closure103,'extends','Distinct one bounded attempt, original setup actual, target not reached');links[-1]['source_file']=r103
edge(pid['potion_use'],closure103,'not_reached','Safe physical selection not authorized by actual guard; no bypass or completion claim');links[-1]['source_file']=r103
r101='docs/RUNTIME_TEST_101_WAVE14_NORMAL_PDA_NATIVE_LIFECYCLE_PASS.json'
pda101=rt('wave15_pda101','CUIPdaWnd original addon normal lifecycle: two actual physical cycles',r101,status_note='Native bound PDA twice, actual addon and focused original button_off click native callbacks, addon hide, prior HUD world restored. Five exact native screenshots, RU quests and seven tabs visible; live settings/profile unchanged.')
edge(w13nodes['pda'],pda101,'tested_by','Real normal PDA native physical input and actual lifecycle');links[-1]['source_file']=r101
r102='docs/RUNTIME_TEST_102_WAVE14_BROKEN_PDA_NATIVE_OPEN_FATAL.json'
pda102=rt('wave15_pda102','pda_addons broken original mode: SetOriginalRect native Lua arity fatal',r102,status_note='Actual normal PDA first cycle PASS, then synthetic original pda_dont_work flag and actual bound open fatal numeric height1143.3264887064; exact IX binding takes Frect* not four scalar arguments. Candidate isolated retry pending.')
edge(pda101,pda102,'separate_variant','Normal lifecycle works; separate original broken-mode arity defect');links[-1]['source_file']=r102
pdafix=add('wave15_pda_broken_rect_candidate','CUIStatic::SetOriginalRect(Frect*): original pda_addons BSOD rectangle adaptation','pending-candidates/wave15-pda-broken-rect/GAMEDATA_PDA_BROKEN_RECT.json',community=runtime_com,community_name=runtime_group,kind='proposed_patch',status='native_lua_compile_pass_not_deployed',status_note='Exact one broken branch Frect construction preserves original float dimensions; native actual retry pending.')
edge(pda102,pdafix,'candidate_implementation','Target exact API arity; no broad rounding or unrelated UI behavior change');links[-1]['source_file']=r102
r104='docs/RUNTIME_TEST_104_WAVE14_EXO_V137_HEALED_NATIVE_MOVEMENT_PARTIAL.json'
exo104=rt('wave15_exo104','CActor exoskeleton native actual walk/jump/depleted restrictions, v137',r104,status_note='Real previous v136 equipped Exo, ordinary medkit consumption, exact native v137 F5 preserved q8=204 mass18/override1. Actual 6/9 movement checks pass: charged walk and jump costs, original mask/zero-charge jump denied, depleted walk. Sprint three INCONCLUSIVE due unexported fixture symbolic name, no actual sprint pulses or gameplay defect claimed.')
edge(exophys,exo104,'extends','Actual physical movement and current v137 save/load parity, sprint separate');links[-1]['source_file']=r104
r105='docs/RUNTIME_TEST_105_WAVE15_MONEY_CONTEXT_SINGLE_CANCEL_ALL_ORIGINAL_AUTOCLOSE.json'
money105=rt('wave15_money105','Original money pack: actual native single, cancel, all payout and auto-close',r105,status_note='Actual physical native tags and original currency callback: wallet40 to173 to687 (+133,+514), exact three client/CSE IDs gone, other currency retained, cancel unchanged. Exact authored zvuki auto-close; three actual visual captures, clean exit0. Candidate not deployed live yet.')
edge(money,money105,'tested_by','Actual native physical context menu and original payout/auto-close, not campaign reward claim');links[-1]['source_file']=r105
nodes[money]['status']='isolated_native_scoped_pass_not_deployed';nodes[money]['status_note']+=' Actual report105 single/cancel/all and authored close confirmed.'
r106='docs/RUNTIME_TEST_106_WAVE14_BROKEN_PDA_FRECT_NATIVE_RECOVERY_PASS.json'
pda106=rt('wave15_pda106','pda_addons original broken mode: Frect candidate actual native recovery',r106,status_note='Actual native regular open/close, isolated synthetic pda_dont_work flag, original blue BSOD overlay, refused native normal close then actual kMAP closes and restores owner/HUD; flag cleared normal reopened recovered. Seven actual exact visuals and clean exit0, no live deploy.')
edge(pdafix,pda106,'tested_by','Actual native broken mode Frect exact float rectangle, original visual/recovery');links[-1]['source_file']=r106
edge(pda102,pda106,'resolves','Actual same original broken-mode native arity fatal no longer occurs in exact clone');links[-1]['source_file']=r106
nodes[pdafix]['status']='isolated_native_scoped_pass_not_deployed';nodes[pdafix]['status_note']+=' Actual report106 native and visual PASS in candidate clone.'
r107='docs/RUNTIME_TEST_107_WAVE15_SIGNED_ORDINARY_RADIATION_HOSTILE_SAFETY_INCONCLUSIVE.json'
rad107=rt('wave15_rad107','Ordinary signed item radiation: actual native hostile proximity gate',r107,status_note='Actual actor HP .4024974 rad0 bleed0 psy1, hostile id38943 within30m, no test medkit/source/input/exposure/save; clean exit0. Active actor signed radiation INCONCLUSIVE. No repeat same hazardous seed.')
edge(v137rt,rad107,'followup_test','Actual signed item field persistence already passed; active actor effect not observed');links[-1]['source_file']=r107
sh14=add('wave15_slot14_candidate','InventoryWeaponSlotLayout: original OP authored slot13 / IX physical14','patches/NATIVE_SHOTGUN_SLOT14.json',community=runtime_com,community_name=runtime_group,kind='proposed_patch',status='exact_replay_model_pass_not_built',status_note='Original hotkey4 shotgun/SMG, 5 grenade, 6 binocular, 7 bolt; explicit OP SP slot14 activation and dedicated functional cells in base and _16 layouts, exact RU/EN labels. Aspect _21 pending, actual physical equip/active/reload test not run.')
edge(root,sh14,'contains','Actual user shotgun equip report; source-proven inactive slot/UI mismatch, unknown exact section');links[-1]['source_file']='patches/NATIVE_SHOTGUN_SLOT14.json'
sat=add('wave15_legacy_satiety_candidate','CActorCondition::UpdateSatiety: original signed health and flat power','patches/NATIVE_LEGACY_SATIETY.json',community=runtime_com,community_name=runtime_group,kind='proposed_patch',status='exact_replay_model_pass_not_built',status_note='Original native signed/nonfractional base HP and flat power, strict OP SP opt-in, modern booster behavior separated, 92,160 model cases PASS; actual game scope pending.')
edge(hudcondition,sat,'related','Actor original conditions parity; new separate opt-in not yet built');links[-1]['source_file']='patches/NATIVE_LEGACY_SATIETY.json'
repair=add('wave15_repair_candidate','CUIActorMenuBase::OnItemDrop: original actual outfit repair-kit target','patches/NATIVE_LEGACY_OUTFIT_REPAIR_DROP.json',community=runtime_com,community_name=runtime_group,kind='proposed_patch',status='exact_replay_native_lua_model_pass_not_built',status_note='Exact actor-owned original repair_item_outfit and real hovered CCustomOutfit, consume delegate true on actual denial/success without generic move, unchanged original repair logic; 15 mock cases actual Lua DLL PASS; actual physical drag requires true native input and new build.')
edge(root,repair,'contains','Original focused target repair compatibility, no broad callback or direct fixture call');links[-1]['source_file']='patches/NATIVE_LEGACY_OUTFIT_REPAIR_DROP.json'
r109='docs/RUNTIME_TEST_109_WAVE14_EXO_SPRINT_ONLY_RETRY_VERIFIED.json'
exo109=rt('wave15_exo109','CActor exoskeleton native actual sprint: three corrected input checks',r109,status_note='Actual native ordinal7 and DIK_X binding, charged sprint charge cost, ordinary mask and zero-charge sprint denial with original warnings, walk remains. Prior 104 six actual plus 109 three actual = nine scoped checks. No extra save, clean exit0.')
edge(exo104,exo109,'extends','Test-only action resolver correction; actual previously unresolved sprint now 3/3 PASS');links[-1]['source_file']=r109
deploylua='docs/WAVE15_VERIFIED_LUA_DEPLOYMENT.json'
lua_wave15=rt('wave15_verified_lua_deploy','DEV: three isolated game-tested Lua-only deltas deployed with exact backups',deploylua,status_note='m_netpk81d2 false-only, actor_menufa0f8d original money, pda_addons7d6731 broken rectangle. Exact after hashes, native paired config still Wave14 until new stage tested; original untouched.')
for n in (skcandidate,money,pdafix):
 nodes[n]['status']='dev_deployed_scope_verified';edge(n,lua_wave15,'deployed','Actual exact independent scoped proof and guarded live DEV deployment');links[-1]['source_file']=deploylua
wave15src='docs/WAVE15_NATIVE_CHAIN_DEPLOYMENT.json'
w15=add('wave15_source_chain','Wave15 pinned native exact source chain: 97 groups / 167 paths',wave15src,community=runtime_com,community_name=runtime_group,kind='build_evidence',status='source_verified_build_in_progress',status_note='Three independently checked non-overlapping native groups: original OP slot14 input/UI, legacy satiety, outfit repair drop. Source chain exact replay from pinned commit, no new binary or runtime claim yet.')
edge(root,w15,'contains','Source exact verified; native build in progress');links[-1]['source_file']=wave15src
for n in (sh14,sat,repair):
 nodes[n]['status']='source_integrated_build_in_progress';edge(w15,n,'contains','Native source group applied exactly and cumulative chain verified, paired gamedata deployment pending isolated testing');links[-1]['source_file']=wave15src
r108='docs/RUNTIME_TEST_108_WAVE14_DEFAULT_CONTROLS_NATIVE_COMMIT_APPLY_PARTIAL.json'
ctl108=rt('wave15_controls108','CUIOptionsManager default-controls: real preview/cancel/native commit, GUI partial',r108,status_note='Four exact 153x4 snapshots unchanged through preview/cancel/reopen/preview; native isolated actual 152 stock bindings and four quick slots persisted, GUI callback failed original Inventory nil in standalone menu, no Apply return. Candidate narrow context guard pending.')
edge(w13nodes['defaults'],ctl108,'tested_by','Actual native preview/cancel and persisted commit; GUI Apply return separate blocker');links[-1]['source_file']=r108
ctlfix=add('wave15_controls_guard_candidate','ui_mm_opt_creator: standalone menu difficulty Inventory dirty guard','pending-candidates/wave15-menu-difficulty-inventory-guard/GAMEDATA_WAVE15_MENU_DIFFICULTY_INVENTORY_GUARD.json',community=runtime_com,community_name=runtime_group,kind='proposed_patch',status='native_lua_compile_model_pass_not_deployed',status_note='Preserve console setter and original inventory update if actual world exists; skip only nil inventory without game level. Six Lua model controls PASS. Actual retry pending.')
edge(ctl108,ctlfix,'candidate_implementation','Original inventory is initialized by actor binder, absent legitimately in standalone main menu');links[-1]['source_file']=r108
w15built='docs/WAVE15_BUILD_VERIFIED.json'
w15stage='docs/WAVE15_BUILD_STAGE.json'
w15b=add('wave15_native_verified_build','Wave15 exact native build: xrGame fresh 237520 functions, seven PE/PDB pairs',w15built,community=runtime_com,community_name=runtime_group,kind='build_evidence',status='compiled_not_runtime_verified',status_note='Actual fresh xrGame full LTCG success; all seven PE/PDB identities exact, new 58-file stage bin_ixray_wave15; current shared paired config not yet changed until isolated test.')
edge(w15,w15b,'compiled_as','Exact pinned 97 groups /167 source chain build success');links[-1]['source_file']=w15built
nodes[w15]['status']='source_and_build_verified';nodes[w15]['status_note']='Exact source chain and verified native build; no paired game runtime claim yet.'
for n in (sh14,sat,repair):nodes[n]['status']='compiled_not_runtime_verified'
ws=add('wave15_native_stage','Wave15 new DEV bin: 58 exact files',w15stage,community=runtime_com,community_name=runtime_group,kind='build_evidence',status='staged_not_runtime_verified',status_note='Separate directory bin_ixray_wave15, exact 58 build files, prior bin unchanged, actual xrGame SHA0a86a1a3...; isolated paired config test next.')
edge(w15b,ws,'staged_as','Exact file hash verification after copy, no previous bin overwrite');links[-1]['source_file']=w15stage
r110='docs/RUNTIME_TEST_110_WAVE15_SLOT14_INITIAL_OWNERSHIP_FIXTURE_FATAL_PARTIAL.json'
stop110=rt('wave15_slot110','Wave15 actor initial inventory fixture stopped before disposable creation',r110,status_note='Actual new-stage loaded and script gate error unexpected original/disposable ownership; no physical action or spawn, exact PID not present after reconnect, runner status unavailable. Diagnostic112 explains extra intended transient bolt.')
edge(sh14,stop110,'first_test_partial','Actual new stage initialized; no gameplay equip defect determined');links[-1]['source_file']=r110
r111='docs/RUNTIME_TEST_111_WAVE15_SATIETY_PASSIVE_INVENTORY_GATE_INCONCLUSIVE.json'
stop111=rt('wave15_sat111','Wave15 passive satiety interrupted by invariant fixture inventory gate',r111,status_note='Native actor healthy normal load, no samples/input/actor modification/save; actual engine clean exit0. Same initial transient inventory issue; no rate or defect claim.')
edge(sat,stop111,'first_test_partial','Actual fixture gate before measurements');links[-1]['source_file']=r111
r112='docs/RUNTIME_TEST_112_WAVE15_ACTOR_BASELINE_TRANSIENT_BOLT_DIAGNOSTIC_VERIFIED.json'
bolt112=rt('wave15_bolt112','CInventoryOwner::spawn_supplies / CSE_ALifeItemBolt::can_save: actual transient bolt',r112,status_note='Three original raw persistent items (torch1/PDA2/PM39450) match native client/CSE parent0; exact native bolt458 physical6 has client parent0 but nil ALife. Original startup and current can_save=false confirmed; expected native ephemeral non-ALife, not gameplay regression. Narrow fixture-only allowance.')
edge(stop110,bolt112,'explains','Actual per-item diagnostic before any action');links[-1]['source_file']=r112
edge(stop111,bolt112,'explains','Shared baseline fixture discrepancy, no game patch');links[-1]['source_file']=r112
r113='docs/RUNTIME_TEST_113_WAVE15_DEFAULT_CONTROLS_NATIVE_TRANSACTION_VISUAL_PASS.json'
ctl113=rt('wave15_controls113','Default controls transaction: native Wave15 full UI return and persisted bindings',r113,status_note='Actual five 153×4 snapshots, first four exact, final all152 configured stock binds and four quick slots, GUI preview/Cancel/Apply returns plus seven actual visual captures, RU four original labels exact, EN original static.')
edge(ctlfix,ctl113,'tested_by','Actual exact isolated Lua guard fixes legitimate no-world Inventory nil; no broad swallowed errors');links[-1]['source_file']=r113
edge(ctl108,ctl113,'resolves','Actual GUI transaction and persistence complete');links[-1]['source_file']=r113
r114='docs/RUNTIME_TEST_114_WAVE15_SLOT14_NATIVE_AUTOPLACEMENT_VISIBLE_SAFETY_PARTIAL.json'
slot114=rt('wave15_slot114','Native fictional inventory slot14: actual full-size item placement and visible cell',r114,status_note='Verified intended transient bolt and three original items, actual native full item ID2476 automatically placed physical14; short2455 ruck, PM39450 slot2 intact. Actual native 1920×1200 visible dedicated non-overlap top cell. near_hostile stopped before reviewed context/hotkey/save/reload, no broad equip proof.')
edge(sh14,slot114,'tested_by','Actual auto-placement and native visual cell scoped PASS; physical re-equip/hotkey/persistence pending');links[-1]['source_file']=r114
edge(bolt112,slot114,'resolves_fixture_gate','Original ephemeral bolt recognized precisely, no new game change');links[-1]['source_file']=r114
r115='docs/RUNTIME_TEST_115_WAVE15_SATIETY_POSITIVE_HEALTH_NATIVE_SCOPED_PASS.json'
sat115=rt('wave15_sat115','CActorCondition::UpdateSatiety: actual original positive health rate',r115,status_note='17 native passive samples, 20.980 game seconds, HP gain .002098948 vs original .002098000 and earlier fraction .001871916. Exact three persistent and scoped bolt, no hits/bleeding/rad/boosters/input/save. Power saturated1, starvation/bleeding/harmfalse cases unobserved.')
edge(sat,sat115,'tested_by','Actual positive health recovery distinguishes original signed positive from modern fraction');links[-1]['source_file']=r115
edge(stop111,sat115,'resolves_fixture_gate','Scoped transient bolt recognized and valid passive window');links[-1]['source_file']=r115
r116='docs/RUNTIME_TEST_116_WAVE15_PRERANDOM_RING_NATIVE_SAVE_RELOAD_PASS.json'
queue116=rt('wave15_queue116','op22_compat pre-random manager: original fixed 1024 ring and actual native save/reload',r116,status_note='Actual original 882 semantic references preserved, 881 existing unaffected, one lazy migration + two native UUID queues, 2048 reads+preview and real binary Marshal. Exact 3x4096 ring bytes and indices persisted then native loaded; two processes clean0. Not exact old entropy sequence or full story proof.')
edge(root,queue116,'contains','Native-game save/reload proof of original queue behavior and new IX migration');links[-1]['source_file']=r116
r117='docs/RUNTIME_TEST_117_WAVE15_OUTFIT_REPAIR_SETUP_VISUAL_PHYSICAL_DEFERRED.json'
rep117=rt('wave15_repair117','Original outfit repair: actual native fixture setup and visible inventory',r117,status_note='Actual client/CSE kit ID2455; novice outfit ID2478 .50, bandit ID2463 .85; original difficulty1 threshold .7667, gain .08333. Real visible inventory and screenshot. Physical held drag unavailable, no repair callback or kit consumption claim. Native clean exit0.')
edge(repair,rep117,'tested_by','Actual setup/visual only; physical repair deferred rather than simulated');links[-1]['source_file']=r117
paired='docs/WAVE15_PAIRED_GAMEDATA_DEPLOYMENT.json'
pair15=rt('wave15_paired_data_deployed','Wave15 final exact paired DEV system, UI, labels, repair Lua, queue and menu guard',paired,status_note='Exact guarded per-file backups and complete 7 groups deployed in DEV after isolated evidence. System c51; schema81d2, verified Lua queue/menu; native Wave15 bin only. Repair actual setup/model, not physical drag; slot14 actual auto+visual, not hand equip/keys/reload. Original untouched.')
for n in (slot114,sat115,ctl113,queue116,rep117):edge(n,pair15,'deployment_evidence','Scoped test evidence; unresolved subscopes explicitly retained');links[-1]['source_file']=paired
for n in (sh14,sat,ctlfix,repair):nodes[n]['status']='dev_paired_deployed_scope_verified_or_partial';nodes[n]['status_note']+=' Exact paired data deployed in DEV; see actual scoped report and remaining tests.'
proof116='pending-candidates/wave15-cse-skeleton/WAVE15_CSE_REFERENCE_PERSISTENCE_PROOF.json'
cse116=rt('wave15_cse_reference_persistence','CSE references: two actual saved creature corpora plus repeated native release',proof116,status_note='448 bounded creatures in each actual save, zero absent targets, old 635 released and three owners cleared; valid 6090 identity and state persisted for three rats; native reload releases new 1763/1909 and matches six owner replacements. No full class or naturally observed offline-online identity claim.')
edge(queue116,cse116,'verified_side_effect','Immutable native save/reload provides actual reference lifecycle evidence without new mutation');links[-1]['source_file']=proof116
edge(root,cse116,'contains','Actual original dynamic reference cleanup and valid unrelated reference persistence');links[-1]['source_file']=proof116
qgap='pending-candidates/wave15-op-quickslot-gap/WAVE15_QUICK_SLOT_CONTRACT_GAP.json'
quickgap=add('wave15_legacy_quick_slot_gap','CQuickSlots / CUIInventoryWnd / ActorQuickSlotUse: original five quick slots missing',qgap,community=runtime_com,community_name=runtime_group,kind='compatibility_gap',status='confirmed_runtime_warning_source_gap',status_note='Report113 actual five missing action warnings; current four IX quick_use actions require modern ActorMenu absent in legacy mode. Original five native entries, original group semantics and five cells require actual native persistence/input and legacy UI, not aliases alone.')
edge(ctl113,quickgap,'exposes','Successful stock controls transaction did not prove original five quick slots');links[-1]['source_file']=qgap
edge(root,quickgap,'contains','Confirmed original feature gap; source candidates in progress');links[-1]['source_file']=qgap
r118='docs/RUNTIME_TEST_118_WAVE15_FRESH_LIVE_NEWGAME_R1_FATAL_BLOCKED.json'
fresh118=rt('wave15_fresh118','Fresh new game exact Wave15 live pair: R1 CRender::apply_object fatal',r118,status_note='Actual clean appdata new world creation, native first sync, actor condition and intro script before native R1 access violation at FStaticRender.cpp:284. No UI action/visual, runner -1, no engine remains; before/after all 58 stage, 704 scripts, 5270 configs, 2 spawns exact.')
edge(pair15,fresh118,'tested_by','Actual fresh default new game found a renderer blocker, not full compatibility proof');links[-1]['source_file']=r118
launch15='docs/WAVE15_MANUAL_R2_LAUNCHER.json'
manual15=rt('wave15_manual_r2','Wave15 R2 native Windows launcher: separate empty-origin manual user profile',launch15,status_note='Actual shortcut created and exact readback, forced -r2; exact 58 build files and paired data, alias and marker-only profile, no imports and no launch. Fresh R2 still untested; default R1 blocker open.')
edge(fresh118,manual15,'workaround','Explicit R2 choice is a manual workaround, not a verified R1 fix or fresh R2 acceptance');links[-1]['source_file']=launch15
beltgap='pending-candidates/legacy-belt-place-change/VERIFY_REPORT.json'
belt15=add('wave16_belt_place_change','CInventory::Belt/Ruck/Slot: original actor belt place-change callback (events 2,4)',beltgap,community=runtime_com,community_name=runtime_group,kind='proposed_patch',status='exact_replay_and_lua_model_pass_uncompiled',status_note='Exact three native source changes and paired Lua readiness guard; original configured callback and real vector transitions; no slot/ruck notification claim. Eleven actual Lua DLL model cases, native build/runtime pending.')
edge(root,belt15,'contains','Restores original actor belt notification, actual immunities dependent on original Lua');links[-1]['source_file']=beltgap
nanogap='pending-candidates/legacy-nano-suit-movement/NATIVE_LEGACY_NANO_SUIT_MOVEMENT.json'
nano15=add('wave16_nano_suit_movement','game_object: run_factor / sprint_factor / set_crash_speeds original nano movement APIs',nanogap,community=runtime_com,community_name=runtime_group,kind='proposed_patch',status='exact_replay_and_models_pass_uncompiled',status_note='Original direct field property aliases onto existing IX API, guarded actor crash setter forwarding actual movement controls. Exact original binder actual Lua DLL mock40 calls/120 writes and 968 model cases; native compile/runtime pending.')
edge(root,nano15,'contains','Original nano movement APIs required before slot notification parity');links[-1]['source_file']=nanogap
edge(belt15,nano15,'related_dependency','Full original slot branch requires these native movement APIs; current belt-only candidate intentionally does not emit slot events');links[-1]['source_file']=nanogap
r1candidate='pending-candidates/r1-reset-lifetime/NATIVE_R1_RESET_LIFETIME.json'
r1fix=add('wave16_r1_reset_lifetime','CRender::Calculate / Render: R1 first reset frame CPU graph lifetime',r1candidate,community=runtime_com,community_name=runtime_group,kind='proposed_patch',status='exact_replay_and_lifetime_model_pass_uncompiled',status_note='First-reset frame renderer skips Render consumption; prior Calculate submitted raw graph pointers. Skip Calculate submission before all graph work, keep reset flag and existing Render consumption. Scope-safe source fix/model PASS; exact crash attribution and actual R1 startup pending native test.')
edge(fresh118,r1fix,'candidate_implementation','Actual R1 noncanonical pROS and proven source stale-graph path; not a blanket null guard');links[-1]['source_file']=r1candidate
qbackend='pending-candidates/wave15-op-quickslot-gap/QUICK_SLOT_BACKEND_MODEL_PROOF.json'
quickbackend=add('wave16_legacy_quick_slot_backend','CActor / ALife storage: original 5 quick-slot refs and input/persistence',qbackend,community=runtime_com,community_name=runtime_group,kind='proposed_patch',status='exact_replay_and_policy_codec_model_pass_uncompiled',status_note='Original five assignments, group cap 2/5/2, stable existing 153 action rows plus five appended originals, existing modern four unchanged. Optional namespaced chunk and exact original v3 section-ref layout semantics, no old OP imports. 35 offline checks PASS; combined legacy UI/native test required.')
edge(quickgap,quickbackend,'candidate_implementation','Original action and real reference semantics, not dead aliases');links[-1]['source_file']=qbackend
qui='pending-candidates/wave15-legacy-quick-ui/after-selection/NATIVE_LEGACY_QUICK_UI.json'
quickui=add('wave16_legacy_quick_slot_ui','CUIInventoryWnd: original five 2x2 quick cells and base 4:3 inventory layout',qui,community=runtime_com,community_name=runtime_group,kind='proposed_patch',status='exact_replay_layout_and_archive_audit_pass_uncompiled',status_note='Original 4049 effective configs and 294 explicit slots exact; separate real quick reference UI; 4:3 restored missing six physical cells and original 14 belt, 16:9 retains original slot layout; sequential exact selection rebase, no native compile/physical drag proof.')
edge(quickgap,quickui,'candidate_implementation','Real original legacy inventory assignment UI independent from modern ActorMenu');links[-1]['source_file']=qui
edge(quickbackend,quickui,'paired_with','Backend and actual legacy inventory UI must be combined');links[-1]['source_file']=qui
slotslua='pending-candidates/legacy-physical-slot-lua/GAMEDATA_LEGACY_PHYSICAL_SLOT_LUA.json'
slotslua15=add('wave16_physical_slot_lua','drrr, fly, xr_conditions, Arny: exact original physical slot query mapping',slotslua,community=runtime_com,community_name=runtime_group,kind='proposed_patch',status='exact_replay_and_actual_lua_model_pass_not_deployed',status_note='Five Lua files and common BINOCULAR=5 map; actual original archive and actor slot arithmetic, 53 actual Lua DLL model cases. Dormant photo predicate literal physical2 retained, no invented quest condition changes; native gameplay unobserved.')
edge(root,slotslua15,'contains','Localized original slot mappings instead of global +1');links[-1]['source_file']=slotslua
npclua='pending-candidates/legacy-npc-knife-slot-lua/GAMEDATA_LEGACY_NPC_KNIFE_SLOT_LUA.json'
npcslots15=add('wave16_npc_knife_slot_lua','rx_knife: original NPC knife inventory cell mapped to physical1',npclua,community=runtime_com,community_name=runtime_group,kind='proposed_patch',status='exact_replay_and_actual_lua_model_pass_not_deployed',status_note='Six exact original calls, active rx_ai installs scheme, 21 modeled inventory selection checks. No change to combat strategy or actual battle proof.')
edge(slotslua15,npcslots15,'analogous_mapping','Original zero-based slot lookup retained in semantics but mapped to IX physical1');links[-1]['source_file']=npclua
wave16data='docs/WAVE16_GAMEDATA_CANDIDATE_DRYRUN.json'
w16dry=rt('wave16_paired_candidate_dryrun','Wave16 combined gamedata candidate dry-run: six groups / 11 exact paths',wave16data,status_note='Actual exact live DEV preimages read, all sequential patch byte replays and final hashes verified in memory, live data untouched. Portable patch/manifest files copied to local repository; future isolated test only.')
for n in (belt15,quickbackend,quickui,slotslua15,npcslots15):edge(n,w16dry,'paired_candidate','Combined exact in-memory replay, not deployment');links[-1]['source_file']=wave16data
routefile='compatibility-audit/GRAPHIFY_WAVE15_FOCUSED_ROUTING.json'
routing=json.loads((ROOT/routefile).read_text(encoding='utf-8-sig'))
assert routing['status']=='READ_ONLY_FOCUSED_ROUTING_VERIFIED_NO_GRAPH_EDITS'
for row in routing['exact_3_direct_edges_to_add']:
 assert row['source'] in nodes and row['target'] in nodes and nodes[row['source']]['label']==row['source_label'] and nodes[row['target']]['label']==row['target_label']
 edge(row['source'],row['target'],row['relation'],row['rationale']);links[-1]['source_file']=row['source_file'];links[-1]['source_location']=row['source_location']
for row in routing['exact_2_new_community_text_nodes']:
 n=row['new_node']; assert n['id'] not in nodes; key=n['id'].removeprefix('op22patch_')
 actual=add(key,n['label'],routefile,community=quest_com,community_name=quest_group,kind=n['kind'],status=n['status'],source_location=n['source_location'],status_note=n['status_note']);assert actual==n['id']
 e=row['profile_edge'];assert e['source'] in nodes and e['target']==actual;edge(e['source'],actual,e['relation'],e['rationale']);links[-1]['source_file']=routefile;links[-1]['source_location']=e['source_location']
for row in routing['new_2_source_document_links_if_desired']:
 n=row['node']; assert hashlib.sha256((ROOT/n['source_file']).read_bytes()).hexdigest()==n['source_sha256']; actual=add(n['id'].removeprefix('op22patch_'),n['label'],n['source_file'],community=quest_com,community_name=quest_group,kind='report',status='read_only_documentation');assert actual==n['id']
 e=row['edge'];assert e['source'] in nodes and e['target']==actual;edge(e['source'],actual,e['relation'],e['rationale']);links[-1]['source_file']=e['source_file']
source16='docs/WAVE16_NATIVE_CHAIN_DEPLOYMENT.json'
w16src=rt('wave16_native_chain','Wave16 source: 103 exact native groups, six additions',source16,status_note='Pinned source replay succeeded; six groups and 20 modified paths, cumulative 174 distinct. First build failed two UI temporary-reference errors only, separate exact correction below.')
edge(w15,w16src,'extends','Wave16 exact pinned native chain, no Git publication');links[-1]['source_file']=source16
for n in (belt15,nano15,r1fix,quickbackend,quickui):edge(n,w16src,'integrated_source','Exact reviewed candidate source group integrated; runtime scope pending');links[-1]['source_file']=source16
err16='docs/WAVE16_BUILD_ATTEMPT1_COMPILE_ERRORS.json'
w16err=rt('wave16_native_compile_errors','Wave16 first attempt: two UI Frect::in cursor reference errors',err16,status_note='Actual MSVC C2665 at UIInventoryWnd.cpp 232 and260 only; R1 renderer compiled, overall xrGame failed, no stage/launch.')
edge(w16src,w16err,'compiled_attempt','Real native compiler evidence, not successful build');links[-1]['source_file']=err16
fix16='docs/WAVE16_NATIVE_COMPILE_FIX_DEPLOYMENT.json'
w16fix=rt('wave16_native_compile_fix','UIInventoryWnd: exact two cursor lvalue compile corrections',fix16,status_note='Named nonconst Fvector2 local preserves hit test and lazy guard, exact source replay full chain104/174, no behavior expansion.')
edge(w16err,w16fix,'resolves','Actual compiler signature mismatch resolved at exact same callsites');links[-1]['source_file']=fix16
build16='docs/WAVE16_BUILD_VERIFIED.json'
w16build=rt('wave16_native_build','Wave16 native build success: 238022 xrGame functions and 8 PE/PDB pairs',build16,status_note='Actual full fresh xrGame LTCG compile complete exit0, no compiler errors. Exact 8 PE/PDB including changed R1 renderer; new binaries not yet game-tested.')
edge(w16fix,w16build,'compiled_as','Exact corrected native chain verified by successful independent MSVC build');links[-1]['source_file']=build16
stage16='docs/WAVE16_BUILD_STAGE.json'
w16stage=rt('wave16_native_stage','Wave16 new bin: 58 exact files',stage16,status_note='Separate DEV bin_ixray_wave16 created and byte-verified, prior Wave15 and original unchanged. No native launch or paired live replacement.')
edge(w16build,w16stage,'staged_as','Exact file hashes checked after copy');links[-1]['source_file']=stage16
iso16='docs/WAVE16_ISOLATED_DATA_PREPARED.json'
w16iso=rt('wave16_isolated_pair','Wave16 isolated scripts/configs: 704/5270 files exact 11 changes',iso16,status_note='Actual independent isolated scripts/configs copy, exact six-group postimages, fresh marker-only appdata, original auto-pause, no imports, no probes, no game launched. Wave15 shared live data untouched.')
edge(w16dry,w16iso,'prepared_as','Actual new candidate data tree verified separately');links[-1]['source_file']=iso16
lua16='docs/WAVE16_ISOLATED_LUA_SYNTAX.json'
w16lua=rt('wave16_lua_syntax','Lua native compiler: all 664 isolated scripts parse with zero errors',lua16,status_note='Actual Lua DLL syntax compile only, no script execution or native API or gameplay proof.')
edge(w16iso,w16lua,'verified_by','All actual .script files compiled by pinned native Lua parser');links[-1]['source_file']=lua16
launch16='docs/WAVE16_MANUAL_TEST_R2_LAUNCHER.json'
w16launch=rt('wave16_manual_candidate_launcher','OP-2.2 Wave16 TEST R2.lnk: verified isolated manual candidate',launch16,status_note='Actual new native shortcut with exact R2 command, separate Wave16 stage and candidate alias, empty-origin profile. No game launched or actual fresh R2/R1 re-test, preserve Wave15 fallback.')
for n in (w16stage,w16iso,w16lua):edge(n,w16launch,'paired_with','Separate user-facing manual candidate only, not verified gameplay');links[-1]['source_file']=launch16
launch16r1='docs/WAVE16_MANUAL_TEST_R1_LAUNCHER.json'
w16r1=rt('wave16_manual_candidate_r1','Wave16 TEST R1: separate fresh default renderer test profile',launch16r1,status_note='Actual second shortcut created, no user.ltx/imports and no -r2; preserves R2 profile. R1 source fix compiled; fresh R1 actual new-game retest not launched.')
edge(w16stage,w16r1,'prepared_for','Manual exact R1 test remains pending; not actual repair proof');links[-1]['source_file']=launch16r1
cse17p='pending-candidates/legacy-cse-weapon-v137/ACTUAL_NATIVE_V137_WEAPON_CODEC_VERIFIED.json'
cse17=add('wave17_cse_v137_item_codec','m_netpk: exact native v137 weapon item STATE and UPDATE wire alignment',cse17p,community=runtime_com,community_name=runtime_group,kind='proposed_patch',status='actual_raw_roundtrip_and_lua_model_pass_not_runtime_verified',status_note='414 actual native saved records round-tripped exact, 42 old addon-state reads wrong; 4 unaffected actual controls +30 modeled nonzero variants/modes. Actual original safe storage and addon Lua consumers; old OP saves excluded. Native gameplay not tested.')
edge(root,cse17,'contains','Actual v137 format evidence from existing immutable isolated native save corpus');links[-1]['source_file']=cse17p
mirror17p='pending-candidates/legacy-cse-addon-mirror/ACTUAL_ORIGINAL_CALLER_MIRROR_VERIFIED.json'
mirror17=add('wave17_cse_addon_mirror','rx_addons: original clone conversion same-field STATE/UPDATE mirror',mirror17p,community=runtime_com,community_name=runtime_group,kind='proposed_patch',status='actual_lua_model_pass_not_runtime_verified',status_note='Exact original effective archive and native field assignment ordering proved preexisting caller limitation; 128 modeled cases, only requested addon flag mirrored at actual caller, no global field sync.')
edge(cse17,mirror17,'separate_consumer_fix','Codec wire parity separate from original caller behavior; do not globally mirror fields');links[-1]['source_file']=mirror17p
hud17p='pending-candidates/wave17-legacy-quick-hud-display/NATIVE_LEGACY_QUICK_HUD_DISPLAY.json'
hud17=add('wave17_quick_hud_display','CUIMainIngameWnd: original five quick references, count, key, visibility',hud17p,community=runtime_com,community_name=runtime_group,kind='proposed_patch',status='exact_replay_and_original_asset_checks_pass',status_note='Original five HUD cells separate from stock modern four; actual asset atlas and layout anchors, dedicated two settings defaults ON. Original HUD options profile access and ultrawide21 remain pending, no actual visual proof.')
edge(quickbackend,hud17,'displayed_by','Actual native references and owned count, original key labels and visibility');links[-1]['source_file']=hud17p
an17p='pending-candidates/wave17-legacy-quick-hud-animation/ANIMATION_MODEL_VERIFIED.txt'
an17=add('wave17_quick_hud_animation','CQuickSlots / LALib: original quick-use blink on confirmed native success',an17p,community=runtime_com,community_name=runtime_group,kind='proposed_patch',status='exact_replay_and_model_pass',status_note='Original actual ui_slow_blinking asset byte-identical; continual clock/absolute phase, native success confirmed, default2000 ms range0..8000. Async use-only dispatch intentionally excluded; exact models, not live visual proof.')
edge(hud17,an17,'animates','Exact original asset and confirmed use notification; no inferred async success');links[-1]['source_file']=an17p
state17p='pending-candidates/legacy-game-item-state-wave16/NATIVE_LEGACY_GAME_ITEM_STATE.json'
state17=add('wave17_game_item_state','game_object::get_weapon_state / EWeaponStates: original logical state compatibility',state17p,community=runtime_com,community_name=runtime_group,kind='proposed_patch',status='exact_replay_and_actual_lua_model_pass',status_note='9 exact logical common mappings, original 16 enum entries, actual Lua DLL model all 256 candidates; unknown sentinel 255 not guessed. Active read-only original caller; native callback dispatch held.')
edge(root,state17,'contains','Original named item-state API not raw alias');links[-1]['source_file']=state17p
src17='docs/WAVE17_NATIVE_CHAIN_DEPLOYMENT.json'
w17src=rt('wave17_native_chain','Wave17 native source exact chain: 107 groups /176 paths',src17,status_note='Three new groups on five distinct paths, exact pinned replay; local slot/nano held due direct-drop lifecycle. No Git publication.')
edge(w16fix,w17src,'extends','Wave17 independent source freeze over exact 104-group Wave16');links[-1]['source_file']=src17
for n in (hud17,an17,state17):edge(n,w17src,'integrated_source','Exact reviewed source group now in local chain');links[-1]['source_file']=src17
build17='docs/WAVE17_BUILD_VERIFIED.json'
w17build=rt('wave17_native_build','Wave17 successful native build: 238081 xrGame functions /8 PE-PDB',build17,status_note='Actual MSVC full code generation and link exit0, no errors. Eight exact PE/PDB pairs incl R1; no native launch or full gameplay proof.')
edge(w17src,w17build,'compiled_as','Verified source chain compiled independently');links[-1]['source_file']=build17
stage17='docs/WAVE17_BUILD_STAGE.json'
w17stage=rt('wave17_native_stage','Wave17 new bin: 58 exact files',stage17,status_note='Actual separate bin_ixray_wave17, exact files; no prior stage overwritten, shared live Wave15 unchanged.')
edge(w17build,w17stage,'staged_as','Exact PE/PDB and stage hash readback');links[-1]['source_file']=stage17
pair17='docs/WAVE17_ISOLATED_DATA_PREPARED.json'
w17pair=rt('wave17_isolated_pair','Wave17 isolated v137 item and HUD data: three groups / four paths',pair17,status_note='Actual 704 scripts/5270 configs copied from exact untouched Wave16 isolated tree; only 4 verified changes, fresh marker-only appdata, original auto-pause. No game launch, do not mix Wave17 with shared Wave15 config.')
for n in (cse17,mirror17,hud17):edge(n,w17pair,'paired_candidate','Exact independent data candidate applied only to new isolated tree');links[-1]['source_file']=pair17
lua17='docs/WAVE17_ISOLATED_LUA_SYNTAX.json'
w17lua=rt('wave17_lua_syntax','Lua native compiler: 664 isolated scripts parse with zero errors',lua17,status_note='Actual native Lua DLL syntax only, no execution or runtime compatibility proof.')
edge(w17pair,w17lua,'verified_by','Actual all .script native parser pass');links[-1]['source_file']=lua17
launch17='docs/WAVE17_MANUAL_TEST_R2_LAUNCHER.json'
w17launch=rt('wave17_manual_test_r2','OP-2.2 Wave17 TEST R2.lnk: separate newest manual candidate',launch17,status_note='Actual shortcut created and readback exact; separate native stage and isolated data alias, new empty-origin profile. No actual R2 launch/visual, previous candidates unchanged.')
for n in (w17stage,w17pair,w17lua):edge(n,w17launch,'paired_with','Latest manual test candidate; gameplay pending');links[-1]['source_file']=launch17
slot18p='pending-candidates/legacy-local-slot-callback-ordinary/VERIFY_REPORT.json'
slot18=add('wave18_ordinary_local_slot_events','Inventory / callback_ui: scoped original ordinary outfit and portable PNV slot events',slot18p,community=runtime_com,community_name=runtime_group,kind='proposed_patch',status='exact_replay_and_lua_models_pass',status_note='Real original slot1/3 and RTTI with original captured callback; exact Lua/model proof44 and200 predicate cases, Nano explicitly rejected native+Lua, no binder modification; quest/ruck/forced ownership held. Native runtime pending.')
edge(nano15,slot18,'bounded_alternative','Ordinary/PNV-only subset; Nano excluded until full real removal lifecycle');links[-1]['source_file']=slot18p
drop18p='pending-candidates/legacy-dressed-outfit-drop/opt-in/VERIFY_REPORT.json'
drop18=add('wave18_legacy_dressed_outfit_drop','CUIInventoryWnd: original dressed outfit direct Drop restriction, dedicated OP opt-in',drop18p,community=runtime_com,community_name=runtime_group,kind='proposed_patch',status='exact_replay_and_scope_models_pass',status_note='Original actual inventory bag/slot identity and menu policy; explicit `legacy_dressed_outfit_drop=true` config, absent/false modern stock unaffected. Current ordinary UI context/key/trash/grouped drop gated; no global script/native forced ownership restriction, trade/stash separate.')
edge(slot18,drop18,'related_lifecycle','Original normal outfit removal policy; no Nano activation until complete lifecycle');links[-1]['source_file']=drop18p
hudset18p='pending-candidates/wave17-legacy-quick-hud-settings/GAMEDATA_LEGACY_QUICK_HUD_SETTINGS.json'
hudset18=add('wave18_legacy_quick_hud_settings','ui_mm_opt_creator: original 3 actual HUD visibility/animation commands',hudset18p,community=runtime_com,community_name=runtime_group,kind='proposed_patch',status='actual_lua_syntax_and_model_pass',status_note='Original RU/EN labels, native mask on/off and integer range0..8000, existing generic option save/cancel/reload and actual command availability, full profile manager still disabled not fake. Actual menu not tested.')
edge(hud17,hudset18,'configured_by','Genuine native HUD settings surfaced using supported original generic options');links[-1]['source_file']=hudset18p
angle18p='pending-candidates/legacy-fixed-physics-cse-angle/GAMEDATA_LEGACY_FIXED_PHYSICS_CSE_ANGLE.json'
angle18=add('wave18_physics_cse_angle','bind_physic_object: original CSE direction raw Euler alias mapped to IX angle',angle18p,community=runtime_com,community_name=runtime_group,kind='proposed_patch',status='actual_raw_and_lua_models_pass',status_note='Exact one-line Lua substitution, 8828 actual saved props orientation evidence, 189 original/candidate Lua DLL model cases, exact raw same native setter. Actual conditional drift/clone runtime untested; no physical mutation.')
edge(root,angle18,'contains','Source-proven conditional original physics restore compatibility gap');links[-1]['source_file']=angle18p
source18='docs/WAVE18_NATIVE_CHAIN_DEPLOYMENT.json'
w18src=rt('wave18_native_source','Wave18 exact native chain: 109 groups/176 paths',source18,status_note='Two reviewed native groups applied on 7 existing paths; ordinary/PNV slot callback and dedicated OP dressed outfit drop policy only. Nano, broad V2, trade/stash held.')
edge(w17src,w18src,'extends','Exact pinned sequential Wave18 chain, no Git publication');links[-1]['source_file']=source18
for n in (slot18,drop18):edge(n,w18src,'integrated_source','Exact source scope applied before native build');links[-1]['source_file']=source18
build18='docs/WAVE18_BUILD_VERIFIED.json'
w18build=rt('wave18_native_build','Wave18 successful MSVC native build: 238092 xrGame functions /8 PE-PDB',build18,status_note='Actual fresh full compile/link exit0, no errors; exact eight native PE/PDB, no gameplay acceptance.')
edge(w18src,w18build,'compiled_as','Exact reviewed Wave18 source verified by actual native compile');links[-1]['source_file']=build18
stage18='docs/WAVE18_BUILD_STAGE.json'
w18stage=rt('wave18_native_stage','Wave18 new bin: 58 exact files',stage18,status_note='Separate actual bin_ixray_wave18, all hashes verified, previous bins and shared live data untouched; no game run.')
edge(w18build,w18stage,'staged_as','Exact separate candidate stage and readback');links[-1]['source_file']=stage18
pair18='docs/WAVE18_ISOLATED_DATA_PREPARED.json'
w18pair=rt('wave18_isolated_pair','Wave18 isolated data: four groups/five paths on exact Wave17 clone',pair18,status_note='Actual separate 704 scripts/5270 configs, only 5 exact source changes, marker-only empty-origin profile, original pause unchanged, no script probes/imports/game.')
for n in (slot18,drop18,hudset18,angle18):edge(n,w18pair,'paired_candidate','Exact applied only to new isolated tree, no shared Wave15 changes');links[-1]['source_file']=pair18
lua18='docs/WAVE18_ISOLATED_LUA_SYNTAX.json'
w18lua=rt('wave18_lua_syntax','Lua native compiler Wave18: 664 scripts, zero syntax errors',lua18,status_note='Actual native Lua DLL parser compile only, no execution or gameplay proof.')
edge(w18pair,w18lua,'verified_by','All actual isolated .script files syntax pass');links[-1]['source_file']=lua18
launch18='docs/WAVE18_MANUAL_TEST_R2_LAUNCHER.json'
w18launch=rt('wave18_manual_test_r2','OP-2.2 Wave18 TEST R2.lnk: newest separate manual candidate',launch18,status_note='Actual exact verified R2 native stage, dedicated isolated data alias and empty appdata; no launch, fresh R2/R1 runtime pending. Prior candidates retained.')
for n in (w18stage,w18pair,w18lua):edge(n,w18launch,'paired_with','Newest manual candidate, not runtime acceptance');links[-1]['source_file']=launch18
act19p='pending-candidates/legacy-activate-slot-wave19/OFFLINE_TRANSIENT_AUTHORIZATION_MODEL.json'
act19=add('wave19_legacy_activate_slot','CInventory::Activate / game_object::activate_slot(slot,bool): original delayed blocked-slot bypass',act19p,community=runtime_com,community_name=runtime_group,kind='proposed_patch',status='exact_replay_and_exhaustive_model_pass',status_note='Original extra bool bypasses blocked-slot predicate, not modern force immediate. Transient exact request/owner/item identity and epoch, cancellation/reset/replacement guards; 98,712 states, 2,039,256 model transitions, 359,904 stock parity. One-arg and ordinary stock preserved, rare replacement denied rather than transferring authorization; no serialization change. Native runtime pending.')
edge(state17,act19,'related_dependency','Original active state binder requires correct legacy optional activation semantics; generic state callback remains held');links[-1]['source_file']=act19p
statehold='pending-candidates/legacy-game-item-state-event-audit/OFFLINE_SYNCHRONOUS_CAMERA_CHAIN_AND_PROXY_AUDIT.json'
statehold19=add('wave19_state_event_hold','Original on_state_change: pre-set state callback and synchronous authored info chain',statehold,community=runtime_com,community_name=runtime_group,kind='compatibility_gap',status='confirmed_source_gap_held_lifetime',status_note='Original exact virtual callback before state set; current native event proxies not equivalent, real camera authored info action then broad synchronous actor Lua callbacks. No invented dispatch or unproven lifecycle broad fix.')
edge(act19,statehold19,'does_not_resolve','Correct activation arity alone does not establish safe original state callback lifetime');links[-1]['source_file']=statehold
tradehold='pending-candidates/legacy-trade-equipped-controls-audit/SOURCE_AUDIT.json'
trade19=add('wave19_trade_equipped_hold','Original ui_show_trade_sb / ui_allow_operations_tsb: equipped offer/cancel transaction',tradehold,community=runtime_com,community_name=runtime_group,kind='compatibility_gap',status='confirmed_source_difference_held_transaction',status_note='Original real ON/OFF defaults, projected equipped cells inspect/red/singleton and UI-only offer/cancel. Current legacy cancel may move real item to ruck or reject due bag volume; hold actual flags until owner/cell/transaction parity. No generic modern restriction.')
edge(drop18,trade19,'related_lifecycle','Original equipment ownership paths and trade UI transaction separate, Nano not enabled');links[-1]['source_file']=tradehold
source19='docs/WAVE19_NATIVE_CHAIN_DEPLOYMENT.json'
w19src=rt('wave19_native_source','Wave19 exact native chain: 110 groups/177 paths',source19,status_note='Single independently reviewed legacy activation API group across six paths exact pinned replay; no new gamedata or Git publication.')
edge(w18src,w19src,'extends','Wave19 exact source chain over verified Wave18');links[-1]['source_file']=source19
edge(act19,w19src,'integrated_source','Exact reviewed transient authorization candidate integrated into local source');links[-1]['source_file']=source19
build19='docs/WAVE19_BUILD_VERIFIED.json'
w19build=rt('wave19_native_build','Wave19 successful native build: 238160 xrGame functions /8 PE-PDB',build19,status_note='Actual fresh full compile and link exit0, no errors; exact 8 PE/PDB including R1. Legacy optional activation code compiled, no actual gameplay acceptance.')
edge(w19src,w19build,'compiled_as','Exact Wave19 native source verified by actual full compile');links[-1]['source_file']=build19
stage19='docs/WAVE19_BUILD_STAGE.json'
w19stage=rt('wave19_native_stage','Wave19 new bin: 58 exact files',stage19,status_note='Separate actual bin_ixray_wave19, byte verified, prior stages and original/live data untouched; no game launched.')
edge(w19build,w19stage,'staged_as','Exact stage and PE/PDB evidence');links[-1]['source_file']=stage19
alias19='docs/WAVE19_SHARED_DATA_ALIAS_PREPARED.json'
w19alias=rt('wave19_exact_shared_data','Wave19 exact unchanged Wave18 script/config roots, separate empty appdata',alias19,status_note='704 scripts/5270 configs exact byte tree identity, zero data changes, new alias and marker-only appdata, previous profiles preserved. Prior Wave18 Lua syntax pass applies to same bytes.')
edge(w18pair,w19alias,'shared_unchanged','No duplicate static data; separate user save profile');links[-1]['source_file']=alias19
launch19='docs/WAVE19_MANUAL_TEST_R2_LAUNCHER.json'
w19launch=rt('wave19_manual_test_r2','OP-2.2 Wave19 TEST R2.lnk: newest separate native candidate',launch19,status_note='Actual verified manual shortcut, distinct Wave19 native bin and empty appdata alias with exact shared Wave18 tested syntax data. No launch, fresh R2/R1 runtime pending; older candidates retained.')
for n in (w19stage,w19alias):edge(n,w19launch,'paired_with','Newest manual candidate, not runtime acceptance');links[-1]['source_file']=launch19
g["nodes"]=list(nodes.values());g["links"]=links
G.write_text(json.dumps(g,ensure_ascii=False,separators=(',',':')),encoding='utf-8',newline='\n')
f=[''];r=[''];c=[''];fm={'':0};rm={'':0};cm={'':0}
def intern(v,arr,idx):
 if v not in idx:idx[v]=len(arr);arr.append(v)
 return idx[v]
idx={n['id']:i for i,n in enumerate(g['nodes'])}
nr=[[n['id'],n['label'],intern(n.get('source_file',''),f,fm),n.get('source_location',''),n.get('file_type','concept'),n['community']] for n in g['nodes']]
er=[[idx[e['source']],idx[e['target']],intern(e['relation'],r,rm),intern(e['confidence'],c,cm),intern(e.get('source_file',''),f,fm),e.get('source_location','')] for e in links]
labels={n['community']:n['community_name'] for n in g['nodes']}
(A/'graph-detail-data.js').write_text('window.OP22_GRAPH='+json.dumps({'root':'.','files':f,'originals':{},'relations':r,'confidence':c,'labels':labels,'nodes':nr,'edges':er},ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf-8',newline='\n')
tpl=(A/'graph-detail.html').read_text(encoding='utf-8-sig')
tpl=re.sub(r'function linkPath[^\n]*',lambda _: 'function linkPath(p){if(!p)return "";let k=p.replaceAll(String.fromCharCode(92),"/");if(k.startsWith("graphify-op22/ixray-source/"))k=".local/ixray-source/"+k.slice("graphify-op22/ixray-source/".length);return new URL(k,new URL("../../",location.href)).href;}',tpl,count=1)
tpl=re.sub(r'<title>.*?</title>','<title>OP-2.2 / IX-Ray — API audit</title>',tpl,count=1)
(A/'graph-detail.html').write_text(tpl,encoding='utf-8',newline='\n')
# Real named overview: retain every API, verified finding, class/binary binding, config/resource and patch node,
# plus one representative callsite per API. The full graph never loses nodes.
take={n["id"] for n in g["nodes"] if n.get("kind")!="callsite"}
one=set()
for e in links:
 n=nodes[e["source"]];target=nodes[e["target"]]
 if n.get("kind")=="callsite" and target.get("kind")=="api" and target['id'] not in one:
  take.add(n["id"]);one.add(target['id'])
overview={'directed':True,'multigraph':False,'graph':{},'nodes':[n for n in g['nodes'] if n['id'] in take],'links':[e for e in links if e['source'] in take and e['target'] in take],'hyperedges':[]}
tmp=ROOT/'.local'/'audit-overview';tmp.mkdir(parents=True,exist_ok=True)
(tmp/'graph.json').write_text(json.dumps(overview,ensure_ascii=False,separators=(',',':')),encoding='utf-8',newline='\n')
(tmp/'.graphify_labels.json').write_text(json.dumps(labels,ensure_ascii=False),encoding='utf-8',newline='\n')
print(json.dumps({'full_nodes':len(nodes),'full_edges':len(links),'overview_nodes':len(overview['nodes']),'overview_edges':len(overview['links'])}))

