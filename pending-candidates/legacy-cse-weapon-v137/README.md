# Paired native v137 game-item CSE schema correction

**Status: source-only portable Lua patch, exact standalone actual v137 save specimen/DLL proof PASS. Native gameplay not tested; no source/live/gamedata/save edits, no original saves or combat simulation.** Patch `a12333bf74eab5f14f28ca9045ac65f888bf6dc6744255f7bd4a34a6cb498c7c` transforms exact live `m_netpk.script` 81d29909... -> `870e34947daaf1b3a1b87b29362285c2a11e85405814789a937139192f42959d`. Manifest `A57158666BE1B905113488B781A5DD456C9CAA99CF8BB676EA62EA111E90AB4C`; `ACTUAL_NATIVE_V137_WEAPON_CODEC_VERIFIED.json` `54f94d6f538c03ccc8b48f1fd6c7e2efeea529476dae676441bf272e9bbdbdb6` and verifier `2f285895a57d5ead84a52b794ecd5bb1886d5f8c460dd91e6fc0754bcfa1821a`. Separate caller behavior fix, not part of this codec, in `../legacy-cse-addon-mirror/`.

## Exact active incompatibility

- Current live matched Lua `m_netpk:3046+` still interprets the original old native game item suffix. Original existing decompilation SHA5925245a... proves base old STATE `FUN_1809bcd60` / reader FUN_1809bce60 has two u16 then three u8, UPDATE `FUN_1809bcf50`/reader FUN_1809bd0a0 q8,flags,u16, four u8. Original WGL update prefix FUN_1809bbe30/reader FUN_1809bbea0 writes one mode byte before base; original STATE FUN_1809bbdc0/reader FUN_1809bbdf0 forwards magazined state. Old original native and current paired wire must not be conflated.
- Actual current native `src/xrServerEntities/xrServer_Objects_ALife_Items.cpp:742–837` emits expanded fixed suffix after the already corrected v137 inventory base; canonical current native standalone STATE and UPDATE are each 19 bytes. Zero-based offsets relative to that suffix, **not complete M_SPAWN/M_UPDATE**:

| Field | STATE | UPDATE |
|---|---:|---:|
| existing current or condition/flags | 0–1 | 0–1 |
| primary count | 2–3 | 2–3 |
| second count | 4–5 | 4–5 |
| game item state | 6 | 8 |
| addon flags | 7 | 6 |
| item payload type | 8 | 7 |
| reserved byte / zoom flag | 9 | 9 |
| misfire byte | 10 | 10 |
| runtime zoom value | 11–14 | 11–14 |
| scope index | 15 | 15 |
| chamber state type | 16 | 16 |
| chamber count | 17–18 | 17–18 |

- Native magazined subclass `:1019–1032` has no extra STATE, appends one u8 fire mode UPDATE. WGL `:1058–1074` adds one mode byte **after** base STATE and **before** base UPDATE; preserve exact order in actual Lua custom _read/_write. Shotgun `:943–960` appends one u8-count, then that many u8 values after magazined UPDATE; no extra STATE. Auto shotgun `:983–994` has no additional fields. Original se_item.script wrappers simply call base constructors; actual native class mapping proven via exact `m_netpk.ltx`, `defines.ltx`, inherited config sections and factory SHA in verifier. Original `co_props` (client-data mode0) is untouched; script_server_object_version remains 7.
- Actual authored active path: `_g.script:82` instantiates `m_netpk.c_net_packet`, `rx_ai:80/113` dispatches `rx_addons.update` and `.npc_update`, `misc/rx_addons.ltx` exact SHA09952e7c... `enabled=true`. `rx_addons:358–364` reads real `data.addon_flags` then compares and schedules conversion; `:111–118` serializes cloned item state. Old Lua reads addon at suffix offset5 (second-count high byte), not actual addon offset7. Therefore this is an active compatibility issue, not a dormant alias or a full gameplay claim.

## Actual read-only evidence and version boundary

- Immutable isolated actual report93 native fresh IX v137 quicksave SHA5f0bb4... with 32,844 canonical entries. Decode verified LZO only in memory. 414 exact selected game-item records across nine authored sections and four actual variants. Old Lua wrong semantic addon reads 42, including 40/148 `wpn_ak74`, 2/28 `wpn_l85`. Sample ID435 (parent431): STATE SHA b2895744d47b0e51588237466d38c8fe98da8fd208c69987af80c94f384062d7, actual current suffix hex `00001e0000000002000000000000000000000000` (base19+WGL suffix1), old reads 0 from offset5; correct 2 at offset7. Actual actor-owned ID39450 `wpn_pm` also proves native item-state3 vs old Lua0. Full evidence JSON contains 42 mismatch samples and this one state control, no raw saves copied.
- `verify_weapon_v137.py`: extract actual old/candidate schema and primitives, actual native Wave15 Lua DLL, bounded packet mock; preserve exact already-audited inventory base bytes as opaque via stand-in and verify every affected class suffix and position in full packet. All **414** genuine specimens exact STATE+UPDATE and independent STATE-only / UPDATE-only roundtrip, native semantic flag values, four actual unaffected torch/PDA/bread/ammo class controls unchanged. Additional **30** synthetic mode/field/byte-change tests including nonzero independent values, nonzero shotgun vector, inherited auto-shotgun, WGL prefix/suffix, exact original mode0 client parity. Independent STATE edit does not mutate UPDATE; no global mirroring. No linked game/native callback claimed. Native wire version explicitly gated at verification by source `SPAWN_VERSION` 137, exact current native writer/class sources and each decoded record ver137; exact paired schema pre/post and native DLL identities. No new native version property exported; do not infer native wire version from script version7. Apply only with already paired v137 engine/data; do not mix with old binaries or import original OP saves.

Reproduce from current unchanged preimage (no writes unless optional evidence output to a new file): `python -B verify_weapon_v137.py --repo <repo> --game-root <DEV>`.

## Future native acceptance (root-exclusive, not run)

1. Exact paired native v137 stage / source hash and current candidate replay; fresh isolated aliases with original pause maintained, no production or original OP saves. Prefer a genuinely safe ordinary checkpoint, no combat, user input, health setter or teleport; report93 nearby-hostile may support a bounded read-only observation only when separately authorized by root and strict safety conditions hold. Never weaken the existing safety gate just to write a test.
2. Read-only actual native CSE `STATE_Write`/`UPDATE_Write` for separately bounded existing owned game-item examples by exact section, actual mapped native class, and registry ID. Independently parse real raw suffix and compare actual `m_netpk:get()` fields/variant offset; native read-only does not imply any item repair or quest progress. Report exact absence, missing fixture or guard as inconclusive. Keep original untouched.
3. If an independently approved safe isolated disposable item-state test is available, use actual native typed item ownership and only same-callback scoped STATE/UPDATE byte roundtrip under root coordination, never combat, never alter existing quest/production items. Snapshot exact native state and update, verify full no-op identity; if one requested original clone conversion flag is tested, use separate caller candidate and prove both native flag views and original clone ownership, all other packet fields unchanged. Scope no-op and deliberately modified fields independently. A real fresh IX save/reload of isolated output only after explicit root approval; no old OP save migration claim. Roll back only fixture-local temporary changes and verify final live hashes.
