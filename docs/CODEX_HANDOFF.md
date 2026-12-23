# ТЗ для Codex: следующая работа над IX-Ray

## Checkpoint 35

`compatibility-audit/CHECKPOINT_35.md`: GBOX dirty and empty offline→online passed actual test, no lost content. Next confirmed client is_artefact missing, agent preparing exact patch. Five agents reactivated in isolated staging.

## Checkpoint 34

`compatibility-audit/CHECKPOINT_34.md`: actual save load GBOX + INI readback verified, original Alt aliases fixed, zero Lua errors. Native bolt HUD debug bone missing, exact config patch applied; offline/dirty save/charger still pending. Five-agent independent report `PARALLEL_REVIEW_01.md`.

## Checkpoint 33

`compatibility-audit/CHECKPOINT_33.md`: real save 32724 objects, reload deserialized 32724 but key_handlers missing Alt aliases. Native DIK patch + GBOX offline registry patch rebuilding after PDB error. Existing dev save retained; retest readback.

## Checkpoint 31

`compatibility-audit/CHECKPOINT_31.md`: 5000 normal completed updates, 0 Lua errors, A-Life client overload and empty ruck verified. Next missing map spot deadbody_monster_location; GBOX save/load and nonempty ruck pending.

## Checkpoint 30

`compatibility-audit/CHECKPOINT_30.md`: intermittent NPC C++ exception localized to death_manager:384 calling server_object(client), missing original fourth alife.object overload. Exact patch compiling. GBOX verified at 29; save/load pending.

## Checkpoint 29

`compatibility-audit/CHECKPOINT_29.md`: exact GBOX payload and fresh NET_Packet initialization verified. Next intermittent death_manager:322 visitor C++ exception; per-operation trace underway. Do not change GBOX class or fake methods.

## Checkpoint 28

`compatibility-audit/CHECKPOINT_28.md`: GBOX constructed, actual binder PushItem/save, corrupt packet due B.count uninitialized (fresh packet 55, payload 266). Patch `op22-native-net-packet-init.patch` compiling. Retest exact packet and save/load.

## Checkpoint 26

`compatibility-audit/CHECKPOINT_26.md`: actual GBOX absent. Original class and exact packet layout identified; native patch compiling. Do not remap to generic consumable or fake data. Earlier inventory C++ exception intermittent.

## Checkpoint 25

`compatibility-audit/CHECKPOINT_25.md`: `IterateInventory` C++ exception before monster API reached. OP void wrapper now explicitly returns false to IX bool visitor; mock evidence only, live rerun pending.

## Checkpoint 24

`compatibility-audit/CHECKPOINT_24.md`: 2000 normal completed actor updates, actual getter verified. Next `bind_monster:418 is_empty_ruck`. Use optional `-StopOnFatal` to avoid wasting time after confirmed fatal.

## Checkpoint 23

`compatibility-audit/CHECKPOINT_23.md`: real NPC loot callback returned. Next actual getter `get_addon_state`, patch prepared; rebuild after PDB linker failure.

## Checkpoint 22

`compatibility-audit/CHECKPOINT_22.md`: actual NPC INI getters and round-trip verified. Next virtual inventory API `full_unload_weapon` in death_manager:379.

## Checkpoint 21

`compatibility-audit/CHECKPOINT_21.md`: 100 completed normal actor updates, real NPC visual name correct; next INI table pair. See `patches/NATIVE_INI_TABLE.json` for original exact contract.

## Latest checkpoint 20

See `compatibility-audit/CHECKPOINT_20.md` and `docs/RUNTIME_TEST_20_INI_STRING.json`. Setter verified in real runtime; next server visual getter at death_manager:434. Do not duplicate earlier investigation, do not claim stable gameplay.

## Контекст и границы

