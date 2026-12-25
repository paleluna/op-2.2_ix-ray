# ОП-2.2 → IX-Ray: сюжетная навигация

**Актуальная точка запуска (25.12.2026):** [START_HERE.md](START_HERE.md) — чистый Wave29 Full33 V4 normal a01. Более ранние названия Wave25/P1 ниже являются историей. Финальные обязательные механические регрессии и release smoke пока не завершены.

Цель: в выходные проходить сюжет в DEV и быстро находить реальный механизм сбоя, не воспроизводя всю историю с нуля и не меняя оригинал.

## Открыть
- [STORY_MAP.html](STORY_MAP.html) — локальная интерактивная карта. Браузер, без Интернета. Поиск по короткому русскому названию задания, ID, флагу, NPC, callback; фильтр по типу и локации. Клик по узлу показывает входящие/исходящие связи, одношаговый граф и исходные строки. @0x… у all.spawn — смещение исходного пакета, НЕ runtime ID.
- [CHAPTERS.md](CHAPTERS.md) — практический ранний маршрут, затем реальные задания и ориентиры поздней кампании. Не выдуманная единая линейная цепочка.
- [LOCATIONS.md](LOCATIONS.md) — 65 реальных локаций; отдельные страницы с NPC, переходами, рестрикторами, координатами и задачами.
- [QUEST_FAMILIES.md](QUEST_FAMILIES.md) — 10 активных авторских семейства и все 1 143 зарегистрированных задания с условиями, objective и callback-связями.
- [START_HERE.md](START_HERE.md) — один запрос для продолжения из реального Wave25 профиля.
- [VENDOR_TASKS.md](VENDOR_TASKS.md) — отдельный каталог generated numeric vendor tasks, условия и rewards.
- [NAVIGATION_CHECKLIST.md](NAVIGATION_CHECKLIST.md) — как диагностировать актуальную развилку и зафиксировать честный результат.

## Машиночитаемые артефакты
- story_graph.json: 137 615 узлов / 196 314 связей; схема edges находится в самом JSON. Использован наследуемый compatibility Graphify 7 191/7 562 и существующие ранние handoff-аудиты, но не повторён аудит движка.
- STORY_MAP.html: 146 023 узла / 225 429 связей с native geography и отдельным vendor layer. Рендерится один выбранный узел, а не все связи.
- task_cards.json: 1 143 задачи с source, objective, входными info, producer, literal item count/effects и location. 624 имеют native target/giver, 15 лишь подсказку имени, 504 пока не имеют уверенной привязки. Локация выдачи задания не всегда место выполнения.
- vendor_task_metadata.json: 2 557 числовых задач из 98 vendor-order (непрерывный runtime enumeration), 305 реально используемых XML шаблонов без отсутствующих IDs; отдельно 150 legacy definitions, из них 148 в legacy list. Это НЕ дополнительные 2 557 зарегистрированных XML objectives или обязательных сюжетных этапов. Поля condlist/target/reward_* и источник включены в HTML под cycle_task_numeric / legacy_vendor_task. Reward_random — пул, не обещанная фиксированная выдача.
- quest_dependencies.json: 635 кандидатных связей в 556 парах заданий; 488 прямой literal gate/shared flag, 147 branch/lexical. 398 задач имеют хотя бы одного возможного предшественника. Остальные не означают «не связаны с сюжетом», порядок неизвестен.
- native_geography.json: exact game.graph 65 уровней/11 868 vertices; exact all.spawn v118 23 341 bounded packet/237 классов. 115 native level_changers, 1 467 space_restrictors декодированы до конца state, 2 262 NPC профиля по source-validated старому trader/common prefix; 676 иных зарегистрированных story IDs — common-prefix candidates, частный tail класса не доказан. 4 silent перехода. teleport_120 имеет declared destination l06_rostok, но dest graph принадлежит l01_escape: отметить для будущего runtime, не доказанный дефект.
- graph_vertex_levels.json: принадлежность каждой вершины реальному уровню. 550 Lua literal dynamic spawn anchors разрешены по game vertex в HTML.
- short_labels.json: 3 361 короткий заголовок/имя, provenance ru XML. Без текста диалогов/нарратива. Конфликтующие ключи отдельно.
- source_manifest.json, coverage.json, view_coverage.json, unresolved.json: версии исходников, счётчики, ссылки без декларации, 2 793 вычисляемых вызова и 2 дубликата phrase ID. Один исходный malformed include без закрывающей кавычки (characters_arhara.xml:1970) замечен отдельно; character_criticals_5.xml также встречается в корректных регистрациях.

## Запрос из PowerShell
В папке STORY_NAVIGATION, Python 3, read-only:

    python query_story.py --find open_door_sidor
    python query_story.py --find Шахтёр --max 20
    python query_story.py --node info:open_door_sidor --depth 2 --max 40
    python query_story.py --task storyline_eliminate_gunslinger
    python query_story.py --vendor 000000

Для нового снимка с той же версией DEV: build_story_index.py → build_native_geography.py → build_vendor_tasks.py → build_story_views.py → build_quest_dependencies.py. Эти скрипты не импортируют игровые Lua и не запускают игру. В исходный game directory ничего не пишут; карты только в compatibility-audit/STORY_NAVIGATION. Все файлы хранить вместе.

## Границы достоверности
- literal, native packet: точное наличие исходного условия/эффекта/поля; не доказательство его выполнения в живой игре.
- lexical_literal, lexical_call, literal_OP_global_helper: ссылка привязана к ближайшей named function; вложенные anonymous/table functions, вычисляемые аргументы и порядок исполнения требуют ручной проверки.
- references_item/references_string_callback: строковый литерал, не обязательно требование или фактический вызов.
- Условия разных фраз/branches нельзя объединять в одно обязательное AND. Дубликаты phrase ID, динамические init_func и неизвестные callbacks остаются отдельными случаями. Точный граф обязательных веток требует runtime.
- Координаты native spawn — исходный центр/позиция, не доказанная безопасная позиция телепорта. Переход может быть удалён / появляться только после флага, как story91, даже при присутствии в all.spawn.
- Не выдавать себе сюжетные флаги/предметы, не включать скрытые телепорты, не подменять callbacks и не ускорять полный сюжетный прогон без отдельной синтетической маркировки.
- Статический охват всех зарегистрированных заданий, активных статических XML/LTX и Lua достигнут. Полный порядок всех сюжетных развилок, реальные runtime условия, все 65 локаций и поздние этапы НЕ пройдены и не сертифицированы.

## Версии проверки
VERIFICATION_V1.json сохранён без изменений: исходный проверенный view 143315/211723, SHA2df390a94c8993c48d61d6d012cc794d3f4a5d096b2abee5bc2fe72847cebfb5. Текущий VERIFICATION.json повторно проверяет новый generated vendor layer и всю карту. Базовый story_graph.json остался тем же.
