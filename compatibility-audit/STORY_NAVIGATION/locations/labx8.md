# labx8

Статическая карта, не инструкция телепорта. Координаты — authored center; проходимость и условия проверяются обычной игрой.

## Переходы

| Переход / packet | Центр XYZ | Цель graph / заявленное имя | Story ID | Silent |
|---|---|---|---:|---|
| x8_to_pri 0x57a82d | -77.960, -7.904, 100.880 | pripyat (pripyat) / -79.495, 0.405, 96.256 | 130034 | False |

## Задачи с привязкой / подсказкой

| Задача | ID | Основание | Источник |
|---|---|---|---|

## NPC: реальные места из all.spawn

| NPC / profile | XYZ | story ID | Packet |
|---|---|---:|---|

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|
| restr_tel_x8_1 | -64.08, -13.34, 77.20 | None | cfg=scripts\volazar\vol_restr\x8\restr_tel_x8_1.ltx | 0x57a1d6 |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
| chess_rest.restriktor_hit@222 space_restrictor | -80.93, -15.94, 69.52 | 3838/3023 | scripts/chess_rest.script:222 |
| chess_rest.restriktor_hit@225 space_restrictor | -69.76, -16.00, 76.24 | 3848/5160 | scripts/chess_rest.script:225 |
| chess_rest.restriktor_hit@228 space_restrictor | -62.44, -15.94, 70.79 | 3850/5937 | scripts/chess_rest.script:228 |
| chess_rest.restriktor_hit@231 space_restrictor | -62.30, -15.94, 66.88 | 3850/5936 | scripts/chess_rest.script:231 |
| chess_rest.restriktor_hit@234 space_restrictor | -87.88, -24.26, 74.63 | 3835/1906 | scripts/chess_rest.script:234 |
| chess_rest.restriktor_hit@237 space_restrictor | -73.91, -24.26, 80.05 | 3840/4453 | scripts/chess_rest.script:237 |
| chess_rest.restriktor_hit@240 space_restrictor | -59.02, -20.10, 80.23 | 3840/6213 | scripts/chess_rest.script:240 |
| chess_rest.restriktor_hit@243 space_restrictor | -83.37, -15.94, 71.70 | 3838/2710 | scripts/chess_rest.script:243 |
| chess_rest.restriktor_hit@246 space_restrictor | -64.15, -20.07, 75.37 | 3840/5744 | scripts/chess_rest.script:246 |
| chess_rest.restriktor_hit@249 space_restrictor | -73.91, -20.10, 79.94 | 3838/4450 | scripts/chess_rest.script:249 |
| chess_rest.restriktor_hit@252 space_restrictor | -95.11, -19.94, 70.01 | 3838/1168 | scripts/chess_rest.script:252 |
| chess_rest.restriktor_hit@255 space_restrictor | -88.08, -15.94, 80.05 | 3831/1927 | scripts/chess_rest.script:255 |
| chess_rest.restriktor_hit@258 space_restrictor | -86.64, -28.35, 76.12 | 3840/2191 | scripts/chess_rest.script:258 |
| spawn_restrictor.kogot_provod_sr1@1489 space_restrictor | -59.03, -20.30, 80.78 | 3840/6213 | scripts/spawn_restrictor.script:1489 |
| spawn_restrictor.volna_darkness_sr1@1524 space_restrictor | -77.98, -16.04, 76.38 | 3838/3686 | scripts/spawn_restrictor.script:1524 |
