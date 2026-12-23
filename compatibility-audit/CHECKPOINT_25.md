# Checkpoint 25 — inventory visitor return contract

- [Runtime 25](../docs/RUNTIME_TEST_25_INVENTORY_CALLBACK.json): new is_empty_ruck native patch built and reached game; before actual monster probe, nondeterministic early `C++ exception` in `CScriptGameObject::IterateInventory`, luabind `proxy_functor_caller<bool>`. 100 completed actor updates. This is a separate earlier barrier, not evidence that native empty ruck is wrong. StopOnFatal worked (43.3 seconds), stack captured, temporary probes restored by hashes.
- Existing `op22_compat.each_item` wrapped a void OP visitor in an IX bool iterator and omitted return. Exact callback contract now `visitor(item); return false` (continue all, even if void visitor itself returns a value). [Patch](../patches/op22-each-item-bool.patch), [Lua 5.1 mock](../docs/EACH_ITEM_BOOL_TEST.json): before fails bool contract, after visits all three. No exceptions swallowed. Retest required to establish actual runtime causality, then verify monster empty/nonempty cases.
- Local repo/dev only; no Git history changes.

- Retest: [same exception after bool fix](../docs/RUNTIME_TEST_25_INVENTORY_CALLBACK_RETEST.json), at the same NPC binder; bool correction is independent, not causal. Temporary trace probe rethrows original error with Lua traceback, no suppression.
