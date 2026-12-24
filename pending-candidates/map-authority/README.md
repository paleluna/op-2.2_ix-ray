# Wave11 authoritative original OP map fallback (native candidate, no live edits)

Actual Wave10 runtime (`wave10-checkpoint-smoke.log`, `wave10-cse02-retry.log`, `wave10-zvez02.log`) repeats seven missing map DDS warnings. Original all 31 archive indices decoded by known RU/LZHUF reader successfully: none of the seven requested DDS names exists in original or DEV. All seven level-local `level.ltx` files exactly match original base archive bytes; their `[level_map]` values refer to stale map asset names. The global `configs/game_maps_single.ltx` and containing `game.ltx` are also exact original archived bytes, and disclose intended authoritative same-level map texture + bounds (four levels) versus deliberately absent texture (three levels). Current `CUICustomMap::Initialize` prefers CS/CoP local metadata over SoC global config even if the local texture is missing; `Init_internal` already provides authentic `ui/ui_nomap2.dds` with broad no-map bounds when global has no texture. Original `FDemoRecord.cpp:80-82` reads `level_map.bound_rect` directly without checking line existence; do NOT comment/remove or rewrite original local bounds to force fallback. The candidate only changes UI selection, not level data, gameplay, sector map indices, demo recording or resource formats.

| Level | Stale absent local DDS | Original global same-level texture + bound_rect |
|---|---|---|
| l37_kurchatov | map_level_city | map_l37_kurchatov; -488.691,-599.236,738.207,624.225 |
| l38u_labx5 | map_level_labx5 | no texture; existing no-map |
| l39u_lab_x14 | map_lab_x14 | no texture; existing no-map |
| l46_science_station | map_yantar_1935 | map_l46_science_station; -353.108,-344.031,349.903,309.553 |
| l62u_collector | map_collector22 | no texture; existing no-map |
| l65_polesie | map_ncloka_maks | map_l65_polesie; -570,-750,750,750 |
| l66u_labx19 | map_marsh_podzemka | map_l66u_labx19; -1,-1,1,1 |

All four canonical DDS files (2048²/1024²/1024²/256²) and `ui_nomap2` (64², 4224 bytes) already exist and match exact original archive records (see `MAP_AUTHORITY_EVIDENCE.json` for CRC/SHA and offsets). Current seven original local `[sub_level_map]` entries are absent or only 255 (base map, no independent floor texture). No alias assets, synthetic images, coordinate substitutions or original/DEV file rewrites. The native fallback is seven exact allowlisted level+stale texture pairs in single-player only; unknown/modified local map, actually installed local texture in UI atlas/renderer lookup, no matching global section or global_rect, missing/changed global canonical texture, missing/invalid bounds, no-map section with texture or no genuine no-map DDS, and multiplayer all leave existing path untouched. Logs a positive `* OP22 map authority fallback [level]` only when real authoritative selection occurs. Three legacy no-map cases still log the native default LevelMap message; intentional and not an error. No scope warning suppression.

Related recurring warnings: ten unique bump names and two unique detail names are genuinely absent from all original archives and DEV. Preserve those original unresolved references; do not make up bump/detail textures (prior HD detail repair already restored authentic missing assets). `detail_fabtic_det1_u` has authentic existing DDS, THM, bump/bump#/bump THM; previous original audit found base image differs HD variant and native detail-bump semantics differ, so no overwrite/invented normal map. Both warning scope textures `Arsenal_Mod/crosshairs/wpn_g36.dds` and `.../cro_posp.dds` exist and their current DDSs match original archive CRC/SHA exactly (1024x1024); CWeapon::LoadCurrentScopeParams fallback explicitly initializes real texture, stretches it to the UI base; `dx9Texture.cpp`/`dx11Texture.cpp` strip `.dds` before lookup. Without visual/runtime evidence of a defect, leave these intentional direct-texture fallbacks unchanged. Warnings are not evidence of missing files.

Run static independent verifier (read-only):

```
python verify_map_authority.py --game-root "<DEV>" --original-root "<original>" --source-root "<repo>/.local/ixray-source"
```

Verified PASS: all original offsets/source bytes, CRC/SHA, seven local and original global configs, exact canonical/no-map/scope DDS identities and dimensions, pinned source SHA and independent patch replay; 7 positive / 133 negative model cases (includes all other actual level configs). `test_map_authority_helper.cpp` is a standalone C++ model including the exact staged helper `map-authority-helper.inc` to compile/test when the controlled runtime/build slot is available; mock FS/INI are not native game evidence. Current `UIMap.cpp` hash remains before `a226a3a0415c91c7cfd967b75ebe7fcaa8a09a8cddb375cdc05b607f00ba16da`; after `91c44b0aa6f61366ce00d587be2ec44c15ede1268257cace872a52f06342c4bf`; patch `0c228befe26179a44328c2a412015881d11e7c32a87ccd048866a1a414e3be61`. Parent may promote patch/manifest to official native chain and build; no live source edit performed here. Actual next test fresh engine, all seven positive fallback markers exactly once in initial map creation (or count multiple if main menu/actual PDA reinitializes), zero corresponding `Can't find texture` for the seven stale map names; verify normal Cordon/PDA current maps and actual later level mini-map/visual alignment where visited. No claim of full campaign or all level visual verification.


## Actual game verification acceptance (after root builds Wave11)

Use the controlled fresh-game runner with new Wave11 bin and isolated appdata. Then run:

```
python verify_map_authority_runtime.py --engine-log <Wave11 current log> --baseline-log <repo>/.local/reports/runtime/wave10-checkpoint-smoke.log --runtime-json <Wave11 runner JSON> --expected-bin bin_ixray_wave11
```

The checker is read-only and requires positive native `OP22 map authority fallback` markers for all seven exact level/source/target pairs (multiple are allowed when PDA reinitializes), no old seven `Can't find texture` map warnings or new map texture warnings versus actual Wave10 baseline, authentic default no-map log for the three intended no-texture maps, at least two completed sync markers, actual fresh game creation, no fatal, matching runner log SHA and clean exit code if supplied. Marker/log evidence establishes actual selected engine paths and resource lookup success, not all rendered map appearance.

Visual evidence, if practical: reuse an ordinary native PDA opening and map tab (the real existing game-owned menu, `tests/native_pda` normal interaction) and capture screenshot with actual map visible after global-map/navigation control. A global map viewport proves only what is recognizably visible. To inspect one corrected map without teleporting or changing quest state, use normal PDA global-map navigation/zoom over its declared original global rectangle (e.g. l37 Кurchatov 2607,2007→2870,2270; l46 Science Station 2263.35,2404.78→2568.65,2688.78; l65 Polesie 3073,1071.83→3373,1414.5). Verify a visible specific texture region against the archived canonical DDS image, not merely screenshot existence. l66 and three intentional no-map regions are tiny/zero-area on global map; actual later level visits are appropriate to verify minimap/marker alignment and no-map UX. Do not invent quest markers, force chapter state, teleport to a level, or alter saved game only to obtain a screenshot. Prior Cordon PDA test remains a useful regression. If specific corrected map isn't actually viewed, report visual fidelity UNVERIFIED, not PASS.
