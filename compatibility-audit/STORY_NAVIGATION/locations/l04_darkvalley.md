# l04_darkvalley

Статическая карта, не инструкция телепорта. Координаты — authored center; проходимость и условия проверяются обычной игрой.

## Переходы

| Переход / packet | Центр XYZ | Цель graph / заявленное имя | Story ID | Silent |
|---|---|---|---:|---|
| darkvalley_les 0x15121b | -167.595, 1.100, -543.632 | puzir (puzir) / 218.703, 3.470, -210.750 | 97071 | False |
| exit_to_aver_from_td 0x1512ec | -143.311, 8.136, -108.163 | aver (aver) / 438.070, -5.410, -319.470 | 11513 | False |
| exit_to_radar_109 0x1516b6 | 5.301, -3.845, -16.258 | l10_radar (L10_radar) / 660.463, -43.884, 173.010 | 9109 | False |
| exit_to_mil_110 0x15179c | 154.410, -3.866, -100.051 | l07_military (L07_military) / 66.690, -8.609, -53.011 | 9110 | False |
| exit_to_escape 0x15bec5 | -44.624, 0.435, -548.773 | l41_darkscape_ogse (L41_darkscape_ogse) / -421.482, 0.988, 637.761 | 417 | False |
| exit_to_labx18_01 0x15c004 | 119.243, -2.654, -255.845 | l04u_labx18 (l04u_LabX18) / -3.906, 9.396, -7.347 | None | False |
| exit_to_garbage_02 0x15c13f | -193.997, 1.364, -190.336 | l02_garbage (L02_Garbage) / 277.650, 1.440, 147.890 | 416 | False |

## Задачи с привязкой / подсказкой

| Задача | ID | Основание | Источник |
|---|---|---|---|
| "Страшная" месть | messer_kaban | explicit authored target or giver | configs/gameplay/tasks_akill.xml:4449 |
| "Чёрный" копатель | taynik_bandit_td | explicit authored target or giver | configs/gameplay/tasks_akill.xml:872 |
| Выбраться из Темной Долины | val_come_to_trader | identifier hint only | configs/gameplay/tasks_storyline.xml:2606 |
| Гнездо арахнидов | val_pula_boar_leg | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:878 |
| Гостинцы для Дружка | drug_food | explicit authored target or giver | configs/gameplay/tasks_akill.xml:1314 |
| Дружок Доктора | doctor_drug | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:189 |
| КПК Крысюка | bandit_krisyk | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:43 |
| КПК Макса Любера | val_escort_PDA | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:920 |
| КПК покойного Крысюка | bandit_krisyk_pomer | explicit authored target or giver | configs/gameplay/tasks_new.xml:1272 |
| Крушение вертолёта | borov_11 | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:21 |
| Меткий стрелок | borov_bottle | explicit authored target or giver | configs/gameplay/tasks_akill.xml:3212 |
| Найти документы в подземной лаборатории | bar_darklab_documents | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:2661 |
| Ночной дозор | night_watch | explicit authored target or giver | configs/gameplay/tasks_akill.xml:4493 |
| Осмотреть Тёмную Долину | akill_kontr_dolina | explicit authored target or giver | configs/gameplay/tasks_akill.xml:48 |
| Отбить долговца | val_captive_help | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:2637 |
| Подрывник | jila_saper | explicit authored target or giver | configs/gameplay/tasks_akill.xml:5819 |
| Практическая стрельба | borov_bottle2 | explicit authored target or giver | configs/gameplay/tasks_akill.xml:4808 |
| Раритетное оружие | taynik_gila | explicit authored target or giver | configs/gameplay/tasks_akill.xml:1895 |
| Рейдеры | borov_reid | explicit authored target or giver | configs/gameplay/tasks_akill.xml:1224 |
| Спасти долговца | val_prisoner_help | identifier hint only | configs/gameplay/tasks_storyline.xml:2621 |
| Телохранитель | trofim_joke | explicit authored target or giver | configs/gameplay/tasks_akill.xml:4725 |
| Тренировочный день | borov_target | explicit authored target or giver | configs/gameplay/tasks_akill.xml:4855 |
| Узнать имя сталкера | snp_find_name1 | explicit authored target or giver | configs/gameplay/tasks_snp.xml:15 |
| Флешка Бленда | bland_flash | explicit authored target or giver | configs/gameplay/tasks_new.xml:171 |

## NPC: реальные места из all.spawn

