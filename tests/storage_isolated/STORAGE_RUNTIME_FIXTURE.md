# Wave8 isolated actual anomaly INI + timed-input persistence fixture

Use `storage_runtime_fixture.py` and new tag `storage01` (or any unused lower-case ASCII tag). Actual native Wave8 Lua syntax dry-run and in-memory mock orchestration passed. Actual game test is assigned to root only. No original OP save import, no real save, no modification of live scripts/config, no manual binder load/save calls. All actual game execution happens in disposable script clone/appdata aliases. Existing output paths cause preparation refusal; no cleanup script. The source `.scop` is private to the fixture and verified exact unchanged after reload.

## Commands (PowerShell; parent runs)

```powershell
$repo = 'C:\2. Git\op-2.2_ix-ray'
$dev = (Get-ChildItem -LiteralPath 'D:\2. Games\2. InstalledGames' -Directory|Where-Object Name -Like '*2.2* dev').FullName
$h = "$repo\.local\agent-staging\active-storage\combined\storage_runtime_fixture.py"
$dll = "$dev\bin_ixray_wave8\lua51.dll"
$tag = 'storage01'
# Ensure engine closed and root's latest temporary probe restored before prepare.
python -B $h --game-root $dev --lua-dll $dll --tag $tag --dry-run
python -B $h --game-root $dev --lua-dll $dll --tag $tag --prepare --seed-settings
```

Prepare pins exact live Wave8 five postimages from combined anomaly/timed candidates + pending timer patch (actor SHA 35899bb3...); if a later production binder change applies, rebase explicitly, never clone a temporary probe. `--baseline-file` only permitted for dry-run against known pristine backup. It reads/copies settings only (optional) under `_appdata_ixray_`, no source saves. Files are created exclusively under new `_appdata_ixray_storage_fixture_storage01`, `_op22_storage_scripts_storage01_{create,verify}` and `fsgame_storage_storage01_{create,verify}.ltx` in DEV. Source scripts/config hash verified unchanged. Runtime logs raw normalized alias paths and refuses incorrectly rooted paths before doing anything. Same proven exact relative or fs_root-anchored absolute v2 guard as pending02.

Launch **from DEV cwd** using root's existing isolated runtime runner (same invocation style as successful pending02), mode create:

```
bin_ixray_wave8\xrEngine.exe -fsltx fsgame_storage_storage01_create.ltx -silent_error_mode -start server(all/single/alife/new) client(localhost)
```

Wait for `PASS create` in `_appdata_ixray_storage_fixture_storage01/op22_storage_storage01_create.probe`, then stop engine by normal runner. Fixture takes only one named synchronous save, `op22_storage_storage01.scop`, and does not manually call actor binder serialization. No rerun create with same tag. Verify create and establish original save SHA before load:

```powershell
python -B $h --game-root $dev --lua-dll $dll --tag $tag --check-create
```

Reload actual fresh IX named save using separate clone:

```
bin_ixray_wave8\xrEngine.exe -fsltx fsgame_storage_storage01_verify.ltx -silent_error_mode -start server(op22_storage_storage01/single/alife/load) client(localhost)
```

Wait for `PASS verify native save/load + natural expiry` in `op22_storage_storage01_verify.probe`. Natural duration is **120 game seconds**, not wall seconds; game factor 5 is ~24 seconds after actor starts updating. Do not fast-forward or alter the lock state. If elapsed game time already exceeds 120 before actor net_spawn (or actor never updates), fixture fails/inconclusive, not automatic engine defect; preserve logs. Root runner should leave enough time for sync + natural expiry. Stop game and run:

```powershell
python -B $h --game-root $dev --lua-dll $dll --tag $tag --check-verify
```

Important: native level.disable_input/enable_input are void, no exported flag getter. Fixture records execution of exact actual production calls in their existing branches (not physical key event behavior). It demonstrates restored exact duration/calendar, actual input toggles invoked and all state cleared; does not claim physical input device test. No world quests or actual anomaly zones touched. Bread objects are actor-owned inventory, not `iAmAnomaly` class or `anoms_container` registered; `amk_anoms.pre_blow_off` only considers that container and registered anomaly class (script lines 334–346). Fixture does not call `set_online_anomaly_status` on bread or actual enemy/anomaly objects.

## Required proof markers

- Create `PACKET_CONTRACT` actual engine NET_Packet boolean branches, leap-date CTime at 999ms, typed following values, exact sentinel; `INI_CREATE` two distinct bread IDs, on→off→del native raw merge CRLF/comment/valueless and unrelated sections preserved, invalid rejected, independent object never gets dyn_anom. Direct `op22_anom_data/save` native object path (not original name-keyed shadow). `LOCK_CREATE` active actual _g API captures full CTime/duration and safe xr_logic numeric/string/boolean-false marker. `SAVE_WIRE` actual actor packet delta9. `SYNC_SAVE` exact Marshal persistent duration and IDs captured pre-return. `PASS create`.
- Verify `LOAD_WIRE` actual IReader cursor delta9; `LOAD_CHECK` exact full calendar/duration and immediately following xr_logic pstor marker through real production binder; `SPAWN_LOCK` real level.disable_input executed after restore; `INI_RELOAD` exact same two IDs and raw bytes/native parsed properties; `EXPIRED` natural actual level.enable_input then both transient fields + persistent duration removed; `PASS verify`. Hash checks exact source `.scop` and create marker file unchanged.
- This is intentionally a benign persistence fixture. It validates `op22_compat` storage helper and actor timed save/load path; not dynamic anomaly generation distribution or physical input device. Earlier `test_active_storage_combined.py` exact patch replay/mocks check the guarded `amk_anoms` online update branch and absent timed flag reader branch too. Native fresh game/reload required for actual runtime PASS.

No destructive cleanup. `--check-create` exclusively creates the proof JSON; a repeat refuses rather than replacing evidence. If actual failure, use new tag for retry after evidence review. Do not import older original OP save.
