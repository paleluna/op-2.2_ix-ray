# Wave15 native pre-random queue proof (strict separate q15 fixture)

**Read-only exact plan PASS; native runtime, save, reload not yet proven. Do not deploy the compatibility candidate before root's exclusive isolated runtime.** The original Wave14 q01 fixture and probe are byte-identical. No alias, live file edit, game execution, or build was performed creating this alternative. The native proof scope is one actual old queue migration, exact other 881 records and all 882 references, native UUIDs for two disposable queues, real fixed-ring wrap/preview and binary string Marshal, then at most one isolated console save and one isolated reload (only if actual canonical raw save verified). No story traversal or actor modification.

## Exact Wave15 context

- stage `21af6860eb7b87c9041e1995c60111a791fcd2990f4d087b39550950a29fa3d4`; verified build report `f305f513f404271c59acd33c199089e35ead67320fd778c81a09c35a8897ef52`; native chain `0611b6fa4ba9a41207b15ed971877b91a0fc547b359b07bb2a7907b39f639ff7` (97 groups/167 actual source postimage files, commit `ebfe2458295a73b4e3e1c011576a5f621f629ce4`). Seven exact PE/PDB bytes and actual CodeView GUID/age checked; `xrGame.dll` SHA `0a86a1a3098abc2bdfb567cb5af35f2e737b9d0d88056d66daf3e204a051eaa2`.
- Root verified Lua deployment `87f466...` requires actual schema `81d299...`, actor_menu `fa0f8d...` and pda_addons `7d6731...`; all three exact live and cloned. Root paired system `c51d59...`, two inventory XML, four translation labels, and outfit repair `fa8df49...` are required for Wave15. No Wave14 system `520aa45...` can leak into the Wave15 clone.
- Plan uses `clone-old-all`, requiring all eight live data preimages old and replaying exact five root manifest/patch groups only into clone. Explicit `clone-repair-only` is valid only when seven config files already fully paired on live (system c51 etc) while repair remains exact old. Explicit `live-final` requires all eight live already exact paired finals. Choose only the mode matching root-confirmed live state **before** preparing; no fallback or mixed schema. Wrong live-final with old live and wrong stage hash were independently rejected, no alias created. `NATIVE_QUEUE_WAVE15_READONLY_PLAN.json` SHA `75eb9d0fc17882fd3a96443aa7e800b40d385dc1ce9bb0a1f9378385adb7272d` contains original verified `clone-old-all` plan token `f2b89289bef424d7e21c7cec`.

## Exclusive runtime allocated by root only

All four test aliases must be absent before `--prepare`. Don't alter live scripts/config or native stage until both runs finish; gate checks require exact actual native log path and sync. PowerShell:

```powershell
$r='C:\2. Git\op-2.2_ix-ray';$g=(Get-ChildItem -LiteralPath 'D:\2. Games\2. InstalledGames' -Directory | Where-Object Name -like '*2.2. dev').FullName
$p="$r\pending-candidates\prerandom-original-ring"
$qargs=@('--repo',$r,'--game',$g,'--tag','q1501','--pair-mode','clone-old-all','--stage-sha','21af6860eb7b87c9041e1995c60111a791fcd2990f4d087b39550950a29fa3d4','--verified-sha','f305f513f404271c59acd33c199089e35ead67320fd778c81a09c35a8897ef52','--build-patch','wave15-frozen97-native-patch-groups-shotgun-slot14-satiety-outfit-repair')
python -B "$p\queue_runtime_fixture_wave15.py" @qargs --plan
python -B "$p\queue_runtime_fixture_wave15.py" @qargs --prepare
& "$r\tools\run_dev_newgame_test.ps1" -GameRoot $g -Bin bin_ixray_wave15 -Tag wave15-queue-q1501-create -TimeoutSeconds 160 -Execute -StopOnFatal -LoadSave op22_prerandom_q1501_seed -FsLtx fsgame_prerandom_q1501.ltx -AppDataName _appdata_ixray_prerandom_q1501 -Confirm:$false
```

Run the following gate release in a separate shell while the controlled game is running, only when the exact actual log contains two `* End of synchronization A[1] R[1]`, expected condition and R2, and the actual create observer header exists; re-use `$qargs`, `$p`, `$g`:

```powershell
$actualLog=(Get-ChildItem -LiteralPath "$g\_appdata_ixray_prerandom_q1501\logs" -File -Filter 'ixray-*.log' | Sort-Object LastWriteTime -Descending | Select-Object -First 1).FullName
python -B "$p\queue_runtime_fixture_wave15.py" @qargs --release --phase create --engine-log $actualLog
```

After runner terminates:

```powershell
python -B "$p\queue_runtime_fixture_wave15.py" @qargs --check-create
```

If checker reports `ACTUAL_NATIVE_QUEUE_CREATE_AND_CANONICAL_SAVE_PASS_RELOAD_PENDING` (only then), prepare reload and run same actual exact bin on named output save with same alias/context:

```powershell
python -B "$p\queue_runtime_fixture_wave15.py" @qargs --prepare-reload
& "$r\tools\run_dev_newgame_test.ps1" -GameRoot $g -Bin bin_ixray_wave15 -Tag wave15-queue-q1501-reload -TimeoutSeconds 160 -Execute -StopOnFatal -LoadSave op22_prerandom_q1501_out -FsLtx fsgame_prerandom_q1501.ltx -AppDataName _appdata_ixray_prerandom_q1501 -Confirm:$false
```

Repeat live gate with new actual log and `--phase reload`, then after game terminates `python -B "$p\queue_runtime_fixture_wave15.py" @qargs --check-reload`. Result must explicitly be `ACTUAL_NATIVE_QUEUE_CREATE_SAVE_RELOAD_PASS`. In-session-only without native save is a partial result, never complete. Native runner must report exact `bin_ixray_wave15` even when launcher PE SHA unchanged. Preserve exact original healthy source and live trees. Do not alter/delete user saves.
