# Checkpoint 37 — dirty GBOX save/load

Реальный тест без ручного flush прошёл обе фазы: отдельный `op22_gboxdirty01.scop`, ID 39202, восстановлен packet и binder. [Доказательства](../docs/RUNTIME_TEST_37_GBOX_DIRTY_SAVE_LOAD.json). Следующий независимый P0 после восстановления: `key_handlers:215 id_to_action_name` отсутствует при настоящем keyboard callback. Передан агенту. Сборка с шестью новыми патчами выявила C++ const getter для luabind property CNVG, исправление подготовлено отдельно. Legacy PNV и callback behaviour ещё не протестированы.
