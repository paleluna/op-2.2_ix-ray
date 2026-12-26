# Проверки и тесты

Тесты здесь неоднородны: Python и C++ модели, статические проверки, анализ сохранений и настоящие игровые диагностические сценарии. Нельзя запускать все подряд на основной игре. Прочитайте заголовок и аргументы нужного файла; если он требует DEV, сборку, тестовые сохранения или диагностический режим, используйте отдельное подтверждённое окружение.

| Что проверить | Примеры |
|---|---|
| Патчи и форматы без игры | [test_patchset.py](test_patchset.py), [inventory-contract-model.py](inventory-contract-model.py), [frameline-geometry-selftest.py](frameline-geometry-selftest.py) |
| Сохранения и структуры | [audit_save_envelope.py](audit_save_envelope.py), [test_safe_autosave_native.py](test_safe_autosave_native.py), [verify_save_info.py](verify_save_info.py) |
| Lua/native контракты в отдельных сценариях | [assign_story_id_runtime_probe.py](assign_story_id_runtime_probe.py), [item_belt_runtime_probe.py](item_belt_runtime_probe.py), [gbox_persistence_probe.py](gbox_persistence_probe.py), [level_transition_runtime_probe.py](level_transition_runtime_probe.py) |
| Путеводитель | [test_guide_report_launcher.py](test_guide_report_launcher.py), [test_guide_report_ui.cjs](test_guide_report_ui.cjs), [сервер отчётов](../tools/test_guide_report_server.py) |

Текущая точная [проверка переносимых дельт A05/A06](../pending-candidates/wave30-a05-nightly-exact-source/verify_exact_candidate.py) не запускает игру. [Синтетическая проверка ширины клиентского поля A62](test_a62_client_packet_width.py) демонстрирует отличие формата от старого проверяющего инструмента; для неё не нужны игровые сохранения.

Результат фиксируется вместе с версией, хешем, шагами, ограничениями, условиями прохождения и ссылкой на первичную квитанцию. [Состояние адаптации](../docs/STATUS_RU.md) показывает, почему «синтетика PASS» и «реальный игровой сценарий PASS» различаются.
