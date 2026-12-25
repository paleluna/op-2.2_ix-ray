# A55 Wave27 isolated native legacy trading retest

**PENDING only.** No active game/profile stage, launch, native build or original-reference change. Rebased exact Wave26 normal scripts 704, all restriction recovery + safe actor exclusion fixes retained; two test modules plus three preimage-guarded hooks. Base fast a19 config, both existing functional gates opt-in. Conditional STOP extra gate only after root accepts exact new native Wave27 binary seal. Manifest native_bin and native_hashes intentionally null.

## Genuine seed and normal transaction target
- Original seed: _appdata_ixray_wave20_globalwnd_a04/savedgames/12334.scop, SHA 88b691d1b99f849283d31b03549ccd0803f154fef389a941bb109a08128081b9 / 3 933 410 B. Human player actual ID0, Cordon (-35.563835,-10.145457,-68.100388), no story state edits. Raw decoder confirms 17 actor-owned exact IDs, beer_a ID39198 raw ruck place 3.
- NPC from same real seed: Wolf5356 esc_wolf/stalker_antisniper; fallback 5306 esc_lager1 or 5320 esc_lager3/stalker. Require dual actual server/client identity, exact names/sections, alive, talk and trade enabled and not enemy; actual native ray and localized talk/use prompt before kUSE. Sidor locked story door NOT forced. No unrelated NPC or item invented. At most one explicit same-level approach to nearby validated accessible nav vertex if normal start not near candidate, real collision/anomaly/hostile distances, unknown risk fails closed as A47, no crossing levels or quest trigger manipulation. Not natural traversal claim.
- Native actual ordinary item present before cancellation; physical actor/partner contents, parent/section ID, placement/condition/active item, wallets (native+UI), tracked quest flags read baseline and after each. Actor 17 persistent IDs exactly, transient bolt only exact identified native client/no server case. Iterator wrapped pcall with captured failure and traversal bound as A50b. Unknown ownership/interleaved mutation = PARTIAL, not automatically engine failure.

## Native UI route and hover contract
- CUITradeWnd.cpp: Init attaches legacy bag/offer parent statics; actual UIHelperGame.cpp:31–74 dragdrop list init does NOT read generic window_name (cannot pretend cell pointer exported). XML postimages name only existing legacy root, wallet labels, parent bag/offer statics, Perform/Leave, localized Trade talk button; no new widgets/repositioning.
- CUIWindow::IsCursorOverWindow, GetAbsoluteRect and FindWindow/FindStatic script bindings (UIWindow_script.cpp:192–254). For each reviewed click set native cursor only, read back and wait later engine frame; actual named panel/control + actual receiver both hovered, extent/point unchanged. Then native MOUSE_1 press/release, for doubleclick second distinct frame <200ms without reposition. Actual selected item tooltip after first click externally observed. Panel hover is not direct cell hover: exact cell and both totals require actual screenshot review before next action, not assumed numeric geometry. Screenshot failure/ambiguous icon/group/selected tooltip = PARTIAL.
- CUITradeWnd::UpdatePrices 328–351 actual offer totals/wallets; finite trader money must be visible as exact RU, no "? RU" for optional sale. SetCurrentItem 369–378 native selected actual item info. UIActorMenuBase::OnBtnPerformTrade 2236–2269 native real trade verifies wallets and price delta; UIActorMenuBase_events.cpp:1637–1666 normal transfer; trade2.cpp:78–145 GE_TRADE_SELL/BUY and actual wallet deltas.
- Two XML layouts: wide actor bag 118..366 ×305..715, actor offer394..643 ×297..461, partner bag663..911 ×305..715. Standard actual intersect visible parent/bag x49..310, y307..717; actor offer376..679 ×297..461; partner bag733..977 ×305..715. Actual parent rect/hover and real reviewed screenshot supersede coarse bounds. For real control button exact native rect + localized text + review.
- No direct invoke methods, fake prices/money, forced state writes. Only native actual original autopause receiver (existing proven), Lua level.press/release_action, native menu route; no Computer Use, not physical SDL proof.

## External screenshot review protocol
A55:seq:frame:verb:39198:x:y:<actual PNG SHA256>:actor_offer:partner_offer

APP is _appdata_ixray_wave27_tradeprobe_a55b. For each native NATIVE_CAPTURE marker, open exact matching native rendered image, correlate sequence/frame, independently compute SHA of actual captured PNG (if source TGA convert losslessly, retain input and PNG SHA). Inspect exact unique beer icon (trade inventory atlas coordinates prior A36, actual native source) and selected tooltip Пиво / Пиво "Балтика". Inspect both visible prices and wallets. Convert real screenshot pixels to 1024×768 controller coordinates, actual 1920×1080 only if observed. Write only matching APP/op22_a55_trade_step_<seq>.txt single line. Lua validates exact token/sequence/frame/ID/range/prices/digest format and no extra data; external review responsible for actual PNG SHA. No guessed cells/prices or old token. Actual native UI state after every action checked by runtime and subsequent screenshot.

