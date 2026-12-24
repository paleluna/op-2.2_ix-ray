# Wave15 actual physical slot14 runtime fixture (source-gated)

**Status:** ready for future root-exclusive run, not executed or compiled against new engine yet. Python syntax, eight strict dispatch/build gate models, exact future merged config and current native Lua schema replay, actual Wave14 LuaJIT schema syntax pass, actual undeployed-source refusal pass. Original plan remains offline only. Current frozen native97/167 chain has subsequently been verified, with an explicit old-live clone-only mode as described below. Old native source or mixed/foreign gamedata intentionally refuses `--verify-stage` and `--prepare`.

## Exact root prerequisites

- Root-confirmed newly built/staged Wave15 bin, exact SHA256 of build verification and stage manifests, explicit build patch label; seven native PE/PDB pairs verified with actual CodeView GUID/age and hashes. Old Wave14 rejected even if its own stage and build reports were supplied. No permissive fallback; actual `xrGame.dll` must differ from Wave14.
- Actual native97/167 chain report SHA `0611b6fa4ba9a41207b15ed971877b91a0fc547b359b07bb2a7907b39f639ff7`, all 167 final source SHA verified; eight selected native postimages: six shotgun mapping files, ActorCondition satiety and UI outfit-repair callback. Explicit `--paired-data-mode isolated-old` requires all eight live old preimages, isolated clone bytes applied by exact SHA-checked native patch replay (two system steps plus UI, labels, repair). `--paired-data-mode live-final` requires all eight live final postimages and performs no overlay. Never accepts mixed or unknown states. Three already-verified Lua-only fixes m_netpk/actor_menu/pda_addons require exact live final bytes in either mode and clone unchanged. Actual paired gamedata both inventory layouts, all four localization files, outfit repair bridge and merged system SHA `c51d59cabff190899be416dfaefcd06c337fc621f3ee22aa9a6b1577ae523848` and skeleton corrected native v137 `m_netpk` `81d29909fbecdc6cabee0b20006425def4c6f7bbe6e2e3dfb957a5d9aa016a3a`. Exact prior patch manifests are read and postimages checked; rejects predeployment or foreign subsequent changes.
- Current binder exact SHA `35899bb363462622fca8607acc449306bedd4a14bbddcf7d35483cbf29310c49` and genuine report93 immutable `healthy_firstquest.scop` SHA `5f0bb4dee73b1983a7db15bf998aa2f181200be44c989951dc44e064082f81e2` 2,150,016 bytes, raw native actor health .3964444995, original actor inventory IDs1 torch,2 PDA,39450 PM. Exact report93 1920x1200 native user profile, native `ui_core::ResolveXmlName` chooses `_16` for actual 1.6 aspect; 4:3 base separately static only; actual ultrawide threshold >1366/768+.01 chooses original `_21` if present (not yet restored). No claim all aspect/skins or full original visual layout.

## Root-exclusive actual workflow (PowerShell)

The builder never launches an engine. Confirm no game running and obtain root runtime slot. Fill explicit *actual new stage values*, not placeholders. Parent source build/paired data deployment is separate. Use fresh short ASCII tag.

```powershell
$R='C:\2. Git\op-2.2_ix-ray'
$D=(Get-ChildItem -LiteralPath 'D:\2. Games\2. InstalledGames' -Directory|? Name -like '*2.2. dev').FullName
$F="$R\pending-candidates\legacy-shotgun-slot14\slot14_wave15_runtime_fixture.py"
$T='sg1501'
$B='bin_ixray_wave15'
$G=@('--game-root',$D,'--tag',$T,'--bin',$B,'--stage-report','WAVE15_BUILD_STAGE.json','--verified-report','WAVE15_BUILD_VERIFIED.json','--stage-sha','ROOT-ACTUAL-STAGE-SHA','--verified-sha','ROOT-ACTUAL-VERIFIED-SHA','--build-patch','ROOT-ACTUAL-BUILD-PATCH','--paired-data-mode','isolated-old')
python -B $F @G --verify-stage
python -B $F @G --phase create --prepare
& "$R\tools\run_dev_newgame_test.ps1" -GameRoot $D -Bin $B -Tag "wave15-slot14-$T-create" -LoadSave "op22_slot14_${T}_create_input" -FsLtx "fsgame_slot14_${T}_create.ltx" -AppDataName "_appdata_ixray_slot14_${T}_create" -TimeoutSeconds 480 -StopOnFatal -Execute
```

