# Actual pending timer save/load fixture (fresh IX only)

`timer_pending_runtime_fixture.py` prepares two *new isolated cloned script trees* and two fsgame configurations in the designated DEV root. No live `gamedata`, actor binder, timers, original fsgame, or existing saves are modified; no deletion/cleanup. Each clone is <10 MB. All unrelated copied scripts are hash-checked. IX `script_engine.cpp:194,203,335`, `lua_ext.cpp:178`, `ai_script_lua_extension.cpp:128` use `$game_scripts$`, so the test config changes that alias alone to the clone (plus `$app_data_root$` to disposable new appdata). A runtime guard checks all three resolved aliases (scripts, appdata, game_saves) and `.scop` save extension before any test action. If clone did not load, there is no fixture marker; do not infer success from game launch. Parent controls launch.

## Exact expected behavior

- Fresh isolated create variant temporarily defines two benign timer callbacks at actual actor `update250` around original `Timer:update()`. Once normal game/save gates allow, uses actual `Timer:start_game_ms` to schedule two distinct already-overdue fixtures A then B. No quest flag changes, real item spawn, forced movement, or unrelated timer mutation.
- Inside A (called by actual CTimer:update) requires B exactly once in durable hidden `OP2.op22_pending_due_timers`, and `Timer:has(B)==false` as original hidden snapshot. Schedules *new* timer C using same timer name as B, now in durable normal `OP2.timers`; A sets fixture-only marker `a=1,b=0,c=0` and executes `console save op22_timer_pending_<tag>` from inside the callback. Require actual `.scop` exists synchronously immediately after console returns. Decode actual native current Marshal byte buffer, verify A popped, B one pending row, C one normal row, state marker before A-return and B/C execution. Then set `save_returned=true` in live state, intentionally absent in saved snapshot.
- Old B executes exactly once in original update, sees C still pending on regular timer list; after old update completes, C executes once next update. `PASS create` marker.
- Stop actual process and run `--check-create` outside game. It confirms marker order/count, actual unique fresh IX `.scop` v6 header, stores source SHA. Then real reload of same exact named save via verify clone and same isolated appdata. First actor `Timer:update()` hook verifies original pending B/normal C and marker `a=1,b=0,c=0,save_returned=nil` from save taken inside A. Native loaded Marshal bytes independently match. B resumes exactly once first, C only next update; A never runs or saves again. `PASS verify` marker. After stop `--check-verify` checks both logs/order, no repeated save, exact source SHA unchanged.
- Slow/paused actor update or legitimate save gate can yield no/inconclusive marker, not a feature failure. Do not bypass conditions or synthesize quest flags. Pending patch not required live; if current timers preimage 21d17... matches, apply exact candidate only inside fixture clone. If already postimage 2d18... use exact existing. Other hash refuses rather than guessed rebase. Default actor baseline exact SHA 35899bb... (timed combined); if evolved, parent may explicitly supply verified clean `--actor-sha`. No active-probe binder accepted accidentally.

## Parent commands

Set `$dev` to designated DEV, `$dll` to verified target's Lua DLL (or DEV/bin/xrLua.dll for compile-only), `$engine` to target binary in DEV, `$script` to this Python harness. Use fresh lowercase ASCII tag `pending01` (or another unused). The tool does not run game itself.

```
python $script --game-root $dev --tag pending01 --lua-dll $dll --dry-run
python $script --game-root $dev --tag pending01 --lua-dll $dll --prepare --seed-settings
```

Prepare creates `_appdata_ixray_timer_fixture_pending01`, two `_op22_timer_scripts_pending01_{create,verify}` clones, `fsgame_timer_pending01_{create,verify}.ltx`, and manifest inside isolated appdata. `--seed-settings` copies only existing settings files (`user.ltx`, `ixr_options.ixr/.ltx`, settings/*.ltx), no saves. Optional; choose as needed. Launch from DEV cwd with relative config name, not absolute path with spaces. Typical arguments create:

```
-fsltx fsgame_timer_pending01_create.ltx -silent_error_mode -start server(all/single/alife/new) client(localhost)
```

Wait for `PASS create` in isolated `_appdata.../op22_timer_pending01_create.probe`, stop engine cleanly. Then:

```
python $script --game-root $dev --tag pending01 --lua-dll $dll --check-create
-fsltx fsgame_timer_pending01_verify.ltx -silent_error_mode -start server(op22_timer_pending_pending01/single/alife/load) client(localhost)
```

Wait for `PASS verify`, stop. Then:

```
python $script --game-root $dev --tag pending01 --lua-dll $dll --check-verify
```

No cleanup automated; all created files retained for proof. Only named isolated fixture `.scop` read by check commands. Existing main DEV appdata, saves, gamedata, original fsgame protected. Source save is protected by SHA checked after verify; verify mode never requests save. Natural isolated autosaves may occur separately, not the fixture source. Native actual game not run by staging agent.

## Staging checks

Actual DEV current actor hash 35899bb363462622fca8607acc449306bedd4a14bbddcf7d35483cbf29310c49 (without typo space); timer candidate postimage 2d18b4c7692100374cb24ef07d7c84b47a69fd8f8c75ff52bf99346c0d259591. Both cloned actor variants + candidate timers syntax compiled via actual DEV xrLua DLL; exact two aliases rewritten; dry run no writes. `test_timer_runtime_fixture_mock.py` passes actual candidate CTimer source and full fixture create+reload logic in isolated actual xrLua with mock alias guards, in-memory synchronous save and native Marshal data model. This validates fixture logic only, not actual native runtime. Native game run by parent still needed.