Сначала прочитай `docs/PREPARATION.md`, `docs/BUILD_PREFLIGHT.json`, `compatibility-audit/CHECKPOINT_01.md`, `compatibility-audit/VERIFIED_PRIORITY_FINDINGS.csv`. Полная статическая инвентаризация уже выполнена; не повторять исследование всех 668 Lua-скриптов/всего движка. Пользователь самостоятельно ведёт Git в Fork. Никаких branch/commit/push/PR без его команды. Основная игра read-only. Пользователь разрешил любые необходимые изменения и запуски в отдельной dev-копии (есть полный бэкап). Патч Lua/DLTX уже в dev, исходники закреплённого IX-Ray в `.local/ixray-source`; не изменять старый снимок для графа. Смотри `docs/RUNTIME_TEST_01.json`: 15 → 0 DLTX, 4 → 2 отсутствующих callback, прежний C++ стек идентичен.

## Актуальный статус 07 — генерация аномалий

diffMSec восстановлен, live значения прошли в обе стороны и на нуле. Движок дошёл до `amk_anoms:499 add_shape`; оригинальный OP sphere append уже реализован, сборка и live state-packet проверка успешны (0→1, type 0, radius 4). Следующий P0 `safe_ArtefactInformer` из-за регистра namespace, точечная lazy alias адаптация тестируется. См. [checkpoint 07](../compatibility-audit/CHECKPOINT_07.md), [runtime test 06](RUNTIME_TEST_06_DIFFMSEC.json).

## Актуальный статус 06 — item_in_belt обход пройден

Восстановлены три оригинальные bool перегрузки `item_in_belt()` (object / substring / actual object ID). Реальная отрицательная проверка и запуск прошли без прежнего missing method; пояс пока пуст, позитивные тесты отложены до игры. Следующий подтверждённый разрыв `horrortime.script:93 CTime:diffMSec()`; Dot уже реализовал точный signed float интервал, сборка идёт. См. [checkpoint 06](../compatibility-audit/CHECKPOINT_06.md), [runtime test 05](RUNTIME_TEST_05_ITEM_BELT.json).

## Актуальный статус 05 — актёр зарегистрирован

Dot восстановил CTime get_table с точными 14 ключами и live тестом; 50 → 0 ошибок. Исправлены три actor-dependent guards, затем подтверждённый разрыв event API zoom: IX-Ray `weapon_zoom_in/out` → OP `on_zoom_in/out` с нужным аргументом. В новой игре reinit пройден и `db.actor:id()=0`. Новый первый барьер `inventory.script:279 item_in_belt`. См. [контрольная точка 05](../compatibility-audit/CHECKPOINT_05.md), [runtime test 04](RUNTIME_TEST_04_TIME_ACTOR_ZOOM.json). Не повторять уже сделанное.

## Актуальный статус: story_id уже исправлен Dot

Нативный getter `cse_alife_object::story_id` реализован в `patches/op22-native-story-id.patch` и собран. Два реальных теста: 98 → 0 missing getter, 46 → 0 `ObjectJobPathName`; live probe подтвердил валидный 30190 и sentinel -1. Используй `dev/bin_ixray_storyid` как новую проверенную сборку (PDB совпадают); `docs/RUNTIME_TEST_03_STORY_ID.json` и контрольная точка 04. Сохранения и весь сюжет не проверены.

## Историческая задача (выполнена) — CTime:get_table()

`timers.script:395`, функция `game.milliseconds`, ожидает таблицу полей `time_table["msec"]`, отсутствующий native method. 8 статических вызовов в 7 файлах, OP `xrGame.dll:18099d940`; 50 сообщений в каждом из двух запусков. Проверь оригинальную обвязку и существующие IX-Ray экспортируемые CTime методы, реализуй точную таблицу (в том числе msec), проверь границы перехода секунд, сохранение/загрузку и вызывающие скрипты. Не подменять временем с нулевой миллисекундой. Параллельные nil actor ошибки ещё остаются; их причинность нужно диагностировать отдельно.

## Задача A (историческая, выполнена) — `cse_alife_object::story_id`

**Новый результат:** собственная x64 RelWithDebInfo сборка успешна; 5 PE/PDB пар сверены. В dev `bin_ixray_local` запущена новая игра, полный стек теперь с именами функций и строками. [RUNTIME_TEST_02.json](RUNTIME_TEST_02.json), [очередь подтверждённых runtime-проблем](../compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv). Не повторять общую декомпиляцию или исследование всех Lua-скриптов.

