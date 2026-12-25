# pripyat

Статическая карта, не инструкция телепорта. Координаты — authored center; проходимость и условия проверяются обычной игрой.

## Переходы

| Переход / packet | Центр XYZ | Цель graph / заявленное имя | Story ID | Silent |
|---|---|---|---:|---|
| pri_to_x8 0x5f317d | -78.049, 0.304, 100.520 | labx8 (labx8) / -78.035, -7.775, 95.516 | 130021 | False |

## Задачи с привязкой / подсказкой

| Задача | ID | Основание | Источник |
|---|---|---|---|

## NPC: реальные места из all.spawn

| NPC / profile | XYZ | story ID | Packet |
|---|---|---:|---|
| Крюк / kruk_npc / kruk_npc | -80.15, 20.90, 79.79 | 30158 | 0x5ebafd |

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|
| vp_campfire1_restr | 296.53, 0.69, 237.02 | None |  | 0x5dc9bb |
| restr_tel_pri_1 | 96.04, 3.28, -247.28 | None | cfg=scripts\volazar\vol_restr\pri\restr_tel_pri_1.ltx | 0x5ec049 |
| pripyat_pioner | 67.36, 9.21, 129.45 | None | cfg=scripts\pripyat\pripyat_pioner.ltx | 0x5ec203 |
| pri_koster_mag_knigi_restr | -181.97, 0.96, -348.96 | None |  | 0x5ee6fd |
| pri_koster_prometei_restr | 65.99, 0.35, 370.89 | None |  | 0x5efeb3 |
| vp_pripyat_statue | -94.50, 6.42, -352.00 | None | cfg=scripts\pripyat\pri_statue.ltx | 0x5f327b |
| restrictor_art_buluz_vp_pripyat | 230.56, -0.51, 122.01 | None | cfg=scripts\rad\restrictor_rad_buluzniki.ltx | 0x5f3358 |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
| chess_rest.bomb_prometheus_10@525 space_restrictor | 70.18, 0.04, 368.46 | 3760/289563 | scripts/chess_rest.script:525 |
| chess_rest.bomb_prometheus_10@530 space_restrictor | 86.83, 1.19, 366.30 | 3760/309031 | scripts/chess_rest.script:530 |
| chess_rest.bomb_prometheus_10@535 space_restrictor | 56.68, 1.01, 356.19 | 3760/273501 | scripts/chess_rest.script:535 |
| chess_rest.bomb_prometheus_10@540 space_restrictor | 56.66, 1.40, 378.54 | 3760/274382 | scripts/chess_rest.script:540 |
| chess_rest.bomb_prometheus_10@545 space_restrictor | 81.51, 0.85, 376.15 | 3760/302233 | scripts/chess_rest.script:545 |
| chess_rest.bomb_prometheus_10@550 space_restrictor | 97.77, 2.63, 359.29 | 3760/321955 | scripts/chess_rest.script:550 |
| chess_rest.bomb_prometheus_10@555 space_restrictor | 97.44, 2.51, 375.50 | 3760/321186 | scripts/chess_rest.script:555 |
| chess_rest.bomb_prometheus_10@560 space_restrictor | 81.42, 0.85, 359.27 | 3760/302209 | scripts/chess_rest.script:560 |
| chess_rest.bomb_prometheus_10@565 space_restrictor | 95.83, 1.77, 365.21 | 3760/319554 | scripts/chess_rest.script:565 |
| chess_rest.bomb_prometheus_10@570 space_restrictor | 73.03, 0.28, 359.12 | 3760/292850 | scripts/chess_rest.script:570 |
| chess_rest.center_prometheus@369 space_restrictor | 78.48, 0.62, 368.46 | 3760/299099 | scripts/chess_rest.script:369 |
| chess_rest.rescue_doctor@276 space_restrictor | 193.42, 0.09, 12.35 | 3768/426956 | scripts/chess_rest.script:276 |
| chess_rest.rescue_elza@282 space_restrictor | 205.49, 5.45, -25.87 | 3768/433226 | scripts/chess_rest.script:282 |
| spawn_restrictor.akill_vision_sr1@1927 space_restrictor | 177.30, -0.13, 131.30 | 3770/407332 | scripts/spawn_restrictor.script:1927 |
| spawn_restrictor.mercenary_sniper_sr1@1483 space_restrictor | 140.73, -0.10, -187.51 | 3765/369707 | scripts/spawn_restrictor.script:1483 |
| spawn_restrictor.spawn_monstr_upi_sr@1336 space_restrictor | 311.92, 1.02, 155.45 | 3767/403978 | scripts/spawn_restrictor.script:1336 |
| spawn_restrictor.spawn_monstry_zaton1_sr@1347 space_restrictor | 172.45, -0.42, 421.48 | 3769/402199 | scripts/spawn_restrictor.script:1347 |
| spawn_restrictor.sviblov_scaner5_sr1@1960 space_restrictor | -205.28, -2.76, -48.89 | 3749/20773 | scripts/spawn_restrictor.script:1960 |
| spawn_restrictor.taynik_dimak_sr1@1966 space_restrictor | -180.05, -11.18, -190.75 | 3752/34885 | scripts/spawn_restrictor.script:1966 |
