# Wave21 FAST TEST ONLY - starting intro

Unpromoted; never apply to normal/production aliases or original game. The isolated FAST alias copies verified normal a05 configs, then replaces only `intro_dream2` video item with a 0.25s native image. `global_wnd`, tutorial name, `play_each_item`, pause state and original `intro_dream.on_stop` are preserved. No synthetic quest flags, direct callback, or script edits. Shared normal a05 scripts retain authored wake-up timers 3.5 + 3 + 23 seconds and `enable_ui`. Separate empty appdata, separate fsgame.

Native evidence: `UIGameTutorialSimpleItem.cpp` reads `length_sec` and uses `Device.dwTimeContinual` in `IsPlaying`; `OnRender` starts item clock. No guard key means item can stop; `CUISequencer::Next` calls virtual `Stop()`, which restores pause and calls inherited stop callback. Video item ignores length_sec. Static verification only; normal runtime route, callback and controls must still be verified through actual FAST launch. Normal a05 intro, configs, scripts and fsgame unchanged.

Do not include in production patch chain or present FAST saves as normal intro verification. Test-only movie content has intentionally been omitted; normal intro video coverage is separate.
