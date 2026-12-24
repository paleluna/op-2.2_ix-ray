# Wave12 ordinary-input Doctor route controller — explicit isolated opt-in

This is the optional `--drive-doctor-route` extension of the passive `README.md` observer. It starts only after actual same-session second sync, exact fresh native IX save SHA e0eb.., Wave12 stage SHA cdd83b5f.., live m_netpk a476.., actual isolated pause option off, exact native route nodes, original seed quest/items/task, normal HUD and seed screenshot requested. It waits at least 350ms / 4 actual frames after that screenshot request before first control. No production script edits. No new game, video, teleport, setter of positions/camera, item/quest/action shortcuts, combat automation, forced online, health/AI changes, or saves. This is only Doctor lane, **not** potion/Cave/Miner input. Potion remains unconsumed for later real inventory UI test.

## Controller behavior

- Exact 1307 directed SoC graph nodes guide 919.251m original route to Doctor. Each runtime node coordinate matched against native `level.vertex_position`. The controller finds nearest path index within bounded monotonic continuity (no large jumps, at most 12 index advance between settled pulses, max route distance error 8m). Each lookahead <=5.2m is validated by current actual accessible AI vertex and `level.vertex_in_direction`, farthest native ray reaches within .8m of exact path candidate. This is only guide, not guarantee of actor collision, dynamic obstacles, or safe route. No movement setter.
- Existing action bindings: `kLEFT/kRIGHT/kUP/kDOWN`, `kFWD`, `kBACK` only for close final approach. Each `level.press_action`, normal `level.hold_action` on subsequent active frames and paired `level.release_action`. Bounded 15–480ms pulses (near turns 15ms adaptive, route forward <480ms), actual camera readback/yaw/pitch and displacement, side feedback if direction inverted, finite turn oscillation guard. Native ray/actual object checks ahead and while held. Release immediately on stop, no second Use. Native current actor movement and all original mechanics active.
- Stop honestly on unexpected UI/tutorial/pause/precache/level/quest condition, user physical movement/mouse/action state, hostile within 30m using actual online creature/relation checks, registered anomaly edge clearance <3m or online anomaly center <6m, unknown condition/risk/state, actual health/radiation/psy decline (instant and cumulative), near obstruction/actual object, no accessible native ray, route divergence, 3 stalled walking pulses, repeated wrong turns or >=8 small reversal oscillations, no progress 22s, bounded overall 520 game seconds / 540 wall seconds / 2200 pulses /1250m. If stamina low, rest naturally <=15s; no stamina/health cheats. Low original story health permitted only >.03 and stable (original starting weakness not itself a reason to synthesize health). Risk checks remain conservative; a partial result is useful evidence of exact blocked location, no auto combat or reroute around danger without a reviewed new route.
- Once actual live `doktor1` is within original goal envelope, switch final ordinary aim/approach, maximum 45s/15m. One real native `kUSE` press+release only after stable exact Doctor identity, actor center<=1.35m, ray hits actual Doctor <1.6m, native localized talk prompt, bound physical input still clear. Confirm actual actor partner and native rendered dialog/question/answer widgets. No call to dialog model or action. If current flag somehow advances by unmarked/native external event, mark attribution accordingly, do not claim reviewed response.
- At each actual Doctor choice generate native `DOCTOR_UI_CAPTURE` independently. `manage_doctor_route.py --capture --step N` matches exact native async screenshot sequence (`AsyncScreenshotService.cpp:38,156`), bounded timestamp, actual correct partner/step and current session. View actual 1920x1200 screenshot. Only then choose actual visible numbered row with `--select --key N --reviewed-sha <actual image sha256>`; cannot replay an consumed/stale step. Lua sends one ordinary numeric native press/release, no guessed XML phrase, then next screenshot. Controller stops on close without original flag, timeout, malformed/replayed commands, or if actual final flag lacks real reward. Success requires passive exact `DOCTOR_QUEST_REWARD` state and native screenshot request, item `snotvornoe_tele` actually held, with original source actions. Inspect actual screenshot before final claim.

