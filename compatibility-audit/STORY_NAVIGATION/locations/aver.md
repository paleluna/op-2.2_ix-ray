# aver

Статическая карта, не инструкция телепорта. Координаты — authored center; проходимость и условия проверяются обычной игрой.

## Переходы

| Переход / packet | Центр XYZ | Цель graph / заявленное имя | Story ID | Silent |
|---|---|---|---:|---|
| aver_level_changer_to_svalka 0x2cf8b | -329.354, 40.344, -380.653 | l02_garbage (L02_Garbage) / 152.736, -2.459, 251.548 | 11507 | False |
| aver_level_changer_to_darkvalley 0x2fee1 | 451.728, -5.457, -319.099 | l04_darkvalley (l04_darkvalley) / -139.590, 7.750, -115.113 | 11508 | False |
| aver_level_changer_to_military 0x2ffcd | 307.923, -22.727, 421.452 | l07_military (L07_Military) / -285.563, -17.356, -28.702 | 11509 | False |
| aver_level_changer_to_av_peshera 0x30662 | -424.850, -3.520, 66.010 | av_peshera (av_peshera) / -373.590, 84.838, 208.959 | 11510 | False |

## Задачи с привязкой / подсказкой

| Задача | ID | Основание | Источник |
|---|---|---|---|
| Аккумуляторы | jora_accumul_seif | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:815 |
| Детали для перфузора | akkum_and_mikposx | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:950 |
| Колбы для Гинеколога | ginek_vlip | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1021 |
| Кукла Мухи | muha_kukl | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1646 |
| Лекарства для Гинеколога | ginekolog_lekarstvo | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:789 |
| Народные мстители | document_chimera_on | explicit authored target or giver | configs/gameplay/tasks_oksana579.xml:404 |
| Печатная машинка | ziklop_mashinka | explicit authored target or giver | configs/gameplay/tasks_akill.xml:4119 |
| Подарок друга | krest_zapas | explicit authored target or giver | configs/gameplay/tasks_akill.xml:936 |
| Поиск дискеты | medik_pribor_1 | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:928 |
| Разведка территории | kluk_vstrecha | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1064 |
| Сборка детектора | golo_detektor | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:906 |
| Сопровождение | gologr | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1230 |
| Схрон Пилигрима | piligrim_britva | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:859 |
| Убийство Сидоровича | chimaera_zadan | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:972 |
| Ультрадетектор | otsh_pda | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:884 |
| Часы Старика | starik_zadanie | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:837 |
| Чучело | land_oxot | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:994 |
| Ящик с оружием | otshelnik_yzik | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:767 |

## NPC: реальные места из all.spawn

