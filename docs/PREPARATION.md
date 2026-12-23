# Подготовка к этапу 4 (патч установлен только в dev)

## Состояние

Рабочий Git-репозиторий содержит графы и исследовательские артефакты, а не исходники игры. Поэтому изменения оформлены как **минимальный обратимый патч** с зафиксированными SHA256 исходных файлов. Сгенерированные полные файлы доступны локально в `.local/overlay/gamedata` (в Git не включаются). Не заменяйте ими основную игру. Пользователь самостоятельно делает ветки, коммиты, push и PR через Fork.

## Что исправлено в патче

| Файл | Изменение | Доказательство |
|---|---|---|
| `gamedata/scripts/op22_compat.script` | `save_as("")` вместо `save_as(nil)`, чтобы оставить путь, разрешённый при открытии INI; адаптер клавиатуры | IX-Ray `xrScripts/exports/script_ini_file.cpp:127–130`, `xrCore/Xr_ini.cpp:524–528` |
| `gamedata/scripts/binders/bind_actor.script` | Нативные OP-события сохраняются, при отсутствии используются IX `key_press` / `key_release`, действие вычисляется через `dik_to_bind(key)`; снятие обоих обработчиков | IX-Ray `xrGame/Level_input.cpp:180,231,617,634`, `key_binding_registrator_script.cpp:82–86`, `script_game_object_script.cpp:120–121` |
| `gamedata/scripts/binders/bind_ggun.script` | `local box = matrix(); pac:r_matrix(box)` вместо вызова без аргументов | `NET_utils.cpp:335`, `script_net_packet_script.cpp:153`, экспорт `matrix` |
| `gamedata/configs/mod_system_ixray.ltx` | Комментируются 17 override-блоков 15 секций, отсутствовавших в эффективной конфигурации по последнему логу | Лог 22.12 16:16:51: все 15 ошибок DLTX. Дублированные override-блоки отключены оба. `outfit_exo_m1` существует в `misc/unique_items.ltx`, но не загружается эффективным `system.ltx`; не подключать целый файл без проверки конфликтов |

Патч не создаёт фиктивных секций, не удаляет квестовую логику, не подменяет события пустыми заглушками. `infoportion_disable` и `on_object_hit` остаются отдельными задачами: их семантика/параметры не совпадают с ближайшими стандартными callback.

## Проверки

- `patches/PATCHSET.json`: SHA256 оригинальных и исправленных файлов.
- `patches/op22-lua-dltx.patch`: точные изменения (исходные CRLF и кодировка сохранены в diff).
- `tools/prepare_patchset.py`: воспроизводит overlay из dev-копии, никогда не записывает в игру.
- `tests/test_patchset.py`: проверит 4 пары SHA256, скомпилирует 3 изменённых Lua-файла библиотекой Lua 5.1 из IX-Ray, проверит mock контракты INI, клавиш, matrix и 17 отсутствующих DLTX-блоков.
- `docs/PATCH_TEST_RESULTS.json`: 11 пройденных проверок. Обратная проверка Git patch также прошла (`git apply --reverse --check --no-index --directory=.local/overlay patches/op22-lua-dltx.patch`).
- Эти unit/mock тесты не заменяют игровую проверку. После установки повторно прошли все 11 проверок. См. отдельный [первый игровой тест](RUNTIME_TEST_01.json).

Запуск из корня репозитория (Python 3.10+):

```powershell
$dev = '<путь к существующей dev-копии ОП-2.2>'
python tools/deploy_patchset.py --game-root $dev # Проверить текущие SHA256
python tests/test_patchset.py --game-root $dev # Проверяет также резервную копию оригиналов
# Только при необходимости применить/откатить, отдельной командой:
# python tools/deploy_patchset.py --game-root $dev --apply
# python tools/deploy_patchset.py --game-root $dev --revert
```

Если overlay ещё нет, создавайте его только из проверенной исходной версии (до применения патча). `tools/deploy_patchset.py` сохраняет оригиналы в `.local/patch-backup/<patch_sha256>`, проверяет целевые SHA256 и отказывается от записи при неизвестной версии. 23.12 в 10:35 патч установлен только в dev; резервные копии сохранены, все четыре SHA256 сверены. Не изменять основную игру.

## Сборка и логи

