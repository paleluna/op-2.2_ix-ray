# Original OP detail texture dependency repair (staging-only)

The runtime repeated 14 missing-detail-texture and 100 missing-detail-bump warnings in is-artefact-new-game.log. Exact original asset absence in DEV, not an inferred renderer defect, explains most. This candidate contains only bytes that were present in the user's unchanged original installed game and absent from the disposable DEV game. No live edits, no renderer patch, and no fabricated assets.

## Evidence

- Original archive index metadata decoded with the existing IX algorithm (LocatorAPI.cpp:150-208, 228-320; xrCore/Crypto/trivial_encryptor.cpp; compression/lzss/LzHuf.cpp). Read only chunk headers and bounded compressed directory chunks, not whole archives. All 31 original archive indices decoded by RU key. Validated metadata record sizes and file offsets against source archive size.
- Exact original file offsets, real size, source CRC32, and complete SHA256 are in manifest.json. Files extracted only where size_real==size_compr; CRC32 checked against archive record, DDS header signature/size and THM chunk bounds checked. Staged 46 files totaling 16,260,176 bytes. These are currently absent from DEV; the nine preexisting base DDS matched original HD byte-for-byte, also identical to base archive entries.
- Source is original gamedata.dbz_hd_2. Original xrCore.dll decompiled CLocatorAPI::ProcessOne (pseudocode.c:43328-43334) matches extension prefix ".db" and calls ProcessArchive automatically; it encompasses ".dbz_hd_*". ProcessArchive opens named file itself and uses common archive parsing (43508-43525, 43603-43625). Original installed package includes all five HD archives at root; no game run was performed to independently observe current mounts. Pre-existing original logs did not contain explicit archive names. Unique exact dependency matches from this installed archive, with identical base DDS, make this a conservative restoration rather than a replacement or design change.

| Source material THM (identical original base archive + DEV) | Actual THM detail name | LTX fallback detail | Runtime count of missing detail bump for that target family |
|---|---|---|---:|
| mtl_stena_ch_04 (SHA c6210df3741bec5e...) | detail_metall_01 | detail_metall_det2 (416) | 18 |
| mtl_rja_iov_01 (56f81721986d1550...) | detail_metall_02 | detail_metall_det2 (394) | 25 |
| mtl_walls1 (7f7ed14ffc3962e5...) | detail_metall_02 | detail_metall_det2 (471) | shared above |
| mtl_set_iov (d8d98a404913e995...) | detail_metall_08 | detail_metall_det2 (408) | 21 |
| mtl_arm_2 (04a642a0ccb23d17...) | detail_metall_08_u | detail_metall_det2_u (252) | 12 |
| ston_wallshuba2_iov (2068e7a1eeb63c07...) | detail_beton_0901_b (absent DDS) | detail_beton_det4 (996) | 2 missing detail |

Original XR_3DA.exe FUN_1400c6b30 invokes LTX load (FUN_1400c6460), then THM load (FUN_1400c5d10); THM overwrites association only with nonempty detail name and flDiffuseDetail/flBumpDetail 0x4800000. IX in TextureDescrManager.cpp:317-319 loads LTX, THM then level THM, same precedence. Thus do not arbitrarily select a different LTX detail or rewrite existing material THMs. Original R2 binds the selected legacy detail image to s_bumpD and s_detail (FUN_180050c40), whereas IX uber_deffer.cpp:65-82 specifically queries GetBumpName(dt) to enable separate detail bumps. Restoring authentic per-detail THM plus authentic bump and bump# assets is the necessary path for existing HD metadata without fabricating a map.

## Scope of expected improvement (not runtime-tested)

- Nine detail target families covering 96/100 repeated missing-detail-bump warnings: five metal (01, 01_u, 02, 08, 08_u), four concrete (0412_u, 0412_u2, 0412_v2, beton_c1). Each existing base image is original byte-identical; exact HD THM/bump/bump#/bump THM absent only from DEV.
- Three missing detail bases covering 8/14 repeated association warnings: detail_beton_0901_b (2), detail_skin_2 (2), detail_paper_01 (4); stage all extant exact related HD files (10).
- detail_fabric_det3 (2) and detail_grnd_grass_v (4) absent from all 31 original archive directory tables and DEV. No substitute selected; original references can be stale. Detail_fabtic_det1_u (4 missing-bump warnings) has existing DEV .dds, .thm, both bumps and bump THM, but existing base image matches base archive and differs HD. Do not overwrite or invent bump; diagnose its existing THM bump_mode and native handling separately. Detail_beton_0901_b has only archived DDS with no corresponding THM or bump in either base or HD.
- Correct five-material and full nine-family bump warning reduction requires runtime verification because restoration changes effective texture metadata.

Run deploy_missing.py (default dry-run, verified PASS). It rechecks original source offsets and SHA/CRC payload against current archive, verifies all current base SHA, asserts target remains absent and scoped under named dev gamedata/textures/detail, refuses overwrite; --apply creates only missing files exclusively, verifies postwrite SHA. Root may run only after review. Do not put original game binary assets into the public git graph repo; stage is private local only. Rerun comparable new-game actor smoke under same renderer; compare exact warnings, check no new DDS errors, visually inspect affected surfaces, note unresolved warnings. Keep native renderer unchanged.
