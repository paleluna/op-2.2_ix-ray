# CSE-only Exo battery packets (isolated candidate)

Status: five-file patch; no client or gameplay change, no live source write, no actual IX compile/link or game run. **Do not deploy alone.** CSE UPDATE has one real battery charge byte; current CExoOutfit inherits base net_Export/import without it. Client lifecycle and protocol must be coordinated; no dummy byte or fake charge. See EXO_CHARGE_ABI_AUDIT.md.

## Exact evidence

Original CSE_ALifeItemExoOutfit derived from CSE_ALifeItemCustomOutfit, member offsets actual +0x1f8 shared_str/+0x200 float in OP original ABI (adjusted secondary this offsets +0x1e8/+0x1f0), default empty/0.0 (ctor 0x1809c0470). STATE_Write 1809ba570 base then sz,q8; STATE_Read 1809ba5e0 >123 only; UPDATE_Write 1809ba3c0 base+q8; UPDATE_Read 1809ba410 <124 only if bytes left, otherwise >=124 required. Original registration around pseudocode 1261190; OP m_netpk.script:2950–2962 exact schema. This patch changes only server class/state/export/factory; ordinary base class code unchanged. No global spawn format bump, no client adaptation.

Original actual placed outfit_lethalspeed_exo_m2 (instance jup_outfit_1) packet:
- all.spawn binary SHA 6e6d87ebb7ec252f484a779dac6cbf4a953fa64fd57f3321280149a635eca5ae;
- 0xae0f5 exact packet; 145 bytes, flags0x21, version118, script7, state header 60 incl u16 so payload58. Ends at 0xae186 after inherited ordinary condition 1.0.
- next separate chunk id1 len6, UPDATE packet length4 `00 00 00 ff` (M_UPDATE=0, inventory sync mask0, outfit condition FF), no battery byte. Extracted by independent executable Python parser `verify_legacy_exo_record.py`, tested PASS. `legacy_exo_fixture_bytes.h` contains only the relevant short record arrays; hashes in JSON.
- `CServerEntityWrapper::load` src/xrGame/server_entity_wrapper.cpp:54–87 reads distinct length-delimited spawn/update buffers, so optional legacy update EOF is valid. `CALifeSimulatorBase::create` :192–206 writes current Spawn_Write and current UPDATE_Write from old template to new live object; current Spawn_Write always writes version135/A in xrServer_Object_Base.cpp:209–222. Dynamic creation sets UseCurrentSpawnFormat at alife_simulator_base.cpp:102. Thus actual old template stays version118 and live clone reads fresh packet135 including battery tail.
- Saved IX objects similarly separate length-delimited spawn/update buffers (alife_object_registry.cpp:31–46,96–125). Older test .scop with version135 but old generic outfit CSE no tail deliberately **not supported**; use fresh current IX save. No original OP save import required. State validation catches missing/truncated tail and NUL crossing state bounds. Native Spawn_Read size includes u16 at xrServer_Object_Base.cpp:247–254,361–367; OP m_netpk:1265–1266 sets size=packet w_tell including two-byte marker and reader at2, same convention. Binary normal state end checked before r_stringZ; stream-backed ini path follows existing API. Old native binary version<124 preserves original no-state-tail behavior; UPDATE EOF optional.
- Live xrServer::Process_update shared packet per entity size :3515–3553; current version required tail, outer size check. Client real charge protocol must be implemented in same deployment; no per-entity shared-packet unconditional optional read for current version. Old static graph load/update branch uses separate documented packet. No new support for obsolete unframed old dev packets.

## Candidate files

`src/xrServerEntities/xrServer_Objects_ALife_Items.h/.cpp`, `xrServer_Objects_ALife_Items_script2.cpp`, `script_engine_export.cpp`, `object_factory_register.cpp`. Exact working preimage and after SHA256 in `sha256.json`; unified diff SHA256 abd9fc0eb3eb481c68d2e2096444b8eea4db515b55b3e2ed86cc1cab8b38d1d5. `git apply --check --whitespace=nowarn` exited0. No live edits. Do not copy entire candidate folder over source. Apply diff after reconciling agents' changes.

## Independent tests performed

1. Python exact all.spawn parser: PASS actual legacy packet, offsets, version118, state/update lengths no battery tail. Original file read-only. Source fixture bytes and hashes reproducible.
2. MSVC 14.44 x64 C++17 `/EHsc /W4 /WX /O2` isolated test executable compiled under a unique temporary directory; visible output:
   `EXO_CSE_LOGIC PASS: original v118 no tail, optional legacy UPDATE, current 124/135 roundtrip 0/middle/1, empty state, base condition, exact cursor, malformed/obsolete rejection`; exit0.
   `exo_cse_logic_fixture.cpp` uses exact method text from candidate in `methods_from_candidate.inc` with minimal independent packet/base stubs (not real IX inheritance/link). It verifies actual tail operations, NUL bound, q8 0/middle/1, old optional update, inherited byte prefix and separate condition. Tests malformed/legacy135 no-tail rejection rather than swallowing corruption. This does **not** claim full engine ABI compilation.
3. `exo_cse_native_fixture.cpp` is an explicit real IX CSE fixture for later compile/link and invocation only after config/factory initialization. Runs detached actual typed F_entity_Create objects (not registered in A-Life; no items/quests/saves mutated) and uses actual old M_SPAWN/UPDATE, old-to-current clone, current state/update roundtrip and ordinary factory class distinction. `OP22 EXO_CSE_NATIVE PASS` only if all assertions pass. Not executed here, only staged. Real full build, runtime invocation, future client sync and legitimate equipment transfer/save/load remain required.

Do not claim compatibility solely from the isolated logic fixture. Full client/state persistence and movement/UI tests still required as described in ABI audit.
