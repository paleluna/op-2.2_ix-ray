# l56_rostok_factory

Статическая карта, не инструкция телепорта. Координаты — authored center; проходимость и условия проверяются обычной игрой.

## Переходы

| Переход / packet | Центр XYZ | Цель graph / заявленное имя | Story ID | Silent |
|---|---|---|---:|---|

## Задачи с привязкой / подсказкой

| Задача | ID | Основание | Источник |
|---|---|---|---|
| Датчики обнаружения | detection_sensor | explicit authored target or giver | configs/gameplay/tasks_akill.xml:5063 |

## NPC: реальные места из all.spawn

| NPC / profile | XYZ | story ID | Packet |
|---|---|---:|---|
| Доцент Загорский / rosf_docent_zagorsky / rosf_docent_zagorsky | 231.78, 1.22, 180.01 | 30161 | 0x4b81d2 |
| Кром / rosf_krom / rosf_krom | -196.21, -0.27, -114.14 | None | 0x4b852f |

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|
| camp_zone_flame_small_0032 | 243.18, 0.46, 194.28 | None |  | 0x49c0dc |
| rosf_zone_flame_small_0033 | 239.31, 0.63, 180.74 | None |  | 0x49c289 |
| rosf_campfire9_restr | -44.07, 12.66, -34.41 | None |  | 0x4b0342 |
| rosf_campfire13_restr | -32.75, 1.54, -53.04 | None |  | 0x4b089d |
| rosf_campfire17_restr | -5.39, 5.81, -96.57 | None |  | 0x4b0df9 |
| rosf_campfire18_restr | -7.20, 2.26, -102.31 | None |  | 0x4b108e |
| rosf_campfire28_restr | -117.61, 1.09, -4.71 | None |  | 0x4b1b78 |
| rosf_campfire29_restr | -118.70, 1.09, -25.05 | None |  | 0x4b1e0d |
| rosf_campfire32_restr | -121.88, 7.70, -33.21 | None |  | 0x4b227c |
| rosf_campfire35_restr | 132.53, 5.04, -114.71 | None |  | 0x4b26eb |
| rosf_campfire53_restr | -24.51, 0.30, 109.50 | None |  | 0x4b3dc5 |
| rosf_campfire55_restr | 0.73, 0.36, 116.44 | None |  | 0x4b4147 |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
