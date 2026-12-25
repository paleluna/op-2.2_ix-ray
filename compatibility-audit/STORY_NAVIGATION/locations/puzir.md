# puzir

Статическая карта, не инструкция телепорта. Координаты — authored center; проходимость и условия проверяются обычной игрой.

## Переходы

| Переход / packet | Центр XYZ | Цель graph / заявленное имя | Story ID | Silent |
|---|---|---|---:|---|
| to_td_level_changer_from_puzir 0x5f4432 | 209.483, 8.173, -104.096 | l04_darkvalley (l04_darkvalley) / -167.867, 1.106, -450.851 | 11506 | False |
| to_svalka_level_changer_from_puzir 0x5f5df1 | -225.459, 0.000, 223.879 | l02_garbage (l02_garbage) / 227.403, -2.234, -190.233 | 12501 | False |

## Задачи с привязкой / подсказкой

| Задача | ID | Основание | Источник |
|---|---|---|---|
| Артефакты для Креста | qeast_q_1 | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:2271 |
| Лесничий | krest_topor | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1432 |
| Невидимки | qeast_b | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:2291 |
| Охота начинается | akill_kontr_forest | explicit authored target or giver | configs/gameplay/tasks_akill.xml:27 |
| Потерявшийся | krest_boar | explicit authored target or giver | configs/gameplay/tasks_akill.xml:4566 |
| Ружьё для Креста | krest_stvol_quest_task | explicit authored target or giver | configs/gameplay/tasks_buusty.xml:40 |
| Ручной телепорт | teleporter | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:2327 |
| Сострадание | knife_krest | explicit authored target or giver | configs/gameplay/tasks_akill.xml:1721 |
| Тайник Креста | nayti_nychku_v_labe_task | explicit authored target or giver | configs/gameplay/tasks_buusty.xml:61 |

## NPC: реальные места из all.spawn

| NPC / profile | XYZ | story ID | Packet |
|---|---|---:|---|
| Крест / puzir_crest / puzir_crest | -41.07, -0.04, -142.24 | 9970 | 0x5f55ce |

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|
| les_zone_witches_galantine | 4.55, 3.29, -142.46 | None |  | 0x5faa37 |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
| spawn_restrictor.bad_day_sr1@1831 space_restrictor | -102.22, 13.25, -203.44 | 2882/106780 | scripts/spawn_restrictor.script:1831 |
| spawn_restrictor.himik_start_sr@1358 space_restrictor | -37.96, -0.23, -137.95 | 2882/157101 | scripts/spawn_restrictor.script:1358 |
| spawn_restrictor.predator_npc_sr1@1656 space_restrictor | 185.88, 14.33, 165.64 | 2885/338446 | scripts/spawn_restrictor.script:1656 |
| spawn_restrictor.spawn_himik_sr@231 space_restrictor | 169.10, -2.16, 33.85 | 2885/324504 | scripts/spawn_restrictor.script:231 |
