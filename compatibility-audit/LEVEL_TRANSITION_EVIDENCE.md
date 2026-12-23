# OP-2.2: callback запрета перехода между уровнями (кандидат)

Статус: **подготовлено и статически проверено, не применено агентом**. Нужна сборка/реальный runtime-тест после интеграции главным агентом. Изменения только в изолированном каталоге `agent-staging/level-transitions`, без правок живого IX-Ray или gamedata, без запуска игры, сборки, коммитов и push.

## Содержимое и порядок применения

1. `01-visibility.diff` (3 файла, 31 добавленная строка): `enemys_see_actor`, точный список ID из HUD visibility, без Lua заглушек.
2. `02-callbacks.diff` (8 файлов, 65 добавленных строк): `set_callback_ex`, два callback enum/export и обработка в UI до открытия диалога.
3. `sha256.json`: SHA-256 исходных и реконструированных результатов по всем 11 файлам. CRLF исходников сохранены. Второй diff перебазирован с учётом уже добавленного `eInfoPortionDisable`, его значение и экспорт сохранены.
4. `op22_level_transition_probe.script`: временный dev-only probe. Не включать в релиз; использовать после регистрации обычных callback в actor_binder.
5. `verify_probe_mock.lua`: автономная проверка сценариев самого probe, не проверяет C++ движок.

Порядок необходим: если включить события без `enemys_see_actor`, обработчик binder вызовет отсутствующий метод и запретит автоматические переходы с ошибкой. Оба diff не пересекаются по файлам. Другие изменения в enum/export после создания кандидата требуют ручного merge, не замены файла целиком.

## Доказательства из оригинального движка

Файл: `D:/2. Games/2. InstalledGames/ОП-2.2. dev/bin_decompiled/modules/xrGame.dll/pseudocode.c` (виртуальные адреса Ghidra):

| Адрес | Наблюдаемое поведение |
|---|---|
| `1807837d8` | Регистрация `on_before_actor_change_level=0x34`, `on_after_fail_actor_change_level=0x35`. IX-Ray не должен повторять числовые значения, так как собственный enum отличается. |
| `1805d9830` | Регистрация `set_callback_ex` (3 перегрузки), `enemys_see_actor`. |
| `1805de480`, `1805de3f0`, `1805de380` | Перегрузки callback_ex: тип+функция, тип+функция+self, один тип для сброса. |
| `18083cb10`, `18083cbd0` | Раздельные карты bool и void callback в объекте (смещения +0x208/+0x200). |
| `180b66490` | Перед проверкой уже открытого диалога запросить bool callback 0x34, шесть args `(u16 game_vertex, u32 level_vertex, Fvector pos, Fvector ang, Fvector cancel_pos, Fvector cancel_ang)`. Вернул false: передать те же args, заново скопировав все четыре вектора, в обычный callback 0x35; закончить функцию без выдачи UI. True: штатно открыть диалог, используя неизменённые векторы. |
| `1805bc2d0`, `1805bc630` | Обёртки bool/void с поддержкой self; bool при отсутствии обработчика в оригинале = false. |
| `180927ca0`, `1809273a0` | Обычная коллизия level changer и повторный запрос; silent-ветвь обходит диалог и callbacks. |
| `18065eab0` | Серверное сохранение/переход; не место для этих событий. |
| `1805db920` | `enemys_see_actor`: Lua table с ключами 1..n и целочисленными ID; метод игнорирует receiver и берёт текущую HUD structure. |
| `180ae26e0` | Копирование всех entry ID (u16->u32, по 8 байт запись ID+value) из вектора по смещениям +0x1bc0/+0x1bc8. |
| `180ae2080` | Запись/удаление тех же ID+float visibility. |

Lua `gamedata/scripts/binders/bind_actor.script`: регистрирует bool/void callback (`reinit`, строки 48–49 на момент проверки) и удаляет (`net_destroy`, 567–568); обработчики строки 54–62 и 75–123. До callback используется `enemys_see_actor()` на строке 77; затем исключения rat/roach/fly и отдельный перебор `db.creatures` с `best_enemy`, `best_danger`, `see`, `relation`. При Lua-отказе выдаётся `level_change_disallowed` и actor смещается через `vertex_in_direction` / `set_actor_position`. Оригинальные обработчики не изменены. Номера строк могли сдвинуться из-за других работ.

## Соответствующие места IX-Ray и проектные решения

