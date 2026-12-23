# Контрольная точка 04 — серверный story_id восстановлен

23.12.2026, 11:13. Изменён один C++ файл `src/xrServerEntities/xrServer_Objects_ALife_script.cpp` в закреплённом `.local/ixray-source`. Обратимый [нативный патч](../patches/op22-native-story-id.patch) и [доказательство контракта/хеши](../patches/NATIVE_STORY_ID.json). Оригинальный OP getter `1809afaf0` читает 32-битное поле; цепочка Lua thunk до `1803ed9c8` показывает signed int → double, поэтому не назначенный story ID именно `-1`, а не unsigned 4294967295. Новый server getter читает реальное поле `m_story_id` и возвращает `s32`; клиентский API и registry не изменены.

## Сборка и тесты
- Инкрементальная RelWithDebInfo сборка: exit 0, 64 сек. 5 PE/PDB пар сверены. Из 58 staged файлов изменились только `xrGame.dll` и `xrGame.pdb` (56 совпадают с baseline). Новая сборка в отдельном dev `bin_ixray_storyid`, прежние `bin_ixray` и `bin_ixray_local` сохранены. [Build](../docs/STORY_ID_BUILD_VERIFIED.json), [stage](../docs/STORY_ID_BUILD_STAGE.json).
- Два автозапуска новой игры: `story_id` 98 → 0, `ObjectJobPathName` 46 → 0; DLTX 0. Пробник проверил **реальный валидный 30190**, sentinel **-1** (raw 4294967295), сравнение с `story_ids.INVALID_STORY_ID`. Временные изменения `smart_terrain.script` восстановлены по SHA256. [Runtime test 03](../docs/RUNTIME_TEST_03_STORY_ID.json).
- Игровой процесс всё ещё ограничен другими исключениями. Не утверждаем полную игровую/квестовую и save/load совместимость.

## Граф
Сравнительный Graphify обновлён: 6522 узлов / 6561 связей; интерактивный обзор 2079 узлов / 2116 связей. Native getter помечен как подтверждённо исправленный, следующий P0 `get_table` связан с фактическим runtime и callsite.

## Новые приоритеты
1. `timers.script:395` — отсутствует `CTime:get_table()`, 50 сообщений в каждом тесте, 8 статических вызовов в 7 файлах. Оригинальный OP адрес `18099d940`. Не использовать фальшивый `msec=0`, восстановить точные поля и семантику времени.
2. Ошибки `se_respawn:386`, `bind_lc:24`, `_G:460` (nil actor/object) сохраняются, проверить порядок инициализации после API-разрыва.
3. Отдельно `CBreakableObject`/`obj_breakable_s`, два callback; `assign_story_id` остаётся отдельной задачей registry.

Точная [runtime-очередь](RUNTIME_PRIORITY_QUEUE.csv), [ТЗ](../docs/CODEX_HANDOFF.md). Основная игра, ветки/коммиты/push пользователя не изменены.
