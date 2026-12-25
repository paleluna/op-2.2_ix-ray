# Candidate: OP-2.2 16:9 loading sequence rectangle

**Offline data-only candidate; runtime validation pending.** Do not apply to a running game or original installation. No native patch or asset modification.

Observed during Wave20 a04 new game at 1920×1080: central loading image extends as vertical streaks through its lower third. The current isolated config XML and the existing DEV base/Wave18 16:9 XML are byte-identical. This inconsistency was not introduced by the Wave20 loading-pause patch. The original game's exact rendered appearance has not been verified.

Evidence:
- Active `ui/ui_mm_loading_screen_16.xml` central widget is 819×768, but its explicit texture rectangle is 1024×768 for `ui\\ui_load`.
- `ui_load.seq` is a cycled sequence of 15 existing 1024×512 DXT1 DDS files at 1 FPS (metadata and SHA-256 in manifest). The static fallback `ui_load.dds` is 1024×1024; IX-Ray takes the sequence path before its static texture fallback (`SH_Texture.cpp:472–519`, frame applied at :322–343; `SH_Texture.h:44–45` obtains dimensions from the currently bound surface).
- `dxUIRender.cpp:56–59` reports active texture resolution; `UIStaticItem.cpp:65–83` normalizes rectangle coordinates. Old vertical UV maximum 768/512 = 1.5 samples outside the image through the final third. Correct maximum 512/512 = 1.0. No resizing of widget, side panes, animation, progress/stage controls, or source textures.
- Other aspect/UI issues are separate: `ui/textures_descr/ui_mm_loading_screen.xml:2–4` maps both 4:3 image alias `ui_mm_loading_screen` (height 768) and progress bar alias (y=768, height 37) onto the same sequence. Standalone `ui_load_progress_bar.dds` is 268×37. Their observed behavior and original geometry require separate evidence and testing. This candidate intentionally does not change them.

Patch replaces only the central texture rectangle height, 768 → 512. The manifest binds exact bytes. Run `verify_loading_seq_rect.py --configs <isolated-config-alias> --textures <DEV/gamedata/textures>` to verify source digest, sequence order, all DDS frame headers and digests, UV bounds, actual Git application into a temporary copy, byte-for-byte target and reverse check. It never writes to the actual alias or textures.

Acceptance: after the player exits a04, use a separate config alias and isolated profile with existing verified Wave20 binaries. Start R2 at 1920×1080, compare screenshots of multiple sequence frames from new game and reload. Confirm no lower strip stretching, animation, stage/progress and surrounding layout behave as expected, and original gameplay lifecycle has no regression. Do not mark runtime passed until visually checked. 4:3 and progress bar remain explicitly outside this candidate.
