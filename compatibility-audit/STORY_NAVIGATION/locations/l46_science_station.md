# l46_science_station

Статическая карта, не инструкция телепорта. Координаты — authored center; проходимость и условия проверяются обычной игрой.

## Переходы

| Переход / packet | Центр XYZ | Цель graph / заявленное имя | Story ID | Silent |
|---|---|---|---:|---|

## Задачи с привязкой / подсказкой

| Задача | ID | Основание | Источник |
|---|---|---|---|

## NPC: реальные места из all.spawn

| NPC / profile | XYZ | story ID | Packet |
|---|---|---:|---|
| Профессор Токарев / sci_prof_tokarev / sci_prof_tokarev | -192.18, 8.97, 185.36 | None | 0x41cd33 |

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|
| sci_bunker_dvor_koster_restr | -193.44, 8.99, 206.77 | None |  | 0x41380e |
| sci_bunker_dvor_2_koster_restr | -162.27, 9.26, 194.52 | None |  | 0x413ab9 |
| sci_campfire1_restr | -185.54, 18.96, 87.70 | None |  | 0x41a1c7 |
| sci_campfire2_restr | -186.29, 4.51, -198.49 | None |  | 0x41a456 |
| sci_campfire3_restr | 72.88, 7.69, -157.35 | None |  | 0x41a7c3 |
| sci_campfire4_restr | 240.26, 9.54, -160.79 | None |  | 0x41ab2f |
| sci_campfire5_restr | 202.45, 7.58, -34.19 | None |  | 0x41aea4 |
| sci_campfire6_restr | 190.56, 9.63, 201.97 | None |  | 0x41b219 |
| sci_campfire7_restr | 99.25, 9.80, 120.76 | None |  | 0x41b587 |
| sci_campfire8_restr | -63.99, -12.29, 104.30 | None |  | 0x41b8f5 |
| sci_campfire9_restr | 149.61, -11.76, -38.19 | None |  | 0x41bc62 |
| sci_campfire10_restr | 189.28, -11.83, -42.33 | None |  | 0x41bfd1 |
| sci_campfire11_restr | 72.63, 10.34, -57.30 | None |  | 0x41c342 |
| sci_campfire12_restr | 59.37, 1.34, -39.77 | None |  | 0x41c6b3 |
| sci_campfire13_restr | -16.65, 10.51, -31.42 | None |  | 0x41c945 |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
| chess_rest.kuzay_playboy_sr@470 space_restrictor | 44.63, -1.01, -204.35 | 5412/316873 | scripts/chess_rest.script:470 |
| chess_rest.pilot_zal_spawn_sr@482 space_restrictor | 60.81, 6.51, -37.66 | 5411/334222 | scripts/chess_rest.script:482 |
