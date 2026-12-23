# Review-only save UI metadata package

Native/GUI candidate patches + SHA manifests, independent of the existing deployment patch chain. No complete copied original Lua or XML files included. Optional autosave and timestamp drafts in `docs/drafts` are not deployable by default.

## Read-only tests
Run `python tests/test_save_ui_metadata.py --game-root "$dev" --engine-source .local/ixray-source`. Test requires exact manifest before/after hashes and replays all hunks in memory if source is not yet patched. It executes only known candidate Lua in a fake FS/UI, disabling actual IO, OS, package and file-loading Lua capabilities. No files written. Native patch source commit and SHA are recorded; in-memory replay is not a compile or live proof.

Run `python tests/verify_save_info.py --game-root "$dev" --save op22_checkpoint31 --expect unknown --lzo-dll <local build bin>/lzo2.dll`. A real old IX-Ray save, not a synthetic file. Confirmed no SII 0xC in old file, exact SHA `414016d8eb26b50fa33f4feda1bbaea511de740a85cdf25a571593e387b536de`. Current unmodified wrapper exposes no dev_mode method; absence of chunk is proven independent of engine. After candidate build, runtime probe checks Lua nil and real UI label.

`tests/audit_save_envelope.py` uses read-only safe LZO decoding and optional 26 malformed-in-memory model cases. No invalid file is written or passed to engine. Structural envelope validation is not full nested CSE/Lua safety.

`tests/save_ui_metadata_runtime_probe.py` is explicit DEV-only apply/restore helper, not a read-only test. Use only after candidate compiled, on a unique test world/save name, following SAVE_UI_METADATA_REVIEW.md, and restore after the run. Protects old input and new reloaded-save SHA. Do not execute malformed files, rename original .sav, overwrite test inputs or delete existing saves. Existing source baseline and game files untouched by package.

Compatibility with older stable IX-Ray binaries: the UI checks `type(sg.dev_mode)=="function"` before calling. Absent method displays unknown, never false; real method errors are not hidden by pcall. Luabind class_rep::gettable returns nil on unknown member. Mock tests cover missing method and propagation of genuine native error.
