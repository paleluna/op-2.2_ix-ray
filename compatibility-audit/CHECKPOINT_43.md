# Checkpoint 43 — stale LTCG regression resolved

Same 34-patch source, fresh xrGame full LTCG (no old IOBJ/IPDB). Previous incremental PDB retained old and new object layouts; exact machine-code difference showed old physics member offset 0x230 passed instead of new 0x238, causing read address 0x1. Fresh link changed that instruction and other stale offsets. [Evidence](WAVE2_INCREMENTAL_ABI_EVIDENCE.md). No gameplay source change needed. New `-FreshGameLink` build tool archives only exact generated DLL/PDB/IOBJ/IPDB before link.

Actual clean new-game run reached synchronization, continued to controlled 160s timeout, clean exit0, no Lua errors, no DLTX errors, all 4 missing callback warnings gone. [Test 43](../docs/RUNTIME_TEST_43_WAVE2_FULL_LINK_CLEAN.json). Actual callback behavior still being tested. Previous binary preserved separately.

Wave3 source now 37 verified native patch groups, 56 distinct source files; combined small API aliases, full legacy NVP Lua API, save metadata SII and separate `.scop` UI candidate. Independent in-memory Lua/UI/XML and metadata model tests passed. Full link build in progress; gamedata UI patch not applied until successful matching build. All five agents doing isolated work.
