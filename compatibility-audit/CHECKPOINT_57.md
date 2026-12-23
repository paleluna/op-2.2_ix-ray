# Checkpoint 57 - Wave8 real gameplay/API validation

PR #2 merged into main (49a70ec); work continues on local `feat/op22-wave8-gameplay-validation`, not pushed. Wave8 56 native patch groups /89 source files exact chain verified; full fresh MSVC LTCG compiled 233898 functions, PE/PDB matched including actual xrUI. Stage `bin_ixray_wave8` 58 exact files. Original engine remains untouched.

## Real runtime
- [Test 56](../docs/RUNTIME_TEST_56_WAVE8_NATIVE_SUITE_VERIFIED.json): 163.2 seconds, exit 0 with no fatal, DLTX, callback or Lua runtime errors. Original r_vec3 explicit placeholder unchanged, both overloads consume exactly 12 bytes, sentinel byte/EOF/cursor correct. UUID (1024 actual strings), read-only metadata, owned custom spin UI, merged armor INI (227 sections/84 outfits/82 visuals) passed again. Positive ammo/active dialogue and physical UI input pending.
- [Test 57](../docs/RUNTIME_TEST_57_WAVE8_WORLD_HELPERS_VERIFIED.json): true/false actual spawn ID with sentinel 65535, actual alife level name/wrapped ID/absent nil/0 invalid literal, exact live and 3 naturally dead entity death times. Expected missing-level diagnostic `[LUA] Error: 66` from original stack printer; no fatal and clean natural exit. Actor binder exact restored after each test.

## Next
Prior dialogue-answer scrollbar P0 is diagnosed, exact atlas correction applied and renderer preflight compiled, synthetic actual-crash geometry PASS. Real long-dialogue visible test pending, not full UI claim. Isolated timer pending-persistence create/load ongoing; no actual save proof yet. All 6587 original OGF paths and expected v4 header/size confirmed, no arbitrary model substitution. Fresh campaign remains incomplete; no old OP save import required.
