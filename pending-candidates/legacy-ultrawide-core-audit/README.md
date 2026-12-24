# Original ultrawide core UI audit (no adaptation patch)

**Hold `_21`: unsupported legacy inventory/HUD core layout in current IX port, not a Wave18 change.** Source/asset/geometry only. Original and DEV unchanged; no game/build, no aesthetic guessed layout or texture modification. Actual user 1920×1200 ratio1.6 is **not** `_21`: native `ui_core::ResolveXmlName` chooses `_16` for >4:3+0.01 unless aspect >1366/768+0.01 (~1.789) and `_21` exists. Base and `_16` have already verified ordered controls. The following applies only to actual ultrawide branch (e.g. 21:9). `_16x10` files in original resources are not automatic native selectors.

## Exact original resource evidence

All sampled original uncompressed archive records CRC validated, SHA and current file bytes identical:

| Original archive member | CRC32 | SHA256 |
|---|---|---|
| `gamedata.db_bdata_0/config/ui/maingame_21.xml` | 21d16665 | a9fde914a4fc4f4fa5763cd58456ef667d26fe70ea895a2248c2297e01ce72d5 |
| `gamedata.dbz_patch/config/ui/inventory_new_21.xml` (effective patch) | 66a281e3 | d1f2824037d69ec6c39377414aa21219467b0e8c5d21f9ccba37eea637b44995 |
| `gamedata.db_cdata_0/skins_ui/huds/default_hud/config/ui/maingame_21.xml` | 29fe3d20 | 1efa8e98a77ac6b65a61504e3d346793fd5fbb7d94586ab23ddd0dc1927f7527 |
| `gamedata.db_cdata_0/skins_ui/inventory/default/config/ui/inventory_new_21.xml` | 1036a941 | 0bde5090c77e742279c1c7178ee464622fd6eca0847c28e1a756a50a78c92d68 |

Current root `_21` inventory is the effective original patch file; default skin resource separate. Original standard XML parser rejects unquoted numeric attributes (12 occurrences); native TinyXML may accept them, so not a demonstrated fatal. Audit quotes these in-memory for standard geometry parser only; no bytes written to game or candidate XML.

## Functional native inventory prerequisites and exact authored geometry

Native `CUIActorMenuBase::InitSlots` clears all m_pInvList entries then requires `inventory_slot_wnd`, ordered `slot` elements with `slot_dragdrop`; absent container returns all null. Original `_21` root **has no ordered container or slot_dragdrop at all**, only old direct tags. Existing five original quick nodes actually do exist, so don't claim absence; `CUIInventoryWnd::Op22InitQuickSlots` may accept their valid 2×2 dimensions if original XML loads, but that is not complete physical inventory. Exact required physical mapping from original authored names/current native shift: 1 knife,2 pistol,3 automatic,5 apparatus,7 outfit,9 detector_arts,12 detector_anoms,13 PNV,14 shotgun,15 BIODEV. Hidden 4/6/8/10/11 preserve original layout. Native `InitDragDropListEx` reads `condition_progress_bar` not original `show_condition_bar`; normalize real attrs when patching, not just rename tags. Native quick lists force reference grouping/custom placement independent of old tag defaults.

All coordinates below logical 1024×768 `[left,top,right,bottom]`. Existing authored drag-list declared rectangles overlap:

- Knife `(428,16,554,96)` vs pistol `(524,16,650,96)` intersection `(524,16,554,96)`.
- Automatic `(428,228,741,324)` vs belt `(697,284,1003,384)` intersection `(697,284,741,324)`.
- Belt vs actual bag child of `bag_static` (parent y352), global bag `(143,381,882,765)`, intersection `(697,381,882,384)`.

There is a **provable geometry-only intermediate** preserving authored anchor and exact grid cell size/capacity: restrict knife/pistol/shotgun/automatic/belt window extents to `cell_width×cols, cell_height×rows`, leaving bag scroll width/height and outfit original. This derives knife `(428,16,500,88)`, pistol `(524,16,596,88)`, shotgun `(428,110,596,206)`, automatic `(428,228,596,324)`, belt `(697,284,879,364)`, bag unchanged. All 17 drag rectangles (10 physical + 5 quick + belt/bag) then nonintersecting/bounded. Quick original x151,187,222,257,292 y307 w28 h48, cell14×24 / rows2 cols2; not aesthetic guesses. The full authored and derived coordinate tuples are saved in audit receipt. **Do not deploy this intermediate alone.**

