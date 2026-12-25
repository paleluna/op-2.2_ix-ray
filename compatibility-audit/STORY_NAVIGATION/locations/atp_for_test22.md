# atp_for_test22

Статическая карта, не инструкция телепорта. Координаты — authored center; проходимость и условия проверяются обычной игрой.

## Переходы

| Переход / packet | Центр XYZ | Цель graph / заявленное имя | Story ID | Silent |
|---|---|---|---:|---|
| level_changer_to_military 0x6dc8 | 448.470, -4.860, -25.460 | l07_military (L07_military) / -381.285, -14.034, 398.200 | 97091 | False |
| level_changer_na_kordon 0x6eab | -84.975, 3.270, -348.972 | l01_escape (L01_escape) / -93.500, 5.360, 251.740 | 97092 | False |
| level_changer_na_svalku 0xc21a | 432.329, 1.148, -325.919 | l05_bar (L05_Bar) / -5.520, -5.550, 353.280 | 97093 | False |
| atp_to_dead_city 0x134c6 | -240.764, 4.159, -5.484 | dead_city (dead_city) / 142.059, 1.227, -135.111 | 97112 | False |

## Задачи с привязкой / подсказкой

| Задача | ID | Основание | Источник |
|---|---|---|---|
| В осаде | kalinin_btr | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:603 |
| Вести от гонца | gonets_atp | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:581 |
| Друг человека | kalinin_dog | explicit authored target or giver | configs/gameplay/tasks_akill.xml:4423 |
| Ликвидация | kalinin_atp | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:560 |
| Маленькая диверсия | kalinin_diversya | explicit authored target or giver | configs/gameplay/tasks_akill.xml:3238 |
| Ночные рейды | kalinin_voen1 | explicit authored target or giver | configs/gameplay/tasks_akill.xml:822 |
| Перевозчик | kalinin_box | explicit authored target or giver | configs/gameplay/tasks_akill.xml:4699 |
| Поединок гигантов | ohota_gigant | explicit authored target or giver | configs/gameplay/tasks_akill.xml:887 |
| Поиск артефактов | vuxod_atp | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1043 |
| Противостояние | btr_ataka | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:624 |

## NPC: реальные места из all.spawn

