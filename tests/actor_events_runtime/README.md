# Passive dev actor-events runtime harness

## Scope and evidence

No game mechanics or event-generating calls are added. The fixture records actual engine callback registration completion (`set_callback` and `set_callback_ex` are still called exactly as before), checks enum presence and uniqueness, and passively observes the existing Lua game event dispatch `callback_hit.process`. Source search under dev `gamedata/scripts` found exactly four callsites for that function: actor, stalker, monster and phantom binders, and found no direct Lua calls into `on_object_hit`/`new_hit_callback` other than definitions. Thus observing that path in an actual engine session is substantive evidence of a native callback reaching Lua. No forced player input or action is used. It is not a full gameplay test or proof of original game effect equivalence.

Two distinct results:

- `STARTUP=PASS exported=4/4 setter_returned=4/4 unique=4/4` follows four registration logs after the unchanged setter returns. The test reports missing symbols/invalid binder functions/enum aliasing; it does not claim ability to introspect the private engine callback map. If startup crashes or binder reinit never completes, no startup PASS can be claimed.
- `EVENT=PASS` requires at least one natural dispatch during the observation window and no invalid observed shapes. `EVENT=PARTIAL ... no_event=true` if none; `EVENT=FAIL` for invalid dispatch or missing callback export. `COVERAGE=SHAPE_PASS` additionally requires both nonempty and empty origin metadata and actor + other recipients; otherwise coverage is PARTIAL. The observer never generates an event. Nullable source statistics are logged. A clean shape alone is not a full behavior-equivalence guarantee.

Temporary hook starts on the end of first normal actor-binder update; observes for 45,000 engine `time_global()` milliseconds, or until actor net_destroy; restores original dispatcher if still the installed function, avoiding overwriting others. It delegates the existing process exactly once with unchanged arguments and return values; observer exception is caught and reported. If no updates/elapsed-time completion due to pause/shutdown, treat missing final summary as PARTIAL, not PASS.

## Commands for root/integrator (not executed on live game by this agent)

Use a new state directory on every apply. Do not edit the actor binder concurrently. First finish and restore other runtime probes and stop the game before installing/restoring. Restrict to disposable DEV game.

```powershell
$h = 'C:\2. Git\op-2.2_ix-ray\.local\agent-staging\actor-events\runtime-harness'
$dev = 'D:\2. Games\2. InstalledGames\ОП-2.2. dev'
$state = "$h\state-game-01"
python "$h\actor_events_runtime_installer.py" --game-root $dev --state-dir $state --plan
python "$h\actor_events_runtime_installer.py" --game-root $dev --state-dir $state --apply
# Separate root-run: start normal disposable game and allow existing world simulation to run.
# Read log markers [OP22-ACTOR-EVENTS]. Do not force any gameplay action for the probe.
# Stop game before restoration.
python "$h\actor_events_runtime_installer.py" --game-root $dev --state-dir $state --restore
```

Installer uses `--plan` without writes; apply verifies exact, unique reinit/update/net_destroy anchors and each setter call, then saves manifest CAS before/after hashes and actual backup bytes; new module exclusive-create; live binder replacement atomic after SHA comparison. Restore checks dev root, BOTH target hashes and backup bytes before writes, restores exact original binder and removes only an unchanged temporary module. Repeated restore is idempotent. Hash guards are not OS-wide synchronized CAS; concurrent editing must be avoided. Known foreign temporary probe markers are rejected. Live `--plan` correctly rejected current unrelated `__op22_p_` probe (exit 1), no changes.

## Offline checks (verified)

- `installer-selftest.py`: 5 groups PASS. Synthetic-only paths under staging: CRLF/LF, read-only plan, exact apply/restore and idempotent restore, foreign probe/ambiguous reinit rejection, changed binder or module conflict preserves BOTH target bytes, wrong DEV root manifest rejection.
- `observer-selftest.lua`: 6 isolated synthetic cases PASS. Missing/aliased enum detected; zero events remains PARTIAL; actual event shape test model reports event PASS with partial coverage; two metadata/recipient kinds shape PASS; malformed shape FAIL; previous dispatcher called exactly once and restored. These tests are not gameplay execution.
- Actual clean binder backup (read-only `gbox-persistence-probe/charger/gboxcharger01/save/bind_actor.script`) was edited only in memory. All four original registration anchors and update/destroy anchors matched. Baseline SHA256 `f2d6e858f5118abfcf5c9d65596f3315874c70b65d4699989ef76b1b6418f722`, candidate `973f3ea650fa1faa06f6096d330774229359671d8d63475473bbcd6617abf9b9`. LuaJIT `loadstring` from candidate bytes via stdin returned 0.
- `harness-sha256.json` hashes installer, module and selftests.

No live game/source/tracked files changed or game/build launched by this agent.
