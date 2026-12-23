# Active scripted transition/helper API follow-up (Wave8+)

Scope: current dev OP Lua/configs and original PE/decompile, excluding already integrated groups. Lexical counts are non-comment candidates in scripts (not dynamic coverage, runtime reachability, or complete map of LTX indirect execution). Original addresses are decompiler VAs. No live edits or build.

## 1. Active route APIs and disposition

| API/helper | Actual callsites/count | Disposition |
|---|---|---|
| create_level_changer | 4 script files: braad_test:1350 (debug), sak:782, snp:371, spawn_level_changer:401 | Active dynamic callers use independent vector values; previous shape layout already audited. Commented oksana_spawn:1972–75 old level_new is not live. Do not infer native absence merely from an old commented call. |
| sak.get_teleport | 26 wrappers | Central helper creates/releases actual game state; no fabricated transition or story flags. |
| create_teleport/release_teleport | 74 in 7 files / 84 in 7 files | Central existing helper names, compare with engine exports only after distinguishing Lua definitions; no missing native call just because name resembles teleport. |
| spawn_id | 45 actual calls in 12 files | Original missing-key returns 65535 + diagnostic (API agent supplied unique fix21). Do not apply redundant staged variant. |
| spawn_story_id | 0 explicit Lua callsites and 0 config refs | Original registry distinct from normal story ID. Don't add fake map; only generic m_netpk optional assign_spawn_story_id branches :103–104,128–129. |
| do_teleport2 | ui_teleportator:134 and generic item route | Current top-input restoration needs actual UI null handling comparison; no forced teleports. |
| jumpTo | 4 incl. teleport timer, snp:1817, buusty_dialog:6048, fly_island:804 | Existing helper; test normal storyline only. |
| set_actor_position / set_actor_direction | 60 / 28 | Original 180772460 ForceTransform / 180772260 camera Set agrees in major behavior. IX extra car exit; two historic 3-arg snp_parad calls ignored extra original. No patch solely based on count. |
| drop_item_and_teleport | 7 | Original 180780ca0 DropItem then GE_CHANGE_POS xyz; current exact same contract. |
| telepot_allowed / teleport_start / teleportate | 3 / 3 / 1 | Script helpers, not evidence native APIs missing. |
| teleport_actor | 1 script + 4 active raw config refs | agr_knockdown.ltx:20, agru_knockdown.ltx:20, mon_osoznanie_restr.ltx:8, pri_stadium_cutscene.ltx:11. No fabricated progress. |
| set_inactivate_input_time | 3 | Already patched combined implementation; avoid duplicating. |
| map name helpers | 14 calls in 11 files | Prior game_graph.level_name_by_gvid was integrated; separate ai:level_name candidate below. |

### Unique additional current candidates (all isolated, independently checked git apply --check against their preimages)

