# Wave7 real OGF and remaining resource warnings (read-only)

No missing exact original archived OGF or incompatible OGF header was found. All warnings below are original stale material/model references, compatible older shader descriptors or optional diagnostics. No asset substitution, no model behavior changes, no live/game run.

## Original OGF inventory and loader format

Decoded original db_meshes_0/1, db_levels_0..5, dbz_hd_1..5, dbz_patch indices (same validated RU key + LZHUF directory reader). 6,587 unique original .ogf paths, every one present in DEV, size matching an actual original archive variant. Read each first header: all chunk1 length44, format_version4, no malformed/unknown header. Types: 4,669 MT_SKELETON_RIGID (10), 1,915 MT_SKELETON_ANIM (3), 2 MT_NORMAL (0), 1 MT_HIERRARHY (1). All types supported ModelPool.cpp:21–42 and format4 expected xrEngine/Fmesh.h:99/FBasicVisual.cpp:51. Direct config visual scan found 2,031 distinct explicit path strings, 2,022 present (1,206 type10 / 816 type3), all v4; 9 unresolved and NONE present exact in original archive. Presence+size/header checks not full-model CRC or skeleton/animation runtime claims.

## Wave7 SpawnManager diagnostics

SpawnManager.cpp:413–442 iterates all class sections at startup, verifies visual path and skips catalog entry; messages are not evidence of actual world spawn failure. Seven logged warnings correspond to four unique missing path names, all exact original configuration references but original archive itself lacks those paths. Raw all.spawn section-token scan and script literal search finds no uses of named stationary variants, playboy12_7 or medwed_small (cannot rule out serialized/dynamically built references). Lightning has two script literals. No actual spawn forced or gameplay logic inspected.

Three original same-basename assets already exist at different paths:
- Original W_MOUNTED visual name uses missing old path but sibling mounted_weapon and turret_mgun already reference exact original meshes/weapons/mounted_weapons/... same-name model (db_meshes_0 offset600784008 size900321 CRCcf81e2bb; direct byte equality SHA bb7ba0c038b52188b3f162946174567856541be1127e81c2bc74a1c70eb65e3a). Correct catalog visual path is a grounded narrow option, not missing extraction; no changes to any game behavior.
- Original chess_items playboy12_7 uses old devices path but original quest_items playboy/playboy0/playboy1 use dynamics/equipments/item_delp1.ogf. Exact identical original copies in meshes/dynamics/equipments/item_delp1.ogf (db_meshes_1 offset1313474841) and meshes/equipments/item_delp1.ogf (offset1385800446), both size18875 CRCd0dd1604 SHA89feeeca19dad7aae58b3cd57dd6e42397cabd04f68d9ecbc787163bf4f15e8b. Grounded path correction option based on exact original sibling references, no substitute/new model.
- Original weather lightning.ltx exact stale physics/lightning.ogf. Unique exact basename meshes/dynamics/light/lightning.ogf (db_meshes_1 offset1347231330 size5279 CRC98bfef1e, DEV exact SHA86b28e0f7a3e922e7be4200f2c6c1a1b3195ea643b370967b0ee477d5580d857). Original normal thunderbolt weather uses separate .dm assets; no proof stale class visual is actively rendered. Keep unchanged absent actual runtime use or reviewed catalog-only path correction.
- Original m_medwed.ltx medwed_small points mutant_medwed_small.ogf, no exact same basename anywhere original, no replacement.

Other unresolved direct config visual strings in scan: monsters/dog/dog_cmn_1.ogf (m_dog_.ltx), weapon/ak74/wpn_ak74.ogf and weapon/ak74/wpn_ak74_hud.ogf (w_mac10.ltx), equipments/item_rukzak.ogf (mp items), weapons/rem870_magnum/wpn_rem870short_hud .ogf (embedded space). None exact original archival path or current Wave7 logged visual; no inferred repair.

## Original shader version warnings

All 30 exact wave7 version conflict names matched descriptor in original-identical shaders.xr (verified previous report): 25 MODEL v1, 4 vertex v0, 1 default/lightmap v0. ResourceManager_Loader.cpp:116 logs version mismatch then calls B->Load with original version and inserts blender. CBlender_Model current v2 reads original v1 alpha properties and only tessellation if >1; vertex/default current v1 reads tessellation only >0; constructor defaults zero/no tessellation. Thus legacy loader handles original descriptor shape. Do not increment version field or regenerate shader bin: that would request properties absent original. No evidence actual visual failure from these warnings; runtime image check separate.

## Remaining texture metadata warnings

Wave7 26 "Bumpmap texture not found", 10 distinct names across 13 pairs. Exact DDS, bump# DDS and THM absent all original base/HD/patch as well as DEV. Names: act/act_arm_1_bump, act/act_fashist_heavy_bump, act/act_yem_body_bump, act/act_yem_head_bump, gr/gr_52_bump, mtl/mtl_railroad_01_bump, gr/gr_47_bump, prop/prop_device_bump, props/props_perila_der_bump, wall/wall_library_l_burnt_bump. No restoration eligible.

32 "Missing bumpmap reference" warnings, 16 distinct original CRC-identical THM records. Mode2 or mode3 with explicitly empty bump_name (THM chunk0x817). Original XR_3DA.exe FUN_1400c5d10:152948–152976 resets spec after LTX and uses original THM mode2 only; IX TextureDescrManager.cpp:245–305 also resets then logs missing/empty bump and sets name. Some old LTX specifications contain actual alternative maps for mtl_railroad_items, mtl_red_painted, ston_beton_pod_01; original THM overrides with empty, so never select those arbitrarily to suppress log. Prior exact detail-resource restoration addressed genuine HD omissions; remaining missing detail names and seven map names already confirmed original absent.

Other optional diagnostics: missing ixr_addons directory (optional), nvapi64.dll missing (not OGF asset; not a missing original file), direct scope texture fallback previously scoped and not modified here.

Conclusion: OGF original path/format integrity PASS. No exact original missing asset to restore. Only positive path correction candidates for old catalog references to existing original game visuals; actual gameplay compatibility or rendering fidelity still requires real runtime evidence. No live or tracked repo edits.
