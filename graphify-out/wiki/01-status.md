# Статус адаптации: подтверждённое и открытое
[Назад к wiki](index.md)

## Хронология
| Этап | Результат / статус |
|---|---|
| 22.12, исходное исследование | 69 старых логов, 31 архив (~43,15 ГиБ), исходный X-Ray OP 2.2a x64 08.02.2022, xrCore 8402 (по логам). |
| Экспериментальный Lua-патч спавнера | ZIP цел, 12 тестов с имитацией API прошли согласно чату; в реальной игре не проверен, не установлен автоматически. |
| Выбор платформы | IX-Ray SoC CI build 10179 от 21.12.2026, точный исходный коммит ebfe2458295a73b4e3e1c011576a5f621f629ce4. Не путать со стабильным r1.3.6 для CoP. |
| Подготовка dev | Распакованная gamedata, патч dbz_patch учтён; HD и gamedata_fixs отделены; основной OP-2.2 не изменён. Исправлен пустой язык на rus; меню открылось. |
| Новая игра | all.scop записывался, геометрия Кордона загружалась; до управления актором и проверки сохранения/загрузки не дошли. |
| Централизация | op22_compat.script используется 57 скриптами; 664 исполняемых .script прошли LuaJIT-компиляцию (4 дополнительных .lua в графе не входят в этот тест). |
| Текущий блокер | 23.12.2026 11:13: server story_id восстановлен и проверен. Следующая подтверждённая API ошибка `timers.script:395 CTime:get_table`; actor nil остаётся. |
| Graphify | Код, документы и две конфигурационные базы связаны в одном графе; есть точные ссылки, индексы и ограничения. |

## Реальная проверка после patchset (23.12.2026, 10:36)

- Только dev-копия: четыре Lua/DLTX файла заменены с проверкой SHA256, оригиналы сохранены в `.local/patch-backup`. Основная игра не изменена.
- 15 → 0 DLTX ERROR; 4 → 2 отсутствующих callback (`infoportion_disable`, `on_object_hit`) ; `Cannot register class CBreakableObject` и `obj_breakable_s` сохраняются.
- Снова достигнут старт новой игры и загрузка скриптов. C++ исключение и все 25 кадров стека совпадают с предыдущим запуском. Игровое управление/save-load ещё не проверены.
- [Отчёт запуска](../../docs/RUNTIME_TEST_01.json), [точные RVA 12 кадров xrGame](../../docs/RUNTIME_STACK_RVAS.csv), [актуальное ТЗ](../../docs/CODEX_HANDOFF.md).

## Новая локальная сборка (23.12.2026, 10:56)

- Сборка RelWithDebInfo завершена, 5 PE/PDB пар совпадают. Во время новой игры получены реальные строки C++.
- Первая runtime-ошибка: `smart_terrain:318 story_id`, 98 записей в журнале; `ObjectJobPathName` 46 записей позже. Количество повторов — не число самостоятельных причин. Ранее также сохраняется `obj_breakable_s`.
- [Символизированный тест](../../docs/RUNTIME_TEST_02.json), [runtime-очередь](../../compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv).

## Базовый журнал до патча (22.12.2026)
Папка оригинала журнала: `OP22_DEV/_appdata_ixray_/logs/`, файл `ixray-2026.12.22-16.16.51-local-user.log` (базовый журнал до патча).
- L14: xrCore build 10179. L16–24 и далее: DLTX override отсутствующих outfit_base, af_base, mutant_krovosos_jaw и других секций из mod_system_ixray.ltx.
- L551: all.scop успешно записан. Это не доказательство корректности сохранения игрового прогресса.
- L749–751: отсутствуют callback infoportion_disable, on_keyboard_press, on_keyboard_release.
- L753: `[LUA] Error: C++ exception`; L758–760: CScriptStorage::print_output в src/xrScripts/script_storage.cpp:584. Это обработчик сообщения, а не установленная причина.
- L763+: неполный стек с большими смещениями от xrFactory_Destroy. Без символов такие имена нельзя считать истинной функцией, вызвавшей сбой; подходящих PDB в bin_ixray и ixray/publish не найдено.
- Предыдущие логи 16:10:08 (bind_actor:693 Inventory nil), 16:14:57 (rx_bandage:49 get_bleeding nil); адаптер добавил соответствующие изменения, но полное регрессионное тестирование ещё нужно.

