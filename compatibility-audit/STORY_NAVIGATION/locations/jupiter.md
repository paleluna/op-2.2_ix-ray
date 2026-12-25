# jupiter

Статическая карта, не инструкция телепорта. Координаты — authored center; проходимость и условия проверяются обычной игрой.

## Переходы

| Переход / packet | Центр XYZ | Цель graph / заявленное имя | Story ID | Silent |
|---|---|---|---:|---|

## Задачи с привязкой / подсказкой

| Задача | ID | Основание | Источник |
|---|---|---|---|
| Совместный путь | morozko_kvest_task | explicit authored target or giver | configs/gameplay/tasks_buusty.xml:381 |

## NPC: реальные места из all.spawn

| NPC / profile | XYZ | story ID | Packet |
|---|---|---:|---|
| Батя / upiter_baty / upiter_baty | -153.22, 26.79, -476.80 | 30137 | 0xab396 |
| upi_sdelka_ekolog1 / upi_sdelka_ekolog1 / upi_sdelka_ekolog1 | -8.45, 7.10, 258.05 | 30146 | 0xabca1 |
| upi_sdelka_ekolog2 / upi_sdelka_ekolog2 / upi_sdelka_ekolog2 | -8.45, 7.10, 258.05 | 30147 | 0xabe79 |
| Шмуэль Либерман / upi_sdelka_ekolog3 / upi_sdelka_ekolog3 | -8.45, 7.10, 258.05 | 30148 | 0xac043 |
| upi_sdelka_ekolog4 / upi_sdelka_ekolog4 / upi_sdelka_ekolog4 | -8.45, 7.10, 258.05 | 30149 | 0xac216 |
| upi_sdelka_mono1 / upi_sdelka_mono1 / upi_sdelka_soldier1 | 65.99, 2.81, 212.64 | 30150 | 0xac3f1 |
| upi_sdelka_mono2 / upi_sdelka_mono2 / upi_sdelka_soldier2 | 65.99, 2.81, 212.64 | 30151 | 0xac5b9 |
| upi_sdelka_mono3 / upi_sdelka_mono3 / upi_sdelka_soldier3 | 65.99, 2.81, 212.64 | 30152 | 0xac789 |
| upi_sdelka_mono4 / upi_sdelka_mono4 / upi_sdelka_soldier4 | 71.73, 2.94, 208.09 | 30153 | 0xac94b |
| upi_sdelka_mono5 / upi_sdelka_mono5 / upi_sdelka_soldier5 | 71.73, 2.94, 208.09 | 30154 | 0xacb0d |
| Майор Падликов / upi_mayor_padla / upi_mayor_padla | 71.73, 2.94, 208.09 | 30155 | 0xaccdd |
| upi_sdelka_sniper2 / upi_sdelka_sniper2 / upi_sdelka_sniper2 | 221.64, -6.90, 171.05 | 30156 | 0xacfa6 |
| Лейтенант Морозко / leteha_morozko / leteha_morozko | 71.73, 2.94, 208.09 | 30157 | 0xad242 |
| upi_sdelka_sniper3 / upi_sdelka_sniper3 / upi_sdelka_sniper2 | 2.30, 5.74, 190.92 | None | 0xad405 |
| ozersky / ozersky / ozersky | -158.32, 0.84, -134.39 | 19936 | 0xaf6e3 |
| kill_stalker_lager_upiter_01 / kill_stalker_lager_upiter_01 / sim_killer_veteran | 118.70, 17.55, -384.21 | None | 0xb169a |
| kill_stalker_lager_upiter_02 / kill_stalker_lager_upiter_02 / sim_killer_master | 118.70, 17.55, -384.21 | None | 0xb1843 |
| kill_stalker_lager_upiter_03 / kill_stalker_lager_upiter_03 / sim_killer_master | 118.70, 17.55, -384.21 | None | 0xb19eb |
| Гаваец / jup_yan_gavaec_barmen / jup_yan_gavaec_barmen | -56.47, 3.49, 204.87 | 30176 | 0xbbe29 |
| Азот / jup_yan_azot_tech / jup_yan_azot_tech | -45.92, 3.49, 177.36 | 30195 | 0xbbfdb |
| Шульга / jup_yan_shulga_duty_leader / jup_yan_shulga_duty_leader | -58.56, 3.49, 176.82 | None | 0xbc181 |
| Кардан / jup_yan_kardan / jup_yan_kardan | -40.99, 3.48, 178.40 | None | 0xbc339 |

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|
| upiter_baty_otlet_heli_restrictor | -150.85, 26.79, -472.03 | None | cfg=scripts\jupiter\jup_baty_otlet_heli_restrictor.ltx | 0xab539 |
| restr_ozersky_check_1 | -92.26, 23.83, -279.99 | None | cfg=scripts\volazar\vol_restr\jup\restr_ozersky_check_1.ltx | 0xadb25 |
| restr_ozersky_check_2 | -78.26, 23.97, -343.06 | None | cfg=scripts\volazar\vol_restr\jup\restr_ozersky_check_2.ltx | 0xadc1f |
| restr_ozersky_check_3 | 84.61, 23.96, -358.71 | None | cfg=scripts\volazar\vol_restr\jup\restr_ozersky_check_3.ltx | 0xadd19 |
| restr_ozersky_check_4 | -117.67, -0.39, -147.21 | None | cfg=scripts\volazar\vol_restr\jup\restr_ozersky_check_4.ltx | 0xade13 |
| restr_ozersky_check_6 | -391.19, 11.42, -14.37 | None | cfg=scripts\volazar\vol_restr\jup\restr_ozersky_check_6.ltx | 0xadf0d |
| restr_fly_jup_1 | -405.27, 21.22, 437.72 | None | cfg=scripts\volazar\vol_restr\jup\restr_fly_jup_1.ltx | 0xae007 |
| camp_fire_upiter_01 | 119.42, 17.46, -384.74 | None |  | 0xb1309 |
| camp_fire_upiter_02 | -193.44, -4.93, 78.14 | None |  | 0xb1d5d |
| jup_koster_stoyanka_restr | -105.55, -0.36, -134.19 | None |  | 0xb448e |
| jup_koster_vishka_cemzavod_restr | 356.51, 33.38, 336.43 | None |  | 0xb4824 |
| jup_koster_vagoncik_restr | 310.87, 28.80, -136.17 | None |  | 0xb4e23 |
| jup_koster_jupiter_adm_restr | 377.97, 27.99, -235.18 | None |  | 0xb556f |
| jup_koster_betvanna_restr | 207.15, 17.35, -320.27 | None |  | 0xb6063 |
| jup_koster_baza_restr | 208.09, 28.41, -487.07 | None |  | 0xb68c0 |
| jup_koster_baza2_restr | 219.22, 28.20, -421.42 | None |  | 0xb6c3a |
| jup_koster_ventkompl_restr | -68.71, 23.97, -322.44 | None |  | 0xb7395 |
| jup_koster_kpp_restr | 44.74, 23.98, -194.44 | None |  | 0xb7854 |
| jup_koster_most_restr | -366.55, -2.06, -219.19 | None |  | 0xb831d |
| jup_koster_gradir_restr | -190.65, 10.33, 361.24 | None |  | 0xb87c9 |
| jup_koster_skladkont_restr | -388.50, 0.31, -368.03 | None |  | 0xb8b4f |
| jup_koster_skladkont2_restr | -415.32, 0.31, -374.14 | None |  | 0xb9072 |
| jup_koster_tunnel_restr | -349.93, 3.74, 407.85 | None |  | 0xb944b |
| jup_koster_cemzavod1_restr | 376.65, 3.58, 318.03 | None |  | 0xb9827 |
| restrictor_art_buluz_jup | -341.32, -4.39, 208.47 | None | cfg=scripts\rad\restrictor_rad_buluzniki.ltx | 0xbccba |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
| chess_rest.info_family_relics_sr@459 space_restrictor | -282.54, 3.70, 407.31 | 3703/237202 | scripts/chess_rest.script:459 |
| chess_rest.teleport_captivity_1@181 space_restrictor | -380.80, 2.69, 7.60 | 3708/73337 | scripts/chess_rest.script:181 |
| chess_rest.teleport_captivity_2@186 space_restrictor | -390.95, 11.57, -11.99 | 3708/57653 | scripts/chess_rest.script:186 |
| snp_spawn.n_inventory_box_jupiter11_1@784 space_restrictor | -59.71, 17.07, -316.93 | 3710/619930 | scripts/snp_spawn.script:784 |
| spawn_restrictor.aaz_oboroten_sr1@1514 space_restrictor | -337.98, -4.06, 219.45 | 3704/144345 | scripts/spawn_restrictor.script:1514 |
| spawn_restrictor.alexandrych_taynik_sr@351 space_restrictor | -445.50, 3.29, -339.29 | 3702/3816 | scripts/spawn_restrictor.script:351 |
| spawn_restrictor.batay_ploshadka1_sr@375 space_restrictor | -141.84, 26.83, -397.65 | 3714/479022 | scripts/spawn_restrictor.script:375 |
| spawn_restrictor.batay_ploshadka_sr@362 space_restrictor | -141.84, 26.83, -397.65 | 3714/479022 | scripts/spawn_restrictor.script:362 |
| spawn_restrictor.dimak_toolkit_sr1@1498 space_restrictor | 42.05, 23.97, -186.65 | 3727/785804 | scripts/spawn_restrictor.script:1498 |
| spawn_restrictor.greshnik_trap_sr1@1508 space_restrictor | 56.71, 28.04, -182.46 | 3727/811447 | scripts/spawn_restrictor.script:1508 |
| spawn_restrictor.izverg_spawn_sr@880 space_restrictor | 323.66, 27.54, -358.38 | 3745/1235490 | scripts/spawn_restrictor.script:880 |
| spawn_restrictor.mercenary_dogovor_sr1@1473 space_restrictor | 336.33, 34.31, -257.18 | 3743/1252781 | scripts/spawn_restrictor.script:1473 |
| spawn_restrictor.perevert_upiter_sr1@1722 space_restrictor | -378.81, 4.22, 396.91 | 3703/111766 | scripts/spawn_restrictor.script:1722 |
| spawn_restrictor.shalyi_rukzak_upi@574 space_restrictor | 323.60, 27.54, -297.96 | 3745/1234552 | scripts/spawn_restrictor.script:574 |
| spawn_restrictor.upiter_actordeath_sr@420 space_restrictor | 354.83, 3.60, 329.59 | 3746/1281411 | scripts/spawn_restrictor.script:420 |
| spawn_restrictor.upiter_proval_sdelki@427 space_restrictor | 91.80, 1.59, 232.35 | 3732/871499 | scripts/spawn_restrictor.script:427 |
| spawn_restrictor.upiter_sdelka_sr@408 space_restrictor | 363.63, 37.84, 335.27 | 3746/1293266 | scripts/spawn_restrictor.script:408 |
| spawn_restrictor.zhara_tonnel1_sr@341 space_restrictor | 408.01, 3.95, -72.87 | 3744/1359711 | scripts/spawn_restrictor.script:341 |
| spawn_restrictor.zhara_tonnel_sr@329 space_restrictor | 421.62, 9.95, -78.32 | 3744/1381707 | scripts/spawn_restrictor.script:329 |
