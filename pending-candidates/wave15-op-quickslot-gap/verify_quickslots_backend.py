import pathlib,sys,hashlib,json,re,struct,itertools
r,dev,generator=map(pathlib.Path,sys.argv[1:]);p=r/'pending-candidates/wave15-op-quickslot-gap';native=r/'.local/ixray-source'; sha=lambda b:hashlib.sha256(b).hexdigest();sys.path.insert(0,str(r/'tools'));from verify_native_patch_chain import apply_delta
for patch,man,base in [('op22-native-legacy-quick-slots-backend.patch','NATIVE_LEGACY_QUICK_SLOTS_BACKEND.json',native),('op22-gamedata-legacy-quick-slots-backend.patch','GAMEDATA_LEGACY_QUICK_SLOTS_BACKEND.json',dev)]:
 m=json.loads((p/man).read_text()); b=(p/patch).read_bytes();assert sha(b)==m['patch_sha256'];ss={s.splitlines()[0].decode():re.split(rb'(?m)^diff --git ',s,1)[0] for s in re.split(rb'(?m)^--- a/',b)[1:]};assert set(ss)=={x['file'] for x in m['files']}
 for f in m['files']:
  old=(base/f['file']).read_bytes();new=(p/'backend-postimages'/f['file']).read_bytes();assert sha(old)==f['before_sha256'] and sha(new)==f['after_sha256'];assert apply_delta(old,ss[f['file']])==new
# Independent policy model for actual original configured groups; deliberately not C++ execution.
groupcfg=dev/'gamedata/configs/quick_slots/main.ltx'; d={}
for line in groupcfg.read_text('ascii').splitlines():
 line=line.strip()
 if not line:continue
 if line.startswith('['):g=line[1:-1];d[g]=[]
 else:d[g].append(line)
allow={};caps={}
for group in d['quick_slots_main'][0].split('=')[1].split(','):
 n=int(d[group][0].split('=')[1]);cats=d[group][1].split('=')[1].split(',');caps[group]=n
 for c in cats:
  for item in d[c]:assert item not in allow;allow[item]=group
empty=['']*5
def valid(s):
 return len(s)==5 and len([i for i in s if i])==len(set(i for i in s if i)) and all((not i) or (i in allow and len(i.encode())<=255) for i in s) and all(sum(allow.get(x)==g for x in s)<=n for g,n in caps.items())
def assign(s,slot,item,owned=True):
 if not 0<=slot<5 or item not in allow or not owned or not valid(s):return None
 g=allow[item]
 if allow.get(s[slot])!=g and sum(allow.get(x)==g for x in s)>=caps[g]:return None
 out=[x if x!=item else '' for x in s];out[slot]=item;return out if valid(out) else None
def move(s,a,b):
 if not 0<=a<5 or not 0<=b<5 or not s[a]:return None
 v=list(s);v[a],v[b]=v[b],v[a];return v if valid(v) else None
cases={};
def check(name,condition):assert condition,name;cases[name]=True
s=assign(empty,0,'wpn_knife');s=assign(s,1,'wpn_knife_new');check('two_steel_arm_refs_fit',s==['wpn_knife','wpn_knife_new','','','']);check('third_steel_arm_new_target_denied',assign(s,2,'wpn_knif2') is None);check('within_group_replacement_at_cap',assign(s,0,'wpn_knif2')[0]=='wpn_knif2');check('duplicate_bag_drop_into_different_group_target_at_cap_denied_before_clear',assign(s,2,'wpn_knife') is None);check('quick_drag_can_move_at_cap',move(s,0,2)==['','wpn_knife_new','wpn_knife','','']);check('swap_at_cap_valid',move(s,0,1)==['wpn_knife_new','wpn_knife','','','']);one=assign(empty,0,'medkit');check('duplicate_bag_drop_moves_not_duplicates',assign(one,4,'medkit')==['','','','','medkit']);check('unknown_group_ref_denied',assign(empty,0,'wpn_ak74') is None);check('foreign_or_missing_owned_section_denied',assign(empty,0,'medkit',False) is None);check('invalid_slot_denied',assign(empty,5,'medkit') is None);check('empty_drag_denied',move(empty,0,1) is None);check('all_five_medfood_refs_valid',valid(['medkit','bandage','antirad','bread','conserva']));check('other_group_cap_two',not valid(['science_teleport','matras','fosfor_light','','']));check('empty_clear_releases_group_capacity',assign(['wpn_knife','','','',''],1,'wpn_knif2') is not None)
magic=0x3153514F;version=3

