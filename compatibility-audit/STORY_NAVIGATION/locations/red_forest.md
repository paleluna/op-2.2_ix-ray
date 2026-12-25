# red_forest

Статическая карта, не инструкция телепорта. Координаты — authored center; проходимость и условия проверяются обычной игрой.

## Переходы

| Переход / packet | Центр XYZ | Цель graph / заявленное имя | Story ID | Silent |
|---|---|---|---:|---|
| red_forest_to_warlab 0x5feac9 | 197.542, 5.954, 119.439 | warlab (warlab) / -37.473, -11.983, -66.335 | 97108 | False |
| red_level_changer_to_limansk 0x60f071 | -180.211, 2.238, -285.368 | limansk (limansk) / 7.515, -0.011, -383.431 | 11525 | False |
| red_level_changer_to_puzir 0x60f1b4 | 265.098, 0.034, -313.148 | l07_military (l07_military) / -232.200, 0.400, 430.340 | 11527 | False |
| red_level_changer_to_atp 0x60f35e | -12.428, 4.908, -436.375 | atp_for_test22 (atp_for_test22) / -219.354, 4.328, 302.209 | 11524 | False |
| red_level_changer_to_radar 0x60f4a5 | -45.191, 3.570, 103.249 | l10_radar (l10_radar) / -21.890, -0.957, -82.262 | 11526 | False |

## Задачи с привязкой / подсказкой

| Задача | ID | Основание | Источник |
|---|---|---|---|
| Грибная солянка | cunning_forester_on | explicit authored target or giver | configs/gameplay/tasks_oksana579.xml:294 |
| Захват моста | shadowman_forest | explicit authored target or giver | configs/gameplay/tasks_new.xml:1181 |
| Зона поражения | ohota_vypolzen | explicit authored target or giver | configs/gameplay/tasks_akill.xml:4302 |
| Набор для Апокалипсиса | set_apocalypse_on | explicit authored target or giver | configs/gameplay/tasks_oksana579.xml:161 |
| Нападение мутантов | shadowman_zver | explicit authored target or giver | configs/gameplay/tasks_new.xml:1159 |
| Снайперская дуэль | lesnik_say | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1887 |
| Тайник опытного сталкера | bitvakl | explicit authored target or giver | configs/gameplay/tasks_new.xml:1258 |

## NPC: реальные места из all.spawn

