# l07_military

Статическая карта, не инструкция телепорта. Координаты — authored center; проходимость и условия проверяются обычной игрой.

## Переходы

| Переход / packet | Центр XYZ | Цель graph / заявленное имя | Story ID | Silent |
|---|---|---|---:|---|
| exit_to_aver_from_as 0x1dc658 | -292.785, -15.662, -31.494 | aver (aver) / 309.680, -36.740, 402.730 | 11514 | False |
| exit_to_rostok_105 0x1dcb7f | -356.700, -3.470, 123.320 | l06_rostok (l06_rostok) / -250.920, 0.000, 202.940 | 9105 | False |
| exit_to_darkvalley_111 0x1dcc67 | 66.858, -8.138, -55.928 | l04_darkvalley (l04_darkvalley) / 157.721, -4.151, -100.316 | 9111 | False |
| exit_to_bar_01 0x1f3551 | -372.624, -21.699, -4.807 | l05_bar (L05_Bar) / -5.522, -5.558, 353.289 | 771 | False |
| exit_to_radar_01 0x1f36e7 | 156.730, -4.930, 433.570 | l10_radar (l10_radar) / 568.326, -53.471, -408.686 | 773 | False |

## Задачи с привязкой / подсказкой

| Задача | ID | Основание | Источник |
|---|---|---|---|
| bar_dolg_svoboda_leader_kill_quest | bar_dolg_svoboda_leader_kill_quest | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:2162 |
| Бинокль Кэпа | binocle_kep | explicit authored target or giver | configs/gameplay/tasks_akill.xml:2117 |
| В плену | volna_plen | explicit authored target or giver | configs/gameplay/tasks_akill.xml:2902 |
| Вкус специфический | terrible_meal_on | explicit authored target or giver | configs/gameplay/tasks_oksana579.xml:519 |
| Волк в овечьей шкуре | among_strangers | explicit authored target or giver | configs/gameplay/tasks_oksana579.xml:491 |
| Вороньи яйца | vorona_povar | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:199 |
| Глушитель радиосигнала | borman_glushitel | explicit authored target or giver | configs/gameplay/tasks_new.xml:936 |
| Добытый трофей | lukash_counter | explicit authored target or giver | configs/gameplay/tasks_akill.xml:983 |
| Дом духов | souls_house | explicit authored target or giver | configs/gameplay/tasks_akill.xml:909 |
| Достать Бульдог 6 у Свободы | mil_freedom_rg6_task | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:2502 |
| Закуска из тушканов | mil_cook_teleport_09 | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:301 |
| Защита периметра | turret_kep | explicit authored target or giver | configs/gameplay/tasks_akill.xml:2138 |
| Короткое перемирие | dolg_peremirie | explicit authored target or giver | configs/gameplay/tasks_akill.xml:1829 |
| Магическое число | mil_trader_teleport_07 | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:258 |
| Маскировка | max_camouflage | explicit authored target or giver | configs/gameplay/tasks_akill.xml:4545 |
| Металлолом | shurup_metall | explicit authored target or giver | configs/gameplay/tasks_akill.xml:5284 |
| Мешок "плана" | mil_Svoboda_trader_plan | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:830 |
| Мозги контролёра | atp_mozg | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:115 |
| Невидимый тайник | embt_td1 | explicit authored target or giver | configs/gameplay/tasks_snp.xml:1200 |
| Ноутбук Архары | yakut_treasure | explicit authored target or giver | configs/gameplay/tasks_new.xml:265 |
| Ограбление | yakut_ograblen | explicit authored target or giver | configs/gameplay/tasks_new.xml:440 |
| Один в темноте | volna_darkness | explicit authored target or giver | configs/gameplay/tasks_akill.xml:2777 |
| Оказать помощь блокпосту Свободы "Барьер" | mil_blockpost_job | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:2472 |
| Печатка Лукаша | lukash_pechatka | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1086 |
| Подслушивание | kvest_vstrecha | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:2017 |
| Подшивка "Плейбоя" | mil_max_teleport_08 | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:279 |
| Поиск данных: карта памяти | mil_Svoboda_trader_ammo | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:809 |
| Получить награду за убитых кровососов | mil_go_to_miser | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:2564 |
| Получить флешку у безумного снайпера | mil_mad_job | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:2359 |
| Починка огнемёта | flamethrower_quest_task | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:2348 |
| Призрачная надежда | yakut_true | explicit authored target or giver | configs/gameplay/tasks_new.xml:369 |
| Проход в Тёмную Долину | mil_lukash_find_dinamit | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1285 |
| Разведка боем | atp_shurup_propusk | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:68 |
| Разобраться со стукачом | mil_courier_job | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:2420 |
| Резервный схрон | shurup_shron | explicit authored target or giver | configs/gameplay/tasks_akill.xml:3176 |
| Сезон охоты | povar_crows | explicit authored target or giver | configs/gameplay/tasks_akill.xml:4013 |
| Схватка | lukash_ugroza | explicit authored target or giver | configs/gameplay/tasks_akill.xml:5022 |
| Тайна Скряги | skryga_taina | explicit authored target or giver | configs/gameplay/tasks_akill.xml:2881 |
| Тайник Анархиста | hiding_place_anarchist | explicit authored target or giver | configs/gameplay/tasks_oksana579.xml:447 |
| Убить кровососов | mil_kill_controller | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:2581 |
| Убить Лукаша | mil_kill_lukash | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:2308 |
| Убить снайпера на вышке | mil_kill_sniper | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:2278 |
| Уникальные костюмы | mil_Svoboda_trader_outfit | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:788 |
| Уничтожить группу Долга | mil_lukash_job | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:2384 |
| Уничтожить кровососов в деревне | mil_hunters_task | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:2538 |
| Хорошая сделка | ugrum_plaer | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:94 |
| Хрупкий союз | volna_union | explicit authored target or giver | configs/gameplay/tasks_akill.xml:2396 |
| Целеуказатели | max_gunsight | explicit authored target or giver | configs/gameplay/tasks_akill.xml:3129 |
| Честь наёмника | honor_mercenary | explicit authored target or giver | configs/gameplay/tasks_oksana579.xml:469 |
| Чужой среди своих | svoboda_peremirie | explicit authored target or giver | configs/gameplay/tasks_akill.xml:1852 |
| Штурм Военной Лаборатории | vitamin_reyd | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1115 |

