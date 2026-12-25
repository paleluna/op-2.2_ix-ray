# l06_rostok

Статическая карта, не инструкция телепорта. Координаты — authored center; проходимость и условия проверяются обычной игрой.

## Переходы

| Переход / packet | Центр XYZ | Цель graph / заявленное имя | Story ID | Silent |
|---|---|---|---:|---|
| exit_to_mil_104 0x1c0e19 | -251.090, -0.000, 207.100 | l07_military (L07_military) / -349.810, -3.830, 126.800 | 9104 | False |
| exit_to_bar_01 0x1c1e9d | 42.090, -0.550, 138.940 | l05_bar (L05_Bar) / 50.155, -0.174, 140.720 | 97117 | False |
| exit_to_yantar_01 0x1c1fd1 | -163.280, -10.170, -315.120 | l08_yantar (l08_yantar) / 195.412, 5.878, -245.030 | 608 | False |

## Задачи с привязкой / подсказкой

| Задача | ID | Основание | Источник |
|---|---|---|---|
| Встретиться с Кругловым | bar_resque_information | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1971 |
| Вывести Круглова на Янтарь | bar_resque_information_2 | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1996 |
| Кейс наёмников | freeman_case | explicit authored target or giver | configs/gameplay/tasks_new.xml:127 |
| Лагерь наёмников | zahar_naemnik | explicit authored target or giver | configs/gameplay/tasks_new.xml:516 |

## NPC: реальные места из all.spawn

