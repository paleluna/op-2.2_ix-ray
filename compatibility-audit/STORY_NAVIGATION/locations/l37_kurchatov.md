# l37_kurchatov

Статическая карта, не инструкция телепорта. Координаты — authored center; проходимость и условия проверяются обычной игрой.

## Переходы

| Переход / packet | Центр XYZ | Цель graph / заявленное имя | Story ID | Silent |
|---|---|---|---:|---|

## Задачи с привязкой / подсказкой

| Задача | ID | Основание | Источник |
|---|---|---|---|
| «Курчатовский котёл» | help_kur_zashita | identifier hint only | configs/gameplay/tasks_buusty.xml:629 |

## NPC: реальные места из all.spawn

| NPC / profile | XYZ | story ID | Packet |
|---|---|---:|---|

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|
| kur_koster_detpl_restr | 200.22, -11.20, 132.42 | None |  | 0x31cce5 |
| level_city_space_restrictor_final_big_podzem | 132.10, -24.81, 182.02 | None |  | 0x31e142 |
| level_city_space_restrictor_nachalo_podzem | 178.02, -25.98, -201.06 | None |  | 0x31e22e |
| kur_flame_park_restr | -202.15, -11.19, -147.09 | None |  | 0x325f62 |
| kur_koster_school_restr | 130.33, -10.40, 183.07 | None |  | 0x326576 |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
