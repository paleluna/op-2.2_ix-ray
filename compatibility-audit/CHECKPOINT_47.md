# Checkpoint 46–47 — actual tiny DDS/keyboard and NVP equip

Wave4 41 groups, full linker, clean 160-second new-game test: no Lua/DLTX/fatal errors. Native keyboard export maps known current IDs and unbound/invalid to nil; passive input was not observed, so actual callback pass pending. Both genuine 1×1 DXT5 assets were accepted in DX9 via native fallback, GPU upload logs show exact original RGBA 129,127,129,255. Existing DDS unchanged. [Proof](../docs/RUNTIME_TEST_46_WAVE4_TINY_BC_KEYBOARD_VERIFIED.json).

Actual wave3 NVP equip probe created nv_bad ID39206 in original slot13, disabled gate rejected activation as intended, then actual activation hit `nv_tunnel` XML missing. Original has no such asset/overlay; legacy PPE should bypass IX-only tunnel mask. Narrow wave5 fix integrated, retest required. [Proof](../docs/RUNTIME_TEST_47_NVP_EQUIP_BLOCKED.json).

46 exact original detail assets (16,260,176 bytes) were copied read-only from original archive `gamedata.dbz_hd_2` into absent DEV paths only. CRC/SHA and original archive offsets verified; no overwrites. [Manifest](ORIGINAL_HD_DETAIL_RESTORE_MANIFEST.json), [Evidence](ORIGINAL_HD_DETAIL_RESTORE_EVIDENCE.md). Next real game test checks warning delta and new save metadata.

Wave5 45 groups/68 source files, exact PNV mask correction, r_vec3 OP explicit signature, narrow inventory RUCK/iterators/slot clear, Unicode-safe new IX autosave archive; full build underway. C temporary storage unchanged at user's instruction; partial cancelled D copy had 0 files. Main installation unchanged.
