# Full33 original visual edge cheat sheet (1920×1080 / original _16 XML)

Source-only targeted reference for F33 qualification; actual full PASS requires runtime visual, native selector/atlas/geometry, raw custody and official evidence. Exact machine source details, SHA and base/_21 variants: `FULL33_ORIGINAL_VISUAL_EDGE_CHEATSHEET.json` SHA `1a51116532e305014035a7e01e0162754390ea43279f4d9c3f184322b57b91de`.

 **Do not mistake source-hidden widgets or zero-size atlas regions for missing resources.** Map/clock positions refer to authored logical geometry (clock local to map background). Static zero frame ≠ absent child progress or text. All inventory families share actual `_16` texture crop `[0,234,1024,790]`; visible tone must match independent original DDS, not geometry alone. Main artifact flag should remain as configured even where original scale0.

| F33 | Original HUD / inventory | Key visual edges |
|---|---|---|
| 01 | `advancer` / `alter_dark` | Verified warm applied spot-check; actual Advancer clock below square top-left map, lower-right frame and five lower-left refs. Alt Dark dark semitransparency. Radiation static x2000 intentional. |
| 02 | `asket` / `alter_light` | Asket v1: map/background/compass, clock, outer health/armor/radiation, PDA counter all x2000 intentional. Artifact icon scale0 (flag still independently on); lower-right ammo weapon panel and five lower-left refs remain. Alt Light same geometry, visibly lighter than Alt Dark. |
| 03 | `cop_v3` / `alter_medium` | CoP v3: top-left map, clock local7,177, standard lower-right triplet; ordinary visible control, Alter Medium same layout but moderate tone. |
| 04 | `heroin_zero` / `classic_fly_dark` | Heroin Zero v1: narrower lower-right separated health/armor, weapon at868,640; quick panel starts124,710. Classic Fly Dark backpack tall right, weapon middle, vertical bars left. |
| 05 | `neoclassic` / `classic_fly_light` | NeoClassic: clock local107,4; radiation x2000. Static armor frame width/height0 yet independent child progress exists; do not require opaque armor background nor assume child absent. Right bottom health/weapon; Classic Fly Light same layout as Dark, visibly lighter. |
| 06 | `pda` / `classic_fly_medium` | PDA: top-left wide map 244x175, clock local177,128 and health/armor/radiation surrounding PDA, lower-right weapon only; Classic Fly Medium tone. |
| 07 | `asket_v2` / `default_light` | Asket v2 intentional omissions same as v1, smaller lower-right weapon panel882,700/140x72. ui_hud_s12 exactly +1px source DDS bottom OOB, preserve original UV clamp (not broad permissiveness). Default Light lower full-width bag, weapon cells center/right different from Alternative. |
| 08 | `cop_v2` / `homyak_dark` | CoP v2: top-left map, lower-right triplet like CoP v3; original messages_window sp_log_list 15,280/800x488 only cold/new, warm existing log preserved. Homyak Dark top weapon row, large right/lower bag, narrow left actor/status. |
| 09 | `heroin_zero_v2` / `homyak_light` | Heroin Zero v2: zero atlas stamina_full point, no opaque stamina frame requirement; clock local13,5, lower-right split bars/weapon. Homyak Light same geometry, light tone. |
| 10 | `modern` / `homyak_medium` | Modern: health/armor narrow VERTICAL bars near top-left map, weapon panel LOWER LEFT, five quick references LOWER RIGHT x810,y714. PDA notification icon transparent zero point (920,760), not whole text/receiver. Homyak Medium moderate tone. |
| 11 | `oracle_new` / `project_x_dark` | Oracle_new: map and composite health/weapon panel BOTTOM LEFT; clock local46,-11 relative map background y617 (not globally offscreen), radiation x2000. Eight zero texture placeholders (not entire composite panel hidden). Vertical child health/armor and ammo text still authored. Project X Dark weapons left, actor center, tall bag right, HORIZONTAL health/psy/rad at top. |
| 12 | `overhaul` / `project_x_light` | Overhaul: mini-map top left, health/armor LOWER LEFT, weapon LOWER RIGHT; radiation x2000, six zero atlas placeholders. Project X Light same geometry and horizontal bars, light tone. |
| 13 | `overhaul_2` / `default_medium` | Overhaul 2 same lower-left health/right ammo map layout, clock local107,4, six zero atlas placeholders; Default Medium actual prior baseline style. |
| 14 | `overhaul_light` / `default_medium` | Overhaul Light: outer health/armor x2010, radiation x2000 intentionally hidden; quick refs x12,y708 and right ammo still visible. Six zero atlas placeholders, not whole HUD absent; Default Medium custody/control. |
| 15 | `serafim` / `default_medium` | Serafim: map deliberately LOWER LEFT background x-12,y587/349x241 (part beyond screen), compass near bottom; clock local, health outer frame zero extent but child progress exists; quick refs x44,y540 (not bottom edge). Original messages_window sp_log_list15,164/800x604 cold/new only; default medium inventory. |
| 16 | `stalker_shoc` / `default_medium` | Stalker SHoC: classic top-left map, lower-right split armor/health/ammo, six transparent zero placeholders including mapcounter/rad, do not demand opaque frames or flashing PDA image; child health/armor authored. Default Medium inventory. |

