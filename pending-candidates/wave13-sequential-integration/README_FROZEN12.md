# Wave13 FROZEN final 12-group exact sequence

Independent portable exact replay PASS 12 native groups / 51 file deltas / 42 unique source paths; 3 paired gamedata patches / 4 distinct scripts. Source and DEV unchanged; no native build or runtime claim yet.

| Order | Exact candidate folder | SHA prefix | Files |
|---:|---|---|---:|
| 1 | `inventory-radiation-wave12` | 3100f27c | 9 |
| 2 | `item-condition-sync/after-radiation-v137` | 9aa4f1a3 | 1 |
| 3 | `cse-set-health` | ce30d8c3 | 1 |
| 4 | `monster-species` | b9ae021b | 4 |
| 5 | `wave13-ui-chain/item-use-only` | 10925d56 | 7 |
| 6 | `wave13-ui-chain/script-grid-core` | 671c8f5b | 10 |
| 7 | `wave13-ui-chain/script-grid-tombstone-guard` | c7f9dac9 | 1 |
| 8 | `wave13-ui-chain/script-grid-legacy-layout` | 68bf78d8 | 2 |
| 9 | `restrictor-release-cleanup` | 92af0d8e | 1 |
| 10 | `wave12-pda-addon-lifecycle/after-menu-null` | b8563a71 | 8 |
| 11 | `wave12-default-controls/native-default-controls-transaction` | f22f89de | 6 |
| 12 | `actor-info-move-gate` | 97db6040 | 1 |

Full exact file hashes and dependencies: [WAVE13_FROZEN12_SEQUENCE_PREVIEW.json](WAVE13_FROZEN12_SEQUENCE_PREVIEW.json).
Rerun `python -B verify_wave13_frozen12.py --game-root DEV` before applying. Do not mix standalone copies with rebased manifests, and never apply old grid V3. Native exact guarded tool should apply in the above order, with fresh xrGame and xrUI full link required (changed class layouts and virtual functions). For canonical chain promotion copy exact patch filenames and manifests into `patches/`; rename only the rebased species manifest `NATIVE_MONSTER_SPECIES_AFTER_RADIATION.json` to `NATIVE_MONSTER_SPECIES.json` without changing bytes. Extend `tools/verify_native_patch_chain.py` ORDER in the same exact sequence after successful guarded source apply; verify entire old+new pinned chain. Copy the paired gamedata patches to their guarded staging path, test them in isolated Wave13 aliases first; never use v137 codec with v136 binary. Preserve current Wave12 reference, original game and sealed native fresh IX seeds.

Paired gamedata:
- `inventory-radiation-wave12/op22-gamedata-inventory-radiation-v137.patch` SHA c9431c41, applicable only with corresponding native group 3100f27c.
- `wave12-pda-addon-lifecycle/after-menu-null/op22-gamedata-pda-addon-lifecycle.patch` SHA cb229cc0, applicable only with corresponding native group b8563a71.
- `wave12-default-controls/gamedata-default-controls-transaction/op22-gamedata-default-controls-transaction.patch` SHA 14e796e0, applicable only with corresponding native group f22f89de.

Expected actual verification order: (1) sealed v136 fresh IX reload under v137 and real condition/radiation/save/reload, (2) native physical grid charger/container use-only, (3) actual PDA lifecycle/default controls, (4) actual legitimate gameplay progression and ordinary transitions. Exact test scopes only, no campaign-complete claim.

Independent review: all 8 real OP XML adjust_cells=1 grids have square fixed ungrouped nonvertical dimensions; 3 charger variants 1x1, 5 native inventory_new_21 gadget slots 2x2 (out of scope). Existing stock SetGridSize crops UV. Dedicated legacy script geometry setter preserves original complete atlas UV, public existing nonvirtual member signature, no changed object layout. Original charger move creates a fresh synthetic display cell, eject creates native item, so adjusted display geometry does not leak. Legacy condition/window_name parsed only on script list; native condition attribute fallback preserved. Static/type and exact sequence passed; UI model/build/runtime remain separate.


Frozen batch: actor-info-move-gate final SHA 97db604025ddde95a97aaee1050b506d6fea0f1f2781492a243d3162a31d3945, prior 01113f2e explicitly superseded (unwanted MP changes). Current SP-only lone jump, jump warnings, and actor_cant_move check all guard IsGameTypeSingle; MP original IX behavior unchanged. CActor publicly inherits CInventoryOwner (HasInfo(shared_str) public virtual, actual same type already called from UISleepWnd), Actor_Movement.cpp existing IsGameTypeSingle usage. Exo model 3,276,800 mask cases / 64 info+warning; native runtime pending. This exact 12-group chain is frozen by root. Further visual/storage/menu/other candidates are separate follow-up, not part of this batch.



