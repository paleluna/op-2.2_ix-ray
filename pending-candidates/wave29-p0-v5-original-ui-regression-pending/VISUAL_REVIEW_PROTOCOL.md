# P0 original HUD & inventory actual visual/transaction regression

Status: PENDING fixture only. Do not launch until exact v4 build/stage receipt and independent GO.
This uses live original registered UI handlers and real native controls/list selection, not physical mouse/SDL.
No profile-token writes, direct ReloadUITex, state setters, item creation, or original-game edits.

## Exact isolated run sequence

- Warm a03: fresh APP only, one genuine 12334 copied as ui_profile_seed.scop (SHA88b691d1b99f849283d31b03549ccd0803f154fef389a941bb109a08128081b9), exact seven original effective user.ltx selected setting lines, warm mode token, R2 native load at 1920x1080. Start server(ui_profile_seed/single/alife/load) client(localhost). Official measured 300 frames, errors0, natural exit0; allow ample warmup for actual screenshots/normal save.
- Warm original baseline default_hud/default_medium. Actual original UI profile list preview cop/project_x_medium, Cancel both, actual selected pair and global HUD atlas unchanged, actual rendered world/inventory unchanged. Then reopen newly constructed original options, preview same alternative pair and Apply. Actual native profile rebuilt, selected pair and rendered atlas/geometry changed. Original callback cfg_save; exact user.ltx pair cop/project_x_medium persisted; no direct fixture cfg_save.
- Cold restore a03: after warm natural exit, archive native screenshot+probe+log receipts and exact final user.ltx and named raw saves; do not overwrite user.ltx or seed. Only change isolated mode token cold_restore. Cold new process same exact bin/scripts/config+genuine seed: actual cop/project_x_medium immediately, then actual original UI callbacks restore default_hud/default_medium, actual visual+native atlas, native cfg_save, natural exit. Verify final user.ltx selected default pair.
- Fresh fallback a04: separate app/scripts/config aliases and fallback user.ltx seed (only g_current_inventory omitted; other six exact original lines), cold_fallback token. Actual default_hud/default (Dark) manager fallback. Actual in-world native atlas/bag geometry and two PNGs; natural exit. No options mutation. No production roster expansion beyond 2 HUD+3 inventory.

## Native proof beyond token text

- Default atlas GetTextureName(ui_hud_map): op22_skin/huds/default_hud/textures/ui/ui_hud; actual rectangle (1024,0,1373,241). During both pending selector preview steps and after Cancel this remains exact.
- Alternative cop applied atlas: op22_skin/huds/cop/textures/ui/ui_hud; rect (118,426,418,726). Actual Apply log "* OP22 UI profile applied: huds cop"; inventory corresponding log exactly once; verify no commit logs during warm Cancel.
- Native actual inventory top receiver: distinct name-only markers per profile (unchanged geometry), bag_static attached to that root, full root 1024x768; at real 1920x1080 wide variant default_medium/default Dark bag rect (0,355,1024,767), project_x_medium (523,8,1013,768). Native actual profile requires old physical slot index mapping untouched.
- Native actual actor: 17 original item IDs/sections, parent0 in server+client, condition/placement, all physical slot reads, four legacy console slot refs, money and 11 tracked quest flags exact across actual UI transactions within process. Transient bolt explicitly distinguished. No gameplay/quest progression or broad physical-input claim.
- Ordinary original save eligibility only; before and after each warm/cold restore transaction phase. Read-only verify_p0_native_custody.py requires both final post SHA and exact LZO, exact actual seed, real native custody/raw placement and five actual v3 quick references. Seed lacks optional quick chunk (five empty). This tests preservation of empty references, not assignment/nonempty reference persistence.
- Exactly eight raw parser model cases PASS; not proof of actual game until genuine before/after saves verified.

## Actual native screenshot review contract

Capture marker P0_CAPTURE names exact frame/prefix/epoch; use only matching native PNG in the isolated screenshots directory, not arbitrary desktop capture. Verify PNG signature, 1920x1080 target, file SHA256, nonblank and actual rendered content; reject stale/duplicate phase IDs. Preserve actual originals and exact SHA/receipt. Rendering from native local output only, visual review separate from Lua marker.

| Run | Required native captures | Acceptance landmarks |
|---|---|---|
| warm baseline | baseline_hud, baseline_inventory | Original default HUD authored clock/radiation/quick/weapon/mini-map layout, no black/missing atlas; inventory bottom wide bag (38x11 authored), actual native existing item icons, native actor panel and quick/belt/slot layout. |
| warm Cancel preview | cancel_hud_preview, cancel_inventory_preview | Original profile selector actual alternate names, old-style preview image and description, no missing/placeholder preview, native selected pair changes while applied atlas still default. |
| warm Cancel world | cancel_hud, cancel_inventory | Default appearance and native bag rect returned, actual original inventory/slot/quick visual; native default atlas still exact. |
| warm Apply preview | apply_hud_preview, apply_inventory_preview | Newly constructed actual selector, alternate preview again; no early application. |
| warm Apply world | apply_hud, apply_inventory | Cop visibly distinct mini-map/weapon/quick geometry and native atlas, world still actual actor; project_x_medium right-hand bag (20x23), expected distinct background/character/quick layout, no missing/double icons. |
| cold restore baseline | baseline_hud, baseline_inventory | Actual saved alternative pair, same distinctive HUD and right-hand inventory, not merely token. |
| cold restore preview | apply_hud_preview, apply_inventory_preview | Genuine default list names/preview images and descriptions, native applied cop atlas still unchanged until Apply. |
| cold restore world | apply_hud, apply_inventory | Original default HUD and bottom wide inventory restored. |
| cold fallback | baseline_hud, baseline_inventory | default_hud, native default inventory Dark palette not medium, actual same wide authored bag geometry, exact original Dark texture; no false support claim for 28 extension profiles. |

Need 10 warm +6 cold restore +2 snapshot fallback =18 actual PNGs. For each native screenshot compare against existing original reference packaged preview and exact authored XML/DDS inventory geometry, not pixel-exact screenshot matching: live world camera, text content, equipment and timing can differ. The original source DDS/hash is authoritative for texture identity, atlas path + rectangle is actual native readback. Default vs project_x Medium distinct authored geometry; Dark vs Medium differ DDS despite shared geometry. Additional legacy HUD clock/radiation/exo widgets or exact 4-column outfit subimage remain separately reviewed; do not claim exact parity where native bridge fallback explicitly differs.

## Stop conditions / honest results

Any actual UI root, control, list row, roster, native atlas, selected token, inventory geometry/custody mismatch -> P0_INCONCLUSIVE, no further unauthorized callbacks/state setters. If ordinary save gate not available, no force; visual result can be PARTIAL and raw persistence held. Physical keyboard/mouse/SDL separate. Never infer full 18/15 roster works from P0. Never reuse original game or normal pristine a03 working profile. Do not launch or set production default based solely on a source model.


V5 only: actual art alias readback on and canonical stock true initial, during original HUD selector preview, after Cancel/Apply and cold; actual native original art checkbox must visibly stay checked (no toggle; fixture reads only). Seed has no artefact on belt; do not claim nonempty art rendering. Native normal screenshot filename ignores request Name, bind by marker epoch/frame and unique chronological new native PNG order/SHA, not literal file name. P1 clock/radiation/exo still known separate.
