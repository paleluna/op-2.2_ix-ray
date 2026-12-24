import pathlib,sys,re,hashlib,json,difflib
r,dev=map(pathlib.Path,sys.argv[1:]);src=r/'.local/ixray-source';p=r/'pending-candidates/wave15-op-quickslot-gap';sha=lambda b:hashlib.sha256(b).hexdigest();sys.path.insert(0,str(r/'tools'));from verify_native_patch_chain import apply_delta,BASE
native={};gamedata={}
def edit(base,changes,rel,old,new):
 orig,b=changes.get(rel,(base.joinpath(rel).read_bytes(),base.joinpath(rel).read_bytes())); nl=b'\r\n' if b.count(b'\r\n')==b.count(b'\n') and b.count(b'\n') else b'\n'
 o=old.encode().replace(b'\n',nl);n=new.encode().replace(b'\n',nl); assert b.count(o)==1,(rel,repr(o),b.count(o));changes[rel]=(orig,b.replace(o,n,1))
def N(rel,old,new):edit(src,native,'src/'+rel,old,new)
def G(rel,old,new):edit(dev,gamedata,'gamedata/'+rel,old,new)
N('xrEngine/xr_level_controller.h','\tkQUICK_BOLT,\n\n\tkLASTACTION,','\tkQUICK_BOLT,\n\n\t// Original OP quick-slot actions, appended without renumbering existing actions.\n\tkOP22_USE_QUICK_SLOT0,\n\tkOP22_USE_QUICK_SLOT1,\n\tkOP22_USE_QUICK_SLOT2,\n\tkOP22_USE_QUICK_SLOT3,\n\tkOP22_USE_QUICK_SLOT4,\n\n\tkLASTACTION,')
N('xrEngine/xr_level_controller.cpp','\t{ nullptr, \t\t\t\tkLASTACTION\t\t\t\t,_both,\t\t\tagDefault}', '\t{ "use_quick_slot0", kOP22_USE_QUICK_SLOT0, _sp, agDefault },\n\t{ "use_quick_slot1", kOP22_USE_QUICK_SLOT1, _sp, agDefault },\n\t{ "use_quick_slot2", kOP22_USE_QUICK_SLOT2, _sp, agDefault },\n\t{ "use_quick_slot3", kOP22_USE_QUICK_SLOT3, _sp, agDefault },\n\t{ "use_quick_slot4", kOP22_USE_QUICK_SLOT4, _sp, agDefault },\n\n\t{ nullptr, \t\t\t\tkLASTACTION\t\t\t\t,_both,\t\t\tagDefault}')
N('xrGame/key_binding_registrator_script.cpp','\t\t\t\tvalue("kQUICK_USE_4",\t\t\t    int(kQUICK_USE_4)),','\t\t\t\tvalue("kQUICK_USE_4",\t\t\t    int(kQUICK_USE_4)),\n\t\t\t\tvalue("kUSE_QUICK_SLOT0", int(kOP22_USE_QUICK_SLOT0)),\n\t\t\t\tvalue("kUSE_QUICK_SLOT1", int(kOP22_USE_QUICK_SLOT1)),\n\t\t\t\tvalue("kUSE_QUICK_SLOT2", int(kOP22_USE_QUICK_SLOT2)),\n\t\t\t\tvalue("kUSE_QUICK_SLOT3", int(kOP22_USE_QUICK_SLOT3)),\n\t\t\t\tvalue("kUSE_QUICK_SLOT4", int(kOP22_USE_QUICK_SLOT4)),')
N('xrGame/Actor.h','using namespace ACTOR_DEFS;','using namespace ACTOR_DEFS;\n\n// Independent original OP slot profile; modern IX quick slots are unchanged.\nbool Op22LegacyQuickSlotsEnabled();')
N('xrGame/Actor.h','\tvoid\t\t\t\t\tActorQuickSlotUse\t\t(int cmd);','\tvoid\t\t\t\t\tActorQuickSlotUse\t\t(int cmd);\n\npublic:\n\tstatic constexpr u8 Op22QuickSlotCount = 5;\n\tbool Op22LegacyQuickSlotsEnabled() const;\n\tconst shared_str& Op22QuickSlotSection(u8 index) const;\n\tPIItem Op22QuickSlotItem(u8 index);\n\tbool Op22SetQuickSlot(u8 index, const shared_str& section);\n\tvoid Op22ClearQuickSlot(u8 index);\n\tbool Op22MoveQuickSlot(u8 from, u8 to);\n\tbool Op22UseQuickSlot(u8 index);')
N('xrGame/alife_storage_manager.h','#include "alife_simulator_base.h"','#include "alife_simulator_base.h"\n#include <array>\n\ninline constexpr u8 OP22QuickSlotReferenceCount = 5;\nusing OP22QuickSlotReferences = std::array<shared_str, OP22QuickSlotReferenceCount>;\nbool OP22QuickSlotReferencesValid(const OP22QuickSlotReferences& slots);\nbool OP22QuickSlotMayAssign(const OP22QuickSlotReferences& slots, u8 index, const shared_str& section);')
N('xrGame/alife_storage_manager.h','\txr_vector<u8> marshal_save_data;','\txr_vector<u8> marshal_save_data;\n\t// Original quick slots are per-saved-world references, not modern IX item slots.\n\tOP22QuickSlotReferences op22_quick_slots{};')
N('xrGame/ActorInput.cpp','#include "../xrEngine/IGame_Persistent.h"','#include "../xrEngine/IGame_Persistent.h"\n#include "ai_space.h"\n#include "alife_simulator.h"\n#include "inventory_item.h"')
N('xrGame/ActorInput.cpp','\tcase kSHOW_QUICK_SLOTS:\n\t{\n\t\t// Only process if hide quick slots option is enabled','\tcase kOP22_USE_QUICK_SLOT0:\n\tcase kOP22_USE_QUICK_SLOT1:\n\tcase kOP22_USE_QUICK_SLOT2:\n\tcase kOP22_USE_QUICK_SLOT3:\n\tcase kOP22_USE_QUICK_SLOT4:\n\t\tOp22UseQuickSlot(static_cast<u8>(bind - kOP22_USE_QUICK_SLOT0));\n\t\tbreak;\n\tcase kSHOW_QUICK_SLOTS:\n\t{\n\t\t// Only process if hide quick slots option is enabled')
N('xrGame/ActorInput.cpp','\t\tcase kWPN_RADIAL_MENU:\n\t\t{\n\t\t\tif (!IsZoomAimingMode())','\t\tcase kOP22_USE_QUICK_SLOT0:\n\t\tcase kOP22_USE_QUICK_SLOT1:\n\t\tcase kOP22_USE_QUICK_SLOT2:\n\t\tcase kOP22_USE_QUICK_SLOT3:\n\t\tcase kOP22_USE_QUICK_SLOT4:\n\t\t\tif (!IsZoomAimingMode())\n\t\t\t\tOp22UseQuickSlot(static_cast<u8>(bind - kOP22_USE_QUICK_SLOT0));\n\t\t\tbreak;\n\t\tcase kWPN_RADIAL_MENU:\n\t\t{\n\t\t\tif (!IsZoomAimingMode())')
actor=r'''bool Op22LegacyQuickSlotsEnabled()
{
    return pSettings && g_pGamePersistent && IsGameTypeSingle() &&
        pSettings->section_exist("op22_compatibility") &&
        pSettings->line_exist("op22_compatibility", "legacy_quick_slots") &&
        pSettings->r_bool("op22_compatibility", "legacy_quick_slots");
}

namespace
{
PIItem op22_find_ruck_section(CActor& actor, const shared_str& section, bool useful)
{
    if (!section.size()) return nullptr;
    // Original CQuickSlots selects first useful matching section in the ruck,
    // not the lowest-condition member of the modern quick-slot array.
    for (PIItem item : actor.inventory().m_ruck)
    {
        if (!item || item->m_pInventory != &actor.inventory() || item->m_section_id != section ||
            item->object().H_Parent() != &actor || item->object().getDestroy() ||
            !item->cast_game_object() || item->cast_game_object()->object_removed()) continue;
        if (!useful || item->Useful()) return item;
    }
    return nullptr;
}
}

bool CActor::Op22LegacyQuickSlotsEnabled() const
{
    return ::Op22LegacyQuickSlotsEnabled() && ai().get_alife();
}

const shared_str& CActor::Op22QuickSlotSection(u8 index) const
{
    static const shared_str empty;
    if (!Op22LegacyQuickSlotsEnabled() || index >= Op22QuickSlotCount) return empty;
    return ai().get_alife()->op22_quick_slots[index];
}

PIItem CActor::Op22QuickSlotItem(u8 index)
{
    return op22_find_ruck_section(*this, Op22QuickSlotSection(index), true);
}

bool CActor::Op22SetQuickSlot(u8 index, const shared_str& section)
{
    if (!Op22LegacyQuickSlotsEnabled() || index >= Op22QuickSlotCount || !section.size() ||
        !op22_find_ruck_section(*this, section, false)) return false;
    auto& slots = ai().get_alife()->op22_quick_slots;
    // The original bag-drop performs the group-cap check before clearing the
    // target and any prior assignment of the same section. References are unique.
    if (!OP22QuickSlotMayAssign(slots, index, section)) return false;
    auto next = slots;
    for (auto& old : next)
        if (old == section) old = nullptr;
    next[index] = section;
    if (!OP22QuickSlotReferencesValid(next)) return false;
    slots = std::move(next);
    return true;
}

void CActor::Op22ClearQuickSlot(u8 index)
{
    if (Op22LegacyQuickSlotsEnabled() && index < Op22QuickSlotCount)
        ai().get_alife()->op22_quick_slots[index] = nullptr;
}

bool CActor::Op22MoveQuickSlot(u8 from, u8 to)
{
    if (!Op22LegacyQuickSlotsEnabled() || from >= Op22QuickSlotCount || to >= Op22QuickSlotCount)
        return false;
    auto& slots = ai().get_alife()->op22_quick_slots;
    if (!slots[from].size()) return false;
    if (from == to) return true;
    auto next = slots;
    std::swap(next[from], next[to]);
    if (!OP22QuickSlotReferencesValid(next)) return false;
    slots = std::move(next);
    return true;
}

bool CActor::Op22UseQuickSlot(u8 index)
{
    if (!Op22LegacyQuickSlotsEnabled() || !g_Alive() || Remote() || !OnServer() || IsTalking() ||
        Holder() || IsCameraFocusInputLocked() || !CurrentGameUI()) return false;
    if (HudAnimator() && HudAnimator()->IsAnyAnimatorActive()) return false;
    PIItem item = Op22QuickSlotItem(index);
    if (!item) return false;
    // Existing OP-specific use-only event preserves inventory custody and calls
    // callback.use_object; ordinary eatable items use the established native path.
    if (item->Op22UseOnly())
    {
        NET_Packet event;
        CGameObject::u_EventGen(event, GEG_OP22_PLAYER_ITEM_USE_ONLY, ID());
        event.w_u16(item->object_id());
        CGameObject::u_EventSend(event);
        return true; // dispatch, not a claim that arbitrary scripted use succeeded
    }
    if (item->cast_eatable_item()) return inventory().Eat(item);

    // Original secondary path equips an eligible non-eatable section from the
    // ruck. Preserve native restrictions; no ownership drop, no forced slots.
    auto& inv = inventory();
    const u16 slot = item->BaseSlot();
    if (slot < inv.FirstSlot() || slot > inv.LastSlot() || slot == GRENADE_SLOT ||
        inv.SlotIsPersistent(slot) || inv.IsSlotBlocked(item) || !inv.CanPutInSlot(item, slot, true))
        return false;
    const u16 id = item->object_id();
    const u16 actorId = ID();
    CObject* const identity = item->object().dcast_CObject();
    auto* previous = inv.ItemFromSlot(slot);
    if (previous && (!inv.CanPutInRuck(previous) || !inv.OP22MoveOwnedItemToRuck(previous)))
        return false;
    // Native moves invoke Lua; re-resolve actor/item identities before using pointers.
    if (Level().Objects.net_Find(actorId) != this || GetLevelGameTimeMs() == u64(-1)) return false;
    CObject* object = Level().Objects.net_Find(id);
    if (!object || object != identity || object->getDestroy() || object->H_Parent() != this) return false;
    auto* gameObject = object->cast_game_object();
    item = gameObject ? gameObject->cast_inventory_item() : nullptr;
    if (!item || item->m_pInventory != &inv || !inv.InRuck(item) || !inv.CanPutInSlot(item, slot)) return false;
    if (!inv.Slot(slot, item, true)) return false;
    if (Level().Objects.net_Find(actorId) != this || inv.ItemFromSlot(slot) != item) return false;
    inv.Activate(slot);
    return true;
}

'''
# No game-time condition is part of original use. Only native object identity is needed.
actor=actor.replace(' || GetLevelGameTimeMs() == u64(-1)','')
N('xrGame/ActorInput.cpp','void CActor::ActorQuickSlotUse(int cmd)\n{',actor+'void CActor::ActorQuickSlotUse(int cmd)\n{')
store=r'''namespace
{
// Original OP top-level 0xB is occupied by IX PDA time. Use a namespaced,
// optional IX-only chunk; preserve actor packet offsets and script-binder ABI.
constexpr u32 kOp22QuickSlotChunk = 0x32325153;
constexpr u32 kOp22QuickSlotMagic = 0x3153514F;
constexpr u8 kOp22QuickSlotVersion = 3;
constexpr size_t kOp22QuickSlotMaxSection = 255;
struct OP22QuickSlotGroup
{
    u8 limit{};
    xr_vector<shared_str> allowed;
};

bool read_op22_quick_slot_groups(xr_vector<OP22QuickSlotGroup>& result)
{
    if (!pSettings || !pSettings->section_exist("quick_slots_main") ||
        !pSettings->line_exist("quick_slots_main", "groups")) return false;
    xr_vector<shared_str> groupNames;
    _SequenceToList(groupNames, pSettings->r_string("quick_slots_main", "groups"));
    if (groupNames.empty()) return false;
    for (const auto& name : groupNames)
    {
        if (!name.size() || !pSettings->section_exist(*name) ||
            !pSettings->line_exist(*name, "count") || !pSettings->line_exist(*name, "allow")) return false;
        OP22QuickSlotGroup group;
        group.limit = pSettings->r_u8(*name, "count");
        xr_vector<shared_str> categories;
        _SequenceToList(categories, pSettings->r_string(*name, "allow"));
        for (const auto& category : categories)
        {
            if (!category.size() || !pSettings->section_exist(*category)) return false;
            for (const auto& row : pSettings->r_section(*category).Data)
                if (row.first.size()) group.allowed.push_back(row.first);
        }
        if (group.allowed.empty()) return false;
        result.push_back(std::move(group));
    }
    return true;
}

int op22_quick_slot_group(const xr_vector<OP22QuickSlotGroup>& groups, const shared_str& section)
{
    if (!section.size() || section.size() > kOp22QuickSlotMaxSection || !pSettings ||
        !pSettings->section_exist(*section)) return -1;
    for (size_t i = 0; i < groups.size(); ++i)
        if (std::find(groups[i].allowed.begin(), groups[i].allowed.end(), section) != groups[i].allowed.end())
            return static_cast<int>(i);
    return -1;
}

bool op22_quick_slot_refs_valid(const OP22QuickSlotReferences& slots, const xr_vector<OP22QuickSlotGroup>& groups)
{
    xr_vector<unsigned> counts(groups.size(), 0);
    for (size_t i = 0; i < slots.size(); ++i)
    {
        const auto& section = slots[i];
        if (!section.size()) continue;
        const int group = op22_quick_slot_group(groups, section);
        if (group < 0 || ++counts[group] > groups[group].limit) return false;
        for (size_t prev = 0; prev < i; ++prev)
            if (slots[prev] == section) return false;
    }
    return true;
}

bool read_op22_quick_slot_data(IReader& input, OP22QuickSlotReferences& next)
{
    if (input.length() < 6 + OP22QuickSlotReferenceCount ||
        input.length() > 6 + OP22QuickSlotReferenceCount * (kOp22QuickSlotMaxSection + 2)) return false;
    if (input.r_u32() != kOp22QuickSlotMagic || input.r_u8() != kOp22QuickSlotVersion ||
        input.r_u8() != OP22QuickSlotReferenceCount) return false;
    for (auto& section : next)
    {
        if (input.elapsed() < 1) return false;
        const u8 present = input.r_u8();
        if (present > 1) return false;
        if (!present) continue;
        if (input.elapsed() < 2) return false;
        const size_t scan = std::min(static_cast<size_t>(input.elapsed()), kOp22QuickSlotMaxSection + 1);
        if (!std::memchr(input.pointer(), 0, scan)) return false;
        input.r_stringZ(section);
        if (!section.size()) return false;
    }
    return input.elapsed() == 0 && OP22QuickSlotReferencesValid(next);
}

void load_op22_quick_slot_refs(IReader& source, OP22QuickSlotReferences& slots)
{
    slots = {};
    IReader* chunk = source.open_chunk(kOp22QuickSlotChunk);
    if (!chunk) return; // older IX save: no OP quick-slot assignment
    OP22QuickSlotReferences next{};
    if (read_op22_quick_slot_data(*chunk, next)) slots = std::move(next);
    else Msg("! ERROR OP22 quick-slot references invalid; optional chunk ignored");
    chunk->close();
}

void save_op22_quick_slot_refs(IWriter& stream, const OP22QuickSlotReferences& slots)
{
    if (std::none_of(slots.begin(), slots.end(), [](const shared_str& s) { return s.size() != 0; })) return;
    if (!OP22QuickSlotReferencesValid(slots))
    {
        Msg("! ERROR OP22 quick-slot references invalid; optional chunk not written");
        return;
    }
    stream.open_chunk(kOp22QuickSlotChunk);
    stream.w_u32(kOp22QuickSlotMagic);
    stream.w_u8(kOp22QuickSlotVersion);
    stream.w_u8(OP22QuickSlotReferenceCount);
    for (const auto& section : slots)
    {
        stream.w_u8(section.size() ? 1 : 0);
        if (section.size()) stream.w_stringZ(section);
    }
    stream.close_chunk();
}
}

bool OP22QuickSlotReferencesValid(const OP22QuickSlotReferences& slots)
{
    if (std::none_of(slots.begin(), slots.end(), [](const shared_str& s) { return s.size() != 0; })) return true;
    xr_vector<OP22QuickSlotGroup> groups;
    return read_op22_quick_slot_groups(groups) && op22_quick_slot_refs_valid(slots, groups);
}

bool OP22QuickSlotMayAssign(const OP22QuickSlotReferences& slots, u8 index, const shared_str& section)
{
    if (index >= slots.size()) return false;
    xr_vector<OP22QuickSlotGroup> groups;
    if (!read_op22_quick_slot_groups(groups) || !op22_quick_slot_refs_valid(slots, groups)) return false;
    const int group = op22_quick_slot_group(groups, section);
    if (group < 0) return false;
    // Original check is against occupancy before destination or duplicate clear.
    // Replacing an assigned section in the same group is allowed even at cap.
    if (op22_quick_slot_group(groups, slots[index]) == group) return true;
    unsigned count = 0;
    for (const auto& old : slots)
        if (op22_quick_slot_group(groups, old) == group) ++count;
    return count < groups[group].limit;
}

'''
N('xrGame/alife_storage_manager.cpp','#include "../xrCore/FullCommandLine.h"','#include "../xrCore/FullCommandLine.h"\n#include <cstring>')
N('xrGame/alife_storage_manager.cpp','CALifeStorageManager::~CALifeStorageManager()\n{',store+'CALifeStorageManager::~CALifeStorageManager()\n{')
N('xrGame/alife_storage_manager.cpp','\t\tregistry().save(stream);','\t\tregistry().save(stream);\n\t\tsave_op22_quick_slot_refs(stream, op22_quick_slots);')
N('xrGame/alife_storage_manager.cpp','\theader().load(source);','\theader().load(source);\n\tload_op22_quick_slot_refs(source, op22_quick_slots);')
N('xrGame/alife_update_manager.cpp','void CALifeUpdateManager::new_game_for_editor()\n{\n\tm_op22_saved_dev_mode = false;','void CALifeUpdateManager::new_game_for_editor()\n{\n\tm_op22_saved_dev_mode = false;\n\top22_quick_slots = {};')
N('xrGame/alife_update_manager.cpp','void CALifeUpdateManager::new_game\t\t\t(const char* save_name)\n{\n\tm_op22_saved_dev_mode = false;','void CALifeUpdateManager::new_game\t\t\t(const char* save_name)\n{\n\tm_op22_saved_dev_mode = false;\n\top22_quick_slots = {};')
G('configs/system.ltx','legacy_shotgun_slot = true ; OP inventory slot 13, physical IX slot 14; original keys 4-7.','legacy_shotgun_slot = true ; OP inventory slot 13, physical IX slot 14; original keys 4-7.\nlegacy_quick_slots = true ; Five original OP quick-slot references, separate from modern IX slots.')
G('configs/ixray_settings/default_controls_soc.ltx','bind_gamepad use_medkit cDPAD_RIGHT','bind_gamepad use_medkit cDPAD_RIGHT\nbind use_quick_slot0 kINSERT\nbind use_quick_slot1 kHOME\nbind use_quick_slot2 kDELETE\nbind use_quick_slot3 kEND')
# Verify old actions untouched, all four modern names remain, no raw 0xB chunk reuse.
def action_rows(b):
 t=b[b.index(b'ENGINE_API _action  actions[]'):b.index(b'_keyboard keyboards[]')];return re.findall(rb'\{\s*"([^"]+)"\s*,\s*(\w+)\s*,\s*(\w+)\s*,\s*(\w+)\s*\}',t)
