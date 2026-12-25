"""Read-only exact native source proposal. Writes only this evidence directory; no build/game/Git."""
from pathlib import Path
import hashlib,json,difflib,importlib.util,re
R=Path(r'C:\2. Git\op-2.2_ix-ray'); S=R/'.local/ixray-source'; O=Path(__file__).resolve().parent
H=lambda b:hashlib.sha256(b).hexdigest(); NL=b'\r\n'
BEFORE={'Inventory.cpp':'7a0885ff8d0ae08d177a66c780ede1c974996516aadf2c7d5a01131ad980b631','Inventory.h':'77c5efa46c88ca8c20b0589615f8e228339b910fd937e583e11085a3f9435a6d','InventoryOwner.cpp':'91c7cd1112bc3e1cee226bb0651eb459149272bcf9670f07eee502196d8e6b1a','script_game_object.h':'dd06cc1e1755166025a96f04bacc18dbabf308c3bd9bdcdb1a23c26004ada40b','script_game_object_inventory_owner.cpp':'13bd54c692a8bc1b7ab3a085be9aef97ced27246e61455171ed72f0d3a98f746','script_game_object_script2.cpp':'11b24e72d1a59cdbc6f6748d6ee3cf674b4cbb2be581b0e5229bdd1ae338d381'}
BASE='ebfe2458295a73b4e3e1c011576a5f621f629ce4'
original={n:(S/'src/xrGame'/n).read_bytes() for n in BEFORE}; post=original.copy(); edits={n:[] for n in BEFORE}
def req(c,m):
 if not c:raise AssertionError(m)
def B(s):return s.encode('ascii').replace(b'\n',NL)
def edit(f,a,b,count=1):
 a=B(a);b=B(b);req(post[f].count(a)==count,f+' anchor mismatch '+repr(a));post[f]=post[f].replace(a,b);edits[f].append((a,b,count))