## Exclusive controlled runtime only (root approval)

```powershell
$r = 'C:\2. Git\op-2.2_ix-ray'
$dev = (Get-ChildItem -LiteralPath 'D:\2. Games\2. InstalledGames' -Directory | ? Name -like '*2.2. dev').FullName
$p = "$r\pending-candidates\wave11-early-route\prepare_early_route.py"
$m = "$r\pending-candidates\wave11-early-route\manage_doctor_route.py"
$save = "$r\.local\agent-staging\actor-events\wave11-postquest-source\firstquest_native.scop"
$common = @('--game-root',$dev,'--source-copy',$save,'--stage-report',"$r\docs\WAVE12_BUILD_STAGE.json",'--bin','bin_ixray_wave12','--tag','route02','--seed-settings','--drive-doctor-route')
python -B $p @common --dry-run
python -B $p @common --prepare
& "$r\tools\run_dev_newgame_test.ps1" -GameRoot $dev -Bin bin_ixray_wave12 -Tag doctor-route02 -FsLtx fsgame_early_route02.ltx -AppDataName _appdata_ixray_early_route02 -LoadSave firstquest_native -TimeoutSeconds 600 -StopOnFatal -Execute
# From parallel controlled terminal after fresh native log, exact probe header and two real sync markers:
$log = (Get-ChildItem -LiteralPath "$dev\_appdata_ixray_early_route02\logs" -File -Filter 'ixray-*.log' | Sort LastWriteTime -Descending | Select -First 1).FullName
python -B $p @common --release --engine-log $log
# Only once actual DOCTOR_UI_CAPTURE step appears:
python -B $m --game-root "$dev" --source-copy "$save" --tag route02 --capture --step 1
# Visually inspect actual returned review_path image before explicitly selecting visible original question:
python -B $m --game-root "$dev" --source-copy "$save" --tag route02 --select --step 1 --key 1 --reviewed-sha '<replace with actual reviewed screenshot SHA; choose key from actual rendered row, not this example>'
# Repeat only after a new actual screenshot for that step; no guessing.
# Once CONTROL_PASS/PARTIAL, close exact controlled native PID; report actual evidence:
python -B $p @common --check
```

No iffy overwrite; choose a fresh tag for retries. Original source and copy hash checked after runtime, all live source stable, no input across unexpected terminal. The native runner supports 600s; controller itself has stricter budgets after seed ready. Actual runtime has not been executed for this controller at documentation time.

## Offline proof (not game proof)

- exact Wave12 native binary stage and full embedded path/probe syntax via actual Lua DLL PASS; passive original variant still compiles and its nine mock milestones PASS.
- deterministic curved simulated native input: 38.095m, 54 bounded pulses, 57 exact press/release (one Use and two reviewed mock numbers), 21.1s simulated; all held key events paired. Found/fixed small-turn oscillation with adaptive lower bounded pulse, conservative oscillation terminal.
- mock stop tests (when an ordinary move is held) all pass: hostile, anomaly, physical key input, unexpected UI, obstruction, damage, stalled ordinary movement; all release held key before terminal.
- full exact 1307 map coordinates in simplified simulated geometry (no real collisions/AI/time, ordinal node labels in mock only): 808.198m movement (direct short-ray corner cutting), 820 pulses, 312.0s simulated, 823 exact normal press/release, one mock Use + two reviewed mock keys. This verifies algorithmic progress under controlled simulated input, **not that the real 919m route is safe or playable**. Actual unsafe setting/location may cause legitimate early PARTIAL; root should preserve it and decide next safe step.

Native action safety: `CLevel::is_block_action(int)` directly indexes `blocked_bings[kLASTACTION]`, whereas enum `kNOTBINDED` is `kLASTACTION+1`. For reviewed numeric UI scancodes, an unbound value is legitimate (native Level IR skips block-array check and dispatches UI accelerator). Controller never passes that sentinel or out-of-range action to block lookup; mock uses unbound numeric keys and asserts native array index range. Ordinary displayed numbered choice remains valid even when no gameplay action bound to that key.
