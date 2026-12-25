# OP-2.2 / IX-Ray — pre-stage alias guard

Use this before binding or copying any new isolated diagnostic/fixture. It is a read-only source check; it never opens or changes DEV, the original game, registry, save, binary, or process. It catches the A56 and A55 alias failures before a launch.

Run from repository root with Python 3.13 (or compatible Python 3.10+):
    
    python pending-candidates/fixture-alias-preflight/verify_fixture_aliases_v2.py <exact-candidate-manifest.json>

Exit 0 = PASS; exit 1 = actual mismatch; exit 2 = invalid/incomplete manifest/PAYLOAD (do not stage). JSON reports exact manifest/fsgame/postimage SHA, literal file/line, expected and actual path, guard modules. A PASS is not a game/runtime compatibility result. The v1 checker is preserved for the already-sealed A55b receipt.

Checklist:
1. Seal fresh target aliases in manifest, distinct from source / earlier refused fixture. Never reuse an app with state.
2. Run this validator. All exact postimages and signed fsgame are validated; APP/SCRIPTS/CONFIG root paths and dependent save/log/screenshot/settings paths must agree. Legacy single-module schema checks signed module and patch additions; if an alias-shaped token appears in added patch text, supply full reconstructed postimages.
3. Independently validate canonical source/target tree hashes, patch replay and actual engine Lua syntax. This checker cannot validate runtime dynamic string concatenation, dynamically loaded files, unchanged base-tree hooks, or prove that a guard function is invoked; require exact extracted guard mock and actual initialization marker. Stable file/module names such as op22_a34_... are intentionally not treated as filesystem aliases.
4. Bind exact native candidate binaries and exact isolated gate/config. Rerun after each alias rename, rebasing or postimage reseal.
5. Runner verifies actual staged fsgame/source hashes, isolated app is empty except signed seed/intents, no concurrent process, and alias guard/gameplay_ready evidence. If absent, stop; do not treat lack of action as production bug. No bypass of guard; new immutable correction only.

Regression coverage: A56 refused, A56b passes (6 scripts); A55 refused, A55b passes (5 scripts); A48 passes, A46 legacy patch/module passes, A52 cold and save pass. Full exact results in ALIAS_PREFLIGHT_REGRESSION.json. A55 has six unique stale locations and eight checks (two fsgame locations checked both structurally and by literal). A56 two stale locations.

This is source-only tooling, not a production patch. See seal_alias_only_a55b.py for an exact immutable alias-only reseal example. The refused partial first attempt is preserved separately and has no final manifest, never stage it.