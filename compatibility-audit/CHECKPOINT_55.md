# Checkpoint 55 - fresh IX-Ray gameplay compatibility, Wave7 verified

Latest built and exercised stage: `bin_ixray_wave7` (49 native patch groups). Two real runs passed: native/armor suite 163.1 seconds, exit 0, and inventory positive 42.3 seconds, natural exit 0. Both recorded 0 DLTX errors and no fatal fields. Actual UUID 1024 generated strings, hidden custom spin tree disposal x2, merged armor INI 227 sections (84 outfits, 82 visuals), belt-to-ruck item ID37383 with owner/condition unchanged. Not all metadata or visual click paths were exercised.

Fresh IX `.scop` create/load/resave, GBOX dirty/offline persistence, charger native CTime persistence, NVP equip/activation, article sidecar readback, original ALife after_objs hook are documented in prior checkpoints. Original bin not needed by verified standalone stage; original `.sav` import intentionally excluded.

P0 remaining: Wave7 dialogue answers scrollbar with absent atlas IDs caused exact zero-height tile and renderer vertex write overflow. Config atlas correction applied in DEV; native renderer protection candidate staged separately, needs Wave8 compile and real dialogue retest. See [exact crash evidence](WAVE7_FRAMELINE_P0_EVIDENCE.md). No claim of full campaign completion.

Wave8 source-only: four additional patch groups (r_vec3 exact arity, missing spawn ID sentinel, personal relation server ID, fake-death distance), 53 groups/88 source files hash-chain verified. Not yet compiled or runtime-tested. Config updates for scrollbar, inventory layout, anomaly persistence and timed input were deployed after Wave7 tests and not covered by those runs. Candidates for stricter renderer guard, ALife level name, and HUD remain local staging, not included in this checkpoint.

All 65 level resource sets structurally audited; audio and particle dependencies present. Real first quest sequence and level crossings still pending. No original installation changes, no game executables or saves included in repo.

Evidence: [native suite](../docs/RUNTIME_TEST_54_WAVE7_NATIVE_ARMOR_SUITE_VERIFIED.json), [inventory](../docs/RUNTIME_TEST_55_WAVE7_INVENTORY_POSITIVE_VERIFIED.json), [audio/particles](AUDIO_PARTICLE_RESOURCE_AUDIT.md), [level resources](ALL_LEVEL_RESOURCE_AUDIT.md).
