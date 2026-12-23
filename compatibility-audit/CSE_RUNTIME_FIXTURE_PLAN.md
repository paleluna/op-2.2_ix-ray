# Actual isolated baseline/candidate CSE packet comparison

Use checked `cse_packet_runtime_installer.py` SHA 79654394af333fc0e02d489d0a2d2a05099a62416594220d77614cc9df925fe4; helper `m_netpk_native_runtime_fixture_v2.script` SHA 4b7c0083d6d198364c6310012bbefee1a41bc034b282a1c41832e1cefbb011ec. Dry-run Lua compilation and synthetic external proof checker PASS. No actual games run by staging agent. Requires current native IX engine (Wave8 or root-reviewed Wave9 with same wire); candidate is Lua only.

```powershell
$repo = 'C:\2. Git\op-2.2_ix-ray'
$dev = (Get-ChildItem -LiteralPath 'D:\2. Games\2. InstalledGames' -Directory|Where-Object Name -Like '*2.2* dev').FullName
$h = "$repo\.local\agent-staging\cse-packet-audit\cse_packet_runtime_installer.py"
$dll = "$dev\bin_ixray_wave8\lua51.dll" # root may choose Wave9 actual DLL
$tag = 'cse01'
# Confirm temporary runtime actor probe restored and game closed before prepare.
python -B $h --game-root $dev --lua-dll $dll --tag $tag --dry-run
python -B $h --game-root $dev --lua-dll $dll --tag $tag --prepare --seed-settings
```

Default pristine actor SHA 35899bb3...; if root reviewed a newer production binder (not a temporary probe) supply its exact `--actor-sha`. For dry-run only a trusted pristine binder backup may be provided by `--baseline-file`. m_netpk pristine/candidate hashes fixed by PATCH_MANIFEST. Copies only settings when optional seed enabled; no existing saves read or copied. Two separate fresh campaigns use **two new isolated appdata folders and two cloned script trees**. Engine writes its own initial disposable world saves only; does not touch live game/appdata. Existing alias/tag destinations refused, no cleanup/deletion.

From DEV cwd root runs own controlled engine runner using chosen build, first baseline:

```
-FsLtx fsgame_cse_cse01_baseline.ltx -silent_error_mode -start server(all/single/alife/new) client(localhost)
```

Wait for `PASS baseline native cursor gap + upgrade count misread, no packet readback` in `_appdata_ixray_cse_cse01_baseline/op22_cse_cse01_baseline.probe`, stop engine. Then `python -B $h --game-root $dev --lua-dll $dll --tag $tag --check-baseline`. This invokes actual legacy m_netpk `net_cse_alife_trader_abstract:_read_st_props` against actual native STATE bytes from named early story NPC and stops before dangerous shifted full decode; independently reads following native flags + graph. Bread actual current native condition+zero upgrades vector, actual old codec decodes vector count as weight=0, no upgrades. No baseline STATE_Read/UPDATE_Read, existing original map bread read-only if registered; otherwise caller-created harmless disposable bread for read only. Shaxter if offline registered is additional evidence; missing reported explicit inconclusive, not forced.

Second candidate clone from DEV cwd:

```
-FsLtx fsgame_cse_cse01_candidate.ltx -silent_error_mode -start server(all/single/alife/new) client(localhost)
```

Wait `PASS candidate actual current native schema and benign byte-exact roundtrip` in `_appdata_ixray_cse_cse01_candidate/op22_cse_cse01_candidate.probe`, stop engine. Run `python -B $h --game-root $dev --lua-dll $dll --tag $tag --check-candidate`. Candidate real prefix cursor gap=0, native profile/name/graph/flags, full mandatory actual early NPC and real cave storage box read-only decode. If any mismatch/unknown NPC tail, no packet readback is attempted. Then actual new actor-owned benign bread, native cursor log before write, exact no-op STATE/UPDATE bytes, single benign INI marker-only edit, then exact byte restoration. No quest object setter, no manual actor binder save/load, no actual user saves. External checker verifies exact m_netpk/binder/helper/config SHA, marker order, named vendor gap, bread consumed exact 8 native state tail bytes, and exact matching disposable bread ID for candidate writes. Baseline/candidate world IDs may differ; compare actual live fields, not fabricated equality across worlds. Actual actor must update after engine synchronization; if no markers, report fixture inconclusive and review correct isolated log.

Synthetic external verification passed complete baseline and candidate logs and rejected corrupt gap. Root should retain failed outputs and retry a new tag if fixture issue; never alter prior `.scop` or remove original game files. This is native packet proof, not full quest playtest.