def encode(s):
 if not any(s):return None
 assert valid(s)
 return struct.pack('<IBB',magic,version,5)+b''.join(b'\x00' if not x else b'\x01'+x.encode()+b'\x00' for x in s)
def decode(b):
 if b is None:return empty.copy()
 if len(b)<11 or len(b)>6+5*257:return None
 if struct.unpack_from('<IBB',b)!=(magic,version,5):return None
 pos=6;v=[]
 for _ in range(5):
  if pos>=len(b) or b[pos] not in (0,1):return None
  present=b[pos];pos+=1
  if not present:v.append('');continue
  end=b.find(b'\0',pos,min(pos+256,len(b)))
  if end<=pos:return None
  try:v.append(b[pos:end].decode())
  except UnicodeDecodeError:return None
  pos=end+1
 return v if pos==len(b) and valid(v) else None
full=['wpn_knife','medkit','bandage','matras','bread'];raw=encode(full);check('roundtrip_five_distinct_refs',decode(raw)==full);check('missing_optional_chunk_reset',decode(None)==empty);check('empty_profile_save_omits_chunk',encode(empty) is None)
negative={'truncated_header':raw[:4],'invalid_magic':b'\0'*4+raw[4:],'invalid_version':raw[:4]+b'\x09'+raw[5:],'invalid_count':raw[:5]+b'\x04'+raw[6:],'invalid_present':raw[:6]+b'\x02'+raw[7:],'missing_final_nul':raw[:-1],'empty_string_present':struct.pack('<IBB',magic,3,5)+b'\x01\x00'+b'\x00'*4,'trailing_bytes':raw+b'\x00','oversized_chunk':b'X'*1300,'too_long_section':struct.pack('<IBB',magic,3,5)+b'\x01'+b'a'*256+b'\x00'+b'\x00'*4,'duplicate_ref':struct.pack('<IBB',magic,3,5)+b'\x01medkit\x00\x01medkit\x00'+b'\x00'*3,'unknown_ref':struct.pack('<IBB',magic,3,5)+b'\x01wpn_ak74\x00'+b'\x00'*4,'group_overcapacity':struct.pack('<IBB',magic,3,5)+b'\x01wpn_knife\x00\x01wpn_knife_new\x00\x01wpn_knif2\x00'+b'\x00'*2}
for key,value in negative.items():check('codec_reject_'+key,decode(value) is None)
# Verify source shape and declared dependencies independently; no compile assertion.
post=p/'backend-postimages'; a=(post/'src/xrGame/ActorInput.cpp').read_text('latin1'); header=(post/'src/xrGame/Actor.h').read_text('latin1'); storage=(post/'src/xrGame/alife_storage_manager.cpp').read_text('latin1'); life=(post/'src/xrGame/alife_update_manager.cpp').read_text('latin1'); assert 'Op22UseQuickSlot' in header and all(a.count('case kOP22_USE_QUICK_SLOT'+str(i)+':')==2 for i in range(5));assert 'inventory().Eat(item)' in a and 'GEG_OP22_PLAYER_ITEM_USE_ONLY' in a and 'OP22MoveOwnedItemToRuck' in a;assert 'gameObject->cast_inventory_item()' in a;assert 'inv.IsSlotBlocked(item)' in a and 'inv.IsSlotBlocked(slot)' not in a; assert 'return IsSlotBlocked(iitem->BaseSlot());' in (native/'src/xrGame/Inventory.cpp').read_text('latin1');assert life.count('op22_quick_slots = {};')==2;assert 'slots = {};' in storage and 'kOp22QuickSlotChunk = 0x32325153' in storage and 'std::memchr' in storage and 'input.elapsed() == 0' in storage;assert 'OP22QuickSlotReferenceCount' in storage
# Independently verify the standard native key table and enum prefix are unchanged, only five entries appended.
ctrl=native/'src/xrEngine/xr_level_controller.cpp';postctrl=post/'src/xrEngine/xr_level_controller.cpp'; enum=native/'src/xrEngine/xr_level_controller.h';postenum=post/'src/xrEngine/xr_level_controller.h'
def actionrows(x):
 b=x.read_bytes();t=b[b.index(b'ENGINE_API _action  actions[]'):b.index(b'_keyboard keyboards[]')];return re.findall(rb'\{\s*"([^"]+)"\s*,\s*(\w+)\s*,\s*(\w+)\s*,\s*(\w+)\s*\}',t)
