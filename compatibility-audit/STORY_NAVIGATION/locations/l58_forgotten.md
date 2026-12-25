# l58_forgotten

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
| Алекс / forg_alex / forg_alex | 38.92, 3.38, -251.37 | 30162 | 0x4e91e6 |
| Командор / forg_komandor / forg_komandor | 46.95, 3.38, -252.84 | 30163 | 0x4e9375 |

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|
| restr_forgotten_cheated_zone | -265.62, 22.79, 118.21 | None | cfg=scripts\ros\ros_otbros_restrictor.ltx | 0x4e9510 |
| forg_zone_flame_small_0003 | 52.03, 3.71, -251.07 | None |  | 0x4e95ff |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
| chess_rest.forg_playboy_sr@493 space_restrictor | -163.42, 3.15, 93.37 | 9204/72603 | scripts/chess_rest.script:493 |
| spawn_restrictor.naim_ohrannik3_sr@544 space_restrictor | -173.04, 3.02, 76.76 | 9264/64008 | scripts/spawn_restrictor.script:544 |
| spawn_restrictor.shalyi_sr@552 space_restrictor | -162.37, 2.98, 76.86 | 9264/73196 | scripts/spawn_restrictor.script:552 |
