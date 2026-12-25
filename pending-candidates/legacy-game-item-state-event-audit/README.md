# Legacy game-item event + inventory selection API: HOLD

**Static evidence only. No patch and no runtime test.**

## `on_state_change`
The original binder vtable hook is real: slot `+0x60` dispatches the Lua callback with one `u32`, before native state assignment. It is not a polling API. The common hook is `FUN_180907390` calling `FUN_180671890` and then `FUN_180907d20`; original derived callers can adjust the delivered state. On current IX, the tempting common hook is `CHudItem::OnStateSwitch`, but direct non-event reapplication and nested event/binder lifetime need separate review. Only the authored camera and detonator have active overrides; the minigun binder is a query consumer. Camera success gives info portions, so synchronous callback lifecycle is not independently proven; detonator invokes the missing two-argument inventory selection API. Never emit unmapped state `255` as an event.

## `activate_slot(slot,bool)`
Original registration exposes both one- and two-argument wrappers. The original bool bypasses the selected slot block counter **only**; it does not skip ordinary deactivation. Its next-slot updater does not recheck the block counter after accepting the request. Current IX's `bForce` changes activation timing, and `ForceHide` is an animation option. Current normal update also rejects a blocked pending item, so a trivial bool-forwarding overload or first-check-only patch is not semantically valid. Eight authored `true` callers remain (six in `hide_wpn.script`, one dialogue, one binder) and seven one-argument callers.

A faithful port would need a transient, specific pending selection authorization and proof of every replacement, ownership, cancellation and reset path without changing modern/one-arg behavior or persistence. This is intentionally held rather than introducing a global bypass or unproven request state.

The JSON gives original addresses, exact source line anchors, authored call counts and inspected file hashes.

## Supplemental source evidence (Wave19)

`OFFLINE_ORIGINAL_CALLBACK_DISPATCH_EVIDENCE.json` remains immutable because the Wave19 selection proof references its exact SHA. See the accompanying `OFFLINE_SYNCHRONOUS_CAMERA_CHAIN_AND_PROXY_AUDIT.json` for the new native/Lua/ XML anchors and hashes.

**Verified synchronous camera path:** `bind_fot.script:415-434,513-524` -> `_g.script:222-224` -> `CScriptGameObject::GiveInfoPortion` -> `CInventoryOwner::TransferInfo` -> synchronous `OnReceiveInfo`, `RunScriptActions` and recursive info disabling (`inventory_owner_info.cpp:95-100,144-171`). `InfoPortion.h:65` -> `PhraseScript.cpp:129-141` actually calls configured Lua functors directly. One real camera goal, `foto_strelok_done`, has action `nano_suit_moduls.vol_sms` in `info_volazar.xml:159-161`. Actor info callbacks also execute immediately (`actor_communication.cpp:230,253`) and `bind_actor.script:650-666` dispatches info-specific callbacks and broad quest/task code. This proves synchronous Lua reentry reachability, not that a specific camera object has actually been destroyed.

**No equivalent existing proxy found:** current native `GE_WPN_STATE_CHANGE` goes straight to the virtual state setter and derived effects, with no script-binder completion event; `hud_animation_end` reports a completed animation and may itself request a subsequent state; `weapon_fired`, jam/zoom/no-ammo/magazine events are selective parent callbacks at other lifecycle points; slot/belt/ruck callbacks describe placement; scheduled binder update is polling and can miss repeated or transient states. None matches the original pre-set state callback's timing and coverage.

Wave19 `activate_slot(slot,bool)` is an independent selection API candidate, not evidence that the full synchronous item callback is safe. Keep `on_state_change` held rather than inventing a post-transition or global hook.