| NPC / profile | XYZ | story ID | Packet |
|---|---|---:|---|
| Лесник / forest_lesnik / forest_lesnik | 26.91, 4.01, 24.19 | 19814 | 0x5fdd7e |
| forest_lastday_snip1 / forest_lastday_snip1 / forest_lastday_snip1 | -78.96, 1.65, -30.34 | 19026 | 0x5fdf48 |
| forest_lastday_dead / forest_lastday_dead / forest_lastday_dead | 220.60, -11.25, -101.46 | None | 0x5fe936 |
| Денис / forest_wound / forest_wound | -178.60, 2.27, -10.82 | 19822 | 0x5feefa |
| forest_ohotnik1 / forest_ohotnik1 / forest_ohotnik | 181.55, -0.30, -232.65 | None | 0x60024e |
| forest_ohotnik2 / forest_ohotnik2 / forest_ohotnik | 181.55, -0.30, -232.65 | None | 0x600397 |
| forest_ohotnik3 / forest_ohotnik3 / forest_ohotnik | 181.55, -0.30, -232.65 | None | 0x6004e0 |
| forest_ohotnik4 / forest_ohotnik4 / forest_ohotnik2 | 181.55, -0.30, -232.65 | None | 0x600629 |
| forest_ohotnik5 / forest_ohotnik5 / forest_ohotnik2 | 181.55, -0.30, -232.65 | None | 0x600773 |
| forest_ohotnik6 / forest_ohotnik6 / forest_ohotnik2 | 181.55, -0.30, -232.65 | None | 0x6008bd |
| for_killer9 / for_killer9 / sim_killer_master | -112.53, -0.01, -263.59 | None | 0x6011c5 |
| for_killer8 / for_killer8 / sim_killer_master | -112.53, -0.01, -263.59 | None | 0x60133f |
| for_killer7 / for_killer7 / sim_killer_master | -112.53, -0.01, -263.59 | None | 0x6014b9 |
| for_killer6 / for_killer6 / sim_killer_general | -112.47, 0.28, -270.46 | None | 0x601633 |
| for_killer5 / for_killer5 / sim_killer_general | -112.47, 0.28, -270.46 | None | 0x6017ae |
| for_killer4 / for_killer4 / sim_killer_general | -112.47, 0.28, -270.46 | None | 0x601929 |
| for_killer3 / for_killer3 / sim_killer_veteran | -112.47, 0.28, -270.46 | None | 0x601aa4 |
| for_killer2 / for_killer2 / sim_killer_veteran | -112.47, 0.28, -270.46 | None | 0x601c1f |
| for_killer1 / for_killer1 / sim_killer_veteran | -112.47, 0.28, -270.46 | None | 0x601d9a |
| for_freedom3 / for_freedom3 / mil_Svoboda_specnaz | -32.98, 1.25, -334.77 | None | 0x601f15 |
| for_freedom2 / for_freedom2 / mil_Svoboda_specnaz | -32.98, 1.25, -334.77 | None | 0x60205e |
| for_freedom1 / for_freedom1 / mil_Svoboda_regular | -32.98, 1.25, -334.77 | None | 0x6021a7 |
| for_nebo3 / for_nebo3 / agr_nebo_zoneguard | -2.39, -0.54, -321.35 | None | 0x6022f0 |
| for_nebo2 / for_nebo2 / agr_nebo_sniper | -2.39, -0.54, -321.35 | None | 0x602435 |
| for_nebo1 / for_nebo1 / esc_nebo1 | -2.39, -0.54, -321.35 | None | 0x602577 |
| Шедоумен / shadowman / shadowman | -7.01, -0.70, -343.12 | 14090 | 0x602a10 |
| stalk_forest1 / stalk_forest1 / sim_stalker_veteran | 25.28, 0.29, 5.58 | None | 0x60335c |
| stalk_forest2 / stalk_forest2 / sim_stalker_veteran | 25.28, 0.29, 5.58 | None | 0x6034b1 |
| stalk_forest3 / stalk_forest3 / sim_stalker_veteran | 25.28, 0.29, 5.58 | None | 0x603606 |
| stalk_forest4 / stalk_forest4 / sim_stalker_veteran | 25.28, 0.29, 5.58 | None | 0x60375b |
| stalk_forest5 / stalk_forest5 / sim_stalker_veteran | 25.28, 0.29, 5.58 | None | 0x6038b0 |

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|
| forest_last_snip_proval_restrictor | -56.88, 0.37, -30.54 | 19039 | cfg=scripts\red_forest\red_forest_last_snip_proval_restrictor.ltx | 0x5fe11f |
| del_forest_last_snip_restrictor | -62.68, 0.54, -32.89 | None | cfg=scripts\red_forest\del_forest_last_snip_restrictor.ltx | 0x5fe22c |
| ozhivil2_radista2_restrictor | -163.51, 0.98, -312.56 | 19027 | cfg=scripts\red_forest\ozhivil2_radista2_restrictor.ltx | 0x5fe32f |
| red_space_restrictor_0003 | -152.64, -1.41, -56.46 | None | active=sr_light | 0x60be23 |
| red_smart_terrain_3_2_undeground_restr_2 | -126.02, -6.57, -42.81 | None | active=sr_light | 0x61144e |
| restrictor_art_buluz_red | -17.28, 1.52, -90.69 | None | cfg=scripts\rad\restrictor_rad_buluzniki.ltx | 0x612d51 |
| flame_small_forest5_restrictor | 7.51, 0.12, -44.45 | None |  | 0x612e3f |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
| restr_spawn.contr_forest_sr@232 space_restrictor | -127.45, 2.21, -52.71 | 3240/8131 | scripts/restr_spawn.script:232 |
| restr_spawn.forest_actor_sr@208 space_restrictor | 25.28, -0.01, 14.67 | 3263/81203 | scripts/restr_spawn.script:208 |
| restr_spawn.forest_chimera_xray_sr@257 space_restrictor | 223.59, -8.20, -103.10 | 3315/141524 | scripts/restr_spawn.script:257 |
| restr_spawn.forest_most1_sr@220 space_restrictor | -117.77, 0.47, -256.59 | 3241/9328 | scripts/restr_spawn.script:220 |
| restr_spawn.forest_most2_sr@226 space_restrictor | -162.09, 0.06, -281.60 | 3238/5013 | scripts/restr_spawn.script:226 |
| restr_spawn.forest_pozisiy_na_dome_sr@272 space_restrictor | 30.37, 19.73, 22.25 | 3263/81208 | scripts/restr_spawn.script:272 |
| restr_spawn.forest_psu_perex_sr@251 space_restrictor | 204.45, 0.86, 102.98 | 3319/132373 | scripts/restr_spawn.script:251 |
| restr_spawn.forest_ruk_sr@214 space_restrictor | 24.81, 4.00, 25.85 | 3263/81216 | scripts/restr_spawn.script:214 |
| restr_spawn.forest_sniper_sr@202 space_restrictor | 23.94, 19.73, 20.34 | 3263/80553 | scripts/restr_spawn.script:202 |
| restr_spawn.forest_superzhekan_sr@266 space_restrictor | 230.90, -7.24, -88.57 | 3316/144792 | scripts/restr_spawn.script:266 |
| restr_spawn.forest_zapiska_trup_sr@278 space_restrictor | 175.33, 0.99, -157.70 | 3308/117738 | scripts/restr_spawn.script:278 |
| restr_spawn.on_tunel_sr@239 space_restrictor | -81.84, 2.37, -55.07 | 3250/14965 | scripts/restr_spawn.script:239 |
| restr_spawn.on_vxod_sr@245 space_restrictor | -2.07, -0.97, -58.15 | 3290/66548 | scripts/restr_spawn.script:245 |
| restr_spawn.red_polter_spawn_sr@193 space_restrictor | -125.89, -6.25, -44.11 | 3224/525 | scripts/restr_spawn.script:193 |
| spawn_restrictor.bitvakl_sr1@162 space_restrictor | 176.81, -0.19, -190.37 | 3309/118056 | scripts/spawn_restrictor.script:162 |
| spawn_restrictor.klyak_forest_doc_sr@1997 space_restrictor | -11.96, 0.83, -429.39 | 3280/57551 | scripts/spawn_restrictor.script:1997 |
| spawn_restrictor.ohota_vypolzen_sr@1694 space_restrictor | -75.39, 2.14, -55.00 | 3250/16500 | scripts/spawn_restrictor.script:1694 |
