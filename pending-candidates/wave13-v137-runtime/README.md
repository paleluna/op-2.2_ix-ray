# Wave13 actual v136 → v137, signed ruck effects, ordinary condition native save/reload

Status: isolated candidate, read-only `--plan` passed. No actual Wave13 native runtime claimed until both controlled launches and independent `--seal`/`--check` pass. The original game and live DEV scripts/configs/save files are never mutated by the fixture. The input is an immutable **fresh IX v136** test save, not an OP `.sav` import.

## Commands (integration owner only)

PowerShell, after successful full Wave13 native build/stage manifests `docs/WAVE13_BUILD_VERIFIED.json` and `docs/WAVE13_BUILD_STAGE.json`, v137 SPAWN_VERSION source, no competing game:

```powershell
$R='C:\2. Git\op-2.2_ix-ray'
$D='D:\2. Games\2. InstalledGames\ОП-2.2. dev'
$F="$R\pending-candidates\wave13-v137-runtime\v137_runtime_fixture.py"
$T='a01' # unique short tag, fresh aliases mandatory
python $F --repo $R --game-root $D --tag $T --prepare
& "$R\tools\run_dev_newgame_test.ps1" -GameRoot $D -Bin bin_ixray_wave13 -Tag "wave13-v137-$T-create" -LoadSave "op22_v137_${T}_input" -FsLtx "fsgame_v137_${T}.ltx" -AppDataName "_appdata_ixray_v137_$T" -TimeoutSeconds 600 -StopOnFatal -Execute
```

Monitor `_appdata_ixray_v137_<tag>/op22_v137_<tag>_create.probe` read-only. Stop cleanly only after terminal `V137_CREATE_PASS` and output published. No primary game launched by installer. If root uses an alternative unique runner tag, supply it via `--create-run`. Unlike forcibly terminating a process, ordinary menu/OS close and runner exit code 0 are mandatory before sealing. The original runner copies the corresponding runtime JSON/log to `.local/reports/runtime`. If timeout occurred before proof, report inconclusive and keep current aliases/logs; fresh tag for another complete attempt, never overwrite a seed/output.

```powershell
python $F --repo $R --game-root $D --tag $T --seal
& "$R\tools\run_dev_newgame_test.ps1" -GameRoot $D -Bin bin_ixray_wave13 -Tag "wave13-v137-$T-reload" -LoadSave "op22_v137_${T}_output" -FsLtx "fsgame_v137_${T}.ltx" -AppDataName "_appdata_ixray_v137_$T" -TimeoutSeconds 600 -StopOnFatal -Execute
```

Monitor `_appdata_ixray_v137_<tag>/op22_v137_<tag>_reload.probe`. Close cleanly after `V137_RELOAD_PASS`. Then:

```powershell
python $F --repo $R --game-root $D --tag $T --check
```

`--seal` creates the explicit reload-phase marker only after validating output hash, complete raw v137 canonical registry packet boundaries, independently parsed new item STATE fields, old v136 controls, runtime proof/log, and exact clone/live/native hashes. `--check` re-verifies sealed data unchanged and actual normal HUD native reload for exact same IDs. External evidence `_appdata_ixray_v137_<tag>/op22_v137_evidence.json`.

## Exact proof

