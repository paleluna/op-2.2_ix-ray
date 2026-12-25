# Wave22: legacy actor death source proof

**Status:** source defect established, exact extracted MSVC model PASS (19 cases), patch pair promoted locally. Full native build and natural-death runtime verification are independent gates. This note does not claim that a07 has passed until an actual runtime receipt exists. No commit/push/publication by this investigation.

## Observed a06 negative control

The natural-death a06 run showed a changed camera/red death vignette but no visible game-over sequence. Actual closed log `ixray-2026.12.24-12.07.27-denis.log`, 37,771 bytes, SHA-256 `09ae6fcf58118caa443db795306700f0ce8c879788aa6a6c96d478ed2effffa0`, contains zero `[OP22 GAMEOVER]` markers and zero `FATAL ERROR`, and ends with normal level/Direct3D teardown (plus known shutdown `ge_destroy` warnings). This observation is not a GPU/UI-renderer proof. The diagnostic build places `actor_die` before `start_tutorial("game_over")` and `start_request` before the loading-screen early return, so both absent markers narrow the defect upstream of tutorial creation. `CActorCondition::UpdateCondition` (`ActorCondition.cpp` around 399-412) creates the authored death effector below 0.05 health, and `CActorDeathEffector` around 1389-1420 independently hides HUD/input, applies PPE/audio, then sets health zero when PPE is released. The screenshot/vignette alone cannot establish that the virtual actor death handler was invoked.

## Original OP binary, structural correspondence (read-only decomp)

Existing local authorized DEV decomp `bin_decompiled/modules/xrGame.dll/pseudocode.c` SHA-256 `5925245a354098fe92a3f2d4ee57c9bfec131a22bf96c402b940a3169f0b39cb`. The `FUN_` labels are Ghidra addresses, not recovered source names. Matching event values: native `xrMessages.h` enum `GE_DIE=6`, `GE_ASSIGN_KILLER=7`.

| Original address/function | Lines | Evidence |
|---|---:|---|
| `FUN_18082fb80 @ 0x18082fb80` | 1115033-1115078 | Checks killer identity/sentinel, stores killer at object offset 0x2a8, sets death time via `FUN_1808312f0`, generates event 6 with target ID, writes killer u16 and zero u32, sends if on server. No actor-specific Lua continuation or early return before native event. |
| original hit caller | 1115508-1115510 | Local dead/not already dead/killer sentinel -> calls `FUN_18082fb80`. |
| original scheduled update caller | 1116181-1116184 | Dead local creature -> same event emission path with killer/self ID. |
| `FUN_1808328d0 @ 0x1808328d0` | 1116193-1116268 | EntityAlive death path invokes base death `FUN_180830980`, invokes actual death callback, then assigns killer event 7. |
| `FUN_1807f5af0 @ 0x1807f5af0` | 1097213-1097285 | Actor death calls EntityAlive death first, performs inventory/sounds, then directly invokes `FUN_18099b210("game_over")` at 1097283. |

## IX-Ray currently diverges before the native event

Pinned IX source commit `ebfe2458295a73b4e3e1c011576a5f621f629ce4` plus prior exact patches. Current source evidence (preimage line numbers):

- `Entity.cpp:122-125` and `entity_alive.cpp:272-282` both call `KillEntity` in their native local dead condition paths.
- `Entity.cpp:250-268`: for single-player player actor and `bypass_actor_check` false, preserve godmode `OnSkipKillActor` branch, call `RegisterPlayerDeath()` and `use_HolderEx(nullptr,true)`, invoke `GameObject::eActorBeforeDeath`, then **unconditionally return**. Native killer ID/death time/event `GE_DIE` code at ~294-306 is skipped. `CEntity::OnEvent(GE_DIE)` at 48-69 reads the event and dispatches virtual `Die(who)`.
- `entity_alive.cpp:369-391`: real death calls inherited base then `GameObject::eDeath` Lua callback. `Actor.cpp:1427-1530` real death performs inventory, sound, camera and dialogue cleanup then starts `game_over`. Do not replace these with direct UI/script calls.
- `script_callback_ex.h`: callback conversion is valid iff `m_functor.is_valid()`; `void` call checks callable first and otherwise returns with no effect. IX uses `eActorBeforeDeath` in `Entity.cpp` and exports the enumerator in `script_game_object_script.cpp:385`.
- Actual a06 fsgame maps `game_scripts` to `_op22_wave21_candidate_scripts_a05`, canonical SHA `a3ca0a57b0e5059360ff3e460e5d7b9e17ddfae6f014721a82155f2fe52daf27`, 704 `.script` files. Focused byte scan of all active scripts finds no `actor_before_death`, `OnSkipKillActor`, or `kill_entity(` continuation. The actual `binders/bind_actor.script:44` registers `callback.death`; at line570 it clears that callback. Thus the stock AVO path returns without native GE_DIE; this exactly predicts observed lack of upstream gameover trace. The source establishes missing event; actual natural death A/B is still required to prove the candidate's behavior in-game.

