# Checkpoint 22 — INI table pair

- [Runtime 22](../docs/RUNTIME_TEST_22_INI_TABLE.json): real offline entity round-trip passed, new table per call, nil valueless item, numeric/bool converted to original strings, numeric key, cache update and clearing. Four real NPC getters returned tables, 100 completed normal actor updates, zero DLTX. Probes restored by hashes. Save/load, long-string and invalid-input boundaries still require separate testing.
- Next P0: `death_manager:379 full_unload_weapon(false)` in virtual NPC inventory drop processing, 2 errors. Original registration 1805d9830, wrapper 1805dc5c0, implementation 1805d3dd0, uses original virtual inventory behavior with both item banks and restores original mode. IX has existing equivalent operations but no exported full method; local native compatibility patch compiling. No gameplay weapon mechanics altered.
- Local repo/dev only; no Git history changes.
