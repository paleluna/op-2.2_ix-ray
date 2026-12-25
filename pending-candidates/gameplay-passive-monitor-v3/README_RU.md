# Пассивный монитор прохождения ОП-2.2 / IX-Ray

## Зачем

Обычный лог нужен для ошибок скриптов, ресурсов, падений, загрузок и сохранений. Но без графика процесса он не показывает, растёт ли потребление памяти со временем. Этот инструмент дополняет лог временным рядом Windows и привязывает наблюдения к вашим контрольным точкам, **не изменяя игру**.

Только локальный Windows Python 3.13, стандартная библиотека. Монитор не запускает/останавливает/инжектирует игру, не меняет игровые параметры, не трогает сохранения, оригинальный эталон, firewall, OS settings; не загружает/не отправляет данные. Он открывает только подтверждённый PID с PROCESS_QUERY_LIMITED_INFORMATION + SYNCHRONIZE, сверяет путь образа, единственный xrEngine из Toolhelp snapshot и фактический -fsltx через native query-only ProcessCommandLineInformation на том же PID handle (не WMI/CIM), читает только новый лог выбранного изолированного профиля и перечень crash artifacts. Если другой xrEngine.exe работает параллельно, или PID/путь/-fsltx неоднозначны, он отказывается. Не принимает -overlaypath (перенаправляет логи) и -nolog. Native counters не включают GPU dedicated usage. Обычная выборка 5 сек (или 10), до 512 КиБ новых строк за тик; оригинальные логи сохраняются.

## Как запускать на текущей машине

Сначала запустить **DEV**, не исходную ОП-2.2. Монитор стартует отдельно, когда игра уже есть в процессах. Для примера ниже используются квалифицированные Wave28 normal a01 / Wave27b. Перед настоящим прохождением укажите новый утверждённый профиль/бинарник, **если версия сменилась**. Не запускайте вручную pristine a01 без согласия на использование этого профиля: он был сохранён как эталон для чистых тестов. Подставьте профиль реального прохождения.

    $repo = 'C:\git\op-2.2_ix-ray'
    $dev = Get-ChildItem 'C:\project' -Directory | Where-Object Name -Like '*2.2. dev' | Select-Object -First 1 -ExpandProperty FullName
    $py = 'C:\Users\denis\AppData\Roaming\uv\python\cpython-3.13.18-windows-x86_64-none\python.exe'
    $tool = Join-Path $repo 'pending-candidates\gameplay-passive-monitor-v3\ixray_runtime_monitor.py'
    Get-Process xrEngine | Select-Object Id,Path,StartTime
    # Монитор сам сверяет единственный PID, путь бинарника и фактический -fsltx.
    $game = Get-Process xrEngine
    & $py -B $tool watch --pid $game.Id --engine "$dev\bin_ixray_wave27b_script_dialog_stop_candidate_a01\xrEngine.exe" --fsgame "$dev\fsgame_wave28_normal_a01.ltx" --interval 5 --out-root "$repo\.local\reports\runtime\gameplay-monitor"

В первой строке монитор покажет уникальный путь сессии. Может наблюдать при дальнейшем прохождении без ручных нажатий. Если игра завершится (включая crash), монитор завершится автоматически; Ctrl+C останавливает **только монитор**, не игру. Чтобы ограничить сессию, опционально --max-minutes 180. При следующем запуске игры новый PID/новая сессия; старые отчёты не перезаписываются.

В другом PowerShell или из нашего рабочего процесса можно отметить момент:

    & $py -B $tool mark --session 'ПОЛНЫЙ_ПУТЬ_СЕССИИ' 'Кордон: вход; до диалога с доктором'
    & $py -B $tool mark --session 'ПОЛНЫЙ_ПУТЬ_СЕССИИ' 'Пещера: готово, после сохранения и стабилизации'

Метки записываются только в отдельную папку отчёта, а не в game userdata; они имеют UTC timestamp. Монитор подхватит их в очередном цикле. Можно просто сообщать Dot имя локации и происходящее, чтобы записать метку за вас. Не нужны модификации Lua/движка.

## Что соберётся