a,b=native['src/xrEngine/xr_level_controller.cpp'];old=action_rows(a);new=action_rows(b);assert len(old)==153 and len(new)==158 and new[:153]==old and [v[0] for v in new[153:]]==[f'use_quick_slot{i}'.encode() for i in range(5)]
assert sha(gamedata['gamedata/configs/system.ltx'][0])=='c51d59cabff190899be416dfaefcd06c337fc621f3ee22aa9a6b1577ae523848';assert len(gamedata['gamedata/configs/ixray_settings/default_controls_soc.ltx'][1])>len(gamedata['gamedata/configs/ixray_settings/default_controls_soc.ltx'][0]);assert all(f'"{k}"'.encode() in a for k in ('kINSERT','kHOME','kDELETE','kEND'))
# No existing source collision with the proposed optional chunk constant.
for q in (src/'src').rglob('*'):
 if q.suffix in ('.h','.cpp','.inl'):assert b'0x32325153' not in q.read_bytes(),q

def patch_out(changes,patchname,manifestname,scope):
 blob=b''; rec=[]
 for rel,(old,new) in changes.items():
  lines=list(difflib.diff_bytes(difflib.unified_diff,old.splitlines(keepends=True),new.splitlines(keepends=True),fromfile=('a/'+rel).encode(),tofile=('b/'+rel).encode()))
  d=b''
  for line in lines:
   if line.endswith(b'\n'):d+=line
   else:d+=line+b'\n\\ No newline at end of file\n'
  assert apply_delta(old,d)==new,rel
  blob+=b'diff --git a/'+rel.encode()+b' b/'+rel.encode()+b'\n'+d
  rec.append({'file':rel,'before_sha256':sha(old),'after_sha256':sha(new)})
  out=p/'backend-postimages'/rel;out.parent.mkdir(parents=True,exist_ok=True);out.write_bytes(new)
 m={'scope':scope,'patch_sha256':sha(blob),'files':rec,'source_commit':BASE,'verification':'Exact byte replay PASS; no C++ build or native runtime in this lane. Source candidate only, requires UI and runtime gate.','prerequisite_report':'WAVE15_QUICK_SLOT_CONTRACT_GAP.json','prerequisite_report_sha256':sha((p/'WAVE15_QUICK_SLOT_CONTRACT_GAP.json').read_bytes())}
 (p/patchname).write_bytes(blob);(p/manifestname).write_text(json.dumps(m,indent=2)+'\n',encoding='utf-8');print(patchname,sha(blob),'manifest',sha((p/manifestname).read_bytes()))
patch_out(native,'op22-native-legacy-quick-slots-backend.patch','NATIVE_LEGACY_QUICK_SLOTS_BACKEND.json','Candidate original five-key action dispatch, separate validated per-ALife references, use branches and optional chunk serialization; legacy UI companion mandatory.')
patch_out(gamedata,'op22-gamedata-legacy-quick-slots-backend.patch','GAMEDATA_LEGACY_QUICK_SLOTS_BACKEND.json','Candidate explicit legacy quick-slot opt-in and four original default keys, fifth unbound; requires native backend and legacy UI.')




