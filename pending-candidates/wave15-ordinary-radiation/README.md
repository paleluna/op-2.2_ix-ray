# Active signed native actor exposure, ordinary ruck items only

Prepared separate test fixture (read-only exact plan/syntax PASS), no runtime or live deployment. Original `art_hit.script:178–221` deliberately changes HP to ~.05 on pickup of a listed artifact without outfit, calls camera effect and mutant spawning. Wave14 report94/96 abrupt health loss consistent with this authored effect, not generic native signed radiation. Do not remove or bypass that behavior. This fixture uses ordinary `bread` and `akkumulytor` only, both actual configured `inventory_radiation` absent/zero; current native Actor.cpp:3565–3575 applies signed inventory radiation exactly once to every owned item including ordinary ruck. Existing report87 independently verified v137 raw persistence; this test is live actor dynamics only, not container UI or additional saved state.

No actor health/power/radiation setters, story changes, movement, UI or save. Clone-only original victim hit callback observer before existing binder callback (preserved); conservative native creature and anomaly risk gates reused from the original route fixture; stationary actual HP >.52 before spawning zero ordinary test sources, >.50 throughout active exposure, rad in [0,.12), bleeding0/psy>.90/no native hit/no uncontrolled movement. Natural recovery wait max360 wall seconds, refuses unsafe actual state or nearby hostiles within30m. Default genuine report93 seed SHA5f0bb4... raw .3964; previous actual rat proximity suggests safe gate may be INCONCLUSIVE. Do not lower gate: choose later root-verified healthy checkpoint once normal progression has yielded one. No positive source created while unsafe.

Native `game.get_game_time():diffSec()` (not wall clock) controls 8–16 game-second measurement windows; actual time factor recorded. Baseline both zero, stable abs background rate<=.0008; then bread +.0035/battery0, require actor radiation positive delta>=.012 and rate minus background>=.0018. Then bread0/battery-.0025, require negative delta<=-.008 and rate difference<=-.0010. Actual client getter, typed m_netpk STATE and raw native CSE EOF match immediately after each item-only setter. Both disposable sources reset zero on safe finish or abort; if unable, report cleanup unverified, close isolated test. Initial samples ordinary inventory, exact fresh identities, no same-section existing items, quest/cheat config absent, ruck true/belt false. No injected outfit or actor immunity.

Root commands, one exclusive runtime at a time:

```powershell
$R='C:\2. Git\op-2.2_ix-ray'
$D='D:\2. Games\2. InstalledGames\ОП-2.2. dev'
$F="$R\pending-candidates\wave15-ordinary-radiation\ordinary_radiation_fixture.py"
python -B $F --repo $R --game-root $D --tag rad01 --schema ed00 --plan
python -B $F --repo $R --game-root $D --tag rad01 --schema ed00 --prepare
& "$R\tools\run_dev_newgame_test.ps1" -GameRoot $D -Bin bin_ixray_wave14 -Tag wave14-ordinary-rad-rad01 -LoadSave op22_ordinary_rad_rad01_seed -FsLtx fsgame_ordinary_rad_rad01.ltx -AppDataName _appdata_ixray_ordinary_rad_rad01 -TimeoutSeconds 540 -StopOnFatal -Execute
python -B $F --repo $R --game-root $D --tag rad01 --schema ed00 --check
```

If root deploys narrow skeleton 81d2 first, use `--schema 81d2` consistently and fresh tag; no broad schema acceptance. For another verified genuine fresh IX v137 Cordon checkpoint, pass `--seed $exactPath --seed-sha $verifiedLowercaseSha` consistently. Input canonical raw v137, actor HP>.30 and no pre-owned bread/battery; actual exposure remains stricter. Current native Wave14 94-group stage exact pinned. `--prepare` creates only new aliases, never launches; read-only plan can run while other tests active. Monitor `_appdata_ixray_ordinary_rad_<tag>/op22_ordinary_radiation_<tag>.probe`; terminal `SIGNED_EXPOSURE_PASS/PARTIAL` then normal close controlled PID, checker validates log, native identity and all hashes, windows actual signs/thresholds, no new save/source mutation. Artifact-specific container test and authored pickup harm remain separate.
