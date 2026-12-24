# Optional Wave14: native original nullable text font contract

**REVIEW ONLY. Not deployed, compiled or runtime-tested.** Do not include in current Wave13; exact narrow XML charger patch already physically verified and stays as-is. Revisit only when root chooses next native build. No broad XML rewrite, global font substitution, new asset or sibling parser.

## Exact delta

Single source `src/xrUI/UIXmlInit.cpp`, pinned IX commit `ebfe2458295a73b4e3e1c011576a5f621f629ce4`, current Wave13 chain source SHA256 `7c31189d8510ce27e8dd0e9d0cb0719af8e7e0832326b9e2d06cf32c54ebd360` (full bytes, existing other UI modifications retained). Only replace `R_ASSERT4(pTmpFont, ...)` plus unconditional `pLines->SetFont(pTmpFont)` with conditional `if (pTmpFont) pLines->SetFont(pTmpFont)`. Source after `a11d716c1afb772e0c501ad3dc42305e1b13166471a42754d6e902db5a11d17e`. Patch SHA `2e1e3a03329cfd9192ea3c84889fb65db7e7e984ab1b46645c51ff2eb682d098`; exact CRLF-aware replay before→after and reverse byte model PASS. No source path, registry, font/color, alignment, gradient, text, shadow, lazy default, caller or resource change. Unknown nonempty named font still passes through untouched FindFont/GetFont validation; not silently converted to default.

Original decomp `bin_decompiled/modules/xrGame.dll/pseudocode.c` under DEV, SHA `5925245a354098fe92a3f2d4ee57c9bfec131a22bf96c402b940a3169f0b39cb`, original `FUN_180b042e0` conditional SetFont, `FUN_180b04cf0` nullable `font` attribute and white default, `FUN_180b04670` original static wrapper, `FUN_180b40570` lazy null font to `ui_font_letterica16_russian` before SetText. Original exact charger font registry and asset evidence `compatibility-audit/CHARGER_ORIGINAL_FONT_REGISTRY_EVIDENCE.md`. Current IX `CUILines::SetText` already lazy `letterica16` mapped to established equivalent registry config and actual TTF. Missing/empty inline font leaves previously assigned font intact, same as original. No generic fallback and no copying unused `<font>` sibling from static XML.

## Reproduction (read-only)

```powershell
$r='C:\2. Git\op-2.2_ix-ray'
$kit="$r\pending-candidates\wave14-nullable-text-font"
python -B "$kit\stage_nullable_text_font.py" --repo $r --out $kit
$dev=(Get-ChildItem -LiteralPath 'D:\2. Games\2. InstalledGames' -Directory|? Name -like '*2.2. dev').FullName
python -B "$kit\verify_nullable_text_font.py" --repo $r --decomp "$dev\bin_decompiled\modules\xrGame.dll\pseudocode.c"
python -B "$r\tools\deploy_native_exact_patch.py" --patch "$kit\op22-native-nullable-text-font.patch" --manifest "$kit\NATIVE_NULLABLE_TEXT_FONT.json" --verify
```

Source-extracted control model PASS 10 outcomes: missing XML node returns false/no writes; explicit valid font applied (also replaced previous or empty text); absent inline retains previous font; no prior + real text lazily chooses `letterica16`; empty no font remains null until subsequent SetText; no prior+later text lazy; existing font and color preserved; invalid named font validation untouched. This is a source model, not native execution. Actual post-fix color/gradient/shadow/native UI capture and dynamic label updates must be checked in next build. `SetTextGradient` guards null, text/shadow/color/alignment/gradient mode setters are safe state writes; DrawInternal returns for empty text, and nonempty SetText chooses default. `GetVisibleHeight`/AdjustWidthToText may dereference null if called on an intentionally empty widget before a real SetText; this source-extracted test does not claim that early metric calls are safe. Keep original nullable semantics and investigate any actual pre-SetText metric call independently instead of guessing eager fallbacks.

Recommended Wave14 runtime gate: use isolated original no-inline charger XML copies (not production replacement), genuine charger open, timer set/update, dynamic empty→actual text and existing explicit font caption/button, visual/actual native font and white defaults; explicit inline color not altered. Existing Wave13 narrow applied XML should not be reverted on this candidate alone. Native build/UI lane owns runtime slot, no game/build invoked by stage/verify.
