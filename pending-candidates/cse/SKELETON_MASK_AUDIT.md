# Narrow PH skeleton packet correction (candidate only; not deployed)

Current prerequisite: combined native CSE m_netpk SHA `c9bdc3bdd37c169ecfaf068a0e5067605904956a28aa71ddc89b30c88be007ca` (actual cse02 Wave10 runtime proven). Do NOT mix this candidate with its earlier trader/inventory/monster patch or the pending Exo class-specific delta.

## Native evidence

- `src/xrServerEntities/xrServer_Objects.cpp:231-259` writes startup animation stringZ, flags u8, source_id u16, then saved bones when `flSavedData` is set. `m_netpk` already tests flag4.
- `src/xrServerEntities/PHNetState.cpp:208-251` writes low mask u64, root u16, two vec3 bounds, count u16, **second native u64 mask immediately after count only when count>64**, then each bone. Reader has same order. For <=64 high defaults to all visible but is not on the wire.
- `PHNetState.cpp:162-181` compressed per-bone record is 3 position q8 + 4 quaternion q8 + enabled u8. Existing Lua preserves q8 bytes but writes disabled `false` as default `true` using `bone[prop.name] or prop.default or 0`.
- Old Lua `_read_st_props` starts iterating bones immediately after count (actual 8-byte shift for >64). Candidate preserves mask as an 8-element `bones_mask_ex` byte array, rather than a Lua double that loses u64 precision; `_write_st_props` restores that exact field and rejects missing high mask. Nil-only bone defaults preserve explicit false. No other class, mode0 or C++ changes. No change to native saves or map template readers.
- Direct noncomment scan of actual DEV other Lua scripts found only `fly_island.script:571` and `test.script:766` setting skeleton_flags=1, and an unrelated aem_lights raw debug reader. No direct consumers of `bones_count`, `bones_mask`, or per-bone typed fields found outside m_netpk; this is static evidence, not proof no dynamically indexed consumer. Packet mutation callers in `bind_stalker`, `bind_monster`, and `bind_physic_object` still need real exact lifecycle tests.

## Reproducible verification

Files `m_netpk-skeleton-mask-on-combined.patch` SHA `78da8f30295e8eddf2afa2552202f41840e186b61f6452ab4a0630b1ea566a8d`, `SKELETON_MASK_MANIFEST.json` SHA `37a5535432e69e461ecde3465d563c5b0e31d92fad674a0b68e428ac0831eec1`, `test_skeleton_mask.py` SHA `fde6877d53ff034e94bada85141ae712873b80be7d4d9901a309e3794ab561b4`.

```powershell
python -B test_skeleton_mask.py "$dev\gamedata\scripts\m_netpk.script" "$dev\bin_ixray_wave10\lua51.dll"
```

This reconstructs the candidate in memory via exact patch replay, asserts before/after hashes (`c46a0ce1b9b288742053ac673700fbe2c19a22a8aac99d0ced910dc796c76983`), checks full real candidate Lua syntax with actual Wave10 lua51.dll, and executes extracted actual old/new Lua schema methods against exact synthetic little-endian fixture records. Proven old 8-byte gap and bool-false-loss; new exact flags-absent, count0/1/64/65/128, low/high mask raw bytes, each bone byte, next sentinel and byte-exact roundtrip; refuses missing high mask. This is **synthetic wire evidence only**, not a native entity runtime claim.

## Pending actual runtime

Search retained runtime logs for `SPHBonesData::net_Save`/`net_Load` >64 marker: no match when checked after cse02. No urgency to create artificial dead quest NPCs. Gather an isolated fresh-campaign naturally dead actor/NPC or benign saved physics object, check actual native STATE source class and flags, require >64 actual bone count and matching low/high masks and following scalar fields; no `STATE_Read`/`UPDATE_Read` on existing or quest NPCs. Separate controlled disposable entity only for subsequent mutation/roundtrip after candidate read proof; preserve original `.scop` and native gameplay. If an actual >64 specimen isn't available, report runtime untested and retain as pending rather than merging blindly. A separate >64 read-only probe can coordinate with natural lifecycle and early quest progression.
