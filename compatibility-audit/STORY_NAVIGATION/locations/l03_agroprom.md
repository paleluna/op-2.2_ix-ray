# l03_agroprom

Статическая карта, не инструкция телепорта. Координаты — authored center; проходимость и условия проверяются обычной игрой.

## Переходы

| Переход / packet | Центр XYZ | Цель graph / заявленное имя | Story ID | Silent |
|---|---|---|---:|---|
| agroprom_marsh1 0x11b322 | -212.612, 2.728, -294.163 | marsh (marsh) / 173.600, 9.980, 575.300 | 97105 | False |
| exit_to_peshera_from_agroprom 0x11f249 | 259.440, 3.273, 76.413 | peshera (peshera) / -0.068, -2.069, -12.294 | 11503 | False |
| exit_to_escape_100 0x1229fa | 191.248, 0.246, -240.077 | l01_escape (L01_escape) / -134.290, 4.670, 224.490 | 9100 | False |
| exit_to_yantar_102 0x122ae2 | -129.028, 14.467, 199.999 | l08_yantar (L08_yantar) / -68.165, 1.669, -357.076 | 9102 | False |
| exit_to_agr_underground_02 0x12fe72 | -130.187, -2.910, -139.167 | l03u_agr_underground (l03u_agr_underground) / -129.051, -3.958, -139.810 | None | False |
| exit_to_agr_underground_03 0x12ffc0 | -105.931, -2.593, -143.629 | l03u_agr_underground (l03u_agr_underground) / -105.656, -3.968, -143.475 | None | False |
| exit_to_agr_underground_05 0x13010e | -76.888, -1.547, 12.659 | l03u_agr_underground (l03u_agr_underground) / -38.985, -3.895, 38.022 | None | False |
| exit_to_garbage_02 0x1333ea | 286.318, 0.327, 11.299 | l02_garbage (L02_Garbage) / -282.725, 3.489, -26.229 | 392 | False |

## Задачи с привязкой / подсказкой

| Задача | ID | Основание | Источник |
|---|---|---|---|
| Автоугонщик | ratcatcher_gta | explicit authored target or giver | configs/gameplay/tasks_akill.xml:5773 |
| Аномальные гранаты | anomaly_grenade | explicit authored target or giver | configs/gameplay/tasks_akill.xml:2687 |
| Диск для Адреналина | adrenalin_disk | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:136 |
| Документы для Сахарова | yan_scientist_find_case | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1239 |
| Записная книжка | yakut_help | explicit authored target or giver | configs/gameplay/tasks_new.xml:245 |
| Индивидуальная деятельность | individual_activity | explicit authored target or giver | configs/gameplay/tasks_oksana579.xml:922 |
| Кошки-мышки | cat_kulon | explicit authored target or giver | configs/gameplay/tasks_akill.xml:4373 |
| КПК Крота | agr_krot_PDA | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:767 |
| Мешок "плана" | mil_Svoboda_trader_plan | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:830 |
| Миниган | atp_propusk | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:2 |
| Найти Призрака | agroprom_find_stalker_phantom | identifier hint only | configs/gameplay/tasks_storyline.xml:1878 |
| Незаконный приказ | ratcatcher_order | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:899 |
| Необычная посылка | dan_grab | explicit authored target or giver | configs/gameplay/tasks_new.xml:217 |
| Оборона комплекса | adrenalin_oborona | explicit authored target or giver | configs/gameplay/tasks_akill.xml:716 |
| Очищение | arhara_ameba | explicit authored target or giver | configs/gameplay/tasks_akill.xml:5238 |
| Перевёртыши | adrenalin_obves | explicit authored target or giver | configs/gameplay/tasks_akill.xml:4327 |
| Получить информацию о Стрелке | agr_meet_krot_band | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1825 |
| Помочь сталкерам | agr_help_stalkers | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1890 |
| Резная шкатулка | adr_shkatulka | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:699 |
| Смертельная битва | mortal_kombat | explicit authored target or giver | configs/gameplay/tasks_akill.xml:4959 |
| Спасти Крота | agr_help_krot | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1908 |
| Тихий имитатор | silent_simulator | explicit authored target or giver | configs/gameplay/tasks_oksana579.xml:973 |
| Торговый представитель | sales_representative | explicit authored target or giver | configs/gameplay/tasks_oksana579.xml:944 |
| Узнать о судьбе Призрака | agr_find_ghost | identifier hint only | configs/gameplay/tasks_storyline.xml:1932 |
| Ультрадетектор | otsh_pda | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:884 |
| Услуга за услугу | sherstuk_ammo | explicit authored target or giver | configs/gameplay/tasks_akill.xml:843 |
| Хрупкий союз | volna_union | explicit authored target or giver | configs/gameplay/tasks_akill.xml:2396 |

## NPC: реальные места из all.spawn

