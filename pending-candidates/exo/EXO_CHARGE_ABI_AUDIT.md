# OP-2.2 exoskeleton battery state: original ABI and implementation plan

**Status:** source/PE/config evidence only; not implemented or runtime-tested. This is native equipment state, not a Lua stub. A staged analysis for the integration owner; no game/source changes, build or save import performed.

## 1. Why early progression depends on this

- `gamedata/scripts/arhara_dialog.script:267–269`: `new_inventory16()` creates `m_inventory_box16` via the ordinary spawn route. `configs/creatures/spawn_sections.ltx:4957–4958` links to `scripts/treasure/m_inventory_box16.ltx`; its lines 6 and 19 include one `exo_military_outfit` and one `akkumulytor`. `arhara_dialog.script:280–289`, `peshera_veshabar_have()`, explicitly checks possession of the exoskeleton among actual quest prerequisites. Do not satisfy the check artificially.
- `configs/misc/outfit.ltx:2104–2125`: class `EQU_EXO`, allowed batteries `acumm, akkumulytor`, moving/sprint/jump discharge rates 0.00000075/0.00000128/0.00045, and configured warning sounds. Other actual variants/config inheritance differ. Plain `exo_outfit` :1656–1676 has rates 0.0000012/0.00000223/0.00044. `exo_mil_exoskeleton` :2454–2476 and upgrades :2506/:2532/:2555 have their own values/allowed sets. Some classes allow `ekza_akkumul` or only that section. Read configuration, never hardcode a global battery.
- `configs/misc/items.ltx:1063`, `arhara_items.ltx:772,870`: real battery inventory sections and weights (acumm 1.25, akkumulytor 2.0, ekza_akkumul 3.0). Condition is the stored charge, not a synthetic integer or an invented default. `dialog_exo_charge.ltx` uses compatible actual batteries/charger.
- IX `src/xrGame/ExoOutfit.h:10–15` final class only a default ctor/dtor over CCustomOutfit; ExoOutfit.cpp contains includes only. `src/xrServerEntities/object_factory_register.cpp:369` maps equ_exo to **CSE_ALifeItemCustomOutfit**, unlike original distinct CSE type; no client charge handle, methods or state. Existing `CSE_ALifeItemCustomOutfit` STATE delegates base, UPDATE adds condition q8 (Items.cpp:1517–1563). Current apparent equipment presence is not evidence that the charge system works.
- Existing OP Lua packet schema `m_netpk.ltx:45 equ_exo=cse_alife_item_exo_outfit`; `m_netpk.script:2950–2962`: base CSE custom outfit plus per-entity STATE battery_section sz default '' and battery_charge q8 default0; UPDATE battery_charge q8. This independently corroborates the exact native class/tail below.

## 2. Original evidence and cross-checks

Source for OP references: `bin_decompiled/modules/xrGame.dll/pseudocode.c`, function VAs below, original PE data constants, vtable/RTTI. `FUN_<VA>` names are decompiler identities, not invented API symbols.

### CSE class and packet format

Original RTTI: CSE_ALifeItemExoOutfit type descriptor RVA d3b110, primary vtable RVA c29848; base CSE_ALifeItemCustomOutfit TD d3f728/vtable c295c0. Secondary vtable at offset 0x10 shows overridden STATE/UPDATE methods, confirming inheritance. Original ctor 0x1809c0470 initializes actual shared_str at +0x1f8 empty and float +0x200 zero. Not a generic outfit with a Lua table.

| Native address | Operation | Proven order |
|---|---|---|
| 0x1809ba570 | STATE_Write | base custom outfit, NUL-terminated battery section, q8 charge [0,1] |
| 0x1809ba5e0 | STATE_Read | base, read those two fields **only m_wVersion > 0x7b** (=124+) |
| 0x1809ba3c0 | UPDATE_Write | base update (includes ordinary outfit condition q8), extra charge q8 |
| 0x1809ba410 | UPDATE_Read | base; >=124 reads charge; older version reads only if packet bytes remain |
| 0x180904c90 | client→server sync | actual live object ID lookup, exact CSE_ALifeItemExoOutfit cast; copies shared_str +0x1f8 and full float +0x200. Wrong class diagnostic, no detached map. |
| 0x180904b00 | client net_Spawn | base; configured nonempty battery support check; exact CSE Exo cast; restore section+charge into client |
| 0x180904a20 / 0x180904ab0 | client net_Import/net_Export | base then one charge byte q8, not another string |

Secondary-vtable adjusted offsets +0x1e8/+0x1f0 correspond to object +0x1f8/+0x200. PE q8 denominator float at RVA c52e88 is 255.0001068 (~255.0001f, agrees with IX NET_utils); q8 roundtrip tolerance approximately 1/255, not exact arbitrary floating point equality. Keep inherited ordinary outfit condition independent of battery condition.