- **session.json:** PID, start UTC, полный проверенный engine/fsgame, SHA256, exact -fsltx, выбранный appdata/logs.
- **samples.csv:** UTC+местное время/elapsed, private bytes (commit), working set и peak working set, pagefile usage, page fault cumulative count, handles, native thread count, CPU cumulative seconds, проценты относительно одного ядра и всех доступных логических CPU, дельты памяти и текущий offset лога.
- **events.jsonl:** FATAL ERROR, Lua ([LUA] Error, LUA error, traceback), native stack/файл/строка, resource/texture/shader/D3D/DXGI/memory errors, обычные error/warning с контекстом, отдельная critical authored_abort (точный ! Unknown command: crash, НЕ доказательство нативного вылета), fixture INCONCLUSIVE/PARTIAL, save/load и ALife object counts, level transitions, RM_Dump, checkpoints, наличие нового .mdmp/.dmp и report .txt с размером/путём. Ошибочные raw bytes доступны Base64 локально, UTF8/CP1251 decode для чтения. Фильтры эвристические: не утверждают, что каждый warning критичен, и не заменяют полный исходный лог.
- **summary.json:** текущее состояние, последний семпл/счётчики событий, последние исходные log/dump locations, authored_abort count/first/last exact source bytes+observed UTC/rate, unread bytes (если лимит не успел дочитать, полные оригиналы всё равно на месте). Не читает содержимое dump и не копирует его.
- **markers/:** пользовательские метки с timestamp.

## Что действительно поддерживает закреплённый IX-Ray

Исходный upstream HEAD ebfe2458295a73b4e3e1c011576a5f621f629ce4, текущие локальные compatibility patches; build RelWithDebInfo, CMakeCache IXRAY_PROFILER=ON, IXRAY_PROFILER_TRACY=OFF. Проверено чтением конкретных текущих функций, не перечень догадок.

| Возможность | Источник и ограничение |
|---|---|
| Обычный лог / -fsltx | docs/docs/main/ru/main/launch-keys.md, src/xrCore/log.cpp:369–414: именованный ixray-YYYY.MM.DD-HH.MM.SS-user.log в $logs$, фоновой flush. -nolog выключает запись, не нужен. |
| -use_callstack | src/xrCore/xrParams.h:37, src/xrScripts/script_engine.cpp:109, src/xrScripts/script_storage.cpp:94–105,280+. Реально включает Lua callstack/локальные переменные при ошибках, и при соответствующем build C function exception diagnostics. Полезно для воспроизводимого теста, но может менять overhead/объём логов и раскрывать локальные переменные. Для обычной сессии можно оставить стандартный режим, добавить при новом воспроизведении конкретной Lua ошибки. |
| Crash / .mdmp | src/xrCore/xrDebug.cpp:879–923: EmergencyFlush, helper/minidump, native stack. src/xrCore/Platform/Windows/CrashDumpHelper.cpp:101–111, src/xrCrashDumpHelper/xrCrashDumpHelper.cpp:106–125: helper пишет маленький .mdmp thread info и отчёт; -full_dump дополнительно full-memory (fallback medium), обычный режим достаточно лёгкий. При unavailable helper fallback xrDebug.cpp:599–642. Некоторые abort/terminate paths не проходят unhandled filter. |
| -silent_error_mode / -no_call_stack_assert | Не добавлять для живого дебага: launch-keys.md:56–57, src/xrCore/xrDebug.cpp:270,984: первый в Windows terminate завершает с -1 до обработки аварии, второй подавляет assert stack. Не гарантируется "обычный crash без окна, но со стеком". |
| flush | src/xrGame/console_commands.cpp:740–745,2709: реальная команда flush, не требуется регулярно, но полезна при воспроизведении вручную. Не пользоваться clear_log: уничтожает текущую историю. |
| dump_resources | src/Layers/xrRender/xrRender_console.cpp:607–615,1009 в DEBUG_DRAW, активен RelWithDebInfo (CMakeLists.txt:61–62). ResourceManager_Reset.cpp:122–139: textures, rtargets, shaders, states, lists и детали. Дополнительно можно **вручную один раз** в одинаковых контрольных точках, не каждый тик, так как подробный dump добавляет объём/нагрузку. Монитор сам команды не выполняет. |
| rs_stats | src/xrEngine/xr_ioc_cmd.cpp:841, визуальные статистики, не постоянная запись external monitor. |
| stat_memory / render_memory_stats / stat_textures | Не обещаем полезный лог: src/xrGame/console_commands.cpp:238–248 Execute stat_memory фактически пуст; src/Layers/xrRender/xrRender_console.cpp:455–472 render_memory_stats вычисляет counters без вывода; src/xrEngine/xr_ioc_cmd.cpp:779–782 stat_textures зарегистрирован только DEBUG, не этот RelWithDebInfo. |
| profiler_switch | src/xrEngine/xr_ioc_cmd.cpp:728–769 Optick start/stop capture .opt, build compile-enabled. src/xrCore/profiler.h:16–17 именно Optick allocation/free macros пустые, не heap leak detector. Может охватывать other processes (Mode::OTHER_PROCESSES), не запускаем автоматически. Это отдельная CPU/performance диагностика короткого воспроизведения. |
| Save/level | src/xrGame/alife_object_registry.cpp:98,197 count native saved/loaded objects; alife_storage_manager.cpp:293–295 actual saved name/size; Level_network_start_client.cpp:115 level_id/name/version. Эти маркеры монитор записывает при наличии. |
| PDB | Предыдущая Wave27b build-stage receipt docs/WAVE27B_STOP_NULL_GUARD_CANDIDATE_BUILD_STAGE_VERIFIED.json сохраняет 58 файлов и 8 matching PE/PDB identities, для Wave29 тоже staging checked. При crash нужно сохранять именно bin и соответствующий PDB данной версии, не заменять новым билдом. В repo tools/read_pdb_ids.py, tools/resolve_stack_rvas.py, tools/verify_pdb_archive.py. |

