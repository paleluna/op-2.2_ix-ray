# OP-2.2 save UI and Save Info Interface (SII) candidate

## Evidence from original engine
- `xrGame.dll FUN_180663970` (`CSavedGameWrapper` constructor): bool at +0x10 set to false, then compressed-save top-level chunk `0xC` is found and version byte skipped before second byte is read into the bool.
- `FUN_180664100`: Lua `dev_mode` points to `FUN_1800f9f90`, which returns address +0x10.
- `FUN_1805d7fa0`: original SII writer version=3, u8 developer flag, engine-version stringZ, save-time stringZ. `FUN_1805d7ca0` reads versions 1 (flag), 2 (version string), 3 (date string); `FUN_1806615a0` logs developer provenance on load.
- `FUN_180661c30`: sticky flag from previous loaded world OR Core flag bytes 0 and 1 OR parent(cwd)/gamedata exists. Original xrCore.dll getters `18000cce0`/`18000cd00` prove byte 0 = unpackedGamedataPresent, byte 1 = runInDeveloperMode; core init `180022be0` detects `-developer`.
- IX current ALIFE_VERSION=6, IX save extension `.scop`, Original OP outer version 0x10 and `.sav`. No original saves are converted/renamed. Native uses SII v1 only (explicitly accepted by original reader), no fake OP version or timestamp. Chunk 0xC is unused by IX top-level registry (0,1,2,5,9,A,B are defined). Legacy no metadata => Lua nil, not false. True sticky on reload; reset fresh worlds.
- Actual old test save `op22_checkpoint31.scop`: SHA256 `414016d8eb26b50fa33f4feda1bbaea511de740a85cdf25a571593e387b536de`, header 6, 8,243,209 bytes after safe LZO decoding, top-level chunks 0,A,5,1,2,9, no 0xC. `op22_gboxdirty01` also lacks 0xC. No real files changed.
- Native wrapper previously leaked decompressed buffer on several early returns (missing spawn subchunk/file/graph). Scope-exit candidate frees it without changing valid metadata semantics. Guard minimum file header includes all 12 bytes and compressed data.
- **Remaining version/corruption risk**: existing `valid_saved_game` accepts any outer version >=6 and does not validate compressed payload; original renamed to `.scop` version16 could still pass that header test but has incompatible layout. The UI now excludes `.sav`, but do not rename/mix original saves. A strict `== ALIFE_VERSION` policy and safe decompression are separate compatibility decisions; the patch intentionally preserves IX's preexisting version rule. `rtc_decompress` internally uses nonsafe LZO and VERIFY; attacker/malformed-save handling not proven by this work. Do not select arbitrary damaged or external saves during this test.

## Staging deliverables
- Native patch + SHA manifest, `git apply --check` passes, not built/applied.
- Dialog patch/candidate copies and UI SHA manifest. Lua execution with mock FS verifies list/name extraction, delete target (mock only), overwrite confirmation, nil/false/true labels, invalid-header path. XML adds localized labels. No writes in real DEV.
- `optional-autosave-extension.patch` is separate and **do not apply yet**: old helper's fs:file_copy returns void, may silently fail, then unconditionally deletes source. Need safe copy validation or deliberately leave old file before enabling `.scop` path.
- `verify_save_info.py`: read only; safe LZO; no writes to save. Requires existing lzo2.dll.
- `save_ui_metadata_runtime_probe.py`: create/reload temporary actor probe; SHA256 apply/restore + protected old/new input save hashes. Do not run simultaneously with any other binder patch. No game launched by test helper.

## Suggested controlled tests after build and application
1. `python verify_save_info.py --game-root "$dev" --save op22_checkpoint31 --expect unknown --lzo-dll <build>/bin/RelWithDebInfo/lzo2.dll`; this already passed on old file.
2. Apply runtime create probe (`--old-save op22_checkpoint31 --save op22_saveui_dev01 --tag saveui01 --mode create --apply`), start disposable new world using existing `run_dev_newgame_test.ps1`, wait for `old actual .scop without metadata: wrapper nil and UI unknown verified` and `new DEV actual save metadata true and UI warning verified`. Restore same mode; verify old SHA remains intact. Inspect dev01 with `verify_save_info.py --expect true` (actual chunk `[01,01]`).
3. Apply reload mode with same tag and new `--resave op22_saveui_dev02`; use existing runner `-LoadSave op22_saveui_dev01`. Marker bread with tagged custom INI proves actual loaded world. Wait for `true persists after real reload and resave (DEV environment remains positive)`; restore and inspect dev02 true. This proves reload/resave in DEV; isolated sticky behavior independent of current loose gamedata is model-tested only. Do not move/remove gamedata to simulate production.
4. **Real menu smoke**: launch the staged engine in DEV with no `-start` argument (`-silent_error_mode` alone). Confirm normal main menu, choose Load, inspect only uniquely named old/test saves and their metadata. Old displays unknown, fresh DEV displays red developer warning. UI list includes `.scop`, not `.sav`; do not press Delete or choose last-save while unrelated saves exist. Select staged fresh test save, verify actual load log; from test world open Save, enter existing test save name, verify overwrite confirmation and cancel it (never actually overwrite). This exercises real UI control binding plus native metadata; direct `file_data()` runtime probe exercises logic but not visual/interactive control binding.
5. Keep old .scop inputs unchanged, all generated saves unique. Record engine DLL SHA, staged patch SHA, selected save SHA, relevant logs/probe markers. Existing launcher `run_dev_newgame_test.ps1` refuses simultaneous process and supports new or explicit named load, not main menu; main-menu check is separate controlled launch for root only.

## Validation distinctions
- Native C++ candidate is not compiled in this agent. Structural draft and 18 modeled SII cases only.
- Lua candidate *actually* ran through original Lua VM on fake filesystem/UI, not actual game.
- Actor runtime probe both Lua generated variants compile-only checked on previous unmodified binder baseline. It has not been applied/run here.
- Safe old .scop chunk parsing is actual binary read, independent of Lua test.

Compatibility with older stable IX-Ray binaries: the UI checks `type(sg.dev_mode)=="function"` before calling. Absent method displays unknown, never false; real method errors are not hidden by pcall. Luabind class_rep::gettable returns nil on unknown member. Mock tests cover missing method and propagation of genuine native error.
