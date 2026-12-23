# Positive disposable inventory runtime fixture (06–08)

## Proven legitimate pickup path

- DEV `gamedata/configs/misc/artefacts.ltx:29` `af_medusa:artefact`; `configs/defines.ltx:122–144` `[ARTEFACT]:base, immunities` with class ARTEFACT, 1×1 grid and `belt=true`, no configured item slot, no quest flag. `af_medusa` not in `protected_items.script` list and not in wildcard patterns :204–228. Runtime also checks effective protection and quest flag before spawning.
- IX `inventory_item.cpp:148–168` loads slot (absent→NO_ACTIVE_SLOT), belt flag, quest_item default false, `default_to_ruck` defaults true for belt items. Therefore normal spawn without an override may land in ruck. Temporary **one-line DLTX** `![af_medusa] / default_to_ruck = false` changes pickup preference only for disposable test session. Verified exact existing mod syntax in `mod_system_ixray.ltx:33–35` (same section visual override) and :128–134 (default_to_ruck false for ordinary pickup sections). Installer uses a unique temporary `mod_system_op22_runtime_inventory_<tag>.ltx`, leaves existing configs untouched. Runtime reads actual effective system_ini flags, refuses spawn if override absent or slot/quest/belt flags inconsistent.
- `Inventory.cpp:267–386` native Take path: new inventory item place undefined (`inventory_item.cpp ctor :55–58`; saved item load :852 only for existing saved placement). Actor's `Actor_Events.cpp:91` Take(strict=true), undefined new item then if !RuckDefault tries configured slot (none) then `CanPutInBelt`, then native Ruck fallback. `CanPutInBelt :1658+` requires belt/usefulness/space; actor constructor `Actor.cpp:199` enables belt; DEV system.ltx:263 max_belt14, no explicit slot_active_1, volume system disabled. Actual positive placement remains runtime-verified only, not assumed.
- OP established `amk/amk.script:47–63 spawn_item_in_inv(section,npc)` invokes legitimate `create(section, actor position, level/game vertices, actor id)` and returns server object. `_g.script:232–234 create` delegates `ai:create`. Probe calls this exactly once after guards; uses returned real server ID, not section lookup or a substitute item. No quest info flags, no forced UI/physics/ownership packet or forced equip. If native pickup lands RUCK, prints PARTIAL and does not force placement.

## Commands for root (disposable new game ONLY, no user save loaded or saved)

```powershell
$h = 'C:\2. Git\op-2.2_ix-ray\.local\agent-staging\actor-events\inventory-narrow\runtime-positive'
$dev = 'D:\2. Games\2. InstalledGames\ОП-2.2. dev'
$state = "$h\state-positive-01"
$tag = 'wave5_medusa01'
python "$h\inventory_positive_installer.py" --game-root $dev --state-dir $state --tag $tag --disposable-no-save --spawn-disposable-medusa --plan
python "$h\inventory_positive_installer.py" --game-root $dev --state-dir $state --tag $tag --disposable-no-save --spawn-disposable-medusa --apply
# Separate root-run: start fresh temporary world only, no save.
Get-Content -LiteralPath "$dev\_appdata_ixray_\op22_inventory_06_08_$tag.probe"
# Stop/discard test world before restoring temporary files.
python "$h\inventory_positive_installer.py" --game-root $dev --state-dir $state --restore
```

Installer creates only temporary binder hook, probe module, and one DLTX file; exact before/after hashes for binder and new module/DLTX hashes saved in state manifest. Exclusive create rejects existing probe/evidence/override; all three targets prevalidated before restore writes, exact original binder restored, unchanged temporary module and DLTX removed, evidence retained. Fresh state/tag and no concurrent binder edits. Prefix guards reject foreign runtime probe.

Fixture first performs 06 clear smoke (active unchanged twice, private counter coverage PARTIAL) and 08 iterator binding smoke. Requires actor belt **empty** and no existing owned af_medusa, actual protected-items check false, effective DLTX and inherited flags verified. Snapshots existing actor IDs, parents, sections, belt/ruck/slot placement. Creates ONE disposable server artefact; waits 15 seconds for same returned ID on actual native belt. Requires same owner/section, exactly one belt item, checks pre-existing actor IDs/placement unchanged before nested move; then actual `iterate_belt` callback calls RUCK and validates exact item ID, section, condition, parent, resulting belt/ruck counts, each initial belt ID once, unsupported dest false, repeated RUCK false without duplicate. Checks existing item placement again. No existing item moved. Does not delete test item afterward; discard disposable game.

Expected `SPAWN_REQUESTED actual_server_id=...`, `SPAWN_ON_BELT actual_id=...`, `MOVE PASS id=... same_section=true same_condition=true same_parent=true snapshot_unique=true repeat_false=true`, `MOVE=PASS actual_disposable_id=... original_items_unchanged=true`. If belt occupied, target preexists, flag/protected mismatch, pickup ruck, no appearance or unrelated inventory change, `MOVE=PARTIAL` and no forced placement. Startup or malformed actual event may fail. Missing marker = not proven, no fake pass.

## Offline verification

- Installer synthetic tests 7 groups PASS: LF/CRLF exact restore/idempotence, conflicts in binder/module/DLTX prevalidated, existing evidence/override collision unchanged. Only staging-created fictitious DEV trees.
- Lua synthetic model 8 scenarios PASS: expected positive flow, belt occupied, af_medusa already owned, override ignored, protected, native pickup to ruck, missing actual ID, unrelated inventory change. Verifies no existing item moved and no extra create attempts; not executed in real engine. Dedicated evidence sink works independently of log.
- Hash manifest `positive-sha256.json`. Do not claim positive gameplay acceptance until actual root-run evidence shows same returned server ID and MOVE=PASS.

No live file changes, no game/build execution by this agent.
