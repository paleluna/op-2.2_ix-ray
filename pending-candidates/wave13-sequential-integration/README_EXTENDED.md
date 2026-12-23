> **SUPERSEDED / historical preview only.** Grid V3 `7e093bc9` has a confirmed compile error; do not apply it. Use [final V4 + tombstone guard sequence](README_FINAL.md) instead.

# Wave13 extended exact integration preview (read-only)

`verify_wave13_extended.py --game-root DEV` independently replayed every candidate from the current verified Wave12 source and gamedata, including the already-applied menu null guard from exact backup. Result **PASS 9 future native groups, 47 file steps, 40 unique future source paths; 3 gamedata groups, 4 distinct scripts**. `WAVE13_EXTENDED_PREVIEW.json` records every file before/after SHA, exact paths, dependencies and overlap chains. This is a sequence proof, not an engine build/runtime result and does not choose the actual batch.

| Order | Native patch folder | Patch SHA prefix | Files |
|---:|---|---|---:|
| 1 | inventory-radiation-wave12 | 3100f27c | 9 |
| 2 | item-condition-sync/after-radiation-v137 | 9aa4f1a3 | 1 |
| 3 | cse-set-health | ce30d8c3 | 1 |
| 4 | monster-species / NATIVE_MONSTER_SPECIES_AFTER_RADIATION.json | b9ae021b | 4 |
| 5 | wave13-ui-chain/item-use-only | 10925d56 | 7 |
| 6 | wave13-ui-chain/script-grid-core | 7e093bc9 | 10 |
| 7 | restrictor-release-cleanup | 92af0d8e | 1 |
| 8 | wave12-pda-addon-lifecycle/after-menu-null | b8563a71 | 8 |
| 9 | wave12-default-controls/native-default-controls-transaction | f22f89de | 6 |

- Intended source chains: inventory_item.h radiation→use-only; inventory_item.cpp radiation→condition→use-only→grid; script_game_object.h/inventory_owner.cpp/script3.cpp radiation→species; UIDialogHolder.cpp already-applied menu-null→PDA. All sequential before/after hashes exactly match. No overlap between item-use-only/grid and release cleanup/PDA/default source paths. Default native exact current six-file baseline still valid. No duplicate patch SHA applied. Use **only designated rebased manifests**; standalone and rebased same-hash copies are not separate patches (backup keyed by patch hash).
- Paired gamedata: radiation c9431c41 `m_netpk` live a47644b5→ed00c477 (v137 only with matching native build); PDA lifecycle cb229cc0 `pda_addons.script`; default controls 14e796e0 two UI scripts. All current live preimages and exact replays pass, no gamedata path overlap. Default requires existing Wave11 base guard 1bbe181a; actual guarded backup exists and applicable source before hashes verified. PDA/default companion scripts remain paired only with respective native exports; native-only without matching Lua does not certify UI behavior.
- If root chooses a subset, retain each declared prerequisite and reverify exact hashes (for shared paths, earlier omitted patches require a new explicit rebase). Existing report `WAVE13_SEQUENTIAL_PREVIEW.json` preserves earlier six-group proof separately. No live source/game/save changes, build or launch.
