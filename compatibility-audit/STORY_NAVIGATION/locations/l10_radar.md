# l10_radar

Статическая карта, не инструкция телепорта. Координаты — authored center; проходимость и условия проверяются обычной игрой.

## Переходы

| Переход / packet | Центр XYZ | Цель graph / заявленное имя | Story ID | Silent |
|---|---|---|---:|---|
| radar_level_changer_to_warlab 0x23d651 | 306.610, -39.381, -25.502 | warlab (warlab) / 0.656, 10.430, 22.889 | 97094 | False |
| exit_to_yantar_108 0x23f81b | -33.836, 4.166, -92.702 | l08_yantar (L08_yantar) / 176.820, 14.040, 81.320 | 9108 | False |
| exit_to_darkvalley_107 0x23f936 | 660.286, -43.876, 168.832 | l04_darkvalley (L04_darkvalley) / 1.794, -2.922, -15.338 | 9107 | False |
| exit_to_military_01 0x250826 | 562.426, -53.763, -421.762 | l07_military (L07_Military) / 138.672, -8.008, 432.792 | 1008 | False |
| exit_to_pripyat_01 0x250964 | 382.296, -33.287, 162.178 | l11_pripyat (L11_Pripyat) / 34.865, -2.160, -290.553 | 1007 | False |
| exit_to_bunker_01 0x25ca5c | 147.630, -9.270, -32.658 | l10u_bunker (l10u_bunker) / 0.054, -7.387, -82.571 | None | False |

## Задачи с привязкой / подсказкой

| Задача | ID | Основание | Источник |
|---|---|---|---|
| "Золотой ломоть" | gold_art | explicit authored target or giver | configs/gameplay/tasks_new.xml:676 |
| Близкий контакт | ohota_burer | explicit authored target or giver | configs/gameplay/tasks_akill.xml:957 |
| Дневники монолитовца | tri_tainik | explicit authored target or giver | configs/gameplay/tasks_new.xml:696 |
| Игрушки | sak_kukla | explicit authored target or giver | configs/gameplay/tasks_akill.xml:5259 |
| Капкан для Зверя | prizrak_zver | explicit authored target or giver | configs/gameplay/tasks_new.xml:384 |
| Капкан для Зверя, часть 2 | prizrak_finalzver | explicit authored target or giver | configs/gameplay/tasks_new.xml:412 |
| Кротовая нора | volna_sak | explicit authored target or giver | configs/gameplay/tasks_akill.xml:3108 |
| Курьерская доставка | doc_need | explicit authored target or giver | configs/gameplay/tasks_new.xml:1144 |
| Между молотом и наковальней | sak_gold_fish | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1028 |
| Отключить Выжигатель Мозгов | bar_radar_deactivate | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:2211 |
| Охота в Ржавом лесу | akill_kontr_radar | identifier hint only | configs/gameplay/tasks_akill.xml:69 |
| Пение воробьёв | embt_sak1 | explicit authored target or giver | configs/gameplay/tasks_snp.xml:1226 |
| План Выжигателя | prizrak_tainiy | explicit authored target or giver | configs/gameplay/tasks_new.xml:648 |
| Поиск данных: рецепты | sak_reward_outfit | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1070 |
| Призрачная надежда | yakut_true | explicit authored target or giver | configs/gameplay/tasks_new.xml:369 |
| Прощальная записка | treasure_sysh | explicit authored target or giver | configs/gameplay/tasks_new.xml:467 |
| Сейф | sak_find_seif | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1049 |
| Хрупкий союз | volna_union | explicit authored target or giver | configs/gameplay/tasks_akill.xml:2396 |
| Ящик с инструментом | sak_repair_box | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1008 |

## NPC: реальные места из all.spawn