- `src/xrGame/ui/UIMotionIcon.h:40–55`, `.cpp:1315–1327,1380–1408`: уже существует `m_npc_visibility`. Добавлена функция `Op22ActorVisibilityIds`, читает список под **shared** `g_ActorVisibilityLock`, копирует ID, возвращает только snapshot; Lua table создаётся после снятия блокировки. Lifetime pointer синхронизирован инициализацией/деструктором (`:296–315,928–930`). Когда UI отсутствует, отдаётся настоящая пустая таблица. Не фильтруем дополнительно по enemy/best_enemy (в оригинале все ID). Заполнение ID идёт из `visual_memory_manager.cpp:733–743`, удаление после смерти/уничтожения из `Creature.cpp:590,722`.
- `src/xrGame/script_game_object_script3.cpp`: метод зарегистрирован аналогично существующим free-function `.def` с `const CScriptGameObject*`; Lua table создаётся стандартным `luabind::newtable` по тому же шаблону, что в `op22_immunity_table`.
- `src/xrScripts/script_callback_ex.h:30–165`: текущая реализация поддерживает bool, optional self, `clear()`, возврат false на недозволенный/ошибочный callback. Не переписываем её. Luabind converter `.../_deps/luabind-src/luabind/include/luabind/detail/policy.hpp:1149–1185` принимает Lua function либо nil, причём nil превращается в пустой `functor<T>`; новая регистрация повторяет существующий `set_callback` по перегрузкам.
- `GameObject.h/.cpp`: separate bool map с тем же временем жизни, что ordinary callback; очищаем reinit, после binder `net_Destroy` и освобождаем в деструкторе. `set_callback_ex` не заменяет `set_callback`.
- `game_object_space.h`, `script_game_object_script.cpp`: добавить named enum в конец, до `eDummy`, сохранив значения предыдущих событий, включая `eInfoPortionDisable`.
- `ui/UIGameCustom.cpp:967–995`: перед открытием диалога, только SP, вызвать зарегистрированный before callback с копиями; true: прежний код, false: повторно получить Actor, отправить fail callback со свежими копиями и return. `CChangeLevelWnd::OnCancel` (1188–1193), `OnOk` (1175–1186), `level_changer.cpp` silent (150–160), server packet/autosave в `alife_update_manager.cpp` не меняются. Текущий `OnBeforeChangeLevel` (глобальный void NET_Packet callback на серверной стороне) не эквивалентен OP и не переиспользован.
- **Явное отличие в режиме vanilla**: оригинальный bool wrapper возвращает false, даже если callback не зарегистрирован. IX-Ray без OP binder должен по-прежнему разрешать обычный переход. Поэтому проверяем наличие before callback и только зарегистрированный handler может veto; ошибка зарегистрированного handler не превращается в разрешение. OP binder всегда регистрирует его при наличии enum. Не добавлены искусственные заглушки или глобальные флаги.

## Проверки до интеграции

- `git apply --check` отдельно `01-visibility.diff`, `02-callbacks.diff` и совместно: **0 / 0 / 0** (после ребейза на `eInfoPortionDisable`).
- Независимая Python-проверка: разбирает каждый unified hunk, сверяет контекст, число removed/added lines, исходный SHA256, реконструирует результат в памяти и сверяет ожидаемый SHA256/длину. **11/11 OK**, исходники не изменены данным агентом.
- Standalone LuaJIT (`.local/build/.../packages/IXRay.LuaJIT.Binaries.../bin/luajit.exe`) выполнил `verify_probe_mock.lua op22_level_transition_probe.script`: **MOCK_PROBE_PASS**, exit 0. Имитация подтверждает логику probe/синтаксис Lua и ничего не доказывает о реальном C++ dispatch.
- Артефакты только в staging; сборка, runtime и фактическое изменение игры оставлены главному агенту.

## План runtime-проверки (тестовый dev, отдельный сейв)

1. Собрать после применения обоих diff. Новый запуск/загрузка и обычный выход из игры: отсутствие Lua-диспетчеризационных ошибок, корректное освобождение bool functors, нет незарегистрированного `callback`/`set_callback_ex`.
2. Временный probe положить в `gamedata/scripts/op22_level_transition_probe.script`. Вызвать `op22_level_transition_probe.install(self, false, true, false)` после обычной регистрации в actor_binder для **тестовой** сессии. Параметры `(binder, allow, mutate, plain)`; false/true/false — запретить, изменить переданные after snapshot вектора, проверить bound self. Не оставлять тестовую строку в production; убрать её и пробу после тестирования. `restore()` восстанавливает оригинальные binder callbacks; вызывать там, где self ещё жив, до перехода/уничтожения объекта. После actual travel нельзя использовать старый `self`.
3. Войти в обычный level changer при `allow=false`: в логе ровно одна пара `OP22_LEVEL_PROBE BEFORE` и `FAIL` с одинаковыми 6 значениями; позиции, изменённые probe, не должны проникнуть в failure. Без открытия нового диалога, `M_CHANGE_LEVEL`, автосохранения или реального перемещения между уровнями (проверить по log/breakpoint). Если стоять в зоне, повтор не чаще штатного интервала 5 секунд. Probe самостоятельно actor не отталкивает, это делает штатный binder.
4. `set_allowed(true)`: вход/повтор вызывает before, показывает диалог. Клик «Нет» — только штатная отмена и cancel position, fail count не увеличился. При Yes — стандартный пакет и целевая локация/автосейв; проверить координаты назначения не были изменены probe. Использовать отдельный сейв. После reload/перехода новый binder заново регистрируется; не использовать старый probe state.
5. Сценарий plain functor (`install(self, false, false, true)`) и обе формы снятия `clear_before(true)` (nil), `clear_before(false)` (только enum): fail handler остаётся зарегистрированным, но после clear neither before nor fail should fire, штатный IX-Ray UI открывается. `restore()` восстанавливает binder. Это также тест vanilla fallback.
6. Silent changer: не должно быть before/fail даже при `allow=false`; переход напрямую штатен, без prompt.
7. Отдельно `visibility_ids(db.actor)`: без видящих NPC список пустой, при обнаружении содержит корректный ID; уход из видимости, смерть и net_destroy убирают ID. Не зависит от того, открыт UI/спрятан HUD, при условии что motion icon создан. Проверить исключённые типы существ и настоящий binder при встрече нейтрального/враждебного NPC: предупреждение `level_change_disallowed`, возврат актёра назад, после исчезновения опасности — нормальный диалог. Проверка visibility с мёртвыми/ушедшими offline NPC важна: original Lua обращается к `level_object(id):section()` без nil guard; если обнаружится настоящий stale ID, исправлять адресно, а не изменять заранее семантику `enemys_see_actor`.
8. Перезагрузка из сохранения, повторная попытка перехода, завершение сессии: без stale Lua self/ref; не вводить постоянные probe-файлы в production.

Оценка готовности: статический design соответствует бинарным доказательствам; real engine runtime пока не заявлен проверенным.