## Inventory layout families (wide _16 logical coordinates)

| Family | Bag x,y,w,h | Shotgun x,y,w,h | Actor outfit x,y,w,h | Health / tone |
|---|---|---|---|---|
| Alternative Dark/Light/Medium | 0,355,1024,412 | 670,111,234,94 | 120,60,200,250 | vertical; variants byte-identical XML within family, different original _16 DDS |
| Classic Fly Dark/Light/Medium | 600,36,400,668 | 289,316,264,112 | 20,44,200,300 | vertical; variants byte-identical XML within family, different original _16 DDS |
| Default Dark/Light/Medium | 0,355,1024,412 | 394,110,234,94 | 120,60,200,250 | vertical; variants byte-identical XML within family, different original _16 DDS |
| Homyak Dark/Light/Medium | 254,116,762,660 | 562,17,200,84 | 10,73,200,250 | vertical; variants byte-identical XML within family, different original _16 DDS |
| Project X Dark/Light/Medium | 523,8,490,760 | 14,136,216,88 | 254,200,240,456 | horizontal; variants byte-identical XML within family, different original _16 DDS |

## Exact authored atlas exceptions only (34 transparent zero points, 1 clamped OOB)

Original old renderer and actual source contract: zero source extent yields constant UV; exact zero points alpha0 at all neighboring base texels. Keep zero texture region itself; do not suppress entire widget, text, or child progress. No texture replacement. Asket_v2 one +1px bottom OOB is allowed only exact `ui_hud_s12` 1690,935,90,90 on 2048x1024 (UV y1=1025/1024), original edge clamp; no broad renderer/atlas relaxation.

- `asket_v2`: ['ui_hud_s12', 1690, 935, 90, 90], single fixed native clamp case.
- `heroin_zero_v2` (1): ui_hud_stamina_full.
- `modern` (1): ui_hud_icon_PDA at (920,760).
- `oracle_new` (8): ui_hud_frame_patron, ui_hud_map_counter, ui_hud_shkala_car, ui_hud_shkala_armor, ui_hud_shkala_health, ui_hud_shkala_rad, ui_hud_stamina_full, ui_hud_icon_PDA.
- `overhaul` (6): ui_hud_map_counter, ui_hud_shkala_armor, ui_hud_shkala_rad, ui_hud_stamina_full, ui_hud_shk_rad, ui_hud_icon_PDA.
- `overhaul_2` (6): ui_hud_map_counter, ui_hud_shkala_armor, ui_hud_shkala_rad, ui_hud_stamina_full, ui_hud_shk_rad, ui_hud_icon_PDA.
- `overhaul_light` (6): ui_hud_map_counter, ui_hud_shkala_armor, ui_hud_shkala_rad, ui_hud_stamina_full, ui_hud_shk_rad, ui_hud_icon_PDA.
- `stalker_shoc` (6): ui_hud_map_counter, ui_hud_shkala_car, ui_hud_shkala_rad, ui_hud_shk_car, ui_hud_shk_rad, ui_hud_icon_PDA.

## Cold-only authored messages geometry

- `cop_v2` native `sp_log_list` x15,y280,w800,h488; `serafim` x15,y164,w800,h604. Preserve existing message log across warm Apply, do not fabricate news. Separate exact passive observer cold/new only, original source screenshots not enough.

Known actual F33-01 warm original reference spot-check and per-file SHA: `ORIGINAL_MECHANICS_REFERENCE.md`. This sheet is for fast targeted review, remaining cases not declared passed.