1. Первая `SCRIPT RUNTIME ERROR` (после ранней ошибки регистрации CBreakableObject): `gamedata/scripts/cse/smart_terrain.script:318`, в `fill_npc_info` обращение `npc_info.story_id = obj:story_id()`. Вызов из `smart_terrain_accepts_obj:541` и `enabled:639`. Нативный стек `CWrapperAbstractZone<CSE_ALifeSmartZone>::enabled` (`xrServerEntities/xrServer_script_macroses.h:165`) → `CALifeMonsterBrain::select_task` (`xrServerEntities/alife_monster_brain.cpp:134`) → `CStalkerPropertyEvaluatorSmartTerrainTask::evaluate` (`xrGame/Legacy/StalkerPlanner/stalker_property_evaluators.cpp:357`). Старый стек без символов не используй как точное имя функций.
2. В первоначальной статической очереди `story_id` уже был owner mismatch: **41 вызов в 21 файле**, OP owner `cse_alife_object`, IX export `game_object` (`xrGame/script_game_object_script2.cpp:93`). OP xrGame.dll: регистрация `1809b4efc`, wrapper `1803d6510`, getter `FUN_1809afaf0` читает 32-битное поле объекта `+0x100`. В IX-Ray `xrServerEntities/xrServer_Objects_ALife_script.cpp:59` экспортировано поле `m_story_id`; `xrServer_Objects_ALife.h:130` содержит `ALife::_STORY_ID m_story_id`; `xrEngine/AI/alife_space.h:29,49` определяет u32 и INVALID_STORY_ID(-1). Предпочтителен один getter и Lua export **на server class** `CSE_ALifeObject`, возвращающий реальное поле (семантику недействительного ID проверить по OP sentinel). Не заменяй существующий client game_object::story_id и не привязывай к строковому StoryIDManager; согласовать с будущим `assign_story_id`. Не возвращать фиктивный -1 всем объектам.
3. Проверить наследование server-класса, обычный NPC, установленный story ID, неустановленный sentinel, save/load и минимум несколько из 41 callsite. Собрать инкрементально `tools/build_ixray.ps1 -SourceRoot <.local/ixray-source> -BuildOnly -Execute -Parallel 1 -CompilerJobs 2`; обновить тестовый `bin_ixray_local` только совпадающими PE/PDB (сохранить прежнюю проверенную сборку). Повторить `tools/run_dev_newgame_test.ps1 -GameRoot <dev> -Bin bin_ixray_local -Execute`. В первую очередь подтвердить исчезновение первой ошибки, а не просто проглотить её.
4. Более поздние ошибки `xr_gulag:1069 ObjectJobPathName`, `se_respawn:386 actor`, `bind_lc:24 actor`, `_G:460 obj1` пока считать отдельными наблюдениями, возможным каскадом; повторно проверить после story_id. Если нужен first-chance C++ exception, переключить Astra High и использовать WinDbg/cdb с совпадающими PDB. Не заменять ошибку пустым `pcall`.

### Дополнительный реальный P0-сигнал: obj_breakable_s

В последнем логе два раза до C++ exception: `Cannot register class CBreakableObject`, `[LUA] Error: obj_breakable_s`. OP `gamedata/scripts/class_registrator.script:26` регистрирует client `CBreakableObject`, server `se_item.se_breakable_object` (наследует `cse_alife_object_breakable` в `gamedata/scripts/cse/se_item.script:25–27`). IX-Ray `xrServerEntities/object_factory_script.cpp:19–24` ищет Lua userdata client class и возвращается при отсутствии. C++ `CBreakableObject` существует в `xrGame/BreakableObject.h/.cpp`, но в header нет DECLARE_SCRIPT_REGISTER_FUNCTION и отдельный Lua client class export не найден. Нативная фабрика уже имеет базовый `CLSID_OBJECT_BREAKABLE` (в `object_factory_register.cpp:430`, идентификатор `O_BRKBL`). Серверный класс экспортирован через macro в `xrServer_Objects_ALife_script2.cpp:59–68`. Сравнить правильный клиентский luabind export с `PhysicObject_script.cpp` / `PhysicsShellHolder_script.cpp` и регистрацию class ID. Не заменять класс другим объектом и не отключать его регистрацию без доказательства необходимости. Это ранняя ошибка, не подтверждённая причина последующего краша.

