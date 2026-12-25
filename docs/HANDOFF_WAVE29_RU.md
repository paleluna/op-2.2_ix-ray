# Передача Wave29 Full33 V4 на другой ПК

Последняя завершённая игровая проверка Dot от 25.12.2026, 03:18 МСК — [A61d](WAVE29_FINAL_V4_A61D_NATIVE_SLOT14_CONTEXT_HOTKEY_SAVE_VERIFIED.json). В инвентаре проверены контекстные действия, горячие клавиши и запись сохранения. Следующий шаг — загрузить **slot14_probe_post** в новом процессе. Подтверждения холодной загрузки пока нет. Стрельба, физический ввод и полное прохождение остаются за рамками теста.

Ранее пройдены [R1, открытие и закрытие инвентаря](WAVE29_FINAL_V4_R1_NATIVE_INVENTORY_OPEN_CLOSE_VERIFIED.json) и [A65cv2, аптечка и радиация](WAVE29_FINAL_V4_A65CV2_NATIVE_MEDKIT_SIGNED_RADIATION_VERIFIED.json). [Обычный профиль](WAVE29_FULL33_V4_UI_NORMAL_A01_QUALIFIED_STAGE_VERIFIED.json) оставляем чистым. История по датам находится в конце [журнала](../compatibility-audit/CURRENT_WORK.md).

## Перенос

1. Получить ветку в PowerShell командой `git clone -b feat/op22-wave20-29-handoff git@github.com:paleluna/op-2.2_ix-ray.git C:\git\op-2.2_ix-ray`.
2. Перенести исходную DEV-папку `C:\project\ОП-2.2. dev` с тем же путём. Если на втором ПК уже есть идентичная база DEV с gamedata, достаточно перенести поверх отдельной копии базы содержимое локального Wave29-A61d.zip. В архиве пути от корня C, включая project и git, бинарники V4, профили normal и A61d, исходный 12334.scop и отчёты. В нём нет базовых игровых ресурсов. Не заменять существующие рабочие профили. Проверить SHA256 архива до распаковки — 65dc80a80bf6a7000fcbd9d31f78ee1ea6714f3f65c01b110bd1274ea3255fb7.
3. Из корня репозитория запустить проверку сохранения с Python 3.13 x64. Ожидается NATIVE_POST_CUSTODY_AND_PHYSICAL_SLOT_PASS.

~~~powershell
python pending-candidates/wave29-a61d-latest-default-ui-source-only/verify_slot14_save.py --expected-post-sha 1f99989d72dce0c96a9629db2e9d31711385ecdfcb36d8f74c4b56fe58df53e3
~~~

## Следующий тест

Сохранить вместе post, seed и op22_a39_slot14.expect. Не повторять создание. Закрыть другие экземпляры движка. Команда ниже составлена по журналу запуска и полю native_launch_cold из [манифеста A61d](../pending-candidates/wave29-a61d-latest-default-ui-source-only/manifest.binary_bound.sealed.json). Она ещё не проверена на втором ПК.

~~~powershell
Set-Location 'C:\project\ОП-2.2. dev'
& .\bin_ixray_wave29_full33_ui_profiles_v4_candidate_a01\xrEngine.exe -fsltx fsgame_wave29_slot14probe_a61d.ltx -r2 -autotest -autotest_warmup 7200 -autotest_frames 300 -autotest_timeout 360 -autotest_hash -autotest_cmd 'rs_fps_limit 30;rs_main_menu_fps_limit 30;keypress_on_start 1;start server(slot14_probe_post/single/alife/load) client(localhost)'
~~~

В новых строках _appdata_ixray_wave29_slot14probe_a61d/op22_a39_slot14.probe проверить COLD_NATIVE_SLOT_CUSTODY_PASS, NATIVE_HOTKEY4_PASS и NATIVE_HOTKEY2_PASS с cold=true, затем COLD_SLOT14_LIFECYCLE_PASS. Сверить 18 предметов, ID 1194 в слоте 14 и 6034 в слоте 2, код завершения и свежий лог. Повторить проверку SHA сохранения. Записать результат в журнал.

## Для работы с исходниками движка

В корне репозитория при отсутствии .local/ixray-source восстановить чистую базу. Последняя команда применяет 127 групп к 207 файлам. Для уже подготовленного дерева использовать проверку без --restore-clean.

~~~powershell
git clone https://github.com/ixray-team/ixray-1.6-stcop.git .local/ixray-source
git -C .local/ixray-source checkout --detach ebfe2458295a73b4e3e1c011576a5f621f629ce4
python tools/verify_native_patch_chain.py --restore-clean
~~~

## Постоянный интерактивный путеводитель проекта

После переноса Git-репозитория запустить `OPEN_GUIDE.cmd` или открыть [guide/index.html](../guide/index.html) двойным щелчком. Путеводитель автономный и не требует установки сервера. Настроить локальные пути DEV и оригинала в настройках путеводителя. Содержимое строится из существующих отчетов, графов, исходных документов и истории Git; не считать кандидаты подтвержденным прохождением.

После каждого значимого этапа адаптации обязательны обновление первичных отчетов, пересборка `python -B tools/build_guide.py` и проверка `python -B tools/verify_guide.py`. Для галереи передавать только подтвержденные локальные пути игровых файлов после завершения копирования; не изменять игру. Полный порядок: [guide/MAINTENANCE_RU.md](../guide/MAINTENANCE_RU.md) и [AGENTS.md](../AGENTS.md).