| NPC / profile | XYZ | story ID | Packet |
|---|---|---:|---|
| agro_chsovoy_trezv / agro_chsovoy_trezv / agro_chsovoy_trezv | -88.11, -1.88, -312.61 | 19029 | 0x115fb5 |
| agro_piyn_soldier1 / agro_piyn_soldier1 / agro_piyn_soldier1 | -155.45, -0.08, -304.54 | None | 0x11642f |
| Капитан Сраламазалынский / trezv_kapitan / trezv_kapitan | -149.69, 4.19, -287.07 | 19030 | 0x1169d8 |
| agro_piyn_soldier2 / agro_piyn_soldier2 / agro_piyn_soldier2 | -150.48, -0.36, -303.73 | None | 0x116b7e |
| Капитан Сраламазалынский / piyan_kapitan / piyan_kapitan | -145.77, 0.12, -314.51 | None | 0x11720b |
| Муха / final_muxa / final_muxa | 196.09, 0.40, -243.67 | 19001 | 0x117b15 |
| Капитан с Агропрома / kapitan_agro / kapitan_agro | 243.43, 5.09, -242.31 | None | 0x117cd5 |
| Майор Кузнецов / kuzhetsov / kuzhetsov | 243.43, 5.09, -242.31 | None | 0x117e67 |
| Бармен / final_barman / final_barman | 238.58, 4.06, -243.51 | None | 0x117ff5 |
| Сахаров / final_saharov / final_saharov | 240.78, 4.58, -242.99 | None | 0x1181ae |
| О-Сознание Клёнов / final_klenov / final_klenov | 240.78, 4.58, -242.99 | None | 0x11837e |
| Генерал Воронин / final_voronin / final_voronin | 244.13, 5.38, -241.66 | None | 0x11852d |
| Полковник Петренко / final_petrenko / final_petrenko | 244.13, 5.38, -241.66 | 19003 | 0x1186e4 |
| Дэн / final_dan / final_dan | 247.93, 5.48, -241.31 | None | 0x1188a1 |
| Боров / final_borov / final_borov | 247.93, 5.48, -241.31 | None | 0x118a45 |
| Тень Монолита / final_shade_mono / final_shade_mono | 233.25, 1.64, -261.92 | None | 0x118bfb |
| Шахтёр / final_shaxter / final_shaxter | 234.58, 1.56, -260.77 | None | 0x118dbf |
| Отшельник / final_otshelnik / final_otshelnik | 247.93, 5.48, -241.31 | 19002 | 0x118f79 |
| Аким / final_akim / final_akim | 236.86, 1.28, -257.22 | None | 0x119138 |
| Холод / final_holod / final_holod | 233.39, 1.84, -262.83 | None | 0x1192db |
| Химера / final_chimaera / final_chimaera | 236.41, 1.23, -256.76 | None | 0x11948c |
| Колмогор / final_kolmogor / final_kolmogor | 238.40, 1.99, -261.27 | None | 0x119641 |
| Леон / final_ara / final_ara | 235.25, 1.56, -260.60 | None | 0x1197f4 |
| Лукаш / final_lukash / final_lukash | 239.61, 1.71, -259.41 | None | 0x119993 |
| Крот / final_krot / final_krot | 241.96, 3.79, -267.07 | None | 0x119b3e |
| Призрак / final_prizrak / final_prizrak | 212.14, 0.59, -247.77 | 19005 | 0x119cf6 |
| Доктор / final_dok_arh / final_dok_arh | 213.76, 0.78, -246.26 | 19006 | 0x119eae |
| Пилигрим / final_piligrim / final_piligrim | 212.26, 0.49, -251.93 | 19007 | 0x11a05c |
| Клык / final_kluk / final_kluk | 193.91, 0.34, -240.51 | None | 0x11a218 |
| Архара / final_arhara / final_arhara | 249.33, 3.29, -258.69 | 19004 | 0x11a3ca |
| agro_voen1_desant1 / agro_voen1_desant1 / dark_sold_atak1 | -74.61, -1.41, -178.84 | None | 0x11c668 |
| agro_voen1_desant2 / agro_voen1_desant2 / dark_sold_atak2 | -74.61, -1.41, -178.84 | None | 0x11c84a |
| agro_voen1_desant3 / agro_voen1_desant3 / dark_sold_atak3 | -74.61, -1.41, -178.84 | None | 0x11ca25 |
| agro_voen1_desant4 / agro_voen1_desant4 / dark_sold_atak4 | -74.61, -1.41, -178.84 | None | 0x11cc07 |
| agro_voen1_desant5 / agro_voen1_desant5 / dark_sold_atak5 | -75.55, -1.24, -174.20 | None | 0x11cde2 |
| agro_voen1_desant6 / agro_voen1_desant6 / dark_sold_atak5 | -75.55, -1.24, -174.20 | None | 0x11cfc4 |
| agro_voen2_desant1 / agro_voen2_desant1 / dark_sold_atak1 | -175.82, 5.32, -182.80 | None | 0x11d2af |
| agro_voen2_desant2 / agro_voen2_desant2 / dark_sold_atak2 | -175.82, 5.32, -182.80 | None | 0x11d491 |
| agro_voen2_desant3 / agro_voen2_desant3 / dark_sold_atak3 | -175.82, 5.32, -182.80 | None | 0x11d66c |
| agro_voen2_desant4 / agro_voen2_desant4 / dark_sold_atak4 | -177.12, 5.32, -184.15 | None | 0x11d847 |
| agro_voen2_desant5 / agro_voen2_desant5 / dark_sold_atak5 | -177.12, 5.32, -184.15 | None | 0x11da29 |
| agro_voen2_desant6 / agro_voen2_desant6 / dark_sold_atak5 | -178.62, -0.00, -172.59 | None | 0x11dc0b |
| agro_voen2_desant7 / agro_voen2_desant7 / dark_sold_atak5 | -182.16, 2.88, -194.58 | None | 0x11dde6 |
| agro_voen2_desant8 / agro_voen2_desant8 / dark_sold_atak5 | -175.40, 7.38, -156.23 | None | 0x11dfc1 |
| Седой / agro_mobil_torgash / agro_mobil_torgash | 102.98, 0.54, 54.67 | None | 0x11e19c |
| Гек / gek / gek | -171.84, 0.60, -305.51 | 14007 | 0x11e6ad |
| Чук / chuk / chuk | -171.84, 0.60, -305.51 | 14006 | 0x11e7e8 |
| mono_agro1 / mono_agro1 / blizn_krug | -146.89, -0.66, -303.89 | None | 0x11ea22 |
| mono_agro2 / mono_agro2 / blizn_krug | -146.89, -0.66, -303.89 | None | 0x11ebb8 |
| mono_agro3 / mono_agro3 / blizn_krug | -146.89, -0.66, -303.89 | None | 0x11ed4e |
| mono_agro4 / mono_agro4 / blizn_krug | -146.89, -0.66, -303.89 | None | 0x11eee4 |
| Адреналин / agro_adrenalin / agro_adrenalin | 43.87, 7.50, -17.65 | 9903 | 0x11f359 |
| sniper_agro_boev_1 / sniper_agro_boev_1 / boev_sniper1 | 55.95, 15.03, 152.06 | None | 0x11f515 |
| sniper_agro_boev_2 / sniper_agro_boev_2 / boev_sniper1 | 83.37, 15.56, 162.17 | None | 0x11f724 |
| sniper_agro_boev_3 / sniper_agro_boev_3 / boev_sniper2 | -33.45, 10.22, 161.59 | None | 0x11f933 |
| sniper_agro_boev_4 / sniper_agro_boev_4 / boev_sniper2 | 68.08, 15.58, 163.02 | None | 0x11fb42 |
| Архара / yakut_agro / yakut_agro | -157.10, 0.13, -300.11 | 9630 | 0x11fd51 |
| stalker_yakut1 / stalker_yakut1 / vert_zimovie_stalker_1 | -157.25, 0.19, -307.21 | None | 0x11fef3 |
| stalker_yakut2 / stalker_yakut2 / vert_zimovie_stalker_1 | -149.12, -0.09, -308.69 | None | 0x120091 |
| stalker_yakut3 / stalker_yakut3 / zimovie_stalker_4 | -147.45, -0.55, -305.72 | None | 0x12022f |
| stalker_yakut4 / stalker_yakut4 / zimovie_stalker_5 | -148.49, -0.51, -303.03 | None | 0x1203c8 |
| stalker_yakut5 / stalker_yakut5 / military_neytral_stalk6 | -151.21, -0.26, -302.01 | None | 0x120561 |
| Иващенко / military_ecolog_agro1 / military_ecolog_agro1 | -144.93, 10.00, -198.27 | 9631 | 0x120700 |
| military_ecolog1_agro2 / military_ecolog1_agro2 / military_ecolog_agro2 | -133.17, 10.00, -197.05 | None | 0x1208a7 |
| military_ecolog2_agro2 / military_ecolog2_agro2 / military_ecolog_agro2 | -139.77, 10.00, -202.80 | None | 0x120a4f |
| agro_military1 / agro_military1 / agro_military1 | -125.98, 7.50, -206.75 | None | 0x120bf7 |
| agro_military2 / agro_military2 / agro_military1 | -121.89, 5.00, -200.81 | None | 0x120df6 |
| agro_military3 / agro_military3 / agro_military1 | -126.26, 2.49, -206.55 | None | 0x120ff5 |
| agro_military4 / agro_military4 / agro_military1 | -151.21, 5.00, -201.37 | None | 0x1211f4 |
| agro_military5 / agro_military5 / agro_military1 | -156.82, 7.50, -206.53 | None | 0x1213f3 |
| agro_military6 / agro_military6 / agro_military1 | -156.60, 10.00, -200.30 | None | 0x1215f2 |
| agro_military7 / agro_military7 / agro_military1 | -156.36, 10.00, -192.32 | None | 0x1217f1 |
| agro_military8 / agro_military8 / agro_military1 | -121.23, 10.00, -193.36 | None | 0x1219f0 |
| agro_military9 / agro_military9 / agro_military2 | -138.41, -0.20, -183.85 | None | 0x121bef |
| agro_military10 / agro_military10 / agro_military2 | -142.27, -0.20, -185.22 | None | 0x121dee |
| agro_military11 / agro_military11 / agro_military2 | -136.25, -0.00, -194.86 | None | 0x121ff0 |
| agro_military12 / agro_military12 / agro_military2 | -142.66, -0.00, -194.85 | None | 0x1221f2 |
| agro_military13 / agro_military13 / agro_military2 | -126.56, -0.00, -200.74 | None | 0x1223f4 |
| agro_military14 / agro_military14 / agro_military2 | -152.36, -0.00, -196.94 | None | 0x1225f6 |
| agro_military15 / agro_military15 / agro_military2 | -151.21, -0.00, -200.98 | None | 0x1227f8 |
| agr_nii_commander / agr_nii_commander / agr_soldier_commander | -146.95, 10.00, -201.54 | None | 0x1273d5 |
| agr_nii_soldier1 / agr_nii_soldier1 / agr_soldier_regular | -127.30, -0.20, -179.03 | None | 0x1275ab |
| agr_nii_soldier2 / agr_nii_soldier2 / agr_soldier_regular | -114.32, -0.20, -191.36 | None | 0x127777 |
| agr_nii_soldier3 / agr_nii_soldier3 / agr_soldier_regular | -154.30, -0.00, -193.54 | None | 0x127943 |
| agr_nii_soldier4 / agr_nii_soldier4 / agr_soldier_regular | -124.16, -0.00, -194.07 | None | 0x127b0f |
| agr_nii_soldier5 / agr_nii_soldier5 / agr_soldier_regular | -150.69, 10.00, -194.62 | None | 0x127cdb |
| agr_nii_soldier7 / agr_nii_soldier7 / agr_soldier_regular | -152.04, 5.00, -194.08 | None | 0x127ea7 |
| agr_nii_soldier8 / agr_nii_soldier8 / agr_soldier_regular | -180.41, -0.00, -183.78 | None | 0x128073 |
| agr_nii_soldier9 / agr_nii_soldier9 / agr_soldier_regular | -124.46, 5.00, -193.19 | None | 0x12823f |
| agr_nii_soldier10 / agr_nii_soldier10 / agr_soldier_regular | -137.70, 10.00, -194.33 | None | 0x12840b |
| agr_tower3_soldier / agr_tower3_soldier / agr_soldier_sniper | -195.90, 7.39, -224.09 | None | 0x128816 |
| agr_tower2_soldier / agr_tower2_soldier / agr_soldier_sniper | -107.66, 7.39, -206.49 | None | 0x128cbb |
| agr_tower1_soldier / agr_tower1_soldier / agr_soldier_sniper | -107.06, 7.39, -137.00 | None | 0x128e96 |
| agr_zastava1_soldier1 / agr_zastava1_soldier1 / agr_soldier_regular | -139.96, 0.35, -38.01 | None | 0x129148 |
| agr_zastava1_soldier2 / agr_zastava1_soldier2 / agr_soldier_regular | -139.62, 0.35, -34.79 | None | 0x1292a0 |
| agr_zastava2_soldier2 / agr_zastava2_soldier2 / agr_soldier_regular | -6.33, -1.71, -165.30 | None | 0x1293f8 |
| agr_zastava2_soldier3 / agr_zastava2_soldier3 / agr_soldier_regular | -6.73, -1.50, -163.70 | None | 0x129550 |
| agr_zastava2_soldier1 / agr_zastava2_soldier1 / agr_soldier_regular | -4.93, -1.51, -163.94 | None | 0x1296a8 |
| agr_nii_soldier16 / agr_nii_soldier16 / agr_soldier_regular | -158.11, -0.20, -184.92 | None | 0x1299cd |
| agr_nii_soldier17 / agr_nii_soldier17 / agr_soldier_regular | -128.45, -0.20, -178.13 | None | 0x129b9a |
| agr_road_patrol_soldier1 / agr_road_patrol_soldier1 / agr_soldier_regular | -5.04, -0.90, -161.78 | None | 0x129d67 |
| agr_road_patrol_soldier_0000 / agr_road_patrol_soldier_0000 / agr_soldier_regular | -4.22, -1.37, -163.25 | None | 0x129ec2 |
| agr_factory_defence_stalker1 / agr_factory_defence_stalker1 / agr_stalker_general | 46.22, -0.20, 33.30 | None | 0x12a5ff |
| agr_factory_defence_stalker2 / agr_factory_defence_stalker2 / agr_stalker_general | 54.16, 0.00, 42.75 | None | 0x12a790 |
| agr_factory_defence_stalker3 / agr_factory_defence_stalker3 / agr_stalker_general | 32.04, 0.00, 31.14 | None | 0x12a921 |
| agr_factory_defence_stalker4 / agr_factory_defence_stalker4 / agr_stalker_general | 55.72, 0.00, 27.09 | None | 0x12aab3 |
| agr_factory_assault_soldier2 / agr_factory_assault_soldier2 / agr_soldier_regular | 55.65, -0.20, -22.17 | None | 0x12ad38 |
| agr_factory_assault_soldier3 / agr_factory_assault_soldier3 / agr_soldier_regular | 51.81, 0.00, -19.12 | None | 0x12aec9 |
| agr_factory_assault_soldier4 / agr_factory_assault_soldier4 / agr_soldier_regular | 58.06, -0.20, -23.08 | None | 0x12b05a |
| agr_factory_assault_soldier5 / agr_factory_assault_soldier5 / agr_soldier_regular | -7.20, -0.20, 27.49 | None | 0x12b1eb |
| agr_factory_assault_soldier6 / agr_factory_assault_soldier6 / agr_soldier_regular | -8.67, -0.20, 26.26 | None | 0x12b37c |
| agr_factory_assault_soldier7 / agr_factory_assault_soldier7 / agr_soldier_regular | 1.73, -0.22, 33.09 | None | 0x12b50c |
| agr_factory_defence_stalker5 / agr_factory_defence_stalker5 / agr_stalker_general | 81.67, -0.00, 32.69 | None | 0x12b69c |
| agr_factory_defence_stalker6 / agr_factory_defence_stalker6 / agr_stalker_general | 36.38, -0.20, 35.46 | None | 0x12b82d |
| agr_defector_stalker1 / agr_defector_stalker1 / agr_stalker_general | 241.88, 0.32, -4.64 | None | 0x12bf8a |
| Крот / agr_krot / agr_krot | 36.35, 2.50, -14.49 | 302 | 0x12c17a |
| agr_factory_hold_soldier1 / agr_factory_hold_soldier1 / agr_soldier_regular | -4.15, 0.10, -8.99 | None | 0x12c375 |
| agr_factory_hold_soldier3 / agr_factory_hold_soldier3 / agr_soldier_regular | -4.61, 0.00, -9.93 | None | 0x12c4d1 |
| agr_factory_hold_soldier2 / agr_factory_hold_soldier2 / agr_soldier_regular | -3.24, 0.00, -9.96 | None | 0x12c62d |
| agr_factory_spetsnaz1 / agr_factory_spetsnaz1 / agr_soldier_specnaz | 76.17, 0.00, 25.07 | None | 0x12ccb0 |
| agr_factory_spetsnaz2 / agr_factory_spetsnaz2 / agr_soldier_specnaz | 73.78, 0.00, 25.12 | None | 0x12ce90 |
| agr_factory_spetsnaz3 / agr_factory_spetsnaz3 / agr_soldier_specnaz | 72.58, 0.00, 25.07 | None | 0x12d05c |
| agr_factory_spetsnaz4 / agr_factory_spetsnaz4 / agr_soldier_specnaz | 75.17, 0.00, 25.19 | None | 0x12d228 |
| agr_factory_spetsnaz5 / agr_factory_spetsnaz5 / agr_soldier_specnaz | 76.85, -0.01, 52.47 | None | 0x12d3f4 |
| agr_factory_spetsnaz6 / agr_factory_spetsnaz6 / agr_soldier_specnaz | 75.16, 0.03, 52.88 | None | 0x12d5c0 |
| agr_factory_spetsnaz7 / agr_factory_spetsnaz7 / agr_soldier_specnaz | 73.29, 0.03, 52.89 | None | 0x12d78c |
| agr_factory_spetsnaz8 / agr_factory_spetsnaz8 / agr_soldier_specnaz | 71.21, 0.03, 53.19 | None | 0x12d958 |
| agr_factory_assault_soldier1 / agr_factory_assault_soldier1 / agr_soldier_regular | 52.52, -0.20, -21.80 | None | 0x12db24 |
| agr_factory_assault_soldier8 / agr_factory_assault_soldier8 / agr_soldier_regular | -5.03, -0.20, 24.80 | None | 0x12dcb4 |
| agr_stalker_0000 / agr_stalker_0000 / agr_stalker_general | 69.75, 0.77, 23.03 | None | 0x12e84f |
| agr_stalker_0001 / agr_stalker_0001 / agr_stalker_general | 16.66, -0.20, 31.61 | None | 0x12e97a |
| agr_stalker_0002 / agr_stalker_0002 / agr_stalker_general | 10.31, 0.95, -9.65 | None | 0x12eaa5 |
| agr_stalker_0003 / agr_stalker_0003 / agr_stalker_general | 75.23, 0.00, 40.24 | None | 0x12ebd0 |
| agr_stalker_0004 / agr_stalker_0004 / agr_soldier_regular | 6.29, -0.05, -12.96 | None | 0x12ecfb |
| Дезертир / agr_ratcatcher / agr_ratcatcher | -197.20, 2.57, 86.83 | 370 | 0x12ef16 |
| agr_factory_defence_stalker5_0000 / agr_factory_defence_stalker5_0000 / agr_stalker_general | 77.39, -0.00, 31.37 | None | 0x131956 |
| agr_factory_defence_stalker5_0001 / agr_factory_defence_stalker5_0001 / agr_stalker_general | 66.67, 0.00, 38.19 | None | 0x131aec |
| agr_factory_defence_stalker5_0002 / agr_factory_defence_stalker5_0002 / agr_stalker_general | 83.22, -0.00, 35.45 | None | 0x131c82 |
| agr_stalker_0005 / agr_stalker_0005 / agr_stalker_general | 61.56, 1.25, 8.23 | None | 0x131ef9 |
| agr_stalker / agr_stalker / agr_soldier_regular | -193.40, 0.00, -126.02 | None | 0x1337b0 |
| agr_stalker_0006 / agr_stalker_0006 / agr_soldier_regular | -150.17, -0.20, -142.57 | None | 0x13394b |
| agr_stalker_0007 / agr_stalker_0007 / agr_soldier_regular | -113.21, 0.00, -196.70 | None | 0x133b02 |
| agr_stalker_0008 / agr_stalker_0008 / agr_soldier_regular | -185.04, 0.00, -128.57 | None | 0x133cb9 |
| agr_stalker_0009 / agr_stalker_0009 / agr_soldier_regular | -112.73, -0.00, -147.62 | None | 0x133e5e |
| agr_stalker_0010 / agr_stalker_0010 / agr_soldier_regular | -133.90, 0.00, -145.34 | None | 0x134003 |
| agr_road_patrol_not_gul_1 / agr_road_patrol_not_gul_1 / agr_soldier_regular | 81.50, 0.44, -117.77 | None | 0x136fe5 |
| agr_road_patrol_not_gul_1_0000 / agr_road_patrol_not_gul_1_0000 / agr_soldier_regular | 235.12, 0.31, -10.43 | None | 0x1372ca |
| agr_road_patrol_not_gul_1_0001 / agr_road_patrol_not_gul_1_0001 / agr_soldier_regular | 234.13, 0.31, -10.54 | None | 0x13b95b |
| agr_road_patrol_not_gul_1_0002 / agr_road_patrol_not_gul_1_0002 / agr_soldier_regular | 231.77, 0.31, -10.08 | None | 0x13bb81 |
| Прапорщик Шерстюк / sak_military_stalker / sak_military_stalker | 22.68, -2.10, -222.22 | 9506 | 0x13c3c9 |

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|
| soldier_v_piyanux_restrictor | -151.73, -0.29, -305.00 | None | cfg=scripts\agr\soldier_v_piyanux_restrictor.ltx | 0x1168e2 |
| kep_trezv_piyan_restrictor | -144.94, 0.12, -315.57 | None | cfg=scripts\agr\kep_trezv_piyan_restrictor.ltx | 0x1173d7 |
| petrenko_chel_dell_restrictor | 239.58, 4.84, -241.62 | None | active=sr_idle; on_npc_in_zone=19003 \|petrenko_chel_dell_restrictor\| nil %+udalyem_chel_1vert +komanda_gg_posadka =arhara_dialog.delete_ludi_vert1% | 0x11a57c |
| otshel_chel_dell_restrictor | 233.10, 1.80, -262.73 | None | active=sr_idle; on_npc_in_zone=19002 \|otshel_chel_dell_restrictor\| nil %+vert2_final_otlet =arhara_dialog.delete_ludi_vert2% | 0x11a6e2 |
| muxa_chel_dell_restrictor | 239.12, 4.30, -243.05 | None | active=sr_idle; on_npc_in_zone=19001 \|muxa_chel_dell_restrictor\| nil %+vert1_final_otlet =arhara_dialog.delete_gpuppa% | 0x11a82f |
| arh_dell_restrictor | 242.98, 4.20, -244.84 | None | active=sr_idle; on_npc_in_zone=19004 \|arh_dell_restrictor\| nil %+spawnim_final_kluk =arhara_dialog.imitat_tele_final1_dell =arhara_dialog.final_arhara_dell =arhara_dialog.spawn_teleport_final_vorota =arhara_dialog.arh_finish_sms1% | 0x11a974 |
| agro_final_musik_restrictor | 218.31, 0.55, -253.86 | None | cfg=scripts\agr\agr_final_musik_restrictor.ltx | 0x11ab23 |
| dell_kluk_final_restrictor | 16.43, 29.45, 19.68 | None | active=sr_idle; on_actor_inside={+final_agro_kluk_ok_start} nil %=arhara_dialog.dell_kluk_final% | 0x11ac16 |
| fin_priz_dell_restrictor | 267.76, 5.71, -245.11 | None | active=sr_idle; on_npc_in_zone=19005 \|fin_priz_dell_restrictor\| nil %+spawn_final_arhara =arhara_dialog.delete_final_prizrak =arhara_dialog.sp_imit_tele_final1 =arhara_dialog.proschalnoe_sms1% | 0x11ad46 |
| fin_dok_dell_restrictor | 267.76, 5.71, -245.11 | None | active=sr_idle; on_npc_in_zone=19006 \|fin_dok_dell_restrictor\| nil %=arhara_dialog.delete_final_dok_arh =arhara_dialog.proschalnoe_sms2% | 0x11aed4 |
| fin_pili_dell_restrictor | 267.76, 5.71, -245.11 | None | active=sr_idle; on_npc_in_zone=19007 \|fin_pili_dell_restrictor\| nil %=arhara_dialog.delete_final_piligrim =arhara_dialog.proschalnoe_sms3% | 0x11b029 |
| arh2_dell2_restrictor | 267.76, 5.71, -245.11 | None | active=sr_idle; on_npc_in_zone=19004 \|arh2_dell2_restrictor\| nil %=arhara_dialog.spawn_teleport_final_vorota  =arhara_dialog.final_arhara_dell =arhara_dialog.imitat_tele_final1_dell =arhara_dialog.proschalnoe_sms4% | 0x11b181 |
| agro_zone_perexod_restrictor | -212.48, 2.51, -292.77 | None | active=sr_idle; on_actor_inside={+otkput_march_perexod} nil %=sak.add_new_agroprom_to_marsh1 =arhara_dialog.agro_boloto_imitator =arhara_dialog.razved_karta_dell% | 0x11b3f4 |
| agro_torgash_sms_restrictor | 166.94, 0.37, 4.36 | None | active=sr_idle; on_actor_inside={+agroprom_military_case_have} nil %+agr_sedoy_vert_letit =arhara_dialog.agro_torgash_sms% | 0x11e45c |
| gek_and_chuk_restr | -3.63, -0.22, -5.10 | None | cfg=scripts\agr\agr_gek_and_chuk_restr.ltx | 0x11e5a7 |
| agr_space_restrictor | 82.39, -0.05, 47.98 | None | active=sr_idle1; on_info={+agr_factory_spawn_spetsnaz} sr_idle2 | 0x127157 |
| agr_nii_space_restrictor | -150.80, 11.16, -180.13 | 321 | active=sr_idle; on_info={+agroprom_military_case_have} nil %+agr_nii_helicopter_atack% | 0x1286d2 |
| agr_space_restrictor_tower1 | -107.43, 6.07, -137.18 | None | cfg=scripts\agr\agr_space_restrictor_tower1.ltx | 0x1289f1 |
| agr_space_restrictor_tower2 | -108.32, 7.22, -206.16 | None |  | 0x128b05 |
| agr_space_restrictor_tower3 | -195.65, 5.86, -224.24 | None |  | 0x128be0 |
| agr_collector_entrance1 | -76.22, 2.07, 12.04 | 311 |  | 0x129071 |
| agr_captains_chamber_location | -180.00, 1.60, -177.00 | 306 |  | 0x1298f0 |
| agr_nii_heli_zone | -193.88, 0.35, -108.82 | None |  | 0x12a021 |
| agr_collector_entrance2 | -47.05, 0.32, -38.31 | 312 |  | 0x12a127 |
| agr_collector_entrance3 | -37.98, 0.66, 39.23 | 313 |  | 0x12a1fe |
| agr_collector_entrance4 | -78.88, 11.98, -112.34 | 314 |  | 0x12a2d5 |
| agr_collector_entrance5 | -106.69, 0.32, -142.57 | 315 |  | 0x12a3ac |
| agr_collector_entrance6 | -129.77, 0.32, -138.22 | 316 |  | 0x12a483 |
| agr_factory_assault_trigger | 22.13, 4.59, 10.66 | None | cfg=scripts\agr\agr_factory_assault_trigger.ltx | 0x12ac44 |
| agr_factory_skirmish | 58.92, -0.20, -8.65 | None |  | 0x12bc57 |
| agr_factory_assault_bld | -3.87, 2.50, 15.80 | None |  | 0x12be51 |
| agr_factory_krot | 15.22, -0.20, -14.11 | None |  | 0x12c789 |
| agr_factory_hold_restrictor | 13.24, -0.20, -15.02 | None |  | 0x12c859 |
| agr_krot_combat_trigger | -5.48, 4.43, -10.16 | None | cfg=scripts\agr\agr_krot_combat_trigger.ltx | 0x12ca4d |
| agr_krot_help_trigger | -40.13, 0.00, -2.26 | None | active=sr_idle; on_actor_inside=nil %=agr_krot_sos_1_2% | 0x12df44 |
| agr_factory_skirmish1_location | 48.60, -0.20, 31.96 | 303 |  | 0x12e0d3 |
| agr_factory_heli_zone | 13.66, 8.66, 55.48 | None |  | 0x12e191 |
| agr_swamp_spot | -197.30, 5.50, 90.97 | 304 |  | 0x12e781 |
| agr_factory_radio_spammer | 40.01, 11.76, -12.01 | None | cfg=scripts\agr\agr_factory_radio_spammer.ltx | 0x12ee26 |
| agr_factory_location | 16.18, 9.26, 5.65 | 320 | active=sr_idle; on_info={+agr_help_krot_start =gulag_empty(agr_factory_hold)} nil %+agr_help_krot_done% | 0x12f0b1 |
| agr_nii_sr_building | -138.72, 8.50, -197.78 | None |  | 0x131114 |
| agr_nii_3_floor | -139.18, 13.83, -198.98 | None |  | 0x131400 |
| agr_factory_skirmish_defence | 51.11, -0.20, 32.61 | None | active=sr_idle; on_actor_inside={+agr_krot_band_start} nil %+agr_meet_krot_band_done% | 0x131591 |
| agr_gunslinger_collector_entrance | -75.06, 1.78, 9.56 | 301 |  | 0x131e18 |
| agr_space_restrictor_0001 | 174.89, 0.31, 3.20 | None | cfg=scripts\agr\agr_space_restrictor_0001.ltx | 0x132578 |
| agr_space_restrictor_0002 | 68.72, 0.00, 21.89 | None |  | 0x132668 |
| camp_fire_0001 | 251.25, 0.48, 71.43 | None |  | 0x134385 |
| agr_patrol_1_space_restrictor | 9.27, 0.37, -154.06 | None |  | 0x136ef7 |
| agr_patrol_not_gulag_restr | 83.98, 0.36, -119.11 | None |  | 0x137210 |
| agr_patrol_not_gulag_restr_2 | 241.28, 0.31, -8.13 | None |  | 0x1374fc |
| agr_space_restrictor_0004 | -139.83, -0.20, -140.77 | None | active=sr_idle; on_info={+agroprom_military_case_have} sr_idle@1 | 0x1375b8 |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
| braad_test.spawn_ag_restr@829 space_restrictor | -163.70, 0.33, -299.45 | 447/73168 | scripts/braad_test.script:829 |
| chess_rest.message_lightning@169 space_restrictor | 124.66, 14.14, 64.57 | 495/358171 | scripts/chess_rest.script:169 |
| chess_rest.sergeant_debt_sr@437 space_restrictor | 64.60, 0.16, -250.59 | 634/300315 | scripts/chess_rest.script:437 |
| ratcatcher_gta.jila_saper_done@133 space_restrictor | 192.36, -0.20, 40.61 | 498/404181 | scripts/akill/ratcatcher_gta.script:133 |
| restr_spawn.agro_muxa_sms1_sr@973 space_restrictor | 198.17, 0.70, -238.11 | 692/406637 | scripts/restr_spawn.script:973 |
| restr_spawn.agro_tainik_norman_sr@949 space_restrictor | -35.93, 4.71, 47.43 | 672/202423 | scripts/restr_spawn.script:949 |
| restr_spawn.final_agro_boltobny_sr@982 space_restrictor | 51.47, 0.17, -136.99 | 427/288469 | scripts/restr_spawn.script:982 |
| restr_spawn.narod_napilsy_sms_sr@961 space_restrictor | -158.64, 1.08, -311.79 | 447/78198 | scripts/restr_spawn.script:961 |
| restr_spawn.sms_girl3_nachalo_sr@967 space_restrictor | 23.22, 20.71, 24.91 | 464/262638 | scripts/restr_spawn.script:967 |
| restr_spawn.sms_kuznets_sr@955 space_restrictor | -145.44, -0.30, -310.47 | 658/92357 | scripts/restr_spawn.script:955 |
| spawn_restrictor.agro_journal_sr1@1666 space_restrictor | -153.40, 1.10, -176.16 | 669/84342 | scripts/spawn_restrictor.script:1666 |
| spawn_restrictor.agro_kompromat_palevo_sr@1251 space_restrictor | -137.10, 1.39, -322.02 | 658/101522 | scripts/spawn_restrictor.script:1251 |
| spawn_restrictor.kot_agro_mono_sr@1988 space_restrictor | -144.39, -0.68, -306.91 | 447/93861 | scripts/spawn_restrictor.script:1988 |
| spawn_restrictor.ne_shelmuy_sr@446 space_restrictor | 178.75, -0.20, 45.01 | 497/397077 | scripts/spawn_restrictor.script:446 |
| spawn_restrictor.ohota_tushkan_sr1@1573 space_restrictor | 188.07, -0.20, 45.48 | 498/402179 | scripts/spawn_restrictor.script:1573 |
| spawn_restrictor.pda_krota_sr@435 space_restrictor | 255.36, -0.01, 78.72 | 498/428854 | scripts/spawn_restrictor.script:435 |
| spawn_restrictor.varg_npc_sr1@1894 space_restrictor | -35.43, 9.43, -5.79 | 486/205055 | scripts/spawn_restrictor.script:1894 |
| spawn_restrictor.varg_support_sr1@1904 space_restrictor | 126.99, 14.14, 66.76 | 495/359512 | scripts/spawn_restrictor.script:1904 |
