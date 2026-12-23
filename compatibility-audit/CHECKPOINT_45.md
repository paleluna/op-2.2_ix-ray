# Checkpoint 45 — Wave3 actual D_NVP and scope

Actual wave3 on confirmed 37 native patch groups: 200s new game clean exit0, no Lua/DLTX/fatal errors. Four real portable PNV sections created with server/client `device_nvp`, `is_pnv=true`: nv_bad, nv_good, nv_bast, device_nvp_kat_eye. Every original slot ID and PNV state unchanged. [Proof](../docs/RUNTIME_TEST_45_WAVE3_NVP_SPAWN_VERIFIED.json). Equip/active effect test underway.

Save UI compatibility amended to allow unknown dev_mode on prior IX test builds, independently Lua-model tested and applied hash-guarded to DEV only (three files, backup retained). [Deployment proof](../docs/SAVE_UI_DEPLOYMENT_VERIFIED.json). No save files changed. Actual new IX `.scop` metadata test pending.

Wave4 41 verified groups / 63 source files, exact GUID, custom spin control, singular actor visibility (legitimate cave gate), tiny DXT input fallback; full game link building. Old OP `.sav` import explicitly excluded by user. [Acceptance scope](PORT_ACCEPTANCE_SCOPE.md). Current real process check: 26 loaded stage DLL/exe modules, 0 original bin modules. Main game remains untouched.
