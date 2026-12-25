# l51_lostvalley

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
| Старый / lost_stariy_bandit_leader / lost_stariy_bandit_leader | 42.10, 4.54, -84.19 | None | 0x474150 |
| Копчёный / lost_kopcheniy_mono_leader / lost_kopcheniy_mono_leader | 243.35, 5.41, -264.04 | None | 0x4742f1 |

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|
| dolina_sucker_suit_restrictor | 244.57, -10.19, 13.38 | None | cfg=scripts\lostvalley\lost_flies.ltx | 0x45ed02 |
| dolina_ug_eerie_wind | 271.76, -9.22, -28.84 | None | cfg=scripts\lostvalley\lost_ug_eerie_wind.ltx | 0x467369 |
| dolina_weird | 227.20, -10.03, -0.07 | None | cfg=scripts\lostvalley\lost_weird.ltx | 0x467454 |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
