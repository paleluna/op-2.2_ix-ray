# Wave11 postquest load-only regression

This fixture verifies a **fresh IX-Ray-generated** OP-2.2 save, not migration of original OP saves. The exact native original quest autosave `Убить Стрелка.scop` was produced after the native first quest during Wave11 intro candidate proof on Wave10 binary. No fixture save or quest action generated it.

Input: 2,123,606 bytes, SHA-256 `e0eb03872fe4f7b68c698bffb47e37078323078d627719b3af87ee634e79c2c0`. The preserved external copy is `.local/agent-staging/actor-events/wave11-postquest-source/firstquest_native.scop` (not distributed in Git). It is copied byte-for-byte into a new isolated appdata save, using an ASCII launch name. The original source is never edited. Both source and isolated input hashes must remain equal.

## Procedure (root exclusively owns engine runtime)

```powershell
$r = 'C:\2. Git\op-2.2_ix-ray'
$dev = (Get-ChildItem -LiteralPath 'D:\2. Games\2. InstalledGames' -Directory | ? Name -like '*2.2. dev').FullName
$p = "$r\pending-candidates\wave11-postquest-load\prepare_postquest_load.py"
$save = "$r\.local\agent-staging\actor-events\wave11-postquest-source\firstquest_native.scop"
$common = @('--game-root',$dev,'--source-copy',$save,'--stage-report',"$r\docs\WAVE11_BUILD_STAGE.json",'--tag','pq01','--seed-settings')
# Exact v136 script deployment preferred. If live old SHA c9bd.. persists,
# an optional explicit flag reconstructs the exact paired a756.. script in clone only:
python -B $p @common --allow-isolated-schema-reconstruction --dry-run
# Only with exclusive slot and no engine process:
python -B $p @common --allow-isolated-schema-reconstruction --prepare
& "$r\tools\run_dev_newgame_test.ps1" -GameRoot $dev -Bin bin_ixray_wave11 -Tag wave11-postquest-load -FsLtx fsgame_postquest_pq01.ltx -AppDataName _appdata_ixray_postquest_pq01 -LoadSave firstquest_native -TimeoutSeconds 160 -StopOnFatal -Execute
# From parallel controlled terminal after session probe header and two real sync markers appear:
$log = (Get-ChildItem -LiteralPath "$dev\_appdata_ixray_postquest_pq01\logs" -File -Filter 'ixray-*.log' | Sort LastWriteTime -Descending | Select -First 1).FullName
python -B $p @common --release --engine-log $log
# After terminal result and controlled close:
python -B $p @common --check
```

Use a new clean tag on retries. Leave evidence files intact. Inspect the captured native screenshot visually before any claim of normal rendered HUD. The probe never calls quest actions, `give_info`, UI setters, gameplay input, spawn, `STATE_Read`, or save. It only records native readback and requests one screenshot after observed playable HUD state. Expected seven exact dynamic CSE restrictors have one native sphere each, correct source INI, graph/node, center/radius, native raw packet EOF, m_netpk shape decode; expected first quest/info, starter medkit and PM and three task objectives should persist. A mismatch or paused/no-HUD condition must remain partial. No old OP saves are used. Do not equate this isolated Wave10→Wave11 regression with full fresh campaign testing.

## pq02 exact STATE-only mode correction retest

pq01 actually PASSed fresh IX save reload, quest items/task, all 7 native raw CSE spheres and rendered HUD, but strict PARTIAL for valid mode1 (STATE-only) codec nil `uppk:r_elapsed()` diagnostic at m_netpk:1237. See `docs/RUNTIME_TEST_78_POSTQUEST_NATIVE_LOAD_VERIFIED.json`. The independent CSE correction in `pending-candidates/m-netpk-mode-safe` has exact before/after hashes a756..→a476.. and does not change packet schema or native v136. The observer remains exactly `m_netpk.get(o,1)` (not mode3 fallback). To dry-run or prepare a **new tag** pq02, use original common arguments with tag pq02 and `--mode-safe-v136 --allow-isolated-mode-safe-reconstruction`; this either verifies exact deployed a476 or reconstructs exact patch from a756 in isolated clone only. `--release` / `--check` read exact allowed schema hash from new isolated manifest, never write live files. The expected strict actual result is raw and codec 7/7 plus quest/HUD, no false PASS if any mismatch. Native Wave11 binary stage unchanged.