Original Lua registration of CSE class cse_alife_item_exo_outfit (pseudocode lines around 1261190) inherits custom outfit and exposes class functions; mirror the project registration mechanism, not a Lua-only class alias.

### Original all.spawn and IX save compatibility

Direct binary byte scan of original `gamedata/spawns/all.spawn` (9,905,055 bytes):
- `l01_escape_inventory_box_0003` instance name offset 0xe5415, `01 00 inventory_box\\0` prefix, flags 0x21, packet version 118.
- `exit_to_garbage_01` offsets 0xd2f62 and 0x1ac0d3, `01 00 level_changer\\0` prefix, same packet version118.
- Crucial: 23 explicit EQU_EXO sections in outfit.ltx; byte-exact ordinal scan for `01 00 <section> 00` finds **one actual direct preplaced exoskeleton**: `outfit_lethalspeed_exo_m2`, object name `jup_outfit_1`, M_SPAWN section offset 0xae0f5/name 0xae111, flags0x21, version118 (raw `21 00 76 00 07 00` = flags, version, script version). Cave `exo_military_outfit` appears dynamically from box, not as direct preplaced record. Text matches inside box custom_data are not packet entities. Scan covers explicit class declarations only; inherited sections are additional possible entities.
- Packet field offsets after name_replace terminator: game/RP 2 bytes, vec3 position/angle 24, four u16 RespawnTime/ID/Parent/Phantom 8, flags at +34, version +36. Source agrees `xrServer_Object_Base.cpp:272–297`. Old spawn version118 must never consume nonexistent new battery STATE tail.
- IX current global SPAWN_VERSION=135, `CSE_Abstract::UseCurrentSpawnFormat()` at :187–192 uses current version and A flag, B false. `Spawn_Write()` writes current version, script version and state size (at :247–254, size includes its own u16); `Spawn_Read()` sets version and reads state size (:361–367). Script version is independent; original all.spawn example script_version 7.
- **Fresh new IX save with installed battery must roundtrip section and charge**, even if initially sourced from v118. CSE writer must write for current format; old mission spawn reader must preserve v118 base layout. This is not a request to import old commercial OP save files.
- Previous IX development saves may already report 135 while having no Exo tail because the old mapping was generic. Version>=124 alone cannot tell this apart. Proposal: explicitly require fresh current IX saves for this compatibility checkpoint unless deliberate, tested support for those earlier dev saves is implemented. If supporting them, bound STATE end using entry cursor + size - sizeof(u16), validate tail after base and before read_stringZ/q8 (include null terminator within end), distinguish a zero-byte tail only as the known older IX format. UPDATE handling requires the real length-delimited update subpacket/cursor contract: do not infer safety solely from whole-packet r_eof. Never swallow malformed partially present fields or read beyond entity boundary. Do not bump every global spawn version just to hide a local format change; explicit version/discriminator can be chosen only after auditing all writers/readers.
- Preserve the OP native v118 exception and current IX own save; no fake default field if a charged old/new packet claims tail but is truncated.

### Client state and actual Lua ABI

Original CExoOutfit RTTI TD d18280, primary vtable c0b198 (base CCustomOutfit TD d19dd8, vtable c0a6d8). Original ctor 0x180905b70 initializes rates (+4c0,4c4,4c8) to zero; support list initially empty, battery shared_str +528 null and charge float +530=0. Load 0x180905710 delegates inherited Load, reads optional discharge_moving/sprint/jump default0, parses optional comma-separated batteries (assert nonempty when present), optional snd_accum_attach/detach. 0x180905500 tests support list nonempty, 0x180905570 tests actual section membership.

Lua CExoOutfit registration 0x1805cc420 (no constructor); game_object getter registration 0x1805d9830→0x1805dc000→0x18005b040:
- `game_object:get_exo_outfit()` returns borrowed valid client CExoOutfit pointer or nil for any other item. No ownership/adopt/new instance; storage viewer uses it on generic outfits.
- `exo:is_charged()` 0x1805ccab0 is **installed section exists**, not charge>0. A depleted still-installed battery is valid. Invalid receiver follows original log/default; no synthetic object.
- `exo:get_charge_info()` 0x1805cc8a0 returns a fresh table of section+charge only when installed; otherwise empty table. Mod scripts append `condition` to capture separate outfit condition; it must not alias native state or a reused table.
- `exo:discharge([spawnBattery])` wrapper 0x1805cc690 takes a default/optional bool and returns fresh table of pre-clear section/charge. Native 0x180905e30. Script deliberately distinguishes false/nil from true, detailed below.
- `exo:update_charge(delta)` 0x1805cc850→0x180905d90 adds float delta and clamps 0–1 (original comparison path also sets NaN to0). No battery spawn, no sync invocation directly in that body. Preserve eventual persistence via verified lifecycle synchronization, not a fictional Lua cache.
- `exo:set_charge(section,charge)` 0x1805cc620→0x1809062a0 checks `pSettings->section_exist(section)` (not the physical allowlist), ejects previous battery via discharge(true), sets raw supplied float/section, attach sound and sync. Valid script callers pass finite range; do not silently clamp or create an unknown battery. Full exact invalid/no-existing-battery behavior still needs branch review on integration. Native setter body has no obvious inv_weight addition unlike physical attach.

