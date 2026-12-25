# Sprint-only follow-up to actual report104 (fixture correction, not engine patch)

**Status:** exact source-gated offline plan PASS, actual LuaJIT compiled syntax, eleven positive/negative marker controls PASS. No game launched or live source/config altered for this correction. Use the existing exact genuine healthy charged current-v137 output `6d63bfbf98193b8227c500e8e4fea0433874245a6d0834a17053da052853c54c` 2,189,883 bytes, raw health .3687895536, original equipped Exo1189 raw charge204, mass18/override1, radiation0; medkit39451 absent and all remaining five actor-owned objects exact. No repeat Stage A healing or save creation.

## Why only sprint retry

Report104 SHA `6b56dab2d46be35f1e60a6c7bde9474ef7908acb65e91dc63be6469cb1513420` externally verified six actual PASS (charged walk/jump, ordinary-mask jump, depleted jump/walk and inventory info real set+clear). All three sprint test cases had pulses=0 because the fixture `bound('kSPRINT_TOGGLE')` requested a Lua enum name not exported by native `key_binding_registrator_script.cpp`. Native `xrEngine/xr_level_controller.h` exact SHA `8f90580f82214e1a3a83851086387b02a61850029e92af500c899ad6b058dcce`, `EGameActions` ordinal7 (zero-based), native `xr_level_controller.cpp:23` real action `sprint_toggle`, actual exact profile `bind sprint_toggle kX`. Native `ActorInput.cpp:168` real toggle `mstate_wishful ^= mcSprint`; Lua binding registration exact SHA `4b13360fa30562fa7603bb2a25948041c11ad2e9c7f57ef02d06dd961eb5497e` exposes `DIK_keys.DIK_X` as SDL_SCANCODE_X but no named `kSPRINT_TOGGLE`. Actual active original DEV Lua scan found no calls to that missing name. This is a fixture gate error, not demonstrated broken sprint gameplay; no native export addition. No arbitrary hardcoded keyboard scancode: fixture uses published `DIK_keys.DIK_X`, checks actual `dik_to_bind==7`, reverse `bind_to_dik(7,slot)==DIK_X`, native `level.is_block_action(7)==false`, physical key and any-bound-key states false. Source hashes and enum ordering are fixed/verified; actual generated probe logs binding proof and every completed genuine toggle/forward native input. Only three sprint phases run; no repeated inventory/walk/jump or F5 save. Original safety, public temporary ordinary mask and restoration, installed test-only battery depletion, native actual warning and movement/charge thresholds preserved.

## Root-exclusive actual workflow

No second engine and no actual launch without root slot. Use unique short ASCII tag. Exact previously verified Wave14 bin/data pair only if still deployed; otherwise explicitly set root-confirmed new Wave15 stage/build parameters and exact c51/81 schema pair. No automatic fallback. Historical sealed source is validated independently of later live config/schema or stage. Root-controlled native runner tag is fixed by `--wave` and `--tag`, no arbitrary unrelated log accepted.

```powershell
$R='C:\2. Git\op-2.2_ix-ray'
$D=(Get-ChildItem -LiteralPath 'D:\2. Games\2. InstalledGames' -Directory|? Name -like '*2.2. dev').FullName
$F="$R\pending-candidates\wave15-exo-sprint-retry\exo_sprint_retry_fixture.py"
$T='spr1501'
$G=@('--game-root',$D,'--tag',$T,'--wave','14','--bin','bin_ixray_wave14')
python -B $F @G --plan
# Only after exclusive slot:
python -B $F @G --prepare
& "$R\tools\run_dev_newgame_test.ps1" -GameRoot $D -Bin bin_ixray_wave14 -Tag "wave14-exo-sprint-$T" -LoadSave "op22_exo_sprint_${T}_input" -FsLtx "fsgame_exo_sprint_${T}.ltx" -AppDataName "_appdata_ixray_exo_sprint_${T}" -TimeoutSeconds 240 -StopOnFatal -Execute
```

If root selects Wave15, replace `--wave 14 --bin ...` with `--wave 15 --bin bin_ixray_wave15 --stage-report WAVE15_BUILD_STAGE.json --verified-report WAVE15_BUILD_VERIFIED.json --stage-sha ROOT-ACTUAL-STAGE-SHA --verified-sha ROOT-ACTUAL-VERIFIED-SHA --build-patch ROOT-ACTUAL-BUILD-PATCH`; runner tag becomes `wave15-exo-sprint-$T`, bin corresponding exact actual stage. The reused Wave15 root stage verifier requires exact new PE/PDB and actual paired native/data postimages, so no wrong binary/config/skeleton schema can pass.

Monitor `_appdata_ixray_exo_sprint_<tag>/op22_exo_move_<tag>.probe`; real `SPRINT_BINDING_PROVEN ... action_ordinal=7 ... actual_DIK_X=true` then `SPRINT_NATIVE_INPUT ...`; first completed pulse per phase must actually dispatch native toggle. Ordinary public mask and depletion are fixture-only, not story or natural hunger. Charged sprint requires real movement+sprint bits and observed additive charge floor. Restricted ordinary/depleted sprint require real movement with denied sprint and actual original warning. Safety abort/late scheduler/missing actual bits are truthful partial. Terminal `SPRINT_RETRY_DONE PASS/PARTIAL` then gracefully close only verified owned PID. Exact source and output copy read-only. No save command, no episode replay or forced state. External proof:

```powershell
python -B $F @G --check
```

Checker verifies real named isolated native load, exact actual runner clean exit0, no fatal/class/callback/DLTX, native condition spawn, actual bound sprint ordinal/DIK identity and per-phase input ordering, actual real movement/charge/warning gates, mask restoration and depletion markers, no additional saves, exact original and copied SHA. Eleven strict model tests include valid PASS/partial and reject missing binding/input/first toggle, wrong ordinal/Dik, restricted real sprint, missing mask restore/depletion or unrelated test input. Actual runtime still pending; one bounded retry only if root grants after other work.
