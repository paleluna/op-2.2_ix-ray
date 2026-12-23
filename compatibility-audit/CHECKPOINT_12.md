# Контрольная точка 12 — числовой assign_story_id

**Следующий блокер** — `gamedata/scripts/bind_det_arts.script:49`. На выражении `inventory_slots.DETECTOR_ARTS` глобальная `inventory_slots` равна nil. Вызов идёт из `binders/bind_actor.script:277` через `autopause.script:65`. В чистом запуске две записи одной ошибки Lua. В повторном запуске со счётчиком один вход в `actor_binder:update`, завершены `first_update` и `Arena:update()`, полностью завершённых обычных обновлений — 0. При загрузке воспроизводится тот же сбой. На этом работа остановлена.

## Что изменилось после точки 11

- В [десятом патче](../patches/op22-native-assign-story-id.patch) добавлен `alife_simulator:assign_story_id(u16, s32)`. Сверены адреса [по оригинальной DLL и декомпиляции](../docs/CODEX_ASSIGN_STORY_ID.md). Слот `+0x1f0` — `switch_offline`. Удаление прежнего ключа с проверкой владельца добавлено специально для безопасного переназначения. Оригинальный путь явного удаления не содержит.
- [Цепочка](../docs/NATIVE_PATCH_CHAIN_VERIFIED.json) восстановлена от `ebfe2458295a73b4e3e1c011576a5f621f629ce4`, 10 патчей в 7 файлах. [Сборка RelWithDebInfo и PDB](../docs/ASSIGN_STORY_ID_BUILD_VERIFIED.json) совпали по GUID и Age для пяти пар. [Развёртывание](../docs/ASSIGN_STORY_ID_BUILD_STAGE.json) в отдельном `dev/bin_ixray_storyassign`, проверены хеши 58 файлов.
- [Отчёт запуска 12](../docs/RUNTIME_TEST_12_ASSIGN_STORY_ID.json) содержит стек чистого запуска, маркеры тестов и SHA-256. Сырые доказательства — `.local/reports/runtime/storyassign-*.log` и `.probe`. Временные изменения `bind_actor.script` сняты с проверкой хеша. DLTX — 0 ошибок, четыре прежних callback по-прежнему отсутствуют.

## Проверки в движке

| Сценарий | Наблюдение |
| --- | --- |
| Новая игра без тестового кода, лимит 150 с | `aem_manager:829` пройден. Далее сбой в `bind_det_arts`, поэтому длительный тест 300 с не запускали. |
| Повтор со счётчиком | ID 571 разрешился в `aem_arny` с object ID 37492, совпали `aem_id`, реестр, поле и getter. |
| Отдельная игра, online | У лежащего без родителя `bread` №5742 с исходным story ID −1 конфликт с 571 сохранил online. Свободный 1900000570 перевёл объект в offline. После release нет объекта и ключа. Эту игру не сохраняли вручную. |
| Изолированная проверка, offline | Получены четыре ожидаемые диагностики для отсутствующего №65535, −1, занятого 571 и повторного собственного ключа. Владелец 571 сохранился. Предмет №37476 переназначен с 1900000570 на 1900000571, старый ключ исчез. После release оба ключа и объект отсутствовали. Новый предмет №37632 занял те же ключи последовательно. |
| Сохранение и новый процесс | В `_appdata_ixray_/savedgames/op22_sid12.scop` записано и затем загружено 32 576 объектов. До `Arena:update()` по ID 571 найден `aem_arny` №37471, по 1900000571 — `bread` №37632. Старого ключа нет. Удаление загруженного предмета освободило ключ, 571 не изменился. |

**Граница проверки.** Для получения сохранения [тест](../tests/assign_story_id_runtime_probe.py) вызвал консольную команду `save op22_sid12` сразу после `Arena:update()` и досрочно завершал этот вызов актёра на первых тактах. Регистрация, запись и чтение A-Life штатные. После записи в этом изолированном запуске зафиксирован сбой `rx_wmgr.script:654 has_scope` у NPC. В логах также есть сообщения `Unknown command: crash` (44 за запуск, одно при загрузке). В чистой новой игре первым падает `inventory_slots`. Тестовое сохранение содержит дополнительный предмет. Стабильность игры, все 186 мест вызова и перенос старых сохранений ОП не проверены.

## Повторение

Из корня репозитория в PowerShell 7, только для dev. Для каждого повтора нужны свободные имена сохранения и тегов. `normal` только наблюдает. `online` расходует один обычный предмет в отдельной новой игре. В `save` и `load` используйте одно имя.

```powershell
$dev = 'D:\2. Games\2. InstalledGames\ОП-2.2. dev'
$probe = 'tests/assign_story_id_runtime_probe.py'
python tools/verify_native_patch_chain.py
python $probe --game-root $dev normal --tag sid12-normal-repeat
python $probe --game-root $dev online --tag sid12-online-repeat
python $probe --game-root $dev save --tag sid12-save-repeat --save sid12_repeat
python $probe --game-root $dev load --tag sid12-load-repeat --save sid12_repeat
```

[Очередь](RUNTIME_PRIORITY_QUEUE.csv) · [Граф](graphify-out/graph-detail.html) · [Предыдущая точка](CHECKPOINT_11.md)
