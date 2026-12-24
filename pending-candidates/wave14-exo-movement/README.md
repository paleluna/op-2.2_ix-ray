# Wave14 actual current-v137 physical Exo movement proof (isolated two-stage fixture)

**Status:** exact read-only `--plan` PASS on verified Wave14 native binaries and live paired configs, actual native Lua DLL syntax for both scripts. Synthetic checker controls passed. No runtime, no fixture aliases created, no live source/game/config edits. Wait for root-exclusive runtime slot. Do not equate this preparation with gameplay proof.

## Why two stages

The actual immutable physical report84 save (SHA165107c9…, `_appdata_ixray_exo_exop01legacy/savedgames/op22_exo_exop01.scop`, 2,181,000 bytes) contains exactly 33,254 native v136 registry objects. Actual original actor STATE/UPDATE health .058154825, charged physically equipped Exo1189 actor parent0, native mass18/override1, condition .99999958, installed `akkumulytor` raw STATE/UPDATE q8=204, no loose battery; previous real original UI charge/jump/reload/ejection verified report84. Ejection did not alter sealed charged source. Actual original medkit39451 still owned, with torch1/PDA2/PM39450 and separate prior disposable bread1227. No injected new item here; prior Exo and bread were controlled test disposables, so this is not campaign/story progression. The separate current v137 CSE output (report82/85 lane) contains script-only charge, radiation controls, and unsafe actor health; report93 native healed v137 story seed has no equipment. Do not force health or use the campaign state as an Exo spawn container.

Stage A loads exact physical v136 source into Wave14, verifies actual native v137 in-memory STATE/UPDATE and equipped exact ID, lets original condition system run (Wave14 explicit native local spawn log `AF_DISABLE_CONDITION_TEST 1->0 god=0`), uses original unique owned medkit39451 only if actual HP<.27 via actual bound `[`, waits actual exact item absence in server and inventory + HP increase >=.20, actual ordinary HUD and hunger/condition readiness. If naturally HP>=.27, preserve medkit. Native ordinary permitted `F5` quicksave once, no direct save calls and no movement. Root closes normal owned process after `CHECKPOINT_DONE PASS/PARTIAL`; external seal verifies actual named runner load, native condition spawn log, exact native key action/order, actual save path/time from real engine save log, canonical current v137 full raw registry with HP in STATE/UPDATE, exact 1189 charged mass/condition q8, and original inventory unchanged except (if used) unique medkit39451 absent registry. This new save, not the old v136, becomes input for Stage B. Source preserved byte-identical. If healing, safety or original save permission fails, preserve partial and do not proceed. No health/power/satiety/story/info setters.

Stage B separate unique alias loads that exact native current-v137 checkpoint by SHA, not original OP save. Real native movement and ordinary UI observations only, no save command. Both phases verify live system.ltx SHA520aa45f… requiring native HUD/psy opt-ins and paired m_netpk ed00c477…, exact Wave14 94-patch stage/verified PE/PDB reports (stage SHA326945eb…, verified df7ed210…, xrGame5e774e94…), native CodeView GUID/age and actual files, original binder tail SHA35899bb… and original physical runtime user.ltx SHA39f0a380… (g_god and g_no_clip off, original native `[`, F5, movement bindings). Isolated config clone only `pause_on_load=off` exact original option; no video bypass flags. Both phases actual native spawn marker required, does not claim food psy restoration in this movement test.

## Root-exclusive actual workflow (PowerShell)

```powershell
$R='C:\2. Git\op-2.2_ix-ray'
$D=(Get-ChildItem -LiteralPath 'D:\2. Games\2. InstalledGames' -Directory|? Name -like '*2.2. dev').FullName
$F="$R\pending-candidates\wave14-exo-movement\wave14_movement_fixture.py"
$T='mv1401'    # fresh short ASCII tag, never re-use existing alias
python -B $F --game-root "$D" --tag $T --phase checkpoint --plan
# Only after exclusive slot, no other xrEngine:
python -B $F --game-root "$D" --tag $T --phase checkpoint --prepare
& "$R\tools\run_dev_newgame_test.ps1" -GameRoot $D -Bin bin_ixray_wave14 -Tag "wave14-exomove-$T-seed" -LoadSave "op22_exo_mv14_${T}_seed_input" -FsLtx "fsgame_exo_mv14_${T}_seed.ltx" -AppDataName "_appdata_ixray_exo_mv14_${T}_seed" -TimeoutSeconds 360 -StopOnFatal -Execute
```

Monitor `_appdata_ixray_exo_mv14_<tag>_seed/op22_exo_move_<tag>_seed.probe`, close precise verified owned PID gracefully on terminal. `CHECKPOINT_DONE PASS` only means F5 dispatched and observation reached; require exit0 and actual native save log + raw save via seal. If partial/error do NOT claim output and stop.

