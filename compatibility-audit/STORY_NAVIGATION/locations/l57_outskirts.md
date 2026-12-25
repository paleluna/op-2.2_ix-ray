# l57_outskirts

Статическая карта, не инструкция телепорта. Координаты — authored center; проходимость и условия проверяются обычной игрой.

## Переходы

| Переход / packet | Центр XYZ | Цель graph / заявленное имя | Story ID | Silent |
|---|---|---|---:|---|

## Задачи с привязкой / подсказкой

| Задача | ID | Основание | Источник |
|---|---|---|---|
| Безвыходная ситуация | help_team_savickiy | explicit authored target or giver | configs/gameplay/tasks_buusty.xml:586 |
| Безумный доктор | crazy_surgery | explicit authored target or giver | configs/gameplay/tasks_buusty.xml:400 |
| Брешь в защите | hiko_targeting | explicit authored target or giver | configs/gameplay/tasks_buusty.xml:542 |
| Миссия выполнима | mission_possible | explicit authored target or giver | configs/gameplay/tasks_buusty.xml:563 |
| Снаряжение для штурма | hiko_support | explicit authored target or giver | configs/gameplay/tasks_buusty.xml:521 |

## NPC: реальные места из all.spawn

| NPC / profile | XYZ | story ID | Packet |
|---|---|---:|---|
| Бородач / out_borodach / out_borodach | -132.92, -79.28, 240.65 | None | 0x4d6de5 |
| Тополь / out_topol / out_topol | -117.72, -86.41, 50.87 | None | 0x4d6f79 |
| Рваный / out_rvaniy / out_rvaniy | -62.26, -80.50, 108.82 | None | 0x4d7104 |
| Билл / out_bill / out_bill | -64.30, -95.24, -228.79 | None | 0x4d7292 |
| out_sergant / out_sergant / out_sergant | -61.79, -95.22, -222.30 | None | 0x4d73f5 |
| Местный / out_mestniy / out_mestniy | 6.54, -92.82, -186.83 | None | 0x4d7586 |
| Капитан Савицкий / out_kapitan_savickiy / out_kapitan_savickiy | 123.79, -90.65, -121.56 | 30168 | 0x4d76f6 |
| Хико / hiko_outskirts / hiko_interpol | 174.83, -85.25, 405.98 | 30167 | 0x4d7cac |

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|
| out_campfire18_restr | -89.66, -51.90, 201.73 | None |  | 0x4d43a4 |
| out_campfire19_restr | -106.42, -81.75, 209.26 | None |  | 0x4d4715 |
| out_campfire20_restr | -194.57, -80.15, 222.35 | None |  | 0x4d4a8e |
| out_campfire23_restr | -168.51, -87.50, -110.10 | None |  | 0x4d5e64 |
| out_protection_timer_restrictor | -109.40, -73.77, 203.27 | 30169 | cfg=scripts\out\out_protection_timer_restrictor.ltx | 0x4d78a3 |
| out_campfire5_restr | 174.96, -84.92, 392.49 | None |  | 0x4d7b06 |
| out_campfire6_restr | 201.52, -83.39, 408.96 | None |  | 0x4d7bd9 |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
| spawn_restrictor.hiko_ukladyvaem_sr@791 space_restrictor | -241.09, -74.39, 105.23 | 8932/135647 | scripts/spawn_restrictor.script:791 |
| spawn_restrictor.naimy_seif_sr@847 space_restrictor | -63.73, -95.22, -221.86 | 9023/345816 | scripts/spawn_restrictor.script:847 |
| spawn_restrictor.shakal_hiko_sr@768 space_restrictor | -100.89, -80.46, 94.52 | 8740/298886 | scripts/spawn_restrictor.script:768 |
| spawn_restrictor.shakal_spawn_sr@780 space_restrictor | -141.89, -80.01, 227.97 | 8837/244493 | scripts/spawn_restrictor.script:780 |
| spawn_restrictor.zashita_otprygunov1_sr@803 space_restrictor | -188.54, -80.30, 163.47 | 8840/187412 | scripts/spawn_restrictor.script:803 |
| spawn_restrictor.zashita_otprygunov2_sr@812 space_restrictor | -175.88, -80.30, 191.88 | 8840/201133 | scripts/spawn_restrictor.script:812 |
| spawn_restrictor.zashita_otprygunov3_sr@821 space_restrictor | -175.84, -79.93, 229.60 | 8955/201176 | scripts/spawn_restrictor.script:821 |
| spawn_restrictor.zashita_otprygunov4_sr@830 space_restrictor | -156.37, -79.85, 262.42 | 8838/226435 | scripts/spawn_restrictor.script:830 |