## Задача B — Sol 6.2 Medium для каждого API отдельно

1. **set_ini_lua_string** — OP `xrGame.dll FUN_1809a5d20 → FUN_1809a2b60`, Lua class cse_abstract, один string, 488 вызовов. Псевдокод проверяет размер ≤4096 bytes и инвалидирует кэш старого spawn_ini, меняет stored INI. В IX-Ray `xrServer_Object_Base.cpp:167–183` лениво кэширует `spawn_ini`, сериализация и ограничение пакета в `xrServer_Objects_ALife.cpp:475–477,532`. Найти актуальные CSE поля и точный registration unit; гарантировать lifetime, очистку кэша, длину и формат пакета. Не добавлять пустой setter.
2. **add_shape** — OP `FUN_1809b2e94 / FUN_1809d49e0 → FUN_1809aea50`, обе Lua classes cse_alife_space_restrictor и cse_anomalous_zone, numeric radius, 480 вызовов. Оригинал appends type 0 sphere local origin (0,0,0), radius в аргументе (по псевдокоду + Lua callsites + serialized layout). IX-Ray `CSE_Shape::cform_read/write/assign_shapes` в `xrServer_Objects.cpp:23–86` использует u8 count; проверить лимит, несколько сфер, shape ownership и save/load. Не заменять все формы одной.
3. **assign_story_id** — OP `alife_simulator`: `180644e90 → 180646270 → 180660520`, ID объекта u16, story ID числовой i32, 186 вызовов. Проверяет существование объекта, -1, дублирующий ID, обновляет реестр и ID объекта; изучить функции отключения старой привязки и сериализацию. IX-Ray `alife_simulator_script.cpp`, `alife_story_registry.cpp/.h`, `StoryIDManager.cpp` (строковый реестр не является drop-in). Обязательно test assign→resolve→duplicate reject→release→save/load. Если потребуется нетривиальное согласование двух registries, перейти на Astra High.

Оригинальный псевдокод находится локально в dev `bin_decompiled/modules/xrGame.dll/pseudocode.c`, навигация через `bin_decompiled/FUNCTION_INDEX.csv` и `compatibility-audit/OP22_BINARY_REGISTRATIONS_REVIEWED.csv`. Если необходимо, располагайте доступный путь локально, не переносите бинарники и псевдокод в Git.

## Задача C — нативные callback и оставшиеся вопросы

- `infoportion_disable`: OP `callback_info.info_disable_callback(npc, info_id)`; IX `inventory_info` не доказано эквивалентным отключению. Найти фактическую точку revoke и передать корректные аргументы.
- `on_object_hit`: OP handlers требуют объект-источник, объект/сведения о предмете, ammo section, bone ID/name, power, hit type. Не подменять ближайшим `hit` без точного совпадения параметров. Найти существующий event dispatch, проверить актёра/NPC отдельно.
- Клавиатурные события уже предложены как Lua-bridge (mock-tested); native изменение не требуется, пока не доказано обратное.
- Texture `aem_ui_npc.dds` реально JPEG JFIF 1024×2048 и включена в UI config. Проверить конкретный DX loader и журнал, затем только при подтверждённой необходимости преобразовать dev-копию с сохранением размеров. Не переконвертировать всю gamedata.
- Все 49 сильных кандидатов и другие очереди: `API_ACTION_QUEUE.csv`. Приоритет не равен доказанной runtime несовместимости.

## Definition of done