| NPC / profile | XYZ | story ID | Packet |
|---|---|---:|---|
| atp_monolit1 / atp_monolit1 / sim_monolith_regular | 169.91, -7.06, -21.02 | None | 0x46e9 |
| atp_monolit2 / atp_monolit2 / sim_monolith_regular | 169.91, -7.06, -21.02 | None | 0x488d |
| atp_monolit3 / atp_monolit3 / sim_monolith_specnaz | 169.91, -7.06, -21.02 | None | 0x4a41 |
| atp_monolit4 / atp_monolit4 / sim_monolith_specnaz | 169.91, -7.06, -21.02 | None | 0x4c26 |
| atp_monolit5 / atp_monolit5 / sim_monolith_specnaz | 169.91, -7.06, -21.02 | None | 0x4dfc |
| atp_monolit6 / atp_monolit6 / sim_monolith_specnaz | 169.91, -7.06, -21.02 | None | 0x4feb |
| atp_monolit7 / atp_monolit7 / sim_monolith_specnaz | 169.91, -7.06, -21.02 | None | 0x51c1 |
| atp_monolit8 / atp_monolit8 / sim_monolith_master | 169.91, -7.06, -21.02 | None | 0x5397 |
| atp_monolit9 / atp_monolit9 / sim_monolith_master | 169.91, -7.06, -21.02 | None | 0x556c |
| atp_monolit10 / atp_monolit10 / sim_monolith_master | 169.91, -7.06, -21.02 | None | 0x5741 |
| atp_monolit11 / atp_monolit11 / sim_monolith_master | 159.83, -7.16, 14.14 | None | 0x5919 |
| atp_monolit12 / atp_monolit12 / sim_monolith_master | 159.83, -7.16, 14.14 | None | 0x5af1 |
| atp_monolit13 / atp_monolit13 / sim_monolith_master | 159.83, -7.16, 14.14 | None | 0x5cc9 |
| atp_monolit14 / atp_monolit14 / sim_monolith_master | 159.83, -7.16, 14.14 | None | 0x5ea1 |
| atp_monolit15 / atp_monolit15 / sim_monolith_master | 159.83, -7.16, 14.14 | None | 0x6079 |
| atp_monolit16 / atp_monolit16 / sim_monolith_master | 159.83, -7.16, 14.14 | None | 0x6251 |
| atp_monolit17 / atp_monolit17 / sim_monolith_master | 159.83, -7.16, 14.14 | None | 0x6429 |
| atp_monolit18 / atp_monolit18 / sim_monolith_master | 159.83, -7.16, 14.14 | None | 0x6601 |
| atp_monolit19 / atp_monolit19 / sim_monolith_master | 159.83, -7.16, 14.14 | None | 0x67d9 |
| atp_monolit20 / atp_monolit20 / sim_monolith_master | 159.83, -7.16, 14.14 | None | 0x69b1 |
| Шныра / atp_bandit_shnura / atp_bandit_shnura | 167.48, -7.06, -26.03 | None | 0x712b |
| atp_ataker_bandit1 / atp_ataker_bandit1 / atp_ataker_bandit1 | -85.50, -6.12, 76.36 | None | 0x72e8 |
| atp_ataker_bandit2 / atp_ataker_bandit2 / atp_ataker_bandit2 | -94.08, -6.11, 73.40 | None | 0x74fc |
| atp_ataker_bandit3 / atp_ataker_bandit3 / atp_ataker_bandit3 | -94.08, -6.11, 73.40 | None | 0x7720 |
| atp_ataker_bandit4 / atp_ataker_bandit4 / atp_ataker_bandit4 | -130.62, -4.21, 38.85 | None | 0x7943 |
| atp_ataker_bandit5 / atp_ataker_bandit5 / atp_ataker_bandit5 | -155.39, -3.82, 36.48 | None | 0x7b57 |
| atp_ataker_bandit6 / atp_ataker_bandit6 / atp_ataker_bandit6 | -184.77, -2.41, 35.07 | None | 0x7d84 |
| atp_ataker_bandit7 / atp_ataker_bandit7 / atp_ataker_bandit7 | -194.48, -0.36, 37.12 | None | 0x7f98 |
| atp_ataker_bandit8 / atp_ataker_bandit8 / atp_ataker_bandit8 | -87.20, -3.22, 169.81 | None | 0x81bc |
| atp_ataker_bandit9 / atp_ataker_bandit9 / atp_ataker_bandit9 | -74.58, -2.70, 190.56 | None | 0x83df |
| atp_ataker_bandit10 / atp_ataker_bandit10 / atp_ataker_bandit10 | -59.03, -3.05, 203.55 | None | 0x85f3 |
| atp_ataker_bandit11 / atp_ataker_bandit11 / atp_ataker_bandit11 | -57.52, -2.50, 209.41 | None | 0x8824 |
| atp_ataker_bandit12 / atp_ataker_bandit12 / atp_ataker_bandit12 | -61.23, -0.64, 226.15 | None | 0x8a3c |
| atp_ataker_bandit13 / atp_ataker_bandit13 / atp_ataker_bandit13 | -79.06, -0.42, 241.07 | None | 0x8c54 |
| atp_ataker_bandit14 / atp_ataker_bandit14 / atp_ataker_bandit14 | -71.09, -3.73, 157.46 | None | 0x8e6c |
| atp_ataker_bandit15 / atp_ataker_bandit15 / atp_ataker_bandit15 | -71.21, -4.01, 140.76 | None | 0x9084 |
| atp_ataker_bandit16 / atp_ataker_bandit16 / atp_ataker_bandit16 | -61.23, -0.64, 226.15 | None | 0x929c |
| atp_ataker_bandit17 / atp_ataker_bandit17 / atp_ataker_bandit17 | -71.29, -4.50, 122.82 | None | 0x94b4 |
| atp_ataker_bandit18 / atp_ataker_bandit18 / atp_ataker_bandit18 | -55.56, -6.12, 74.07 | None | 0x96cc |
| atp_ataker_bandit19 / atp_ataker_bandit19 / atp_ataker_bandit19 | -66.06, -6.12, 69.71 | None | 0x98e4 |
| atp_ataker_bandit20 / atp_ataker_bandit20 / atp_ataker_bandit20 | -65.80, -0.18, 249.68 | None | 0x9afc |
| atp_ataker_bandit21 / atp_ataker_bandit21 / atp_ataker_bandit21 | -28.10, -1.60, 224.08 | None | 0x9d14 |
| atp_ataker_bandit22 / atp_ataker_bandit22 / atp_ataker_bandit22 | -39.45, -0.95, 210.15 | None | 0x9f2c |
| atp_ataker_bandit23 / atp_ataker_bandit23 / atp_ataker_bandit23 | 176.41, -7.06, -25.91 | None | 0xa144 |
| atp_ataker_bandit24 / atp_ataker_bandit24 / atp_ataker_bandit24 | 176.41, -7.06, -25.91 | None | 0xa35d |
| Калинин / atp_kalinin / atp_kalinin | -175.03, 3.58, 225.10 | 9971 | 0xa576 |
| atp_brigada1 / atp_brigada1 / sim_atp_brigada_master | -178.88, 3.81, 233.37 | None | 0xa995 |
| atp_brigada2 / atp_brigada2 / sim_atp_brigada_veteran | -184.22, 4.42, 232.67 | None | 0xab05 |
| atp_brigada3 / atp_brigada3 / atp_brigada3 | 418.95, 2.90, -360.00 | None | 0xac76 |
| atp_brigada5 / atp_brigada5 / sim_atp_brigada_regular | -190.82, 5.25, 228.44 | None | 0xade7 |
| atp_brigada6 / atp_brigada6 / sim_atp_brigada_regular | -183.03, 4.46, 224.72 | None | 0xaf58 |
| atp_brigada4 / atp_brigada4 / sim_atp_brigada_master | -183.21, 3.97, 245.19 | None | 0xb28b |
| Гонец / atp_gonets / atp_gonets | 432.62, -4.89, -54.27 | None | 0xb3fb |
| Прощайсолянкин / arhara_atp_voyka / arhara_atp_voyka | -198.44, 0.95, 339.79 | None | 0xb660 |
| atp_soldat_attakker1 / atp_soldat_attakker1 / atp_soldat_attakker1 | -82.37, -0.15, 293.60 | None | 0xb8ac |
| atp_soldat_attakker2 / atp_soldat_attakker2 / atp_soldat_attakker2 | -78.73, -0.07, 276.54 | None | 0xba93 |
| atp_soldat_attakker3 / atp_soldat_attakker3 / atp_soldat_attakker3 | -87.47, 1.40, 311.62 | None | 0xbc7a |
| atp_soldat_attakker4 / atp_soldat_attakker4 / atp_soldat_attakker4 | -104.50, 2.81, 325.28 | None | 0xbe5a |
| atp_soldat_attakker5 / atp_soldat_attakker5 / atp_soldat_attakker5 | -111.63, 3.04, 332.55 | None | 0xc03a |
| atp_bandit1 / atp_bandit1 / sim_atp_bandit_novice | 91.66, -6.56, -16.51 | None | 0xc329 |
| atp_bandit2 / atp_bandit2 / sim_atp_bandit_regular | 119.59, -6.96, 10.94 | None | 0xc47b |
| atp_bandit3 / atp_bandit3 / sim_atp_bandit_regular | 109.15, -6.71, -26.33 | None | 0xc5de |
| atp_bandit4 / atp_bandit4 / sim_atp_bandit_veteran | 97.11, -6.70, -68.32 | None | 0xc740 |
| atp_bandit5 / atp_bandit5 / sim_atp_bandit_veteran | 167.06, -7.06, -21.65 | None | 0xc893 |
| atp_bandit6 / atp_bandit6 / sim_atp_bandit_veteran | 178.58, -7.13, -2.20 | None | 0xc9ff |
| atp_bandit7 / atp_bandit7 / sim_atp_bandit_master | 99.43, -7.12, -34.21 | None | 0xcb52 |
| atp_bandit8 / atp_bandit8 / sim_atp_bandit_master | 104.49, -7.16, -15.05 | None | 0xcca4 |
| atp_bandit9 / atp_bandit9 / sim_atp_bandit_master | 101.91, -7.16, -11.44 | None | 0xcdf6 |
| atp_bandit10 / atp_bandit10 / sim_atp_bandit_master | 112.77, -2.31, -5.00 | None | 0xcf48 |
| atp_bandit11 / atp_bandit11 / sim_atp_bandit_master | 123.41, -7.16, 4.56 | None | 0xd09b |
| atp_bandit12 / atp_bandit12 / sim_atp_bandit_master | 111.65, -7.16, -18.54 | None | 0xd1ee |
| atp_bandit13 / atp_bandit13 / sim_atp_bandit_master | 96.51, -7.09, -32.50 | None | 0xd341 |
| atp_bandit14 / atp_bandit14 / sim_atp_bandit_master | 120.94, -7.16, -78.03 | None | 0xd494 |
| atp_bandit15 / atp_bandit15 / sim_atp_bandit_master | 126.44, -7.16, -68.86 | None | 0xd5e7 |
| atp_bandit16 / atp_bandit16 / sim_atp_bandit_master | 168.29, -7.16, -43.18 | None | 0xd73a |
| atp_bandit17 / atp_bandit17 / sim_atp_bandit_master | 142.80, -6.89, -26.84 | None | 0xdb3c |
| atp_bandit18 / atp_bandit18 / sim_atp_bandit_master | 144.70, -7.16, 7.53 | None | 0xdc8f |
| atp_bandit19 / atp_bandit19 / sim_atp_bandit_master | 154.77, -7.16, 17.35 | None | 0xdde2 |
| atp_bandit20 / atp_bandit20 / sim_atp_bandit_master | 174.55, -7.06, -11.74 | None | 0xdf35 |
| atp_bandit21 / atp_bandit21 / sim_atp_bandit_master | 184.16, -7.22, -7.85 | None | 0xe088 |
| atp_bandit22 / atp_bandit22 / sim_atp_bandit_master | 163.14, -7.16, -7.99 | None | 0xe1db |
| atp_bandit23 / atp_bandit23 / sim_atp_bandit_master | 113.14, -7.16, -15.62 | None | 0xe32e |
| atp_bandit24 / atp_bandit24 / sim_atp_bandit_master | 138.20, -7.15, -20.44 | None | 0xe481 |
| Седой / atp_mobil_torgovetz / atp_mobil_torgovetz | 202.47, -7.84, -18.58 | 9993 | 0xf262 |
| Федя Ловиглюк / atp_trupak_disk / esc_trupak_antenna | 320.63, -5.96, -293.89 | None | 0xf656 |
| atp_presled_last1 / atp_presled_last1 / bunker_last1 | 17.89, -1.61, -369.32 | None | 0x12908 |
| atp_presled_last2 / atp_presled_last2 / bunker_last1 | 17.89, -1.61, -369.32 | None | 0x12b0b |
| atp_presled_last3 / atp_presled_last3 / bunker_last1 | 17.89, -1.61, -369.32 | None | 0x12d0e |
| atp_presled_last4 / atp_presled_last4 / dcity_last_vhod_3 | -31.78, -4.62, -366.81 | None | 0x12f11 |
| atp_presled_last5 / atp_presled_last5 / dcity_last_vhod_4 | -31.78, -4.62, -366.81 | None | 0x130fd |
| atp_presled_last6 / atp_presled_last6 / dcity_last_vhod_3 | -31.78, -4.62, -366.81 | None | 0x132da |

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|
| atp_campfire1_restr | 140.79, -7.19, -10.49 | None |  | 0x138d7 |
| atp_btr_ataka_restrictor | -174.98, 3.54, 226.38 | 97118 | cfg=scripts\atp\atp_btr_ataka_restrictor.ltx | 0x139aa |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
| kalinin_box.kalinin_box_start@27 space_restrictor | -207.03, 4.06, 204.29 | 2799/76497 | scripts/akill/kalinin_box.script:27 |
| spawn_restrictor.atp_dcity_pobeg_sr@2222 space_restrictor | -6.32, -2.17, -366.77 | 2813/369050 | scripts/spawn_restrictor.script:2222 |
| spawn_restrictor.atp_torgovetz_sms_sr@2216 space_restrictor | 148.23, -7.10, -6.52 | 2832/590075 | scripts/spawn_restrictor.script:2216 |
| spawn_restrictor.atp_trupak_spawn_sr@522 space_restrictor | 319.48, -5.89, -294.06 | 2847/833281 | scripts/spawn_restrictor.script:522 |
| spawn_restrictor.bandit_disk_sr@510 space_restrictor | 322.37, -5.99, -293.94 | 2847/838295 | scripts/spawn_restrictor.script:510 |
| spawn_restrictor.bandit_shnura_spawn@533 space_restrictor | 174.59, -7.06, -8.78 | 2835/626324 | scripts/spawn_restrictor.script:533 |