## Как ловить утечку

1. **Базовая линия:** меню → загрузка сохранения → 2–3 минуты стоять в безопасной точке, пометить baseline. Посмотреть private bytes, WS, handles, threads. Не сравнивать первый cold load со свежим меню.
2. **Одинаковые этапы:** на той же версии повторить 3–5 раз тот же маршрут A→B→A, загрузить тот же сейв/снова открыть/закрыть UI, каждый раз подождать сопоставимое время после подгрузки. Сравнить **устойчивые значения private bytes** в одинаковых точках, а также handles/threads и RM_Dump, если снят вручную. Рост WS сам по себе может быть кэшем/страницами.
3. **Сигнал**, а не диагноз: монотонный рост baseline private bytes (например, +100–200 MiB каждый одинаковый цикл) или handles/threads без возвращения требует расследования; это не нормативный порог и не доказательство leak. Кэш может прогреваться и выйти на плато. Page faults/CPU не доказывают утечку. GPU VRAM не измеряется этими процессными счётчиками.
4. **Доказательство:** воспроизводимая серия и отдельно heap allocation profile/VM map или сопоставимые full dumps с matching PDB, выделенный короткий тест и идентификация retaining allocations/resources. -full_dump может потребовать несколько ГБ и включать приватное содержимое памяти: только по конкретной необходимости, локально, не пересылать автоматически. Минидамп помогает искать crash stack, не гарантирует обнаружение leak.
5. Если authored_abort растёт, это серьёзный сигнал авторского abort/crash-command пути, даже при официальном exit0; не означает падение процесса. В исходных строках нет часов событий, поэтому UTC first/last — время чтения монитором, а rate после backfill не фактическая частота. Сравнивать живые per-sample deltas в одинаковых интервалах. Если crash/hang, не стирать лог, не перезапускать сразу до фиксации момента; монитор автоматом сохраняет текущие счётчики и пути. Если hang, он будет продолжать наблюдение (не убивает игру). Добавьте краткую метку действия. Отдельно проверяйте визуальные поломки/квесты: лог может молчать, и баг всё равно есть.

## Проверка

python -B ixray_runtime_monitor.py self-test: mock incremental/rotation/CP1251/raw error context, fake fsgame/profile/checkpoint, actual Windows own-process read-only counters, native commandline, Toolhelp process snapshot, Windows argv exact/invalid alias models. WMI/CIM v1 недоступен в managed Dot shell; v2 не использует WMI. На неподдерживаемой Windows native query отказывается, не читает память процесса. Проверено отдельно на реальном Wave28 normal fsgame mapping и реальном staging bin. V2 реальное наблюдение A62 и A62b доказало PID/сэмплы/выход/полную дочитку лога, но не распознавало исходный Unknown command: crash; V3 отдельная регрессия полного фактического A62b лога. Actual long live gameplay validation still pending; monitor never launched extra game. This tool is a pending diagnostic candidate, not an engine patch or automatic fix.