| NPC / profile | XYZ | story ID | Packet |
|---|---|---:|---|
| Бленд / dark_bland / dark_bland | 143.60, 10.31, -263.87 | 9616 | 0x14d76c |
| bland_sniper1 / bland_sniper1 / mil_naemnik_1 | 155.38, 5.83, -274.28 | None | 0x14d8fa |
| bland_sniper2 / bland_sniper2 / mil_naemnik_1 | 147.50, 0.23, -226.34 | None | 0x14db3c |
| bland_naemnik3 / bland_naemnik3 / mil_arhara_naemnik1 | 153.04, 5.83, -252.86 | None | 0x14dd7e |
| bland_naemnik4 / bland_naemnik4 / mil_naemnik_5 | 157.92, 5.83, -267.78 | None | 0x14df54 |
| bland_naemnik5 / bland_naemnik5 / mil_naemnik_4 | 142.95, 5.83, -261.13 | None | 0x14e124 |
| bland_naemnik6 / bland_naemnik6 / warlab_u_lestniz_walk_naemnik13 | 142.95, 5.83, -243.42 | None | 0x14e30b |
| bland_naemnik7 / bland_naemnik7 / warlab_podval_naemnik15 | 148.57, 5.83, -243.92 | None | 0x14e4e6 |
| bland_naemnik8 / bland_naemnik8 / mil_naemnik_5 | 141.39, 5.83, -248.88 | None | 0x14e6c0 |
| bland_naemnik9 / bland_naemnik9 / mil_naemnik_4 | 145.50, 0.16, -272.57 | None | 0x14e890 |
| bland_naemnik10 / bland_naemnik10 / warlab_okno_naemnik3 | 135.11, 0.24, -264.32 | None | 0x14ea81 |
| bland_naemnik11 / bland_naemnik11 / warlab_zenter_naemnik16 | 135.11, 0.24, -264.32 | None | 0x14ec58 |
| dark_sold_atak1 / dark_sold_atak1 / dark_sold_atak1 | -38.16, 0.80, -587.42 | None | 0x150226 |
| dark_sold_atak2 / dark_sold_atak2 / dark_sold_atak2 | -38.16, 0.80, -587.42 | None | 0x1503f2 |
| dark_sold_atak3 / dark_sold_atak3 / dark_sold_atak3 | -38.16, 0.80, -587.42 | None | 0x1505be |
| dark_sold_atak4 / dark_sold_atak4 / dark_sold_atak4 | -55.84, 0.87, -588.81 | None | 0x15078a |
| dark_sold_atak5 / dark_sold_atak5 / dark_sold_atak5 | -55.84, 0.87, -588.81 | None | 0x150956 |
| Корчагин / dead_korchagin_military / dead_korchagin_military | 170.84, 5.83, -256.77 | None | 0x1513f0 |
| val_kocherga / val_kocherga / sim_bandit_master_kocherga | -19.81, 0.05, -26.45 | None | 0x156b60 |
| val_exit1_ambush_soldier2 / val_exit1_ambush_soldier2 / val_soldier_specnaz | -159.56, 1.63, -190.26 | None | 0x157e7f |
| val_exit1_ambush_soldier1 / val_exit1_ambush_soldier1 / val_soldier_specnaz | -153.79, 0.98, -187.17 | None | 0x157fff |
| val_exit1_ambush_soldier4 / val_exit1_ambush_soldier4 / val_soldier_specnaz | -157.14, 1.43, -183.94 | None | 0x15817f |
| val_exit1_ambush_soldier3 / val_exit1_ambush_soldier3 / val_soldier_specnaz | -160.79, 1.57, -186.75 | None | 0x1582ff |
| val_stalker / val_stalker / val_soldier_specnaz | -5.78, 0.84, -359.39 | None | 0x15847f |
| val_stalker_0000 / val_stalker_0000 / val_soldier_specnaz | -5.30, 0.97, -357.25 | None | 0x15863a |
| val_sacrifice_tunnel_bandit / val_sacrifice_tunnel_bandit / val_bandit_general | -25.04, 0.58, 18.78 | 409 | 0x15c27b |
| Демьян Айвенго / val_sacrifice_victim / val_dolg_wounded | 13.29, 0.48, 13.52 | 401 | 0x15c43d |
| val_sacrifice_guard1 / val_sacrifice_guard1 / val_bandit_general | 12.47, 0.26, 15.36 | 404 | 0x15c5ee |
| val_sacrifice_guard2 / val_sacrifice_guard2 / val_bandit_general | 14.92, 0.26, 15.05 | 405 | 0x15c7ce |
| Мессер / val_sos_wounded / val_sos_wounded | 96.43, 4.22, -13.29 | 422 | 0x15cc89 |
| val_sos_dead1 / val_sos_dead1 / val_stalker_novice | 97.34, 4.22, -13.29 | None | 0x15d0a2 |
| val_sos_dead2 / val_sos_dead2 / val_bandit_novice | 96.38, 4.22, -11.84 | None | 0x15d206 |
| val_watchtower1_bandit_sniper / val_watchtower1_bandit_sniper / val_watchtower_bandit_sniper | -49.68, 11.21, 8.38 | None | 0x15d369 |
| val_watchtower2_bandit_guard / val_watchtower2_bandit_guard / val_watchtower_bandit_guard | 49.74, 11.35, 47.60 | None | 0x15d88d |
| val_watchtower3_bandit_guard / val_watchtower3_bandit_guard / val_watchtower_bandit_guard | 50.41, 11.22, 4.34 | None | 0x15dbd1 |
| val_watchtower4_bandit_guard / val_watchtower4_bandit_guard / val_watchtower_bandit_guard | 37.80, 11.18, -99.40 | None | 0x15df15 |
| val_watchtower5_bandit_guard / val_watchtower5_bandit_guard / val_watchtower_bandit_guard | -6.31, 3.75, -81.33 | None | 0x15e34e |
| val_bs_killer1 / val_bs_killer1 / val_bandit_general | -23.07, 0.02, -18.84 | None | 0x15e638 |
| val_bs_killer2 / val_bs_killer2 / val_bandit_general | -23.14, 0.14, -20.92 | None | 0x15e7cc |
| val_raid_g01_soldier_0000 / val_raid_g01_soldier_0000 / val_soldier_specnaz | 141.29, 0.08, -278.77 | None | 0x15f8ae |
| val_raid_g01_soldier_0001 / val_raid_g01_soldier_0001 / val_soldier_specnaz | 141.97, 0.11, -279.78 | None | 0x15fa5e |
| val_raid_g02_soldier_0004 / val_raid_g02_soldier_0004 / val_soldier_specnaz | 41.56, 0.05, -220.39 | None | 0x15fc0e |
| val_raid_g02_soldier_0005 / val_raid_g02_soldier_0005 / val_soldier_specnaz | 42.20, 0.05, -219.12 | None | 0x15fdbe |
| val_raid_g02_soldier_0006 / val_raid_g02_soldier_0006 / val_soldier_regular | 43.47, 0.05, -218.97 | None | 0x15ff6e |
| val_raid_g01_soldier_0002 / val_raid_g01_soldier_0002 / val_soldier_specnaz | 142.17, 0.15, -281.16 | None | 0x16011e |
| val_raid_g03_soldier_0008 / val_raid_g03_soldier_0008 / val_soldier_specnaz | 139.41, 0.52, -196.87 | None | 0x1602ce |
| val_raid_g03_soldier_0009 / val_raid_g03_soldier_0009 / val_soldier_specnaz | 138.10, 0.45, -197.26 | None | 0x16047e |
| val_raid_g05_soldier_0010 / val_raid_g05_soldier_0010 / val_soldier_specnaz | -0.70, 0.09, 29.36 | None | 0x16062e |
| val_raid_g06_soldier_0012 / val_raid_g06_soldier_0012 / val_soldier_specnaz | -22.06, 0.11, 35.75 | None | 0x16079c |
| val_raid_g07_soldier_0014 / val_raid_g07_soldier_0014 / val_soldier_specnaz | 47.74, 11.58, -33.18 | None | 0x16090a |
| val_raid_g08_soldier_0016 / val_raid_g08_soldier_0016 / val_soldier_specnaz | 2.28, 0.08, -79.63 | None | 0x160a78 |
| val_raid_g09_soldier_0018 / val_raid_g09_soldier_0018 / val_soldier_specnaz | 56.68, 0.09, 6.95 | None | 0x160be6 |
| val_raid_g09_soldier_0019 / val_raid_g09_soldier_0019 / val_soldier_specnaz | 58.27, -0.01, 7.99 | None | 0x160d54 |
| val_raid_g05_soldier_0011 / val_raid_g05_soldier_0011 / val_soldier_specnaz | 0.42, 0.09, 28.36 | None | 0x160ec2 |
| val_raid_g06_soldier_0013 / val_raid_g06_soldier_0013 / val_soldier_regular | -22.82, 0.20, 36.82 | None | 0x161030 |
| val_raid_g07_soldier_0015 / val_raid_g07_soldier_0015 / val_soldier_specnaz | 47.65, 11.58, -31.92 | None | 0x16119e |
| val_raid_g08_soldier_0017 / val_raid_g08_soldier_0017 / val_soldier_specnaz | 4.51, 0.08, -80.65 | None | 0x16130c |
| val_raid_g09_soldier_0020 / val_raid_g09_soldier_0020 / val_soldier_regular | 57.92, -0.02, 9.31 | None | 0x16147a |
| val_raid_g04_soldier_0002 / val_raid_g04_soldier_0002 / val_soldier_specnaz | 153.84, 5.83, -268.34 | None | 0x1615e8 |
| val_raid_g04_soldier_0001 / val_raid_g04_soldier_0001 / val_soldier_specnaz | 154.83, 5.83, -269.20 | None | 0x161798 |
| val_raid_g10_soldier_0001 / val_raid_g10_soldier_0001 / val_soldier_specnaz | 146.27, 5.77, -259.16 | None | 0x161948 |
| Макс Любер / val_escort_captive / val_escort_captive | 75.85, -0.01, -101.27 | 400 | 0x1629ea |
| val_escort_guard2 / val_escort_guard2 / val_bandit_general | 74.80, -0.00, -100.50 | 408 | 0x162b99 |
| val_escort_guard1 / val_escort_guard1 / val_bandit_general | 76.74, -0.00, -100.62 | 407 | 0x162d29 |
| Пуля / val_escort_nap1 / val_escort_nap1 | -152.89, 1.11, -184.01 | 406 | 0x162eb9 |
| Монгол / val_escort_bandit_halfdead / val_escort_halfdead | -154.70, 1.23, -184.13 | 424 | 0x16304b |
| val_escort_bandit1_dead / val_escort_bandit1_dead / val_bandit_novice | -150.46, 0.63, -186.70 | None | 0x163206 |
| val_escort_bandit2_dead / val_escort_bandit2_dead / val_bandit_novice | -156.63, 1.47, -192.24 | None | 0x163352 |
| val_lager_bandit19 / val_lager_bandit19 / val_bandit_general | 48.24, 8.06, -26.38 | None | 0x1636e4 |
| val_lager_bandit15 / val_lager_bandit15 / val_bandit_general | -23.24, 0.60, 16.51 | None | 0x163839 |
| val_lager_bandit20 / val_lager_bandit20 / val_bandit_general | 32.42, 1.02, -31.51 | None | 0x16398e |
| Боров / val_lager_bandits_borov / val_bandit_borov | 39.10, 4.54, -85.51 | 425 | 0x163ae3 |
| val_lager_bandits_bodyguard3 / val_lager_bandits_bodyguard3 / val_bandit_bodyguard | 33.51, 4.54, -85.75 | None | 0x163c8a |
| val_lager_bandits_bodyguard2 / val_lager_bandits_bodyguard2 / val_bandit_bodyguard | 23.80, 4.54, -83.99 | None | 0x163f24 |
| val_lager_bandits_bodyguard1 / val_lager_bandits_bodyguard1 / val_bandit_bodyguard | 32.11, 4.54, -82.59 | None | 0x164085 |
| val_lager_bandit04 / val_lager_bandit04 / val_bandit_general | 41.42, 4.54, -53.66 | None | 0x1641e6 |
| val_lager_bandit03 / val_lager_bandit03 / val_bandit_general | 31.65, 0.38, -75.70 | None | 0x16433b |
| val_lager_bandit05 / val_lager_bandit05 / val_bandit_general | 41.60, 4.54, -54.70 | None | 0x164490 |
| val_lager_bandit06 / val_lager_bandit06 / val_bandit_general | 40.06, 4.54, -53.66 | None | 0x1645e5 |
| val_lager_bandit07 / val_lager_bandit07 / val_bandit_general | 39.92, 4.54, -54.68 | None | 0x16473a |
| val_lager_bandit08 / val_lager_bandit08 / val_bandit_general | 48.13, 1.02, -57.12 | None | 0x16488f |
| val_lager_bandit09 / val_lager_bandit09 / val_bandit_general | 46.41, 1.02, -57.08 | None | 0x1649e4 |
| val_lager_bandit10 / val_lager_bandit10 / val_bandit_general | 36.35, 0.07, -94.26 | None | 0x164b39 |
| val_lager_bandit11 / val_lager_bandit11 / val_bandit_general | 52.19, -0.08, 12.64 | None | 0x164c8e |
| val_lager_bandit12 / val_lager_bandit12 / val_bandit_general | 0.41, 0.09, -69.66 | None | 0x164de3 |
| val_lager_bandit13 / val_lager_bandit13 / val_bandit_general | 8.31, -2.92, -10.34 | None | 0x164f38 |
| val_lager_bandit14 / val_lager_bandit14 / val_bandit_general | 41.96, 7.94, -21.78 | None | 0x16508d |
| val_lager_bandit16 / val_lager_bandit16 / val_bandit_general | 35.07, 11.77, -16.97 | None | 0x1651e2 |
| val_lager_bandit17 / val_lager_bandit17 / val_bandit_general | 44.90, 8.06, -26.49 | None | 0x165337 |
| val_lager_bandit18 / val_lager_bandit18 / val_bandit_general | 46.35, 8.06, -26.43 | None | 0x16548c |
| val_lager_bandit01 / val_lager_bandit01 / val_bandit_general | 30.70, 0.38, -74.23 | None | 0x1655e1 |
| val_lager_bandit02 / val_lager_bandit02 / val_bandit_general | 30.63, 0.38, -75.04 | None | 0x165736 |
| Сергей Лохматый / val_prisoner_captive / val_dolg_prisoner | 47.59, -2.43, -58.13 | 402 | 0x167138 |
| val_bandit_rpg_dead / val_bandit_rpg_dead / val_bandit_veteran | 142.38, 10.31, -263.88 | 437 | 0x16b242 |
| val_rob_leader / val_rob_leader / val_stalker_general | -135.20, 0.91, -480.65 | None | 0x16b72d |
| val_rob_helper1 / val_rob_helper1 / val_stalker_general | -137.15, 0.98, -518.84 | None | 0x16b875 |
| val_rob_helper2 / val_rob_helper2 / val_stalker_general | -135.04, 0.98, -519.36 | None | 0x16b9be |
| val_rob_guard2 / val_rob_guard2 / val_stalker_general | -124.11, 0.89, -511.27 | None | 0x16bd99 |
| val_rob_guard1 / val_rob_guard1 / val_stalker_general | -137.63, 0.98, -490.01 | None | 0x16bee1 |
| val_x18_exit_base_bandit_0000 / val_x18_exit_base_bandit_0000 / val_bandit_general | 135.89, 0.23, -228.20 | None | 0x16c10e |
| val_x18_exit_base_bandit_0001 / val_x18_exit_base_bandit_0001 / val_bandit_general | 131.46, 0.24, -266.79 | None | 0x16c27b |
| val_x18_exit_base_bandit_0002 / val_x18_exit_base_bandit_0002 / val_bandit_general | 123.46, 0.15, -244.97 | None | 0x16c3e8 |
| val_x18_exit_base_bandit_0003 / val_x18_exit_base_bandit_0003 / val_bandit_general | 135.06, -2.84, -272.31 | None | 0x16c555 |
| val_x18_exit_base_bandit_0004 / val_x18_exit_base_bandit_0004 / val_bandit_general | 152.68, 0.17, -270.31 | None | 0x16c6c2 |
| val_x18_exit_base_bandit_0005 / val_x18_exit_base_bandit_0005 / val_bandit_general | 144.48, 5.83, -241.93 | None | 0x16c82f |
| val_x18_exit_base_bandit_0006 / val_x18_exit_base_bandit_0006 / val_bandit_general | 131.58, 0.32, -269.69 | None | 0x16c99c |
| Жила / val_bandit_trader / val_bandit_trader | 28.79, 4.54, -85.73 | 9507 | 0x17913f |

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|
| dospawn_bland_naem_restrictor | 146.88, 0.23, -267.21 | None | active=sr_idle; on_actor_inside={+bland_flash_start} nil %+dospawn_bland_naemnik% | 0x14ee32 |
| spawn_bland_restrictor | 150.21, 10.31, -244.88 | 17051 | active=sr_idle; on_actor_inside={+bland_flash_start} nil %+spawn_bland =arhara_dialog.friend_community =arhara_dialog.dell_spawn1_bland1_restr =arhara_dialog.bland_sms1% | 0x14ef56 |
| spawn1_bland1_restrictor | 152.70, 8.48, -276.70 | 17052 | active=sr_idle; on_actor_inside={+bland_flash_start} sr_idle@time %+spawn_bland =arhara_dialog.bland_sms% | 0x14f0cb |
| td_preduprezhdenie1_sms1_restrictor | 133.69, -2.84, -271.68 | None | active=sr_idle; on_actor_inside=nil %=arhara_dialog.td_preduprezhdenie1_sms1% | 0x14f529 |
| td_preduprezhdenie2_sms2_restrictor | 123.22, -2.84, -264.28 | None | active=sr_idle; on_actor_inside={+x18_art_proverka_start} nil %+sp_gigant_dt_x18 =arhara_dialog.td_preduprezhdenie2_sms2% | 0x14f64f |
| dark_btr1_space_restrictor | -44.49, 0.43, -529.18 | None | active=sr_idle; on_actor_inside={+dark_btr_prespawn} nil %+dark_btr1_spawn% | 0x150c60 |
| dark_btr1_sms_space_restrictor | -44.49, 0.43, -529.18 | None | active=sr_idle; on_actor_inside={+dark_btr_prespawn} nil %=arhara_dialog.dark_btr1_sms% | 0x150d7b |
| dark_strelok_sidor_sms | -45.01, 0.43, -540.95 | None | active=sr_idle; on_actor_inside={+dark_btr1_spawn} nil %=arhara_dialog.dark_sidor_sms% | 0x150ea6 |
| dark_btr2_restrictor | 129.02, 0.23, -237.20 | None | active=sr_idle; on_actor_inside={+dark_btr_prespawn} nil %+dark_btr2_spawn% | 0x150fc8 |
| my_sr_td | 55.27, 0.05, -253.80 | None | active=sr_idle; on_actor_inside={+kostya_x18_taynik_start} nil %=spawn_zombi.spawn_gigant% | 0x15157d |
| camp_fire_sak_lis | -84.70, -1.65, 48.65 | None |  | 0x151973 |
| _space_restrictor | 35.39, -1.96, -56.87 | None |  | 0x1555a4 |
| _space_restrictor_0000 | 46.56, 8.60, -30.90 | None |  | 0x15591d |
| _space_restrictor_0001 | 148.44, 0.77, -232.42 | None |  | 0x156342 |
| _space_restrictor_0002 | 142.28, 0.70, -272.11 | None |  | 0x15656b |
| val_sacrifice_dialog_start_zone | 3.87, 1.17, -8.97 | None | cfg=scripts\val\val_sacrifice_dialog_start_zone.ltx | 0x15c967 |
| val_sacrifice_danger_zone | 13.31, 0.49, 14.74 | None | active=sr_danger; on_info={+val_sacrifice_victim_dead} nil | 0x15ca63 |
| val_sos_bs_zone | 97.18, 5.66, -11.04 | None | cfg=scripts\val\val_sos_bs_zone.ltx | 0x15cfa6 |
| val_watchtower1_restr | -49.02, 7.40, 8.31 | None |  | 0x15d5da |
| val_watchtower2_restr | 49.73, 7.68, 46.93 | None |  | 0x15d7b8 |
| val_watchtower3_restr | 49.68, 6.81, 4.22 | None |  | 0x15dafc |
| val_watchtower4_restr | 37.40, 6.16, -99.32 | None |  | 0x15de40 |
| val_watchtower5_restr | -6.46, 6.53, -92.61 | None |  | 0x15e184 |
| val_bs_zone | -35.17, -6.33, -19.99 | None |  | 0x15e960 |
| val_bs_switch_off_zone | -13.63, -1.65, -19.14 | None | active=sr_idle; on_actor_inside=nil %+val_bs_deactivate% | 0x15ea2b |
| val_chase_start_zone | 102.87, 3.27, -261.68 | None | active=sr_idle1; on_info={+val_raid_start} sr_idle2 | 0x15ec4d |
| val_raid_go1_zone | 157.11, 2.37, -268.33 | None | active=sr_idle@wait; on_info={+val_raid_start} sr_idle@check | 0x15f280 |
| val_raid_go2_zone | 120.54, 0.23, -240.07 | None | active=sr_idle@wait; on_info={+val_raid_start} sr_idle@check | 0x15f410 |
| val_raid_go3_zone | 103.31, 2.13, -261.35 | None | active=sr_idle@wait; on_info={+val_raid_start} sr_idle@check | 0x15f5d1 |
| val_lager_bandits_leader_company_restr | 40.59, 3.77, -58.03 | None | active=sr_idle; on_actor_inside=nil %+val_lager_bandits_show_nedostroyka_company +val_lager_bandits_show_leader_company% | 0x161af8 |
| val_lager_bandits_nedostroyka_company_restr | 35.17, -1.75, -18.38 | None | active=sr_idle; on_actor_inside=nil %+val_lager_bandits_show_nedostroyka_company% | 0x161d30 |
| val_lager_bandits_bodyguards_restrictor | 30.40, 5.80, -85.87 | None |  | 0x161eb3 |
| val_lager_bandits_borov_restrictor | 32.93, 5.71, -84.24 | None |  | 0x161f9a |
| val_lager_bandits_main_building_restrictor | 35.92, 0.38, -74.47 | None |  | 0x16207c |
| val_lager_bandits_main_side_restrictor | -13.45, 4.98, -77.46 | None |  | 0x16222a |
| val_lager_bandits_nedostroyka_restrictor | 40.47, 5.33, -43.01 | None |  | 0x162436 |
| val_lager_bandits_restrictor | 43.76, 5.00, -21.22 | None | active=sr_idle@check1; on_actor_inside=sr_idle@wait %+val_actor_on_bandits_base% | 0x16251e |
| val_escort_ambush_zone | 50.23, 0.10, -228.78 | None | active=sr_idle; on_actor_dist_le_nvis=25 \| nil %+val_escort_actor_at_ambush% | 0x16281a |
| val_escort_mutants_restr | 76.06, -0.01, -100.58 | None |  | 0x162932 |
| val_escort_start_zone | -182.85, 3.51, -192.25 | None | active=sr_idle; on_actor_inside=nil %+val_escort_begin% | 0x16349e |
| val_prisoner_window_zone | 51.69, 1.33, -59.38 | None |  | 0x167411 |
| val_prisoner_near_door_zone | 36.97, -2.50, -57.25 | None |  | 0x1674e9 |
| val_prisoner_cage_zone | 46.44, -1.62, -58.27 | None | active=sr_idle; on_info={!one_obj_in_zone(402)} nil %+val_prisoner_free% | 0x1675f5 |
| val_prisoner_jail_restr | 46.26, -1.63, -57.84 | None |  | 0x16784c |
| val_exit_tunnel_zone | -6.54, 3.81, -81.78 | 434 |  | 0x169fb5 |
| val_location_zone3 | 14.74, 10.68, -18.69 | 427 |  | 0x16a8f5 |
| val_location_zone2 | -44.83, 0.43, -545.06 | 430 |  | 0x16ac5d |
| val_pipe_zone | -70.36, -5.30, -19.94 | 431 |  | 0x16ad0f |
| val_actor_behind_gate_zone | -44.79, 2.29, -547.21 | None | active=sr_idle; on_actor_inside={+val_raid_start} nil %+val_actor_behind_gate% | 0x16b104 |
| val_bandits_weaponry_restr | 34.74, 2.26, -54.40 | None |  | 0x16b48a |
| val_rob_zone | -123.64, 3.41, -498.32 | None | active=sr_idle; on_actor_inside=nil %+val_rob_actor_enter% | 0x16b564 |
| val_farm_zone | -136.15, 0.17, -504.97 | 435 |  | 0x16b680 |
| val_rob_warn_zone | -122.99, 0.85, -511.39 | None |  | 0x16bb07 |
| val_rob_kill_zone | -136.23, 0.98, -507.15 | None | active=sr_idle1; on_info={+val_rob_buying} sr_idle2 | 0x16bc09 |
| val_x18_exit_restr | 121.48, -1.86, -255.84 | None | cfg=scripts\val\val_x18_exit_zone.ltx | 0x16cb09 |
| camp_fire_0001 | 127.29, 0.69, -244.81 | None |  | 0x16f0d1 |
| camp_fire_0000 | 35.39, -1.96, -56.88 | None |  | 0x16f36a |
| camp_fire_0002 | 46.55, 8.60, -30.90 | None |  | 0x16f603 |
| camp_fire_0003 | 148.45, 0.77, -232.41 | None |  | 0x16f89c |
| camp_fire_0004 | 142.26, 0.70, -272.12 | None |  | 0x16fb35 |
| camp_fire_0005 | -0.24, 0.63, 38.15 | None |  | 0x16fdce |
| camp_fire_0006 | 22.81, 5.66, 32.05 | None |  | 0x170067 |
| camp_fire_0007 | 16.87, 2.49, -38.00 | None |  | 0x170300 |
| camp_fire_0008 | 47.62, 1.56, -42.62 | None |  | 0x170599 |
| camp_fire_0009 | 46.83, 1.56, -54.55 | None |  | 0x170832 |
| camp_fire_0010 | 46.51, 5.08, -54.40 | None |  | 0x170acb |
| camp_fire_0011 | 34.90, 1.56, -31.47 | None |  | 0x170d64 |
| camp_fire_0012 | 36.71, 0.92, -76.84 | None |  | 0x170ffd |
| camp_fire_0013 | -4.63, 0.65, -69.02 | None |  | 0x171296 |
| camp_fire_0014 | 44.22, 8.47, -23.36 | None |  | 0x17152f |
| camp_fire_0015 | -135.85, 1.51, -520.87 | None |  | 0x1717c8 |
| camp_fire_0016 | 30.04, -2.39, 3.19 | None |  | 0x171a61 |
| camp_fire_0017 | -153.28, 1.49, -186.53 | None |  | 0x171cfa |
| val_space_restrictor | -29.52, -5.13, 7.89 | None | active=sr_idle; on_actor_inside=nil %+val_tunnel_talk_start% | 0x1782df |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
| chess_rest.trupik_skeleton_sr@448 space_restrictor | 50.31, -4.85, -389.87 | 944/237731 | scripts/chess_rest.script:448 |
| spawn_restrictor.bandit_krisyk_done_sr1@1299 space_restrictor | 36.03, 1.32, -51.59 | 1084/218650 | scripts/spawn_restrictor.script:1299 |
| spawn_restrictor.bandit_krisyk_done_sr2@1306 space_restrictor | 35.76, 1.32, -59.03 | 1084/218610 | scripts/spawn_restrictor.script:1306 |
| spawn_restrictor.bandit_krisyk_done_sr@1292 space_restrictor | 35.10, 1.32, -55.38 | 1084/217656 | scripts/spawn_restrictor.script:1292 |
| spawn_restrictor.bandit_v_dolg_sr@1241 space_restrictor | -10.27, 2.84, -178.50 | 872/161694 | scripts/spawn_restrictor.script:1241 |
| spawn_restrictor.borov_bottle2_sr1@1824 space_restrictor | 33.63, -2.92, 10.95 | 1025/215913 | scripts/spawn_restrictor.script:1824 |
| spawn_restrictor.borov_bottle_sr1@1558 space_restrictor | 121.97, 8.00, -74.87 | 979/326124 | scripts/spawn_restrictor.script:1558 |
| spawn_restrictor.borov_otboi_sr1@1567 space_restrictor | 29.87, 0.06, -47.46 | 1067/213816 | scripts/spawn_restrictor.script:1567 |
| spawn_restrictor.borov_target_sr1@1869 space_restrictor | 170.76, 0.15, -233.17 | 976/371434 | scripts/spawn_restrictor.script:1869 |
| spawn_restrictor.kontrik_zasada_sr1@1740 space_restrictor | 60.04, 0.05, -257.23 | 855/249026 | scripts/spawn_restrictor.script:1740 |
| spawn_restrictor.night_watch_baza_sr1@1769 space_restrictor | 31.74, 0.34, 4.67 | 1025/213002 | scripts/spawn_restrictor.script:1769 |
| spawn_restrictor.night_watch_komplex_sr1@1749 space_restrictor | 151.47, 5.83, -266.91 | 964/350627 | scripts/spawn_restrictor.script:1749 |
| spawn_restrictor.night_watch_zapravka_sr1@1759 space_restrictor | 104.90, 0.74, -11.34 | 982/300917 | scripts/spawn_restrictor.script:1759 |
| spawn_restrictor.stdt1_sr1@105 space_restrictor | 30.90, 7.03, -39.75 | 1045/210337 | scripts/spawn_restrictor.script:105 |
| spawn_restrictor.trofim_joke_sr1@1805 space_restrictor | 96.73, 2.35, -506.64 | 949/291167 | scripts/spawn_restrictor.script:1805 |
| spawn_restrictor.two_corpses_sr1@1911 space_restrictor | 162.61, 12.58, -364.81 | 938/362607 | scripts/spawn_restrictor.script:1911 |
| spawn_restrictor.val_heli_chingis_sr@1063 space_restrictor | 14.34, 1.96, -32.23 | 1050/190833 | scripts/spawn_restrictor.script:1063 |
