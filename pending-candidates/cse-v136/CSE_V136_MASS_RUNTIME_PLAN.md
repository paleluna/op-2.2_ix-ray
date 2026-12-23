# Wave11 actual current CSE mass regression fixture (awaiting engine runtime)

Independent of Exo ownership/charge/UI and save/load fixtures. It uses one fresh isolated script/appdata clone, no original save, no live binder/schema/config writes and no automatic engine launch. CSE current native mass v136 extension must be paired with exact m_netpk candidate; no Wave10 live runtime with v136 schema. The original naturally spawned `atp_bread1` is read-only. Only one caller-created disposable actor-owned plain bread is mutated; no existing quest object receives STATE_Read, UPDATE_Read, or a setter.

## Exact setup

- Game root DEV (not original); actual fresh native `bin_ixray_wave11` with paired built xrEngine.exe/xrGame.dll and lua51.dll. Installer checks/stores actual SHA of these files and guards exact script/config aliases. It accepts either pristine post-cse02 combined m_netpk SHA `c9bdc3bdd37c169ecfaf068a0e5067605904956a28aa71ddc89b30c88be007ca` or already-deployed paired v136 SHA `a756026e0b99db0284ae1eb53322c980dffe8eb7b77e267225bde72cc83744a5`; in former case replays tracked exact `op22-gamedata-exo-mass-v136.patch` SHA e84b0aed7c10683f77ea5f6ab8f5a18c5b5c29d27db52c36e2533329636cdf9b in-memory, writes only isolated cloned script. Actor binder exact SHA35899bb363462622fca8607acc449306bedd4a14bbddcf7d35483cbf29310c49; alternate hash only if root reviewed permanent binder change. No temporary binder probe allowed.
- Installer verifies DEV `all.spawn` SHA `6e6d87ebb7ec252f484a779dac6cbf4a953fa64fd57f3321280149a635eca5ae` length9,905,055, actual raw record `bread/atp_bread1`, offset 0x53c, v118/script7, exact STATE length58 and SHA `bd91e28e4818ccc69809e0672622b3d9aa89183ec9912bf40e072d7d99c6eeed`, tail condition=f32(1), exact original UPDATE bytes. This plus actual named real map entity cursor supports v118 map→current v136 clone behavior; does not claim old `.sav` migration or that v118 raw packet is passed to live Lua decoder.
- Uses `pending-candidates/cse/ALL_SPAWN_CSE.json`, exact `patches/GAMEDATA_EXO_MASS_V136.json`, and existing guarded timer fixture helpers (not a copy of original mod code).

```powershell
$repo = 'C:\2. Git\op-2.2_ix-ray'
$dev = 'D:\2. Games\2. InstalledGames\ОП-2.2. dev'
$h = "$repo\pending-candidates\cse-v136\cse_v136_mass_runtime_installer.py"
$dll = "$dev\bin_ixray_wave11\lua51.dll"
$tag = 'mass01' # choose fresh mass* tag, no overwrite of earlier proof
python -B $h --game-root $dev --lua-dll $dll --tag $tag --dry-run
python -B $h --game-root $dev --lua-dll $dll --tag $tag --prepare --seed-settings
& "$repo\tools\run_dev_newgame_test.ps1" -GameRoot $dev -Bin bin_ixray_wave11 -Tag wave11-cse-mass01 -FsLtx fsgame_cse_mass01.ltx -AppDataName _appdata_ixray_cse_mass01 -TimeoutSeconds 300 -StopOnFatal -Execute
python -B $h --game-root $dev --lua-dll $dll --tag $tag --check --runtime-report "$repo\.local\reports\runtime\wave11-cse-mass01.json"
```

Prepare only after Wave11 binary staged and no active game. Wave10 DLL may be used for dry-run syntax only. Wait for original native intro to run and naturally finish (real ~121.2s video +29.5s scripted post sequence, no synthetic skip). Binder requires app_ready/precache0 and actual intro busy state witnessed, then intro_dream_done, HUD visible, no native tutorial/paused/input receiver/retry/talk for three update250 ticks; `POST_INTRO_READY` precedes any read/probe or disposable object creation. Wait actual second sync and actor updates; after log PASS, root may gracefully close exact controlled game window and wait runner. `--check` without runtime report validates probe and hashes, but clean controlled exit and actual engine log require `--runtime-report`; do not claim clean runtime until that passes.

## What the actual test will prove

1. Both real `esc_zvezdochet` and `peshera_shaxter` vendor CSE prefix offsets gap0 and full current packet fields/money/health/restrictors, plus real cave box base and opaque native suffix. **Read-only**; no native readback on those existing map objects. Original named naturally cloned map bread `atp_bread1` (source v118) maps to exact current STATE condition, zero upgrades vector, false mass override, actual config mass; independent raw graph/node/accessor unsigned equality; no unknown typed suffix; no writes.
2. One real new `alife():create('bread',...,actor:id())`, wait actual actor client inventory membership with exact ID and empty INI. Raw current native 13-byte inventory STATE tail (f32 condition, u32 upgrades count0, u8 override flag, f32 mass), exact current m_netpk parsed values, actual default config/client mass. Call codec:set on unchanged candidate table; prove same native STATE and UPDATE bytes and client mass. This exercises false-flag serialization.
3. Native `client:set_weight(5.25)` (6.25 if exact config already5.25) sets actual client weight, synchronous persistent CSE override true and matching mass, real actor total delta. Prove **only final five STATE bytes changed** (flag+float), exact same UPDATE bytes and item ID/parent with no quest mutation. Same typed codec roundtrip byte exact with true flag and preserved live mass/total. No artificial flags, no manual save and no pretend reset of runtime override; disposable clone can exit. Separate Exo fixture covers saved persistence, ownership, battery charge, gameplay mechanics.
4. 17 exact ordered marker lines (including mandatory post-intro readiness) and IDs required. Checker rejects altered/duplicate rows, false flag mistakes, graph/node mismatch, packet span/size, wrong total delta, changed source/binary or wrong run command. Full PASS is `PASS actual v136 CSE mass default false and native true override; both no-op byte exact`.

## Staging evidence, not actual runtime

Dry-run with Wave10 actual Lua DLL PASS: exact paired candidate bytes and helper/binder syntax; exact raw original v118 record verified. No live edits. `python -B test_v136_mass_checker.py` synthetic positive and ten tamper cases (including intro active) rejected; synthetic test logs intentionally are not actual game evidence. Current helper SHA387e1fed7ccaf72ed29df91808404e9ddbc225564d6944e0c50e6392e0b590c8, installer SHA21ba1b0a53bd01a4f4be98aa653f95bea89c5c0e85bc64ffdadb6af0472a203a.
