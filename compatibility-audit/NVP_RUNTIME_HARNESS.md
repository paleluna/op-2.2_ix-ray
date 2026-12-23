# D_NVP runtime probe — guarded, disposable DEV only

## Ready after wave3 build and previous probe restore

Harness: nvp_runtime_probe.py. SHA256 d598fa5f975af742d21d67b7968be506089b2ae0f6171239acca1c1d12424894. No game launched or DEV file modified by this agent. Current DEV has another chrdiag probe (anchor guard correctly refused live syntax generation). Both complete generated chunks compile-only PASS using actual DEV xrLua.dll against known clean binder SHA f2d6e858f5118abfcf5c9d65596f3315874c70b65d4699989ef76b1b6418f722; final generated spawn/equip hashes in verification-final.json. Python AST passed. Isolated synthetic mock apply, exact-byte restore, idempotent restore, collision/refusal on foreign binder or fixture, verified fixture removal passed. Mock directories/logs are explicitly NOT game evidence.

### Baseline actual spawn test (no config fixture)

Stop game and restore any previous binder probe FIRST. Ensure wave3 DLLs with NVP Lua API are deployed in dedicated DEV. Use a fresh disposable new game, not a regular save. Choose a unique tag.

PowerShell:

    $dev = 'D:\2. Games\2. InstalledGames\ОП-2.2. dev'
    $probe = 'C:\2. Git\op-2.2_ix-ray\.local\agent-staging\nvp-runtime\nvp_runtime_probe.py'
    python -B $probe --game-root $dev --mode spawn --tag nvp_wave3_spawn --dry-run
    python -B $probe --game-root $dev --mode spawn --tag nvp_wave3_spawn --apply --disposable

Launch fresh DEV world through existing root harness. The actor binder runs this probe after 500 completed actor updates. Each actual server object (nv_bad, nv_good, nv_bast, device_nvp_kat_eye) gets its own ID and is spawned into actor inventory via real alife:create. Wait for live client, actual ownership, five stabilization updates, then assert real CSE and client CLSID=device_nvp, original section, is_pnv true, actual CInventoryItem in ruck, no slot relocation. All 26 physical slots and active slot must equal pre-test snapshot; existing current PNV state and native NV logical status unchanged. Actor and outfit is_pnv false. Current PNV nil/valid view follows original selection and is not modified in baseline. All four prove actual C++ factory + Lua export on real objects, not a mock.

    python -B $probe --game-root $dev --mode spawn --tag nvp_wave3_spawn --check-log
    # STOP game before restoring.
    python -B $probe --game-root $dev --mode spawn --tag nvp_wave3_spawn --restore

Check-log requires four distinct ordered real LIVE entries and a unique PASS; if test failed/timed out, inspect actual logs and still restore. Log lives at DEV/_appdata_ixray_/op22_nvp_nvp_wave3_spawn_spawn.probe. Do not save this throwaway world. No auto-delete/release of spawned items: avoid triggering quest cleanup side effects. Close test game without save.

### Optional separate equip/live availability fixture

Use an independent fresh disposable game, after baseline restore. Native inventory CInventoryItem::Load defaultRuck true for non-HUD item; no safe Lua Slot() setter exported. Fixture temporarily creates only mod_system_zzzz_op22_nvp_probe_<tag>.ltx in DEV configs:

    ![nv_bad]
    default_to_ruck = false

No invented item, class, PPE, or persistent config edits. Inventory::Take may auto-equip into allowed empty slot; CanPutInSlot(..., bAllowReplacement=false) never displaces a resident item. Probe requires original physical13 empty, no selected legacy PNV, existing native NV effect OFF, actor no_pnv info absent before spawning. If occupied or restricted, writes SKIP and does not spawn fixture; --check-log refuses skipped fixture as proof. Guards verify real DLTX effective key and passive slot13. All unrelated slots and active slot remain exact. Never forcibly clear a slot or move equipped gear.

    python -B $probe --game-root $dev --mode equip --tag nvp_wave3_equip --dry-run
    python -B $probe --game-root $dev --mode equip --tag nvp_wave3_equip --apply --disposable
    # launch separate fresh DEV world
    python -B $probe --game-root $dev --mode equip --tag nvp_wave3_equip --check-log
    # STOP game before restoring.
    python -B $probe --game-root $dev --mode equip --tag nvp_wave3_equip --restore

Expected: actual nv_bad client inventory InSlot and exact actor:item_in_slot(13) ID; current device section nv_bad, original Lua CNightVisionDevice view; enabled=false prevents turn_on; enabled=true and turn_on then active and actor:night_vision_enabled true after 40 completed updates; disabling active gate stops; bounded retry after PPE fade verifies re-enable restart; turn_off and native status false; enabled restored true. Other slots, including OP shotgun14, biodev15, outfit7, unchanged. If story no_pnv info changes, abort rather than override it. The optional fixture changes pickup config only for this disposable test, and is CAS removed along with exact binder restore afterward.

### Proof limits / evidence

CSE_Abstract:clsid() wraps actual script_clsid. Global clsid.device_nvp is registered from exact factory string. Client game_object:clsid() wraps native object CLSID. Successful native CNVG::net_Spawn requires dynamic_cast<CSE_ALifeItemNVDevice*> and R_ASSERT; thus matching server/client enum and actual successful client spawn with is_pnv demonstrate correct real server/client class bridge. Luabind class_info(object).name may show static base class view for server object (local pointer_converter uses compile-time T); logged for observation, not asserted to equal concrete derived class. Class_info of Lua-owned NightVisionDevice view IS checked. All tests are real runtime assertions only when root actually launches DEV; compile-only and synthetic fixture evidence do NOT count as gameplay. actor:night_vision_enabled() calls native CNightVisionEffector::GetStatus (logical state), not pixel capture. Visual PPE confirmation should be through actual screenshot or root native trace if needed. No original save ABI or original checkpoint compatibility claim. New IX save/load/offline checks belong to a separate subsequent explicit persistence probe; this harness executes no save commands.

### CAS & safety

Python only accepts roots named * dev with validated gamedata/appdata paths within the root. --apply requires --disposable flag. Unique tag and no pre-existing log/backup/fixture required. Compiles full generated Lua before any apply. Scope is one binder and (opt-in equip only) one unique temporary DLTX file; before/after SHA256 recorded in .local/nvp-runtime-probe/<tag>/<mode>/hashes.json. Restore validates all records and current data before any write/removal; refuses changed files to avoid overwriting concurrent work. Stop game before apply/restore. No recursive deletion, no Git operation, no executable launch by harness. All synthetic self-tests are under staging and should not be copied as game logs.
