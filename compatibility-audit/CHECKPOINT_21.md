# Checkpoint 21 — server visual name

- [Runtime 21](../docs/RUNTIME_TEST_21_VISUAL_NAME.json): NPC `esc_stalker_corps1_0001` server and client names both `actors\neytral\stalker_neytral_6`; no previous get_visual_name error. 100 completed normal actor updates, zero DLTX errors. Probes restored (SHA-256). Stable gameplay not yet confirmed.
- Next P0: `death_manager:757 get_ini_lua_table` during `start_rotting`, 2 errors. Getter and counterpart `set_ini_lua_table` share spawn custom_data and cache. Original 1809a2c90 reads parsed INI sections into fresh two-level tables and uses lua_pushstring (null -> nil); 1809a2270 serializes string section, int/string key, bool true/false, float `%f`, string value. Binary constants `%i`, `%s`, `%f` verified in original PE. Real setter 1809a2b60 (4096-byte limit) restored in checkpoint 20. Native table patch compiling; save/load, readback and original actual consumer still need testing.
- Local repo/dev only; no Git history changes.