**Гипотезы:** DLTX, callbacks, custom_data/shape/story IDs и порядок инициализации могут влиять на запуск. Пока не установлен первопричинный стек, ни одну не объявлять доказанной причиной C++ exception.

## Ограничения
Не изменять основную игру `OP22_ORIGINAL`. Dev `OP22_DEV` уже отдельная копия. Не создавать дополнительные полные копии игры без нужды. work/ix22 (~6,9 ГБ) прежняя попытка очистить была отклонена проверкой; не удалять автоматически. Снимки Graphify на C: предназначены для анализа, не для запуска игры.
## Native story_id (23.12, 11:13)
Два теста новой игры на `bin_ixray_storyid`: ошибки story_id 98→0, ObjectJobPathName 46→0; реально проверены valid 30190 и sentinel -1. [Контрольная точка 04](../../compatibility-audit/CHECKPOINT_04.md).

## CTime и actor reinit (23.12, 11:32)
CTime:get_table 50→0, 14 полей проверены. Мост weapon_zoom_in/out убрал C++ исключение reinit; actor зарегистрирован (ID 0). Следующая подтверждённая ошибка `inventory:279 item_in_belt`. [Checkpoint 05](../../compatibility-audit/CHECKPOINT_05.md).

## item_in_belt (23.12, 11:34)
Три bool перегрузки восстановлены, отрицательные проверки на пустом поясе прошли, missing method исчез. Позитивные сценарии ожидают gameplay. Следующий P0 `horrortime:93 diffMSec`.

## Первый update актёра (23.12, 11:50)
`diffMSec`, `add_shape` и три реально вызванных nsafe aliases проверены в движке. Актёр зарегистрирован, update вошёл; ошибка `id_cleaner:86 valid_spawn_id`. См. [checkpoint 08](../../compatibility-audit/CHECKPOINT_08.md).

## Spawn graph (23.12, 11:55)
`valid_spawn_id` true для 2906, false для 65535. Первый update теперь дошёл до `all_spawn_fix:38 iterate_alife_objects`. [Checkpoint 09](../../compatibility-audit/CHECKPOINT_09.md).

## Обход A-Life (23.12, 11:59)
32827 объектов, 197 release; регистрация CBreakableObject больше не падает. Следующий P0 `crow_manager:15 level.iterate_level_objects`. [Checkpoint 10](../../compatibility-audit/CHECKPOINT_10.md).

## Первый update завершён (23.12, 12:03)
823 client objects; actor найден; `first_update completed`. Следующий P0 `aem_manager:829 assign_story_id`, сложный numeric registry/save-load. [Checkpoint 11](../../compatibility-audit/CHECKPOINT_11.md), [ТЗ Codex](../../docs/CODEX_ASSIGN_STORY_ID.md).

## Контрольная точка 12 — числовой реестр

Проверены 10 патчей, [новая игра и изолированное сохранение с повторной загрузкой](../../docs/RUNTIME_TEST_12_ASSIGN_STORY_ID.json). Сборка `dev/bin_ixray_storyassign`. Назначение ID 571 прошло, обычный update останавливается в `bind_det_arts.script:49` на отсутствующей `inventory_slots`. [Результаты и границы проверки](../../compatibility-audit/CHECKPOINT_12.md). Сбой NPC в изолированном тесте отмечен отдельно.