Каждая группа: небольшой проверяемый diff с исходными координатами, точный результат сборки/запуска, новый лог и тест на save/load. Сохранить незапатченную исходную игру. После каждого шага фиксировать статус в сравнительном графе и передавать владельцу файла, что проверено и что нет. Проверки с mock не объявлять игровыми. На Plus выполнять один ограниченный этап за раз, Standard speed; не запускать бесконтрольный Persistent.


Перед сборкой для диагностики проверь [артефакт PDB фактической CI сборки](PDB_ARTIFACT.md) и точные CodeView идентификаторы модулей. При совпадении символов сначала снимай стек на текущем исполняемом файле.


## Актуальный статус: checkpoint 08 (23.12, 11:50)

См. [контрольную точку 08](../compatibility-audit/CHECKPOINT_08.md). `story_id`, `get_table`, zoom/lifecycle, `item_in_belt` (частично), `diffMSec`, `add_shape` и nsafe aliases прошли реальные проверки. Не повторять эти патчи. Первый update актёра теперь достигнут; `id_cleaner:86 valid_spawn_id` — точный новый runtime-барьер. Нативный патч проверяется. `set_ini_lua_string` и `assign_story_id` остаются статическими кандидатами; не реализовывать без фактического сбоя.

## Актуальный статус: checkpoint 09

`valid_spawn_id` подтверждён: реальный ID 2906 true, 65535 false; `first_update` продвинулся. См. [checkpoint 09](../compatibility-audit/CHECKPOINT_09.md). Следующий P0 `iterate_alife_objects`; native патч с безопасным обходом при release и `CBreakableObject` export собираются.

## Актуальный статус: checkpoint 10

`iterate_alife_objects` прошёл 32827 объектов и 197 release вызовов. Ошибка регистрации CBreakableObject отсутствует. `crow_manager:15 level.iterate_level_objects` — следующий P0, оригинал 1807dbb20, native patch собран/проверяется. [Checkpoint 10](../compatibility-audit/CHECKPOINT_10.md).

## Актуальный статус: checkpoint 11 — первый update завершён

Новая игра дошла до полноценного actor first_update. Клиентский обход 823 объекта подтверждён. Следующий реальный P0 `aem_manager:829 assign_story_id`, затрагивает numeric registry и save/load. [Актуальное конкретное ТЗ для Codex](CODEX_ASSIGN_STORY_ID.md) заменяет предыдущие общие предложения об этом API. Не повторять уже сделанные задачи.

## Контрольная точка 12 — числовой реестр

Проверены 10 патчей, [новая игра и изолированное сохранение с повторной загрузкой](../docs/RUNTIME_TEST_12_ASSIGN_STORY_ID.json). Сборка `dev/bin_ixray_storyassign`. Назначение ID 571 прошло, обычный update останавливается в `bind_det_arts.script:49` на отсутствующей `inventory_slots`. [Результаты и границы проверки](../compatibility-audit/CHECKPOINT_12.md). Сбой NPC в изолированном тесте отмечен отдельно.

## Актуальный статус: checkpoint 13

`assign_story_id` готов в точке 12, слот детектора подтверждён в checkpoint 13. Следующий реальный сбой `inventory:269 get_immunities_from_belt`; точная семантика перенесена, проверяется. [Checkpoint 13](../compatibility-audit/CHECKPOINT_13.md).

## Актуальный статус: checkpoint 14

Нативные таблицы иммунитетов готовы, пустой пояс подтверждён; первая диагностическая проба содержала неподдерживаемый метод is_artefact, заменена. Следующий реальный сбой `inventory:148 inventory_slots.SHOTGUN`, числовой slot 14 перенесён, runtime проверяется. [Checkpoint 14](../compatibility-audit/CHECKPOINT_14.md).

## Актуальный статус: checkpoint 15

Таблица иммунитетов на пустом поясе и SHOTGUN прошли; следующий сложный P0 `hunger:74 set_actor_movement_restriction`. [Точное ТЗ Astra](CODEX_ACTOR_MOVEMENT_RESTRICTION.md) и [checkpoint 15](../compatibility-audit/CHECKPOINT_15.md).

## Актуальный статус: checkpoint 17

