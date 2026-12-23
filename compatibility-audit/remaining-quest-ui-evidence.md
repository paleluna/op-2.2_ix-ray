# Independent remaining quest/UI/data API audit (post-wave 2)

`remaining-quest-ui-priority.csv` has ten grouped actionable entries, not ten confirmed crashes. `remaining-quest-ui-exclusions.csv` records false-positive or already-restored APIs and out-of-scope entries. Evidence references original OP decompilation addresses and actual current dev Lua. Main original DLL SHA256 matches decompilation `9ae0ad19a48aeab09e9f78b96dafe72cbbe4543bda2f2221c3f7a30dbfc5fe4d`, including PE literal recovery. No live edits/build/game.

## Key next milestones

1. Quest articles: first make `article_exist` available. `arc_diary` checks before adding; `diarys_ids[id]` is already set before the article insertion, so failure could leave quest state half-updated. Do not no-op add. Original `add_article_text` modifies per-save extra article text keys; original article records step by 0x40 with ID at +0x18 and dynamic data at +0x28. Modern IX ARTICLE_DATA serializes regular ID/time/read/type only. Restore display, serialization and duplicate checks together. Predicate patch retains exact ID comparison, avoids creating registry under absent ALife. Test known existing article ID and missing ID, compare diary/registry; invalid NPC/item false.
2. Unique storage keys: original generate_uuid is not RFC4122 (32-char custom string, 28 uppercase alphanumerics), confirmed from original PE pointer. Do not generate patterned short keys or reuse existing IDs. Actual safe/container storage keys must not collide across save reload.
3. Armor init: old include_file mutates temporary CInifile via load. Current modern DLTX parser merges data on load and inserts into DATA; repeated loads can produce duplicate sections or miss override dependency. Safer narrow alternative for sole observed caller is parsing one combined includes document with existing create_ini_file from game_config, then iterate_sections. The staged iterator is exactly two args/all sections, unlike section_for_each. Test count and owner identity; callback must not mutate traversed INI during iteration (same original risk).
4. Save metadata: precise original chunk 0xC version byte and developer bool already established in `14-is-dev-mode-evidence.md`. Old wrapper stores saved mode, not active launch. New launch flag alone cannot fix save menu marker.
5. UI: sleep spin custom widget and ID semantics matter because caller stores explicit hours as IDs. Options profiles are separate whole-feature subsystem; avoid exposing blank profiles as cosmetic fixes. HUD SetCustomText clearing is used on actor death too and can be a future crash outside photo quest. CUIStatic.SetHintText has direct native actual field, unlike current UIHint exported same name.
6. Quest relation: old setter maps enum to configured personal goodwill and clamps through personal registry. IX SetGoodwill equivalent; ForceSetGoodwill alters net of community components so not equivalent. Original packet spawn-story mutation is separate from known fixed object-story mapping (spawn graph registry vs entity ID).

## Staged candidates

- 15-article-exist.patch SHA 8738583282bb8b355cbe0f301f8d34d0a360435b04984e35b635c4502acb03b4
- 16-iterate-sections.patch SHA 473b2133f9ee6ba581613e6ebd4f8d675d8fb33ad0c51ee0d1318c5c30a9a022

Both passed individual and combined read-only patch check. SHA before/after source hashes in individual JSON manifests. They are static candidates, not compiled or runtime-tested. No mutating API patch in this audit.
