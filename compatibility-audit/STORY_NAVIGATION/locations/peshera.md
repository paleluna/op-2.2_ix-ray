# peshera

Статическая карта, не инструкция телепорта. Координаты — authored center; проходимость и условия проверяются обычной игрой.

## Переходы

| Переход / packet | Центр XYZ | Цель graph / заявленное имя | Story ID | Silent |
|---|---|---|---:|---|
| peshera_to_av_peshera 0x5d0906 | -67.990, 2.795, -63.745 | av_peshera (av_peshera) / -373.590, 84.838, 208.959 | 97021 | False |
| peshera_to_svalka 0x5d8396 | -143.521, -10.485, 12.783 | l02_garbage (L02_Garbage) / -267.640, 0.350, 24.150 | 11504 | False |
| peshera_to_agroprom 0x5d8470 | -155.923, -1.397, -34.424 | l03_agroprom (L03_Agroprom) / 252.249, -0.202, 69.658 | 11505 | False |

## Задачи с привязкой / подсказкой

| Задача | ID | Основание | Источник |
|---|---|---|---|
| "Скальп контролёра" | pda_sh_strelok | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:339 |
| Загадка Зоны | find_chip | explicit authored target or giver | configs/gameplay/tasks_akill.xml:2171 |
| Книга Шахтёра | shaxter_kniga | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:297 |
| Кодовый замок | tretiy_kod | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:721 |
| Лучик света во тьме | shaxter_fonar | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:254 |
| Медальон Доктора | arhara_doctor | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:178 |
| Мыло для Фимы | fima_mulo | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:678 |
| Оружие Монолита | taynik_cube | explicit authored target or giver | configs/gameplay/tasks_akill.xml:2282 |
| Пленник | shax_plennik | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:657 |
| Скрытая пещера | peshera_nz | identifier hint only | configs/gameplay/tasks_arhara.xml:1614 |
| Тень на плетень | shadow_kill | explicit authored target or giver | configs/gameplay/tasks_oksana579.xml:338 |
| Убийство Тени Монолита | emb_kill_tm | explicit authored target or giver | configs/gameplay/tasks_snp.xml:1143 |
| Чёрная метка | notebook_oldman_on | explicit authored target or giver | configs/gameplay/tasks_oksana579.xml:183 |

## NPC: реальные места из all.spawn

| NPC / profile | XYZ | story ID | Packet |
|---|---|---:|---|
| Шахтёр / peshera_shaxter / peshera_shaxter | -188.42, -1.90, -76.59 | 9999 | 0x5d11bf |
| Вадя Стаханов / peshera_stahanov / peshera_stahanov | -180.51, -2.54, -74.21 | 19802 | 0x5d1355 |
| Хабарыч / peshera_xabaruch / peshera_xabaruch | -173.66, -2.64, -73.11 | 19801 | 0x5d14f8 |
| peshera_stalker_dead / peshera_stalker_dead / gar_stalker_general | -95.36, 9.98, -121.07 | None | 0x5d9fb4 |
| Фима Уголь / peshera_plennyi / peshera_plennyi | -170.24, -2.70, -61.52 | 19803 | 0x5db7d9 |

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
| spawn_restrictor.koshmar_peshera_sr@318 space_restrictor | -136.46, 2.67, 27.67 | 2866/7033 | scripts/spawn_restrictor.script:318 |
