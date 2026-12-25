# Original reference: A62 runtime missing-resource names

Independent read-only exact-name recheck of all 17 distinct paths from A62 log SHA cc295cc1d8757e02ce3137f0b7e4382a8a3bb08d82f4d510cde7fe4842af9701 (docs/WAVE28_A62_ADDON_SAFETY_INCONCLUSIVE.json), using original C:\project\OP-2.2 RU archive indexes. All 28 relevant original indexes decoded successfully, zero failures: adata/bdata/cdata, levels0..5, meshes0..1, textures0..9+ls0, HD1..5 and dbz_patch. Original loose and DEV loose were checked separately. No copy/extraction/write to original or DEV, no game launch.

All 17 exact requested paths are absent from original loose and packed indexes, and DEV loose. This is not a missing-resource extraction regression. Three distinct OGF basenames have exact alternate original archived paths already present byte-for-byte in DEV:

| Missing requested path | Actual original authored alternate | Original archive | Bytes / CRC32 / SHA256 |
| --- | --- | --- | --- |
| meshes/weapons/wpn_pkm_trenoga.ogf | meshes/weapons/mounted_weapons/wpn_pkm_trenoga.ogf | db_meshes_0 | 900321 / cf81e2bb / bb7ba0c038b52188b3f162946174567856541be1127e81c2bc74a1c70eb65e3a |
| meshes/physics/lightning.ogf | meshes/dynamics/light/lightning.ogf | db_meshes_1 | 5279 / 98bfef1e / 86b28e0f7a3e922e7be4200f2c6c1a1b3195ea643b370967b0ee477d5580d857 |
| meshes/dynamics/devices/item_delp1.ogf | meshes/dynamics/equipments/item_delp1.ogf AND meshes/equipments/item_delp1.ogf (identical copies) | db_meshes_1 | 18875 / d0dd1604 / 89feeeca19dad7aae58b3cd57dd6e42397cabd04f68d9ecbc787163bf4f15e8b |

These are pre-existing authored stale references, not hardcoded IX path substitutions. Original source parity already captured in `OGF_RESOURCE_WAVE7_AUDIT.md:9-17`; current active LTX lines independently rechecked:
- `configs/weapons/w_mounted.ltx:72 [stationary_mgun]` missing old path, actual sibling `[mounted_weapon]:2` and `[turret_mgun]:130` use mounted_weapons/wpn_pkm_trenoga.ogf.
- `configs/misc/chess_items.ltx:1497 [playboy12_7]` stale devices path; existing `configs/misc/quest_items.ltx:533/545/556 [playboy/playboy0/playboy1]` use dynamics/equipments/item_delp1.ogf.
- `configs/weathers/lightning/lightning.ltx:9 [lightning]` stale physics/lightning; original normal thunderbolt weather uses separate .dm assets (Wave7 evidence).
- `configs/creatures/m_medwed.ltx:426-427 [medwed_small]` exact missing mutant_medwed_small. No same-basename alternate found. Do not substitute adult creature, appearance/behavior distinct.

Remaining 14 exact original-absent paths, no matching same basename (other-level HOM irrelevant):
- meshes/monsters/medwed/mutant_medwed_small.ogf
- textures/act/act_arm_1_bump.dds
- textures/act/act_fashist_heavy_bump.dds
- textures/detail/detail_fabric_det3.dds
- textures/act/act_yem_body_bump.dds
- textures/act/act_yem_head_bump.dds
- textures/gr/gr_52_bump.dds
- textures/mtl/mtl_railroad_01_bump.dds
- textures/gr/gr_47_bump.dds
- textures/prop/prop_device_bump.dds
- textures/props/props_perila_der_bump.dds
- textures/detail/detail_grnd_grass_v.dds
- textures/wall/wall_library_l_burnt_bump.dds
- levels/peshera/level.hom

Original detail/THM/bump and shader version warning evidence remains `OGF_RESOURCE_WAVE7_AUDIT.md`. Current native SpawnManager.cpp:413–442 iterates all class sections; uses actual authored visual field, appends .ogf only if no extension, checks FS.exist and emits warning/continues catalog enumeration. The seven logged catalog filters are not actual ALife spawn failure, nor proof that model was necessarily spawned. This is original-absent/source-stale diagnostic, not an instruction to copy/rename/silence. Exact 3 alternate paths are grounded narrow authored correction candidates only if future real runtime proves actual use. Other 14 are upstream absent baseline paths; no assets reconstructed or generated. User's weekend major mechanics and HUD/inventory work remain priority.