old,new=actionrows(ctrl),actionrows(postctrl);check('153_prior_action_rows_byte_tokens_unchanged',len(old)==153 and len(new)==158 and old==new[:153]);check('native_modern_four_names_and_ids_unchanged',all(x in new for x in old if x[0].startswith(b'quick_use_')))
old_enum=enum.read_bytes().split(b'\tkLASTACTION,')[0];new_enum=postenum.read_bytes().split(b'\t// Original OP quick-slot actions, appended without renumbering existing actions.')[0];check('prior_enum_prefix_byte_identical',old_enum==new_enum);check('actor_packet_source_unchanged',not (post/'src/xrGame/Actor_Network.cpp').exists());check('original_chunk_0xb_not_reused',b'#define PDA_TIME_CHUNK_DATA\t\t\t0x000B' in (native/'src/xrEngine/AI/alife_space.h').read_bytes() and '0x32325153' in storage)
# Preserve reproducible staging and verifying script; remove absolute path dependency using passed CLI paths.
(p/'stage_quickslots_backend.py').write_bytes(generator.read_bytes()); selfpath=pathlib.Path(__file__); (p/'verify_quickslots_backend.py').write_bytes(selfpath.read_bytes())
proof={'status':'OFFLINE_SOURCE_REPLAY_AND_INDEPENDENT_POLICY_CODEC_MODEL_PASS_NATIVE_BUILD_RUNTIME_PENDING','model_case_count':len(cases),'cases':cases,'codec_sample_hex':raw.hex(),'original_groups':caps,'original_allow_section_count':len(allow),'source_patch_manifest_sha':sha((p/'NATIVE_LEGACY_QUICK_SLOTS_BACKEND.json').read_bytes()),'paired_config_manifest_sha':sha((p/'GAMEDATA_LEGACY_QUICK_SLOTS_BACKEND.json').read_bytes()),'stage_generator_sha':sha((p/'stage_quickslots_backend.py').read_bytes()),'verify_script_sha':sha((p/'verify_quickslots_backend.py').read_bytes()),'actual_native_code_compilation':'NOT RUN (root build slot only)','native_UI_companion':'Independent Exo candidate, must combine; no backend-only deployment.','limitations':['Source/model do not prove native compile or actual gameplay.','Original animated consumption and native dedicated HUD panel behavior remain unverified.','First matching useful ruck reference, nonconsuming use-only event, eat path and physical slot path proposed; physical slot capacity/persistent/blocked guards can deny where full-world original parity not yet established.','Existing user.ltx not changed; normal startup executes default_controls then optional user.ltx overlay, so genuinely empty profile receives authored original keys; existing profile custom bindings may override them, explicit Default/manual bind possible. Prior Wave15 controls report113 153 rows/152 bindings is not proof of new 158-row table.','Optional namespaced IX save chunk only; old OP saves intentionally excluded. No malformed save written or launched.']}
(p/'QUICK_SLOT_BACKEND_MODEL_PROOF.json').write_text(json.dumps(proof,indent=2)+'\n',encoding='utf-8');print('MODEL',len(cases),'cases PASS; exact source replay PASS',sha((p/'QUICK_SLOT_BACKEND_MODEL_PROOF.json').read_bytes()))


