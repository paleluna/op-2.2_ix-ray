# generators

Статическая карта, не инструкция телепорта. Координаты — authored center; проходимость и условия проверяются обычной игрой.

## Переходы

| Переход / packet | Центр XYZ | Цель graph / заявленное имя | Story ID | Silent |
|---|---|---|---:|---|
| gener_hospital_level_changer 0x6214f | 78.624, 25.878, -7.350 | hospital (hospital) / -75.280, 31.860, 854.550 | 11521 | False |
| gener_to_warlab_level_changer 0x63373 | 170.290, 26.410, -501.370 | warlab (warlab) / 5.600, 8.324, 16.738 | 11522 | False |
| gener_pripyat_level_changer 0x74aa4 | -65.975, 33.458, -542.529 | l11_pripyat (l11_pripyat) / -128.154, -2.040, 226.245 | 97106 | False |

## Задачи с привязкой / подсказкой

| Задача | ID | Основание | Источник |
|---|---|---|---|
| "Золотой ломоть" | gold_art | explicit authored target or giver | configs/gameplay/tasks_new.xml:676 |
| Близкий контакт | ohota_burer | explicit authored target or giver | configs/gameplay/tasks_akill.xml:957 |
| Воздушная тревога | zemlyk_zadanie1 | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1470 |
| Джойстик Андерсена | ander_joystik | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1545 |
| Дневники монолитовца | tri_tainik | explicit authored target or giver | configs/gameplay/tasks_new.xml:696 |
| Истина где-то рядом | misunder_countryman_on | explicit authored target or giver | configs/gameplay/tasks_oksana579.xml:205 |
| Капкан для Зверя | prizrak_zver | explicit authored target or giver | configs/gameplay/tasks_new.xml:384 |
| Капкан для Зверя, часть 2 | prizrak_finalzver | explicit authored target or giver | configs/gameplay/tasks_new.xml:412 |
| Освобождение Пантеры | priz_shturm | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1584 |
| Отключение генераторов помех | solv_say | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1704 |
| Отключение пси-антенн | udav_pabota | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1567 |
| План Выжигателя | prizrak_tainiy | explicit authored target or giver | configs/gameplay/tasks_new.xml:648 |
| Поиски Боцмана | black_dok_gener | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1492 |
| Телепорт в Саркофаге | odnonog_first | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1786 |
| Точка эвакуации | udav_poshli | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1527 |
| Фото "Монолита" | odnonog_foto | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1801 |

## NPC: реальные места из all.spawn

