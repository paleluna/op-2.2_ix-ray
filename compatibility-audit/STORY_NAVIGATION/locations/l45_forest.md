# l45_forest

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
| Велес / for_sin_veles / for_sin_veles | -221.96, 8.06, -100.64 | None | 0x4123ce |
| Пончик / for_sin_trader / for_sin_trader | -209.05, 8.89, -137.16 | None | 0x412675 |
| for_leytenant_aksenov / for_leytenant_aksenov / for_leytenant_aksenov | -219.37, 3.75, -793.09 | None | 0x412b5d |
| Капитан Немцов / rosf_kapitan_nemcov / rosf_kapitan_nemcov | -210.14, 4.08, -798.00 | None | 0x4b837b |

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|
| forest_flies1 | 170.89, -15.62, 730.24 | None | cfg=scripts\forest\forest_flies.ltx | 0x408556 |
| mr_sr_piano_snd_start | 172.14, -14.76, 734.76 | None | cfg=scripts\forest\forest_piano_playing.ltx | 0x4087fb |
| for_campfire1_restr | -365.35, 2.25, -118.14 | None |  | 0x410a05 |
| for_campfire2_restr | -179.77, -0.13, -98.50 | None |  | 0x410e59 |
| for_campfire3_restr | -212.09, 4.06, -799.59 | None |  | 0x4129ab |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
