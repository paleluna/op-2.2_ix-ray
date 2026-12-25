# F33-03 CoP v3 HUD ammo layering: original exact PE proof / visual HOLD

Actual genuine F33-03 warm applied screenshot `ss_denis_12-25-26_00-57-17_(Кордон)_10.png` SHA `6d87bf387f258eec1380a989ec361daf624d60699a17632bb0276ba6fefa02ab` displays correct top-left map/clock, red health and five references but lower-right ammunition icon, type, 2/15 extremely faint below opaque/translucent background. Actual original authored preview #8 SHA `4b5f5c9335ab8c9e79d4c45008fe77b5af7cedf656923df7979e8144d3099707` has clearly readable icon/type/count; no merely intentional geometry/tint discrepancy. No active source or game modifications; root/quest agent to implement separately.

## Exact authored assets and native drawing cause

- Original `cop_v3/config/ui/maingame_16.xml` SHA `5566657437e62d4efae86b37d48583b22594448df99abff98e332c36fdaeb068`, byte-identical to original `cop_v2`. `static_health`, `static_armor`, `static_weapon` same x860,y658,w160,h108. Health frame textured `ui_hud_frame_patron`; weapon texture intentionally empty, own type RGB255 alpha130, child static_ammo original local6,75 size148x30 with RGB159 alpha255; child static_wpn_icon local6,59 size60x40. Original v3 exact atlas `ui_hud_frame_patron` x458,y425,w201,h135, DDS SHA `e2dad122105951165ac1c9cd5d147d4db9f2c2be2c4ba16874faac09c53d3df4`; CoP2 same frame geometry, CoP old crop128,0,w212,h130.
- Direct DDS DXT5 base block alpha decode at original native local points (20,80),(50,84),(120,84),(140,90),(50,95),(125,95) gives all224 for CoP, CoP2 and CoP3. For each of these, actual 3144 destination-local ammo area samples x14..144/y76..99 (clipped by original local dimensions) mapped to exact DDS source region return alpha224 uniformly. Advancer same-region 1764 samples alpha51 (less occlusion). Later health texture alpha224 leaves only 31/255 of earlier ammo pixel contribution, matching current screenshot faintness. This is native source sample, not a proposed alpha edit.
- Current `UIHudStatesWnd.cpp::InitFromXml` first creates root `m_static_weapon` then `m_static_health` and `m_static_armor`; actual text and icon are children of `m_static_weapon`. Current `CUIWindow::Draw` iterates shown root children in attachment order, `CUIStatic` draws texture/children; health frame later overdraws earlier weapon children wherever profile artwork overlaps. Native exact registry and original asset hash pass do not prove correct layer order.

## Original native PE hierarchy and draw order (actual old authorized binary, not inferred from preview)

Original read-only `C:/project/OP-2.2/bin/xrGame.dll` SHA256 `9ae0ad19a48aeab09e9f78b96dafe72cbbe4543bda2f2221c3f7a30dbfc5fe4d`. PE RIP-relative string references resolved `FUN_180add520` (existing function index pseudocode start1347071), read-only MSVC dumpbin disassembly.

| Actual native child | Parent | attach (virtual +0x68) | XML init string reference |
|---|---|---|---|
| static_health this+0x280 | root this | 180ADD783 | 180ADD79A (`180C42730`) |
| static_armor this+0x470 | root this | 180ADD7E2 | 180ADD7F9 (`180C42720`) |
| static_weapon this+0x4158 | root this | 180ADD841 | 180ADD858 (`180C42710`) |
| static_ammo this+0x4348 | weapon this+0x4158 | 180ADD8AB | 180ADD8C2 (`180C42700`) |
| static_wpn_icon this+0x4538 | weapon this+0x4158 | 180ADD936 | 180ADD94D (`180C426F0`) |
| progress_bar_health this+0x12E0 | health this+0x280 | 180ADDE8E | 180ADDEA5 (`180C3D6F8`) |
| progress_bar_armor this+0x1798 | armor this+0x470 | 180ADDEF8 | 180ADDF0F (`180C427C8`) |

- Original RTTI CUIWindow vtbl `180C49490`, CUIMainIngameWnd `180C424B0`, CUIStatic `180C48270`: all inherited +0x68 `180B204F0`. Attach sets parent call `180B2057B`, then passes list sentinel this+0x30 to `180B205BE→18054AE80` whose link writes `18054AED8/18054AEEA` insert before sentinel (append).
- Original CUIWindow Draw vtbl+0x18 `180B1F290`: iterates sentinel.next (`180B1F299–2B4`), shown child Draw +0x18 `180B1F37A` then next `180B1F2B6`. Original CUIMainIngameWnd Draw calls base `180ADD235`; CUIStatic Draw calls base `180B1452E` after texture virtual `180B14520`. Exact original sibling order health→armor→weapon and nested ammo/icon above earlier health frame. Thus overlap is not authored unreadability; current reversal is the actual compatibility gap.

## Correctness scope for separate candidate

Restore original relative root sibling order only in active original legacy profile mode, keep stock gate-off exact. Keep same native children/parents and positions, `m_back` and unrelated UI relative order, avoid detach/delete/reparent or generic color/alpha/tint/renderer changes. `m_static_weapon` delayed creation to after original health and armor (while children remain nested) is the narrow intended data-equivalent behavior. Existing context-dependent native armor absent with no outfit/helmet is valid; don't manufacture positive armor state. Source overlap affects CoP/CoP2/CoP3, Advancer/Oracle approximate same parent geometry, potentially other original variants; after exact separate candidate build, actual CoP3 warm/cold visible icon/type/count must be legible and actual P0 CoP baseline plus representative other profiles retested; requalify any prior impacted visual receipts and final pure Full33 normal. No full-matrix blanket PASS, no guessed alpha increases, no physical-input/gameplay defect inference beyond visual draw order.
