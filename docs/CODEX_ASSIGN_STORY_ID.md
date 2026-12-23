# Числовой assign_story_id в IX-Ray

Работа от [точки 11](../compatibility-audit/CHECKPOINT_11.md) до [точки 12](../compatibility-audit/CHECKPOINT_12.md). [Патч](../patches/op22-native-assign-story-id.patch) применяется поверх `op22-native-iterate-alife-objects.patch`. Он добавляет функцию в `src/xrGame/alife_simulator_script.cpp:104–130` и экспорт в строке 585. [Метаданные и SHA-256](../patches/NATIVE_ASSIGN_STORY_ID.json) фиксируют состояние файла до и после изменения.

## Как установлен виртуальный вызов

Сверены SHA-256 оригинала `dev/bin/xrGame.dll` и `dev/bin_decompiled/modules/xrGame.dll/complete.json` — `9ae0ad19a48aeab09e9f78b96dafe72cbbe4543bda2f2221c3f7a30dbfc5fe4d`. Адреса ниже относятся к этому модулю с базой `0x180000000`.

1. Экспорт `180644e90 → 180646270 → 180660520` принимает u16 object ID и i32 story ID, ничего не возвращает. Поиск объекта через `18001fe20`, затем проверка ключа через `1800dc0f0`. Отсутствие объекта, −1 и любой дубликат, включая текущего владельца, дают диагностику и выход до смены состояния.
2. В `pseudocode.c:944205–944243` свободный ключ приводит к условному вызову `180663940`. Эта обёртка в строке 945530 вызывает виртуальный метод по смещению `+0x1f0`. По RTTI MSVC из TypeDescriptor через Complete Object Locator с нулевым смещением восстановлены адреса таблиц `CSE_ALifeDynamicObject` (180c25a18) и `CSE_ALifeItem` (180c2c9c0). В обеих слот 62 указывает на `18064a810`. В его проверке прямо указаны `CSE_ALifeDynamicObject::switch_offline` и `m_bOnline`. Метод обнуляет байт `+0xf4`, вызывает `180663570`. Соседний слот `+0x1e8` ведёт к обратному переходу `18064a8e0`. То же условие при телепортации в `18065fb20` соответствует `alife_update_manager.cpp:461–462`.
3. IX-Ray использует `CALifeSwitchManager::switch_offline` и виртуальную реализацию объекта (`alife_switch_manager.cpp:116–129`, `alife_dynamic_object.cpp:76–83`). Это штатный выход из online с удалением сетевого представления, восстановлением ID и обновлением графа. Снятие с регистрации A-Life отдельно вызывает слот `+0x1c8`.
4. В оригинале `18065cff0` вставляет пару в числовую карту, затем `180660520` пишет `object+0x100`. Для уже offline объекта в этом пути нет удаления прежнего ключа. При снятии с регистрации удаляется только текущий ID через `180119230` (`pseudocode.c:940698–940704`). Сохранение старой ссылки создало бы риск обращения к освобождённому объекту. Для IX-Ray намеренно добавлена очистка прежнего ключа после вставки нового, только если он всё ещё принадлежит этому объекту. Двойную привязку оригинала на работающем ОП отдельно не проверяли.

## Хранение

`CALifeStoryRegistry` и `story_object(number)` используют существующий ключ u32. `CSE_ALifeObject::STATE_Write/STATE_Read` записывают и читают `m_story_id` в `xrServer_Objects_ALife.cpp:478,536`. Загрузка в `alife_storage_manager.cpp:136–154` вызывает `register_object(object,false)`, который заново индексирует ключ (`alife_simulator_base2.cpp:32`). При удалении `unregister_object` снимает текущий ключ в строке 66. Формат сохранения и строковый `StoryIDManager` оставлены без изменений.

## Исходное задание от точки 11

**Режим на Plus:** Astra 6.3 High, стандартная скорость. Один ограниченный блок, без Persistent. Medium подходит для последующего повторного запуска и проверки логов; не снижать глубину на семантическом анализе изменения сюжетного реестра. Не перепроводить весь анализ проекта.

## Входные данные

- Репозиторий `C:\2. Git\op-2.2_ix-ray`; закреплённая исходная сборка `.local/ixray-source`, commit `ebfe2458295a73b4e3e1c011576a5f621f629ce4`. Девять уже сделанных native patches проверены `python tools/verify_native_patch_chain.py`; не повторять их и не сбрасывать существующие правки. Lua/DLTX, lifecycle, zoom, nsafe patches уже применены в dev. Состояние [checkpoint 11](../compatibility-audit/CHECKPOINT_11.md), граф [детально](../compatibility-audit/graphify-out/graph-detail.html).
- Тестовый каталог `D:\2. Games\2. InstalledGames\ОП-2.2. dev`; последняя отдельная сборка `bin_ixray_iteratelevel`, исходная игра read-only. [Runtime test 11](RUNTIME_TEST_11_ITERATE_LEVEL.json); сырые логи `.local/reports/runtime/iterate-level-new-game.log`. Актёр уже прошёл полноценный `first_update`; дальнейшее обычное обновление падает `aem_manager:829 → bind_actor:update → autopause`. Lua: `local obj = create("aem_arny", ...,42568,1179)`; `ai:assign_story_id(obj.id,571)`; `set_value("aem_id",obj.id)`. Проба и оригинальные Lua-файлы восстановлены.