**Physical inventory semantics** (virtual game objects only):
- 0x180904e30 physical install from real inventory first discharges previous, validates actual item and allowed section, takes battery item's condition as charge, installs section, increases outfit inv_weight by actual configured weight, plays sound, syncs CSE, sends game GE_DESTROY for the consumed battery ID. A single physical object is consumed; no phantom battery.
- 0x180905e30 discharge when installed and flag true: native creates one battery of same section at actor's position/vertex and correct parent (outfit's parent or actor), CSE battery condition set to existing charge, sends spawn packet, subtracts configured battery weight. Then common path clears charge/section, sound and syncs. Flag false/default: no physical spawn and no corresponding weight subtraction observed; table returned to caller allows stash system transfer. This is not interchangeable with true.
- Weight caveat: script setter (valid config section, bypasses physical allowlist) and net_Spawn copy state without obvious physical weight addition; false discharge likewise lacks the true path subtraction. Keep evidence and independently measure original behavior/derived weight recomputation in IX; do not invent extra +/- operation causing repeated load/ejection drift. Physical attach/eject inverse must be verified.

### Actual script consumers (not hypothetical APIs)

| Caller | Required semantics/test |
|---|---|
| callback_use.script:45–62; meceniy_outfit.script:69–77 | capture charge table + separate outfit condition; release previous outfit; create upgraded outfit; client_spawn_manager callback passes table to set_condition then set_charge(section,charge). Uncharged getter returns empty table, so unguarded upgrade may encounter nil args; inspect actual valid precondition before changing script; no fabricated battery/charge. |
| ui_storage_viewer.script:81–98,662–674 | generic outfit getter nil safe; table captured only installed; on reconstruct, set condition separately and call set_charge only if stored section exists. |
| safe_storageviewer.script:866–879 | check equ_exo and installed; discharge() **without argument**, store section + rounded charge×100 as item type9. No materialized duplicate battery. |
| binder_skat.script:15–42,173–226 | cache borrowed Exo handle; explicitly tests is_charged and charge>0, applies charge deltas. One historical redundant self argument. Avoid conflating depleted/absent. |
| binder_mon.script:53–61; binder_minigan.script:69–87 | explicit discharge(true) after depletion. Distinct from storage default; only the ordinary battery ejection ABI is relevant here. |

## 3. Original movement and UI - pending exact call cadence

Original CExoOutfit vtable differences also contain game movement state:
- primary slot83 / 0x180904970: subtract rate_jump/condition; slot84 / 0x180904800: moving subtraction with actor mask0x700 gate, fallback actor power reduction when empty section or charge approximately zero, amount (discharge_moving/condition)*400.f; slot85 / 0x1809049c0: sprint subtraction with mask gate. This is observed original virtual game equipment code; **caller cadence and mask's exact names are not yet proven**. No multiplying by frame time/adding a per-frame tick based on intuition.
- slots86/88, 0x180904700/780 compare absolute charge to epsilon (constant RVA c52b88 ~1e-5), slot87 always true; slots89/91 0x180904630/690 display cant_exo_jump/sprint UI warning. Existing ordinary hunger/movement gating in IX Actor_Movement.cpp:732–755 must remain additive, not overridden or bypassed.
- Physical battery GUI original direct calls visible in call graph: 0x180aac490, 180aacf20 (list/attach), 180aae150 (attach/detach), 180aaed00 membership, 180ab1650 support, 180ab2ee0 & 180ad03b0 discharge; 180b443a0/180b50aa0 membership. IX's current inventory/actor-menu UI and use event facilities must be mapped to those roles. Never implement only a script setter if actual game player's install/eject interface is absent.

## 4. Bounded native implementation split (no patch yet)