```powershell
python -B $F --game-root "$D" --tag $T --phase checkpoint --seal --run-tag "wave14-exomove-$T-seed"
python -B $F --game-root "$D" --tag $T --phase movement --plan
python -B $F --game-root "$D" --tag $T --phase movement --prepare
& "$R\tools\run_dev_newgame_test.ps1" -GameRoot $D -Bin bin_ixray_wave14 -Tag "wave14-exomove-$T-run" -LoadSave "op22_exo_mv14_${T}_run_input" -FsLtx "fsgame_exo_mv14_${T}_run.ltx" -AppDataName "_appdata_ixray_exo_mv14_${T}_run" -TimeoutSeconds 360 -StopOnFatal -Execute
```

Monitor `_appdata_ixray_exo_mv14_<tag>_run/op22_exo_move_<tag>_run.probe`; close exact owned PID after `MOVEMENT_TEST_DONE PASS/PARTIAL` or bounded timeout (partial if no marker). Then:

```powershell
python -B $F --game-root "$D" --tag $T --phase movement --check --run-tag "wave14-exomove-$T-run"
```

Only root runner/slot may launch; builder never launches engine or build. No source save overwritten. Output files `movement_checkpoint_seal.json` and `movement_evidence.json` only in unique isolated appdata. A failure at any exact guard preserves logs and stops; no guessed state, no duplicate medkit, no forced story. Do not run simultaneously with campaign route/grid/CSE agents. If root elects Wave15 binary later, intentionally rebase exact build identity; this product pins Wave14 and refuses foreign stage, not claiming later compatibility.

## Movement phases and original proof limits

- Actual HP>=.27 and power>.30 prevents original limping end .25 (`actor.ltx:212–215`); actual satiety>.34 leaves margin above original `hunger.script` jump/sprint lock at <=.3 before test-only masks. Medkit expense and power recovery ordinary. Read real native health/power/satiety/radiation/psy; no direct actor setters or food injection. Native no enemy vision, anomaly clear, damage not falling, no physical user key/mouse and no nearby hostile within 30m for movement; stop partial if unsafe. Spatial controls limited <=3.2m total/1.7m phase, bounded 14 pulses/1.3s phase plus settling. No NPC targeting/attack or camera/teleport, ordinary native keys only. Stationary checkpoint permits the already-reviewed original idle rat margin before medkit only (25–30m mob_home, no actor vision/target), after medkit bounded stationary observe without proximity-only false failure, still rejects actual hostile vision/target/damage.
- Original native real camera/input implementation `FUN180904800` moving charge .00000075/condition unless airborne mask0x700, `FUN1809049c0` sprint additional .00000128/condition, `FUN180904970` jump .00045/condition. Original exact config asserts every actual rate in `exo_military_outfit`; actual native charged walk and additive sprint floor recorded for real move/sprint bits. No exact frame-count/sprint control attribution. **Added charged positive native jump** single actual bound jump, actual `eReal mcJump/mcJumpSeq` and cost approximately .00045/condition required independently; no repeated jump to force evidence. Prior report84 real native .000450015 jump proved Wave12; this explicitly repeats on current condition-enabled Wave14. A missed scheduler real bit => honest inconclusive.
- Original natural `actor_cant_move` info lifecycle actual bound inventory open and close; current actual native legacy top must be shown/alive root0,0,1024,768 and `ActorMenu` absent, original info sets/clears. This is not a direct freeze proof during modal input (native UI captures keys); no selected-ID export or fake UI marker injected. Actual non-modal freeze requires original natural event separately. Original SP-specific native mask clear proof in `actor-info-move-gate/README.md`.
- Controlled original published `set_actor_movement_restriction(no_jump+no_sprint)` fixture-only setup after original hunger update. Real bound action, actual `cant_hunger_jump_sprint` HUD warning, actual denied bit, original `hunger.apply_hunger_step()` restored after every pulse/error. Not natural starvation, no story/health/satiety writes. No observed extra sprint drain on restricted walking. Explicitly label setup.
- Controlled installed depletion `update_charge(-remaining)` only on the exact already-equipped disposable Exo1189, section retained `akkumulytor`, raw native STATE+UPDATE zero and client reading zero. Real bound jump/sprint denied with original actual warnings `cant_exo_jump/sprint`; depleted ordinary walk still allowed, observe total power fall, not claim isolated fallback penalty attribution. Distinguish installed-but-zero from report84 physical ejection (absent battery). No new items or physical attach/eject action, no output save in Stage B. Every test input released, original hunger mask restored.

## Actual offline verification

`PLAN_VERIFIED.json` is actual read-only output, both rendered probes compiled with actual Wave14 LuaJIT via syntax-only loader, native PE/PDB CodeView and full staged file hashes verified, source complete raw exact registry and original medkit present; both future alias paths absent. Actual checkpoint and movement not yet run. `test_movement_checker.py` synthetic controls 2 valid checkpoint cases + 12 invalid, 1 valid charged jump + 10 invalid and historical 8 valid movement + 11 invalid; not native runtime. No root-owned user or game files mutated during static preparation.