## Слот детектора (23.12, 12:28)
Три фактических конфигурации slot=8, IX runtime=9; first_update завершён. Следующий P0 `get_immunities_from_belt`. [Checkpoint 13](../../compatibility-audit/CHECKPOINT_13.md).

## Иммунитеты и третий слот (23.12, 12:31)
Пустой пояс возвращает корректную таблицу; положительная проверка требует повторения после ошибочной временной пробы. Следующий блокер SHOTGUN=14. [Checkpoint 14](../../compatibility-audit/CHECKPOINT_14.md).

## Периодическое обновление (23.12, 12:34)
Пустой пояс и SHOTGUN не падают; update200 дошёл до `hunger:74 set_actor_movement_restriction`. [Checkpoint 15](../../compatibility-audit/CHECKPOINT_15.md), [ТЗ Astra](../../docs/CODEX_ACTOR_MOVEMENT_RESTRICTION.md).

## HUD (23.12, 13:06)
Реальный scroll view и Lua-владение проверены; get_mainwnd больше не падает. Следующие BIODEV и has_scope. [Checkpoint 17](../../compatibility-audit/CHECKPOINT_17.md).

## BIODEV и NPC (23.12, 13:09)
0 Lua/DLTX, живые игровые проверки совпали. Следующий P0 `ak74_stick_noz` отсутствует в OGF; модель прочитана. [Checkpoint 18](../../compatibility-audit/CHECKPOINT_18.md).

## OGF (23.12, 13:15)
Прежняя фатальная ошибка motion отсутствует, один обычный update завершён. Новый P0 set_ini_lua_string. [Checkpoint 19](../../compatibility-audit/CHECKPOINT_19.md).

## Checkpoint 20

`set_ini_lua_string` runtime verified: real respawn, boundary and cache semantics; 100 actor update entries. Next confirmed server `get_visual_name` owner mismatch. See [checkpoint 20](../../compatibility-audit/CHECKPOINT_20.md).

## Checkpoint 21

100 completed normal actor updates; server visual matched client. Next INI table pair. [Details](../../compatibility-audit/CHECKPOINT_21.md).

## Checkpoint 22

INI table getters/writer round-trip and four NPC getters verified. Next NPC loot inventory method. [Details](../../compatibility-audit/CHECKPOINT_22.md).

## Checkpoint 23

NPC loot callback returned; next raw item addon state getter in AI. [Details](../../compatibility-audit/CHECKPOINT_23.md).

## Checkpoint 24

2000 completed ordinary actor updates, actual getter fixed; next periodic monster corpse cleanup `is_empty_ruck`. [Details](../../compatibility-audit/CHECKPOINT_24.md).

## Checkpoint 25

Earlier intermittent C++ exception in inventory callback. Explicit bool return fixed and mocked; native ruck runtime still pending. [Details](../../compatibility-audit/CHECKPOINT_25.md).

## Checkpoint 26

Actual trader CL_GBOX factory fatal, independent prior inventory error still open. Original GBOX storage format identified and dedicated patch compiling. [Details](../../compatibility-audit/CHECKPOINT_26.md).

## Checkpoint 28

GBOX client/server creation and real binder called. Actual NET_Packet length uninitialized; fix rebuilding. [Details](../../compatibility-audit/CHECKPOINT_28.md).

## Checkpoint 29

GBOX/NET_Packet real round-trip verified. Earlier intermittent NPC inventory exception remains; save/load pending. [Details](../../compatibility-audit/CHECKPOINT_29.md).

## Checkpoint 30

Intermittent NPC inventory exception localized to missing fourth alife.object(client) overload. Exact native patch compiling. [Details](../../compatibility-audit/CHECKPOINT_30.md).

## Checkpoint 31

5000 completed normal updates, zero Lua errors, actual A-Life overload and three empty rucks verified; next native map spot fatal. [Details](../../compatibility-audit/CHECKPOINT_31.md).

## Checkpoint 33

