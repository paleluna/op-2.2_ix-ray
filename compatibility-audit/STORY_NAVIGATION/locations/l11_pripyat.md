# l11_pripyat

Статическая карта, не инструкция телепорта. Координаты — authored center; проходимость и условия проверяются обычной игрой.

## Переходы

| Переход / packet | Центр XYZ | Цель graph / заявленное имя | Story ID | Silent |
|---|---|---|---:|---|
| pripyat_lost_village 0x28b12d | -117.590, 0.620, 239.020 | lost_village (lost_village) / 49.356, 4.228, 94.202 | 97100 | False |
| exit_to_stancia_01 0x2a95c9 | 30.928, -0.681, 456.910 | l12_stancia (L12_Stancia) / 919.540, -0.100, -379.530 | 832 | False |
| exit_to_radar_01 0x2a96ff | 13.294, -2.391, -297.291 | l10_radar (l10_radar) / 390.460, -34.820, 137.980 | 833 | False |

## Задачи с привязкой / подсказкой

| Задача | ID | Основание | Источник |
|---|---|---|---|
| "Гуманный" способ | ohota_himera | explicit authored target or giver | configs/gameplay/tasks_akill.xml:1873 |
| "Изумрудная медуза" | strelok_pda2 | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:166 |
| "Рубиновая батарейка" | doktor_teleport_11 | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:404 |
| "Рубиновая плёнка" | doktor_teleport_12 | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:425 |
| "Рубиновая пружина" | doktor_teleport_10 | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:384 |
| Безопасный маршрут | volna_burbon | explicit authored target or giver | configs/gameplay/tasks_akill.xml:5840 |
| Встретиться с группой сталкеров | pripyat_task_1 | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:2799 |
| Генераторы помех | doctor_pomehi | explicit authored target or giver | configs/gameplay/tasks_akill.xml:2708 |
| Дружок Доктора | doctor_drug | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:189 |
| Журналистское расследование | journalist_investigation | explicit authored target or giver | configs/gameplay/tasks_oksana579.xml:697 |
| КПК Стрелка | strelok_pda | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:145 |
| Медальон Доктора | arhara_doctor | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:178 |
| Найти вход в Саркофаг на ЧАЭС | rad_get_to_aes | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:2763 |
| Последний тайник Стрелка | strelok_taynik_pda7 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:1742 |
| Почтовый роман | dock_correspondence | explicit authored target or giver | configs/gameplay/tasks_oksana579.xml:68 |
| Противоядие | grom_poison | explicit authored target or giver | configs/gameplay/tasks_akill.xml:1940 |
| Рецепт "Живого сердца" | about_life_heart | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:70 |
| Спасение | doktor_lekar1 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:1570 |
| Тайник на Припяти. | cit_doctor_task | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1946 |
| Тайник Стрелка | strelok_taynik_pda1 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:1602 |
| Тайник Стрелка | strelok_taynik_pda3 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:1662 |
| Тайник Стрелка | strelok_taynik_pda30 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:1642 |
| Тайник Стрелка | strelok_taynik_pda4 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:1682 |
| Тайник Стрелка | strelok_taynik_pda5 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:1702 |
| Тайник Стрелка | strelok_taynik_pda6 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:1722 |
| Тайники Стрелка | strelok_taynik_pda2 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:1622 |
| Хрупкий союз | volna_union | explicit authored target or giver | configs/gameplay/tasks_akill.xml:2396 |

## NPC: реальные места из all.spawn

