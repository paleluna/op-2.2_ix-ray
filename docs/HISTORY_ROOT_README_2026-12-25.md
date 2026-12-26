# Архив прежней главной страницы — 25.12.2026

Ниже приведено прежнее описание проекта с историческими обозначениями «latest» и контрольными точками. Это **не текущая инструкция**. Ссылки скорректированы на расположение в `docs/`; первичные отчёты остались на прежних местах. Актуальное состояние см. [здесь](STATUS_RU.md).

---

[Открыть путеводитель проекта (локальный HTML)](../guide/index.html) · [Инструкция сопровождения](../guide/MAINTENANCE_RU.md) · [Актуальная передача Wave29](../docs/HANDOFF_WAVE29_RU.md)

**Локальный запуск:** двойной щелчок по `OPEN_GUIDE.cmd` или `guide/index.html`. Без интернета. Путеводитель пересобирается из проекта: `python -B tools/build_guide.py`, проверка: `python -B tools/verify_guide.py`.

[Начать здесь — Wave19, перенос на новый ПК и текущий вылет](../docs/HANDOFF_WAVE19_RU.md)

# OP-2.2 → IX-Ray compatibility research graph

Снимок анализа 23 декабря 2026 г. Это граф знаний, не рабочая сборка игры и не оригинальные исходники.

## Графы

- **Исходный проект**: `graphify-out/graph.json` — 347 053 узла, 865 738 связей. IX-Ray (прикреплённый upstream commit), Lua и конфиги ОП-2.2, документация и аудит несовместимостей.
- **Оригинальный движок**: `bin_decompiled/binary_graph/graph.json` — 71 326 узлов, 238 464 связи; 15 модулей, 58 711 внутренних функций, 3 827 внешних. У 58 708 есть псевдокод, для 3 локально сохранён ассемблер. В графах автоматически присвоенные имена FUN_* означают адрес, а не восстановленное оригинальное имя.
- **Связующий индекс**: `bin_decompiled/OP22_BINARY_API_BRIDGE.csv` — адреса ссылок на 167 из 171 исторического кандидата Lua API. Строковое совпадение не доказывает регистрацию Lua API.
- **Документация**: `graphify-out/wiki/index.md`, `graphify-out/OP22_API_TRIAGE.csv`, бинарный `FUNCTION_INDEX.csv`.

## Восстановление файлов

GitHub ограничивает отдельные файлы 100 MiB. Большие JSON и JS сжаты lossless в gzip и разделены на части до 45 MiB. Топология не обрезана; персональные пути в публикуемых копиях заменены на относительные или условные. Оригинальные бинарники, полный псевдокод и ассемблер не включены.

В PowerShell из корня репозитория:

```powershell
python restore_graphs.py
```

Скрипт проверяет SHA256 каждой части и полного распакованного файла, не перезаписывает отличающийся локальный файл. После восстановления открывайте `graphify-out/graph-detail.html` или `bin_decompiled/binary_graph/graph-detail.html`. Исходные пути в графах служат ссылками на файлы локального проекта, а не означают, что эти исходники включены в репозиторий.

## Дальнейшая адаптация

Сначала точный список Lua → C++ экспортов IX-Ray и фактических привязок ОП-2.2; затем подтверждённые несовместимости, восстановление семантики API и проверка новой игры, сохранений/загрузки и основных механик. Не использовать пустые заглушки для подавления вылетов.


## Адаптация ОП-2.2 под IX-Ray

[Контрольная точка 16](../compatibility-audit/CHECKPOINT_16.md) — ограничения движения при голоде восстановлены. В новой игре следующий сбой в `sleepless.script:57`, отсутствует `get_mainwnd()`.