1. **CSE/server serialization and export**: derive CSE_ALifeItemExoOutfit from CustomOutfit, typed actual section + float, ctor format, matching STATE/UPDATE, ordinary condition preserved, exact factory map and Lua CSE registration. Source areas Items.h:323 onward, Items.cpp:1517 onward, Items_script2.cpp:82 onward, object_factory_register.cpp:369, class inclusion/export lists and server/editor configurations. Verify v118 static spawn read, new current write/read, bounded packet, old obsolete dev save policy; prove compile/link and packet fixture independently before client battery UI.
2. **Client + Lua and lifecycle**: real CExoOutfit members, config load, borrow getter on CScriptGameObject using typed cast, luabind 0/1 bool discharge arities and fresh table semantics, update/set APIs; actual CSE sync and client spawn/import/export; real attach/eject via existing inventory and server event APIs, condition and allowed section validation, exactly-once transfer. Identify net_Destroy, save/offline transition and server copy scheduling; don't lose deltas committed before save. Retain vanilla outfits as current behavior. No CSE-only completion claim if UI/state absent.
3. **Movement and inventory UX**: verify original callsites/cadence/mask before implementing rate/gates; integrate existing actor conditions/movement policy and inventory/drag/drop/battery eject menu with real accepted sections and origin game UI strings. Preserve existing other restrictions. Reconcile warning and attach/detach resources with original configuration. Movement/gameplay measurements must be on actual equipment; no never-drains/no-condition fallback.
4. Integration owner runs separate build+newgame and staged probes, then genuine manual early cave storyline. Regression order CSE packets→client state→UI transfer→save/offline→movement→quest. Any failed arm is a blocker/partial, never silently PASS. This is reasonable Astra work if native ownership/ejection/serialization lifecycle is unclear; evidence subtasks can be split among existing agents. The remaining unresolved caller cadence, weight quirk and older IX update bounds are exactly where deeper native analysis adds value.

## 5. Runtime/test matrix (planned, none executed here)

Use isolated dev fresh IX save with snapshot/restoration. Do not fake story flags/teleport, alter existing real saves, or spawn quest prerequisites just to claim completion. C++ packet fixtures using real CSE classes can test serializer independent of actual storyline; any disposable synthetic test item must be explicitly isolated from regular save and gameplay claims.

| Test | Setup/action | Expected evidence |
|---|---|---|
| S1 v118 original spawn | parse exact jup_outfit_1 record, load ordinary all.spawn | no overread; inherited fields/packet cursor correct; default original absent battery; no corruption of following entity. |
| S2 base/Exo current serializer | actual base CSE outfit and Exo; roundtrip new version135 STATE/UPDATE | base unchanged byte layout; Exo section+q8 and outfit condition preserved; 0, middle finite fraction,1; assert exact cursor/remaining. |
| S3 legacy earlier IX development saves | documented fresh-save requirement OR actual bounded legacy fixture if chosen | no unsupported old save misread; deliberate error or proven safe support, never guessed fields; truncated nonempty tail fails safe. |
| L1 client ABI | real ordinary outfit and actual uncharged Exo | generic nil; Exo valid handle, is_charged false, get_charge_info empty; calling twice independent tables; no new object or ownership. |
| L2 install/depleted/delta | take cave battery and exo through normal gameplay, install via intended UI; query snapshots | consumes exactly one matching battery; correct section and charge=item condition; delta clamp; installed charge0 still is_charged true; unrelated item remains unchanged. If not reached log PARTIAL. |
| T1 true eject / replacement | install real accepted item, eject true and then another accepted battery | exactly one battery same section+condition generated, clears section, no duplicate; invalid config section rejected without fabricated state; physical allowlist checked only for real attach; weight measured pre/after. |
| T2 false/default transfer | actual safe_storageviewer transfer and restore | no world/inventory duplicate on discharge(), returned pre-clear table correct, stored type9 rounded condition, reconstitutes same section/charge; separate outfit condition preserved. |
| T3 upgrade transfer | actual charged configured upgrade action; inspect uncharged equivalent independently | spawned callback restores condition/charge with original allowed list, original item released once; no nil crash in actual allowed empty path (if original caller truly requires charged, test separately without bypass). |
| P1 persistence | fresh current IX save from actual installed partially charged outfit, reload; legitimate offline/online and normal level transition when story permits | save/load client and CSE section match; q8 tolerance; no battery duplication, weight drift; current save with copied previous q8 state; ordinary outfits unaffected. |
| M1 movement | actual charged/depleted Exo versus normal outfit over deterministic elapsed/cadence, only normal character movement; UI warning | rates per verified original call cadence, correct permission/warning and existing hunger restrictions; no invented free movement or idle drain. |
| Q1 storyline | manually attain actual m_inventory_box16 and pick up outfit/battery; legitimate cave completion and return | real possession prerequisite satisfied, ordinary UI/quest events occur, save/load at before/after checkpoints; do not label full story complete just for startup or isolated fixture. |

Open questions: exact original movement call cadence and CActor mask names; physical attach/eject UI mapping; weight recomputation across net spawn/script setter; UPDATE packet bound/discriminator for obsolete IX development saves; invalid nil upgrade path in actual OP. Resolve with original comparisons and targeted tests, not stubs.
