# zaton

Статическая карта, не инструкция телепорта. Координаты — authored center; проходимость и условия проверяются обычной игрой.

## Переходы

| Переход / packet | Центр XYZ | Цель graph / заявленное имя | Story ID | Silent |
|---|---|---|---:|---|

## Задачи с привязкой / подсказкой

| Задача | ID | Основание | Источник |
|---|---|---|---|
| Бермудский треугольник | sych_dshor_quest_task | explicit authored target or giver | configs/gameplay/tasks_buusty.xml:716 |
| Водитель со стажем | volna_arhara | explicit authored target or giver | configs/gameplay/tasks_akill.xml:4684 |
| Записная книжка | yakut_help | explicit authored target or giver | configs/gameplay/tasks_new.xml:245 |
| Интоксикация | kuzmat_toxic | explicit authored target or giver | configs/gameplay/tasks_akill.xml:4663 |
| Лекарство для Кузькиной Матери | kuzmat_new_kvest_task | explicit authored target or giver | configs/gameplay/tasks_buusty.xml:333 |
| Охранные турели | merc_turret | explicit authored target or giver | configs/gameplay/tasks_akill.xml:4642 |
| Очищение | arhara_ameba | explicit authored target or giver | configs/gameplay/tasks_akill.xml:5238 |
| Подрыв | buusty_gigant | explicit authored target or giver | configs/gameplay/tasks_akill.xml:4617 |
| Сорвать сделку | upiter_sdelka_task | explicit authored target or giver | configs/gameplay/tasks_buusty.xml:356 |
| Тайна Скряги | skryga_taina | explicit authored target or giver | configs/gameplay/tasks_akill.xml:2881 |
| Тряхнуть наёмников на Юпитере | buusty_kvest_task | explicit authored target or giver | configs/gameplay/tasks_buusty.xml:225 |
| Хрупкий союз | volna_union | explicit authored target or giver | configs/gameplay/tasks_akill.xml:2396 |
| Экскурсия в Курчатов | katana_find | explicit authored target or giver | configs/gameplay/tasks_buusty.xml:1021 |
| Экскурсия по Затону | lotsman_explorer_zaton | explicit authored target or giver | configs/gameplay/tasks_akill.xml:5688 |
| Экскурсия по Юпитеру | lotsman_explorer_jupiter | explicit authored target or giver | configs/gameplay/tasks_akill.xml:5710 |

## NPC: реальные места из all.spawn