- Input `DEV/_appdata_ixray_exo_exos04/savedgames/op22_exo_exos04.scop` size 2,141,025, SHA-256 `b6843c80f6e7a7ecfb85e5d7b88b87631156fc9b215ae95391beb707713eeaa0`. It was created by Wave11 fresh IX script-only test and reloaded by Wave12, report83. Old bread ID1287 mass override true `.675`, old Exo ID1473 mass override true `16.375`, virtual `akkumulytor` raw charge q8=105 STATE+UPDATE, physical control ID1369 mass override false and condition 1.0. No correction of existing control. These are read-only and remained exact in dry-run source packet parsing.
- Native v137 STATE read directly via Lua packet primitive sequence from ALife/visual prefix and ordinary inventory fields (condition f32, upgrades, mass flag+f32, signed radiation f32, then Exo subclass Z+q8); `m_netpk.get(o,1)` typed and actual client radiation getter compared, EOF exact. Exo raw UPDATE final q8 also verified. Config defaults on old v136 item load and new `af_medusa` (+.0003), `af_protomedusa` (-.001), battery zero. `af_protomedusa` chosen instead of cheat `af_art_fenrira`. Runtime rejects any cheat/quest section.
- Disposable real actor-owned objects must be in native ordinary ruck and absent belt. Positive/negative radiation effect tested through actual actor getter without actor setters: zero both first (stable background slope abs<.005/s), +.035 positive then zero positive/-.025 negative, each measured at >=2.1 seconds native continual time, required actual sign and difference from background. Exact client/CSE typed/raw setter comparison each transition; rejects unsafe initial exposure or no actual effect. Actor health >.5 and radiation <.24 at sample boundaries. If environmental instability or native condition delay causes threshold failure, result is inconclusive/fail, do not manufacture pass. Final persisted +.0125/-0.0075 values are test-only, distinct from effect test. No gameplay/world/quest flag bypass, no existing item edits, no direct radiation or health setters.
- Ordinary new physical `akkumulytor` `set_condition(.61)` followed immediately by actual raw CSE STATE f32 and typed codec/client check **in the same binder callback**, then native console `save`. Independent raw envelope parser verifies `.61`, signed radiation, unchanged false mass flags, expected actor owner; reload actual client/server typed/raw checks. Base ordinary inventory UPDATE may lack condition field; STATE f32 is authoritative. Exo UPDATE q8 validated separately. New IDs may legitimately reuse IDs previously released during load; external checker records history and rejects confusion with original actor-owned same-section identity.
- **Durable restriction lifecycle is mandatory for this Wave13 fixture.** Input four dogs have exactly IN778 and three rats exactly IN6090; known transient target 778 `amk_zone_smallrain_average0778` must emit exactly one native release cleanup line with `owners=4 out=0 in=4`, no `missing_dynamic_id=778`, surviving original dogs' raw vectors no 778; unrelated real target 6090 identity survives and surviving rat vectors still include 6090. Require at least one original surviving dog and rat to verify stored vectors. If natural world evolution eliminates all controls or unrelated target, treat this specific proof as inconclusive, never infer cleanup from disappearance. Record full before/after and identities, not global ALife guarantee.
- Requires exact frozen89 build status `wave13-frozen89-native-patch-groups-v137-grid-condition-release`, matching stage directory/target/existing-bin guard, 7 CodeView/PDB pairs bound to stage manifest and all 7 native module plus Lua/LZO actual hashes, native v137 source version and expected clone m_netpk SHA `ed00c47735ec6d62f46c8b513766305cfd4183c0f229bab5114585c53107aab8`. If live schema is still a476, exact recorded patch replay occurs in clone only. Live and clone script/config tree hashes guarded. Actor binder exact known source 35899bb... and one `update250` anchor, config clone only `pause_on_load=off`, fresh profile and save copies. Runtime normal postquest/HUD gate uses original flags and rejects intro/retry/tutorial/modal/pause/dead state; no original gameplay bypass.

## Read-only plan already verified

```powershell
python $F --repo $R --game-root $D --tag v137a01 --plan --lua-dll "$D\bin_ixray_wave12\lua51.dll"
```

Passed native Lua 5.1 syntax compilation of binder and probe, actual v136 sealed canonical input raw packet decode with expected item IDs and restrictors, exact a476→ed00 patch replay. This does **not** substitute for actual Wave13 runtime. Plan-only permits old DLL solely for compilation/parser; `--prepare` rejects it and requires verified v137 Stage path. No game was launched by test preparation.


Revalidated current weather-corrected live tree before Wave13 compile completed (PLAN_CURRENT_WEATHER_VERIFIED.txt): sealed input hash/raw ids unchanged, binder exact, current live schema a476 still replays to ed00, cloned payload syntax PASS. Actual --prepare waits for verified final native stage and root game slot; clone hashes record current live tree, not the older weather preimage.