1. `alife-level-name/alife-level-name.diff`: original ai:level_name(id), FUN_180646570 returns literal invalid_level_index for signed <1 (PE string at RVA b97df8), positive casts to u8 (wrap observed), missing nil + warning/trace. IX get_level_name derefs end. Actual id_cleaner.is_skip_level:13–15 relies on nil; calc_vertex debug loops until nil, sak quest map/offline bodies actual. Verify current valid graph name, positive absent actual graph key, 256 wrap, negative/nonpositive sentinel. Before SHA c12c5f2efa7e051655726ef6a8b438208fbcefa5281b9a3e87b352465b07c252, after ff474e512d5806ed92d9ee4a5b2c895a34056630505d020f5f132a49728d185f; diff f638c4545a9a5782a8b13647af35a7c8170d0fa8c3eb513be14b019cbd58846a. Lua read-only probe compile0; actual runtime to be done by root.
2. `level-death-time/level-death-time.diff`: original FUN_180784e60 cast/get actual unsigned level death timestamp field +0x29c, adjacent AlreadyDie same nonzero field. Existing IX CScriptGameObject::DeathTime calls CEntity::GetLevelDeathTime; exact historical alias. callback_hit.script:479–487 actual virtual NPC death classification compares timestamp; no new state. Probe compares alive 0 and natural existing corpses only, partial if no corpse. Before SHA 232e2f...c0b after 9dfd495b...1921d; diff 0777b797...46406. Check0/compile0.
3. `ruck-condition-count/ruck-condition-count.diff`: original FUN_18077ca50 iterates real ruck only (inventory offset matches is_empty_ruck), exact strcmp section, float(int(condition*100.f))/100.f, inclusive bounds, invalid owner error + 1 (historical oddity; actual actor valid). cycle_task.script:1239–1244 + many target_cond quest config sections actual. Existing m_ruck/GetCondition; volatile const percent_scale to stop FP fast reciprocal 1ULP error. Before 33c9992...65d4, after e7ac9a...40d02, diff 5347bce...245b; check0/compile0. Read-only fixture snapshots actual inventory and condition; missing matching fraction is PARTIAL. No grant/drop/items or quest completion by fixture.
4. `EXO_CHARGE_ABI_AUDIT.md`: high-priority native subsystem uncovered by cave route. Separate CSE+Lua+client equipment/UI persistence, original exo static spawn v118 and current IX save135. Not implemented. Actual cave box has exo and battery; early quest possession check proves importance. See report test matrix. Do not alias generic custom outfit or fake charge.

## 2. Negative or deferred findings (don't silently patch)

- `assign_spawn_story_id` original FUN_180646230→180660670 validates object/not -1, duplicate map, offline switch, inserts (ssid,obj.m_tSpawnID [+0x56]) into spawn map and sets obj.spawn_story_id+104. Normal dynamic story ID is a separate registry. No active caller supplies this optional field; preserve as follow-up if actual need or serializer evidence emerges, not a blind alias.
- `map_has_object_spot` original 1807dd900 returns u16 count just as IX currently. Some Lua truth tests may be historical bugs, but loops rely on numeric count. Changing type would break valid contract.
- `level.add_pp_effector` original registration takes 3 args; only two odd extra-arg calls in spawn_teleport marsh scenario found; no active config refs for those codepaths. Don't globally widen endpoint from speculative dead path.
- `actor_sleep` literal original is callback enum only, not a native method. Five legacy xr_effects calls, no active config force_actor_sleep or yan_sleep_not_relocate found. No fabricated implementation.
- `level.start_stop_menu`: ui_teleportator:on_ok:124–139 closes self then do_teleport2 unconditionally passes top input receiver. IX derefs pointer and may be nil; original wrapper delegates holder vslot0x28, unresolved nil contract. Need real UI reproducer or proven original branch before correcting.
- `OnBeforeChangeLevel` IX config callback intentionally commented game_global.ltx:57; ___ixr_engine_callbacks exists but no registered OP storyline subscriber. IX module storage/timer autoload is ignored by OP; don't mix with OP callback persistence. OP actor binder doesn't dispatch optional release_body_manager's own actor_on_save/load. Existing sak_off_corpses own path; no justification for new save packet fields. Generic sketched se_monster save_state local function isn't the native save callback. Real OP marshal callbacks use SendScriptCallback.
- Historical name/arity differences already covered by prior wave (plural/singular visibility, before/fail callbacks, NET_PACKET explicit and zeroarg r_vec3, fake-death distance): don't reintroduce alternative implementations.

## 3. Test progression

Start with isolated packet fixtures + actual read-only current maps/items; integrate only exact supporting evidence, build and new-game/save-load smoke. Continue manually through real cave and storyline with passive observer. Dynamic level changer gate stays closed until genuine progression; no forced transition/veto fake target or info/quest grant. If target absent, log PARTIAL. Prior vanilla fallback must be preserved. Only mark an actual runtime path tested when real event was executed.