## NPC: реальные места из all.spawn

| NPC / profile | XYZ | story ID | Packet |
|---|---|---:|---|
| Зондр / mil_naemnik_zondr / mil_naemnik_zondr | -353.07, -13.96, 393.56 | 9712 | 0x1d864d |
| mil_naemnik_1 / mil_naemnik_1 / mil_naemnik_1 | -339.56, -13.69, 391.80 | None | 0x1d8814 |
| mil_naemnik_2 / mil_naemnik_2 / mil_naemnik_1 | -340.80, -13.48, 383.88 | None | 0x1d89d5 |
| mil_naemnik_3 / mil_naemnik_3 / mil_naemnik_1 | -341.80, -14.73, 366.97 | None | 0x1d8b96 |
| mil_naemnik_4 / mil_naemnik_4 / mil_naemnik_4 | -340.53, -14.85, 365.54 | None | 0x1d8d57 |
| mil_naemnik_5 / mil_naemnik_5 / mil_naemnik_5 | -340.53, -14.85, 365.54 | None | 0x1d8f25 |
| mil_naemnik_6 / mil_naemnik_6 / mil_naemnik_5 | -340.53, -14.85, 365.54 | None | 0x1d90d8 |
| mil_naemnik_7 / mil_naemnik_7 / mil_arhara_naemnik1 | -329.92, -20.70, 301.91 | None | 0x1d928b |
| mil_naemnik_8 / mil_naemnik_8 / mil_arhara_naemnik1 | -329.92, -20.70, 301.91 | None | 0x1d944c |
| Автофокус настроен. Фотоаппарат готов. Выньте оружие из автоматного слота. / military_fotomuzhik / foto_monolitovets | -45.62, -7.02, 32.26 | 19044 | 0x1d9c1d |
| Автофокус настроен. Фотоаппарат готов. Выньте оружие из автоматного слота. / milit_zapas_fotomuzhik / foto_monolitovets | -45.62, -7.02, 32.26 | 19045 | 0x1d9dde |
| Кислый / stalker_kisluy / stalker_kisluy | -49.18, -10.06, 23.52 | None | 0x1da276 |
| Болт / mil_bolt / mil_bolt | -355.65, -13.69, 382.50 | None | 0x1da9c2 |
| mil_bolt_bodyguard1 / mil_bolt_bodyguard1 / mil_bolt_bodyguard1 | -360.04, -14.08, 389.47 | None | 0x1dab8b |
| mil_bolt_bodyguard2 / mil_bolt_bodyguard2 / mil_bolt_bodyguard2 | -353.47, -13.45, 380.84 | None | 0x1dadaf |
| Гамбит / djoker / djoker | -219.24, -21.47, 202.85 | None | 0x1db1ee |
| Скромный / scromnyi / scromnyi | -343.07, -23.19, 270.23 | None | 0x1db37a |
| scromnyi_sniper1 / scromnyi_sniper1 / boev_sniper2 | -307.03, -21.46, 297.66 | None | 0x1db513 |
| scromnyi_sniper2 / scromnyi_sniper2 / boev_sniper2 | -294.32, -22.19, 280.99 | None | 0x1db6ba |
| scromnyi_sniper3 / scromnyi_sniper3 / boev_sniper2 | -279.20, -22.51, 269.86 | None | 0x1db861 |
| Француз / francuz / francuz | -18.62, -4.11, -30.36 | None | 0x1dba08 |
| francuz_sniper1 / francuz_sniper1 / ros_sniper1 | 4.97, -1.69, -59.91 | None | 0x1dbb88 |
| francuz_sniper2 / francuz_sniper2 / boev_sniper2 | 9.87, -8.55, -54.15 | None | 0x1dbd22 |
| francuz_sniper3 / francuz_sniper3 / boev_sniper2 | 9.87, -8.55, -54.15 | None | 0x1dbebd |
| Витамин / military_vitamin / military_vitamin | -21.44, -4.11, -32.56 | 19804 | 0x1dc058 |
| Пилигрим / piligrim_sklad / piligrim_sklad | -234.86, -12.65, 48.38 | None | 0x1dc244 |
| Клык / kluk_sklad / kluk_sklad | -239.17, -12.66, 53.07 | None | 0x1dc4ab |
| tamaz_body2 / tamaz_body2 / mil_gavr_bodyguard1 | 45.44, -8.10, 12.54 | 9905 | 0x1dc869 |
| Якут / yakut_agro2 / yakut_agro2 | -96.37, -20.49, 217.19 | 9650 | 0x1dca01 |
| Сумасшедший cталкер группировки "Свобода" / mil_stalker0012 / mil_Svoboda_zombi_stalker | 102.88, -8.39, 163.87 | 703 | 0x1e10dc |
| mil_dolg_stalker0002 / mil_dolg_stalker0002 / mil_Dolg_specnaz_silence | -234.24, -12.65, 49.99 | None | 0x1e129d |
| mil_dolg_stalker0006 / mil_dolg_stalker0006 / mil_Dolg_specnaz_silence | -294.17, -11.47, 33.19 | 738 | 0x1e144d |
| mil_dolg_stalker0004 / mil_dolg_stalker0004 / mil_Dolg_specnaz_silence | -334.03, -11.41, 79.68 | None | 0x1e15e8 |
| mil_dolg_stalker0003 / mil_dolg_stalker0003 / mil_Dolg_specnaz_silence | -322.70, -11.79, 88.31 | 736 | 0x1e1783 |
| Череп / mil_dolg_stalker0000 / mil_Dolg_specnaz_cherep | -231.40, -12.65, 44.31 | 708 | 0x1e191e |
| mil_dolg_stalker0007 / mil_dolg_stalker0007 / mil_Dolg_specnaz_silence | -277.31, -14.20, 52.30 | 737 | 0x1e1ae4 |
| mil_freedom_stalker0010 / mil_freedom_stalker0010 / mil_Svoboda_sniper | -16.87, 8.62, 70.96 | 732 | 0x1e1c7f |
| Макс / mil_freedom_member0018 / mil_Svoboda_master_Max | -55.61, -10.43, 29.57 | 702 | 0x1e1e32 |
| Шуруп / mil_freedom_member0002 / mil_Svoboda_engineer | -41.54, -6.77, -22.23 | 775 | 0x1e2019 |
| Сэр Бармалей / mil_freedom_member0005 / mil_Svoboda_zoneguard | -6.53, -6.16, 81.16 | 19810 | 0x1e21e4 |
| mil_freedom_member0019 / mil_freedom_member0019 / mil_Svoboda_bodyguard | -26.01, -4.11, -15.77 | None | 0x1e23b0 |
| Лукаш / mil_freedom_member0012 / mil_Svoboda_leader | -24.99, -4.11, -17.06 | 707 | 0x1e2598 |
| Повар / mil_freedom_stalker0026 / mil_Svoboda_cook | -76.63, -11.35, 27.99 | 728 | 0x1e275f |
| Скряга / mil_freedom_member0021 / mil_Svoboda_trader | -19.01, -7.36, -28.94 | 734 | 0x1e2905 |
| mil_freedom_member0009 / mil_freedom_member0009 / mil_Svoboda_bodyguard | -23.97, -4.11, -15.58 | None | 0x1e2b1d |
| Угрюмый / mil_stalker0023 / mil_Svoboda_master_Ugrumiy | -216.05, -21.88, 204.31 | 725 | 0x1e2d05 |
| mil_stalker0024 / mil_stalker0024 / mil_Svoboda_specnaz | -216.85, -21.85, 203.35 | 726 | 0x1e2e75 |
| mil_stalker0025 / mil_stalker0025 / mil_Svoboda_regular | -215.15, -21.88, 203.42 | 727 | 0x1e2fe2 |
| mil_freedom_member0010 / mil_freedom_member0010 / mil_Svoboda_specnaz | -21.30, -7.36, -21.39 | None | 0x1e3151 |
| mil_patrol_stalker0013 / mil_patrol_stalker0013 / mil_Svoboda_regular | -300.83, -25.15, 72.46 | 721 | 0x1e32ca |
| mil_patrol_stalker0014 / mil_patrol_stalker0014 / mil_Svoboda_specnaz | -302.01, -25.39, 69.97 | 720 | 0x1e348a |
| mil_patrol_stalker_0000 / mil_patrol_stalker_0000 / mil_Svoboda_regular | -299.05, -25.34, 69.56 | 722 | 0x1e3648 |
| mil_ara_guard2 / mil_ara_guard2 / mil_Killer_specnaz | -375.97, -14.01, 397.47 | 713 | 0x1e380a |
| Ара / mil_ara / mil_Killer_informator | -374.92, -13.99, 398.25 | 719 | 0x1e39c2 |
| mil_ara_guard1 / mil_ara_guard1 / mil_Killer_specnaz | -376.34, -14.04, 395.36 | 714 | 0x1e3b80 |
| mil_ara_guard3 / mil_ara_guard3 / mil_Killer_specnaz | -376.11, -13.97, 399.69 | 712 | 0x1e3d38 |
| Павлик / mil_freedom_member0001 / mil_Svoboda_stukach | -178.50, -16.97, 352.31 | 710 | 0x1e3ef0 |
| mil_stalker_0002 / mil_stalker_0002 / mil_Dolg_specnaz | -131.04, 0.46, 12.19 | None | 0x1ef12f |
| mil_dolg_stalker0001 / mil_dolg_stalker0001 / mil_Dolg_specnaz_silence | -230.70, -12.65, 41.95 | 740 | 0x1ef6ac |
| mil_freedom_member0024 / mil_freedom_member0024 / mil_Svoboda_sniper | -13.17, 7.80, 34.32 | 731 | 0x1ef962 |
| mil_freedom_member0026 / mil_freedom_member0026 / mil_Svoboda_sniper | 2.90, 5.99, -62.28 | None | 0x1efad6 |
| Кеп / mil_blockpost_freedomstalker001 / mil_Svoboda_blockpost_leader | 83.72, -8.33, 349.79 | 724 | 0x1f0277 |
| mil_freedom_member0025 / mil_freedom_member0025 / mil_Svoboda_sniper | -67.79, 0.41, -30.20 | 730 | 0x1f040d |
| mil_stalker_monolith_w1 / mil_stalker_monolith_w1 / mil_Monolit_regular | 131.29, -8.57, 431.25 | None | 0x1f107b |
| mil_stalker_monolith_0000_w1 / mil_stalker_monolith_0000_w1 / mil_Monolit_regular | 133.84, -8.68, 438.53 | None | 0x1f121f |
| mil_stalker_monolith_0006_w1 / mil_stalker_monolith_0006_w1 / mil_Monolit_regular | 135.56, -8.00, 430.27 | None | 0x1f13d1 |
| mil_stalker_monolith_0007_w1 / mil_stalker_monolith_0007_w1 / mil_Monolit_regular | 126.99, -9.35, 432.61 | None | 0x1f1583 |
| mil_stalker_monolith_0008_w1 / mil_stalker_monolith_0008_w1 / mil_Monolit_master | 134.10, -8.48, 435.75 | None | 0x1f1735 |
| mil_stalker_monolith_0012_w1 / mil_stalker_monolith_0012_w1 / mil_Monolit_regular | 124.81, -9.70, 438.81 | None | 0x1f18e3 |
| mil_stalker / mil_stalker / mil_Svoboda_specnaz | -249.93, -22.42, 292.92 | None | 0x1f1ba3 |
| mil_stalker_0000 / mil_stalker_0000 / mil_Svoboda_specnaz | -245.00, -22.05, 292.09 | None | 0x1f1cee |
| mil_freedom_stalker0004 / mil_freedom_stalker0004 / mil_Svoboda_sniper | -104.83, 10.71, 36.74 | 704 | 0x1f339e |
| mil_stalker_monolith_0003_w2 / mil_stalker_monolith_0003_w2 / mil_Monolit_regular | 126.33, -9.64, 435.05 | None | 0x1f4322 |
| mil_stalker_monolith_0004_w2 / mil_stalker_monolith_0004_w2 / mil_Monolit_master | 135.74, -8.45, 438.66 | None | 0x1f44d4 |
| mil_stalker_monolith_0009_w2 / mil_stalker_monolith_0009_w2 / mil_Monolit_master | 136.13, -8.07, 433.49 | None | 0x1f4682 |
| mil_stalker_monolith_0010_w2 / mil_stalker_monolith_0010_w2 / mil_Monolit_regular | 136.95, -7.83, 430.23 | None | 0x1f4830 |
| mil_stalker_monolith_0015_w2 / mil_stalker_monolith_0015_w2 / mil_Monolit_regular | 134.29, -8.07, 428.61 | None | 0x1f49e2 |
| mil_stalker_monolith_0016_w3 / mil_stalker_monolith_0016_w3 / mil_Monolit_regular | 131.51, -8.59, 433.60 | None | 0x1f4b94 |
| mil_stalker_monolith_0017_w3 / mil_stalker_monolith_0017_w3 / mil_Monolit_master | 123.62, -6.39, 444.35 | None | 0x1f4d46 |
| mil_stalker_monolith_0018_w3 / mil_stalker_monolith_0018_w3 / mil_Monolit_master | 138.86, -8.28, 438.87 | None | 0x1f4ef4 |
| mil_stalker_monolith_0019_w3 / mil_stalker_monolith_0019_w3 / mil_Monolit_master | 138.86, -8.26, 435.54 | None | 0x1f50a2 |
| mil_stalker_monolith_0020_w3 / mil_stalker_monolith_0020_w3 / mil_Monolit_master | 138.79, -8.03, 433.39 | None | 0x1f5250 |
| mil_stalker_monolith_0021_w3 / mil_stalker_monolith_0021_w3 / mil_Monolit_master | 138.97, -7.87, 430.22 | None | 0x1f53fe |
| mil_dolg_stalker0006_0000 / mil_dolg_stalker0006_0000 / mil_Dolg_specnaz_silence | -330.94, -24.58, 56.69 | 711 | 0x1f6846 |
| mil_stalker_0003 / mil_stalker_0003 / sim_Svoboda_specnaz_leshii | 91.30, -3.95, 53.59 | None | 0x1fa145 |

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|
| mil_plata_restrictor | -6.73, -6.11, 86.74 | None | cfg=scripts\mil\mil_plata_restrictor.ltx | 0x1d840e |
| mil1_plata1_restrictor | -9.53, -6.18, 76.79 | None | active=sr_idle; on_info={+chaes_perexod_start} sr_idle@time | 0x1d84f4 |
| udalim_military_fotomuzhik_restrictor | -42.62, -11.01, 35.12 | None | active=sr_idle; on_info={+zapas_mesto_fotografir} sr_idle@time | 0x1d989f |
| udalim_zapas_mil_fotomuzhik_restrictor | -43.60, -10.60, 32.22 | None | active=sr_idle; on_actor_inside={+nehren_lezt} sr_idle@time | 0x1d9a5b |
| mil_mesto_osnov_fotografirov_restrictor | -17.39, 7.80, 34.60 | None | active=sr_idle; on_actor_inside={+father_after_deaf_done} sr_idle@time | 0x1d9fab |
| mil_zapas_mesto_fotografir_restrictor | -17.79, 7.79, 34.55 | None | active=sr_idle; on_actor_inside={+zapas_mesto_fotografir} sr_idle@time | 0x1da110 |
| sms_otez_poreshil_ubiysu_restrictor | -8.41, -8.87, 3.32 | None | cfg=scripts\mil\mil_sms_otez_poreshil_ubiysu_restrictor.ltx | 0x1da434 |
| mil_mina_sms_restrictor | -272.82, -22.09, 239.76 | None | active=sr_idle; on_actor_inside=nil %=arhara_dialog.sidor_mina_sms% | 0x1da53c |
| mil_ros_bandit_koster_restrictor | -235.71, -12.30, 52.56 | None | active=sr_idle; on_actor_inside=nil %+rostok_bandit_koster_spawn% | 0x1db0d7 |
| mil_village_restrictor1 | -305.04, -20.38, 212.20 | None |  | 0x1de2a3 |
| mil_village_spawn_restriktor | -272.70, -26.31, 242.68 | None | active=sr_idle; on_actor_inside=%+mil_village_monsters_spawn% | 0x1de37a |
| mil_dolg_war_zone1 | -232.02, -11.52, 44.47 | 774 |  | 0x1de4a9 |
| mil_freedom_zone6 | -6.28, -6.13, 84.94 | None |  | 0x1de57b |
| mil_freedom_leader_kill_zone | -24.92, -2.54, -18.40 | None | active=sr_idle1; on_actor_inside=sr_idle2 %+mil_actor_on_lukash% | 0x1de64c |
| mil_freedom_leader_warn_zone | -21.41, -2.71, -22.02 | None |  | 0x1de7be |
| mil_freedom_warn_zone | -21.34, -6.48, -22.07 | None |  | 0x1de89a |
| mil_car2_restrictor | -34.68, -2.32, -67.17 | None |  | 0x1de96f |
| mil_shron_restrictor | -191.21, -12.99, 65.64 | None | active=sr_idle; on_actor_inside=%+mil_bandit_secret_found% | 0x1dea42 |
| mil_mines_restrictor | 73.91, -5.45, 146.73 | None | active=sr_tip; cond={-mil_max_dead +mil_max_job -mil_info_max_mines} %+mil_info_max_mines% | 0x1dec6c |
| mil_anomaly_restrictor | -9.25, -14.09, 373.47 | None |  | 0x1dee65 |
| mil_monolit_restrictor | 90.99, -6.69, 309.97 | None |  | 0x1def3b |
| mil_dolg_restrictor | -221.77, -20.26, 52.61 | None |  | 0x1df011 |
| mil_freedom_restrictor | -23.16, -1.20, 2.94 | None | cfg=scripts\mil\mil_freedom_restrictor.ltx | 0x1df0c4 |
| mil_bandit_restrictor | -179.89, -16.12, 364.75 | None | active=sr_idle1; on_info={+mil_leader_quest2_start} sr_idle2 | 0x1df1ce |
| khutor_zone | -176.40, -16.12, 378.23 | None | active=sr_idle1; on_npc_in_zone=710 \| khutor_zone \| %+mil_courier_in_khutor_zone% | 0x1e747a |
| mil_camp_fire_freedom | -58.12, -10.03, 26.24 | None |  | 0x1ee9a8 |
| mil_space_restrictor | -326.49, -25.83, 52.41 | None | active=sr_idle; on_actor_inside=%+mil_actor_nearest% nil | 0x1eea7d |
| mil_tonnel_restrictor | 99.53, -10.83, 50.94 | None |  | 0x1eec99 |
| crazy_zone | 92.85, -9.49, 165.63 | None |  | 0x1eeefc |
| mil_patrol_restrictor | -312.94, -25.58, 64.09 | None |  | 0x1eefa6 |
| mil_freedom_gulag_defense_res | -33.77, -9.41, 14.20 | 733 | active=sr_idle; on_actor_inside=sr_idle %=mil_emeny_nearest% | 0x1ef439 |
| mil_sniper_kill_zone | -193.17, -9.68, 8.31 | None | cfg=scripts\mil\mil_sniper_kill_zone.ltx | 0x1ef85c |
| mil_rush_starter | 102.71, -0.47, 313.79 | None | cfg=scripts\mil\mil_rush_starter.ltx | 0x1f0f9d |
| khutor_zone2 | -176.40, -16.12, 378.23 | 17049 | active=sr_idle1; on_npc_in_zone=719 \| khutor_zone2 \| nil %+mil_ara_entered% | 0x1f1a95 |
| mil_before_blockpost_restriktor | 74.37, -13.66, 292.28 | None | cfg=scripts\mil\mil_before_blockpost_restriktor.ltx | 0x1f1e3e |
| mil_cook_restrictor | -76.29, -11.34, 27.91 | None | active=sr_idle; on_actor_inside=%=mil_remove_cook_map_spot% nil | 0x1f1f8b |
| mil_locator1 | 54.29, -18.63, 352.56 | 770 |  | 0x1f2460 |
| mil_freedom_wall_restrictor | -127.76, 1.01, 14.06 | None |  | 0x1f250c |
| mil_space_restrictor_0000 | 61.76, -16.37, 362.13 | None | active=sr_idle1; on_info={+mil_fblockpost_quest} sr_idle2 | 0x1f25e7 |
| mil_khutor_light_zone | -175.54, -16.07, 376.51 | None | active=sr_light | 0x1f27ee |
| mil_camp_fire_res_0002 | -219.15, -21.29, 203.02 | None |  | 0x1f2d27 |
| mil_space_restrictor_kishka | -356.84, -25.51, 10.42 | None |  | 0x1f69e6 |
| mil_space_restrictor_dolg_kamp | -235.94, -12.62, 52.49 | None |  | 0x1f6af2 |
| camp_fire_0004 | -190.35, -15.50, 369.64 | None |  | 0x1f7d40 |
| mil_headquarter_restrictor | -21.94, -5.37, -24.47 | None |  | 0x1f9b7d |
| mil_deadcity_fail_restrictor | -381.16, -14.03, 398.95 | None | active=sr_idle; on_info={+cit_jail_start_waking} %+cit_leave_forever% nil | 0x1fa02a |
| mil_sound_dolg_res_0000 | -159.45, -2.57, -43.41 | None | active=sr_idle1; on_info={+mil_dolg_sound_1} sr_sound_act | 0x1fce46 |
| mil_sound_dolg_res_0001 | -159.31, -3.23, -40.26 | None | active=sr_idle1; on_info={+mil_dolg_sound_2} sr_sound_act | 0x1fcfc5 |
| mil_sound_dolg_res_0002 | -159.24, -3.72, -37.52 | None | active=sr_idle1; on_info={+mil_dolg_sound_3} sr_sound_act | 0x1fd144 |
| mil_sound_dolg_res_0003 | -159.10, -4.07, -34.83 | None | active=sr_idle1; on_info={+mil_dolg_sound_4} sr_sound_act | 0x1fd2c3 |
| mil_sound_dolg_res_0004 | -158.95, -4.44, -32.30 | None | active=sr_idle1; on_info={+mil_dolg_sound_5} sr_sound_act | 0x1fd442 |
| mil_sound_dolg_res_0005 | -158.84, -4.89, -29.62 | None | active=sr_idle1; on_info={+mil_dolg_sound_6} sr_sound_act | 0x1fd5c1 |
| mil_sound_dolg_res_0006 | -158.92, -5.10, -27.34 | None | active=sr_idle1; on_info={+mil_dolg_sound_7} sr_sound_act | 0x1fd740 |
| mil_sound_dolg_res_0007 | -158.77, -5.20, -24.62 | None | active=sr_idle1; on_info={+mil_dolg_sound_8} sr_sound_act | 0x1fd8bf |
| mil_sound_dolg_res_0008 | -156.58, -2.94, -43.49 | None | active=sr_idle1; on_info={+mil_dolg_soldier_cherep_dead} sr_sound_act | 0x1fda3e |
| mil_sound_dolg_res_0009 | -156.52, -3.59, -40.51 | None | active=sr_idle1; on_info={+mil_dolg_soldier_1_dead} sr_sound_act | 0x1fdbc7 |
| mil_sound_dolg_res_0010 | -156.39, -4.10, -37.87 | None | active=sr_idle1; on_info={+mil_dolg_soldier_2_dead} sr_sound_act | 0x1fdd4b |
| mil_sound_dolg_res_0011 | -156.43, -4.57, -35.29 | None | active=sr_idle1; on_info={+mil_dolg_soldier_3_dead} sr_sound_act | 0x1fdecf |
| mil_sound_dolg_res_0012 | -156.33, -5.01, -32.90 | None | active=sr_idle1; on_info={+mil_dolg_soldier_4_dead} sr_sound_act | 0x1fe053 |
| mil_sound_dolg_res_0013 | -158.91, -5.07, -22.43 | None | active=sr_idle1; on_info={+mil_dolg_sound_9} sr_sound_act | 0x1fe1d7 |
| mil_sound_dolg_res_0014 | -158.87, -4.94, -20.26 | None | active=sr_idle1; on_info={+mil_dolg_sound_10} sr_sound_act | 0x1fe355 |
| mil_sound_dolg_res_0015 | -158.95, -4.75, -17.81 | None | active=sr_idle1; on_info={+mil_dolg_sound_11} sr_sound_act | 0x1fe4d4 |
| mil_scull_message1_restrictor | -149.99, -3.42, -3.82 | None | active=sr_idle1; on_info={+mil_scull_message1 +mil_dolg_final_task} sr_sound_act | 0x1fe653 |
| mil_scull_message2_restrictor | -146.47, -3.54, -3.86 | None | active=sr_idle1; on_info={+mil_lukash_dead +mil_dolg_final_task} sr_sound_act | 0x1fe7fa |
| camp_fire_0001 | 103.93, -12.55, 53.06 | None |  | 0x1feb69 |
| camp_fire_0000 | 38.75, -18.05, 348.83 | None |  | 0x1fee02 |
| camp_fire_0002 | 78.85, -7.58, 334.40 | None |  | 0x1ff09b |
| camp_fire_0003 | -176.82, -15.58, 375.63 | None |  | 0x1ff334 |
| camp_fire_0005 | -249.19, -21.86, 298.14 | None |  | 0x1ff5cd |
| camp_fire_0006 | -235.66, -12.12, 52.49 | None |  | 0x1ff866 |
| camp_fire_0007 | -219.17, -21.29, 203.01 | None |  | 0x1ffaff |
| camp_fire_0008 | 98.61, -0.25, 304.55 | None |  | 0x1ffd98 |
| camp_fire_0009 | 1.82, -6.29, -26.07 | None |  | 0x200031 |
| camp_fire_0010 | -91.76, -20.16, 218.37 | None |  | 0x2002ca |
| camp_fire_0011 | -351.20, -13.47, 396.93 | None |  | 0x200563 |
| camp_fire_0012 | -190.58, -15.50, 369.64 | None |  | 0x2007fc |
| camp_fire_0013 | -58.33, -9.87, 26.29 | None |  | 0x201317 |
| camp_fire_0014 | -220.19, -21.25, 199.00 | None |  | 0x2015b0 |
| camp_fire_0015 | -319.21, -21.83, 211.01 | None |  | 0x2026a7 |
| mil_space_restrictor_0001 | -274.21, -22.51, 266.72 | None | active=sr_idle; on_actor_inside=nil %+mil_village_bloodsucker3% | 0x20a32f |
| mil_space_restrictor_0002 | -269.24, -22.51, 241.80 | None | active=sr_idle; on_actor_inside=nil %+mil_village_bloodsucker1% | 0x20a43d |
| mil_space_restrictor_0003 | -303.77, -22.51, 213.47 | None | active=sr_idle; on_actor_inside=nil %+mil_village_bloodsucker2% | 0x20a54b |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
| spawn_restrictor.kostya_taynik_pda10_sr1@124 space_restrictor | -15.46, -3.87, -5.07 | 1593/283384 | scripts/spawn_restrictor.script:124 |
| spawn_restrictor.ktdt2_sr1@143 space_restrictor | -15.46, -3.87, -5.07 | 1593/283384 | scripts/spawn_restrictor.script:143 |
| spawn_restrictor.mil_zastava_spawn@488 space_restrictor | -359.20, -13.51, 392.99 | 1848/3385 | scripts/spawn_restrictor.script:488 |
| spawn_restrictor.naim_killer_mirim@563 space_restrictor | 137.06, -3.09, 400.73 | 1812/412803 | scripts/spawn_restrictor.script:563 |
| spawn_restrictor.ohota_polter_sr1@1589 space_restrictor | -303.25, -22.18, 212.45 | 1788/40498 | scripts/spawn_restrictor.script:1589 |
| spawn_restrictor.souls_house_sr1@1583 space_restrictor | -303.25, -22.18, 212.45 | 1788/40498 | scripts/spawn_restrictor.script:1583 |
| spawn_restrictor.volna_slavka_sr1@1533 space_restrictor | 105.20, -8.31, 167.50 | 1643/399671 | scripts/spawn_restrictor.script:1533 |
| spawn_restrictor.yakut_ograblen_sr1@1973 space_restrictor | -94.87, -20.74, 218.72 | 1734/219399 | scripts/spawn_restrictor.script:1973 |