| NPC / profile | XYZ | story ID | Packet |
|---|---|---:|---|
| Шура Гинеколог / land_medik / land_medik | -411.80, 0.69, 58.66 | 9998 | 0x33208 |
| Циклоп / land_lazaret_stalker1 / land_lazaret_stalker1 | -401.62, 0.75, 67.03 | None | 0x3347a |
| Витя Голограмма / land_lazaret_stalker2 / land_lazaret_stalker2 | -408.74, 0.59, 62.58 | 9656 | 0x3370b |
| Жора Аномалия / land_lazaret_stalker3 / land_lazaret_stalker3 | -401.62, 0.75, 67.03 | 19816 | 0x338c5 |
| Старик / land_lazaret_starik / land_lazaret_starik | -373.47, 4.57, 60.14 | 9973 | 0x33a6d |
| Отшельник / otshelnik / otshelnik | -347.17, -9.33, -6.33 | 9974 | 0x33c0b |
| vert_zimovie_stalker_1 / vert_zimovie_stalker_1 / vert_zimovie_stalker_1 | -305.20, -6.88, 35.04 | None | 0x33ea8 |
| vert_zimovie_stalker_2 / vert_zimovie_stalker_2 / vert_zimovie_stalker_2 | -305.20, -6.88, 35.04 | None | 0x3405c |
| zimovie_stalker_3 / zimovie_stalker_3 / sim_arhara_zimovie_master | -352.70, -9.14, -3.39 | None | 0x344bf |
| zimovie_stalker_4 / zimovie_stalker_4 / sim_arhara_zimovie_veteran | -356.24, -7.38, 10.09 | None | 0x34617 |
| zimovie_stalker_5 / zimovie_stalker_5 / sim_arhara_zimovie_veteran | -342.33, -8.74, 11.40 | None | 0x34994 |
| Звездочёт / land_arhara_zvezdochet / land_arhara_zvezdochet | -323.49, 1.20, -368.49 | None | 0x34aed |
| aver_hunter_stalk_1 / aver_hunter_stalk_1 / sim_aver_hunter_regular | -121.69, 17.69, -68.24 | None | 0x350a8 |
| aver_hunter_stalk_2 / aver_hunter_stalk_2 / sim_aver_hunter_regular | -121.69, 17.69, -68.24 | None | 0x351fd |
| aver_hunter_stalk_3 / aver_hunter_stalk_3 / sim_aver_hunter_regular | -121.69, 17.69, -68.24 | None | 0x35352 |
| Филин / aver_filin / aver_filin | -121.69, 17.69, -68.24 | 9975 | 0x354a7 |
| aver_hunter_stalk_4 / aver_hunter_stalk_4 / sim_aver_hunter_regular | -121.69, 17.69, -68.24 | None | 0x3568a |
| land_arhara_sniper_1 / land_arhara_sniper_1 / sim_land_arhara_sniper_veteran | 146.01, -3.83, -295.67 | None | 0x3613b |
| land_arhara_sniper_2 / land_arhara_sniper_2 / sim_land_arhara_sniper_veteran | 146.01, -3.83, -295.67 | None | 0x362a6 |
| land_arhara_sniper_3 / land_arhara_sniper_3 / sim_land_arhara_sniper_veteran | 144.17, -3.90, -307.59 | None | 0x36523 |
| land_arhara_sniper_4 / land_arhara_sniper_4 / sim_land_arhara_sniper_veteran | 135.75, -4.46, -298.63 | None | 0x367d7 |
| land_arhara_sniper_5 / land_arhara_sniper_5 / sim_land_arhara_sniper_veteran | 147.89, -3.56, -297.56 | None | 0x36942 |
| Химера / land_sniper_chimaera / land_sniper_chimaera | 150.67, -2.73, -311.83 | 9997 | 0x36aad |
| land_arhara_sniper_sp_1 / land_arhara_sniper_sp_1 / sim_land_arhara_sniper_master | 291.82, -31.05, 382.57 | None | 0x36d41 |
| land_arhara_sniper_sp_2 / land_arhara_sniper_sp_2 / sim_land_arhara_sniper_master | -7.54, -8.72, -203.80 | None | 0x3717d |
| land_arhara_sniper_sp_3 / land_arhara_sniper_sp_3 / sim_land_arhara_sniper_master | -152.70, -3.83, -260.07 | None | 0x3735c |
| land_arhara_sniper_sp_4 / land_arhara_sniper_sp_4 / sim_land_arhara_sniper_master | -140.49, -0.11, -279.44 | None | 0x3753b |
| aver_arhara_sniper_1 / aver_arhara_sniper_1 / sim_land_arhara_sniper_master | 344.54, -4.75, -340.57 | None | 0x37846 |
| aver_arhara_sniper_2 / aver_arhara_sniper_2 / sim_land_arhara_sniper_master | 357.49, -1.60, -296.51 | None | 0x37b0e |
| aver_arhara_sniper_3 / aver_arhara_sniper_3 / sim_land_arhara_sniper_master | 379.94, 24.91, -252.67 | None | 0x37c84 |
| aver_arhara_gulag2_sniper_1 / aver_arhara_gulag2_sniper_1 / sim_land_arhara_sniper_master | -78.97, 13.11, 220.28 | None | 0x3807a |
| aver_arhara_gulag2_sniper_2 / aver_arhara_gulag2_sniper_2 / sim_land_arhara_sniper_master | -44.26, 4.65, 207.51 | None | 0x381f7 |
| aver_arhara_gulag2_sniper_3 / aver_arhara_gulag2_sniper_3 / sim_land_arhara_sniper_master | -64.76, -31.05, 283.73 | None | 0x38374 |
| aver_arhara_gulag2_sniper_4 / aver_arhara_gulag2_sniper_4 / sim_land_arhara_sniper_master | -21.52, -29.09, 329.16 | None | 0x384f1 |
| aver_arhara_gulag2_sniper_5 / aver_arhara_gulag2_sniper_5 / sim_land_arhara_sniper_master | -105.10, 22.27, 187.57 | None | 0x3866e |
| aver_arhara_gulag2_sniper_6 / aver_arhara_gulag2_sniper_6 / sim_land_arhara_sniper_master | -23.55, -39.56, 305.32 | None | 0x387eb |
| Пилигрим / piligrim / piligrim | -24.31, -27.15, -160.18 | 9655 | 0x39dc4 |
| Пилигрим / piligrim_1 / piligrim_1 | -24.31, -27.15, -160.18 | None | 0x3b38f |
| Пилигрим / piligrim_2 / piligrim_2 | 17.92, -20.66, -159.41 | None | 0x3b6fb |
| land_arhara_sniper_sp_5 / land_arhara_sniper_sp_5 / sim_land_arhara_sniper_master | -263.45, -23.73, 141.76 | None | 0x3be53 |
| land_arhara_sniper_sp_6 / land_arhara_sniper_sp_6 / sim_land_arhara_sniper_master | -229.68, -25.85, 133.52 | None | 0x3c032 |
| land_arhara_sniper_sp_7 / land_arhara_sniper_sp_7 / sim_land_arhara_sniper_master | -296.55, -8.86, 281.61 | None | 0x3c211 |
| land_arhara_sniper_sp_8 / land_arhara_sniper_sp_8 / sim_land_arhara_sniper_master | -422.13, 63.02, 348.68 | None | 0x3c3f0 |
| Клык / stalk_kluk / stalk_kluk | 17.43, -20.78, -160.57 | 9657 | 0x3e3bb |
| Витя Голограмма / tehnik_golograma / tehnik_golograma | -408.74, 0.59, 62.58 | 9978 | 0x3e56c |
| Клык / new_kluk_nz / new_kluk_nz | 17.43, -20.78, -160.57 | 9988 | 0x3e813 |
| Муха / devchonka / devchonka | -367.12, 40.64, 380.45 | 9989 | 0x3e9cb |
| Пантера / aver_pantera_new / aver_pantera_new | -293.10, 46.88, 395.37 | None | 0x3eb76 |
| Звездочёт / aver_zvezdochet2 / aver_zvezdochet2 | -294.45, 46.34, 397.47 | None | 0x3ed38 |
| soprov_muha_soldat1 / soprov_muha_soldat1 / soprov_muha_soldat | -319.63, -8.44, 18.53 | None | 0x3f943 |
| soprov_muha_soldat2 / soprov_muha_soldat2 / soprov_muha_soldat | -322.67, -8.65, 21.31 | None | 0x3faec |
| Муха / muha_die / muha_die | 18.83, -10.01, -166.38 | None | 0x3fd88 |
| muha_soldat_ranen / muha_soldat_ranen / muha_soldat_ranen | 19.61, -10.07, -164.16 | None | 0x3ff0d |
| Максимилиан / aver_odnonogiy / aver_odnonogiy | 286.57, -41.23, 343.18 | None | 0x42702 |
| Злобный / aver_zlobnuy / aver_zlobnuy | 306.71, -36.15, 407.81 | 19033 | 0x428b1 |

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|
| aver_gologr_restrictor | 306.08, -35.62, 409.62 | None | cfg=scripts\aver\aver_gologr_restrictor.ltx | 0x3e728 |
| aver_kluk1_put1_restrictor | -427.88, 59.77, 312.57 | None | cfg=scripts\aver\aver_kluk1_put1_restrictor.ltx | 0x3f1a7 |
| aver_kluk2_put2_restrictor | -428.55, 43.39, 216.93 | None | cfg=scripts\aver\aver_kluk2_put2_restrictor.ltx | 0x3f29a |
| aver_kluk3_put3_restrictor | -429.94, 54.02, 97.44 | None | cfg=scripts\aver\aver_kluk3_put3_restrictor.ltx | 0x3f38d |
| aver_kluk4_put4_restrictor | -363.61, -0.84, 51.23 | None | cfg=scripts\aver\aver_kluk4_put4_restrictor.ltx | 0x3f480 |
| aver_kluk0_put0_restrictor | -348.25, 57.74, 369.30 | None | cfg=scripts\aver\aver_kluk0_put0_restrictor.ltx | 0x3fc95 |
| muha_zone_restrictor | -325.08, -8.53, 18.66 | None | cfg=scripts\aver\muha_zone_restrictor.ltx | 0x40426 |
| restrictor_art_buluz_aver | -301.51, -9.27, 34.19 | None | cfg=scripts\rad\restrictor_rad_buluzniki.ltx | 0x42613 |
| strelka_mesto_dialog_restrictor | 301.45, -40.65, 370.89 | 19034 | cfg=scripts\aver\aver_strelka_mesto_dialog_restrictor.ltx | 0x42a58 |
| strelka_radius_space_restrictor | 301.90, -40.90, 370.82 | 19035 | cfg=scripts\aver\aver_strelka_radius_space_restrictor.ltx | 0x42b5b |
| land_arhara_sniper_koster_1_restr | 140.32, -3.87, -300.46 | None |  | 0x430dc |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
| spawn_restrictor.after_die_muha_sr@2417 space_restrictor | -366.02, 72.17, 385.05 | 2887/238188 | scripts/spawn_restrictor.script:2417 |
| spawn_restrictor.aver_mucha_spawn_sr@1273 space_restrictor | -367.12, 40.64, 380.45 | 2887/238196 | scripts/spawn_restrictor.script:1273 |
| spawn_restrictor.aver_muha_bazar_sms_sr@2444 space_restrictor | -368.28, 40.76, 380.94 | 2887/235826 | scripts/spawn_restrictor.script:2444 |
| spawn_restrictor.aver_muha_pilot_vzlet_sms_sr@2450 space_restrictor | 22.61, -19.76, -158.70 | 2908/905476 | scripts/spawn_restrictor.script:2450 |
| spawn_restrictor.aver_pantera_stop_sr@902 space_restrictor | -300.20, 50.83, 385.35 | 2887/355777 | scripts/spawn_restrictor.script:902 |
| spawn_restrictor.aver_sekret_nashel_sr@2369 space_restrictor | -369.84, 53.45, 387.60 | 2887/233421 | scripts/spawn_restrictor.script:2369 |
| spawn_restrictor.aver_spawn_piligrim_sr2@2360 space_restrictor | 43.48, -14.04, -194.49 | 2908/946242 | scripts/spawn_restrictor.script:2360 |
| spawn_restrictor.aver_spawn_piligrim_sr@2351 space_restrictor | -44.98, -27.74, -152.81 | 2897/792244 | scripts/spawn_restrictor.script:2351 |
| spawn_restrictor.aver_spawn_zombiki_sr@2429 space_restrictor | 56.19, -9.95, -180.02 | 2908/964369 | scripts/spawn_restrictor.script:2429 |
| spawn_restrictor.kluk_sekretka_bazar_sr@1262 space_restrictor | 49.02, -13.00, -192.68 | 2886/952948 | scripts/spawn_restrictor.script:1262 |
| spawn_restrictor.kluk_shuher_sr@2381 space_restrictor | -16.54, -15.81, 183.66 | 2895/838213 | scripts/spawn_restrictor.script:2381 |
| spawn_restrictor.krest_zapas_sr1@1815 space_restrictor | 37.64, -20.50, -155.81 | 2897/933301 | scripts/spawn_restrictor.script:1815 |
| spawn_restrictor.land_arhara_sr1@2297 space_restrictor | 276.17, -41.37, 331.53 | 2904/1359173 | scripts/spawn_restrictor.script:2297 |
| spawn_restrictor.land_arhara_sr2@2306 space_restrictor | -27.68, -10.52, -209.35 | 2897/819425 | scripts/spawn_restrictor.script:2306 |
| spawn_restrictor.land_arhara_sr3@2315 space_restrictor | -184.13, -0.47, -278.85 | 2892/552884 | scripts/spawn_restrictor.script:2315 |
| spawn_restrictor.land_arhara_sr4@2324 space_restrictor | -248.28, -27.24, 125.54 | 2893/444357 | scripts/spawn_restrictor.script:2324 |
| spawn_restrictor.land_arhara_sr5@2333 space_restrictor | -280.48, -23.13, 244.54 | 2891/389063 | scripts/spawn_restrictor.script:2333 |
| spawn_restrictor.land_arhara_sr6@2342 space_restrictor | -404.37, 61.95, 348.16 | 2887/172782 | scripts/spawn_restrictor.script:2342 |
| spawn_restrictor.mono_netu_sr@2423 space_restrictor | -390.17, 59.74, 356.88 | 2887/198598 | scripts/spawn_restrictor.script:2423 |
| spawn_restrictor.na_predesant_pant_vert_sr@2393 space_restrictor | -336.88, 58.20, 367.66 | 2887/291373 | scripts/spawn_restrictor.script:2393 |
| spawn_restrictor.ona_mehy_dostala_sr@2438 space_restrictor | -153.93, -3.43, -262.76 | 2892/604917 | scripts/spawn_restrictor.script:2438 |
| spawn_restrictor.posadka_pantera_sr@2387 space_restrictor | -16.54, -15.81, 183.66 | 2895/838213 | scripts/spawn_restrictor.script:2387 |
| spawn_restrictor.sekret_prishli_s_klykom_sr@2375 space_restrictor | -369.32, 53.45, 387.89 | 2887/233421 | scripts/spawn_restrictor.script:2375 |
| spawn_restrictor.sms_taynik_zlobnuy_sr@2462 space_restrictor | 304.71, -21.59, 487.81 | 2905/1410026 | scripts/spawn_restrictor.script:2462 |
| spawn_restrictor.spawp_trup_muxa_sr@2408 space_restrictor | 40.33, -10.12, -162.43 | 2897/938224 | scripts/spawn_restrictor.script:2408 |
| spawn_restrictor.strelka_mesto_gg_sr@2456 space_restrictor | 296.67, -32.19, 378.13 | 2904/1395748 | scripts/spawn_restrictor.script:2456 |
| spawn_restrictor.vzruv_aver_vert_sr@2402 space_restrictor | -96.02, 19.49, -54.35 | 2894/705609 | scripts/spawn_restrictor.script:2402 |
