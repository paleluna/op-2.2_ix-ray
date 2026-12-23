# Checkpoint 24 — 2000 completed actor updates

- [Runtime 24](../docs/RUNTIME_TEST_24_ADDON_STATE.json): five actual NPC getter calls returned valid raw zero flags. Previous missing `get_addon_state` absent. 2,000 completed ordinary actor updates, zero DLTX; probes restored by SHA-256. Nonzero flag cases and full gameplay remain untested.
- PDB LNK1201 recovered by preserving stale PDB and redoing LTCG; all five binary/PDB pairs checked. `run_dev_newgame_test.ps1 -StopOnFatal` now opt-in to stop a controlled test once exact `FATAL ERROR` log is observed and stack captured; default behavior unchanged. Dry run checked.
- Next P0: `bind_monster:418 is_empty_ruck` in periodic corpse cleanup (2 errors). Original 18077cd90 returns actual CInventoryOwner ruck vector size==0; cast failure logs and returns true. IX uses `m_ruck` in existing IterateRuck. Native read-only getter patched, runtime pending. No change to corpse cleanup rule.
- Local repo/dev only; no Git history changes.