for f,d in original.items():req(H(d)==BEFORE[f] and d.count(NL)==d.count(b'\n'),'exact preimage '+f)
f='Inventory.h';edit(f,'\tvoid Activate(u16 slot, bool bForce = false, bool ForceHide = false);','\tvoid Activate(u16 slot, bool bForce = false, bool ForceHide = false);\n\tvoid OP22ActivateSlot(u32 slot);\n\tvoid OP22CancelPendingActivation();')
edit(f,'\tvoid SetActiveSlot(u16 ActiveSlot) { m_iActiveSlot = m_iNextActiveSlot = ActiveSlot; }','\tvoid SetActiveSlot(u16 ActiveSlot) { OP22ClearPendingActivation(); m_iActiveSlot = m_iNextActiveSlot = ActiveSlot; }')
edit(f,'\tU8Vec m_blocked_slots = {};','''\t// Runtime-only authorization for one accepted, still-owned legacy selection.
\t// Never serialized; the old native Activate flags and slot counters are unchanged.
\tstruct OP22PendingActivation
\t{
\t\tu16 slot = NO_ACTIVE_SLOT;
\t\tPIItem item = nullptr; // identity only; never dereferenced without registry verification
\t\tu16 itemId = 0;
\t\tu32 itemSpawn = 0;
\t\tCInventoryOwner* owner = nullptr;
\t\tu16 ownerId = 0;
\t\tu32 ownerSpawn = 0;
\t};
\tOP22PendingActivation m_op22PendingActivation = {};
\tu64 m_op22MutationEpoch = 0; // runtime-only, checked only during a legacy commit
\tvoid OP22ClearPendingActivation() { m_op22PendingActivation = {}; ++m_op22MutationEpoch; }
\tbool OP22TargetValid(const OP22PendingActivation& request) const;
\tbool OP22HasPendingActivation() const;
\tvoid OP22CancelPendingForItem(PIItem item);
\tvoid OP22CancelInvalidPendingActivation();
\tvoid SetPendingActiveSlot(u16 slot, const OP22PendingActivation* legacy = nullptr);
\tvoid SetInventorySlotItem(u16 slot, PIItem item);
\tvoid ActivateInternal(u16 slot, bool bForce, bool ForceHide, bool legacyBypass);

\tU8Vec m_blocked_slots = {};''')
f='Inventory.cpp';edit(f,'void CInventory::Clear()\n{','void CInventory::Clear()\n{\n\tOP22CancelPendingActivation();')
# All physical slot-pointer assignments; direct assignment remains only in the private setter.
for a,b,c in [('m_slots[i].m_pIItem = nullptr;','SetInventorySlotItem(i, nullptr);',3),('m_slots[pIItem->CurrSlot()].m_pIItem = nullptr;','SetInventorySlotItem(pIItem->CurrSlot(), nullptr);',4),('m_slots[slot_id].m_pIItem = pIItem;','SetInventorySlotItem(slot_id, pIItem);',1)]:edit(f,a,b,c)
edit(f,'\tVERIFY(pIItem->m_pInventory == nullptr);\n\tVERIFY(bForce || CanTakeItem(pIItem));','\tVERIFY(pIItem->m_pInventory == nullptr);\n\tVERIFY(bForce || CanTakeItem(pIItem));\n\tOP22CancelPendingForItem(pIItem);')
edit(f,'\tVERIFY(pIItem->m_ItemCurrPlace.type != eItemPlaceUndefined);\n\n\tpIItem->m_last_dropped_owner_id','\tVERIFY(pIItem->m_ItemCurrPlace.type != eItemPlaceUndefined);\n\tOP22CancelPendingForItem(pIItem);\n\n\tpIItem->m_last_dropped_owner_id')
# All pending-slot writes outside the inline SetActiveSlot/reset helper.
edit(f,'m_iNextActiveSlot = NO_ACTIVE_SLOT;','SetPendingActiveSlot(NO_ACTIVE_SLOT);',2)
edit(f,'m_iNextActiveSlot = slot;','SetPendingActiveSlot(slot, legacy.item ? &legacy : nullptr);',4)
edit(f,'m_iNextActiveSlot = m_pNewGrenade->BaseSlot();','SetPendingActiveSlot(m_pNewGrenade->BaseSlot());')
edit(f,'void CInventory::Activate(u16 slot, bool bForce, bool ForceHide)\n{','''// OP-2.2's Lua second argument bypasses only a slot block counter. It does
// not mean modern bForce or ForceHide. If the accepted item is replaced,
// never transfer that authorization to the replacement.
bool CInventory::OP22TargetValid(const OP22PendingActivation& request) const
{
\tif (!IsGameTypeSingle() || !g_pGameLevel || !m_pOwner || request.owner != m_pOwner || !request.item ||
\t\trequest.slot == NO_ACTIVE_SLOT || request.slot > LastSlot() ||
\t\tItemFromSlot(request.slot) != request.item || !m_slots[request.slot].CanBeActivated())
\t\treturn false;
\tauto* owner_registered = Level().Objects.net_Find(request.ownerId);
\tauto* owner_game = owner_registered ? owner_registered->cast_game_object() : nullptr;
\tauto* actor = owner_game ? owner_game->cast_actor() : nullptr;
\tif (!actor || static_cast<CInventoryOwner*>(actor) != m_pOwner || &actor->inventory() != this || !actor->Local() || !actor->g_Alive() ||
\t\tactor->getDestroy() || actor->object_removed() || actor->spawn_time() != request.ownerSpawn)
\t\treturn false;
\tauto* registered = Level().Objects.net_Find(request.itemId);
\tauto* game_item = registered ? registered->cast_game_object() : nullptr;
\tif (!game_item || !game_item->Local() || game_item->getDestroy() || game_item->object_removed() ||
\t\tgame_item->spawn_time() != request.itemSpawn || game_item->H_Parent() != actor ||
\t\tgame_item->cast_inventory_item() != request.item)
\t\treturn false;
\treturn request.item->m_pInventory == this && request.item->CurrPlace() == eItemPlaceSlot &&
\t\trequest.item->CurrSlot() == request.slot;
}

bool CInventory::OP22HasPendingActivation() const
{
\treturn m_op22PendingActivation.item && m_iActiveSlot != m_iNextActiveSlot &&
\t\tm_iNextActiveSlot == m_op22PendingActivation.slot && OP22TargetValid(m_op22PendingActivation);
}

void CInventory::OP22CancelPendingActivation()
{
\tif (m_op22PendingActivation.item && m_iNextActiveSlot == m_op22PendingActivation.slot &&
\t\tm_iNextActiveSlot != m_iActiveSlot)
\t\tm_iNextActiveSlot = m_iActiveSlot;
\tOP22ClearPendingActivation();
}

void CInventory::OP22CancelPendingForItem(PIItem item)
{
\tif (item)
\t\t++m_op22MutationEpoch;
\tif (item && m_op22PendingActivation.item == item)
\t\tOP22CancelPendingActivation();
}

void CInventory::OP22CancelInvalidPendingActivation()
{
\tif (m_op22PendingActivation.item && !OP22HasPendingActivation())
\t\tOP22CancelPendingActivation();
}

void CInventory::SetInventorySlotItem(u16 slot, PIItem item)
{
\t++m_op22MutationEpoch;
\tif (m_op22PendingActivation.item && m_op22PendingActivation.slot == slot)
\t\tOP22CancelPendingActivation();
\tm_slots[slot].m_pIItem = item;
}

void CInventory::SetPendingActiveSlot(u16 slot, const OP22PendingActivation* legacy)
{
\tOP22ClearPendingActivation();
\tif (legacy && !OP22TargetValid(*legacy))
\t{
\t\tm_iNextActiveSlot = m_iActiveSlot;
\t\treturn;
\t}
\tm_iNextActiveSlot = slot;
\tif (legacy && slot != m_iActiveSlot && legacy->slot == slot)
\t\tm_op22PendingActivation = *legacy;
}

void CInventory::OP22ActivateSlot(u32 slot)
{
\tOP22CancelPendingActivation(); // even a declined newer true request supersedes old authority
\t// Only the audited local single-player actor callsites have legacy authority.
\tif (!m_pOwner)
\t\treturn;
\tauto* actor = m_pOwner->cast_actor();
\tif (!IsGameTypeSingle() || !actor)
\t{
\t\t// The new overload cannot authorize a bypass outside the SP actor.
\t\t// Existing valid physical indices retain ordinary behavior.
\t\tif (slot <= LastSlot())
\t\t\tActivate(static_cast<u16>(slot));
\t\treturn;
\t}
\tif (!actor->Local() || !actor->g_Alive() || actor->getDestroy() || actor->object_removed())
\t\treturn;
\t// Original NO_ACTIVE_SLOT was u32(-1); ported Lua uses IX NO_ACTIVE_SLOT=0.
\t// Preserve physical IX indices already mapped by op22_compat, never shift twice.
\tif (slot == u32(-1))
\t\tslot = NO_ACTIVE_SLOT;
\telse if (slot > LastSlot())
\t{
\t\tMsg("! ERROR wrong slot number for activate. Fixed...");
\t\tslot = NO_ACTIVE_SLOT;
\t}
\tActivateInternal(static_cast<u16>(slot), false, false, true);
}

void CInventory::Activate(u16 slot, bool bForce, bool ForceHide)
{
\tActivateInternal(slot, bForce, ForceHide, false);
}

void CInventory::ActivateInternal(u16 slot, bool bForce, bool ForceHide, bool legacyBypass)
{
\t// A subsequent request supersedes the whole legacy selection, even if
\t// the stock request is declined. With no legacy request this is a no-op
\t// on active/next state, including existing modern and multiplayer paths.
\tOP22CancelPendingActivation();''')
edit(f,'\tif (tmp_item && IsSlotBlocked(tmp_item) && (!bForce))','''\tOP22PendingActivation legacy = {};
\tif (legacyBypass && tmp_item && m_pOwner && m_pOwner->cast_actor())
\t{
\t\tif (auto* game_item = tmp_item->cast_game_object())
\t\t{
\t\t\tlegacy = {slot, tmp_item, game_item->ID(), game_item->spawn_time(), m_pOwner, m_pOwner->cast_actor()->ID(), m_pOwner->cast_actor()->spawn_time()};
\t\t\tif (!OP22TargetValid(legacy))
\t\t\t\tlegacy = {};
\t\t}
\t\tif (!legacy.item)
\t\t\treturn; // reject an invalid owned tuple, not a generic stock activation
\t}
\tif (tmp_item && IsSlotBlocked(tmp_item) && (!bForce) && !legacy.item)''')
# Only for accepted legacy request with stale nonzero active-slot index and absent active item:
# preserve old delayed commit (ordinary modern immediate path remains unchanged).
edit(f,'\t\tPIItem active_item = ActiveItem();\n\t\tif (active_item && !bForce)','\t\tPIItem active_item = ActiveItem();\n\t\tif (legacy.item && !active_item)\n\t\t{\n\t\t\tSetPendingActiveSlot(slot, &legacy);\n\t\t\treturn;\n\t\t}\n\t\tif (active_item && !bForce)')
edit(f,'void CInventory::Update()\n{\n\tif (OnServer())','void CInventory::Update()\n{\n\tif (OnServer())') if False else None
edit(f,'void CInventory::Update()\n{\n\tif (OnServer())\n\t{','void CInventory::Update()\n{\n\tif (OnServer())\n\t{\n\t\tOP22CancelInvalidPendingActivation();')
edit(f,'\t\t\t\t\tif (IsSlotBlocked(tmp_next_active))','\t\t\t\t\tconst bool legacyAccepted = OP22HasPendingActivation();\n\t\t\t\t\tif (IsSlotBlocked(tmp_next_active) && !legacyAccepted)')
edit(f,'\t\t\t\t\t\ttmp_next_active->ActivateItem();','''\t\t\t\t\t\tif (legacyAccepted)
\t\t\t\t\t\t{
\t\t\t\t\t\t\tconst auto committed = m_op22PendingActivation;
\t\t\t\t\t\t\tOP22ClearPendingActivation(); // consume once before native callback/event request
\t\t\t\t\t\t\tconst u64 commitEpoch = m_op22MutationEpoch;
\t\t\t\t\t\t\ttmp_next_active->ActivateItem();
\t\t\t\t\t\t\t// A synchronous replacement/new selection cannot commit an unrelated item.
\t\t\t\t\t\t\tif (m_op22MutationEpoch != commitEpoch || GetNextActiveSlot() != committed.slot || !OP22TargetValid(committed))
\t\t\t\t\t\t\t{
\t\t\t\t\t\t\t\tif (GetNextActiveSlot() == committed.slot && !OP22HasPendingActivation())
\t\t\t\t\t\t\t\t\tSetPendingActiveSlot(m_iActiveSlot);
\t\t\t\t\t\t\t\tUpdateDropTasks();
\t\t\t\t\t\t\t\treturn;
\t\t\t\t\t\t\t}
\t\t\t\t\t\t}
\t\t\t\t\t\telse
\t\t\t\t\t\t\ttmp_next_active->ActivateItem();''')
edit(f,'\t\t\tm_iActiveSlot = GetNextActiveSlot();','\t\t\tOP22ClearPendingActivation();\n\t\t\tm_iActiveSlot = GetNextActiveSlot();')
edit(f,'void CInventory::TryDeactivateActiveSlot(bool Force)\n{','void CInventory::TryDeactivateActiveSlot(bool Force)\n{\n\tOP22CancelInvalidPendingActivation();')
edit(f,'else if (next_active_item && (IsSlotBlocked(next_active_item) || !m_slots[NextActiveSlot].CanBeActivated()))','else if (next_active_item && ((IsSlotBlocked(next_active_item) && !OP22HasPendingActivation()) || !m_slots[NextActiveSlot].CanBeActivated()))')
f='InventoryOwner.cpp';edit(f,'void CInventoryOwner::reinit()\n{','void CInventoryOwner::reinit()\n{\n\tinventory().OP22CancelPendingActivation();');edit(f,'void CInventoryOwner::load(IReader& input_packet)\n{','void CInventoryOwner::load(IReader& input_packet)\n{\n\tinventory().OP22CancelPendingActivation();')
f='script_game_object.h';edit(f,'\t\t\tvoid\t\t\t\tactivate_slot\t\t\t\t\t\t(u32 slot_id);','\t\t\tvoid\t\t\t\tactivate_slot\t\t\t\t\t\t(u32 slot_id);\n\t\t\tvoid\t\t\t\top22_activate_slot\t\t\t\t\t(u32 slot_id, bool bypass_block);')
f='script_game_object_inventory_owner.cpp';edit(f,'bool CScriptGameObject::IsBoosterInfluence(EBoostParams param)','''void CScriptGameObject::op22_activate_slot(u32 slot_id, bool bypass_block)
{
\tif (bypass_block)
\t{
\t\tif (auto* owner = object().cast_inventory_owner())
\t\t{
\t\t\towner->inventory().OP22ActivateSlot(slot_id);
\t\t\treturn;
\t\t}
\t}
\t// false exactly preserves current one-argument behavior and diagnostics.
\tactivate_slot(slot_id);
}

bool CScriptGameObject::IsBoosterInfluence(EBoostParams param)''')
f='script_game_object_script2.cpp';edit(f,'\t\t.def("activate_slot",\t\t\t\t&CScriptGameObject::activate_slot)','\t\t.def("activate_slot",\t\t\t\t&CScriptGameObject::activate_slot)\n\t\t.def("activate_slot",\t\t\t\t&CScriptGameObject::op22_activate_slot)')
# Exact source-wide writes, immutable source rechecks and byte-for-byte patch replay.
req(len(re.findall(rb'm_slots\[[^\r\n]+?\]\.m_pIItem\s*=(?!=)',original['Inventory.cpp']))==8,'slot writes changed')
req(len(re.findall(rb'm_iNextActiveSlot\s*=(?!=)',original['Inventory.cpp']))==7,'next writes changed')
req(len(re.findall(rb'm_slots\[[^\r\n]+?\]\.m_pIItem\s*=(?!=)',post['Inventory.cpp']))==1,'unwrapped slot mutation')
req(len(re.findall(rb'm_iNextActiveSlot\s*=(?!=)',post['Inventory.cpp']))==3,'unwrapped pending mutation')
for f in BEFORE:req((S/'src/xrGame'/f).read_bytes()==original[f],'source changed during proposal '+f)
sp=importlib.util.spec_from_file_location('delta',R/'tools/verify_native_patch_chain.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);patches=[]; files=[]
for f in BEFORE:
 rel='src/xrGame/'+f;bi=original[f];ai=post[f];delta=b''.join(difflib.diff_bytes(difflib.unified_diff,bi.splitlines(True),ai.splitlines(True),fromfile=('a/'+rel).encode(),tofile=('b/'+rel).encode(),n=3));req(m.apply_delta(bi,delta.split(b'--- a/',1)[1])==ai,'exact replay failed '+f);patches.append(b'diff --git a/'+rel.encode()+b' b/'+rel.encode()+b'\n'+delta);files.append({'file':rel,'before_sha256':H(bi),'after_sha256':H(ai)})
patch=b''.join(patches)
def put(name,data):
 p=O/name
 if p.exists():req(p.read_bytes()==data,'existing result differs: '+name)
 else:p.write_bytes(data)
 req(p.read_bytes()==data,'output verification: '+name)
manifest={'source_commit':BASE,'patch_sha256':H(patch),'requires_native_patches':[{'name':'legacy-local-slot-callback-ordinary','manifest_sha256':'98d5440c5e821af3143943cb045bd30fb5489a040d9a0caf0064ffc831f7bf51','patch_sha256':'040bcc6a4d3f9f5e1ee5f6fdbbcbd7f8881b7261b989b70fcddcf0d806477f97'}],'files':files,'scope':'Original two-argument Lua activate_slot only: exact false->one-arg forwarding; true on verified local SP actor uses a transient owned item/slot identity to bypass blocked-slot checks through ordinary deferred activation; no bForce/ForceHide alias; modern or non-SP defaults unchanged. No serialization or callback restoration. Fail closed on replacement/supersession rather than transfer authorization. Candidate unbuilt, source model only.','status':'OFFLINE_EXACT_SOURCE_REPLAY_ABSTRACT_AUTHORIZATION_MODEL_PASS_INDEPENDENT_REVIEW_UNBUILT_NOT_RUNTIME_VERIFIED'}
put('op22-native-legacy-activate-slot.patch',patch);put('NATIVE_LEGACY_ACTIVATE_SLOT.json',(json.dumps(manifest,indent=2)+'\n').encode());print(json.dumps(manifest,indent=2))