| NPC / profile | XYZ | story ID | Packet |
|---|---|---:|---|
| nebo_kurier / nebo_kurier / nebo_kurier | 150.90, -9.09, -24.56 | None | 0x23d4c1 |
| Паук / radar_monolit_pechatka / radar_monolit_pechatka | 597.63, -50.32, 12.35 | None | 0x23d94d |
| Витамин / radar_vitamin / radar_vitamin | 570.46, -53.48, -404.92 | 9980 | 0x23db6f |
| radar_svoboda_reyd1 / radar_svoboda_reyd1 / radar_svoboda_reyd1 | 576.03, -52.85, -420.25 | None | 0x23dd38 |
| radar_svoboda_reyd2 / radar_svoboda_reyd2 / radar_svoboda_reyd2 | 576.03, -52.85, -420.25 | None | 0x23df06 |
| radar_svoboda_reyd3 / radar_svoboda_reyd3 / radar_svoboda_reyd3 | 576.03, -52.85, -420.25 | None | 0x23e0d4 |
| radar_svoboda_reyd4 / radar_svoboda_reyd4 / radar_svoboda_reyd4 | 576.03, -52.85, -420.25 | None | 0x23e2af |
| radar_svoboda_reyd5 / radar_svoboda_reyd5 / radar_svoboda_reyd5 | 576.03, -52.85, -420.25 | None | 0x23e47d |
| radar_svoboda_reyd6 / radar_svoboda_reyd6 / radar_svoboda_reyd6 | 555.35, -51.24, -407.92 | None | 0x23e646 |
| radar_svoboda_reyd7 / radar_svoboda_reyd7 / radar_svoboda_reyd7 | 555.35, -51.24, -407.92 | None | 0x23e80f |
| radar_svoboda_reyd8 / radar_svoboda_reyd8 / radar_svoboda_reyd8 | 555.35, -51.24, -407.92 | None | 0x23e9d8 |
| radar_svoboda_reyd9 / radar_svoboda_reyd9 / radar_svoboda_reyd9 | 555.35, -51.24, -407.92 | None | 0x23eba1 |
| radar_svoboda_reyd10 / radar_svoboda_reyd10 / radar_svoboda_reyd10 | 555.35, -51.24, -407.92 | None | 0x23ed6e |
| Призрак / new_prizrak / new_prizrak | 139.05, -9.27, -23.81 | 9652 | 0x23f3d7 |
| Сяк / Sak / Sak | 36.35, -3.37, -38.05 | 9501 | 0x23fa59 |
| rad_entrance_stalker_monolith3 / rad_entrance_stalker_monolith3 / rad_monolit_regular | 605.14, -52.42, -308.88 | None | 0x24253a |
| rad_ambush1_walker1 / rad_ambush1_walker1 / rad_monolit_regular | 595.21, -62.24, -199.10 | None | 0x2426d3 |
| rad_ambush1_walker_0001 / rad_ambush1_walker_0001 / rad_monolit_sniper | 571.07, -58.50, -166.40 | None | 0x242879 |
| rad_after_valley_walker1 / rad_after_valley_walker1 / rad_monolit_regular | 590.55, -57.57, -104.86 | None | 0x242a40 |
| rad_ambush1_walker_0003 / rad_ambush1_walker_0003 / rad_monolit_regular | 562.38, -62.88, -201.09 | None | 0x242c9e |
| rad_tramplin_rpg_walker / rad_tramplin_rpg_walker / rad_monolit_rpg | 606.08, -48.21, -18.11 | None | 0x242e4a |
| rad_tramplin_walker3 / rad_tramplin_walker3 / rad_monolit_regular | 595.26, -50.44, 7.11 | None | 0x24308a |
| rad_tramplin_walker4 / rad_tramplin_walker4 / rad_monolit_regular | 596.12, -50.43, 7.83 | None | 0x243213 |
| rad_stalker_monolith / rad_stalker_monolith / rad_monolit_sniper | 596.75, -53.81, -95.62 | None | 0x24346e |
| rad_ambush3_walker2 / rad_ambush3_walker2 / rad_monolit_regular | 460.02, -50.00, 6.85 | None | 0x2436cd |
| rad_ambush3_walker / rad_ambush3_walker / rad_monolit_regular | 595.15, -50.42, 7.95 | None | 0x24387e |
| rad_ambush3_walker3 / rad_ambush3_walker3 / rad_monolit_regular | 461.18, -50.00, 6.09 | None | 0x243a05 |
| rad_ambush3_walker4 / rad_ambush3_walker4 / rad_monolit_regular | 461.59, -50.00, 5.34 | None | 0x243bb6 |
| rad_ambush3_walker6 / rad_ambush3_walker6 / rad_monolit_regular | 459.81, -50.00, 4.56 | None | 0x243d67 |
| rad_ambush3_walker5 / rad_ambush3_walker5 / rad_monolit_sniper | 422.95, -48.42, 5.23 | None | 0x243f18 |
| rad_ambush3_walker7 / rad_ambush3_walker7 / rad_monolit_regular | 460.12, -50.00, 5.81 | None | 0x244101 |
| rad_ambush3_walker8 / rad_ambush3_walker8 / rad_monolit_regular | 596.30, -50.47, 7.04 | None | 0x244389 |
| rad_prip_teleport_patroler1 / rad_prip_teleport_patroler1 / rad_monolit_specnaz | 624.21, -43.83, 180.12 | None | 0x2445e5 |
| rad_prip_teleport_patroler2 / rad_prip_teleport_patroler2 / rad_monolit_specnaz | 623.88, -43.83, 181.46 | None | 0x24476b |
| rad_prip_teleport_guard1 / rad_prip_teleport_guard1 / rad_monolit_regular | 624.10, -43.83, 182.35 | None | 0x2448f3 |
| rad_prip_teleport_guard2 / rad_prip_teleport_guard2 / rad_monolit_regular | 625.59, -43.83, 180.16 | None | 0x244a78 |
| rad_prip_teleport_kamper1 / rad_prip_teleport_kamper1 / rad_monolit_specnaz | 624.80, -43.83, 180.82 | None | 0x244bfd |
| rad_prip_teleport_kamper2 / rad_prip_teleport_kamper2 / rad_monolit_regular | 625.36, -43.83, 181.81 | None | 0x244d81 |
| rad_prip_teleport_cache_quard1 / rad_prip_teleport_cache_quard1 / rad_monolit_regular | 626.00, -43.83, 181.09 | None | 0x244f07 |
| rad_prip_teleport_cache_quard2 / rad_prip_teleport_cache_quard2 / rad_monolit_master | 625.12, -43.83, 182.84 | None | 0x245092 |
| rad_prip_road_patroler1 / rad_prip_road_patroler1 / rad_monolit_specnaz | 384.55, -34.00, 142.87 | None | 0x245343 |
| rad_prip_road_patroler2 / rad_prip_road_patroler2 / rad_monolit_regular | 385.27, -34.13, 140.92 | None | 0x2454c3 |
| rad_prip_road_guard1 / rad_prip_road_guard1 / rad_monolit_regular | 384.14, -34.04, 140.57 | None | 0x245645 |
| rad_prip_road_guard2 / rad_prip_road_guard2 / rad_monolit_specnaz | 384.83, -34.06, 141.96 | None | 0x2457c4 |
| rad_prip_road_kamper1 / rad_prip_road_kamper1 / rad_monolit_regular | 383.51, -33.92, 142.88 | None | 0x245943 |
| rad_prip_road_kamper2 / rad_prip_road_kamper2 / rad_monolit_regular | 383.33, -33.93, 142.07 | None | 0x245ac3 |
| rad_prip_road_kamper3 / rad_prip_road_kamper3 / rad_monolit_regular | 383.20, -33.95, 141.20 | None | 0x245c43 |
| rad_curve_road_mid_guard2 / rad_curve_road_mid_guard2 / rad_monolit_regular | 198.59, -13.15, 82.27 | 1073 | 0x245dc3 |
| rad_curve_road_mid_guard1 / rad_curve_road_mid_guard1 / rad_monolit_regular | 197.40, -13.16, 88.30 | 1072 | 0x245f73 |
| rad_curve_road_high_guard1 / rad_curve_road_high_guard1 / rad_monolit_regular | 142.91, -4.28, 33.59 | 1075 | 0x246123 |
| rad_curve_road_high_guard2 / rad_curve_road_high_guard2 / rad_monolit_regular | 135.46, -4.19, 33.92 | 1074 | 0x2462d5 |
| rad_antenna_camper1 / rad_antenna_camper1 / rad_monolit_specnaz | 99.33, -6.19, -23.69 | None | 0x246a6b |
| rad_stalker_monolith_antenna_0004 / rad_stalker_monolith_antenna_0004 / rad_monolit_regular | 62.80, -5.04, -32.00 | None | 0x246bea |
| rad_stalker_monolith_antenna_0005 / rad_stalker_monolith_antenna_0005 / rad_monolit_specnaz | 59.81, -5.40, -28.23 | None | 0x246d79 |
| rad_stalker_monolith_antenna_0009 / rad_stalker_monolith_antenna_0009 / rad_monolit_regular | 58.96, -4.93, -32.54 | None | 0x246f06 |
| rad_stalker_monolith_antenna_0010 / rad_stalker_monolith_antenna_0010 / rad_monolit_regular | -0.81, -0.30, -65.83 | None | 0x247095 |
| rad_stalker_monolith_antenna_0011 / rad_stalker_monolith_antenna_0011 / rad_monolit_regular | 63.95, -5.48, -27.63 | None | 0x247224 |
| rad_stalker_monolith_antenna_0012 / rad_stalker_monolith_antenna_0012 / rad_monolit_regular | 64.62, -5.37, -29.12 | None | 0x2473b3 |
| rad_stalker_monolith_antenna_0013 / rad_stalker_monolith_antenna_0013 / rad_monolit_regular | -1.47, -0.30, -64.80 | None | 0x247542 |
| rad_stalker_monolith_antenna_0014 / rad_stalker_monolith_antenna_0014 / rad_monolit_specnaz | 85.94, 0.66, 39.49 | None | 0x2476d1 |
| rad_stalker_monolith_antenna_0015 / rad_stalker_monolith_antenna_0015 / rad_monolit_regular | -0.33, -0.30, -64.27 | None | 0x247860 |
| rad_stalker_monolith_antenna_0016 / rad_stalker_monolith_antenna_0016 / rad_monolit_regular | 3.88, -0.30, -64.84 | None | 0x2479ef |
| rad_stalker_monolith_antenna_0017 / rad_stalker_monolith_antenna_0017 / rad_monolit_regular | 83.32, 0.79, 39.75 | None | 0x247b7e |
| rad_antenna_sniper1 / rad_antenna_sniper1 / rad_monolit_sniper | -20.06, 32.64, 10.08 | None | 0x247d0d |
| rad_ambush1_kamp / rad_ambush1_kamp / rad_monolit_regular | 585.71, -63.15, -181.41 | None | 0x2486a5 |
| rad_ambush1_kamp_0000 / rad_ambush1_kamp_0000 / rad_monolit_regular | 586.38, -63.14, -180.59 | None | 0x24881b |
| rad_ambush1_kamp_0001 / rad_ambush1_kamp_0001 / rad_monolit_regular | 586.93, -63.16, -181.24 | None | 0x248996 |
| rad_ambush3_walker_0000 / rad_ambush3_walker_0000 / rad_monolit_sniper | 534.13, -45.14, -253.89 | None | 0x248cf0 |
| rad_antenna_sniper2 / rad_antenna_sniper2 / rad_monolit_sniper | 7.72, 5.88, 70.86 | None | 0x24903f |
| rad_antenna_sniper3 / rad_antenna_sniper3 / rad_monolit_sniper | 89.42, 5.81, 16.21 | None | 0x2492b9 |
| rad_antenna_sniper4 / rad_antenna_sniper4 / rad_monolit_sniper | 114.02, -0.21, -79.73 | None | 0x249518 |
| rad_antenna_camper2 / rad_antenna_camper2 / rad_monolit_specnaz | 99.25, -6.19, -24.36 | None | 0x2498da |
| rad_antenna_camper3 / rad_antenna_camper3 / rad_monolit_specnaz | 99.27, -6.19, -25.08 | None | 0x249a59 |
| rad_stalker_dolg_0003 / rad_stalker_dolg_0003 / rad_Dolg_master | 368.61, -49.97, 8.28 | None | 0x249bd8 |
| rad_stalker_svoboda_0004 / rad_stalker_svoboda_0004 / rad_Svoboda_master | 389.91, -49.97, 7.92 | None | 0x249d80 |
| rad_stalker_dolg_0001 / rad_stalker_dolg_0001 / rad_Svoboda_master | 388.63, -50.02, 8.89 | None | 0x24a220 |
| rad_stalker_svoboda_0002 / rad_stalker_svoboda_0002 / rad_Svoboda_master | 389.62, -50.02, 6.98 | None | 0x24a3da |
| rad_stalker_svoboda_0005 / rad_stalker_svoboda_0005 / rad_Svoboda_master | 388.46, -50.02, 6.83 | None | 0x24a597 |
| rad_stalker_svoboda_0006 / rad_stalker_svoboda_0006 / rad_Svoboda_master | 388.52, -50.02, 7.96 | None | 0x24a754 |
| rad_stalker_dolg / rad_stalker_dolg / rad_Dolg_master | 368.38, -50.02, 9.33 | None | 0x24a911 |
| rad_stalker_dolg_0008 / rad_stalker_dolg_0008 / rad_Dolg_master | 370.11, -50.02, 8.29 | None | 0x24aac3 |
| rad_stalker_dolg_0009 / rad_stalker_dolg_0009 / rad_Dolg_master | 370.04, -50.02, 9.21 | None | 0x24ac7a |
| rad_stalker_dolg_0010 / rad_stalker_dolg_0010 / rad_Dolg_master | 369.86, -50.02, 7.35 | None | 0x24ae31 |
| rad_stalker_dolg_0011 / rad_stalker_dolg_0011 / rad_Dolg_master | 368.60, -50.02, 7.29 | None | 0x24afe8 |
| rad_specnaz_antenna_0007 / rad_specnaz_antenna_0007 / rad_soldier_specnaz | 610.82, -52.47, -292.32 | None | 0x24b19f |
| rad_specnaz_antenna_0008 / rad_specnaz_antenna_0008 / rad_soldier_specnaz | 611.76, -52.32, -291.67 | None | 0x24b348 |
| rad_specnaz_antenna_0009 / rad_specnaz_antenna_0009 / rad_soldier_specnaz | 610.88, -52.42, -291.21 | None | 0x24b4f0 |
| rad_specnaz_antenna_0010 / rad_specnaz_antenna_0010 / rad_soldier_specnaz | 615.59, -52.16, -308.95 | None | 0x24b698 |
| rad_codedoor_sniper / rad_codedoor_sniper / rad_monolit_sniper | 306.56, -39.45, -19.61 | None | 0x24b947 |
| rad_stalker_dead / rad_stalker_dead / rad_stalker_master | 590.10, -52.71, -272.66 | None | 0x24bde8 |
| rad_stalker_0005_dead / rad_stalker_0005_dead / rad_stalker_master | 386.46, -47.09, 81.00 | None | 0x24bf39 |
| rad_tramplin_sniper / rad_tramplin_sniper / rad_monolit_sniper | 600.21, -44.38, 15.46 | None | 0x24c771 |
| rad_curve_road_low_guard / rad_curve_road_low_guard / rad_monolit_regular | 244.55, -33.52, 72.09 | 1071 | 0x24d53a |
| rad_entrance_stalker_monolith2 / rad_entrance_stalker_monolith2 / rad_monolit_regular | 615.40, -52.28, -301.29 | None | 0x24e471 |
| rad_entrance_stalker_monolith4 / rad_entrance_stalker_monolith4 / rad_monolit_regular | 615.75, -52.24, -297.29 | None | 0x24e60a |
| rad_entrance_stalker_monolith1 / rad_entrance_stalker_monolith1 / rad_monolit_regular | 617.72, -52.18, -299.64 | None | 0x24e7a3 |
| rad_stalker_zombied_0010 / rad_stalker_zombied_0010 / rad_zombied_veteran | 569.90, -61.41, -212.80 | None | 0x24ea53 |
| rad_stalker_zombied_0011 / rad_stalker_zombied_0011 / rad_zombied | 585.25, -60.61, -128.19 | None | 0x24ed3c |
| rad_antenna_sniper5 / rad_antenna_sniper5 / rad_monolit_sniper | 90.13, 5.50, -1.49 | None | 0x24efb2 |
| rad_ambush3_walker_0001 / rad_ambush3_walker_0001 / rad_monolit_regular | 338.24, -50.00, 9.82 | None | 0x24f584 |
| rad_ambush3_walker_0002 / rad_ambush3_walker_0002 / rad_monolit_regular | 339.40, -50.00, 9.06 | None | 0x24f740 |
| rad_ambush3_walker_0003 / rad_ambush3_walker_0003 / rad_monolit_regular | 339.81, -50.00, 8.31 | None | 0x24f8fb |
| rad_ambush3_walker_0004 / rad_ambush3_walker_0004 / rad_monolit_regular | 338.03, -50.00, 7.53 | None | 0x24fab6 |
| rad_ambush3_walker_0005 / rad_ambush3_walker_0005 / rad_monolit_regular | 338.34, -50.00, 8.78 | None | 0x24fc71 |
| rad_stalker_svoboda_0000 / rad_stalker_svoboda_0000 / rad_Svoboda_master | 389.79, -49.97, 8.82 | None | 0x250669 |
| rad_stalker_0006_dead_scientist / rad_stalker_0006_dead_scientist / rad_ecolog | 354.21, -50.91, -32.06 | None | 0x250aa0 |
| rad_stalker_0007_dead_scientist / rad_stalker_0007_dead_scientist / rad_ecolog | 350.18, -51.74, -24.51 | None | 0x250bf6 |
| rad_stalker_0008_dead_scientist / rad_stalker_0008_dead_scientist / rad_ecolog | 345.89, -49.44, -44.09 | None | 0x250d4c |
| rad_after_valley_walker2 / rad_after_valley_walker2 / rad_monolit_regular | 591.38, -57.55, -104.89 | None | 0x251161 |
| rad_after_valley_walker3 / rad_after_valley_walker3 / rad_monolit_regular | 590.67, -57.44, -104.11 | None | 0x2512e5 |
| rad_after_valley_walker4 / rad_after_valley_walker4 / rad_monolit_regular | 591.46, -57.44, -104.17 | None | 0x251469 |
| rad_stalker_zombied / rad_stalker_zombied / rad_zombied | 340.74, -51.32, -341.86 | None | 0x2550f0 |
| rad_stalker_zombied_0000 / rad_stalker_zombied_0000 / rad_zombied | 342.59, -45.76, -215.07 | None | 0x255266 |
| rad_stalker_zombied_0001 / rad_stalker_zombied_0001 / rad_zombied | 343.72, -45.88, -219.71 | None | 0x2553e1 |
| rad_stalker_zombied_0002 / rad_stalker_zombied_0002 / rad_zombied_veteran | 338.46, -46.18, -208.41 | None | 0x25555c |
| rad_stalker_zombied_0003 / rad_stalker_zombied_0003 / rad_zombied | 365.29, -46.93, -208.47 | None | 0x2557b7 |
| rad_stalker_zombied_0004 / rad_stalker_zombied_0004 / rad_zombied_veteran | 330.61, -50.37, -291.14 | None | 0x255932 |
| rad_stalker_zombied_0005 / rad_stalker_zombied_0005 / rad_zombied_veteran | 307.80, -50.06, -261.67 | None | 0x255ab8 |
| rad_stalker_zombied_0006 / rad_stalker_zombied_0006 / rad_zombied_veteran | 365.19, -49.90, -309.12 | None | 0x255c3e |
| rad_stalker_zombied_0007 / rad_stalker_zombied_0007 / rad_zombied | 400.85, -49.74, -313.46 | None | 0x255dc4 |
| rad_stalker_zombied_0008 / rad_stalker_zombied_0008 / rad_zombied | 437.94, -54.43, -136.43 | None | 0x255f3f |
| rad_stalker_zombied_0012 / rad_stalker_zombied_0012 / rad_zombied | 470.04, -52.02, -198.80 | None | 0x2560ba |
| rad_antenna_specnazer / rad_antenna_specnazer / rad_soldier_specnaz | 4.32, -1.80, 77.58 | None | 0x2577ed |
| rad_antenna_specnazer_0000 / rad_antenna_specnazer_0000 / rad_soldier_specnaz | 13.90, -2.52, 77.38 | None | 0x257996 |
| rad_antenna_specnazer_0001 / rad_antenna_specnazer_0001 / rad_soldier_specnaz | -4.94, -2.24, 78.05 | None | 0x257b44 |
| rad_antenna_specnazer_0002 / rad_antenna_specnazer_0002 / rad_soldier_specnaz | -21.61, -1.38, 74.74 | None | 0x257cf2 |
| rad_antenna_specnazer_0003 / rad_antenna_specnazer_0003 / rad_soldier_specnaz | -11.50, -1.90, 75.10 | None | 0x257ea0 |
| rad_antenna_specnazer_0004 / rad_antenna_specnazer_0004 / rad_soldier_specnaz | -8.05, -2.07, 75.99 | None | 0x258050 |
| rad_antenna_specnazer_0005 / rad_antenna_specnazer_0005 / rad_soldier_specnaz | 8.59, -1.80, 80.44 | None | 0x258200 |
| rad_antenna_specnazer_0006 / rad_antenna_specnazer_0006 / rad_soldier_specnaz | -15.90, -1.68, 75.97 | None | 0x2583b0 |
| rad_antenna_monolither / rad_antenna_monolither / rad_monolit_regular | 9.41, -0.30, -63.58 | None | 0x258560 |
| rad_antenna_monolither_0000 / rad_antenna_monolither_0000 / rad_monolit_regular | 16.57, -0.15, -60.16 | None | 0x258819 |
| rad_antenna_monolither_0001 / rad_antenna_monolither_0001 / rad_monolit_regular | 44.77, -2.56, -65.57 | None | 0x2589d2 |
| rad_antenna_monolither_0002 / rad_antenna_monolither_0002 / rad_monolit_regular | 40.41, -2.39, -62.08 | None | 0x258b8b |
| rad_antenna_monolither_0003 / rad_antenna_monolither_0003 / rad_monolit_regular | 13.04, -0.30, -66.11 | None | 0x258d44 |
| rad_antenna_monolither_0004 / rad_antenna_monolither_0004 / rad_monolit_regular | 30.69, -0.81, -63.13 | None | 0x258efd |
| rad_antenna_monolither_0005 / rad_antenna_monolither_0005 / rad_monolit_regular | 37.05, -1.85, -62.46 | None | 0x2590b6 |
| rad_antenna_monolither_0006 / rad_antenna_monolither_0006 / rad_monolit_regular | 12.64, -0.30, -64.52 | None | 0x25926f |
| rad2_stalker_zombied / rad2_stalker_zombied / rad_monolit_regular | 643.30, -50.21, -53.90 | None | 0x264eba |
| rad2_stalker_zombied_0000 / rad2_stalker_zombied_0000 / rad_monolit_regular | 649.64, -51.91, -67.25 | None | 0x26508d |
| rad2_stalker_zombied_0001 / rad2_stalker_zombied_0001 / rad_monolit_regular | 657.48, -49.72, -52.24 | None | 0x265269 |
| rad2_military / rad2_military / rad_soldier_specnaz | -20.17, 32.64, 10.47 | None | 0x265d8c |
| rad2_stalker / rad2_stalker / rad_soldier_specnaz | 61.62, 0.02, 11.22 | None | 0x265f92 |
| rad2_stalker_0000 / rad2_stalker_0000 / rad_soldier_specnaz | 52.96, -0.14, 9.28 | None | 0x266167 |
| rad2_stalker_0001 / rad2_stalker_0001 / rad_soldier_specnaz | 71.97, -0.24, 1.95 | None | 0x266341 |
| rad2_stalker_0002 / rad2_stalker_0002 / rad_soldier_specnaz | 16.87, -0.07, -76.90 | None | 0x26651b |
| rad2_stalker_0003 / rad2_stalker_0003 / rad_soldier_specnaz | 16.15, -0.20, -78.94 | None | 0x2666f5 |
| rad2_stalker_0004 / rad2_stalker_0004 / rad_soldier_specnaz | 15.61, -0.20, -80.46 | None | 0x2668cf |

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|
| rad_kurier_restr | 82.01, -4.31, -24.38 | None | cfg=scripts\rad\rad_kurier_restr.ltx | 0x23d3c3 |
| radar_restrictor_viamin_sbor | 336.92, -50.80, -24.58 | None | active=sr_idle; on_npc_in_zone=9980 \|radar_restrictor_viamin_sbor\| nil %+vit_radar_restr% | 0x23d732 |
| space_restrictor_buluzniki | 369.92, -50.78, -17.44 | None | cfg=scripts\rad\restrictor_rad_buluzniki.ltx | 0x23d85d |
| my_sr_radar | 356.12, -40.27, -190.70 | None | active=sr_idle; on_actor_inside={+kostya_radar_taynik_have} nil %=play_snd_from_obj(9808:monsters\kontroller\kontroller_script_attack_0)% | 0x23ef3e |
| my_sr2_radar | -11.89, 0.20, -69.58 | None | active=sr_idle; on_actor_inside={+exit_radar4} nil %=play_snd_from_obj(9817:monsters\kontroller\kontroller_script_attack_0) =spawn_zombi.spawn_krovosos8 =spawn_zombi.spawn_kontroller% | 0x23f173 |
| camp_fire_sak_radar | 477.68, -53.39, -110.41 | None |  | 0x23f748 |
| rad_camp_fire_0000 | 59.71, -3.84, -47.28 | None |  | 0x24109c |
| rad_camp_fire_0001 | 56.85, 0.61, 14.26 | None |  | 0x241245 |
| rad_camp_fire_0002 | 19.42, 0.33, -56.91 | None |  | 0x2413ee |
| rad_camp_fire_0003 | 106.86, 0.50, 27.52 | None |  | 0x241597 |
| rad_camp_fire_0004 | 187.02, -11.68, 81.32 | None |  | 0x241740 |
| rad_camp_fire_0005 | 278.88, -41.87, 57.28 | None |  | 0x2418e9 |
| rad_camp_fire_0006 | 442.37, -49.44, -2.16 | None |  | 0x241a92 |
| rad_camp_fire_0007 | 590.82, -49.61, 18.39 | None |  | 0x241c3b |
| rad_camp_fire_0008 | 632.26, -43.30, 192.54 | None |  | 0x241de4 |
| rad_camp_fire_0009 | 580.99, -62.57, -179.31 | None |  | 0x241f8d |
| rad_camp_fire_0010 | 613.73, -52.27, -299.26 | None |  | 0x242136 |
| rad_camp_fire_0011 | 524.84, -48.26, -244.92 | None |  | 0x2422bf |
| rad_camp_fire_0012 | 382.59, -33.31, 146.53 | None |  | 0x242468 |
| rad_space_restrictor_ambush1 | 570.67, -57.06, -166.22 | None |  | 0x242bc2 |
| rad_car_restrictor | 596.73, -53.91, -95.58 | None |  | 0x24339c |
| rad_car_restrictor_0000 | 423.26, -48.34, 5.63 | None |  | 0x2442b2 |
| rad_space_restrictor | -10.99, 4.21, -55.06 | None |  | 0x244511 |
| rad_start_cache_guards_sr | 655.84, -43.81, 182.30 | None | active=sr_idle; on_actor_inside={+rad_start_cache_guards} nil | 0x245219 |
| rad_space_restrictor_0002 | -22.12, 18.30, 9.68 | None |  | 0x247f61 |
| rad_space_restrictor_0003 | 7.47, 6.02, 69.78 | None |  | 0x2485ec |
| rad_space_restrictor_0005 | 573.60, -48.41, 19.18 | None |  | 0x248c17 |
| rad_space_restrictor_0006 | 534.00, -45.14, -254.10 | None |  | 0x248f66 |
| rad_space_restrictor_0009 | 87.23, 4.16, 16.75 | None |  | 0x249768 |
| rad_space_restrictor_0010 | 108.75, 0.34, -79.75 | None |  | 0x249821 |
| rad_barrels_space_restrictor | 239.07, -25.97, 82.37 | None | active=sr_idle@a; on_actor_inside=sr_idle@b %+rad_here_i_come% | 0x24a036 |
| rad_codedoor_restrictor | 303.85, -39.70, -19.46 | None |  | 0x24bb19 |
| rad_space_restrictor_0013 | 60.74, 0.40, 60.38 | None | cfg=scripts\rad\rad_psy_radiation.ltx | 0x24bbf0 |
| rad_antenna_rays_and_spot | -17.58, 10.52, 22.15 | None | cfg=scripts\rad\rad_antenna_rays_and_spot.ltx | 0x24bcd8 |
| rad_antenna_particle_1 | -16.59, 36.70, -11.87 | None | active={-bar_deactivate_radar_done} sr_particle, nil; path=rad_antenna_particle1 | 0x24c08f |
| rad_antenna_particle2 | -20.52, 36.70, 10.96 | None | active={-bar_deactivate_radar_done} sr_particle, nil; path=rad_antenna_particle_2 | 0x24c210 |
| rad_antenna_particle3 | -20.09, 36.70, 34.98 | None | active={-bar_deactivate_radar_done} sr_particle, nil; path=rad_antenna_particle_3 | 0x24c391 |
| rad_antenna_particle4 | -15.70, 36.70, 57.67 | None | active={-bar_deactivate_radar_done} sr_particle, nil; path=rad_antenna_particle_4 | 0x24c512 |
| rad_tramplin_sniper_restrictor | 600.53, -46.46, 15.42 | None |  | 0x24c693 |
| rad_space_restrictor_0017 | 285.05, -43.59, 38.16 | None | active=sr_idle; on_actor_inside={+bar_deactivate_radar_done} %+rad_start_svoboda_vs_dolg% | 0x24cadb |
| rad_barrels_space_restrictor_0000 | 236.90, -24.61, 85.31 | None | active=sr_idle@b; on_info={+rad_here_i_come =is_alive(1072)} nil %=hit_obj(1094:barrel:0.02:1500) =hit_obj(1095:barrel:0.02:1500) =hit_obj(1093:barrel:0.02:1500)% | 0x24d39f |
| rad_barrels_space_restrictor_0001 | 278.47, -41.11, 57.93 | None | active=sr_idle@a; on_actor_inside={=is_alive(1071)} nil %+rad_pre_drop_barrel3 =hit_obj(1081:barrel:0.02:300) =hit_obj(1080:barrel:0.02:300) =hit_obj(1082:barrel:0.02:300) =hit_obj(1083:barrel:0.02:300)% | 0x24d6e8 |
| rad_barrels_space_restrictor_0002 | 159.54, -10.12, 73.74 | None | active=sr_idle@a; on_actor_inside=sr_idle@b %+rad_pre_drop_barrel4% | 0x24e0de |
| rad_barrels_space_restrictor_0003 | 154.54, -9.17, 72.41 | None | active=sr_idle; on_info={+rad_pre_drop_barrel4 =is_alive(1075)} nil %=hit_obj(1096:barrel:0.02:1500) =hit_obj(1097:barrel:0.02:1500) =hit_obj(1098:barrel:0.02:1500)% | 0x24e2d5 |
| rad_space_restrictor_0000 | 87.43, 3.58, -1.52 | None |  | 0x24eef9 |
| rad_after_tramplin_ambush_starter | 593.05, -50.43, 7.26 | None | active=sr_idle; on_actor_inside=nil %+rad_start_ambush_after_tramplin% | 0x24f211 |
| rad_far_road_ambush_starter | 413.39, -50.00, 0.44 | None | active=sr_idle; on_actor_inside=nil %+rad_start_far_road_ambush% | 0x24ff5a |
| rad_sound_drone | -17.95, 47.87, 23.11 | None | active=ph_sound@a; on_info={+bar_deactivate_radar_done} ph_sound@b | 0x25008b |
| rad_sound_thunder | -16.45, 78.16, 24.65 | None | active=ph_sound@a; on_info={+bar_deactivate_radar_done} ph_sound@b | 0x2501ff |
| rad_sound_sparks1 | -13.77, 17.05, -11.80 | None | active=ph_sound@a; on_info={+bar_deactivate_radar_done} ph_sound@b | 0x250379 |
| rad_sound_sparks2 | -13.07, 16.03, 57.47 | None | active=ph_sound@a; on_info={+bar_deactivate_radar_done} ph_sound@b | 0x2504f1 |
| rad_after_all_fake_gunfire_sound_restricor | 283.01, -43.29, 41.01 | None | active=sr_sound; on_actor_inside={+bar_deactivate_radar_done} sr_sound | 0x250ea2 |
| rad_space_restrictor_0012 | 88.98, -54.07, 19.55 | None | cfg=scripts\rad\rad_psy_radiation_2.ltx | 0x253dbb |
| rad_start_ambush_before_tramplin | 624.45, -55.99, -45.14 | None | active=sr_idle; on_actor_inside=nil %+rad_start_ambush_before_tramplin% | 0x256235 |
| rad_start_ambush_after_valley | 588.86, -55.99, -97.20 | None | active=sr_idle; on_actor_inside=nil %+rad_start_ambush_after_valley% | 0x256352 |
| rad_far_road_ambush_starter_0000 | 347.60, -50.00, 4.96 | None | active=sr_idle; on_actor_inside=nil %+rad_start_far_road_btr_ambush% | 0x25699d |
| rad_trig1_mil_vs_mon | 138.59, -8.12, -24.13 | None | active=sr_idle; on_actor_inside={+bar_deactivate_radar_done} sr_idle@timer %+rad_pre_start_monolith_vs_military% | 0x259428 |
| rad_trig1_mil_vs_mon_0000 | 91.53, -5.89, -24.30 | None | active=sr_idle@1; on_actor_inside={+bar_deactivate_radar_start} nil %+rad_bun_found +rad_start_ambush_in_antenna_tunnel% | 0x2595cb |
| rad_wagon_restrictor | 82.37, -4.32, -24.05 | None |  | 0x25bb68 |
| rad_snork1_jump_up | 458.63, -50.23, -301.04 | None | active=sr_idle; on_actor_inside=nil %+rad_start_snork1_jumping% | 0x25c28f |
| rad_space_restrictor_0011 | 389.27, -49.53, -306.99 | None | active=sr_idle; on_actor_inside=nil %+rad_start_snork1_jumping2% | 0x25c396 |
| rad_snorks_space_restrictor | 334.37, -46.91, -263.54 | None |  | 0x25c7c8 |
| rad_space_restrictor_0008 | 383.31, -38.22, 151.87 | None | cfg=scripts\rad\rad_psy_radiation_3.ltx | 0x262a57 |
| rad_space_restrictor_0016 | 383.40, -33.77, 150.57 | None | cfg=scripts\rad\rad_psy_radiation_4.ltx | 0x262b61 |
| rad_psy_kill_zone1 | 382.40, -38.22, 181.33 | None | cfg=scripts\rad\rad_psy_kill_zone1.ltx | 0x262c4b |
| rad_space_restrictor_0019 | 381.24, -33.77, 132.31 | None | cfg=scripts\rad\rad_psy_radiation_5.ltx | 0x262d4d |
| rad_heli_spamer | 147.67, -9.28, -28.23 | None | active=sr_idle; on_actor_inside={+bar_deactivate_radar_done} nil %=play_snd(characters_voice\scenario\radar\rad_soldier_des_1)% | 0x262e37 |
| rad2_space_restrictor | 26.97, 14.44, 17.90 | 1000 |  | 0x262f7c |
| rad2_antennas_found | 24.06, 3.98, 16.57 | None | active=sr_idle; on_actor_inside={+bar_deactivate_radar_start} nil %+rad_antennas_reached% | 0x263031 |
| rad_rest_stop | 147.29, -8.12, -34.83 | None |  | 0x264c3d |
| rad2_space_restrictor_0000 | -5.87, -0.71, 14.61 | None | cfg=scripts\rad\rad_psy_radiation_6.ltx | 0x264dcf |
| rad2_space_restrictor_0001 | 143.10, -9.28, -35.61 | 1005 |  | 0x265b1e |
| rad_barman_spam | -26.87, -1.00, -75.77 | None | active=sr_idle; on_actor_inside={+bar_deactivate_radar_done} sr_tip | 0x265bd8 |
| rad_freedom_vs_dolg_spamer | 235.09, -27.64, 83.19 | None | active=sr_idle; on_actor_inside={+bar_deactivate_radar_done} nil %=play_snd(characters_voice\scenario\radar\rad_freedom_dolg_1)% | 0x266aa9 |
| rad_space_restrictor_bloodsucker | 371.03, -49.36, -81.60 | None |  | 0x267e45 |
| rad_space_restrictor_pseudodogs | 403.03, -49.58, -238.70 | None |  | 0x267f25 |
| camp_fire_0001 | 632.14, -43.30, 192.71 | None |  | 0x26846c |
| camp_fire_0000 | 590.78, -49.61, 18.31 | None |  | 0x268705 |
| camp_fire_0002 | 581.45, -62.48, -179.18 | None |  | 0x26899e |
| camp_fire_0003 | 524.86, -48.26, -244.90 | None |  | 0x268c37 |
| camp_fire_0004 | 587.50, -53.54, -252.33 | None |  | 0x268ed0 |
| camp_fire_0005 | 614.14, -51.78, -299.02 | None |  | 0x269169 |
| camp_fire_0006 | 442.29, -49.45, -1.98 | None |  | 0x269402 |
| camp_fire_0007 | 382.78, -33.32, 146.49 | None |  | 0x26969b |
| camp_fire_0008 | 278.92, -41.87, 57.30 | None |  | 0x269934 |
| camp_fire_0009 | 106.95, 0.47, 27.31 | None |  | 0x269bcd |
| camp_fire_0010 | 59.77, -3.84, -47.36 | None |  | 0x269e66 |
| camp_fire_0011 | 57.08, 0.62, 14.60 | None |  | 0x26a0ff |
| camp_fire_0012 | 19.63, 0.32, -56.81 | None |  | 0x26a398 |
| camp_fire_0013 | 187.43, -11.68, 81.42 | None |  | 0x26a631 |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
| chess_rest.restrictor_anarhist@110 space_restrictor | 599.37, -50.33, 13.08 | 1900/214314 | scripts/chess_rest.script:110 |
| chess_rest.restrictor_resident@116 space_restrictor | 86.22, 0.03, 16.87 | 2009/39308 | scripts/chess_rest.script:116 |
| spawn_restrictor.pauk_spawn_sr@454 space_restrictor | 545.54, -40.54, 155.70 | 1905/188665 | scripts/spawn_restrictor.script:454 |
| spawn_restrictor.radar_troiza_delete_sr@697 space_restrictor | 96.77, -6.07, -23.96 | 1972/42340 | scripts/spawn_restrictor.script:697 |
| spawn_restrictor.sak_kukla_sr@2021 space_restrictor | 49.41, -4.02, -45.33 | 1987/28571 | scripts/spawn_restrictor.script:2021 |
| spawn_restrictor.strelok_taynik_pda4_sr1@49 space_restrictor | 579.97, -49.38, -24.06 | 2038/150287 | scripts/spawn_restrictor.script:49 |
| spawn_restrictor.strelok_taynik_pda7_sr1@87 space_restrictor | -19.36, 14.40, 12.36 | 2024/4511 | scripts/spawn_restrictor.script:87 |
| spawn_restrictor.strelok_taynik_pda7_sr2@96 space_restrictor | -15.65, 14.40, -10.63 | 1962/5456 | scripts/spawn_restrictor.script:96 |
