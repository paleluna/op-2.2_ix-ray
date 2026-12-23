# ОП-2.2 → IX-Ray: рабочая wiki проекта
Состояние: 23.12.2026. **Цель:** полноценный перенос ОП-2.2 на IX-Ray SoC с сохранением игровых механик, сюжета и корректности сохранений; оптимизация после стабилизации.

## Сейчас

[Контрольная точка 16](../../compatibility-audit/CHECKPOINT_16.md) — ограничения движения при голоде восстановлены. В новой игре следующий сбой в `sleepless.script:57`, отсутствует `get_mainwnd()`.

## Ранее
23.12, 10:36: после установки обратимого патча только в dev повторный старт новой игры устранил 15 DLTX ошибок и два клавиатурных callback gap. C++ exception и прежний стек воспроизвелись. Затем локальная сборка с PDB дала символизированный стек и конкретную первую Lua ошибку `cse/smart_terrain.script:318 story_id()`. **Server story_id восстановлен и подтверждён двумя тестами; следующий P0 `CTime:get_table()` в timers:395.** См. [статус и диагностику](01-status.md), [первый игровой тест](../../docs/RUNTIME_TEST_01.json), [план](05-roadmap.md).

## Быстрые маршруты
| Что нужно понять | Открыть |
|---|---|
| Что уже сделано и что подтверждено | [01-status.md](01-status.md) |
| Какие функции менять, что уже покрывает op22_compat.script | [02-api.md](02-api.md), [все 171 кандидата](api-candidates.md) |
| Секции, конфиги, Lua и нативные классы; различия двух gamedata | [03-config.md](03-config.md) |
| Что известно об оригинальном движке, патче и производительности | [04-original-engine.md](04-original-engine.md) |
| Очерёдность работ и критерии приёмки | [05-roadmap.md](05-roadmap.md) |
| Как эффективно использовать Graphify | [06-workflow.md](06-workflow.md), [типы связей](graph-relations.md) |
| Какие исходники, отчёты и результаты являются доказательствами | [07-sources.md](07-sources.md) |
| DLTX: отдельный перечень override-секций | [dltx-overrides.md](dltx-overrides.md) |

## Инструменты
- [Graphify: агрегированная карта](../graph.html) — крупные группы, подписанные реальными узлами-представителями.
- [Граф точных имён и связей](../graph-detail.html) — поиск отдельного метода, класса, скрипта, файла, секции и документа; соседние узлы с доказательствами.
- [Сравнение конфигов CSV](../OP22_CONFIG_DIFF.csv), SQLite `OP22_CONFIG_INDEX.sqlite`.
- [Сводка и ограничение графа](../OP22_GRAPH_README.md).
- [Список кандидатов API CSV](../OP22_API_TRIAGE.csv).

## Правило
Единый граф, но слои раздельны. ОП-2.2: Lua и активные конфиги, отчёты по старому бинарнику. IX-Ray: точный C++ исходный коммит, штатная gamedata, документация. Исходники старого C++ ОП-2.2 отсутствуют. Не перепутать снимок с оригиналом и не заменять игровые параметры только потому, что они отличаются от базовых IX-Ray. Любое изменение проверять в dev-копии, результат и следующий шаг дописывать в wiki.
- [Декомпиляция оригинального движка](08-binary-engine.md)

- [Контрольная точка 02: подготовка адаптации](../../compatibility-audit/CHECKPOINT_02.md)

- [Контрольная точка 03: сборка и первый dev-тест](../../compatibility-audit/CHECKPOINT_03.md)

- [Подтверждённая runtime-очередь](../../compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv)

- [Контрольная точка 04: story_id восстановлен](../../compatibility-audit/CHECKPOINT_04.md)

- [Контрольная точка 05: CTime и появление актёра](../../compatibility-audit/CHECKPOINT_05.md)

- [Контрольная точка 06: item_in_belt и diffMSec](../../compatibility-audit/CHECKPOINT_06.md)

