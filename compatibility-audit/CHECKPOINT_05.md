# Контрольная точка 05 — CTime и появление актёра

23.12.2026, 11:32. Продолжаем только по подтверждённым ошибкам, не правим весь статический список.

- `CTime:get_table`: оригинальный OP getter `18099d940` возвращает семь индексных и семь именованных полей `year, month, day, hour, min, sec, msec`; имена подтверждены строками бинарника. Восстановлен в одном IX-Ray registration unit через штатный `xrTime::get`, без фиктивных миллисекунд. Инкрементальная сборка прошла, 5 PDB совпали, отдельный dev `bin_ixray_time`. [Build](../docs/TIME_TABLE_BUILD_VERIFIED.json).
- Live проверка: 14 ключей, реальная игровая миллисекунда 315, високосная дата 2012-02-29 23:59:59.999 и переход на 2012-03-01 00:00:00.000, таблицы независимы. Ошибка `get_table`: 50 → 0. Временный probe восстановлен.
- Три узких Lua lifecycle guards для реальных вызовов `db.actor` до регистрации: `se_respawn:update_online`, `lc_binder:update`, `xr_logic` только `on_actor_*`. 9 mock/синтаксических проверок прошли, при наличии актёра исходные решения сохранены. Не подменяем координаты и не скрываем остальные условия. [Patch](../patches/op22-actor-lifecycle.patch).
- Тест guards уточнил исходное C++ исключение: `CActor::net_Spawn → CGameObject::net_Spawn → CScriptBinder::reinit → actor_binder:reinit`. В OP два unguarded callback `on_zoom_in/out`, в IX-Ray реально `weapon_zoom_in/out` с `(owner, weapon)`. Централизованный мост сохраняет native OP путь, адаптирует только аргументы IX-Ray, отписывает те же ID. 7 mock/синтаксических проверок. [Patch](../patches/op22-zoom-bridge.patch).
- Повтор: все before/after маркеры reinit пройдены, **actor net_spawn entered, db.actor registered id=0**. Generic C++ exception и прежние nil actor ошибки не воспроизвелись. Первый новый runtime blocker — `inventory.script:279 item_in_belt`. Первый update актёра пока не подтверждён.
- [Фактические тесты и стеки](../docs/RUNTIME_TEST_04_TIME_ACTOR_ZOOM.json). В процессе следующий точный native метод `item_in_belt`; оригинальные три перегрузки подтверждены декомпиляцией, включая поиск по подстроке секции, а не строгому равенству.

Основная игра не изменена; предыдущие тестовые bin-папки сохранены. Git ветки, коммиты и push только у пользователя.

Graphify: 6529 узлов / 6575 связей, интерактивный обзор 2086 / 2130; первый барьер item_in_belt привязан к фактическому callsite.
