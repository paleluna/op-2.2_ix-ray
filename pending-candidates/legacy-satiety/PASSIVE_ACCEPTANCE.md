# Wave15 actual satiety passive acceptance fixture (not launched)

Root-approved separate read-only passive-only acceptance. Exact Wave15 future verified native build, cumulative chain 97 groups/167 source files SHA0611b6fa4ba9a41207b15ed971877b91a0fc547b359b07bb2a7907b39f639ff7, exact slot14 source postimages plus ActorCondition f6e0; root supplies exact `docs/WAVE15_BUILD_STAGE.json` and `docs/WAVE15_BUILD_VERIFIED.json` hashes and build patch name when ready. Schema81d2, system c51d59...; clone-only exact sequential replay if live still ed00 and/or system520aa, else exact final live accepted. No permanent changes. Dry plan actual Wave14 DLL syntax and exact clone replay PASS, no engine runtime or source build.

## Why a short positive satiety observation discriminates

Earlier actual report99 old Wave14 native samples (not exact game-clock A/B): at wall36713 actor HP .40213275, satiety .89237022; wall39311 HP .40328959, satiety .89223975. Actual HP gain .00115684 and satiety decrease .00013047 imply native condition effective ~13.047 game-seconds at exact original configured satiety_v=.000010. Old fractional estimate .00116419 versus intended original positive .0013047. This supports discriminability; do not treat it as exact new runtime proof because that earlier UI test had other operations and did not log native game-time delta.

New probe read-only native `a:cast_Actor():conditions()` actual exported getters `V_Satiety`, `V_SatietyHealth`, `V_SatietyPower`, `SatietyCritical`, `m_fStandPower` read property, `GetMaxPower/GetPower/GetSatiety`. Native `BoosterForEach` and `WoundForEach` confirm no effective booster/wounds; compare raw config exact actor.ltx SHA f4aabc and native getter values .000010/.0001/.000055/critical0 and stand -.01. Actor condition time `EntityCondition.cpp:290–307 Level().GetGameTime()`, Lua game time supplied by `xr_time.cpp:14–26` ALife time manager; compare native game time elapsed with independent observed satiety depletion / configured rate to guard clock divergence or frame boundaries. `engine_external.ltx` exact SHA19b9f1, modern thirst/sleepiness/med intoxication disabled. `m_fV_HealthRestore` defaults0 when config line absent (`EntityCondition.cpp:844–845`), original `[actor_condition]` restore line only commented. Ensure no outfit, belt, active boosts, wounds, rad, damage, movement, or other inventory influences: exact original report93 inventory torch/PDA/PM only. Native original `ConditionStand` subtracts stand power; configured stand -.01 means +.01/game-s dwarfs satiety .000055, and previous actual power=1 is fully saturated. Log power and native cap, but do not claim flat rate from saturated state. If naturally unsaturated, report observed net delta and model estimates with stand/time uncertainty; still classify base-power inconclusive without actual discrimination. No manufactured starvation, bleeding/harmfalse cases unobserved, no health/power/satiety setters or artificial input.

Measure 20–25 native game seconds (~4–5 real seconds at factor5), positive satiety .10–.95, actual no health cap. Native configured health .0001 * elapsed is original positive estimate; old fractional .0001 * mean start/end satiety * elapsed. Require clock agreement with independent satiety-derived dt within max(.25s,2.5% elapsed), original-vs-fraction separation>=.00010 HP, observed new within min(.00003,.2*separation), observed old error>=.65*separation. External checker independently derives estimates and HP delta from actual samples, native log source marker condition-disable1->0 god0, rejects contaminated native hit or unsafe sample. If insufficient distinction, PARTIAL. Positive natural satiety health scope only; never promote model or unobserved zero/bleeding/power to runtime PASS.

## Explicit passive risk policy

Default `strict30` refuses any enemy <30m. Root explicitly approved `passive-home-rat25` **only** for short stationary read-only background observation (no healing, no item or active radiation, no input). Tolerates only exact original report93 documented same live identity 38943 `rat_strong38943` or 38945 `rat_weak38945` at >=25m, active `mob_home`, no vision, no best_enemy targeting actor, native actor `enemy_see_actor=false`; otherwise stops. This is the previously proven report93 stationary safe profile (more restricted exact IDs), not a change to active ordinary-radiation or movement hazard policies. Root-approved only for this probe. Native HP>.30, no hit/health decline beyond numerical epsilon, no movement/input/modal/god, no actual rad/bleeding/wounds/boosters, exact inventory, normal HUD and original postquest seed. Stop on any failure. No native key dispatch, item creation, story mutation, actor setter, or save.

## Root run after verified Wave15 build (one runtime slot)

```powershell
$R='C:\2. Git\op-2.2_ix-ray'
$D='D:\2. Games\2. InstalledGames\ОП-2.2. dev'
$F="$R\pending-candidates\legacy-satiety\satiety_passive_fixture.py"
python -B $F --repo $R --game-root $D --tag sat01 --profile passive-home-rat25 --plan
# Fill from independently verified root build/stage manifests, not a guessed build hash.
$Stage='<root verified WAVE15_BUILD_STAGE.json sha256>'
$Verified='<root verified WAVE15_BUILD_VERIFIED.json sha256>'
$Patch='<root verified build.patch exact string>'
python -B $F --repo $R --game-root $D --tag sat01 --profile passive-home-rat25 --stage-sha $Stage --verified-sha $Verified --build-patch $Patch --prepare
& "$R\tools\run_dev_newgame_test.ps1" -GameRoot $D -Bin bin_ixray_wave15 -Tag wave15-satiety-sat01 -LoadSave op22_satiety_sat01_seed -FsLtx fsgame_satiety_sat01.ltx -AppDataName _appdata_ixray_satiety_sat01 -TimeoutSeconds 480 -StopOnFatal -Execute
python -B $F --repo $R --game-root $D --tag sat01 --profile passive-home-rat25 --stage-sha $Stage --verified-sha $Verified --build-patch $Patch --check
```

Fresh unique alias, never overwrite. Verify and hold live schema/config tree from prepare through checker, no other test/process. Monitor `_appdata_ixray_satiety_sat01/op22_satiety_sat01.probe` for terminal `SATIETY_PASSIVE_HEALTH_SCOPED_PASS` or `SATIETY_PASSIVE_PARTIAL`. Then close exact controlled PID normally and require exit0, no new save. External checker records actual health rate, sample times, power/inactive cases and immutable live/saved seed. No game launched or alias prepared in this dry plan.
