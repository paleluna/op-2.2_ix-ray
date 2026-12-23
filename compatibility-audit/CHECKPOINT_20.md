# Checkpoint 20 — engine spawn INI setter

- [Runtime 20](../docs/RUNTIME_TEST_20_INI_STRING.json): real offline entity readback, cache rebuild, exact 4096-byte acceptance, 4097-byte rejection preserving data, empty string clearing, real `rat_normal` respawn custom_data verified. The over-limit diagnostic is intentional. Probe files restored by SHA-256.
- First update completed, 100 normal update entries recorded (not 100 completed), zero DLTX errors. All three high-frequency original API gaps (assign_story_id, add_shape, set_ini_lua_string) have now been observed and restored. More semantic testing including INI save/load remains.
- New P0: `death_manager.script:434`, server `cse_alife_dynamic_object_visual::get_visual_name`, 2 Lua errors. Graphify points to owner mismatch; original binding 1809b3ee8, thunk 1803d9210, impl 1809aee90 reads actual server visual shared string. Existing IX `CSE_Visual::get_visual()` is equivalent. Native getter patch compiling; client `game_object` untouched.
- Local repo and dev only. No commit/push/PR.
