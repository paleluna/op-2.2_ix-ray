"""Read-only exact extended Wave13 native + gamedata replay from live verified Wave12.
Does not apply patches, compile, launch a game, or change live source/gamedata.
"""
from pathlib import Path
import argparse,hashlib,json,re,subprocess,sys,collections
R=Path(__file__).resolve().parents[2];p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',required=True,type=Path);a=p.parse_args();dev=a.game_root.resolve(strict=True);assert dev.name.casefold().endswith(' dev') and (dev/'gamedata').is_dir()
repo=R;src=repo/'.local/ixray-source';pending=repo/'pending-candidates';sys.path.insert(0,str(repo/'tools'));from verify_native_patch_chain import apply_delta,BASE
sha=lambda x:hashlib.sha256(x).hexdigest();assert subprocess.check_output(['git','-C',str(src),'rev-parse','HEAD']).decode().strip()==BASE
stages=[
 ('inventory-radiation-wave12','op22-native-inventory-radiation.patch','NATIVE_INVENTORY_RADIATION.json'),
 ('item-condition-sync/after-radiation-v137','op22-native-item-condition-sync.patch','NATIVE_ITEM_CONDITION_SYNC.json'),
 ('cse-set-health','op22-native-cse-set-health.patch','NATIVE_CSE_SET_HEALTH.json'),
 ('monster-species','op22-native-monster-species.patch','NATIVE_MONSTER_SPECIES_AFTER_RADIATION.json'),
 ('wave13-ui-chain/item-use-only','op22-native-item-use-only.patch','NATIVE_ITEM_USE_ONLY.json'),
 ('wave13-ui-chain/script-grid-core','op22-native-script-grid-core.patch','NATIVE_SCRIPT_GRID_CORE.json'),
 ('wave13-ui-chain/script-grid-tombstone-guard','op22-native-script-grid-tombstone-guard.patch','NATIVE_SCRIPT_GRID_TOMBSTONE_GUARD.json'),
 ('wave13-ui-chain/script-grid-legacy-layout','op22-native-script-grid-legacy-layout.patch','NATIVE_SCRIPT_GRID_LEGACY_LAYOUT.json'),
 ('restrictor-release-cleanup','op22-native-restrictor-release-cleanup.patch','NATIVE_RESTRICTOR_RELEASE_CLEANUP.json'),
 ('wave12-pda-addon-lifecycle/after-menu-null','op22-native-pda-addon-lifecycle.patch','NATIVE_PDA_ADDON_LIFECYCLE.json'),
 ('wave12-default-controls/native-default-controls-transaction','op22-native-default-controls-transaction.patch','NATIVE_DEFAULT_CONTROLS_TRANSACTION.json'),
 ('actor-info-move-gate','op22-native-actor-info-move-gate.patch','NATIVE_ACTOR_INFO_MOVE_GATE.json')]
luastages=[
 ('inventory-radiation-wave12','op22-gamedata-inventory-radiation-v137.patch','GAMEDATA_INVENTORY_RADIATION_V137.json','3100f27c8cc4845c6c7c41ce7669c16308402aa1ebd62b2e4d8b18d6fe951d4f'),
 ('wave12-pda-addon-lifecycle/after-menu-null','op22-gamedata-pda-addon-lifecycle.patch','GAMEDATA_PDA_ADDON_LIFECYCLE.json','b8563a7109447ea88070b60c7b1aa365bf2e4d43b493a78520fc8af6c9786761'),
 ('wave12-default-controls/gamedata-default-controls-transaction','op22-gamedata-default-controls-transaction.patch','GAMEDATA_DEFAULT_CONTROLS_TRANSACTION.json','f22f89ded3e1aaa3e70e1c301f4e3e528c049c316755565993432baab9bafc29')]
state={};steps=[];seen=set();paths=collections.defaultdict(list);initial={}
def read_stage(folder,patch,manifest,native=True):
 p=pending/folder/patch;m=json.loads((pending/folder/manifest).read_text(encoding='utf-8-sig'));raw=p.read_bytes();assert sha(raw)==m['patch_sha256'],f'patch hash mismatch {folder}';assert not native or m['source_commit']==BASE,f'commit mismatch {folder}';parts={}
 for x in re.split(rb'(?m)^--- a/',raw)[1:]:
  rel=x.splitlines()[0].decode();assert rel not in parts,rel;parts[rel]=re.split(rb'(?m)^diff --git ',x,1)[0]
 assert set(parts)=={x['file'] for x in m['files']},f'manifest/diff mismatch {folder}';assert len(parts)==len(m['files']);return m,parts
folder='start-stop-menu-null';mp='op22-native-start-stop-menu-null.patch';mm='NATIVE_START_STOP_MENU_NULL.json';m,parts=read_stage(folder,mp,mm);seen.add(m['patch_sha256']);menu=[]
for rec in m['files']:
 rel=rec['file'];backup=repo/'.local/native-exact-backup'/m['patch_sha256']/rel;old=backup.read_bytes();assert sha(old)==rec['before_sha256'];new=apply_delta(old,parts[rel]);assert sha(new)==rec['after_sha256'] and (src/rel).read_bytes()==new;state[rel]=new;initial[rel]=new;menu.append({'file':rel,'before_sha256':sha(old),'after_sha256':sha(new)});paths[rel].append({'folder':folder,'before':sha(old),'after':sha(new),'already_deployed':True})