| NPC / profile | XYZ | story ID | Packet |
|---|---|---:|---|
| Лоцман / zat_lotsman_guide / zat_lotsman_guide | 113.81, -7.35, 186.23 | 30159 | 0x623f07 |
| Сыч / zat_sc_sych / zat_sc_sych | 109.99, -3.94, 188.34 | 30111 | 0x6240ac |
| Басти / buusty_zaton / buusty_zaton | 28.98, -5.85, 13.01 | 30134 | 0x63481f |
| Кузькина Мать / kuzmat_zaton / kuzmat_zaton | 28.98, -5.85, 13.01 | 30135 | 0x6349b7 |
| Мерцающий / mercaushiy_zaton / mercaushiy_zaton | 29.22, -5.84, 13.27 | 30136 | 0x634b4c |
| Доктор Новиков / zat_doc / zat_doc | -429.77, 24.20, -373.16 | 30138 | 0x636827 |
| Санёк Разбойник / zat_kidalo / zat_kidalo | -38.88, 5.31, 740.02 | 30139 | 0x636fc0 |
| Рома Ромале / zat_romale / zat_romale | -28.94, 5.12, 734.14 | 30140 | 0x637608 |
| Ши3 / stalker_krayloki / stalker_krayloki | -35.33, 4.86, 735.05 | None | 0x6377af |
| Артём К / stalker_krayloki1 / stalker_krayloki1 | -27.28, 5.01, 732.40 | None | 0x63792c |
| Санёк Разбойник / zat_kidalo2 / zat_kidalo2 | -83.83, 24.17, -479.76 | 30141 | 0x637aab |
| kidalo_friend1 / kidalo_friend1 / kidalo_friend1 | -99.65, 24.18, -484.48 | 30142 | 0x637c5b |
| kidalo_friend2 / kidalo_friend2 / kidalo_friend2 | -94.05, 22.54, -463.71 | 30143 | 0x637e21 |
| kidalo_friend3 / kidalo_friend3 / kidalo_friend3 | -85.06, 23.53, -475.06 | 30144 | 0x637fe7 |
| Архара / arhara_zaton / arhara_zaton | 30.68, -5.77, 14.78 | None | 0x63a8d6 |

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|
| zat_sc_campfire_restr | 136.27, -2.29, 184.96 | None |  | 0x623e32 |
| zat_campfire1_restr | 22.09, 3.93, 368.42 | None |  | 0x6243f6 |
| camp_fire_buustyzaton_shevchenko | 28.73, -5.90, 12.24 | None |  | 0x6335ba |
| camp_fire_bandzaton_utrub | -349.49, 7.83, 249.84 | None |  | 0x634746 |
| camp_fire_ukamney_koster | 545.98, -2.13, -236.87 | None |  | 0x635437 |
| camp_fire_krayloki | -30.27, 5.25, 735.92 | None |  | 0x63741d |
| zat_zone_steam_particle_1 | 378.51, -3.94, 430.16 | None | cfg=scripts\volazar\vol_restr\zat\zone_steam_particle_1.ltx | 0x638e80 |
| zat_zone_steam_particle_2 | 386.46, -4.87, 436.07 | None | cfg=scripts\volazar\vol_restr\zat\zone_steam_particle_2.ltx | 0x638f7e |
| zat_zone_steam_particle_3 | 387.94, -4.77, 428.62 | None | cfg=scripts\volazar\vol_restr\zat\zone_steam_particle_3.ltx | 0x63907c |
| zat_zone_steam_particle_4 | 391.59, -4.24, 436.57 | None | cfg=scripts\volazar\vol_restr\zat\zone_steam_particle_4.ltx | 0x63917a |
| zat_zone_steam_particle_5 | 400.45, -4.17, 425.03 | None | cfg=scripts\volazar\vol_restr\zat\zone_steam_particle_5.ltx | 0x639278 |
| zat_zone_steam_particle_6 | 403.95, -4.93, 436.23 | None | cfg=scripts\volazar\vol_restr\zat\zone_steam_particle_6.ltx | 0x639376 |
| zat_zone_steam_particle_7 | 399.24, -4.03, 444.11 | None | cfg=scripts\volazar\vol_restr\zat\zone_steam_particle_7.ltx | 0x639474 |
| restr_tel_zat_1 | -386.08, 40.26, -383.77 | None | cfg=scripts\volazar\vol_restr\zat\restr_tel_zat_1.ltx | 0x639746 |
| zat_koster_les_restr | -359.99, 40.01, -330.52 | None |  | 0x63edda |
| zat_koster_ceha_restr | -128.10, 24.13, -399.72 | None |  | 0x63f062 |
| zat_koster_cirk_restr | -20.73, 18.16, -346.09 | None |  | 0x63f2eb |
| zat_koster_naves_restr | 169.54, 10.55, -259.51 | None |  | 0x63f576 |
| zat_koster_lesni_restr | 420.14, 36.26, -18.77 | None |  | 0x63f802 |
| zat_koster_holm_restr | 286.95, 18.28, 146.14 | None |  | 0x6406bc |
| zat_koster_sosnodub_restr | -360.02, 23.22, -184.71 | None |  | 0x64094d |
| zat_koster_krany_restr | 229.66, 6.80, -26.77 | None |  | 0x640bdc |
| zat_koster_lesopi_restr | -349.42, 18.13, 345.04 | None |  | 0x640e6a |
| zat_koster_shevchenko_restr | -2.70, -0.51, 37.09 | None |  | 0x64115e |
| zat_koster_rubec_restr | 329.33, -5.98, -215.51 | None |  | 0x6413ed |
| restrictor_art_buluz_zat | 379.62, -7.00, 364.64 | None | cfg=scripts\rad\restrictor_rad_buluzniki.ltx | 0x643b3b |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
| chess_rest.family_undersight@425 space_restrictor | -1.80, 7.20, 36.47 | 3677/939821 | scripts/chess_rest.script:425 |
| chess_rest.laboratory_search@198 space_restrictor | -423.44, 36.34, -394.28 | 3664/142992 | scripts/chess_rest.script:198 |
| chess_rest.removal_teleport@204 space_restrictor | -423.44, 36.34, -394.28 | 3664/142992 | scripts/chess_rest.script:204 |
| chess_rest.restrictor_journalist@128 space_restrictor | -146.53, 23.59, -430.12 | 3678/649710 | scripts/chess_rest.script:128 |
| spawn_restrictor.chertez_zagadka_sr@2059 space_restrictor | -421.83, 21.82, -342.33 | 3664/147041 | scripts/spawn_restrictor.script:2059 |
| spawn_restrictor.defend_hospital_sr1@1779 space_restrictor | 155.58, 20.02, -138.50 | 3688/1231927 | scripts/spawn_restrictor.script:1779 |
| spawn_restrictor.dshor_ograblenie_sr@934 space_restrictor | -79.21, 6.19, 271.95 | 3675/784659 | scripts/spawn_restrictor.script:934 |
| spawn_restrictor.klondayk_igrok_sr@397 space_restrictor | 74.75, 40.22, -465.24 | 3680/1093059 | scripts/spawn_restrictor.script:397 |
| spawn_restrictor.lohanulsya_igrok_sr@386 space_restrictor | 408.86, 43.27, -10.67 | 3693/1637556 | scripts/spawn_restrictor.script:386 |
| spawn_restrictor.noi_dovod_sr@1542 space_restrictor | -319.71, 8.87, 395.96 | 3665/309774 | scripts/spawn_restrictor.script:1542 |
| spawn_restrictor.perevert_zaton_sr1@1713 space_restrictor | -421.79, 23.74, -332.78 | 3664/145084 | scripts/spawn_restrictor.script:1713 |
| spawn_restrictor.saper_code_timer_sr@1284 space_restrictor | 359.75, -7.00, 475.81 | 3689/1562436 | scripts/spawn_restrictor.script:1284 |
| spawn_restrictor.spider_bomba_sr@1684 space_restrictor | -27.70, 6.30, -142.77 | 3679/889919 | scripts/spawn_restrictor.script:1684 |
| spawn_restrictor.sviblov_scaner1_sr1@1936 space_restrictor | 400.42, -0.21, 439.20 | 3689/1629651 | scripts/spawn_restrictor.script:1936 |
| spawn_restrictor.sviblov_scaner2_sr1@1942 space_restrictor | -447.11, -5.70, 183.62 | 3666/116123 | scripts/spawn_restrictor.script:1942 |
| spawn_restrictor.sviblov_scaner3_sr1@1948 space_restrictor | -305.60, 36.71, -159.69 | 3672/317160 | scripts/spawn_restrictor.script:1948 |
| spawn_restrictor.sviblov_scaner4_sr1@1954 space_restrictor | 9.94, 8.92, -394.46 | 3678/963500 | scripts/spawn_restrictor.script:1954 |
| spawn_restrictor.unknown_home_sr1@1786 space_restrictor | 238.23, 8.09, 0.90 | 3684/1371939 | scripts/spawn_restrictor.script:1786 |
| spawn_restrictor.volna_btr1_sr1@1599 space_restrictor | 244.81, 6.99, 35.72 | 3684/1384579 | scripts/spawn_restrictor.script:1599 |
| spawn_restrictor.volna_btr2_sr1@1609 space_restrictor | -161.07, 6.90, 114.68 | 3670/619679 | scripts/spawn_restrictor.script:1609 |
| spawn_restrictor.volna_btr3_sr1@1619 space_restrictor | -160.44, 14.94, -244.58 | 3673/620772 | scripts/spawn_restrictor.script:1619 |
| spawn_restrictor.zasada_vermaht_sr1@1731 space_restrictor | -171.57, 7.79, 97.14 | 3670/598041 | scripts/spawn_restrictor.script:1731 |
| spawn_restrictor.zaton_dshor_sr@921 space_restrictor | -80.25, 6.83, 268.80 | 3675/783144 | scripts/spawn_restrictor.script:921 |
| volna_arhara.volna_arhara_start@6 space_restrictor | 135.07, -5.99, -123.28 | 3688/1197858 | scripts/akill/volna_arhara.script:6 |
