# Wave2 P0: stale LTCG object-field offsets, confirmed root cause

## Reproduction and tool evidence

- `.local/reports/runtime/wave2-events.log:845,849–850`: access violation reading `0x1`, `destroy_physics_shell +17` (PhysicsShell.cpp:259), CObject::H_SetParent (xr_object.cpp:454), virtual object attachment path before actor reinit. `.local/reports/runtime/wave2-clean-repro.log:841+` reproduces the same fault and stack without temporary observer. These two logs are distinct runs of the broken DLL.
- `.local/reports/build/20261223-144245-build.log:114`: **23508 of 232159 functions compiled (10.1%), remainder copied from previous compilation**. The first Wave2 incremental link reused stale LTCG intermediates.
- `.local/reports/build/20261223-145148-build.log:29–30`: `Previous IPDB not found, fall back to full compilation.` **All 232159 functions compiled**, no usable previous IPDB/IOBJ. Same source, root regenerated link cache; fresh `bin_ixray_wave2_full` DLL/PDB staged.
- Root confirmed fresh full-link actual game passed the former crash location, reached end synchronization, stable ongoing at reporting time. Final runtime acceptance/test summary pending; do not claim all callbacks tested yet.

## Exact layout proof (PDB dbghelp TypeInfo)

| Type / member | Prior working `bin_ixray_isartefact` | Broken Wave2 / intended new layout |
|---|---:|---:|
| `sizeof(CGameObject)` | 536 | 544 |
| `m_callbacks` | 456 | 456 |
| `m_callbacks_ex` | — | 464 |
| `sizeof(CPhysicsShellHolder)` | 584 | 592 |
| `b_sheduled` | 552 (0x228) | 560 (0x230) |
| `m_pPhysicsShell` | 560 (0x230) | 568 (0x238) |
| `sizeof(CPhysicItem)` | 600 | 608 |
| `sizeof(SHit)` | 80 | 88 |
| `sizeof(SBullet)` | 240 | 248 |

Raw MSF/TPI class records independently parsed from deployed PDBs (not just one dbghelp selected definition). Prior PDB: one full definition per type. Broken Wave2 incrementally retained TWO full definitions per type, old and new; full link retained only new definitions. Note old PDB record retention by itself is not proof of stale machine instructions.

| Type | Prior and retained old Wave2 | Wave2 new | Full link only |
|---|---|---|---|
| CGameObject | 0x8e9df size536 | 0xb4710 size544 | 0x8c030 size544 |
| CPhysicsShellHolder | 0x9416b size584 | 0xb472f size592 | 0x92e23 size592 |
| CPhysicItem | 0x91c75 size600 | 0xb4719 size608 | 0x8fdac size608 |
| SHit | 0x1ae9d size80 | 0xb459e size88 | 0x18838 size88 |
| SBullet | 0x23ccc size240 | 0xb45b0 size248 | 0x20a35 size248 |

## Exact machine-code smoking gun

Baseline and Wave2 *direct* CPhysicItem virtual attachment and CPhysicsShellHolder ctor already use correct offsets: base call at prior RVA 0x5921b4 `lea rcx,[rbx+230h]`; Wave2 and fresh full at 0x598364 `lea rcx,[rbx+238h]`; direct holder constructor prior c5d265 zeroes `[rbx+230h]`, Wave2/full c655a5 zeroes `[rbx+238h]`. So comparing only those functions would miss the problem.

Compare actual .text bytes broken Wave2 vs same-source full relink. `.text` size 20,931,584 in both; only **12 bytes** differ; `.rdata` 24 debug/link metadata bytes; `.data`, `.pdata`, `_RDATA`, `.rsrc`, `.reloc` identical. The text diffs are **old→new field displacements +8**. Crucial one, resolved using dbghelp SymFromAddrW:

- Virtual object subclass `CExplosiveRocket::OnH_B_Chield` RVA `0x1013ba0`, size 59, differing operand at `0x1013bcb` (+0x2b): broken bytes `48 8d 8b 30 02 00 00`, `LEA RCX,[RBX+0x230]`; fresh bytes `48 8d 8b 38 02 00 00`, `LEA RCX,[RBX+0x238]`, before tailcall to generic physics-shell cleanup.
- This exactly explains dereferencing address 0x1: new offset 0x230 is `b_sheduled` (bool), NOT the shell pointer. The stale code interpreted that object's boolean byte as a pointer. Fresh passes actual field at 0x238. No game behavior modifications needed; the defect was stale compiled object layout.
- Other differences also shifted +8: `CStalkerAnimationPair::play_global_animation` RVAs 0x2a6a96/0x2a6ae2/0x2a6aef/0x2a6afa; sight manager guard destructor 0x2a9030/0x2a9106; `CControlledActor::install` 0x9f041e/0x9f0449/0x9f04e8/0x9f050a. These prove this was not limited to one debug symbol.

## Isolation and prevention

Prior working vs broken Wave2 stage manifests differ in **only xrGame.dll and matching xrGame.pdb**; xrEngineCore, xrPhysics, xrCore, renderers and exe unchanged. Source scan of SHit/SBullet references all in xrGame. Concrete CGameObject/CPhysicsShellHolder class definitions/offset uses restricted to xrGame; other modules use stable forward declarations/interface pointers. New callback_ex getter is nonvirtual so no vtable slot shift. No evidence that unchanged cross-DLL interfaces caused this fault.

Factory audit: 187 MK_CLSID definitions, D_NVP/CL_GBOX distinct, no duplicates found. Separate pre-existing `object_factory_inline.h:58–75` lower_bound equality only checked under DEBUG; actual wrong class ID not established, do not mix changes for this issue.

After class layout change, require full LTCG compilation (fresh IPDB/IOBJ) and matching PDB; record linker log with all functions rebuilt, verify DLL staged hash. Runtime fresh game before probes. Use assembly/symbol comparison when critical layout regression suspected, not arbitrary gameplay modifications.

`callback-storage-one-pointer.patch` and hashes were prepared solely as conditional layout-preserving alternative. Source design: replace the old `CALLBACK_MAP*` slot with one pointer to heap `CALLBACK_STORAGE` containing normal and extended maps, drop second pointer, pointer size/alignment static_assert, no new virtual/data members. Expected old 536/560 during same-config rebuild; not compiled/tested. `git apply --check` passed. **Do not integrate now:** full-link fix addresses observed cause without modifying source behavior.

No staged evidence required executing a game or build by this subagent. Fresh full runtime observed and reported by root.
