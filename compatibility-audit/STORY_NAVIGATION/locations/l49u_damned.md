# l49u_damned

Статическая карта, не инструкция телепорта. Координаты — authored center; проходимость и условия проверяются обычной игрой.

## Переходы

| Переход / packet | Центр XYZ | Цель graph / заявленное имя | Story ID | Silent |
|---|---|---|---:|---|

## Задачи с привязкой / подсказкой

| Задача | ID | Основание | Источник |
|---|---|---|---|
| Код от двери в Подземке Припяти | damned_codedoor | identifier hint only | configs/gameplay/tasks_buusty.xml:1005 |

## NPC: реальные места из all.spawn

| NPC / profile | XYZ | story ID | Packet |
|---|---|---:|---|

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|
| dam_flies1_restrictor | -78.71, 40.10, 715.06 | None | cfg=scripts\damned\dam_flies1_restrictor.ltx | 0x441ce0 |
| dam_voices1_restrictor | -91.71, 39.77, 698.39 | None | cfg=scripts\damned\dam_voices1_restrictor.ltx | 0x441deb |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
| spawn_restrictor.kapitan_kazancev_spawn_sr@1434 space_restrictor | -100.44, 38.05, 459.83 | 5818/3228 | scripts/spawn_restrictor.script:1434 |
| spawn_restrictor.nebegi_vperedi_paravoza_sr@1423 space_restrictor | 24.45, -0.00, -62.37 | 5786/48867 | scripts/spawn_restrictor.script:1423 |
