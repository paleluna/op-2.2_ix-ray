# l62u_collector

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

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|
| col_campfire1_restr | -83.69, -57.12, 297.09 | None |  | 0x52d81c |
| col_campfire2_restr | -172.82, -51.56, 597.55 | None |  | 0x52daab |
| col_campfire3_restr | -204.11, -52.87, 602.23 | None |  | 0x52dd3a |
| col_campfire4_restr | -259.16, -52.49, 568.73 | None |  | 0x52dfc9 |
| col_campfire5_restr | -296.87, -52.42, 490.82 | None |  | 0x52e258 |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
| spawn_restrictor.collector_spawn_vodjanoj_sr@1207 space_restrictor | -167.35, -60.27, 368.02 | 10543/3524 | scripts/spawn_restrictor.script:1207 |
