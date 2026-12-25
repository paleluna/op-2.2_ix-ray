# Чеклист прохождения (для пользователя и агента)

## Один обычный тестовый маршрут
1. Зафиксировать точный runtime profile/бинарники/версию scripts и хеш входного сейва. Оригинал отдельно read-only; не пользоваться оригинальной папкой для патчей.
2. В игре обычный HUD, actor alive. Экран паузы/intro завершать оригинальным действием; не выдавать себе поршни.
3. Найти текущий PDA task (STORY_MAP.html по RU имени) или точному ID из пассивного наблюдателя. Открыть карточку задачи, её objective и входные info, а также source producer.
4. Для каждой цели проверить native NPC/target story ID, актуальную локацию, состояние online, точный profile/section. World name не уникален без native offset / story ID / реального runtime ID. При отсутствии NPC проверить authored spawner/cond и диалоговые условия, не создавать его.
5. Для диалога проверить фактический доступный topic, has/dont_has_info, precondition callback и конкретные фразы. Не объединять взаимоисключающие ветки. После разговора записать флаг, task objective, ID/owner выданного предмета, деньги/награду (где применимо).
6. Для рестриктора проверить точную inline INI/section, native shape, node/graph, реальный вход/выход, timer callback. Wait фактическое исходное время; не подменять timer/setup. Особо проверить save/load до и после триггера, если сценарий разрешает.
7. Для перехода сначала source level_changer, actual native story ID, unlock flag/spawn existence, реальный UI и destination. Сравнить native target graph/node/position. Silent — отдельная ветка. Несовпадение имени destination/graph проверять отдельно.
8. Сохранение обычным способом лишь после отсутствия save_prohibited/no_save, вне паузы/телепорта/диалога; отдельное имя сейва для сценария. Хеш исходного сейва неизменен.
9. После cold reload повторить read-only снимок тех же существующих ID/флагов/задач и убедиться, что штатные одноразовые выдачи не продублировались.
10. Записать PASS, PARTIAL или FAIL только относительно реально исполненного шага. Синтетическая реконструкция/стенд — отдельная категория, никогда не доказательство полного прохождения.

## Если сюжет остановился
- Не выдаётся тема диалога: topic → NPC profile → dialog-level gate → phrase-level gate → precondition callback.
- Не обновилась цель: task→objective→completion_condition / function_complete; найти true flag producer и действие, которое его выставляет.
- Исчез рестриктор: native name/ID/shape/INI, прежняя запись сохранения, active section, server/client owner, условие завершения, legit release. Wave25 fix narrow, не включать blanket respawn.
- Не появляется маркер перехода: native story_id, authored entity spawn/delete source, map spot и quest gate. Присутствие в all.spawn ≠ наличие в текущем мире.
- Награда: реальные custody/unique items, condition, money delta, callback не повторился. Не считать предмет «пропавшим», если authored strip/consume выполняется штатно.
- Следующая квестовая цепочка: query_story.py --task ID → candidate predecessors/successors (возможные, не абсолютные), открыть точное исходное место и подтвердить actual flags/actor conditions. Для динамических unresolved веток читать список unresolved.json.
- В отчёте: сейв SHA, текущий уровень/гейм- и левел-vertex, актуальный task root/objective states, релевантные info, native NPC/story object, ID предметов, source path:line, expected/observed, лог и screenshot если уместно, следующий обычный шаг.
