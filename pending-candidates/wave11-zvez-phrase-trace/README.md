# Wave11 isolated first-dialog native phrase attribution

Previous RUNTIME_TEST_74 proved native intro and normal single-use dialog opens. The state advanced through actual quest (flag/task/starter items) unexpectedly before our reviewed key phase, so the exact phrase input path remains **unattributed**. The first-quest XML has seven nonempty phrases, `0..6`, and only phrase6 grants `zvezdochet_talk_start` and original quest actions. Native source `PhraseScript.cpp:177–192` transfers info before calling original XML `action` functors with `(speaker1,speaker2,dialog_id,phrase_id)`. Native `UIButton.cpp:205–215` responds to `WINDOW_KEY_PRESSED` only; a synthetic Use key release alone is not a numbered dialogue accelerator. `Level_input.cpp:77–80` maps mouse buttons into keyboard event IDs; press actor callback at line231, release callback at633 (latter can be consumed before callback), so `TRACE_NATIVE_KEY` is a scoped diagnostic, **not an absolute guarantee of all input paths**. Gamepad events may be missed. Do not frame unmarked events as proof of physical user input: they are unmarked native events.

Fixture clones **all** current scripts and loose configs (~71 MB), isolated fsgame and appdata. Exactly seven original `zvezdochet_talk` phrases in `gameplay/dialogs_arhara.xml` each receive one additive trace callback; deleting only those seven lines reconstructs byte-identical input SHA. No original text, precondition, next link, action, or gave-info changes. Source and cloned other files hashed. Trace callback observes actual two speakers, exact dialog/phrase id, time/frame/last native key, existing quest flag; no quest calls or state setters. The native F/movement and reviewed ordinary number input logic remains from the previous test fixture, narrowed to <=1.35m center and <1.6m native ray. A distinct read-only restrictor baseline before Use and post flag observation runs even if strict talk hold partially closes. The original task autosave may fire naturally in this separate isolated appdata; it will never overwrite the existing DEV save.

## Run (only root exclusive game slot)

```powershell
$r = 'C:\2. Git\op-2.2_ix-ray'
$dev = (Get-ChildItem -LiteralPath 'D:\2. Games\2. InstalledGames' -Directory | ? Name -like '*2.2. dev').FullName
$p = "$r\pending-candidates\wave11-zvez-phrase-trace\prepare_phrase_trace.py"
$m = "$r\pending-candidates\wave11-zvez-phrase-trace\manage_phrase_trace.py"
$common = @('--game-root',$dev,'--stage-report',"$r\docs\WAVE11_BUILD_STAGE.json",'--tag','ztrace01','--seed-settings')
python -B $p @common --dry-run
python -B $p @common --prepare
& "$r\tools\run_dev_newgame_test.ps1" -GameRoot $dev -Bin bin_ixray_wave11 -Tag wave11-ztrace01 -FsLtx fsgame_ztrace_ztrace01.ltx -AppDataName _appdata_ixray_ztrace_ztrace01 -TimeoutSeconds 320 -StopOnFatal -Execute
# In separate terminal, wait for actual new engine log and probe header, two syncs:
$log = (Get-ChildItem -LiteralPath "$dev\_appdata_ixray_ztrace_ztrace01\logs" -File -Filter 'ixray-*.log' | Sort LastWriteTime -Descending | Select -First 1).FullName
python -B $m --game-root "$dev" --tag ztrace01 --release --engine-log $log
# Only after actual native QUEST_UI_CAPTURE for step1, use capture to obtain exact image path:
python -B $m --game-root "$dev" --tag ztrace01 --capture --step 1
# Visually inspect current screenshot; then supply correct rendered number and exact SHA explicitly.
# No command if actual quest ended or screenshot/order ambiguous. No guessing answer from XML.
python -B $m --game-root "$dev" --tag ztrace01 --select --step 1 --key <reviewed_number> --reviewed-sha <actual_image_sha>
```

Observe `op22_zvez_talk_ztrace01.probe` for `TRACE_NATIVE_PHRASE`, `TRACE_NATIVE_KEY`, native open, `QUEST_NUMBER_RELEASE`, terminal proof and restrictor counts. Hold screenshot review is separate from original first quest phrase trigger. Use new tag on retry. Do not confuse dry-run compilation and exact XML validation with actual game proof.

## Optional user-requested acceleration, native stop only

Exact original `ui/ui_movies.xml` SHA9132f50b… contains `intro_dream2`, `<play_each_item>1</play_each_item>` and video `<can_be_stopped>on</can_be_stopped>` with original `function_on_stop` callback. Native `CUISequencer::ButtonPress` (`UIGameTutorial.cpp:495–500`) uses `Stop()` for actual bound quit; exported `game.stop_tutorial` (`level_script.cpp:1069–1073`) calls same native Stop, which with play_each_item invokes native Next and normal video item Stop(false), honoring can_be_stopped. Root explicitly permits optional test-only `--skip-intro-if-native-tick` for exact intro only. Installer validates original XML bytes and deployed intro fix SHA. One stop may occur only on existing regular actor tick with exact session gate, exact active intro_dream2, paused=true, HUD hidden, original flag true and no pending retry/on_stop timers or quest flag. No direct script callback, flag, HUD or timer manipulation. Passive `INTRO_LIFECYCLE` records exact native start/stop and original timers 2/3/4/HUD. If actor no longer ticks while native tutorial captures input (seen previous actual run), no skip occurs and original video ends naturally. Do not inject a tutorial-specific callback or bypass UI approvals. `level.press_action` dispatches Level directly and is **not** used to skip this tutorial.

For exact v136 mode-safe variant (after pq01 defect), add `--mode-safe-v136 --allow-isolated-mode-safe-reconstruction`; no native packet version change. Capture helper correlates exact new async screenshot sequence (`AsyncScreenshotService.cpp:38,156`) and bounded time, refuses extra/ambiguous screenshots. Mock helper+native skip gating passes with actual Wave11 Lua DLL, not actual game proof.
