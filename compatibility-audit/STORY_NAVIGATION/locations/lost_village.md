# lost_village

Статическая карта, не инструкция телепорта. Координаты — authored center; проходимость и условия проверяются обычной игрой.

## Переходы

| Переход / packet | Центр XYZ | Цель graph / заявленное имя | Story ID | Silent |
|---|---|---|---:|---|
| lost_village_limansk 0x5a3344 | -86.906, 10.573, -83.416 | limansk (limansk) / 60.450, 3.300, 351.430 | 11529 | False |
| lost_village_hospital 0x5a3472 | 48.999, 7.009, 100.759 | hospital (hospital) / -75.280, 31.860, 854.550 | 11531 | False |

## Задачи с привязкой / подсказкой

| Задача | ID | Основание | Источник |
|---|---|---|---|
| Брат за брата | kolmogor_say | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1332 |
| Глючный "Морской ёж" | glitch_object_on | explicit authored target or giver | configs/gameplay/tasks_oksana579.xml:360 |
| Защита деревни | derevny_zashita | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1404 |
| Осмотр деревни | kolm_obsledov | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1383 |
| Сестра Колмогора | sestra_start | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1349 |
| Штаб карателей | village_shtab | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1366 |

## NPC: реальные места из all.spawn

| NPC / profile | XYZ | story ID | Packet |
|---|---|---:|---|
| after_foto_bandit1 / after_foto_bandit1 / atp_ataker_bandit10 | 88.46, 2.51, -70.97 | None | 0x5909df |
| after_foto_bandit2 / after_foto_bandit2 / atp_ataker_bandit11 | 75.22, 4.55, -60.78 | None | 0x590bee |
| after_foto_bandit3 / after_foto_bandit3 / atp_ataker_bandit12 | 78.18, 4.54, -57.09 | None | 0x590df0 |
| after_foto_bandit4 / after_foto_bandit4 / atp_ataker_bandit14 | 75.38, 2.75, -80.07 | None | 0x590ff2 |
| Капитан Гнус / village_attaks_komander / village_attaks_komander | 76.40, 3.49, -74.44 | None | 0x5919b6 |
| village_attaks_komander_oxrana1 / village_attaks_komander_oxrana1 / village_attaks_big11 | 76.40, 3.49, -74.44 | None | 0x591c23 |
| village_attaks_komander_oxrana2 / village_attaks_komander_oxrana2 / village_attaks_big11 | 76.40, 3.49, -74.44 | None | 0x591e4f |
| village_attaks_komander_oxrana3 / village_attaks_komander_oxrana3 / village_attaks_big11 | 76.40, 3.49, -74.44 | None | 0x59207b |
| village_gulag_small_stalk1 / village_gulag_small_stalk1 / sim_village_stalk_regular | -6.94, 8.77, -63.15 | None | 0x59236b |
| village_gulag_small_stalk2 / village_gulag_small_stalk2 / sim_village_stalk_regular | -6.94, 8.77, -63.15 | None | 0x592521 |
| village_gulag_small_stalk3 / village_gulag_small_stalk3 / sim_village_stalk_regular | -6.94, 8.77, -63.15 | None | 0x5926cf |
| village_bandit1 / village_bandit1 / sim_village_bandit_novice | 86.97, 3.10, -64.25 | None | 0x592ad2 |
| village_bandit2 / village_bandit2 / sim_village_bandit_veteran | 86.97, 3.10, -64.25 | None | 0x592c75 |
| village_bandit3 / village_bandit3 / sim_village_bandit_veteran | 86.97, 3.10, -64.25 | None | 0x592e32 |
| village_bandit4 / village_bandit4 / sim_village_bandit_master | 86.97, 3.10, -64.25 | None | 0x592fdc |
| village_attaks_big1 / village_attaks_big1 / village_magazin_kapatel1 | -28.78, 13.52, 38.68 | None | 0x593414 |
| village_attaks_big2 / village_attaks_big2 / village_magazin_kapatel1 | -28.78, 13.52, 38.68 | None | 0x593612 |
| village_attaks_big3 / village_attaks_big3 / village_magazin_kapatel1 | -28.78, 13.52, 38.68 | None | 0x593810 |
| village_attaks_big4 / village_attaks_big4 / village_magazin_kapatel3 | -26.72, 14.36, 50.77 | None | 0x593a0e |
| village_attaks_big5 / village_attaks_big5 / village_magazin_kapatel3 | -26.72, 14.36, 50.77 | None | 0x593c10 |
| village_attaks_big6 / village_attaks_big6 / village_kapatel2 | -26.72, 14.36, 50.77 | None | 0x593e12 |
| village_attaks_big7 / village_attaks_big7 / village_kapatel2 | -5.29, 14.04, 40.69 | None | 0x594008 |
| village_attaks_big8 / village_attaks_big8 / village_kapatel2 | -5.29, 14.04, 40.69 | None | 0x5941fe |
| village_attaks_big9 / village_attaks_big9 / village_magazin_kapatel2 | -28.78, 13.52, 38.68 | None | 0x5943f4 |
| village_attaks_big10 / village_attaks_big10 / village_magazin_kapatel2 | -26.72, 14.36, 50.77 | None | 0x5945fd |
| village_attaks_big11 / village_attaks_big11 / village_attaks_big11 | -26.72, 14.36, 50.77 | None | 0x594803 |
| village_attaks_bigl2 / village_attaks_bigl2 / village_attaks_big11 | -11.08, 17.05, 67.26 | None | 0x5949fe |
| village_attaks_big13 / village_attaks_big13 / village_attaks_big13 | -5.29, 14.04, 40.69 | None | 0x594bf9 |
| village_attaks_big14 / village_attaks_big14 / village_attaks_big13 | -28.78, 13.52, 38.68 | None | 0x594e04 |
| village_attaks_small1 / village_attaks_small1 / village_magazin_kapatel1 | 74.64, 74.64, 74.64 | None | 0x59500b |
| village_attaks_small2 / village_attaks_small2 / village_magazin_kapatel1 | 73.05, 11.79, 78.27 | None | 0x59520d |
| village_attaks_small3 / village_attaks_small3 / village_magazin_kapatel3 | 73.05, 11.79, 78.27 | None | 0x59540f |
| village_attaks_small4 / village_attaks_small4 / village_magazin_kapatel3 | 88.11, 10.13, 38.07 | None | 0x595611 |
| village_attaks_small5 / village_attaks_small5 / village_kapatel2 | 88.11, 10.13, 38.07 | None | 0x595813 |
| village_attaks_small6 / village_attaks_small6 / village_kapatel2 | 87.75, 10.04, 28.03 | None | 0x595a0d |
| village_attaks_small7 / village_attaks_small7 / village_kapatel2 | 87.75, 10.04, 28.03 | None | 0x595c07 |
| village_attaks_small8 / village_attaks_small8 / village_kapatel2 | 74.64, 2.49, 15.59 | None | 0x595e01 |
| village_attaks_small9 / village_attaks_small9 / village_magazin_kapatel2 | 87.75, 10.04, 28.03 | None | 0x595ffb |
| village_attaks_small10 / village_attaks_small10 / village_attaks_big11 | 88.11, 10.13, 38.07 | None | 0x596204 |
| village_attaks_small11 / village_attaks_small11 / village_attaks_big11 | 73.05, 11.79, 78.27 | None | 0x596403 |
| village_attaks_smalll2 / village_attaks_smalll2 / village_attaks_big11 | 87.75, 10.04, 28.03 | None | 0x596602 |
| village_attaks_small13 / village_attaks_small13 / village_attaks_big13 | 88.11, 10.13, 38.07 | None | 0x596801 |
| village_attaks_small14 / village_attaks_small14 / village_attaks_big13 | 73.05, 11.79, 78.27 | None | 0x596a0c |
| village_attaks_small15 / village_attaks_small15 / village_attaks_big13 | 74.64, 74.64, 74.64 | None | 0x596c17 |
| village_gulag_big_stalk1 / village_gulag_big_stalk1 / sim_village_stalk_master | 20.76, 14.63, 39.42 | None | 0x596e22 |
| village_gulag_big_stalk2 / village_gulag_big_stalk2 / sim_village_stalk_master | 20.76, 14.63, 39.42 | None | 0x596fd9 |
| village_gulag_big_stalk3 / village_gulag_big_stalk3 / sim_village_stalk_master | 20.76, 14.63, 39.42 | None | 0x597190 |
| village_gulag_big_stalk4 / village_gulag_big_stalk4 / sim_village_stalk_novice | 20.76, 14.63, 39.42 | None | 0x597347 |
| village_gulag_big_stalk5 / village_gulag_big_stalk5 / sim_village_stalk_novice | 20.76, 14.63, 39.42 | None | 0x5974f1 |
| village_gulag_big_stalk6 / village_gulag_big_stalk6 / sim_village_stalk_regular | 19.03, 15.34, 47.65 | None | 0x59769b |
| village_gulag_big_stalk7 / village_gulag_big_stalk7 / sim_village_stalk_veteran | 19.03, 15.34, 47.65 | None | 0x597850 |
| Пантера / village_pantera / village_pantera | 49.83, 3.93, 93.17 | 9982 | 0x597fb7 |
| Прапорщик Сидоренко / village_kapatel3 / village_kapatel1 | 57.38, 10.62, 26.92 | None | 0x598283 |
| village_zaschita_stalk1 / village_zaschita_stalk1 / village_nachalo_stalk3 | 20.76, 14.63, 39.42 | None | 0x59847d |
| village_zaschita_stalk2 / village_zaschita_stalk2 / village_nachalo_stalk3 | 20.76, 14.63, 39.42 | None | 0x59865e |
| village_zaschita_stalk3 / village_zaschita_stalk3 / village_nachalo_stalk3 | 20.76, 14.63, 39.42 | None | 0x59883f |
| village_zaschita_stalk4 / village_zaschita_stalk4 / village_nachalo_stalk2 | 20.76, 14.63, 39.42 | None | 0x598a20 |
| village_zaschita_stalk5 / village_zaschita_stalk5 / village_nachalo_stalk2 | 20.76, 14.63, 39.42 | None | 0x598bf4 |
| village_zaschita_stalk6 / village_zaschita_stalk6 / village_nachalo_stalk1 | 19.03, 15.34, 47.65 | None | 0x598dc8 |
| village_zaschita_stalk7 / village_zaschita_stalk7 / village_nachalo_stalk1 | 19.03, 15.34, 47.65 | None | 0x598fa6 |
| village_obsled_voen1 / village_obsled_voen1 / village_magazin_kapatel3 | 30.79, 10.16, -33.13 | None | 0x59b066 |
| village_obsled_voen2 / village_obsled_voen2 / village_magazin_kapatel3 | 19.10, 8.83, -77.17 | None | 0x59b26c |
| village_obsled_voen3 / village_obsled_voen3 / village_magazin_kapatel3 | 74.61, 11.79, 68.20 | None | 0x59b472 |
| village_obsled_voen4 / village_obsled_voen4 / village_magazin_kapatel3 | 85.87, 13.76, 55.86 | None | 0x59b678 |
| village_stalker_zombied1 / village_stalker_zombied1 / esc_arhara_stalker_zombied | -0.64, 9.18, -69.14 | None | 0x59b96c |
| village_stalker_zombied2 / village_stalker_zombied2 / esc_arhara_stalker_zombied1 | 3.65, 9.19, -66.03 | None | 0x59bb9d |
| Колмогор / kolmogor / kolmogor | 72.78, 2.49, 15.37 | 9981 | 0x59ce7e |
| Пилигрим / village_piligrim / village_piligrim | 48.33, 3.94, 89.49 | None | 0x59d129 |
| village_plennuy / village_plennuy / village_plennuy | 48.00, 3.93, 83.64 | None | 0x59d2f9 |
| village_nachalo_stalk1 / village_nachalo_stalk1 / village_nachalo_stalk1 | 74.01, 2.49, 16.03 | None | 0x59d4c6 |
| village_nachalo_stalk2 / village_nachalo_stalk2 / village_nachalo_stalk2 | 74.01, 2.49, 16.03 | None | 0x59d6a4 |
| village_nachalo_stalk3 / village_nachalo_stalk3 / village_nachalo_stalk3 | 74.01, 2.49, 16.03 | None | 0x59d878 |
| village_stalk_dead1 / village_stalk_dead1 / village_stalk_dead1 | -18.23, 2.18, -5.35 | None | 0x59da59 |
| village_stalk_dead2 / village_stalk_dead2 / village_stalk_dead2 | -39.91, 2.43, -9.58 | None | 0x59dbec |
| village_stalk_dead3 / village_stalk_dead3 / village_stalk_dead3 | -44.37, 2.43, -7.41 | None | 0x59dd85 |
| village_brat_dead / village_brat_dead / village_brat_dead | -43.01, 2.43, -5.27 | None | 0x59df21 |
| Прапорщик Сидоренко / village_kapatel1 / village_kapatel1 | 45.73, 2.54, 40.87 | None | 0x59e0ba |
| village_kapatel2 / village_kapatel2 / village_kapatel2 | 54.81, 2.47, 39.50 | None | 0x59e2ab |
| village_magazin_kapatel1 / village_magazin_kapatel1 / village_magazin_kapatel1 | -34.26, 2.68, -2.33 | None | 0x59e49c |
| village_magazin_kapatel2 / village_magazin_kapatel2 / village_magazin_kapatel2 | -40.42, 2.43, 1.79 | None | 0x59e6b1 |
| village_magazin_kapatel3 / village_magazin_kapatel3 / village_magazin_kapatel3 | -40.19, 2.43, -2.21 | None | 0x59e8cd |
| Лейтенант Ветроплюев / village_xolm_kapatel1 / village_xolm_kapatel1 | 21.44, 14.00, 31.57 | None | 0x59eae2 |
| Сержант Мародёров / village_xolm_kapatel2 / village_xolm_kapatel2 | 24.29, 15.26, 48.41 | None | 0x59ecf1 |
| village_xolm_kapatel3 / village_xolm_kapatel3 / village_xolm_kapatel3 | 6.47, 13.15, 20.30 | None | 0x59eefa |
| Лейтенант Борода / village_xolm_kapatel4 / village_xolm_kapatel4 | 24.82, 13.79, 31.21 | None | 0x59f103 |

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|
| village_heli_attack_zone | 32.53, 16.84, 49.94 | None | cfg=scripts\lost_village\village_heli_attack_zone.ltx | 0x597db4 |
| village_pantera_kamp_restrictor | 2.00, 13.10, 53.52 | None | cfg=scripts\lost_village\village_pantera_kamp_restrictor.ltx | 0x59817e |
| village_pantera_prishla_restrictor | 24.23, 14.00, 27.17 | None | cfg=scripts\lost_village\village_pantera_prishla_restrictor.ltx | 0x599184 |
| village_teleport_restrictor | 50.46, 3.93, 80.26 | None | cfg=scripts\lost_village\village_teleport_restrictor.ltx | 0x59cd81 |
| village_kolmogor_magazin | -46.19, 2.43, -6.34 | None | cfg=scripts\lost_village\village_kolmogor_magazin.ltx | 0x59d032 |
| camp_fire_0001 | 92.04, 3.05, -64.67 | None |  | 0x5a2432 |
| vil_camp_fire_0000 | -3.27, 9.40, -64.75 | None |  | 0x5a26cb |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
| chess_rest.restrictor_village@65 space_restrictor | -37.19, 2.25, -24.91 | 3326/4394 | scripts/chess_rest.script:65 |
| restr_spawn.kap_tele_sr@527 space_restrictor | 76.40, 3.49, -74.43 | 3335/36620 | scripts/restr_spawn.script:527 |
| restr_spawn.kolm_stroy_sms_sr@551 space_restrictor | 47.41, 10.59, 26.32 | 3330/27737 | scripts/restr_spawn.script:551 |
| restr_spawn.kolmo_say_pobeda_sms_sr@545 space_restrictor | -33.24, 2.21, -2.30 | 3326/5769 | scripts/restr_spawn.script:545 |
| restr_spawn.pili_sdelal_psevdofoto_sr@557 space_restrictor | 20.66, 14.00, 26.71 | 3330/19515 | scripts/restr_spawn.script:557 |
| restr_spawn.privyzka_generatorov_sr@539 space_restrictor | 17.84, 23.87, 89.72 | 3328/18515 | scripts/restr_spawn.script:539 |
| restr_spawn.sms_ot_klenov_sr@509 space_restrictor | 20.39, 14.65, 39.61 | 3330/19540 | scripts/restr_spawn.script:509 |
| restr_spawn.spawn_dialog_foto_sr@564 space_restrictor | 77.93, 4.72, -67.09 | 3335/37016 | scripts/restr_spawn.script:564 |
| restr_spawn.vertuxa_kapitana_sr@533 space_restrictor | 20.56, 13.80, 34.25 | 3330/19532 | scripts/restr_spawn.script:533 |
| restr_spawn.village_no_karavan_sr@437 space_restrictor | 20.61, 13.99, 29.64 | 3330/19521 | scripts/restr_spawn.script:437 |
| restr_spawn.village_obsled_bloodsucker1_sr@401 space_restrictor | 32.21, -2.85, -2.64 | 3332/23313 | scripts/restr_spawn.script:401 |
| restr_spawn.village_obsled_burer_sr@410 space_restrictor | 32.21, -2.85, -2.64 | 3332/23313 | scripts/restr_spawn.script:410 |
| restr_spawn.village_obsled_dog1_sr@383 space_restrictor | 94.41, -0.58, -72.19 | 3335/42167 | scripts/restr_spawn.script:383 |
| restr_spawn.village_obsled_dog2_sr@374 space_restrictor | 29.84, 9.67, -41.60 | 3329/22550 | scripts/restr_spawn.script:374 |
| restr_spawn.village_obsled_flesh1_sr@392 space_restrictor | 88.66, 4.09, -30.48 | 3334/40534 | scripts/restr_spawn.script:392 |
| restr_spawn.village_obsled_izlom_sr@500 space_restrictor | 79.81, 10.15, 39.42 | 3333/37791 | scripts/restr_spawn.script:500 |
| restr_spawn.village_obsled_voen1_sr@491 space_restrictor | 62.85, 4.22, -38.95 | 3334/32415 | scripts/restr_spawn.script:491 |
| restr_spawn.village_obsled_voen2_sr@482 space_restrictor | 15.36, 8.29, -51.27 | 3329/17910 | scripts/restr_spawn.script:482 |
| restr_spawn.village_obsled_voen3_sr@473 space_restrictor | 66.38, 11.50, 62.94 | 3333/33661 | scripts/restr_spawn.script:473 |
| restr_spawn.village_obsled_voen4_sr@464 space_restrictor | 77.10, 10.22, 44.70 | 3333/36947 | scripts/restr_spawn.script:464 |
| restr_spawn.village_obsled_zombari1_sr@455 space_restrictor | 10.78, 9.25, -68.27 | 3329/16402 | scripts/restr_spawn.script:455 |
| restr_spawn.village_obsledovanie_sr@419 space_restrictor | 92.20, 2.62, -63.38 | 3335/41588 | scripts/restr_spawn.script:419 |
| restr_spawn.village_pantera_otvet_sr@518 space_restrictor | -78.96, 9.97, -82.44 | 3324/450 | scripts/restr_spawn.script:518 |
| restr_spawn.village_plen_sms_sr@446 space_restrictor | 49.51, 3.93, 92.95 | 3331/28591 | scripts/restr_spawn.script:446 |
| restr_spawn.village_sms_kap_sr@428 space_restrictor | 40.77, 10.59, 26.63 | 3330/25602 | scripts/restr_spawn.script:428 |
