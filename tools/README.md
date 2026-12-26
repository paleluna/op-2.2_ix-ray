# Инструменты разработчика

Запускаются из корня репозитория, после проверки доступной рабочей среды и параметров. В скриптах, изменяющих игру или исходники, сначала читайте ограничения и используйте только выделенную DEV-копию.

| Задача | Инструменты |
|---|---|
| Проверка исходников и сборка | [build_preflight.py](build_preflight.py), [verify_native_patch_chain.py](verify_native_patch_chain.py), [build_ixray.ps1](build_ixray.ps1) |
| Проверка результатов сборки и символов | [verify_local_build.py](verify_local_build.py), [read_pdb_ids.py](read_pdb_ids.py), [verify_pdb_archive.py](verify_pdb_archive.py), [resolve_stack_rvas.py](resolve_stack_rvas.py) |
| Подготовка и точное применение правок | [prepare_patchset.py](prepare_patchset.py), [deploy_native_exact_patch.py](deploy_native_exact_patch.py), [deploy_gamedata_exact_patch.py](deploy_gamedata_exact_patch.py), [stage_local_build.py](stage_local_build.py) |
| Отдельный запуск игровых проверок | [run_dev_newgame_test.ps1](run_dev_newgame_test.ps1), [launch_wave15_manual.ps1](launch_wave15_manual.ps1). Исторические версии, не универсальный запуск игры |
| Путеводитель и локальные отчёты | [build_guide.py](build_guide.py), [verify_guide.py](verify_guide.py), [guide_report_launcher.py](guide_report_launcher.py), [guide_report_server.py](guide_report_server.py), [test_guide_report_server.py](test_guide_report_server.py) |
| Графы | [update_compat_graph.py](update_compat_graph.py), [finalize_graph_view.py](finalize_graph_view.py) |

Текущие отдельные исходные дельты A05/A06 можно читать и сверять через [verify_exact_candidate.py](../pending-candidates/wave30-a05-nightly-exact-source/verify_exact_candidate.py); этот инструмент ничего не применяет. Остальные `*_patch.py` — точечные исторические инструменты. Не запускать все подряд. См. [инструкцию разработчика](../docs/DEVELOPER_START_RU.md).