- [Контрольная точка 07: создание аномалий](../../compatibility-audit/CHECKPOINT_07.md)
- [Контрольная точка 08: первый update актёра](../../compatibility-audit/CHECKPOINT_08.md)
- [Контрольная точка 09: spawn ID и A-Life](../../compatibility-audit/CHECKPOINT_09.md)
- [Контрольная точка 10: обход A-Life и регистрация класса](../../compatibility-audit/CHECKPOINT_10.md)
- [Контрольная точка 11: первый update завершён](../../compatibility-audit/CHECKPOINT_11.md)
- [Разбор числового assign_story_id](../../docs/CODEX_ASSIGN_STORY_ID.md)
- [Контрольная точка 12 — числовой сюжетный ID](../../compatibility-audit/CHECKPOINT_12.md)
- [Контрольная точка 13: слот детектора](../../compatibility-audit/CHECKPOINT_13.md)
- [Контрольная точка 14: иммунитеты и третий слот](../../compatibility-audit/CHECKPOINT_14.md)
- [Контрольная точка 15: периодический update](../../compatibility-audit/CHECKPOINT_15.md)
- [Ограничения движения](../../docs/CODEX_ACTOR_MOVEMENT_RESTRICTION.md)
- [Контрольная точка 17: HUD-иконки](../../compatibility-audit/CHECKPOINT_17.md)
- [Контрольная точка 18: 0 Lua-ошибок, OGF-блокер](../../compatibility-audit/CHECKPOINT_18.md)
- [Контрольная точка 19: OGF и обычный update](../../compatibility-audit/CHECKPOINT_19.md)

- [Checkpoint 20: spawn INI setter](../../compatibility-audit/CHECKPOINT_20.md)

- [Checkpoint 21: server visual name](../../compatibility-audit/CHECKPOINT_21.md)

- [Checkpoint 22: INI table pair](../../compatibility-audit/CHECKPOINT_22.md)

- [Checkpoint 23: NPC loot callback](../../compatibility-audit/CHECKPOINT_23.md)

- [Checkpoint 24: 2000 actor updates](../../compatibility-audit/CHECKPOINT_24.md)

- [Checkpoint 25: inventory callback return](../../compatibility-audit/CHECKPOINT_25.md)

- [Checkpoint 26: GBOX class and persistence](../../compatibility-audit/CHECKPOINT_26.md)

- [Checkpoint 28: GBOX packet initialization](../../compatibility-audit/CHECKPOINT_28.md)

- [Checkpoint 29: GBOX packet verified](../../compatibility-audit/CHECKPOINT_29.md)

- [Checkpoint 30: alife object overload](../../compatibility-audit/CHECKPOINT_30.md)

- [Checkpoint 31: 5000 updates, zero Lua errors](../../compatibility-audit/CHECKPOINT_31.md)

- [Checkpoint 33: real save and load blockers](../../compatibility-audit/CHECKPOINT_33.md)

- [Parallel review: five internal agents](../../compatibility-audit/PARALLEL_REVIEW_01.md)

- [Checkpoint 34: GBOX and INI save/load verified](../../compatibility-audit/CHECKPOINT_34.md)

- [Checkpoint 35: GBOX dirty offline/online verified](../../compatibility-audit/CHECKPOINT_35.md)

- [Checkpoint 36: is_artefact, 6000 updates](../../compatibility-audit/CHECKPOINT_36.md)
- [Checkpoint 37: Dirty GBOX save/load](../../compatibility-audit/CHECKPOINT_37.md)
- [Checkpoint 38: 160s controlled new game](../../compatibility-audit/CHECKPOINT_38.md)
- [Checkpoint 39: Charger offline and native regression](../../compatibility-audit/CHECKPOINT_39.md)
- [Checkpoint 43: Full LTCG fix, 160s clean wave2](../../compatibility-audit/CHECKPOINT_43.md)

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
