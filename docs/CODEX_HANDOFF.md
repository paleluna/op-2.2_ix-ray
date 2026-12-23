# ТЗ для Codex: следующая работа над IX-Ray

## Контекст и границы

Сначала прочитай `docs/PREPARATION.md`, `docs/BUILD_PREFLIGHT.json`, `compatibility-audit/CHECKPOINT_01.md`, `compatibility-audit/VERIFIED_PRIORITY_FINDINGS.csv`. Полная статическая инвентаризация уже выполнена; не повторять исследование всех 668 Lua-скриптов/всего движка. Пользователь самостоятельно ведёт Git в Fork. Никаких branch/commit/push/PR без его команды. Игра и оригинальные бинарники read-only до отдельной разрешённой проверки dev-копии. Работать с исходным IX-Ray commit `ebfe2458295a73b4e3e1c011576a5f621f629ce4` и полным checkout, не со sparse снимком.

## Задача A — Astra 6.3 High, диагностика

- Проверить инструментальную цепочку и собрать символы того же исходного base (RelWithDebInfo, затем Debug при необходимости). Лог build 10179 от 21.12.2026 не доказывает совпадение PDB новой локальной сборки. `docs/BUILD_PREFLIGHT.json` содержит SHA256 текущих бинарников.
- Воспроизвести старый вылет. Break on first-chance C++ exception и Lua error, отследить точный объект, тип исключения, Lua call site, C++ функцию. `CScriptStorage::print_output` и `xrFactory_Destroy+offset` не являются доказанными местами ошибки.
- Сохранить результат с координатами исходника, символизированным stack trace и воспроизводимым сценарием; остановиться на понятной причине либо документированном blocker. Не исправлять десятки несвязанных мест.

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