Remaining concrete incompatibilities cannot be solved solely by exact rectangle renames:

- Original root `descr_static` at `(692,2,1022,477)` and `outfit_info` `(708,12,968,284)` intersect fully in shared right pane. Current native `CUIInventoryWnd` attaches fixed `CUIItemInfo` to descr_static, and `CUIItemInfo::Draw` draws whenever selected native item is set. Actual `_21` `inventory_item_21.xml` `descr_list` x20/y242/w220/h226 becomes global `(712,244,932,470)`. This intersects even derived safe belt `(712,284,879,364)` and bag `(712,381,882,470)`; native draw/selection ownership logic is different. Original decomp `CUIInventoryWnd::SetCurrentItem FUN_180aac0b0`/`FUN_180aad7a0` lines1328895–1328921 adjust original detail/tooltip placement using cursor/rect bounds. Directly copying original fixed right pane into native current implementation would reproduce overlap, not proven parity. Need an actual native original-style tooltip/shared-pane visibility solution or separately agreed functional layout and genuine select/drag tests.
- Original outfit_info only `auto_static` + old `immunities_list`; current native `CUIOutfitInfo::InitFromXml` expects `scroll_view`,`static_*` immunity controls. No native current items created from that old schema. Need native outfit panel semantics and proper dynamic visibility, not just adding decorative nodes. Original time/money/bag labels share exact y352/title region, and original exit_button x2000 explicitly hidden; do not casually rearrange without actual UI proof.
- Original `_21` item detail, zone map, motion icon and other aspect files are distinct, not all current native adaptation equivalents. Simply replacing `_21` inventory with tested `_16` would be a fallback layout (not original aspect fidelity) and doesn't solve other aspect-dependent files.

## HUD geometry, why not silently restore just panel

Actual root `_21` maingame has no original/modern quick panel. Original selected **default HUD profile** `_21` has real panel x22/y180 w140/h48 cells28×48, indent2, horizontal/center, original label_key x1/y1 w20/h17 and count x18/y38 w8/h6. Original `FUN_1805f78f0` accumulates cell+indent, uses centered child math; five visible physical span148, derived left x18 preserving authored center92. Native current Wave17 template requires all max5 fit inside panel width, so 140 cannot just be pasted; exact derived width148/x18 plausible, not verified actual runtime.

However original panel intentionally sits across decorative minimap background, not map clip (level_frame x11/y15 w166 h154 ends y169). Original selected profile **atlas is different**: actual root `ui_hud_map` x0/y0 w184/h192 vs original default skin x1024/y0 w349/h241, DDS hashes differ (full evidence in audit output). The current native profile manager does not load selected original skin. Current root `_21` zone map/motion XML also differs from adapted `_16` and contains old markup/coordinates. No proof original overlapping background appearance/visibility still functional with this native branch. Therefore do not add a HUD-only candidate and label aspect supported until coherent native `_21` inventory/HUD proof. This is a layout/ownership audit, no texture optimization or edit.

## Verification

`audit_ultrawide.py <repo> <DEV>` reads actual Wave17 isolated configs, original archived records using existing read-only decoder and actual native ordered/detail source anchors. It proves exact original geometry, grid-footprint intermediate, remaining detail overlaps, profile atlas differences and original/default-skin identity. `ULTRAWIDE_CORE_AUDIT.txt` recorded pass (raw decoder attempts are expected before encrypted index success). No patch; root deferred this unsupported aspect. Future separate work only with isolated actual ultrawide resolution (not changing user's desktop settings), native UI screenshots and input proof of all real physical slots, bag/belt/quick drag, outfit stats and selected detail interaction, then original HUD panel toggle/animation. Preserve existing 4:3 and `_16` behavior.