| NPC / profile | XYZ | story ID | Packet |
|---|---|---:|---|
| prip_mono_after_mina1 / prip_mono_after_mina1 / atp_monolit1 | 133.74, -0.93, -26.35 | None | 0x286725 |
| prip_mono_after_mina2 / prip_mono_after_mina2 / atp_monolit6 | 133.74, -0.93, -26.35 | None | 0x286931 |
| prip_mono_after_mina3 / prip_mono_after_mina3 / atp_monolit9 | 133.74, -0.93, -26.35 | None | 0x286b3d |
| prip_mono_after_mina4 / prip_mono_after_mina4 / atp_monolit9 | 133.74, -0.93, -26.35 | None | 0x286d46 |
| Корн / prip_radist2_ozhil / radist_after | 136.17, 3.94, -46.24 | None | 0x286f4f |
| Клык / pripyt_kluk / pripyt_kluk | 17.71, -2.17, -246.92 | 19025 | 0x2870fe |
| prip_sadik_mono_camp1 / prip_sadik_mono_camp1 / atp_monolit1 | 124.79, -2.40, -47.10 | None | 0x287618 |
| prip_sadik_mono_camp2 / prip_sadik_mono_camp2 / atp_monolit4 | 124.79, -2.40, -47.10 | None | 0x28783a |
| prip_sadik_mono_camp3 / prip_sadik_mono_camp3 / atp_monolit8 | 124.79, -2.40, -47.10 | None | 0x287a5c |
| sadik_mono_valker1 / sadik_mono_valker1 / atp_monolit8 | 141.72, 1.60, -28.38 | None | 0x287c7b |
| sadik_mono_valker2 / sadik_mono_valker2 / generators_monolit1_vushka1 | 141.72, 1.60, -28.38 | None | 0x287e7e |
| sadik_mono_valker3 / sadik_mono_valker3 / generators_monolit1_vushka1 | 141.72, 1.60, -28.38 | None | 0x2880cf |
| sadik1_mono_valker4 / sadik1_mono_valker4 / generators_monolit1_vushka1 | 107.19, -0.93, -28.24 | None | 0x2882fa |
| sadik1_mono_valker5 / sadik1_mono_valker5 / atp_monolit1 | 107.19, -0.93, -28.24 | None | 0x288512 |
| Корн / radist_after / radist_after | 17.17, -2.07, -241.51 | 19024 | 0x2889c4 |
| Доктор / prip_dok_arh / prip_dok_arh | -25.09, 0.02, 196.56 | 9994 | 0x28aaf2 |
| rabi_mono1 / rabi_mono1 / sim_monolith_specnaz | 193.56, -2.00, 213.77 | None | 0x28b240 |
| rabi_mono2 / rabi_mono2 / sim_monolith_specnaz | 193.56, -2.00, 213.77 | None | 0x28b3e5 |
| rabi_mono3 / rabi_mono3 / sim_monolith_specnaz | 193.56, -2.00, 213.77 | None | 0x28b58a |
| Рабинович / rabi / rabi | 189.58, 2.80, 196.67 | None | 0x28b72f |
| sniper_rabi / sniper_rabi / boev_sniper1 | 191.07, -2.00, 190.80 | None | 0x28b8b8 |
| pri_stadium_help_stalker1 / pri_stadium_help_stalker1 / rad_stalker_veteran | 30.33, 1.30, 358.51 | None | 0x29266d |
| pri_stadium_help_stalker2 / pri_stadium_help_stalker2 / rad_stalker_veteran | 49.48, 0.56, 347.76 | None | 0x29282d |
| pri_corner_monolith2 / pri_corner_monolith2 / pri_monolith_specnaz | 45.52, -1.73, 36.38 | None | 0x2929ec |
| pri_corner_monolith3 / pri_corner_monolith3 / pri_monolith_specnaz | 38.69, -1.73, 37.90 | None | 0x292b95 |
| pri_corner_monolith1 / pri_corner_monolith1 / pri_monolith_specnaz | 45.60, -1.73, 31.41 | 809 | 0x292d40 |
| pri_sideway_left_kamp_monolith1 / pri_sideway_left_kamp_monolith1 / pri_monolith_regular | -41.58, -2.22, -85.96 | None | 0x29361c |
| pri_sideway_left_kamp_monolith2 / pri_sideway_left_kamp_monolith2 / pri_monolith_regular | -39.39, -2.22, -82.85 | None | 0x293832 |
| pri_sideway_left_kamp_monolith3 / pri_sideway_left_kamp_monolith3 / pri_monolith_regular | -35.78, -2.22, -87.06 | None | 0x293a48 |
| pri_sideway_left_kamp_monolith4 / pri_sideway_left_kamp_monolith4 / pri_monolith_regular | -38.15, -2.21, -89.07 | None | 0x293c5e |
| pri_followers_stalker3 / pri_followers_stalker3 / pri_followers | 19.61, -2.39, -277.91 | None | 0x293f55 |
| pri_followers_stalker2 / pri_followers_stalker2 / pri_followers | 22.43, -2.39, -274.78 | None | 0x2940cf |
| pri_followers_stalker1 / pri_followers_stalker1 / pri_followers | 21.05, -2.39, -275.22 | None | 0x294249 |
| pri_followers_leader / pri_followers_leader / pri_followers | 23.13, -2.39, -277.95 | 806 | 0x2943c3 |
| pri_followers_bomber / pri_followers_bomber / pri_followers | 20.06, -2.39, -276.10 | None | 0x2948a0 |
| pri_stadium_sniper1 / pri_stadium_sniper1 / pri_monolith_exo | -6.95, 8.19, 422.91 | None | 0x29814b |
| pri_stadium_sniper2 / pri_stadium_sniper2 / pri_monolith_exo | 31.48, 6.85, 417.97 | None | 0x298352 |
| pri_stadium_sniper3 / pri_stadium_sniper3 / pri_monolith_exo | 69.79, 8.19, 422.53 | None | 0x298559 |
| pri_monolith_28 / pri_monolith_28 / pri_monolith_regular | -7.19, 2.78, 203.18 | None | 0x29908f |
| pri_monolith_29 / pri_monolith_29 / pri_monolith_regular | -5.41, 2.96, 197.90 | None | 0x299207 |
| pri_monolith_30 / pri_monolith_30 / pri_monolith_regular | -0.16, 3.41, 197.37 | None | 0x29937f |
| pri_monolith_31 / pri_monolith_31 / pri_monolith_regular | 4.12, 3.76, 201.79 | None | 0x2994f7 |
| pri_monolith_32 / pri_monolith_32 / pri_monolith_regular | -0.06, 3.41, 207.17 | None | 0x29966f |
| pri_monolith_33 / pri_monolith_33 / pri_monolith_regular | -4.18, 3.05, 207.98 | None | 0x2997e7 |
| Харон / pri_monolith_leader / pri_monolith_leader | -4.00, -5.15, 189.13 | 828 | 0x299ab8 |
| pri_monolith_roof3 / pri_monolith_roof3 / pri_monolith_exo | 107.68, 24.25, 111.10 | None | 0x299c30 |
| pri_monolith_roof1 / pri_monolith_roof1 / pri_monolith_specnaz | -76.96, 15.46, 146.20 | None | 0x29a744 |
| pri_monolith_01 / pri_monolith_01 / pri_monolith_specnaz | 4.98, -0.65, 150.14 | None | 0x29ab40 |
| pri_monolith_02 / pri_monolith_02 / pri_monolith_specnaz | 66.08, -0.00, 114.20 | None | 0x29acba |
| pri_monolith_03_sniper / pri_monolith_03_sniper / pri_monolith_specnaz | 32.28, -2.22, 48.24 | None | 0x29ae34 |
| pri_monolith_04 / pri_monolith_04 / pri_monolith_specnaz | -5.64, -2.22, 54.10 | None | 0x29afb5 |
| pri_monolith_08 / pri_monolith_08 / pri_monolith_specnaz | -41.85, 1.14, 171.99 | None | 0x29b12f |
| pri_monolith_07 / pri_monolith_07 / pri_monolith_specnaz | -79.97, -0.55, 240.15 | None | 0x29b2a9 |
| pri_monolith_06 / pri_monolith_06 / pri_monolith_specnaz | 42.77, -0.58, 241.26 | None | 0x29b423 |
| pri_monolith_05 / pri_monolith_05 / pri_monolith_specnaz | 78.51, -0.68, 100.25 | None | 0x29b59d |
| pri_monolith_09 / pri_monolith_09 / pri_monolith_specnaz | 40.66, -2.39, 64.18 | None | 0x29b717 |
| pri_monolith_10 / pri_monolith_10 / pri_monolith_specnaz | -47.00, -2.39, 70.04 | None | 0x29b891 |
| pri_monolith_11 / pri_monolith_11 / pri_monolith_specnaz | -13.35, -0.00, 160.36 | None | 0x29ba0b |
| pri_monolith_12 / pri_monolith_12 / pri_monolith_specnaz | -14.75, -0.00, 160.57 | None | 0x29bb85 |
| pri_monolith_13 / pri_monolith_13 / pri_monolith_specnaz | -15.49, -0.00, 159.80 | None | 0x29bcff |
| pri_monolith_14 / pri_monolith_14 / pri_monolith_specnaz | -46.91, -2.39, 68.61 | None | 0x29be79 |
| pri_monolith_15 / pri_monolith_15 / pri_monolith_specnaz | 27.79, -0.00, 175.55 | None | 0x29bff3 |
| pri_monolith_16 / pri_monolith_16 / pri_monolith_specnaz | 28.93, -0.00, 175.59 | None | 0x29c16d |
| pri_monolith_17 / pri_monolith_17 / pri_monolith_specnaz | 30.01, -0.00, 175.64 | None | 0x29c2e7 |
| pri_monolith_18 / pri_monolith_18 / pri_monolith_specnaz | -52.10, -0.00, 138.13 | None | 0x29c461 |
| pri_monolith_19 / pri_monolith_19 / pri_monolith_specnaz | -52.06, -0.00, 139.58 | None | 0x29c5db |
| pri_monolith_20 / pri_monolith_20 / pri_monolith_specnaz | -51.55, -0.00, 141.09 | None | 0x29c755 |
| pri_monolith_21 / pri_monolith_21 / pri_monolith_specnaz | 67.07, -0.00, 114.60 | None | 0x29c8cf |
| pri_monolith_22 / pri_monolith_22 / pri_monolith_exo | -20.14, -0.00, 216.87 | None | 0x29ca49 |
| pri_monolith_23 / pri_monolith_23 / pri_monolith_exo | 12.66, -1.73, 55.12 | None | 0x29cbba |
| pri_monolith_24 / pri_monolith_24 / pri_monolith_exo | -21.00, -0.00, 215.85 | None | 0x29cd2b |
| pri_monolith_25 / pri_monolith_25 / pri_monolith_exo | -19.35, -0.00, 214.58 | None | 0x29ce9c |
| pri_monolith_26 / pri_monolith_26 / pri_monolith_exo | -22.83, -0.00, 207.71 | None | 0x29d00d |
| pri_monolith_27 / pri_monolith_27 / pri_monolith_exo | -22.82, 0.14, 206.09 | None | 0x29d17e |
| pri_monolith_balcony_sniper1 / pri_monolith_balcony_sniper1 / pri_monolith_specnaz | 25.21, 5.42, 153.30 | None | 0x29d468 |
| pri_monolith_balcony_sniper2 / pri_monolith_balcony_sniper2 / pri_monolith_specnaz | -20.98, 5.42, 153.38 | None | 0x29d663 |
| pri_monolith_roof2 / pri_monolith_roof2 / pri_monolith_specnaz | 71.28, 7.32, 205.18 | None | 0x29d85e |
| pri_wave1_monolith1_rsniper1 / pri_wave1_monolith1_rsniper1 / pri_monolith_ambush_specnaz | -17.17, 12.14, -174.66 | 808 | 0x29ddb6 |
| pri_wave1_monolith2_free1 / pri_wave1_monolith2_free1 / pri_monolith_ambush | 40.51, -2.26, -188.96 | None | 0x29df3f |
| pri_wave1_monolith3_free2 / pri_wave1_monolith3_free2 / pri_monolith_ambush | 30.01, -2.32, -180.61 | None | 0x29e0cb |
| pri_wave2_monolith1_rsniper1 / pri_wave2_monolith1_rsniper1 / pri_monolith_ambush_exo | -18.02, 15.57, -156.80 | None | 0x29e8c5 |
| pri_wave2_monolith2_wsniper1 / pri_wave2_monolith2_wsniper1 / pri_monolith_ambush | -15.58, 2.96, -170.34 | None | 0x29ea47 |
| pri_wave2_monolith4_wsniper2 / pri_wave2_monolith4_wsniper2 / pri_monolith_ambush | 35.24, 9.33, -159.14 | None | 0x29ebc8 |
| pri_wave2_monolith3_rsniper2 / pri_wave2_monolith3_rsniper2 / pri_monolith_ambush_specnaz | 42.79, 19.24, -155.51 | None | 0x29ed47 |
| pri_wave4_monolith5_free2 / pri_wave4_monolith5_free2 / pri_monolith_ambush_specnaz | -44.96, -2.18, -95.31 | None | 0x29f36c |
| pri_wave4_monolith5_free3 / pri_wave4_monolith5_free3 / pri_monolith_ambush_specnaz | -47.63, -2.17, -95.88 | None | 0x29f4f2 |
| pri_wave4_monolith1_rsniper1 / pri_wave4_monolith1_rsniper1 / pri_monolith_ambush_exo | -18.15, 15.57, -100.08 | None | 0x29f867 |
| pri_wave4_monolith2_wsniper1 / pri_wave4_monolith2_wsniper1 / pri_monolith_ambush_specnaz | -14.79, 6.15, -105.67 | None | 0x29f9e9 |
| pri_wave4_monolith3_rsniper2 / pri_wave4_monolith3_rsniper2 / pri_monolith_ambush_exo | 41.79, 19.94, -96.56 | None | 0x29fc42 |
| pri_wave4_monolith4_wsniper2 / pri_wave4_monolith4_wsniper2 / pri_monolith_ambush | 34.97, 9.33, -88.25 | None | 0x29fe94 |
| pri_wave4_monolith5_free1 / pri_wave4_monolith5_free1 / pri_monolith_ambush_specnaz | -13.77, -2.15, -75.50 | 821 | 0x2a02a1 |
| pri_wave5_monolith3_free3 / pri_wave5_monolith3_free3 / pri_monolith_ambush_exo | 34.72, -2.39, -59.62 | None | 0x2a0542 |
| pri_wave5_monolith4_free4 / pri_wave5_monolith4_free4 / pri_monolith_ambush | 35.42, -2.25, -75.62 | None | 0x2a06dd |
| pri_wave5_monolith1_free1 / pri_wave5_monolith1_free1 / pri_monolith_ambush_exo | -20.26, -2.28, -74.22 | None | 0x2a0875 |
| pri_wave5_monolith2_free2 / pri_wave5_monolith2_free2 / pri_monolith_ambush_specnaz | 30.16, -2.39, -58.09 | None | 0x2a0a10 |
| pri_wave6_monolith1_rsniper1 / pri_wave6_monolith1_rsniper1 / pri_monolith_ambush_exo | 104.21, 3.95, -44.03 | None | 0x2a1163 |
| pri_wave6_monolith2_wsniper1 / pri_wave6_monolith2_wsniper1 / pri_monolith_ambush_specnaz | 102.89, 3.95, -28.69 | None | 0x2a12f5 |
| pri_wave7_monolith1 / pri_wave7_monolith1 / pri_monolith_specnaz | 93.62, -7.28, 10.28 | None | 0x2a17c3 |
| pri_wave7_monolith2 / pri_wave7_monolith2 / pri_monolith_specnaz | 99.00, -7.39, 16.13 | None | 0x2a193e |
| pri_wave7_monolith3 / pri_wave7_monolith3 / pri_monolith_specnaz | 94.39, -7.39, 28.69 | None | 0x2a1ab7 |
| pri_wave7_monolith4 / pri_wave7_monolith4 / pri_monolith_specnaz | 90.44, -7.39, 26.88 | None | 0x2a1c30 |
| pri_wave7_monolith5 / pri_wave7_monolith5 / pri_monolith_specnaz | 99.22, -7.39, 15.22 | None | 0x2a1da9 |
| pri_monolith_camper_n_1 / pri_monolith_camper_n_1 / pri_monolith_exo | 107.85, -0.68, 102.60 | None | 0x2a50c8 |
| pri_stalker / pri_stalker / pri_monolith_specnaz | 107.11, -2.39, 70.69 | None | 0x2a53f7 |
| pri_stalker_n_2 / pri_stalker_n_2 / pri_monolith_specnaz | 188.93, 28.47, 142.17 | None | 0x2a5ea9 |
| pri_stalker_n_2_0000 / pri_stalker_n_2_0000 / pri_monolith_specnaz | 189.59, 15.53, 99.37 | None | 0x2a6216 |
| pri_monolith_roof3_0000 / pri_monolith_roof3_0000 / pri_monolith_exo | 181.22, 24.93, 377.96 | None | 0x2a6585 |
| pri_monolith_roof3_0001 / pri_monolith_roof3_0001 / pri_monolith_exo | -112.66, 24.98, 356.93 | None | 0x2a68f5 |
| pri_stalker_n_2_0001 / pri_stalker_n_2_0001 / pri_monolith_specnaz | 163.07, 20.65, 273.03 | None | 0x2a6c65 |
| pri_stalker_n_2_0002 / pri_stalker_n_2_0002 / pri_monolith_specnaz | 176.26, -2.22, 142.27 | None | 0x2a6fd7 |
| pri_stalker_n_2_0003 / pri_stalker_n_2_0003 / pri_monolith_specnaz | 172.25, -2.20, 175.86 | None | 0x2a7336 |
| pri_stalker_n_2_0004 / pri_stalker_n_2_0004 / pri_monolith_specnaz | 172.01, -2.20, 231.93 | None | 0x2a7695 |
| pri_stalker_n_2_0005 / pri_stalker_n_2_0005 / pri_monolith_specnaz | 188.53, -2.20, 227.71 | None | 0x2a79f4 |
| pri_stalker_n_2_0006 / pri_stalker_n_2_0006 / pri_monolith_specnaz | 97.99, -0.63, 251.32 | None | 0x2a9837 |
| Доктор / doktor / doktor | -88.95, -0.58, 269.51 | 9502 | 0x2b26c6 |
| Бурбон / pri_burbon / pri_burbon | 103.34, 4.00, 111.60 | 30177 | 0x2b3eae |

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|
| radist_pogib_sadik_restrictor | 84.61, -2.22, -26.66 | None | active=sr_idle; on_info={+radist_pogib} sr_idle@time | 0x2862ec |
| posle_smerti_say_restrictor | 140.60, 3.94, -35.67 | None | active=sr_idle; on_npc_in_zone=19025 \|posle_smerti_say_restrictor\| sr_idle@time | 0x2864ae |
| gg_post_minu_sadik_restrictor | 142.09, 1.60, -25.37 | None | active=sr_idle; on_actor_inside={+kluk_sadik_bazar} nil %+mozno_govorit2% | 0x286609 |
| radist_u_seifa_restrictor | 136.13, 3.94, -46.30 | None | active=sr_idle; on_npc_in_zone=19024 \|radist_u_seifa_restrictor\| sr_idle@time | 0x2872ae |
| open_door_sadik_restrictor | 140.46, 4.04, -34.14 | None | active=sr_idle; on_actor_inside={+nayti_taynik_radista_start} sr_idle@time | 0x287472 |
| close_seif_sadik_restrictor | 136.55, 3.94, -46.32 | None | cfg=scripts\pri\pri_close_seif_sadik_restrictor.ltx | 0x28871b |
| ozhivil_radista_restrictor | 96.20, -0.68, 99.65 | 19023 | active=sr_idle; on_info={+kluk_radist_deth_start} sr_idle@time | 0x288813 |
| prip_dell_dok_restrictor | -45.93, -0.58, 262.86 | None | active=sr_idle; on_npc_in_zone=9994 \|prip_dell_dok_restrictor\| nil %+spawn_prip_dok_sak =arhara_dialog.prip_dok_arh_dell% | 0x28acbd |
| my_sr_pripyat | 192.69, 2.80, 211.19 | None | active=sr_idle; on_actor_inside={+exit_pripyat} nil %=play_snd_from_obj(9818:monsters\bloodsucker\bloodsucker_script_attack_0) =spawn_zombi.spawn_krovosos9 =spawn_zombi.spawn_kontroller2% | 0x28bb6d |
| my_sr2_pripyat | -114.84, 2.81, 97.90 | None | active=sr_idle; on_actor_inside={+exit_pripyat2} nil %=play_snd_from_obj(9819:monsters\bloodsucker\bloodsucker_script_attack_0) =spawn_zombi.spawn_krovosos10 =spawn_zombi.spawn_krovosos11 =spawn_zombi.spawn_kontroller3% | 0x28bd0c |
| pri_corner_start_zone1 | 53.03, -2.39, -8.45 | None | active=sr_idle1; on_actor_inside=nil %+pri_corner_start% | 0x292ee9 |
| pri_corner_start_zone2 | 65.04, -5.52, 8.43 | None | active=sr_idle1; on_actor_inside={+pri_wave7_start} nil %+pri_corner_start% | 0x29300e |
| pri_corner_start_zone3 | 109.74, -7.39, 38.51 | None | active=sr_idle1; on_actor_inside=nil %+pri_wave7_start +pri_aes_mapspot% | 0x293146 |
| pri_corner_start_zone4 | -79.51, -0.69, -24.81 | None | active=sr_idle1; on_actor_inside=nil %+pri_corner_start% | 0x29327b |
| pri_corner_wait_zone | 40.75, -2.33, 6.30 | None | active=sr_idle1; on_info={+pri_corner_start} nil, {+pri_wave7_start} sr_idle2 | 0x2933a0 |
| pri_sideway_left_space_restrictor | -39.32, -2.19, -91.65 | None |  | 0x293e74 |
| pri_followers_wave1_out_restr | 9.52, -1.54, -209.89 | None | active=sr_idle; on_info={+pri_followers_start} nil %=smart_terrain_force_update(pri_followers)% | 0x29453b |
| pri_followers_wave2_out_restr | 9.17, -0.79, -169.48 | None |  | 0x29468d |
| pri_followers_wave4_out_restr | 9.53, -0.79, -103.71 | None |  | 0x294a18 |
| pri_followers_wave5_out_restr | 10.12, -1.65, -84.00 | None |  | 0x294af5 |
| pri_followers_wave3_out_restr | 9.88, -0.79, -141.76 | None |  | 0x294bd2 |
| pri_followers_wave6_out_restr | 79.34, -2.39, -45.75 | None |  | 0x294caf |
| pri_followers_wave7_out_restr | 68.54, -2.13, -2.40 | None |  | 0x294d8c |
| pri_hiding_place_zone | 100.98, 4.83, 127.14 | None | active=sr_idle; on_actor_inside=nil %+pri_actor_in_hiding_place% | 0x295271 |
| pri_hotel_zone | 104.08, 7.87, 134.33 | 825 | active=sr_idle; on_actor_inside=%+pri_actor_in_hotel +pri_monolith_snipers_free% | 0x295b9b |
| pri_depot_base_restr | -100.99, 0.95, -2.80 | 824 |  | 0x297105 |
| pri_stadium_snipers_restr | 31.52, 6.83, 415.37 | None |  | 0x298072 |
| pri_stadium_restr | 31.40, 3.93, 355.80 | 827 | active=sr_idle1; on_actor_inside=nil %+pri_stadium_scene_start% | 0x298848 |
| pri_monolith_base_altar_restr | -22.56, 5.11, 195.22 | None |  | 0x298f81 |
| pri_monolith_spawn1_zone | -79.71, 2.51, -27.26 | None | active=sr_idle; on_actor_inside=nil %+pri_monolith_spawn1% | 0x29995f |
| pri_monolith_roof3_space_restrictor | 104.07, 20.06, 134.51 | None |  | 0x299f82 |
| pri_monolith_kolos_restr | -46.00, 3.61, 136.77 | None |  | 0x29a065 |
| pri_monolith_hotel_restr | 103.56, 5.08, 134.60 | None |  | 0x29a16e |
| pri_monolith_leader_restr | -14.17, -3.47, 195.55 | None | cfg=scripts\pri\pri_monolith_leader_restr.ltx | 0x29a33b |
| pri_monolith_base_restr | -5.27, 7.50, 194.36 | None |  | 0x29a47c |
| pri_monolith_roof1_space_restrictor | -67.01, 14.23, 138.64 | None |  | 0x29aa5d |
| pri_monolith_sniper_to_walker_zone | -1.53, 7.87, 192.49 | 826 | active=sr_idle; on_actor_inside=%+pri_monolith_snipers_free +pri_monolith_spawn2% | 0x29d2ef |
| pri_monolith_roof2_space_restrictor | 61.75, 7.32, 205.16 | None |  | 0x29db77 |
| pri_wave3_start_zone | 9.87, -0.60, -137.02 | None | active=sr_idle1; on_actor_inside={-pri_wave2_end} nil %+pri_wave3_start +pri_wave4_start%, nil %+pri_wave3_start% | 0x29dc5a |
| pri_wave1_start_zone | 10.13, -0.37, -200.44 | None | active=sr_idle1; on_actor_inside={+pri_followers_mission_accept} nil %+pri_wave1_start%, {+pri_helicopters_start} nil %+pri_wave1_start +pri_wave2_start%, nil %+pri_helicopters_start +pri_wave1_start +pri_wave2_start% | 0x29e372 |
| pri_wave1_restr2 | 35.36, -2.39, -185.09 | None |  | 0x29e536 |
| pri_wave1_restr1 | -21.89, 13.29, -174.66 | None |  | 0x29e606 |
| pri_wave2_restr1 | -16.22, 11.08, -156.77 | None |  | 0x29e7f5 |
| pri_wave2_restr2 | -14.26, 3.06, -167.96 | None |  | 0x29eed0 |
| pri_wave2_restr5 | -14.05, 5.10, -147.01 | None |  | 0x29efa0 |
| pri_wave2_restr4 | 34.36, 9.33, -157.37 | None |  | 0x29f070 |
| pri_wave2_restr3 | 38.85, 18.09, -157.49 | None |  | 0x29f140 |
| pri_wave2_start_zone | 9.98, -0.60, -157.41 | None | active=sr_idle1; on_actor_inside={-pri_wave1_end} nil %+pri_wave2_start +pri_wave3_start%, nil %+pri_wave2_start% | 0x29f210 |
| pri_wave4_restr1 | -16.22, 12.77, -99.31 | None |  | 0x29f797 |
| pri_wave4_restr2 | -14.00, 6.58, -107.55 | None |  | 0x29fb72 |
| pri_wave4_restr3 | 38.95, 18.09, -98.15 | None |  | 0x29fdc4 |
| pri_wave4_restr4 | 34.36, 8.80, -87.03 | None |  | 0x2a0013 |
| pri_wave4_start_zone | 10.13, -0.60, -99.82 | None | active=sr_idle1; on_actor_inside={-pri_wave3_end} nil %+pri_wave4_start +pri_wave5_start%, nil %+pri_wave4_start% | 0x2a00e3 |
| pri_wave5_monolith_out_restr | 10.61, 2.37, -71.65 | None |  | 0x2a0bb2 |
| pri_wave5_fake_start_zone1 | -30.55, -2.39, -78.35 | None | active=sr_idle1; on_actor_inside=nil %+pri_wave5_fake_start% | 0x2a0c8e |
| pri_wave5_fake_start_zone2 | 57.59, -2.39, -83.43 | None | active=sr_idle1; on_actor_inside=nil %+pri_wave5_fake_start% | 0x2a0dbb |
| pri_wave5_start_zone | 10.13, -0.60, -82.61 | None | active=sr_idle1; on_actor_inside={-pri_wave4_end} nil %+pri_wave5_start +pri_wave6_start%, nil %+pri_wave5_start% | 0x2a0ee8 |
| pri_wave6_restr1 | 103.66, 5.12, -42.23 | None |  | 0x2a147e |
| pri_wave6_start_zone | 101.72, -2.26, -56.05 | None | active=sr_idle1; on_actor_inside=nil %+pri_wave6_start% | 0x2a154e |
| pri_wave7_start_zone | 77.49, -7.46, 20.38 | None | active=sr_idle1; on_actor_inside=nil %+pri_wave7_start% | 0x2a16a1 |
| pri_wave7_out_restr | 88.99, -7.39, 24.13 | None | active=sr_light | 0x2a2071 |
| pri_space_restrictor | -4.93, 0.16, 184.76 | None |  | 0x2a29b8 |
| pri_space_restrictor_0000 | -57.98, 0.19, 96.64 | None |  | 0x2a2a8c |
| pri_space_restrictor_0001 | -13.26, 0.53, 215.60 | None |  | 0x2a2b65 |
| pri_space_restrictor_0002 | 176.39, -1.67, 186.96 | None |  | 0x2a2c3e |
| pri_space_restrictor_0003 | 38.54, -0.09, 250.56 | None |  | 0x2a2d17 |
| pri_space_restrictor_0004 | -39.86, -0.09, 249.89 | None |  | 0x2a2df0 |
| pri_space_restrictor_0005 | 103.62, -0.09, 250.48 | None |  | 0x2a2ec9 |
| pri_space_restrictor_0006 | -152.61, -1.86, 50.45 | None |  | 0x2a2fa2 |
| pri_space_restrictor_0007 | 37.79, -1.87, 73.47 | None |  | 0x2a307b |
| pri_space_restrictor_0008 | -44.15, -1.69, -83.31 | None |  | 0x2a3154 |
| pri_space_restrictor_0009 | -22.04, 0.53, 202.36 | None |  | 0x2a322d |
| pri_space_restrictor_0010 | -118.95, 2.24, 11.26 | None |  | 0x2a3306 |
| pri_sniper_2_restrictor | 189.20, 28.31, 105.18 | None |  | 0x2a4429 |
| pri_sniper_3_restrictor | 189.74, 15.53, 99.69 | None |  | 0x2a4500 |
| pri_sniper_4_restrictor | 190.02, 22.91, 153.57 | None |  | 0x2a45d7 |
| pri_sniper_5_restrictor | 189.92, 23.71, 207.87 | None |  | 0x2a46ae |
| pri_sniper_6_restrictor | 170.13, 20.36, 257.87 | None |  | 0x2a4785 |
| pri_sniper_7_restrictor | -112.22, 28.31, 101.60 | None |  | 0x2a485c |
| pri_sniper_8_restrictor | -112.28, 28.31, 155.30 | None |  | 0x2a4933 |
| pri_sniper_9_restrictor | -112.28, 28.41, 209.11 | None |  | 0x2a4a0a |
| pri_sniper_10_restrictor | -95.99, 20.64, 259.81 | None |  | 0x2a4ae1 |
| pri_sniper_11_restrictor | -101.06, 14.61, 361.52 | None |  | 0x2a4bb9 |
| pri_sniper_12_restrictor | 168.20, 12.13, 363.03 | None |  | 0x2a4c91 |
| pri_sniper_14_restrictor | 65.40, 30.89, 491.05 | None |  | 0x2a4d69 |
| pri_sniper_13_restrictor | 0.63, 31.66, 491.52 | None |  | 0x2a4e41 |
| pri_sniper_1_restrictor | 69.97, 30.77, 21.99 | None |  | 0x2a4f19 |
| pri_sniper_15_restrictor | 141.81, 17.64, 123.47 | None |  | 0x2a4ff0 |
| pri_monolith_respawn_n_1 | 105.74, -7.39, 16.03 | None | active=sr_idle; on_actor_inside=nil %+pri_monolith_respawn_1% | 0x2a56c4 |
| pri_snork_spawn_restrictor | 160.96, -0.71, 88.41 | 829 | active=sr_idle; on_actor_inside=nil %+pri_snork_respawn_n_1 =play_snd_from_obj(829:monsters\bloodsucker\bloodsucker_script_attack_0)% | 0x2a5d34 |
| pri_psy_kill_zone | 9.95, -1.51, -282.10 | None | cfg=scripts\pri\pri_psy_kill_zone.ltx | 0x2a94c9 |
| pri_ambient_battle_sound_zone_0000 | 294.40, 55.67, 313.10 | None | active=ph_sound | 0x2a9b96 |
| pri_ambient_battle_sound_zone_0001 | -200.62, 41.49, 283.38 | None | active=ph_sound | 0x2a9c9d |
| pri_ambient_battle_sound_zone_0002 | 245.04, 51.34, -213.03 | None | active=ph_sound | 0x2a9da4 |
| pri_ambient_battle_sound_zone_0003 | -278.41, 51.34, -178.72 | None | active=ph_sound | 0x2a9eab |
| pri_wave1_followers_fighting_sound_zone | 71.83, -2.27, -359.75 | None | cfg=scripts\pri\pri_wave1_followers_fighting_sound_zone.ltx | 0x2a9fb2 |
| pri_wave1_followers_kill1_sound_zone | 73.39, -2.26, -359.76 | None | active=sr_idle; on_info={!pri_followers_can_hear} nil, {-pri_followers_actor_enemy -pri_followers_all_dead +pri_wave1_monolith1_dead} sr_sound_act | 0x2aa0de |
| pri_wave1_followers_kill2_sound_zone | 73.39, -2.26, -361.31 | None | active=sr_idle; on_info={!pri_followers_can_hear} nil, {-pri_followers_actor_enemy -pri_followers_all_dead +pri_wave1_monolith2_dead} sr_sound_act | 0x2aa2d6 |
| pri_wave1_followers_kill3_sound_zone | 73.39, -2.26, -362.88 | None | active=sr_idle; on_info={!pri_followers_can_hear} nil, {-pri_followers_actor_enemy -pri_followers_all_dead +pri_wave1_monolith3_dead} sr_sound_act | 0x2aa4ce |
| pri_wave2_followers_fighting_sound_zone | 77.76, -2.27, -359.75 | None | cfg=scripts\pri\pri_wave2_followers_fighting_sound_zone.ltx | 0x2aa6c6 |
| pri_wave2_followers_kill1_sound_zone | 79.32, -2.27, -359.76 | None | active=sr_idle; on_info={!pri_followers_can_hear} nil, {-pri_followers_actor_enemy -pri_followers_all_dead +pri_wave2_monolith1_dead} sr_sound_act | 0x2aa7f2 |
| pri_wave2_followers_kill2_sound_zone | 79.32, -2.27, -361.31 | None | active=sr_idle; on_info={!pri_followers_can_hear} nil, {-pri_followers_actor_enemy -pri_followers_all_dead +pri_wave2_monolith2_dead} sr_sound_act | 0x2aa9ea |
| pri_wave2_followers_kill3_sound_zone | 79.32, -2.27, -362.88 | None | active=sr_idle; on_info={!pri_followers_can_hear} nil, {-pri_followers_actor_enemy -pri_followers_all_dead +pri_wave2_monolith3_dead} sr_sound_act | 0x2aabe2 |
| pri_wave2_followers_kill4_sound_zone | 79.32, -2.27, -364.43 | None | active=sr_idle; on_info={!pri_followers_can_hear} nil, {-pri_followers_actor_enemy -pri_followers_all_dead +pri_wave2_monolith4_dead} sr_sound_act | 0x2aadda |
| pri_wave3_followers_btr_phrase2_sound_zone | 83.79, -2.27, -362.94 | None | active=sr_idle; on_info={!pri_followers_can_hear} nil, {-pri_followers_actor_enemy -pri_followers_all_dead +pri_wave3_btr_arrived +pri_wave2_end} sr_sound_act | 0x2aafd2 |
| pri_wave4_followers_fighting_sound_zone | 88.36, -2.28, -359.75 | None | cfg=scripts\pri\pri_wave4_followers_fighting_sound_zone.ltx | 0x2ab1d8 |
| pri_wave4_followers_kill1_sound_zone | 89.91, -2.28, -359.76 | None | active=sr_idle; on_info={!pri_followers_can_hear} nil, {-pri_followers_actor_enemy -pri_followers_all_dead +pri_wave4_monolith1_dead} sr_sound_act | 0x2ab304 |
| pri_wave4_followers_kill2_sound_zone | 89.91, -2.28, -361.31 | None | active=sr_idle; on_info={!pri_followers_can_hear} nil, {-pri_followers_actor_enemy -pri_followers_all_dead +pri_wave4_monolith2_dead} sr_sound_act | 0x2ab4fc |
| pri_wave4_followers_kill3_sound_zone | 89.91, -2.28, -362.88 | None | active=sr_idle; on_info={!pri_followers_can_hear} nil, {-pri_followers_actor_enemy -pri_followers_all_dead +pri_wave4_monolith3_dead} sr_sound_act | 0x2ab6f4 |
| pri_wave4_followers_kill4_sound_zone | 89.91, -2.27, -364.43 | None | active=sr_idle; on_info={!pri_followers_can_hear} nil, {-pri_followers_actor_enemy -pri_followers_all_dead +pri_wave4_monolith4_dead} sr_sound_act | 0x2ab8ec |
| pri_wave4_followers_kill5_sound_zone | 89.91, -2.27, -366.02 | None | active=sr_idle; on_info={!pri_followers_can_hear} nil, {-pri_followers_actor_enemy -pri_followers_all_dead +pri_wave4_monolith5_dead} sr_sound_act | 0x2abae4 |
| pri_wave5_followers_fighting_sound_zone | 94.72, -2.28, -359.75 | None | cfg=scripts\pri\pri_wave5_followers_fighting_sound_zone.ltx | 0x2abcdc |
| pri_wave5_followers_kill1_sound_zone | 96.27, -2.29, -359.76 | None | active=sr_idle; on_info={!pri_followers_can_hear} nil, {-pri_followers_actor_enemy -pri_followers_all_dead +pri_wave5_monolith1_dead} sr_sound_act | 0x2abe08 |
| pri_wave5_followers_kill2_sound_zone | 96.27, -2.28, -361.31 | None | active=sr_idle; on_info={!pri_followers_can_hear} nil, {-pri_followers_actor_enemy -pri_followers_all_dead +pri_wave5_monolith2_dead} sr_sound_act | 0x2ac000 |
| pri_wave5_followers_kill3_sound_zone | 96.27, -2.28, -362.88 | None | active=sr_idle; on_info={!pri_followers_can_hear} nil, {-pri_followers_actor_enemy -pri_followers_all_dead +pri_wave5_monolith3_dead} sr_sound_act | 0x2ac1f8 |
| pri_wave5_followers_kill4_sound_zone | 96.27, -2.28, -364.43 | None | active=sr_idle; on_info={!pri_followers_can_hear} nil, {-pri_followers_actor_enemy -pri_followers_all_dead +pri_wave5_monolith4_dead} sr_sound_act | 0x2ac3f0 |
| pri_heli_look_sound_zone | 73.27, -2.25, -373.99 | None | active=sr_idle; on_info={!pri_followers_can_hear} nil, {+pri_followers_heli_look} sr_sound_act | 0x2ac5e8 |
| pri_heli_start_sound_zone | 74.98, -2.25, -373.99 | None | active=sr_idle1; on_info={+pri_helicopters_start} sr_sound_act0 | 0x2ac7a9 |
| pri_heli_die_sound_zone | 76.68, -2.25, -373.99 | None | active=sr_idle1; on_info={+pri_helicopter_die} sr_sound_act0 | 0x2ac9b7 |
| pri_followers_wave1_end_phrase_sound_zone | 73.39, -2.27, -357.65 | None | active=sr_idle1; on_info={!pri_followers_can_hear} nil, {-pri_followers_actor_enemy -pri_followers_all_dead +pri_wave1_end} sr_sound_act | 0x2acbbf |
| pri_followers_wave2_end_phrase_sound_zone | 79.26, -2.27, -357.64 | None | active=sr_idle1; on_info={!pri_followers_can_hear} nil, {-pri_followers_actor_enemy -pri_followers_all_dead +pri_wave2_end} sr_sound_act | 0x2acdbf |
| pri_followers_wave4_end_phrase_sound_zone | 89.84, -2.27, -357.64 | None | active=sr_idle; on_info={!pri_followers_can_hear} nil, {-pri_followers_actor_enemy -pri_followers_all_dead +pri_wave4_end} sr_sound_act | 0x2acfbf |
| pri_wave6_followers_fighting_sound_zone | 102.25, -2.28, -359.75 | None | active=sr_idle; on_info={!pri_followers_can_hear} nil, {-pri_followers_actor_enemy -pri_followers_all_dead +pri_wave5_leader_phrase_end +pri_wave6_start} sr_sound_act | 0x2ad1bd |
| pri_wave6_followers_kill2_sound_zone | 103.81, -2.29, -359.76 | None | active=sr_idle; on_info={!pri_followers_can_hear} nil, {-pri_followers_actor_enemy -pri_followers_all_dead +pri_wave6_monolith2_dead} sr_sound_act | 0x2ad3cf |
| pri_wave6_followers_kill3_sound_zone | 103.81, -2.28, -361.31 | None | active=sr_idle; on_info={!pri_followers_can_hear} nil, {-pri_followers_actor_enemy -pri_followers_all_dead +pri_wave6_monolith3_dead} sr_sound_act | 0x2ad5c7 |
| pri_followers_wave6_end_phrase_sound_zone | 103.78, -2.27, -357.64 | None | active=sr_idle; on_info={!pri_followers_can_hear} nil, {-pri_followers_actor_enemy -pri_followers_all_dead +pri_wave6_end} sr_sound_act | 0x2ad7bf |
| pri_followers_wave2_start_phrase_sound_zone | 77.62, -2.27, -357.64 | None | active=sr_idle; on_info={!pri_followers_can_hear} nil, {-pri_followers_actor_enemy -pri_followers_all_dead +pri_wave2_start_phrase} sr_sound_act | 0x2ad9bd |
| pri_followers_wave4_start_phrase_sound_zone | 88.27, -2.27, -357.64 | None | active=sr_idle; on_info={!pri_followers_can_hear} nil, {-pri_followers_actor_enemy -pri_followers_all_dead +pri_wave4_start_phrase} sr_sound_act | 0x2adbbb |
| pri_actor_leave_sound_zone | 83.39, -2.27, -373.69 | None | active=sr_idle; on_info={-pri_followers_actor_enemy -pri_followers_all_dead +pri_followers_actor_leave} sr_sound_act, {+pri_wave7_end} nil | 0x2addb9 |
| pri_underground_phrase23_sound_zone | 110.81, -2.28, -359.75 | None | active=sr_idle; on_info={!pri_followers_can_hear} nil, {-pri_followers_actor_enemy -pri_followers_all_dead +pri_wave7_sound_start +pri_wave6_end} sr_sound_act1 | 0x2adfa0 |
| pri_underground_phrase1_sound_zone | 110.81, -2.28, -357.76 | None | active=sr_idle; on_info={!pri_followers_can_hear} nil %+pri_wave7_leader_phrase_end%, {-pri_followers_actor_enemy -pri_followers_all_dead +pri_wave7_leader_phrase_start} sr_sound_act | 0x2ae239 |
| pri_crossroads_phrase_sound_zone | 96.22, -2.28, -357.42 | None | active=sr_idle; on_info={!pri_followers_can_hear} nil %+pri_wave5_leader_phrase_end%, {-pri_followers_actor_enemy -pri_followers_all_dead +pri_wave5_end} sr_sound_act | 0x2ae474 |
| pri_wave3_followers_btr_phrase3_sound_zone | 83.79, -2.27, -365.05 | None | cfg=scripts\pri\pri_wave3_followers_btr_phrase3_sound_zone.ltx | 0x2ae6a8 |
| pri_space_restrictor_0011 | 31.29, 3.07, 266.35 | 830 | cfg=scripts\pri\pri_stadium_cutscene.ltx | 0x2ae7da |
| camp_fire_0001 | 6.82, -3.61, -214.95 | None |  | 0x2aeab0 |
| camp_fire_0000 | 7.27, -3.69, -215.72 | None |  | 0x2aed49 |
| camp_fire_0002 | 28.94, -1.51, -223.24 | None |  | 0x2aefe2 |
| camp_fire_0003 | 7.13, -3.11, 72.26 | None |  | 0x2af27b |
| camp_fire_0004 | -110.37, -2.70, 71.48 | None |  | 0x2af514 |
| camp_fire_0005 | -125.24, -2.83, 69.82 | None |  | 0x2af7ad |
| camp_fire_0006 | 142.85, -2.08, 71.99 | None |  | 0x2afa46 |
| camp_fire_0007 | 60.33, -2.66, 83.76 | None |  | 0x2afcdf |
| camp_fire_0008 | 122.42, -1.89, -43.36 | None |  | 0x2aff78 |
| camp_fire_0009 | 29.42, 5.64, 181.44 | None |  | 0x2b0211 |
| camp_fire_0010 | 29.18, 5.62, 171.36 | None |  | 0x2b04aa |
| camp_fire_0011 | -4.02, 3.58, 200.17 | None |  | 0x2b0b5d |
| camp_fire_0012 | -0.08, 3.86, 203.87 | None |  | 0x2b0df6 |
| restrictor_art_buluz_pri | -29.36, -0.63, 234.34 | None | cfg=scripts\rad\restrictor_rad_buluzniki.ltx | 0x2b3dc0 |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
| spawn_restrictor.ari_lek_spawn_sr@1325 space_restrictor | 189.60, -2.10, 232.90 | 2149/259791 | scripts/spawn_restrictor.script:1325 |
| spawn_restrictor.bd_parfumer_sr@674 space_restrictor | -88.97, -0.58, 266.70 | 2151/23511 | scripts/spawn_restrictor.script:674 |
| spawn_restrictor.doctor_pomehi_sr1@1921 space_restrictor | 36.12, -0.65, 92.70 | 2166/147184 | scripts/spawn_restrictor.script:1921 |
| spawn_restrictor.idem_pochestnomu_sr@686 space_restrictor | 17.80, -2.22, -56.13 | 2131/123065 | scripts/spawn_restrictor.script:686 |
| spawn_restrictor.kostya_taynik_pda1_sr1@115 space_restrictor | 97.65, 13.55, 52.07 | 2180/208210 | scripts/spawn_restrictor.script:115 |
| spawn_restrictor.ktdt1_sr1@134 space_restrictor | -53.48, 15.43, 127.36 | 2126/46956 | scripts/spawn_restrictor.script:134 |
| spawn_restrictor.strelok_taynik_pda1_3_1_sr1@12 space_restrictor | 116.07, 20.13, 40.43 | 2143/225595 | scripts/spawn_restrictor.script:12 |
| spawn_restrictor.strelok_taynik_pda1_3_2_sr1@21 space_restrictor | 37.80, 28.38, 7.54 | 2228/148468 | scripts/spawn_restrictor.script:21 |
| spawn_restrictor.strelok_taynik_pda1_4_sr1@30 space_restrictor | -74.72, 18.90, 33.12 | 2165/36059 | scripts/spawn_restrictor.script:30 |
| spawn_restrictor.strelok_taynik_pda1_5_sr1@39 space_restrictor | -3.42, 11.21, 42.72 | 2247/97783 | scripts/spawn_restrictor.script:39 |
| spawn_restrictor.strelok_taynik_pda1_sr1@3 space_restrictor | 126.62, 15.25, 90.88 | 2143/225170 | scripts/spawn_restrictor.script:3 |
