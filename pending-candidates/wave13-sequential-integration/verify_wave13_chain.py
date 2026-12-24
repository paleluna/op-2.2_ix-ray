"""Read-only exact sequential Wave13 source replay from live verified Wave12. No source or patch application."""
from pathlib import Path
import hashlib,json,re,subprocess,sys
repo=Path(__file__).resolve().parents[2];src=repo/'.local/ixray-source';pending=repo/'pending-candidates';sys.path.insert(0,str(repo/'tools'));from verify_native_patch_chain import apply_delta,BASE
sha=lambda x:hashlib.sha256(x).hexdigest();assert subprocess.check_output(['git','-C',str(src),'rev-parse','HEAD']).decode().strip()==BASE
stages=[
 ('inventory-radiation-wave12','op22-native-inventory-radiation.patch','NATIVE_INVENTORY_RADIATION.json'),
 ('item-condition-sync/after-radiation-v137','op22-native-item-condition-sync.patch','NATIVE_ITEM_CONDITION_SYNC.json'),
 ('cse-set-health','op22-native-cse-set-health.patch','NATIVE_CSE_SET_HEALTH.json'),
 ('monster-species','op22-native-monster-species.patch','NATIVE_MONSTER_SPECIES_AFTER_RADIATION.json'),
 ('restrictor-release-cleanup','op22-native-restrictor-release-cleanup.patch','NATIVE_RESTRICTOR_RELEASE_CLEANUP.json'),
 ('wave12-pda-addon-lifecycle/after-menu-null','op22-native-pda-addon-lifecycle.patch','NATIVE_PDA_ADDON_LIFECYCLE.json')]
state={};steps=[];seen=set()
def read_stage(folder,patch,manifest):
 p=pending/folder/patch;m=json.loads((pending/folder/manifest).read_text(encoding='utf-8-sig'));raw=p.read_bytes();assert sha(raw)==m['patch_sha256'] and m['source_commit']==BASE;parts={x.splitlines()[0].decode():re.split(rb'(?m)^diff --git ',x,1)[0] for x in re.split(rb'(?m)^--- a/',raw)[1:]};assert set(parts)=={x['file'] for x in m['files']};return m,parts
# Verify menu guard already applied by root: backup exact before, replay exact after,
# matching live Wave12. PDA later rebase must consume this after, not old baseline.
folder='start-stop-menu-null';mp='op22-native-start-stop-menu-null.patch';mm='NATIVE_START_STOP_MENU_NULL.json';m,parts=read_stage(folder,mp,mm);seen.add(m['patch_sha256']);menu=[]
for rec in m['files']:
 rel=rec['file'];backup=repo/'.local/native-exact-backup'/m['patch_sha256']/rel;old=backup.read_bytes();assert sha(old)==rec['before_sha256'];new=apply_delta(old,parts[rel]);assert sha(new)==rec['after_sha256'] and (src/rel).read_bytes()==new;state[rel]=new;menu.append({'file':rel,'before_sha256':sha(old),'after_sha256':sha(new)})
for folder,patch,manifest in stages:
 m,parts=read_stage(folder,patch,manifest);assert m['patch_sha256'] not in seen;seen.add(m['patch_sha256']);rows=[]
 for rec in m['files']:
  rel=rec['file'];old=state.get(rel)
  if old is None:old=(src/rel).read_bytes()
  assert sha(old)==rec['before_sha256'],f'preimage mismatch {folder} {rel} {sha(old)}';new=apply_delta(old,parts[rel]);assert sha(new)==rec['after_sha256'],f'postimage mismatch {folder} {rel}';state[rel]=new;rows.append({'file':rel,'before_sha256':sha(old),'after_sha256':sha(new)})
 steps.append({'folder':folder,'patch':patch,'manifest':manifest,'patch_sha256':m['patch_sha256'],'files':rows})
print(json.dumps({'status':'PASS exact read-only sequential native replay (not deployed/build/runtime)','current_wave12_menu_guard_sha256':'75bc74e6f00999b34453560ea9849ae2653f290f0ef99700f3eb48cce9c57fd4','already_deployed_menu_files':menu,'next_patch_count':len(steps),'next_file_steps':sum(len(x['files']) for x in steps),'all_preview_unique_paths':len(state),'native_steps':steps,'note':'No unrelated default-controls/grid/UI changes included; rebase independently if they overlap. v137 Lua radiation must follow actual live a476, never pair with v136 binary.'},indent=2))
