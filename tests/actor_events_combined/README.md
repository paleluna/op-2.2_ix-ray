# Combined startup / info-disable / passive hit evidence harness

Dev-only fixture, no forced gameplay hit/level actions. For info regression, only adds/removes/repeats a unique empty test infoportion. Use a disposable session and don't save it.

```powershell
$h = 'C:\2. Git\op-2.2_ix-ray\.local\agent-staging\actor-events\runtime-harness\combined'
$dev = 'D:\2. Games\2. InstalledGames\ОП-2.2. dev'
$state = "$h\state-game-01"
$tag = 'wave2_full_info01'
python "$h\actor_events_runtime_installer.py" --game-root $dev --state-dir $state --tag $tag --plan
python "$h\actor_events_runtime_installer.py" --game-root $dev --state-dir $state --tag $tag --apply
# Root launches a disposable fresh game and waits at least 45 seconds of updates.
# Read the actual independent evidence outside engine log:
Get-Content -LiteralPath "$dev\_appdata_ixray_\op22_actor_events_$tag.probe"
# Stop game before restoration. No tag needed on restore, evidence retained.
python "$h\actor_events_runtime_installer.py" --game-root $dev --state-dir $state --restore
```

Each invocation requires a new state directory and unique ASCII `[A-Za-z0-9_]{1,48}` tag. `--plan` non-writing. Installer rejects existing evidence file, existing probe module, foreign probe marker or ambiguous binder anchor. Manifest stores exact root, targets, before/after hashes, concrete module hash, path and evidence session-header token. Restore prevalidates all binder, XML and module checksums before any writes; restores original bytes. Appdata evidence survives restore. No concurrent edits allowed.

Evidence written via Lua `io.open(path,"a+")` with session header verification and flush/close, independently of engine `log` availability. Never truncates a preexisting file; existing header with another token refuses append. Installer replaces template TAG/TOKEN deterministic based on selected unique tag, state, dev root and original binder hash. Multiple module loads in same session can append `MODULE_LOADED` lines with same token. If probe file missing, do not claim registration or event success. The parent observed engine log marker suppression in first wave2 observer run, hence dedicated file is authoritative.

Expected evidence:
- `MODULE_LOADED`, `STARTUP_BEGIN`, four `REG ... setter_returned=true`, then `STARTUP=PASS exported=4/4 setter_returned=4/4 unique=4/4` if actual binder completed registration; absent exports or ID alias fail. Registration evidence means setters returned, not direct introspection of private engine map.
- `FIRST_TICK`, `OBSERVING mode=passive`, info portion `START`, then `[OP22-INFO-DISABLE-PROBE] PASS enable=1 disable=1 absent_after_remove=true repeat_suppressed=true`. Probe checks actor argument, info registry state during callback, delayed echoes, repeated removal, hooks restoration. If actor destroyed during fixture, logs PARTIAL and restores hooks without mutating destroyed object; discard session.
- `EVENT=PASS` if naturally occurring valid game callback observed; `EVENT=PARTIAL no_event=true` if none; `EVENT=FAIL` observed invalid shape/absent export. Coverage is separate (`SHAPE_PASS` only if actor and nonactor, empty and named source categories observed). No force or fabricated event. Missing final output is PARTIAL.

Offline verification: 8 installer groups PASS (CRLF/LF exact apply/restore plus idempotence; binder/XML/module conflict all untouched; duplicate fixture rejected; existing tag unchanged; unsafe tag rejected). Five combined Lua scenarios with engine log disabled still pass via mock file evidence (no event, natural-event model, missing info export, duplicate info event, abort). Actual LuaJIT real filesystem test under synthetic staging temp dir: two module loads wrote header once and MODULE_LOADED twice; foreign existing header left byte-identical. Real clean actor-binder backup transformed in memory, LuaJIT syntax exit0. DEV `info_new.xml` contains preexisting `<!-- artmods -- Sak -->`, generic strict XML parser rejects both baseline and transformed at same line499; one empty unique probe entry confirmed byte insertion before closing root only; no unrelated XML changes.

`combined-sha256.json` hashes template, installer, selftests. No live game or tracked files changed/launched by this agent.
