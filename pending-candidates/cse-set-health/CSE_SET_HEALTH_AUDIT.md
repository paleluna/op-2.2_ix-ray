# Wave12 candidate: absolute server-side creature health (CSE set_health)

Status: exact isolated candidate, not deployed to live source/game; static SHA/patch replay passed. Runtime/native compile still required.

## Genuine mismatch
- Current `src/xrServerEntities/xrServer_Objects_ALife_Monsters_script3.cpp:78` binds `health` getter and `alive` only; no `set_health` export in class hierarchy. Native `xrServer_Objects_ALife_Monsters.cpp:1184-1188` has a real public `CSE_ALifeCreatureAbstract::set_health(float)` writing `fHealth` with VERIFY against positive health when `get_killer_id()!=u16(-1)`. Public header lines 213-219 exposes get_health/get_killer_id/set_health/g_Alive. Fresh creature initializes health=1 and killer=-1 in .cpp:989-1008.
- Original OP 2.2 native decompile `bin_decompiled/modules/xrGame.dll/pseudocode.c` around 1271532-1271533 registers `set_health` on CSE and points `FUN_1809d8a6c` (1270309-1270324): negative or unordered input => 0, upper clamp constant `DAT_180c52cb0`; writes absolute float at +0x144. Verified exact original read-only xrGame.dll RVA 0xc52cb0, file offset 0xc512b0, bytes `00 00 80 3f`, float 1.0. No online damage delta or hit event.
- Concrete unguarded real Lua callsites in `gamedata/scripts`:
  - `akill/grom_poison.script:4`: fresh project `create("grom_npc",...)`: `obj:set_health(0.1)` then assign story ID.
  - `buusty_dialog.script:1618`: fresh `prigorshnya_zl` creature: `obj:set_health(0.1)`.
  - `buusty_dialog.script:6827`: offline `dshor_leila`: direct `set_health(0)`; online branch uses ordinary kill. These are definite quest blockers, not claimed first cave blockers.

## Candidate policy
Narrow CSE export only, preserves all existing getter/other APIs and packet layout. Original [0,1] clamp, zero allowed. Call real native setter only; do not directly mutate `fHealth`, do not reset killer or fake Lua state, no online kill event. Positive input to a dead CSE (health <=0 or non-sentinel killer) explicitly refuses resurrection with diagnostic; original wrapper directly wrote field, so this is deliberately stricter for IX-Ray invariant and all real callsites above remain valid. No change to native setter or other engine callers.

## Proof and deployment
`python -B test_cse_set_health.py --repo "C:\2. Git\op-2.2_ix-ray"` verifies exact source commit, source SHA, patch SHA, exact replay result, one specific export/native call and dead guard; passed. Optional `--compile` compiles actual extracted wrapper + actual native setter in isolated mock CSE harness: 12 clamp cases incl NaN/inf/-0, positive quest writes, zero offline quest write, dead and killer refusal, null safe. Run only outside active engine build/game slot. To integrate after other Wave11 proof, register this change as one patch-chain group and use `tools/deploy_native_exact_patch.py --patch <patch> --manifest <manifest> --verify` then `--apply`; rerun complete chain verification and actual native build with newly produced PE/PDB. Runtime test on disposable actor-created/offline test entities after native intro is complete: `health()` exact before/after 0.1, 0, >1 clamp, <0 clamp, no resurrection, ensure cleanup of disposable objects, graph/real original game untouched. Actual grom/prigorshnya/leila quest routes remain separately required.