`docs/BUILD_PREFLIGHT.json` хранит актуальную проверку: VS2022 Build Tools/MSVC 19.44, CMake 3.31.6 (bundled) и 4.5.2 (standalone), Windows SDK 19041/22621/26100 установлены. Тестовый проект C++23 x64 собран и выполнен успешно. Источник IX-Ray точного commit `ebfe2458295a73b4e3e1c011576a5f621f629ce4` получен в `.local/ixray-source` с полными каталогами исходников и сборки `src`, `cmake`, `util`, `docs`, `.github`; игровые ресурсы upstream в рабочее дерево не выгружаются. Предыдущий снимок для графа остаётся read-only. Отдельный debugger client (cdb/WinDbg или VS IDE) не обнаружен; VS remote monitor не заменяет клиент.

`tools/build_preflight.py` читает исходники и dev-игру, сохраняет отчёт в `.local/reports`. `tools/build_ixray.ps1` поддерживает dry-run, явный `-Execute`, `-ConfigureOnly`, `-BuildOnly`, отдельный каталог для `-LuaDebug`. Предпочитает проверенный bundled CMake 3.31.6, держит NuGet-кэш и логи внутри `.local`. Исходник и выходы сборки не включаются в Git.

Состояние конфигурации и зависимости: [BUILD_ENVIRONMENT.json](BUILD_ENVIRONMENT.json). `IXRay.sln` сформирован. Первый параллельный прогон столкнулся с C3859/C1076 (память PCH); повторный инкрементальный запуск ограничен одним проектом и /MP2 (`-Parallel 1 -CompilerJobs 2`). `tools/verify_local_build.py` подтвердил GUID/age всех пяти пар PE/PDB. Сборка завершена в 10:55:04; [отчёт](LOCAL_BUILD_VERIFIED.json). `tools/stage_local_build.py --game-root $dev --execute` создал отдельный `bin_ixray_local` и проверил 58 файлов перед тестом; прежние бинарники не перезаписывались. `tools/run_dev_newgame_test.ps1 -GameRoot $dev -Bin bin_ixray_local -Execute` воспроизводит автозапуск новой игры с нужной сборкой и журналом.

Первый запуск `RelWithDebInfo` с совпадающими PDB и бинарниками; при необходимости отдельный Debug с `-LuaDebug`. Не сравнивать адреса между несовпадающими сборками. `CScriptStorage::print_output:584` — вывод ошибки, не первопричина.

## Воспроизводимый запуск в dev (разрешён пользователем)

1. Зафиксировать точный exe/dll hash, preset/configuration и журнал предыдущей новой игры; сохранять PDB той же сборки.
2. Базовый воспроизводимый запуск новой игры без патча; архивировать лог до изменений.
3. После переноса patchset в **dev-копию** повторить тот же запуск. 23.12 тест уже выполнен с прежним бинарником: `-silent_error_mode -start server(all/single/alife/new) client(localhost)`; 15 → 0 DLTX, 4 → 2 callback, прежний C++ вылет сохраняется с идентичным стеком. Сравнить DLTX (ожидается исчезновение 15 ошибок) и клавиатурные callback (ожидается работа двух алиасов), а не только отсутствие сообщений.
4. Проверить новую игру, чтение/запись `op22_params.ltx`, клавиши и сброс callbacks при уничтожении binder, путь матрицы в сериализации объектов. Нужен save → load → игра, не считать тест успешным только по запуску.
5. Если прежний C++ exception сохранился, снять точный call stack с символами и break on thrown C++ exception/first-chance, затем работать с конкретным местом. Не отлавливать исключение пустым pcall.
6. Повторять `tools/build_preflight.py` после нового запуска для свежего отчёта. Все логи и build output остаются локальными и игнорируются Git.

Отдельный граф аудита: [полный поиск](../compatibility-audit/graphify-out/graph-detail.html) и [обзорная карта](../compatibility-audit/graphify-out/graph.html). Результат: **dev deployed, runtime partially improved, new game still crashes**.


### Короткий путь к отладке текущего бинарника

Для старого бинарника адреса 12 кадров `xrGame` разрешены до диапазонов unwind: `docs/RUNTIME_STACK_RVAS.csv`. Указание функций внутри экспорта `xrFactory_Destroy` было только ближайшим символом; реальные имена требуют PDB или анализа.

Найден [официальный архив символов этой CI сборки](PDB_ARTIFACT.md). При совпадении PDB GUID/age диагностику можно начать без полной пересборки. GitHub требует авторизации на скачивание; архив пока не получен и совпадение не подтверждено.