- [Сравнительный аудит и контрольная точка 01](../compatibility-audit/CHECKPOINT_01.md)
- [Контрольная точка 02](../compatibility-audit/CHECKPOINT_02.md), [подготовленный патч и проверки](../docs/PREPARATION.md)
- [Контрольная точка 03: сборка и первый dev-тест](../compatibility-audit/CHECKPOINT_03.md)
- [Parallel review: five independent agents](../compatibility-audit/PARALLEL_REVIEW_01.md)
- [Checkpoint 35: GBOX dirty offline/online verified](../compatibility-audit/CHECKPOINT_35.md)
- [Checkpoint 34: GBOX and INI save/load verified](../compatibility-audit/CHECKPOINT_34.md)
- [Checkpoint 33: real save and load blockers](../compatibility-audit/CHECKPOINT_33.md)
- [Checkpoint 31: 5000 updates, zero Lua errors](../compatibility-audit/CHECKPOINT_31.md)
- [Checkpoint 30: alife object overload](../compatibility-audit/CHECKPOINT_30.md)
- [Checkpoint 29: GBOX packet verified](../compatibility-audit/CHECKPOINT_29.md)
- [Checkpoint 28: GBOX packet initialization](../compatibility-audit/CHECKPOINT_28.md)
- [Checkpoint 26: GBOX class and persistence](../compatibility-audit/CHECKPOINT_26.md)
- [Checkpoint 25: inventory callback return](../compatibility-audit/CHECKPOINT_25.md)
- [Checkpoint 24: 2000 actor updates](../compatibility-audit/CHECKPOINT_24.md)
- [Checkpoint 23: NPC loot callback](../compatibility-audit/CHECKPOINT_23.md)
- [Checkpoint 22: INI table pair](../compatibility-audit/CHECKPOINT_22.md)
- [Checkpoint 21: server visual name](../compatibility-audit/CHECKPOINT_21.md)
- [Checkpoint 20: spawn INI setter](../compatibility-audit/CHECKPOINT_20.md)
- [Контрольная точка 19: OGF и обычный update](../compatibility-audit/CHECKPOINT_19.md)
- [Контрольная точка 18: 0 Lua-ошибок, OGF-блокер](../compatibility-audit/CHECKPOINT_18.md)
- [Контрольная точка 17: HUD-иконки](../compatibility-audit/CHECKPOINT_17.md)
- [Контрольная точка 15: периодический update](../compatibility-audit/CHECKPOINT_15.md), [ограничения движения](../docs/CODEX_ACTOR_MOVEMENT_RESTRICTION.md)
- [Контрольная точка 14: иммунитеты и третий слот](../compatibility-audit/CHECKPOINT_14.md)
- [Контрольная точка 13: слот детектора](../compatibility-audit/CHECKPOINT_13.md)
- [Контрольная точка 12 — числовой сюжетный ID](../compatibility-audit/CHECKPOINT_12.md)
- [Контрольная точка 11: первый update завершён](../compatibility-audit/CHECKPOINT_11.md), [разбор assign_story_id](../docs/CODEX_ASSIGN_STORY_ID.md)
- [Контрольная точка 10: обход A-Life и регистрация класса](../compatibility-audit/CHECKPOINT_10.md)
- [Контрольная точка 09: spawn ID и обход A-Life](../compatibility-audit/CHECKPOINT_09.md)
- [Контрольная точка 08: первый update актёра](../compatibility-audit/CHECKPOINT_08.md)
- [Контрольная точка 07: diffMSec и генерация аномалий](../compatibility-audit/CHECKPOINT_07.md)
- [Контрольная точка 06: item_in_belt и diffMSec](../compatibility-audit/CHECKPOINT_06.md)
- [Контрольная точка 05: CTime и появление актёра](../compatibility-audit/CHECKPOINT_05.md)
- [Контрольная точка 04: исправленный story_id](../compatibility-audit/CHECKPOINT_04.md), [runtime test 03](../docs/RUNTIME_TEST_03_STORY_ID.json)
- [Первый игровой тест на dev после патча](../docs/RUNTIME_TEST_01.json), [символизированный тест собственной сборки](../docs/RUNTIME_TEST_02.json), [runtime-очередь](../compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv)
- [Окружение C++ сборки и хеши зависимостей](../docs/BUILD_ENVIRONMENT.json), [успешная сборка и PDB](../docs/LOCAL_BUILD_VERIFIED.json)
- [Точное ТЗ для Codex](../docs/CODEX_HANDOFF.md)
- [Офлайн-карта адаптации](../compatibility-audit/graphify-out/graph.html), [полный поиск](../compatibility-audit/graphify-out/graph-detail.html)

`patches/op22-lua-dltx.patch` — предложенный обратимый патч; materialized overlay в игнорируемой `.local/overlay` (не установлен в игру). `tools/` и `tests/` 🧪 генерируют и проверяют только локальные результаты. Пользователь сам ведёт Git/PR через Fork. Не включать игровые бинарники, незапрошенный псевдокод, `.local/`, build и логи в коммиты.



## Latest verified checkpoints
- [Checkpoint 36: is_artefact, 6000 updates](../compatibility-audit/CHECKPOINT_36.md)
- [Checkpoint 37: Dirty GBOX save/load](../compatibility-audit/CHECKPOINT_37.md)
- [Checkpoint 38: 160s controlled new game](../compatibility-audit/CHECKPOINT_38.md)
- [Checkpoint 39: Charger offline and native regression](../compatibility-audit/CHECKPOINT_39.md)
- [Checkpoint 43: Full LTCG fix, 160s clean wave2](../compatibility-audit/CHECKPOINT_43.md)

- [Checkpoint 44: actual actor callbacks and info disable verified](../compatibility-audit/CHECKPOINT_44.md)


[Текущий scope проекта: новая кампания IX-Ray, без импорта старых OP сохранений](../compatibility-audit/PORT_ACCEPTANCE_SCOPE.md).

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

- [Checkpoint 73: CSE byte roundtrip and native Russian localization verified](../compatibility-audit/CHECKPOINT_73.md)

- [Checkpoint 74: original intro, real Zvez interaction and Wave11 build](../compatibility-audit/CHECKPOINT_74.md)

- [Checkpoint 76: Wave11 v136 real CSE mass and native map proof](../compatibility-audit/CHECKPOINT_76.md)

- [Checkpoint 78: visible options and genuine first-quest fresh IX save reload](../compatibility-audit/CHECKPOINT_78.md)

- [Checkpoint 83: Wave12 actual Exo reload/ejection and AMK restrictor diagnostic](../compatibility-audit/CHECKPOINT_83.md)

- [Current scoped verification matrix and remaining acceptance](../compatibility-audit/LATEST_VERIFICATION_MATRIX.md).

- [Checkpoint 84: actual legacy exoskeleton physical equip, charge, movement, save/reload, ejection](../compatibility-audit/CHECKPOINT_84.md).

- [Checkpoint 86: actual corrected weather and same-view authored legacy R2 lighting deployed](../compatibility-audit/CHECKPOINT_86.md).

- [Wave13 frozen native source and actual staged build; first runtime gate active](../compatibility-audit/CHECKPOINT_WAVE13_BUILT.md).

- [Checkpoint 87: actual v137 field persistence, durable server cleanup and paired live Lua](../compatibility-audit/CHECKPOINT_87.md).

- [Wave14 exact native build and critical real healing gate](../compatibility-audit/CHECKPOINT_WAVE14_BUILT.md).

- [Checkpoint 93: genuine native healing/condition and stationary F5 checkpoint PASS](../compatibility-audit/CHECKPOINT_93.md).

- [Checkpoint 94: real charger transfers, native Quit restored and original atlas verified](../compatibility-audit/CHECKPOINT_94.md).
