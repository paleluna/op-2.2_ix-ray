# jupiter_underground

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
| restr_tel_put_1 | -58.78, 8.43, 420.50 | None | cfg=scripts\volazar\vol_restr\put\restr_tel_put_1.ltx | 0xc236f |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
| spawn_restrictor.akill_venom_sr@2031 space_restrictor | 26.73, 15.41, 0.02 | 3808/28695 | scripts/spawn_restrictor.script:2031 |