## Minimal candidate and isolation

Independent `[op22_compatibility] legacy_actor_death = true` (default false if settings pointer/section/key absent or false). Applicable only to player actor in SP with bypass false. Keep original stock godmode check, player death registration, holder detachment and registered callback behavior. Check the real callback **after** holder detachment because detachment can run Lua and register/clear callback. If it exists, script owns continuation and code returns as before. If false/absent opt-in, return as before. Only true opt-in with absent callback falls through to existing native event path; guard `AlreadyDie()` or killer already non-sentinel after detachment to prevent duplicate death when reentrant Lua completed it. One marker `[OP22 GAMEOVER] legacy_actor_death_emit` appears only on actual fallback. No Lua quest flag, health/stat change, direct `Die` or direct `game_over`, no global bypass, no alternate renderer.

Promoted local exact patch pair (preserve order: `gameover-diagnostic` -> `legacy-actor-death`; data prior `legacy-loading-pause` -> new independent flag only in dedicated isolated a07 config):

| Path | SHA-256 |
|---|---|
| `patches/op22-native-legacy-actor-death.patch` | `605c974dd26ad0bbfd1813a9d1a2e1218d5c31cdba00245f64cf768846c46e1c` |
| `patches/NATIVE_LEGACY_ACTOR_DEATH.json` | `28c197414fc2635d7d9457f224191a253bc6d614d19cbb4ab4f6c278d7a7f8c4` |
| `patches/op22-gamedata-legacy-actor-death.patch` | `e3ee2a2cadb4e50a44d9e721e0968057c6b3352e1330bd1f4ada6a3eb9488c94` |
| `patches/GAMEDATA_LEGACY_ACTOR_DEATH.json` | `51bca82af1e60b9587a43ed7e1020298e8abcd601e970bb9da3aef064de3d52d` |
| prior `NATIVE_GAMEOVER_DIAGNOSTIC.json` | `f9fa34cf8897bddd7a6b93896c5de500e065c0763f76bd0477d5ead59740f0f2` |
| `Entity.cpp` exact preimage | `d79b7cf59d583913746c56d2582dea2c6d819f97a87d0481596a77ab10949315` |
| `Entity.cpp` exact postimage | `58622ff71812ee0cf80454030a618a27aa9bc1138f14b4d17d326e49ccc4e2b2` |
| isolated `system.ltx` exact preimage | `e0aa95ff13a052a1649b1cc369a5bae1cf5b8ded844491eceb548c1583cb4975` |
| isolated `system.ltx` exact postimage | `0bdfee093403d7e9fdc86325d506011e8c2da6bb41ce105a4435483a6c8ebb0c` |

## Focused reproducible test and limitations

`pending-candidates/legacy-actor-death-wave21/test_legacy_actor_death.py` applies exact byte patch to original preimage **in memory**, verifies SHA, extracts complete `CEntity::KillEntity`, compiles this exact body using MSVC `/std:c++20 /MD /DNDEBUG` plus modeled engine service stubs. Inputs rehashed unchanged. Receipt `.local/reports/legacy-actor-death-model-a01/report.json` SHA `2080c43790792be51cefd49882006cdfa093ef81c3fbe5e995fe70d0588b1ad5`. Extracted function SHA `63c4ef012de448a550bce78261a1ad84374c319261559ee249d96ec7b16ff514`; generated C++ SHA `89cb8c2d83f6577a4496ab9ffe590346a8d035f235f34cc6bc2f6d219dabbf01`; executable SHA `a33b1a34d41de6e35794f5dd17f5cecae87c99f156a5e1fb0a8e67fdb6b9c819`. Output: `PASS 19 exact extracted KillEntity modeled cases`.

Coverage: true/no callback normal and self kill; flag false, missing key, missing section, null settings; registered callback enabled/disabled; callback registered or cleared by holder detach; reentrant detach sends one event; killer already set by detach; already death time set; godmode callback; explicit bypass; NPC; multiplayer; remote/server false; destroying entity. This is actual compile/execution of exact extracted body but modeled service/packet/Lua semantics, not full xrGame.dll ABI or actual game proof. The promoted data diff header was normalized to canonical `gamedata/configs/system.ltx` after this model run; hunk and exact postimage unchanged.

**Runtime gate:** isolated a07 with this patch pair, exact historical Cave save copied (not original modified), same natural-death route. Require marker `legacy_actor_death_emit` once, then real `actor_die`, `start_request`, `attached`, `render_admitted`, `item_timer_started` and visible authored game-over sequence; inspect complete log, no fatal, no synthetic quest/state or direct tutorial. Verify correct original game_over button functionality on normal user input. If markers show event but not tutorial, diagnose next native stage separately. No claim that FAST or prior a05/a06 saves are repaired by this patch; no stock/default or full gameplay compatibility claim.
