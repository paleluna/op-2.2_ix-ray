# Wave8 isolated two-phase native autosave archive proof v2

Use `autosave_archive_isolated_wave8_v2.py` (not v1): exact relative or `$fs_root$`-anchored path checks accept engine alias semantics while refusing same-suffix wrong-root paths. Actor-loop mismatch logs refusal and performs no fixture action. No live gamedata/fsgame or existing saves modified. Native actual game runs only by parent.

## Wave8 readiness proven read-only

- Current native `fs_registrator_script.cpp` SHA `7eed52434c0fc68b95341e946b313f5c3b354642d7ec72483066931d6b3e9c48` matches archive patch postimage. DEV `u3_utils.script` SHA `9894160eea1793622f3eb599732e83d4b114b6a798c18728a4143c3d266a597b` exact safe archive Lua helper postimage.
- `bin_ixray_wave8/xrScripts.dll` SHA `e3808c8808050791a0fc09bdb50910f129dc798f1b994b2a4570d376c50fe05a` contains native `op22_archive_autosave\0` export literal and 12 archive warning strings. Wave8 `xrGame.dll` SHA `842e23797b588649ea9198bac950f8b3c666357835b21db0d32d2be8020b98b0`; Lua DLL SHA `09fd13282c381f5b9afae3debb986474656d466006c80591e9da251f0ddcc47c`. These are fingerprints, not runtime proof.
- Native `op22_archive_autosave` accepts arbitrary safe `.scop` source leaf (not fixed original `_autosave`) and base leaf. Exact current ext/version guard, wide Win32 exclusive copy into non-.scop temp, byte equality, no-replace publish, collision suffix, idempotent retry, original retained. CLocatorAPI `file_list_open` at LocatorAPI.cpp:943 calls `check_pathes` only if already marked; native helper explicitly rescan/clears. Fixture uses non-ex list (not `file_list_open_ex`, which forces rescanning), checks indexed exact name via `exist`, current save header and size, logs UTF bytes.
- Existing tracked fixture `tests/autosave_archive_runtime_probe.py` legitimately tests native behavior but temporary live binder and only after-archive external SHA. New variant uses existing shared Lua index and external pair verification but fixes those limitations with two new clones and source proof BEFORE archive.

## Why exact relative alias guard matters

Native `FS_Path` constructor copies configured root; LocatorAPI parser uses existing alias path only when root token names a known alias, otherwise raw configured path. `$app_data_root$` line is direct `_appdata_ixray_archive_<tag>\`, so FS.update_path normally returns exact relative folder, and saves inherits relative; `$game_scripts$` anchored `$fs_root$` normally absolute. Timer pending01 failed only v1 leading slash guard despite physically correct isolated appdata. New guard normalizes separator/case/trailing slash and leading `./`; accepts either exact expected relative or exact `$fs_root$` joined to it. It rejects `D:/other/same_expected_suffix`, missing alias, wrong extension. Logs all native raw root/app/saves/scripts via `SemiLog` `OP22 ARCHIVE ALIAS OK/REFUSED …` before any marker or archive; fail sets state completed and returns without throwing actor loop or taking action. External staging records exact new config and cloned path hashes, validates directories under DEV; no arbitrary alias suffix acceptance.

## Parent-run instructions

Choose new `archive02` tag (or unused lowercase ASCII). Set `$dev` to designated DEV, `$script` to this Python harness. Root may optionally specify `--actor-sha` only for verified pristine changed actor, not active probe. Default clean Wave8 timed actor SHA 35899bb363462622fca8607acc449306bedd4a14bbddcf7d35483cbf29310c49. `--baseline-file` accepts pristine backup only with dry-run. Default bin is DEV/bin_ixray_wave8; if rebuilt, specify verified `--xrscript-sha`. Current readonly-suite actor probe must be restored before prepare.

```
python $script --game-root $dev --tag archive02 --dry-run
python $script --game-root $dev --tag archive02 --prepare --seed-settings
```

This creates ONLY new `_appdata_ixray_archive_archive02`, `_op22_archive_scripts_archive02_source` and `_op22_archive_scripts_archive02_archive` cloned script trees (all unrelated files exact), `fsgame_archive_archive02_source.ltx`, `fsgame_archive_archive02_archive.ltx`, manifest in new appdata. Optional seed copies settings only, no saves. No `--restore` needed: no live binder touched. No automated cleanup/deletion.

Start actual Wave8 engine from DEV cwd with explicit relative config filename:

```
-fsltx fsgame_archive_archive02_source.ltx -silent_error_mode -start server(all/single/alife/new) client(localhost)
```

Once actor has 100 completed updates and ordinary save gates allow, source clone creates one benign bread marker (tag, variant a), requests unique normal `op22_archprobe_archive02_a.scop`, changes marker variant b and requests `op22_archprobe_archive02_b.scop`. No archive native call yet. Log `_appdata_ixray_archive_archive02/op22_archive_archive02_source.probe` has marker ID, each source request once, index count=0 and PASS source fixtures. Stop engine. Run:

```
python $script --game-root $dev --tag archive02 --check-source
```

This reads **only named fixture A/B** current native v6 headers, confirms distinct bytes and exact source marker order, records SHA+size, writes new isolated `op22_archive_source_proof.json`. Then actual reload B using alternate script clone / same isolated appdata:

```
-fsltx fsgame_archive_archive02_archive.ltx -silent_error_mode -start server(op22_archprobe_archive02_b/single/alife/load) client(localhost)
```

Archive phase requires preproof file, actual loaded marker ID/tag/variant b and both sources valid, zero preexisting fixture archive index entries. Native call publishes a unique Unicode fixture name, not any original user name: exact expected basenames `op22_archprobe_archive02_архив.scop` A and `op22_archprobe_archive02_архив (2).scop` B; repeat B idempotently returns same name; non-ex index counts 0→1→2→2, checks source A/B present each time. Log `op22_archive_archive02.probe` has actual B marker, native A/B markers and PASS native archive (no additional save commands in archive phase). If CPU slow/actor suspended, absence of marker is inconclusive; do not bypass save gates. Stop engine. Verify:

```
python $script --game-root $dev --tag archive02 --verify
```

Requires source log and exact A/B SHA unchanged from pre-archive proof, distinct A/B, exact paired archives byte counts/hashes/header v6 and no extra fixture files or temp leftovers; exact actual B reload marker and no duplicate native A/B actions. All files remain in disposable appdata. Never reads/copies/removes original `_autosave.scop`, normal user saves, or old OP `.sav`.

## Staging checks

`autosave_archive_isolated_wave8_v2.py` and `test_archive_fixture_v2_mock.py`: dry-run verified exact Wave8 library/native registration, actor SHA, both clone Lua syntax via current Wave8 DLL, exact two fsgame alias rewrites with unused archive02 and pristine backup. Full Lua mocked source and actual-B reload/Unicode/collision/idempotent/index logic passed, plus exact relative alias success, fs_root-anchored absolute success, wrong-root same-suffix fails closed without throw/actions. Synthetic mock I/O in memory only, no native archive game test yet. Native actual run by parent is necessary for PASS.