## Подтверждённое поведение OP-2.2

Оригинальная декомпиляция `dev/bin_decompiled/modules/xrGame.dll/pseudocode.c` (не добавлять сырые бинарники/псевдокод в Git):

- Регистрация `180644e90` → `FUN_180646270` → `FUN_180660520`, void `(alife, u16 object_id, i32 story_id)`.
- Объект ищется в object registry; отсутствующий объект или `story_id == -1` — diagnostic и no-op; уже занятый story ID — diagnostic и no-op (даже тот же ID). Не заменять на overwrite или silent success.
- При свободном ID: если флаг объекта `+0xf4` ненулевой, вызов `FUN_180663940` (виртуальный слот `+0x1f0`, назначение **ещё не установлено**, не угадывать `on_unregister`/net respawn). Затем `FUN_18065cff0` добавляет numeric ID в `CALifeStoryRegistry`, затем поле `object+0x100` записывается новым ID. Нужно установить, удаляется ли старая привязка и какие эффекты имеет виртуальная ветка для online/offline. Смысл OP `story_id()` уже подтверждён signed getter: invalid -1.
- `FUN_18065cff0` соответствует `CALifeStoryRegistry::add`: invalid -1 игнорируется, повторный ключ не вставляется. Не присваивать поле отдельно от реестра.

## Точки IX-Ray

- `src/xrGame/alife_simulator_script.cpp`: существующие `alife_object`, `alife_story_object`, `CALifeSimulator::script_register`, `CALifeSimulator::spawns()` и native `valid_spawn_id`/`iterate_alife_objects` из текущей ветки. Экспортировать метод именно `alife_simulator`.
- `src/xrGame/alife_story_registry.cpp:24-39` — add; `alife_story_registry_inline.h` — remove/object. `src/xrGame/alife_simulator_base2.cpp:23-55` register, `57-80` unregister, story registry участвует в жизненном цикле. `src/xrServerEntities/xrServer_Objects_ALife.h:130` `m_story_id`; `xrServer_Objects_ALife.cpp:478,536` сериализация u32. Сопоставить со старым ID и online/offline, исключить stale mapping на освобождённый объект.
- `ScriptsSubsystems/StoryID/StoryIDManager.h/.cpp` — отдельный **строковый** `m_script_story_ID` / `story_objects_engine`, не эквивалент числовому `m_story_id` и `story_object(number)`. Не заменять numeric ID на строковый manager. Согласовать изменения с действительным OP контрактом, включая проверку vcall и флага.
- 186 callsites в `compatibility-audit/LUA_CALL_SITES.csv`, `API_ACTION_QUEUE.csv`, `VERIFIED_PRIORITY_FINDINGS.csv`; не переписывать их все в Lua.

## Definition of done

1. Установить контракт old ID и виртуального вызова по декомпиляции и сопоставимому исходнику. Реализовать узкий native patch без изменения формата сохранений; при неясности остановиться с конкретными доказательствами, не заглушать и не менять реестр вслепую.
2. In-game проверка: отсутствующий object ID / -1 / duplicate не изменяют ни объект, ни реестр. `assign → story_object(new) → object.story_id()`; reassignment и release не оставляют stale mapping; проверить online/offline, повторную регистрацию, сохранение и загрузку созданной тестовой игры. Использовать реально назначенный ID 571 для `aem_arny` и отдельную безопасную тестовую сущность, не трогать основную игру. Не подделывать результат и не отключать регистрацию.
3. Собрать через `tools/build_ixray.ps1 -SourceRoot <.local/ixray-source> -BuildOnly -Execute -Parallel 1 -CompilerJobs 2`. Проверить exact PDB и stage в отдельный `bin_ixray_storyassign` (`tools/verify_local_build.py`, `tools/stage_local_build.py`); не менять предыдущие bins. `tools/run_dev_newgame_test.ps1 -GameRoot <dev> -Bin bin_ixray_storyassign -Tag storyassign-new-game -TimeoutSeconds 150 -Execute`; 300 с для проверки устойчивого update (если не падает). Записать новый первый runtime error, число обновлений, реальный save/load.
4. Сохранить минимальный diff `patches/op22-native-assign-story-id.patch`, metadata SHA и отчёт, обновить checkpoint/очередь/граф. Проверить цепочку с текущими patch dependencies. Никаких commit/push/PR (пользователь делает через Fork). Основная игра read-only. Dev разрешён для тестов; временные probe восстановить по хэшам.

**Стоп-условие Codex:** корректная реализация `assign_story_id`, локальный runtime тест и доказательства по реестру/сохранению. Не расширять задачу на все 49 статических кандидатов. Передать следующий конкретный сбой Dot для дальнейшего разбора.
