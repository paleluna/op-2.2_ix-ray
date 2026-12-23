# OP-2.2 / IX-Ray — Graphify, 2026-12-23

## Coverage
- Graphify 0.9.132, local project installation. Final clustered graph: 167444 nodes, 398325 edges, 2200 communities.
- IX-Ray C++ source pinned to commit ebfe2458295a73b4e3e1c011576a5f621f629ce4 (SoC r1.3.6 build recorded in project docs). Third-party libraries and binary assets excluded.
- Dev copy: 664 `.script` + 4 `.lua` files (UTF-8 snapshots, original file and SHA-256 recorded in `graphify-op22/source_manifest.json`); the original game was not changed.
- 360 Markdown documents (project and upstream), 4 OP22 CSV reports and 8115-line Lua help. Document headings, explicit references, audit candidates, actual Lua AST name mentions, and C++ luabind registrations are linked to Graphify's AST graph. Direct docs/code links and inferred name-based relationships are distinct.
- `OP22_GRAPH_COVERAGE.json` describes the pre-clustering graph. Clustering merges some duplicates; final counts are in `GRAPH_REPORT.md` and the graph above. Graphify reported 263 parser-error regions and 456 code files without modeled symbols. This is not a complete compiler or runtime call graph.
- Historical audit candidates are not confirmed incompatibilities. The original OP-2.2 C++ sources were not present; its legacy binary is represented by reported exports, not reconstructed source.

## Use in this Codex project
Default paths are relative to the project root (not the game directory). `graphify-out/graph.html` is an aggregated overview; `graph.json` is the searchable detailed graph. Avoid feeding the whole JSON to the model. In PowerShell from the Codex working folder:

```powershell
& "$HOME\graphify-op22-venv\Scripts\graphify.exe" explain 'Lua API: assign_story_id'
& "$HOME\graphify-op22-venv\Scripts\graphify.exe" query 'op22_compat inventory and C++ bindings' --budget 4000
& "$HOME\graphify-op22-venv\Scripts\graphify.exe" path 'Lua API: get_actor_max_weight' 'CScriptGameObject::GetActorMaxWeight()' --undirected
```

Verified: the last path has two exact reference edges via the native luabind registration. `explain` also links it to `op22_compat.script:136` and the Russian and English game_object documentation.

## Live files vs graph snapshots
`graphify-op22/op22-dev` and `project-docs` are READ-ONLY analysis copies, not the live working tree. For a live edit, resolve its original in `graphify-op22/source_manifest.json`; dev Lua files are on D: and original project notes are in the Obsidian vault. The upstream checkout is a pinned reference, not the legacy OP engine. Do not edit the main game. When actual project code or docs change, refresh snapshots and rebuild the graph before relying on old line numbers. Graphify's normal `update .` cannot see modifications outside this project root. `graphify-op22/enrich_graph.py` adds the extra document/report/binding edges to the raw AST output; it takes `graphify-out/graph.json` in raw format after `graphify extract . --code-only --no-cluster`. It does not write into the game or vault.


## Configuration graph extension (2026-12-23)
- Active OP-2.2 `gamedata`: 5702 text configuration files (.ltx, .xml, .ini, .cfg, .json). Stock IX-Ray reference `ixray/publish/gamedata`: 1059 files. Both layers are read-only analysis snapshots with original paths and SHA-256 in `graphify-op22/source_manifest.json`.
- X-Ray-specific parser connects `#include`, LTX section inheritance, XML IDs/dialogs/phrases/text/info references, class IDs to native factory registrations, explicit `module.function` script callbacks, and literal INI reads to config keys. Dynamic reads and ambiguous names are explicitly distinguished from runtime resolution.
- `OP22_CONFIG_INDEX.sqlite` indexes all parsed section/key/value records (including source line), XML entities/references, code reads and unresolved references. `OP22_CONFIG_DIFF.csv` compares the same relative path + section in the two layers. Difference does not establish incompatibility; keep intentional mod tuning.
- Pre-clustering: 48,554 LTX sections, 120,720 XML entities, 343,028 key-value entries, 2,792 code read sites, 11,944 Lua name references, 6,576 matched baseline sections, 17,725 differing/one-sided keys. Text parsing is lexical and not a substitute for IX-Ray's preload/conditional include resolution: 12 include/parent references were unresolved; two JSON files were not parseable.
- Actual example: active `configs/creatures/actor.ltx` [actor] has `class=O_ACTOR`, `script_binding=bind_actor.init`, `jump_speed=7.6` and `max_item_mass=80.0`; stock IX-Ray same section has `class=S_ACTOR`, `script_binding=bind_stalker.actor_init`, `jump_speed=6.` and `max_item_mass=50.0`. `Actor.cpp:566` reads `jump_speed` via dynamic section. These are comparison facts, not a recommendation to replace the mod's values.
- `graphify-op22/add_config_graph.py` reconstructs configuration links from staged snapshots on top of the code/document graph, creates the SQLite index and CSV, and writes an enriched Graphify graph. Re-cluster with `graphify cluster-only . --no-label`; the standard Graphify `update .` does not replace this X-Ray-specific indexing step.

Final configuration-enriched clustered graph: 343,969 nodes, 862,170 graph edges, 4,054 communities. The HTML overview and Graphify report were regenerated.

## Wiki and real-symbol labels (2026-12-23)
- `wiki/index.md` is the project entry point, with status, API candidate index, config/DLTX, original engine baseline, tests/roadmap, workflow and sources. `OP22_API_TRIAGE.csv` aggregates 171 unique candidates without double-counting overlapping reports. `OP22_DLTX_OVERRIDES.csv` lists 2861 actual special headers, including 15 active overrides without a parsed base.
- `graph.html` is the aggregate map, with 4055 named groups using real representative nodes. `OP22_COMMUNITY_INDEX.csv` records the exact representative symbol, file, line, and member count. `graph-detail.html` is the exact-name search and 1-hop interactive view, using local `graph-detail-data.js` (keep beside HTML). No network or AI provider required.
- Graph now has 347053 nodes and 865738 stored edge records including curated wiki and DLTX evidence. Wiki nodes and DLTX directives are appended to existing communities; the visual map was regenerated. The old Graphify clustering-analysis sidecar describes the previous partition, not a fresh analysis of the newly appended wiki.
- For project queries use `& .\graphify-op22\graphify.ps1 query "<specific question>"`; this project wrapper selects the compact read-only `graphify-out/graph-query.json` (same nodes and edges, reduced auxiliary AST metadata) and raises the project graph byte limit when required. For editing/rebuilding, use the authoritative `graph.json` and the extraction/enrichment scripts, not the query copy.
