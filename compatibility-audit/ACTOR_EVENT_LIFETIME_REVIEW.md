# Lifetime and test installer review

## C++ ownership audit

Searched `.cpp`, `.h`, `.hpp`, `.inl`, `.cxx`, `.c` across current IX-Ray `src`: 111 files use `SHit` or `SBullet`, all under `src/xrGame`; none outside the game module. In files containing these types, searched `memcpy`, `memmove`, `memset`, `ZeroMemory`, `CopyMemory`, `FillMemory`, `Rtl*Memory`, `xr_mem*`, type-sized copies, reinterpret casts, triviality traits. Found only unrelated `ZeroMemory` uses in `game_cl_base_weapon_usage_statistic.cpp:79,304–308,422–425` (statistic scalar arrays/baskets); no raw copy/reset of SHit/SBullet. This excludes unknown binary third-party add-ons, not an absolute proof of all indirect operations.

| Lifetime boundary | Source evidence |
|---|---|
| `shared_str` owns a reference | `xrCore/shared_string.h`: default ctor null, copy ctor initializes then `_set`, `_set(shared_str const&)` increments incoming atomic reference before dropping old; self-assignment safe; destructor drops reference. `str_value.dwReference` is atomic. |
| Container relocation | `xrCore/_stl_extensions.h:71` `xr_vector=std::vector<T,xalloc<T>>`; allocator uses `xr_alloc`, placement construction / allocator_traits fallback, explicit destructor at :45. `SBullet` already non-trivial (`xr_vector` field and ref_sound), so relocation invokes legal copy/move semantics, not raw bitcopy. `Level_Bullet_Manager.h:112,144,162–164` has vector of SBullet and vector of event objects containing SBullet. |
| Event creation | `Level_Bullet_Manager.cpp:431` emplace default SBullet, `:437` Init, `:1752–1755` emplace event, `E.bullet = *bullet` copies owned metadata. No retained borrowed cartridge string pointer. |
| Event teardown | `Level_Bullet_Manager.cpp:176–203`: process event, assign back element, pop, then clear events; self-assignment safe for shared_str. `:287–300`, `:403–409` ctor reserve/clear and teardown use vector/destructor, not raw memory. |
| Hit storage and copy | `CharacterPhysicsSupport.cpp:136,399,1139–1140,1229` SHit default reset, copy assignment, synchronous reuse; `PHDestroyable.cpp:378` `m_fatal_hit=hit`; ordinary stack copies `BastArtifact.cpp:211`, `BlackGraviArtifact.cpp:121`, `Car.cpp:788`, `entity_alive.cpp:326`, etc. No raw-copy path discovered. |
| Hit wire | Candidate reads/writes string field with `NET_Packet::r_stringZ(shared_str&)` / `w_stringZ`, not memory representation or pointer. `SHit` reset assigns nullptr only after default construction. Packet relay trailing SenderID verified separately. |
| Lua call lifetime | `GameObject.cpp` owns local HDS plus local owning bone_name through callback. `xrScripts/script_callback_ex.h:169–226`, direct variadic functor invocation with available binder object, no queued dispatch. Both C strings live through the synchronous invocation. |

`shared_str` cleanup is an existing engine-wide consideration: `str_container_impl::clean` at `xrCore/shared_string.cpp:56–77` under lock frees entries only when reference count is zero. `Memory.mem_compact()` at xrMemory.cpp:88 invokes clean, with caller sites `xrEngine/Device_destroy.cpp:118` and `xrGame/console_commands.cpp:210` among others. This review does not certify existing engine intern-container concurrency globally. Candidate holds owning references in containers and does not add borrowed metadata pointers or change `shared_str` implementation. No candidate-specific lifetime blocker found; no source changes needed for this audit. Ensure full rebuild of xrGame; sizeof types changes, external old binary ABI not guaranteed. Runtime coverage of container growth/clear and level transitions still needed.

## Existing `tests/info_disable_runtime_probe.py` review

Verified fixture in `tests/fixtures/op22_info_disable_probe.script` exactly matched staged fixture SHA256 `7f79829f7d7d6356dd18f7d005140f22384f61e44af0732a6bf82dbef0e98c77` at review time.

`info-disable-installer-review.py` runs actual installer function and the existing actual atomic/sha helpers against three tiny synthetic dev trees created **only in staging**. Verified:

- PASS apply/restore yields exact original byte content and removes temporary module.
- PASS an occupied binder anchor rejects apply without touching synthetic XML/binder source.
- FINDING current restore checks and writes sequentially: modified binder causes restore to stop **after restoring XML**; temporary module remains. Fix recommended: prevalidate all source hashes, backup hashes and module hash first, collect restore plan, then restore files and unlink module. Consider storing/validating `game_root` in metadata for future runs. The test deliberately retains synthetic case trees under staging as evidence.

Read-only current dev binder check showed another temporary `__op22_p_count` probe inserted from line ~385 before `end` after the `amk.oau_reason=""` marker (~383). Thus the installer anchor does not currently match; don't run two competing temporary probes at once. Restore other probe first.

No game/build launched, no live source/tracked files changed by this agent during audit.
