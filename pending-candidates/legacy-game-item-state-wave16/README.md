# Original fictional game-item state enum and read-only query

**Offline exact original evidence, one-file source replay and actual native Lua DLL model PASS. Unbuilt, native runtime untested.** The current direct legacy client API is genuinely absent, not a stale queue false positive. This source-only candidate does not change item state or simulate gameplay. Do not equate it with restoration of event callbacks or all old states.

## Active caller and original contract

- Exact current `gamedata/scripts/binders/binder_minigan.script:77` is the only noncomment Lua getter call; compares result only to `EWeaponStates.eFire` at :79. The exhaustive `EWeaponStates_str[state]` use is commented debug code. Actual active original config bindings in `configs/weapons/arsenal_mod/lmg/w_m134.ltx`, `configs/weapons/w_m_134.ltx` and `w_kord.ltx`, no reliance on a hypothetical unused API. At top level the actual original binder constructs a 16-key table using global `EWeaponStates`; absent global breaks binder initialization independently of query. Native code scan confirmed no string registration `EWeaponStates`, no `get_weapon_state`, no `on_state_change`. The current `get_state` returns *current* IX CHudItem state numbers, so raw alias is incompatible.
- Original OP `xrGame` client Lua registration `FUN_1805d9830` lines 891500–891501 binds `get_weapon_state` to `FUN_1805dc910`; body 892330–892362 checks CWeapon, returns original state field at +0x448, logs and returns 0 if non-CWeapon. Original separate CSE getter `FUN_1809bd200` returns +0x201 byte; no active Lua call here on CSE, do not conflate. Original global enum registration `FUN_1807837d8` lines 1053291–1053338 contains all 16 literal names/values. Exact large pseudocode hash and source evidence in `OFFLINE_SOURCE_AND_LUA_EVIDENCE.json`.
- Current actual native `HudItem.h` and `Weapon.h` logical enums read directly, and `CHUDState::GetState()` returns current state. Confirm logical state case anchors `HudItem.cpp:260,268,283` (hidden/showing/hiding), `Weapon.cpp:1550–1553` (fire/fire2/switch/reload), `WeaponMagazined.cpp:1110,1113,1116,1146,1151,1156,1167` (idle/fire/misfire/reload/show/hide/hidden) and `WeaponMagazinedWGrenade.cpp:792,822` (switch). No equivalence inferred solely from old numeric IDs.

| Common logical state | Actual IX | Original OP |
|---|---:|---:|
| Idle | 0 | 0 |
| Showing | 1 | 4 |
| Hiding | 2 | 5 |
| Hidden | 3 | 6 |
| Fire | 10 | 1 |
| Fire2 | 11 | 2 |
| Reload | 12 | 3 |
| Misfire | 13 | 7 |
| Switch | 14 | 9 |

Old `eMagEmpty` 8, `eDetachScope`/`eAttachScope`/`eDetachGL`/`eAttachGL` 10–13 and `eProcessScope`/`eProcessGL` 16–17 exported as original constants for compatibility with the actual table initializer, **not emitted by query as invented transitions**. New-only current logical states explicitly return 255 (not a legacy enum member) and warn once per distinct native state via thread-safe atomic bool array, not every frame. Sole actual query consumer's equality with original eFire is safe for unmapped 255 and maps to the native fire state only. Nonweapon original 0/error semantics preserved. No other state-mutating behavior, damage, transitions, or game item logic introduced.

## Candidate / independent checks

`prepare_verify.py <repo> <DEV>` verifies actual exact Wave16 source preimage SHA d20c9a67…, original decomp enum and getter, all current script registrations and live getter call sites, authored config bindings, exact current state enum values; applies exact generated patch in memory with project `verify_native_patch_chain.apply_delta`, reverse checks all unrelated bytes, then loads actual SHA09fd... Wave16 Lua DLL standalone and tests the actual original binder lookup table plus sole equality branch against all 256 possible raw native state bytes. Nine exact shared mappings, 247 explicitly unmapped, 16 original enum constants; no native engine or game objects loaded. Source and live files remain byte-identical. `NATIVE_LEGACY_GAME_ITEM_STATE.json`, patch, actual proof and model only. Future root may build and test in bounded actual game scene, preferably nonintrusive appropriate inventory state/ordinary gameplay; not tested so far.

Separate remaining gap: actual original `bind_fot.script` and `binder_detonator.script` also use `EWeaponStates` names for `on_state_change`; current source does not dispatch that named legacy binder callback. This enum/read-only API candidate does **not** create callbacks, alter state packet numbering, or claim those mechanics now work. Investigate callback dispatch/lifetime separately before ordinary gameplay tests. Keep original CSE getter separate too.

Other queue triage: `can_switch_online/offline` getter is not missing; explicit `luabind_virtual_alife` wrapper const0 macro registers it, setter separately present. `include_file`/`iterate_sections` no active literal calls after earlier adaptation; `get_table`, `monster_species`, `level_name_by_gvid`, `dev_mode`, current ammo type and addon APIs already present. Remaining legacy car query is read-only and exact but lower priority: original visual callback dispatch itself absent, sole authored specialized binocular feature. `assign_spawn_story_id` generic packet modify branch needs actual callers confirmed; do not restore by guessing registry semantics. No changes to these alternatives.