Prepare copies live scripts/config trees to fresh tag-specific aliases only, exact original native pause_on_load off isolated, test binder hook/probe and exact old→final paired data overlays only in clone, exact copied original save SHA. In-memory actual new Lua parser validates the paired repair script plus three verified final scripts. Actual live root paths unchanged (whole live script/config tree hashes and exact paired old/final bytes); historical original seed exact unchanged. For later fully applied live pair select `live-final` explicitly; create/reload must retain the same mode and same untouched live data tree throughout. It outputs exact run command and manifest. Native readiness and safety gates are real, no forced story/health/position/inventory slot changes. Initial disposable game items full and short authored section creation explicitly test-only; never campaign proof. Actual UI opens with native bound inventory action, screenshot `open_render` corresponding to native root 1024x768. Review actual PNG (not guessed fixed pixels), obtain its exact lowercase SHA, use the actual virtual point for each visual step. `select_full` then `equip_full`; if auto equipped, ordinary `ruck_full` then select/equip. Likewise `select_short`, `equip_short`. Native active receiver legacy CUIInventoryWnd actual. Legacy selected-item getter absent; actual resulting exact IDs and all five original/disposable ownership checked. Do not select or substitute unrelated items. Abort safely if requested native operation or safety gate fails. Example one-shot command after actual review:

```powershell
python -B $F @G --phase create --ui-step --sequence 1 --verb select_full --x ACTUAL_VIRTUAL_X --y ACTUAL_VIRTUAL_Y --screenshot ACTUAL_REVIEWED_NATIVE_PNG_SHA
# After fresh native context screenshot, sequence 2 equip_full with reviewed actual menu point.
# Use capture if more observation needed; each sequence only once.
python -B $F @G --phase create --ui-step --sequence N --verb close
```

Input gate verifies exact latest preceding actual native capture sequence, complete PNG count, file signature, real screenshot hash, coordinates in virtual bounds. Every click and native context result independently logged. Key4 and key2 real ordinary bound action, no direct native handler, no combat. Actual key4 select/toggle then key2 exact sawed-off slot2. Original PM remains owned; no item loss. Any failed reviewed mutation is intentionally conservative and may prevent final seal (actual partial evidence retained; do not retry forever). The probe requests real F5 once only if original save guard permits. On terminal, close only verified owned PID gracefully. **Terminal PASS is not save proof.** Then external seal checks real native runner exit0 and actual named load, fatal/DLTX/class/callback absence, native condition spawn, actual bound dispatch ordering, exact screenshots and recorded gate hashes, output file/path/time from native log, canonical current-v137 raw CSE actor-owned registry and source integrity. `--review-open-sha` is exact SHA of actual visually reviewed `open_render` PNG, not merely an expected hash:

```powershell
python -B $F @G --phase create --seal --review-open-sha ACTUAL_CREATE_OPEN_RENDER_SHA
python -B $F @G --phase reload --prepare
& "$R\tools\run_dev_newgame_test.ps1" -GameRoot $D -Bin $B -Tag "wave15-slot14-$T-reload" -LoadSave "op22_slot14_${T}_reload_input" -FsLtx "fsgame_slot14_${T}_reload.ltx" -AppDataName "_appdata_ixray_slot14_${T}_reload" -TimeoutSeconds 480 -StopOnFatal -Execute
```

Reload clone uses exact sealed output SHA, no original old OP import, no spawn or save. Before closing actual legacy inventory, visually review native placement of both saved items on fresh actual screenshot. Only capture/close gates allowed; actual native keys repeated, then clean owned close. Physical slot persistence verified by actual client item_in_slot exact IDs on reload (raw CSE parent IDs alone insufficient). Then:

```powershell
python -B $F @G --phase reload --ui-step --sequence 1 --verb close
# Wait for exact terminal, close precise owned PID, then:
python -B $F @G --phase reload --check --review-open-sha ACTUAL_RELOAD_OPEN_RENDER_SHA
```

Actual evidence requires matching immutable original and created save hashes, actual native source/config/binary manifests, exact two distinct virtual sections/IDs and all 5 native actor ownership, visually reviewed PNGs and native input log. Native actual keys5–7, gamepad/PDA and alt-aspect/skins not claimed by this particular fixture; prior source/model parity covers mapping but further genuine tests required. No runtime until explicit root slot.

`WAVE15_ISOLATED_PAIR_PLAN_VERIFIED.json` records actual frozen source 97/167 match, eight live old preimages/exact clone finals, sequential merged system and repair bridge, verified live Lua final data, actual Wave15 LuaJIT repair syntax, current `live-final` rejection. This is separate from actual native runtime proof.