| Seq | Verb | Exact actual review before clicking | Actor offer | Partner offer |
|---:|---|---|---:|---:|
|1|select_bag|Unique beer in actor bag, actual empty offer panels; select cell once|0|0|
|2|offer|Actual selected Pиво item info and exact same cell coords; then distinct-frame double-click|0|0|
|3|select_offer|Exactly target in actor offer, partner offer empty; select actual cell; record P|P >0|0|
|4|cancel|Actual selected same item info + same coordinates in actor offer, same P; DBLCLICK back|P|0|
|5|confirm|Actual item back once, both offers empty, x0/y0; no click, cancellation acceptance independent|0|0|
|6|sale_select_bag|Only optional branch after cancel PASS; same beer, empty offers|0|0|
|7|sale_offer|Actual selected beer, same actor bag cell; DBLCLICK offer|0|0|
|8|sale_perform|Actual offer only same beer; quote P identical to cancel quote and <=250; partner finite >=P; reviewed actual native Trade button center|P|0|
|9|sale_confirm|After actual native server/client custody and wallet deltas: item actor absent, actual partner owns same ID one time; no click, x0/y0, zero totals|0|0|
|10|select_partner_bag|Only optional buyback path, actual same ID unique beer visible in partner bag, select cell|0|0|
|11|buy_offer|Selected beer item info and same cell, actual DBLCLICK partner offer|0|0|
|12|buy_perform|Actual only target in partner offer, actor offer empty, quote Q>0 <=250 and actor can afford; actual Trade button reviewed|0|Q|
|13|buy_confirm|Native same ID returned to actor, condition/place/custody and both wallets exact; empty offers, x0/y0|0|0|
|14|leave|Original Leave button exact center; offer panels zero|0|0|

Default cancel-only (1–5 then 14). Optional test is separate explicit intent token file APP/op22_a55_optional.txt, one line exactly:

A55:sale_only:88b691d1b99f849283d31b03549ccd0803f154fef389a941bb109a08128081b9

or

A55:sale_buyback:88b691d1b99f849283d31b03549ccd0803f154fef389a941bb109a08128081b9

Root may elect optional branch in this isolated disposable test; no user inventory or original game changes. Optional sale only after independent cancel marker and verified original partner finite wallet/no preexisting beer, cap250 rubles in fictional game. Native sale must change actor+P partner−P, exact same server and client object39198 parent now partner, actor16 physical persistent items and other partner inventory unchanged except target; optional buyback original same ID restores actor17 and exact native condition/placement, actor net+P−Q partner opposite. If original rule denies trade/does not show sellback or item consumed, label optional PARTIAL; do not make available with fake state. Separate review acceptance markers for cancel, sale, buyback. A55 disposable alias refuses duplicate output / stale run; do not rerun same alias with different intent; a new exact alias must be sealed. Never call trade callback directly.

## Saving and independent comparison
After actual original Leave and native talk close/kUSE, normal HUD and original Timer.no_save absent, save_prohibited false, actual u3_utils.can_save() true. One named native save trade_probe_post only. Optional branches can stop PARTIAL without post if runtime closes/gates differ. Exact original seed SHA unchanged; no forced save. Post comparator requires actual SHA, actual partner ID, mode and exact native probe:

python verify_native_trade_save.py --seed <genuine12334.scop> --lzo-dll <actual new bin/lzo2.dll> --post <trade_probe_post.scop> --expected-post-sha <actual> --probe <op22_a55_trade.probe> --partner-id <actual> --mode cancel|sale|buyback

It parses raw v137 saved actor custody and SInvItemPlace, exact same target/trader ID/name/spawn, owner; native UI/condition/money evidence runtime separately. Cancel17 exact actor ID/place, sale16 + same target partner-owned, buyback17 exact restored. No offline invented money/condition fields. No completed actual test has occurred.

## Source-only checks
Exact Wave26 source alias 704 script canonical 3d89…14ef; two existing production script fixes retained. Exact source preimages and byte-per-byte apply_delta replay for only fixture hooks and config names/gates. Actual shipped Wave24 Lua DLL syntax5 + extracted review/hover/inventory/money/hazard mocks 85 assertions. Not new Wave27 native proof. Native bin/hash null until root verifies new build; use system.wave27_stop.conditional.postimage.ltx only after native build and exact gate capability sealed. pre-STOP postimage relative baseline alternative; no STOP opt-in on old binary.