| NPC / profile | XYZ | story ID | Packet |
|---|---|---:|---|
| Земляк / zemlyk / zemlyk | -131.70, 38.54, -491.62 | 19806 | 0x63755 |
| generators_neutral_stalk1 / generators_neutral_stalk1 / sim_generators_neutral_regular | -129.88, 38.64, -497.88 | None | 0x638af |
| generators_neutral_stalk2 / generators_neutral_stalk2 / sim_generators_neutral_veteran | -140.01, 38.49, -486.75 | None | 0x63a31 |
| generators_neutral_stalk3 / generators_neutral_stalk3 / sim_generators_neutral_master | -110.45, 38.41, -512.12 | None | 0x63bbe |
| generators_neutral_stalk4 / generators_neutral_stalk4 / sim_generators_neutral_regular | -115.16, 36.73, -468.66 | None | 0x63d4d |
| generators_neutral_stalk5 / generators_neutral_stalk5 / sim_generators_neutral_novice | -112.06, 38.35, -511.85 | None | 0x63ed9 |
| generators_neutral_stalk6 / generators_neutral_stalk6 / sim_generators_neutral_novice | -112.06, 38.35, -511.85 | None | 0x6405b |
| Фриц / frits / frits | -114.01, 37.55, -481.25 | None | 0x64c17 |
| Андерсен / andersen / andersen | -125.00, 34.74, -479.85 | 19807 | 0x64d93 |
| generators_monolit1_vushka1 / generators_monolit1_vushka1 / generators_monolit1_vushka1 | 171.23, 38.29, -446.44 | None | 0x654de |
| generators_monolit2_vushka2 / generators_monolit2_vushka2 / generators_monolit2_vushka2 | 195.14, 38.12, -493.00 | None | 0x656f8 |
| generators_monolit3_krusha / generators_monolit3_krusha / generators_monolit3_krusha | 174.60, 34.32, -487.47 | None | 0x65923 |
| generators_monolit4_krusha / generators_monolit4_krusha / generators_monolit4_krusha | 175.99, 34.31, -492.86 | None | 0x65b47 |
| generators_monolit5_meshki1 / generators_monolit5_meshki1 / generators_monolit5_meshki1 | 158.69, 30.94, -511.21 | None | 0x65d5d |
| generators_monolit6_meshki2 / generators_monolit6_meshki2 / generators_monolit6_meshki2 | 166.62, 30.80, -513.05 | None | 0x65f8f |
| generators_monolit7_kamper1 / generators_monolit7_kamper1 / generators_monolit7_kamper1 | 164.72, 30.79, -502.63 | None | 0x661a8 |
| generators_monolit8_kamper2 / generators_monolit8_kamper2 / generators_monolit8_kamper2 | 164.72, 30.79, -502.63 | None | 0x663cf |
| generators_monolit9_chas_bunker / generators_monolit9_chas_bunker / generators_monolit9_chas_bunker | 175.59, 30.85, -478.64 | None | 0x665f4 |
| generators_monolit10_chas_budka / generators_monolit10_chas_budka / generators_monolit10_chas_budka | 157.87, 31.44, -446.48 | None | 0x6681d |
| generators_monolit11_chas_vorota / generators_monolit11_chas_vorota / generators_monolit11_chas_vorota | 149.53, 31.49, -445.70 | None | 0x66a46 |
| generators_monolit12_perimetr1 / generators_monolit12_perimetr1 / generators_monolit12_perimetr1 | 148.78, 30.68, -466.29 | None | 0x66c71 |
| generators_monolit13_perimetr2 / generators_monolit13_perimetr2 / generators_monolit13_perimetr2 | 180.65, 31.12, -474.55 | None | 0x66e94 |
| generators_monolit14_perimetr3 / generators_monolit14_perimetr3 / generators_monolit14_perimetr3 | 153.21, 30.57, -493.88 | None | 0x670b9 |
| generators_monolit15_transform / generators_monolit15_transform / generators_monolit15_transform | 197.53, 35.44, -466.18 | None | 0x672dc |
| generators_monolit16_oxran_ekolog / generators_monolit16_oxran_ekolog / generators_monolit16_oxran_ekolog | 192.42, 31.47, -474.60 | None | 0x67501 |
| Сальвадор / solvador / solvador | 191.69, 31.58, -466.17 | None | 0x67733 |
| gener_dok_stalk1 / gener_dok_stalk1 / gener_dok_stalk1 | -102.67, 37.52, -465.24 | None | 0x67c67 |
| Некто / gener_dok_stalk2 / gener_dok_stalk2 | -102.62, 37.52, -468.35 | None | 0x67e29 |
| gener_dok_stalk3 / gener_dok_stalk3 / gener_dok_stalk3 | -102.35, 37.66, -464.25 | None | 0x67fe9 |
| Чёрный Доктор / generators_black_dok / generators_black_dok | -102.55, 37.53, -466.85 | None | 0x681a8 |
| Призрак / generators_prizrak / generators_prizrak | 220.58, 19.84, -106.96 | 9984 | 0x68377 |
| Пантера / generators_pantera_dead / generators_pantera_dead | 73.18, 31.65, -507.01 | None | 0x6aeb7 |
| Звездочёт / generators_zvezdochet / generators_zvezdochet | 68.81, 31.82, -502.84 | 9985 | 0x6b15b |
| Боцман / generators_udav / generators_udav | -102.67, 37.52, -465.24 | 9987 | 0x6b41c |
| generators_monolit17_prohod1 / generators_monolit17_prohod1 / generators_monolit1_vushka1 | 143.44, 26.16, -503.23 | None | 0x6b9d1 |
| generators_monolit18_prohod2 / generators_monolit18_prohod2 / generators_monolit16_oxran_ekolog | 131.09, 26.92, -501.89 | None | 0x6bbef |
| generators_monolit19_bunker1 / generators_monolit19_bunker1 / generators_monolit1_vushka1 | 173.43, 30.75, -485.51 | None | 0x6be14 |
| generators_monolit20_bunker2 / generators_monolit20_bunker2 / generators_monolit16_oxran_ekolog | 171.40, 30.75, -483.54 | None | 0x6c030 |
| gener_desant_black1 / gener_desant_black1 / gener_desant_black1 | 181.72, 31.24, -460.75 | None | 0x6c253 |
| gener_desant_black2 / gener_desant_black2 / gener_desant_black2 | 180.13, 31.19, -459.07 | None | 0x6c499 |
| gener_desant_black3 / gener_desant_black3 / gener_desant_black3 | 176.03, 31.04, -457.65 | None | 0x6c6cc |
| Сапсан / gener_desant_black_komandir / gener_desant_black_komandir | 180.41, 31.19, -459.89 | None | 0x6c90d |
| Фриц / gener_frits2 / gener_frits2 | 174.50, 29.36, -537.06 | None | 0x6cb00 |
| Чёрный Доктор / gener_bl_doktor1 / gener_bl_doktor1 | 65.42, 33.62, -529.59 | None | 0x6ccb5 |
| black_generators_stalk1 / black_generators_stalk1 / sim_black_generators_regular | 171.23, 38.29, -446.44 | None | 0x6ce84 |
| black_generators_stalk2 / black_generators_stalk2 / sim_black_generators_regular | 195.14, 38.12, -493.00 | None | 0x6d031 |
| black_generators_stalk3 / black_generators_stalk3 / black_generators_stalk1 | 175.99, 34.31, -492.86 | None | 0x6d1de |
| black_generators_stalk4 / black_generators_stalk4 / black_generators_stalk1 | 158.69, 30.94, -511.21 | None | 0x6d386 |
| black_generators_stalk5 / black_generators_stalk5 / black_generators_stalk2 | 148.78, 30.68, -466.29 | None | 0x6d52e |
| black_generators_stalk6 / black_generators_stalk6 / sim_black_generators_veteran | 166.62, 30.80, -513.05 | None | 0x6d6d6 |
| black_generators_stalk7 / black_generators_stalk7 / black_generators_stalk6 | 157.87, 31.44, -446.48 | None | 0x6d886 |
| black_generators_stalk8 / black_generators_stalk8 / black_generators_stalk6 | 180.65, 31.12, -474.55 | None | 0x6da31 |
| black_generators_stalk9 / black_generators_stalk9 / sim_black_generators_master | 153.21, 30.57, -493.88 | None | 0x6dbdc |
| black_generators_stalk10 / black_generators_stalk10 / black_generators_stalk9 | 175.59, 30.85, -478.64 | None | 0x6dd89 |
| trupak_v_anomalii / trupak_v_anomalii / trupak_v_anomalii | 87.25, 24.60, -15.13 | None | 0x6f088 |
| monolit_shlagbaum1 / monolit_shlagbaum1 / generators_monolit1_vushka1 | 80.06, 24.21, -43.61 | None | 0x71cb0 |
| monolit_shlagbaum2 / monolit_shlagbaum2 / generators_monolit11_chas_vorota | 72.54, 24.59, -43.40 | None | 0x71eb7 |
| monolit_shlagbaum3 / monolit_shlagbaum3 / generators_monolit16_oxran_ekolog | 80.70, 23.87, -38.06 | None | 0x720c0 |
| gener_shlagbaum_freedom1 / gener_shlagbaum_freedom1 / sim_gener_svoboda_master | 80.06, 24.21, -43.61 | None | 0x725b1 |
| gener_shlagbaum_freedom2 / gener_shlagbaum_freedom2 / sim_gener_svoboda_master | 72.54, 24.59, -43.40 | None | 0x72765 |
| gener_shlagbaum_freedom3 / gener_shlagbaum_freedom3 / sim_gener_svoboda_veteran | 80.70, 23.87, -38.06 | None | 0x72916 |
| gener_shlagbaum_freedom4 / gener_shlagbaum_freedom4 / sim_gener_svoboda_veteran | 80.70, 23.87, -38.06 | None | 0x72ac6 |
| Сальвадор / gen_solvador1 / gen_solvador1 | 192.91, 31.33, -477.54 | 9996 | 0x72ef0 |
| Андерсен / gen_andersen1 / gen_andersen1 | 192.74, 31.57, -471.54 | 9995 | 0x731e3 |
| gen_svoboda_parlamenter / gen_svoboda_parlamenter / radar_svoboda_reyd5 | 172.37, 30.74, -486.07 | None | 0x73fd0 |
| Сапсан / gen_sapsan1 / gen_sapsan1 | 178.61, 31.15, -456.30 | 9991 | 0x741ac |
| Пантера / gen_pantera_life / gen_pantera_life | -54.33, 31.53, -251.73 | None | 0x748d8 |
| Фриц / gen_fritz3 / gener_frits2 | 161.42, 30.75, -502.91 | None | 0x7547a |
| Максимилиан / odnonogiy_stalk / odnonogiy_stalk | -216.11, 33.48, -127.92 | 19018 | 0x7616f |
| Призрак / gen_prizrak_izomorf / gen_prizrak_izomorf | -223.51, 42.72, -150.15 | 19017 | 0x766bd |

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|
| gener_prizrak_way_restrictor | 82.08, 25.55, -58.68 | None | cfg=scripts\generators\gener_prizrak_way_restrictor.ltx | 0x68542 |
| gener_prizrak1_way1_restrictor | -139.75, 33.71, -95.69 | None | cfg=scripts\generators\gener_prizrak1_way1_restrictor.ltx | 0x6863f |
| zvezd_vert_otlet_restrictor | 70.79, 32.92, -518.02 | None | cfg=scripts\generators\zvezd_vert_otlet_restrictor.ltx | 0x6b321 |
| udav_1antenna_restrictor | 129.75, 32.31, -433.02 | None | cfg=scripts\generators\udav_1antenna_restrictor.ltx | 0x6b5db |
| udav_2antenna_restrictor | 165.83, 30.84, -470.23 | None | cfg=scripts\generators\udav_2antenna_restrictor.ltx | 0x6b6d0 |
| udav_othod_restrictor | 187.15, 31.41, -473.01 | None | cfg=scripts\generators\gener_udav_othod_restrictor.ltx | 0x6b7c5 |
| sapsan1_othod_restrictor | 180.44, 31.40, -452.53 | None | cfg=scripts\generators\gener_sapsan1_othod_restrictor.ltx | 0x7436b |
| saps_forever_restrictor | 172.56, 30.82, -472.24 | None | cfg=scripts\generators\saps_forever_restrictor.ltx | 0x74540 |
| podstanziy_doza_timer_restrictor | 191.43, 28.54, -567.41 | 17018 | cfg=scripts\generators\gener_baza_doza_timer_restrictor.ltx | 0x747d3 |
| anders_put_warlab_restrictor | 171.96, 30.75, -486.32 | None | cfg=scripts\generators\anders_put_warlab_restrictor.ltx | 0x7598d |
| solvador_put_warlab_restrictor | 171.34, 30.75, -486.15 | None | cfg=scripts\generators\solvador_put_warlab_restrictor.ltx | 0x75a8a |
| baza_doza_timer_restrictor | 137.31, 30.19, -496.22 | 17017 | cfg=scripts\generators\gener_baza_doza_timer_restrictor.ltx | 0x76890 |
| gen_campfire1_restr | -113.40, 37.48, -479.86 | None |  | 0x772f9 |
| gen_campfire2_restr | 23.12, 22.46, -363.32 | None |  | 0x77588 |
| restrictor_art_buluz_generators | -38.12, 32.74, -464.69 | None | cfg=scripts\rad\restrictor_rad_buluzniki.ltx | 0x7765b |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
| chess_rest.restrictor_fritz_2@26 space_restrictor | 158.78, 30.76, -496.66 | 3130/519753 | scripts/chess_rest.script:26 |
| restr_spawn.dok_ot_andersena_sr@898 space_restrictor | -112.50, 37.38, -477.18 | 3096/205477 | scripts/restr_spawn.script:898 |
| restr_spawn.dok_otlet_gen_sr@826 space_restrictor | -107.85, 35.44, -451.22 | 3096/211309 | scripts/restr_spawn.script:826 |
| restr_spawn.dok_podvox_sr@814 space_restrictor | 75.73, 31.72, -510.24 | 3118/424418 | scripts/restr_spawn.script:814 |
| restr_spawn.gen_heli1_hit1_sms_sr@721 space_restrictor | -30.25, 34.38, -246.65 | 3105/300097 | scripts/restr_spawn.script:721 |
| restr_spawn.gen_heli_hit_sms_sr@727 space_restrictor | 72.53, 24.67, -45.28 | 3121/421729 | scripts/restr_spawn.script:727 |
| restr_spawn.gen_trupak_sr@805 space_restrictor | 87.51, 24.62, -15.28 | 3119/438774 | scripts/restr_spawn.script:805 |
| restr_spawn.gener_musik_sr@874 space_restrictor | 74.52, 31.54, -507.31 | 3118/422787 | scripts/restr_spawn.script:874 |
| restr_spawn.gener_no_weapon_zone_sr@715 space_restrictor | 85.99, 30.12, -506.75 | 3118/436543 | scripts/restr_spawn.script:715 |
| restr_spawn.gener_spawn_himera_sr@697 space_restrictor | 171.95, 28.43, -564.96 | 3137/535333 | scripts/restr_spawn.script:697 |
| restr_spawn.gener_spawn_pant_sr@889 space_restrictor | 118.16, 27.16, -504.66 | 3118/473415 | scripts/restr_spawn.script:889 |
| restr_spawn.gener_spawn_zombaki_sr@781 space_restrictor | -124.93, 43.07, -540.10 | 3093/192056 | scripts/restr_spawn.script:781 |
| restr_spawn.gener_spawn_zvez_sr@880 space_restrictor | 105.25, 28.10, -506.87 | 3118/458088 | scripts/restr_spawn.script:880 |
| restr_spawn.idu_na_nz_sr@799 space_restrictor | 87.17, 24.58, -14.02 | 3119/437962 | scripts/restr_spawn.script:799 |
| restr_spawn.krov_gener_spawn1_sr@772 space_restrictor | 42.24, 27.24, -410.45 | 3113/385004 | scripts/restr_spawn.script:772 |
| restr_spawn.molniy_posle_foto_sr@684 space_restrictor | 145.03, 25.97, -503.22 | 3131/503628 | scripts/restr_spawn.script:684 |
| restr_spawn.mu_opozdaly_sr@838 space_restrictor | -96.12, 38.63, -516.37 | 3100/225122 | scripts/restr_spawn.script:838 |
| restr_spawn.pereh_warlab_na_gener_sr@706 space_restrictor | -141.82, 44.79, -492.53 | 3152/171954 | scripts/restr_spawn.script:706 |
| restr_spawn.plan_zahvata_sr@850 space_restrictor | 70.43, 31.76, -506.26 | 3118/418699 | scripts/restr_spawn.script:850 |
| restr_spawn.podgotovka_zahvata_sr@844 space_restrictor | 154.78, 30.68, -500.11 | 3131/514864 | scripts/restr_spawn.script:844 |
| restr_spawn.predesant_black_heli_sr@862 space_restrictor | 171.56, 30.85, -477.32 | 3135/534636 | scripts/restr_spawn.script:862 |
| restr_spawn.sekretnuy_vuhod_sr@868 space_restrictor | 153.20, 30.56, -502.25 | 3131/513289 | scripts/restr_spawn.script:868 |
| restr_spawn.sms_doc_letit_sr@904 space_restrictor | -121.87, 35.19, -478.73 | 3096/195275 | scripts/restr_spawn.script:904 |
| restr_spawn.sms_preduprezhd1_odnonogogo1_sr@690 space_restrictor | -61.58, 34.86, -422.47 | 3101/266472 | scripts/restr_spawn.script:690 |
| restr_spawn.spasibo_frits_sr@832 space_restrictor | 166.50, 30.84, -471.08 | 3132/528849 | scripts/restr_spawn.script:832 |
| restr_spawn.spawn_burer2_mogila_sr@790 space_restrictor | -188.34, 46.44, -558.59 | 3088/119325 | scripts/restr_spawn.script:790 |
| restr_spawn.sv_chern_peregovor_sr@760 space_restrictor | 221.69, 29.39, -490.71 | 3146/592400 | scripts/restr_spawn.script:760 |
| restr_spawn.u_shlagbauma_sr@754 space_restrictor | 81.69, 23.88, -37.54 | 3119/432333 | scripts/restr_spawn.script:754 |
| restr_spawn.u_tretego_generatora_sr@748 space_restrictor | -20.59, 34.22, -245.11 | 3105/311843 | scripts/restr_spawn.script:748 |
| restr_spawn.vert_sbit_timer_sr@910 space_restrictor | -131.70, 38.54, -491.62 | 3096/184058 | scripts/restr_spawn.script:910 |
| restr_spawn.vertuhi_poshli_sr@856 space_restrictor | 168.28, 30.85, -474.62 | 3135/530523 | scripts/restr_spawn.script:856 |
| restr_spawn.video_kursk_sr@820 space_restrictor | -115.72, 37.40, -479.38 | 3096/202310 | scripts/restr_spawn.script:820 |
| restr_spawn.video_vzlet_gen_sr@742 space_restrictor | 83.37, 24.81, -49.88 | 3121/433894 | scripts/restr_spawn.script:742 |
| restr_spawn.vitamin_posrednik_sr@766 space_restrictor | 213.96, 30.26, -498.37 | 3146/583340 | scripts/restr_spawn.script:766 |
| restr_spawn.vkluch_video_vzleta_generators_sr@733 space_restrictor | -105.10, 37.35, -468.50 | 3096/214585 | scripts/restr_spawn.script:733 |
| spawn_restrictor.strelok_taynik_pda6_sr1@59 space_restrictor | -189.70, 47.41, -548.29 | 3082/117716 | scripts/spawn_restrictor.script:59 |
| spawn_restrictor.strelok_taynik_pda6_sr2@68 space_restrictor | -174.30, 49.66, -521.21 | 3089/135088 | scripts/spawn_restrictor.script:68 |
| spawn_restrictor.strelok_taynik_pda6_sr3@77 space_restrictor | -170.44, 46.65, -550.91 | 3088/139967 | scripts/spawn_restrictor.script:77 |
