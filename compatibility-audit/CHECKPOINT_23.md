# Checkpoint 23 — actual NPC loot callback

- [Runtime 23](../docs/RUNTIME_TEST_23_NPC_LOOT.json): actual NPC loot callback returned, prior `full_unload_weapon` missing method absent. 100 completed normal actor updates, zero DLTX; probes restored by SHA-256. Alternate option and both banks not separately validated.
- Next P0: `rx_utils:328 get_addon_state`, four occurrences from actual NPC AI evaluator. Original 1805dc4f0 reads actual stored byte (nonowner logs and zero). IX `GetAddonsState()` matches original raw value; original caller explicitly adds permanent flags. Existing enum matches caller masks 1/2/4. Native read-only getter patched. Initial link LNK1201 writing PDB; disk free, stale PDB preserved and rebuilding.
- Local repo/dev only; no Git history changes.