for folder,patch,manifest in stages:
 m,parts=read_stage(folder,patch,manifest);assert m['patch_sha256'] not in seen;req=m.get('requires_previous_patch_sha256',[]);req=[req] if isinstance(req,str) else req;assert set(req)<=seen,f'ordered dependency missing {folder} {set(req)-seen}';seen.add(m['patch_sha256']);rows=[]
 for rec in m['files']:
  rel=rec['file'];old=state.get(rel)
  if old is None:old=(src/rel).read_bytes();initial[rel]=old
  assert sha(old)==rec['before_sha256'],f'preimage mismatch {folder} {rel} actual {sha(old)} expected {rec["before_sha256"]}';new=apply_delta(old,parts[rel]);assert sha(new)==rec['after_sha256'],f'postimage mismatch {folder} {rel}';state[rel]=new;rows.append({'file':rel,'before_sha256':sha(old),'after_sha256':sha(new)});paths[rel].append({'folder':folder,'before':sha(old),'after':sha(new),'already_deployed':False})
 steps.append({'folder':folder,'patch':patch,'manifest':manifest,'patch_sha256':m['patch_sha256'],'requires_previous':req,'files':rows})
# Verify disjointness between requested independent UI branches. The prior Wave12
# menu/holder overlap is intentional and explicitly replayed above.
by_folder={s['folder']:{r['file'] for r in s['files']} for s in steps};requested=['wave13-ui-chain/item-use-only','wave13-ui-chain/script-grid-core','wave13-ui-chain/script-grid-tombstone-guard','wave13-ui-chain/script-grid-legacy-layout'];others=['restrictor-release-cleanup','wave12-pda-addon-lifecycle/after-menu-null','wave12-default-controls/native-default-controls-transaction','actor-info-move-gate']
disjoint={f'{x} vs {y}':sorted(by_folder[x]&by_folder[y]) for x in requested for y in others};assert not any(disjoint.values()),disjoint
# Check exact unchanged current live gamedata preimages; three optional companions
# only pair with their respective native groups, and v137 radiation requires a476.
ls={};lsteps=[];lseen=set();lpaths=collections.defaultdict(list)
for folder,patch,manifest,nativesha in luastages:
 m,parts=read_stage(folder,patch,manifest,native=False);assert m['patch_sha256'] not in lseen and nativesha in seen;lseen.add(m['patch_sha256']);rows=[]
 req=m.get('requires_base_patch_sha256');base_backup_verified=False
 for rec in m['files']:
  rel=rec['file'];rp=Path(rel);assert not rp.is_absolute() and '..' not in rp.parts and rp.parts[0]=='gamedata';target=(dev/rp).resolve(strict=True);assert target.is_relative_to((dev/'gamedata').resolve());old=ls.get(rel)
  if old is None:old=target.read_bytes()
  assert sha(old)==rec['before_sha256'],f'gamedata preimage mismatch {folder} {rel} actual {sha(old)} expected {rec["before_sha256"]}';new=apply_delta(old,parts[rel]);assert sha(new)==rec['after_sha256'],f'gamedata postimage mismatch {folder} {rel}';ls[rel]=new;rows.append({'file':rel,'before_sha256':sha(old),'after_sha256':sha(new)});lpaths[rel].append(folder)
  if req:
   # Existing Wave11 base guard patch was actually deployed, use exact guarded backup
   # to show its bytes remain recoverable on paths it changed; other companion files
   # may originate from the separately applied native-bindings gamedata patch.
   bak=repo/'.local/gamedata-patch-backup'/req/rp
   if bak.is_file():base_backup_verified=True
 if req:assert (repo/'.local/gamedata-patch-backup'/req).is_dir() and base_backup_verified,f'mandatory base gamedata patch backup missing {folder}'
 lsteps.append({'folder':folder,'patch':patch,'manifest':manifest,'patch_sha256':m['patch_sha256'],'requires_native_sha256':nativesha,'requires_existing_base_gamedata_sha256':req,'base_backup_verified_if_required':base_backup_verified,'files':rows})
assert not any(len(x)>1 for x in lpaths.values()),lpaths
native_overlaps={rel:s for rel,s in paths.items() if len(s)>1};assert not any(len(s)>1 and s[-1]['folder']==s[-2]['folder'] for s in paths.values())
print(json.dumps({'status':'PASS exact read-only FROZEN 12-group Wave13 sequential native+gamedata replay (not deployed/build/runtime)','current_wave12_menu_guard_sha256':'75bc74e6f00999b34453560ea9849ae2653f290f0ef99700f3eb48cce9c57fd4','already_deployed_menu_files':menu,'next_native_patch_count':len(steps),'next_native_file_steps':sum(len(x['files']) for x in steps),'next_native_unique_paths':len(set().union(*by_folder.values())),'all_native_preview_unique_paths_including_menu':len(state),'native_steps':steps,'native_overlap_chains':native_overlaps,'requested_ui_vs_release_pda_defaults_overlap':disjoint,'gamedata_patch_count':len(lsteps),'gamedata_file_count':len(ls),'gamedata_steps':lsteps,'notes':['Order is exact sequential replay only, root chooses actual batch. Grid V4 SHA671c8f5b supersedes V3; immediate tombstone guard c7f9dac9 and separate charger legacy layout patch required. Native v137 radiation must pair with a476→ed00 m_netpk; never use v137 schema with v136 binary.','Use only rebased UI item/grid, species-after-radiation, condition-after-radiation, PDA-after-menu manifests. Standalone duplicate patch hashes must never also be applied; backup keyed by patch hash.','Defaults and PDA gamedata companions require respective native exports and exact current preimages; keep optional pair together. Other independent future source edits may change preimages and need rebase.']},indent=2))