Real save and object deserialization confirmed, load Lua key aliases missing; map config applied, GBOX offline lookup improved. [Details](../../compatibility-audit/CHECKPOINT_33.md).

## Independent parallel review

[Five completed read-only agent reviews](../../compatibility-audit/PARALLEL_REVIEW_01.md): callbacks, level transitions, GBOX persistence, resources, remaining API candidates.

## Checkpoint 34

Actual GBOX/INI save/load readback verified. Alt aliases resolved load error. Next HUD debug bone invalid; separate offline test. [Details](../../compatibility-audit/CHECKPOINT_34.md).

## Checkpoint 35

GBOX dirty and clear offline→online cycles verified. Next actual inventory is_artefact. Five agents reactivated for isolated candidate patches/tests. [Details](../../compatibility-audit/CHECKPOINT_35.md).


## Checkpoint 36

`is_artefact` подтверждён на реальном артефакте и актёре; 6000 завершённых update. Следующий блокер `current_ammo_section`, шестипатчевая сборка и реальные тесты в работе. См. [Checkpoint 36](../../compatibility-audit/CHECKPOINT_36.md).


## Checkpoint 37

Dirty GBOX сохранение и загрузка подтверждены на реальном объекте ID 39202, без ручного flush; следующий P0 `id_to_action_name` найден при обработке клавиатуры. [Доказательства](../../compatibility-audit/CHECKPOINT_37.md).


## Checkpoint 38

Первый чистый 160-секундный контрольный прогон (exit 0; Lua/DLTX 0); charger save ID 39213. 34 нативных патча в проверенной цепочке. [Доказательства](../../compatibility-audit/CHECKPOINT_38.md).


## Checkpoint 39–41

Реальный offline цикл зарядника подтверждён, точная запись в .scop подтверждена безопасным разбором. Общая новая сборка дважды воспроизвела независимый нативный C++ вылет, full relink той же исходной версии в работе. [Checkpoint](../../compatibility-audit/CHECKPOINT_39.md).


## Checkpoint 43

Регрессия LTCG доказана на машинном коде и устранена полной перелинковкой; 160s чистый прогон, четыре callback warnings исчезли. Wave3: 37 групп нативных патчей, 56 файлов, сборка/реальные проверки продолжаются. [Checkpoint](../../compatibility-audit/CHECKPOINT_43.md).

- [Checkpoint 44: actual actor callbacks and info disable verified](../../compatibility-audit/CHECKPOINT_44.md)

- [Checkpoint 45: live NVP spawn and fresh IX-only scope](../../compatibility-audit/CHECKPOINT_45.md)

- [Checkpoint 46–47: actual DX9 DDS, keyboard, PNV equip diagnosis](../../compatibility-audit/CHECKPOINT_47.md)

- [Checkpoint 48: new IX save and exact HD restore](../../compatibility-audit/CHECKPOINT_48.md)
- [Checkpoint 49: actual IX save reload and resave](../../compatibility-audit/CHECKPOINT_49.md)

- [Checkpoint 50: actual legacy PNV equipped and activated](../../compatibility-audit/CHECKPOINT_50.md)

- [Checkpoint 53: actual article reload and ALife hook](../../compatibility-audit/CHECKPOINT_53.md)

Latest: [Checkpoint 55 - Wave7 verified, Wave8 source-only](../../compatibility-audit/CHECKPOINT_55.md). Full campaign validation remains pending.

- [Checkpoint 57: Wave8 compiled, actual r_vec3 and ALife helpers](../../compatibility-audit/CHECKPOINT_57.md). Full story pending.

- [Checkpoint 62: real UI rendering, timer save/load and archive](../../compatibility-audit/CHECKPOINT_62.md). Wave9 fresh-link and full campaign pending.

- [Checkpoint 70: Wave10 verified, stop point](../../compatibility-audit/CHECKPOINT_70.md). Full campaign pending.