| NPC / profile | XYZ | story ID | Packet |
|---|---|---:|---|
| rost_naemnik_koster1 / rost_naemnik_koster1 / sim_ros_naem_regular | -147.25, -13.11, -258.77 | None | 0x1bda2b |
| rost_naemnik_koster2 / rost_naemnik_koster2 / sim_ros_naem_regular | -147.25, -13.11, -258.77 | None | 0x1bdbb3 |
| rost_naemnik_koster3 / rost_naemnik_koster3 / sim_ros_naem_master | -147.25, -13.11, -258.77 | None | 0x1bdd3b |
| bandit1_after_x16 / bandit1_after_x16 / bandit1_after_x16 | -62.17, -14.97, -177.15 | None | 0x1be219 |
| bandit2_after_x16 / bandit2_after_x16 / bandit2_after_x16 | -62.17, -14.97, -177.15 | None | 0x1be40e |
| bandit3_after_x16 / bandit3_after_x16 / bandit3_after_x16 | -62.17, -14.97, -177.15 | None | 0x1be61c |
| bandit4_after_x16 / bandit4_after_x16 / bandit4_after_x16 | -62.17, -14.97, -177.15 | None | 0x1be811 |
| bandit5_after_x16 / bandit5_after_x16 / bandit5_after_x16 | -62.17, -14.97, -177.15 | None | 0x1bea0d |
| rostok_naemnik1_grup1 / rostok_naemnik1_grup1 / rostok_naemnik1_grup1 | -158.42, -11.21, -298.07 | None | 0x1bed21 |
| rostok_naemnik2_grup1 / rostok_naemnik2_grup1 / rostok_naemnik2_grup1 | -158.42, -11.21, -298.07 | None | 0x1bef10 |
| rostok_naemnik3_grup1 / rostok_naemnik3_grup1 / rostok_naemnik3_grup1 | -158.42, -11.21, -298.07 | None | 0x1bf106 |
| rostok_naemnik4_grup1 / rostok_naemnik4_grup1 / rostok_naemnik4_grup1 | -158.42, -11.21, -298.07 | None | 0x1bf2f5 |
| rostok_naemnik5_grup1 / rostok_naemnik5_grup1 / rostok_naemnik5_grup1 | -158.42, -11.21, -298.07 | None | 0x1bf4e4 |
| rostok_bandit1_koster / rostok_bandit1_koster / rostok_bandit1_koster | -193.88, -5.36, -67.07 | None | 0x1bf808 |
| rostok_bandit2_koster / rostok_bandit2_koster / rostok_bandit2_koster | -193.88, -5.36, -67.07 | None | 0x1bfa15 |
| rostok_bandit3_koster / rostok_bandit3_koster / rostok_bandit3_koster | -193.88, -5.36, -67.07 | None | 0x1bfc3b |
| Сивый / rost_siv / rost_siv | -82.07, -11.35, -116.48 | 9611 | 0x1bfe48 |
| rost_siv_ohr1 / rost_siv_ohr1 / rost_siv_ohr | -21.98, -1.63, -175.73 | None | 0x1bffdd |
| rost_siv_ohr2 / rost_siv_ohr2 / rost_siv_ohr | -21.98, -1.63, -175.73 | None | 0x1c016e |
| naem_zahar1 / naem_zahar1 / killer_boevik1 | -27.25, 0.07, 145.58 | 9612 | 0x1c02ff |
| naem_zahar2 / naem_zahar2 / killer_boevik2 | -50.18, 0.00, 139.78 | None | 0x1c0494 |
| naem_zahar3 / naem_zahar3 / killer_boevik3 | -50.61, 0.00, 145.39 | None | 0x1c0629 |
| naem_zahar4 / naem_zahar4 / killer_boevik4 | -21.08, -0.00, 152.05 | None | 0x1c07be |
| naem_zahar5 / naem_zahar5 / killer_boevik5 | -21.08, -0.00, 152.05 | None | 0x1c0953 |
| naem_zahar6 / naem_zahar6 / killer_boevik5 | -21.08, -0.00, 152.05 | None | 0x1c0ae8 |
| Джеймс / bar_rostok_james / bar_rostok_james | -253.82, 1.44, 9.50 | 9608 | 0x1c0c7d |
| bar_freedom_attacker_1 / bar_freedom_attacker_1 / bar_Killer_regular | -214.94, -0.00, 164.51 | None | 0x1c39c4 |
| bar_freedom_attacker_4 / bar_freedom_attacker_4 / bar_Killer_regular | -214.96, -0.00, 165.26 | None | 0x1c3b4e |
| bar_freedom_attacker_6 / bar_freedom_attacker_6 / bar_Killer_regular | -214.88, -0.00, 165.91 | None | 0x1c3cd8 |
| bar_freedom_attacker_2 / bar_freedom_attacker_2 / bar_Killer_regular | -214.14, -0.00, 164.46 | None | 0x1c3e62 |
| bar_freedom_attacker_3 / bar_freedom_attacker_3 / bar_Killer_regular | -214.17, -0.00, 165.13 | None | 0x1c3fec |
| bar_freedom_attacker_5 / bar_freedom_attacker_5 / bar_Killer_regular | -214.19, -0.00, 165.84 | None | 0x1c4176 |
| Проф. Круглов / bar_ecolog_professor / bar_ecolog_professor | -294.54, 0.00, 137.97 | 503 | 0x1c4437 |
| bar_ecolog_crush_1 / bar_ecolog_crush_1 / bar_ecolog_guard | -294.02, 0.00, 139.93 | None | 0x1c460c |
| bar_ecolog_crush_3 / bar_ecolog_crush_3 / bar_ecolog_guard | -294.03, 0.00, 139.32 | None | 0x1c4814 |
| bar_ecolog_crush_2 / bar_ecolog_crush_2 / bar_ecolog_guard | -294.77, 0.00, 139.98 | None | 0x1c4a1c |
| bar_ecolog_crush_4 / bar_ecolog_crush_4 / bar_ecolog_guard | -294.76, 0.00, 139.26 | None | 0x1c4c24 |
| Волкодав / bar_freedom_attacker_commander / bar_svoboda_attack_commander | -213.54, -0.00, 165.19 | 509 | 0x1c4e2c |
| bar_spy_killer_2 / bar_spy_killer_2 / bar_Killer_specnaz | -204.40, 0.08, 65.10 | None | 0x1c4fe5 |
| bar_spy_killers_2 / bar_spy_killers_2 / bar_Killer_sniper | -188.31, -0.00, 140.12 | None | 0x1c51d0 |
| bar_spy_killers_1 / bar_spy_killers_1 / bar_Killer_sniper | -148.99, 15.69, 157.42 | None | 0x1c5a21 |
| rostok_dead_stalker_01 / rostok_dead_stalker_01 / bar_Stalker_general | -159.56, 0.40, 101.04 | None | 0x1c5e48 |
| rostok_dead_stalker_03 / rostok_dead_stalker_03 / bar_Stalker_novice | -160.32, 0.16, 100.51 | None | 0x1c5f79 |
| rostok_dead_stalker_02 / rostok_dead_stalker_02 / bar_dolg_regular | -161.08, 0.19, 100.90 | None | 0x1c60c8 |
| bar_ecolog_crush_dead / bar_ecolog_crush_dead / bar_ecolog_guard | -268.87, 0.00, 147.32 | None | 0x1c6215 |
| bar_ecolog_crush_dead_0000 / bar_ecolog_crush_dead_0000 / bar_ecolog_guard | -261.69, 0.00, 146.92 | None | 0x1c6363 |
| bar_ecolog_crush_dead_0001 / bar_ecolog_crush_dead_0001 / bar_ecolog_guard | -265.90, 5.80, 158.42 | None | 0x1c64b6 |
| rostok_dead_stalker_0000 / rostok_dead_stalker_0000 / bar_Stalker_veteran | -198.61, 0.40, 125.80 | None | 0x1c6609 |
| bar_freedom_attacker_7 / bar_freedom_attacker_7 / bar_Killer_regular | -213.19, -0.00, 164.32 | None | 0x1c67c3 |
| bar_freedom_attacker_8 / bar_freedom_attacker_8 / bar_killer_rpg | -251.50, 0.80, 172.59 | None | 0x1c694d |
| bar_ambush_killer_01 / bar_ambush_killer_01 / bar_Killer_sniper_on_enter | -148.02, 15.69, 157.41 | None | 0x1c6f32 |
| bar_ambush_killer_03 / bar_ambush_killer_03 / bar_Killer_regular | -88.99, -0.00, 149.09 | None | 0x1c76cb |
| bar_ambush_killer_05 / bar_ambush_killer_05 / bar_Killer_regular | -251.38, -0.00, 2.64 | None | 0x1c7b40 |
| bar_ambush_killer_07 / bar_ambush_killer_07 / bar_Killer_regular | -246.11, -0.00, 17.81 | None | 0x1c7d80 |
| rostok_stalker_0001 / rostok_stalker_0001 / bar_Killer_sniper_on_enter | -88.72, 4.08, 141.36 | None | 0x1c7fc0 |
| rostok_stalker_0002 / rostok_stalker_0002 / bar_Killer_sniper_on_enter | -88.37, 4.08, 127.12 | None | 0x1c8195 |
| rostok_stalker_0003 / rostok_stalker_0003 / bar_Killer_sniper_on_enter | -88.34, 4.08, 130.62 | None | 0x1c836a |
| rostok_stalker_0004 / rostok_stalker_0004 / bar_Killer_sniper_on_enter | -88.31, 4.08, 138.37 | 595 | 0x1c853f |
| bar_ecolog_crush_dead_0002 / bar_ecolog_crush_dead_0002 / bar_ecolog_guard | -279.40, 3.90, 112.07 | None | 0x1c8a95 |
| bar_ecolog_crush_dead_0003 / bar_ecolog_crush_dead_0003 / bar_ecolog_guard | -283.43, 3.80, 108.45 | None | 0x1c8c16 |
| bar_ambush_killer_09 / bar_ambush_killer_09 / bar_Killer_regular | -254.08, -0.00, 5.89 | None | 0x1c8f43 |
| bar_freedom_attacker_10 / bar_freedom_attacker_10 / bar_Killer_regular | -229.69, 0.80, 174.02 | 601 | 0x1c9183 |
| bar_freedom_attacker_11 / bar_freedom_attacker_11 / bar_Killer_regular | -229.69, 0.80, 174.82 | 603 | 0x1c9328 |
| bar_freedom_attacker_12 / bar_freedom_attacker_12 / bar_Killer_regular | -228.79, 0.80, 174.82 | 604 | 0x1c94cd |
| bar_freedom_attacker_9 / bar_freedom_attacker_9 / bar_Killer_regular | -230.89, 0.80, 173.82 | 602 | 0x1c9672 |
| bar_freedom_attacker_0000 / bar_freedom_attacker_0000 / bar_Killer_regular | -229.62, -0.00, 65.47 | None | 0x1c9816 |
| bar_freedom_attacker_0001 / bar_freedom_attacker_0001 / bar_Killer_regular | -238.19, 0.01, 73.11 | None | 0x1c99ab |
| bar_freedom_attacker_0002 / bar_freedom_attacker_0002 / bar_Killer_regular | -213.64, 0.00, 42.34 | None | 0x1c9b40 |
| bar_freedom_attacker_0003 / bar_freedom_attacker_0003 / bar_Killer_regular | -206.92, 0.02, 52.17 | None | 0x1c9cd5 |
| rostok_stalker_zombied / rostok_stalker_zombied / yan_zombied | -132.56, -6.00, -99.37 | None | 0x1caf29 |
| rostok_stalker_zombied_0000 / rostok_stalker_zombied_0000 / yan_zombied | -139.47, -6.00, -104.46 | None | 0x1cb120 |
| rostok_stalker_zombied_0001 / rostok_stalker_zombied_0001 / yan_zombied | -137.08, -6.00, -101.96 | None | 0x1cb31c |
| rostok_stalker_zombied_0003 / rostok_stalker_zombied_0003 / yan_zombied | -132.12, -6.00, -102.37 | None | 0x1cb518 |
| rostok_stalker_zombied_0004 / rostok_stalker_zombied_0004 / yan_zombied | -72.49, -13.79, -140.34 | None | 0x1cb714 |
| rostok_stalker_zombied_0005 / rostok_stalker_zombied_0005 / yan_zombied | -85.62, -12.40, -154.30 | None | 0x1cb910 |
| rostok_stalker_zombied_0006 / rostok_stalker_zombied_0006 / yan_zombied | -62.94, -15.17, -183.74 | None | 0x1cba86 |
| bar_ambush_killer_02 / bar_ambush_killer_02 / bar_Killer_regular | -146.72, -0.00, 141.63 | None | 0x1cc7e2 |
| bar_ambush_killer_04 / bar_ambush_killer_04 / bar_Killer_regular | -143.46, -0.02, 146.53 | None | 0x1cc9d5 |
| rostok_stalker_0000 / rostok_stalker_0000 / sim_killer_general | -271.01, -0.00, 67.44 | None | 0x1d0863 |

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|
| dt_zone_zvuk_restrictor | -200.59, -0.00, 139.99 | 17019 | active=sr_idle; on_actor_inside={+saxar_after_baty} sr_sound@shooting %=arhara_dialog.spezdetektor_sms% | 0x1bd11c |
| ros_yantar_bandit_restrictor | -159.13, -10.65, -293.28 | None | active=sr_idle; on_actor_inside=nil %=arhara_dialog.band_yantar_sms +band_yantar_spawn% | 0x1be017 |
| rostok_band5_restrictor | -159.24, -10.64, -293.31 | None | active=sr_idle; on_actor_inside={+rostok_band5_prespawn} nil %+rostok_band5_spawn% | 0x1bec02 |
| rostok_naemnik_grup1_restrictor | -61.69, -14.63, -169.09 | None | active=sr_idle; on_actor_inside={+bar_dolg_petrenko_exo_start} nil %+rostok_naemnik_grup1_spawn% | 0x1bf6d3 |
| rostok_electric_fields_restrictor_2 | -268.43, 2.75, 59.70 | None |  | 0x1c56ce |
| rostok_freedom_attack_zone | -282.69, 1.62, 108.78 | None | cfg=scripts\ros\ros_crush_danger_zone.ltx | 0x1c58b2 |
| rostok_sniper_killer_restrictor | -147.73, 15.51, 158.85 | None |  | 0x1c5c35 |
| rostok_tunel_insider | -254.01, -6.09, 88.46 | None | active=sr_idle@inside; on_actor_inside=%+rostok_tunel_searched% nil | 0x1c5d14 |
| rostok_volkodav_talking | -228.76, -0.00, 142.13 | None | active=sr_idle; on_actor_inside=%+bar_actor_heared_freedom_talk% | 0x1c6ad3 |
| rostok_start_killer_combat | -235.11, -0.00, 154.30 | None | cfg=scripts\ros\ros_start_killer_combat.ltx | 0x1c7155 |
| rostok_heli_scene_start_restr | -93.62, 0.06, 147.90 | None | cfg=scripts\ros\ros_crush_spam.ltx | 0x1c7264 |
| rostok_sniper_space_restrictor_01 | -88.93, 4.73, 137.55 | None |  | 0x1c736d |
| rostok_space_restrictor_0001 | -88.70, -0.00, 135.18 | None | active=sr_idle; on_actor_inside=%+rostok_sniper_cheat% | 0x1c744e |
| rostok_space_restrictor | -88.41, 1.07, 147.63 | None | active=sr_idle; on_actor_inside=nil %+rostok_sniper_to_walker% | 0x1c759f |
| bar_help_professor_restrictor | -288.45, -0.00, 109.17 | None | active=sr_idle; on_actor_inside={+bar_kruglov_follow_actor} %+bar_actor_helps_kruglov% | 0x1c78c7 |
| rostok_scientist_guard_restrictor | -289.60, -0.00, 119.75 | None | active=sr_idle; on_actor_inside=nil %+rostok_objective_1% | 0x1c7a10 |
| rostok_sniper_pda_restrictor | 5.31, -0.01, 134.42 | None | cfg=scripts\ros\ros_sniper_pda_restrictor.ltx | 0x1c8714 |
| rostok_cheat_sound_restrictor | -89.38, -0.00, 127.35 | None | active=sr_idle; on_actor_inside={-rostok_sniper_3_die} nil %=play_snd_from_obj(595:characters_voice\scenario\Rostok\sniper_shoot_enemy_1)% | 0x1c8827 |
| rostok_space_restrictor_0002 | -89.00, 4.08, 128.72 | None | cfg=scripts\ros\ros_ecolog_killer_scene.ltx | 0x1c89a4 |
| rostok_secret_way_mapspot | -277.34, -0.00, 108.21 | 596 |  | 0x1c8d97 |
| rostok_volkodav_band_mapspot | -238.69, -0.00, 155.40 | 597 | cfg=scripts\ros\ros_volkodav_band_mapspot.ltx | 0x1c8e50 |
| rostok_volkodav_fire_sound_end | -234.69, 1.61, 155.29 | None |  | 0x1c9f94 |
| rostok_volkodav_fire_sound | -124.04, 1.28, 146.19 | None |  | 0x1ca072 |
| rostok_spawn_naemniki | -225.66, 4.76, 23.18 | None | active=sr_idle; on_actor_inside={+bar_kruglov_follow_actor} sr_idle@1 %+rostok_spawn_naemniki% | 0x1ca14c |
| rostok_kruglov_finish_mapspot | -73.59, -13.82, -143.61 | 605 |  | 0x1ca31d |
| rostok_sniper_space_restrictor_01_0000 | -88.95, 4.73, 122.91 | None |  | 0x1ca3da |
| rostok_tunnel_restrictor_01 | -143.66, -6.00, -97.42 | None | active=sr_idle; on_actor_inside={+bar_kruglov_follow_actor} nil %+bar_kruglov_follow_tunnel% | 0x1cac27 |
| rostok_chase_reastictor_1 | -271.26, 0.00, 102.36 | None |  | 0x1cbbfc |
| rostok_zombied_spawner | -249.02, -0.00, -36.94 | None | active=sr_idle; on_actor_inside=nil %+ros_zombied_spawn_01% | 0x1cc5dc |
| rosros_cutscene | -206.77, 1.40, 117.97 | None | cfg=scripts\ros\ros_fight_cutscene.ltx | 0x1cc703 |
| camp_fire_0001 | -150.66, 0.53, 158.72 | None |  | 0x1ce7b2 |
| camp_fire_0002 | -263.28, 0.53, 14.31 | None |  | 0x1cea4b |
| camp_fire_0003 | -229.84, 1.81, 144.88 | None |  | 0x1cece4 |
| camp_fire_0004 | -185.27, -5.47, -68.39 | None |  | 0x1cf1b9 |
| rostok_chase_restrictor | -266.81, 0.86, 63.54 | None |  | 0x1d6af5 |
| restr_rostok_cheated_zone | -185.79, 3.00, -73.99 | None | cfg=scripts\ros\ros_otbros_restrictor.ltx | 0x1d7123 |
| restr_rostok_cheated_zone2 | -104.38, 0.91, -71.61 | None | cfg=scripts\ros\ros_otbros_restrictor.ltx | 0x1d720f |
| restr_rostok_cheated_zone3 | -159.98, -0.00, -132.33 | None | cfg=scripts\ros\ros_otbros_restrictor.ltx | 0x1d72fc |
| restr_rostok_cheated_zone4 | -291.79, -0.00, 14.27 | None | cfg=scripts\ros\ros_otbros_restrictor.ltx | 0x1d7699 |
| ros_otbros_restrictor | -245.05, -0.00, -63.11 | None | cfg=scripts\ros\ros_otbros_restrictor.ltx | 0x1d7786 |
| ros_otbros_restrictor2 | -226.39, -0.00, -72.25 | None | cfg=scripts\ros\ros_otbros_restrictor.ltx | 0x1d786e |
| ros_otbros_restrictor3 | -191.03, -0.00, -38.48 | None | cfg=scripts\ros\ros_otbros_restrictor.ltx | 0x1d7957 |
| ros_otbros_restrictor4 | -79.45, 6.85, -338.83 | None | cfg=scripts\ros\ros_otbros_restrictor.ltx | 0x1d7a40 |
| ros_otbros_restrictor5 | -268.43, -0.00, -45.38 | None | cfg=scripts\ros\ros_otbros_restrictor.ltx | 0x1d7b29 |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
| spawn_restrictor.baty_zadanie_spawn@499 space_restrictor | -118.37, -6.00, -112.44 | 1426/42961 | scripts/spawn_restrictor.script:499 |
| spawn_restrictor.ros_james_sr1@1380 space_restrictor | -255.39, 1.47, 13.97 | 1395/7847 | scripts/spawn_restrictor.script:1380 |
| spawn_restrictor.ros_james_sr@1368 space_restrictor | -252.97, -0.00, 11.28 | 1395/7844 | scripts/spawn_restrictor.script:1368 |
| spawn_restrictor.ros_siv_sr@1314 space_restrictor | -201.93, -3.33, -63.89 | 1402/26426 | scripts/spawn_restrictor.script:1314 |