HUD API и реальное владение окнами проверены; `biodetector:313` и `rx_wmgr:654` — два подтверждённых следующих барьера. Патчи готовятся/проверяются. [Checkpoint 17](../compatibility-audit/CHECKPOINT_17.md).

## Актуальный статус: checkpoint 18

BIODEV и NPC aliases подтверждены; 0 Lua, 0 DLTX. Следующий native resource fatal: model missing ak74_stick_noz, точечный config patch проверяется. [Checkpoint 18](../compatibility-audit/CHECKPOINT_18.md).

## Актуальный статус: checkpoint 19

OGF fatal устранён, обычный update завершён один раз. `amk_mod:2479 set_ini_lua_string` — фактический следующий P0, native patch готовится. [Checkpoint 19](../compatibility-audit/CHECKPOINT_19.md).


## Checkpoint 36

`is_artefact` подтверждён на реальном артефакте и актёре; 6000 завершённых update. Следующий блокер `current_ammo_section`, шестипатчевая сборка и реальные тесты в работе. См. [Checkpoint 36](../compatibility-audit/CHECKPOINT_36.md).


## Checkpoint 37

Dirty GBOX сохранение и загрузка подтверждены на реальном объекте ID 39202, без ручного flush; следующий P0 `id_to_action_name` найден при обработке клавиатуры. [Доказательства](../compatibility-audit/CHECKPOINT_37.md).


## Checkpoint 38

Первый чистый 160-секундный контрольный прогон (exit 0; Lua/DLTX 0); charger save ID 39213. 34 нативных патча в проверенной цепочке. [Доказательства](../compatibility-audit/CHECKPOINT_38.md).


## Checkpoint 39–41

Реальный offline цикл зарядника подтверждён, точная запись в .scop подтверждена безопасным разбором. Общая новая сборка дважды воспроизвела независимый нативный C++ вылет, full relink той же исходной версии в работе. [Checkpoint](../compatibility-audit/CHECKPOINT_39.md).


## Checkpoint 43

Регрессия LTCG доказана на машинном коде и устранена полной перелинковкой; 160s чистый прогон, четыре callback warnings исчезли. Wave3: 37 групп нативных патчей, 56 файлов, сборка/реальные проверки продолжаются. [Checkpoint](../compatibility-audit/CHECKPOINT_43.md).

- [Checkpoint 44: actual actor callbacks and info disable verified](../compatibility-audit/CHECKPOINT_44.md)


## Приоритет пользователя 15:10

Старые оригинальные OP `.sav` исключены. Цель: полная новая кампания IX-Ray и её собственные надёжные `.scop` сохранения. [Scope](../compatibility-audit/PORT_ACCEPTANCE_SCOPE.md).

- [Checkpoint 45: live NVP spawn and fresh IX-only scope](../compatibility-audit/CHECKPOINT_45.md)

- [Checkpoint 46–47: actual DX9 DDS, keyboard, PNV equip diagnosis](../compatibility-audit/CHECKPOINT_47.md)

- [Checkpoint 48: new IX save and exact HD restore](../compatibility-audit/CHECKPOINT_48.md)
- [Checkpoint 49: actual IX save reload and resave](../compatibility-audit/CHECKPOINT_49.md)

- [Checkpoint 50: actual legacy PNV equipped and activated](../compatibility-audit/CHECKPOINT_50.md)

- [Checkpoint 53: actual article reload and ALife hook](../compatibility-audit/CHECKPOINT_53.md)

Latest: [Checkpoint 55 - Wave7 verified, Wave8 source-only](../compatibility-audit/CHECKPOINT_55.md). Full campaign validation remains pending.

- [Checkpoint 57: Wave8 compiled, actual r_vec3 and ALife helpers](../compatibility-audit/CHECKPOINT_57.md). Full story pending.

- [Checkpoint 62: real UI rendering, timer save/load and archive](../compatibility-audit/CHECKPOINT_62.md). Wave9 fresh-link and full campaign pending.

- [Checkpoint 70: Wave10 verified, stop point](../compatibility-audit/CHECKPOINT_70.md). Full campaign pending.
