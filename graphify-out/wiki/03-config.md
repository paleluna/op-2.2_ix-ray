# Конфиги, DLTX, спавн и цепочки в графе
[Назад](index.md) • [DLTX](dltx-overrides.md) • [API](02-api.md)

## Два слоя, а не один набор замен
OP-2.2: 5702 текстовых конфигурационных файла активной dev-gamedata. IX-Ray base: 1059 штатных текстовых файлов из ixray/publish/gamedata. Модовые данные не заменять штатными. Два слоя связаны по путям и секциям, но каждый сохраняет собственную идентичность.
- 48 554 LTX секции, 120 720 XML entities, 343 028 записи ключ/значение. 2792 читающих места кода, из них 496 с литеральной секцией, 1379 имён ключей; 11 944 обращения Lua из конфигов.
- 6576 совпадающих секций по пути и имени, 17 725 различий ключей: OP only 9609, разное значение 4312, IX only 3804. Не считать отличия дефектами.
- SQLite: OP22_CONFIG_INDEX.sqlite, таблицы files, sections, entries, xml_entities, xml_refs, code_reads, unresolved_refs; OP22_CONFIG_DIFF.csv содержит строки двух исходников.
- Индекс лексический: 12 неразрешённых include/parents и 2 JSON ошибки разбора; не моделирует эффективный результат препроцессинга, runtime Lua и все варианты классов. Особенно читать специализированный DLTX-отчёт для ![section] и !![section], простая таблица entries может неверно отнести строки override.

## Проверенный пример actor
| Поле | Активная OP: configs/creatures/actor.ltx [actor] | Базовая IX |
|---|---|---|
| class | O_ACTOR, L7 | S_ACTOR, L11 |
| script_binding | bind_actor.init, L10 | bind_stalker.actor_init, L14 |
| max_item_mass | 80, L16 | 50, L20 |
| jump_speed | 7.6, L17 | 6, L21 |

Цепочка op22 LTX [actor] → Config class: O_ACTOR → CLSID_OBJECT_ACTOR (xrServerEntities/clsid_game.h L3) → factory registration (object_factory_register.cpp L234–239) → CActor/CSE_ALifeCreatureActor (условные ветви сборки). Связь [actor] → O_ACTOR проверена Graphify. Actor.cpp:566 читает jump_speed через динамическое имя секции: совпадение ключа, не гарантированное разрешение с конкретным объектом.
XML dialogs_escape.xml: dialog sak_hello_dialog, precondition sak_dialog.sak_have_start — пример сценария перехода из XML в Lua.
## DLTX: ближайший практический фронт
Последний лог указывает mod_system_ixray.ltx: отсутствующие OP base sections. В снимке активного mod_system_ixray.ltx:
- L138 ![outfit_base]
- L173/L181 ![mutant_flesh_eye]
- L193 ![mutant_krovosos_jaw]
- L569 ![af_base].
В графе штатной IX-Ray базовые outfit_base (misc/outfit.ltx:1), af_base (misc/artefacts.ltx:61), mutant_krovosos_jaw (misc/monster_items.ltx:93) обнаружены; в активном простом индексе их базовых объявлений нет. Это подтверждает смысл сообщений загрузчика, но причина окончательного C++ exception ещё не доказана. Определить применимость каждой overlay-секции, сохранить баланс и необходимые свойства; не импортировать все IX-Ray конфиги и не удалять override вслепую. 
См. точную документацию IX-Ray `docs/docs/main/en/configs/dltx.md` из pinned исходников и [перечень overrides](dltx-overrides.md).