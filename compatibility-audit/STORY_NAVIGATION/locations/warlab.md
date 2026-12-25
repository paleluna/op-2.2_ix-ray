# warlab

Статическая карта, не инструкция телепорта. Координаты — authored center; проходимость и условия проверяются обычной игрой.

## Переходы

| Переход / packet | Центр XYZ | Цель graph / заявленное имя | Story ID | Silent |
|---|---|---|---:|---|
| warlab_generators_level_changer 0x612f1d | -3.801, 13.300, 22.144 | generators (generators) / 171.748, 30.468, -490.119 | 97096 | False |
| warlab_skladu_level_changer 0x615b8f | 9.886, -7.334, 4.748 | l07_military (l07_military) / 114.933, -9.158, 54.531 | 97097 | False |
| warlab_level_changer_to_brainlab 0x61f8e6 | -4.267, -3.084, -9.490 | l08u_brainlab (l08u_brainlab) / 138.740, 30.650, -18.770 | 97095 | False |

## Задачи с привязкой / подсказкой

| Задача | ID | Основание | Источник |
|---|---|---|---|
| Арты для Клёнова | klenov_vse | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1274 |
| Арты Клёнова | kl_na_walk | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1629 |
| Бесконечность мироздания | maple_rustles_on | explicit authored target or giver | configs/gameplay/tasks_oksana579.xml:272 |
| Вторая часть рецепта | snpt_cp2 | explicit authored target or giver | configs/gameplay/tasks_snp.xml:341 |
| Диск для Пантеры | pant_zadan | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1161 |
| Кража СКАТ-15 | p_z_tri | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1208 |
| Оружие Монолита | taynik_cube | explicit authored target or giver | configs/gameplay/tasks_akill.xml:2282 |
| Пси-антенна | klenov_antena | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1425 |
| Сопровождение, часть 2 | klenov_gol | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1252 |
| Телефон для Пантеры | pantera_fone | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1136 |
| Фото для Клёнова | izomorf_dial | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1903 |
| Цели неизвестного сталкера | razgovor_volazar | explicit authored target or giver | configs/gameplay/tasks_volazar.xml:1 |
| Чучело псевдопса | body_pantera | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1186 |
| Штурм Военной Лаборатории | vitamin_reyd | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1115 |

## NPC: реальные места из all.spawn

| NPC / profile | XYZ | story ID | Packet |
|---|---|---:|---|
| Сальвадор / warlab_solvador2 / warlab_solvador2 | 12.24, -0.54, 28.04 | 19809 | 0x614389 |
| Андерсен / warlab_andersen2 / warlab_andersen2 | 40.83, -3.54, -10.94 | 19820 | 0x6145f8 |
| Витя Голограмма / warlab_golograma / warlab_golograma | 6.09, 5.00, 11.46 | 9979 | 0x6147aa |
| Пантера / pantera_new / pantera_new | 5.79, -7.31, 13.40 | None | 0x614b4d |
| Дембель / body1_pantera_new / body1_pantera_new | 4.08, -7.31, 14.06 | None | 0x614d76 |
| Монорох / body2_pantera_new / body2_pantera_new | 4.70, -7.31, 8.97 | None | 0x614fbc |
| Босс / warlab_boss / warlab_boss | -4.76, -7.12, 3.66 | None | 0x615202 |
| shesterka_boss_1 / shesterka_boss_1 / shesterka_boss_1 | -8.81, -3.15, -0.19 | None | 0x6153ab |
| shesterka_boss_2 / shesterka_boss_2 / shesterka_boss_2 | -7.10, -7.09, 2.23 | None | 0x6155df |
| shesterka_boss_3 / shesterka_boss_3 / bar_killer_attackers_3 | -3.53, -7.31, 4.28 | None | 0x6157a2 |
| shesterka_boss_4 / shesterka_boss_4 / shesterka_boss_4 | -3.63, -7.31, 0.90 | None | 0x61594e |
| О-Сознание Клёнов / warlab_stalker_oso / warlab_stalker_oso | 16.57, -0.54, 24.90 | 19817 | 0x618b83 |
| Лентяй / warlab_sekret_ekolog1 / warlab_sekret_ekolog1 | 24.42, -4.99, 11.12 | 22005 | 0x618d49 |
| warlab_ystreb_freedom1 / warlab_ystreb_freedom1 / sim_warlab_svoboda_master | -3.44, 13.07, 22.58 | None | 0x61957f |
| warlab_okno_freedom3 / warlab_okno_freedom3 / sim_warlab_svoboda_master | -3.44, 13.07, 22.58 | None | 0x619729 |
| warlab_ystreb_freedom2 / warlab_ystreb_freedom2 / sim_warlab_svoboda_veteran | -3.44, 13.07, 22.58 | None | 0x6198d1 |
| warlab_sekret_freedom4 / warlab_sekret_freedom4 / sim_warlab_svoboda_master | -3.44, 13.07, 22.58 | None | 0x619a77 |
| warlab_u_bochek_camp_freedom5 / warlab_u_bochek_camp_freedom5 / sim_warlab_svoboda_regular | -3.44, 13.07, 22.58 | None | 0x619c1e |
| warlab_u_bochek_camp_freedom6 / warlab_u_bochek_camp_freedom6 / sim_warlab_svoboda_veteran | -3.44, 13.07, 22.58 | None | 0x619dcf |
| warlab_u_bochek_walk_freedom7 / warlab_u_bochek_walk_freedom7 / sim_warlab_svoboda_master | -3.44, 13.07, 22.58 | None | 0x619f7c |
| warlab_verx_camp_freedom8 / warlab_verx_camp_freedom8 / sim_warlab_svoboda_master | -3.44, 13.07, 22.58 | None | 0x61a12a |
| warlab_verx_camp_freedom9 / warlab_verx_camp_freedom9 / sim_warlab_svoboda_master | -3.44, 13.07, 22.58 | None | 0x61a2d4 |
| warlab_verx_walk_freedom10 / warlab_verx_walk_freedom10 / sim_warlab_svoboda_regular | -3.44, 13.07, 22.58 | None | 0x61a47e |
| warlab_u_lestniz_camp_freedom11 / warlab_u_lestniz_camp_freedom11 / sim_warlab_svoboda_master | -3.44, 13.07, 22.58 | None | 0x61a62c |
| warlab_u_lestniz_camp_freedom12 / warlab_u_lestniz_camp_freedom12 / sim_warlab_svoboda_regular | -3.44, 13.07, 22.58 | None | 0x61a7dc |
| warlab_u_lestniz_walk_freedom13 / warlab_u_lestniz_walk_freedom13 / sim_warlab_svoboda_regular | -3.44, 13.07, 22.58 | None | 0x61a98f |
| warlab_podval_freedom14 / warlab_podval_freedom14 / sim_warlab_svoboda_regular | -3.44, 13.07, 22.58 | None | 0x61ab42 |
| warlab_podval_freedom15 / warlab_podval_freedom15 / sim_warlab_svoboda_regular | -3.44, 13.07, 22.58 | None | 0x61aced |
| warlab_zenter_freedom16 / warlab_zenter_freedom16 / sim_warlab_svoboda_master | -3.44, 13.07, 22.58 | None | 0x61ae98 |
| warlab_krusha_taynik_freedom17 / warlab_krusha_taynik_freedom17 / sim_warlab_svoboda_master | -3.44, 13.07, 22.58 | None | 0x61b043 |
| Витамин / warlab_vitamin / warlab_vitamin | -3.44, 13.07, 22.58 | 9977 | 0x61b466 |
| warlab_vitamin_body1 / warlab_vitamin_body1 / sim_warlab_svoboda_master | -3.44, 13.07, 22.58 | None | 0x61b628 |
| warlab_vitamin_body2 / warlab_vitamin_body2 / sim_warlab_svoboda_master | -3.44, 13.07, 22.58 | None | 0x61b7d0 |
| Пантера / pantera / pantera | 5.79, -7.31, 13.40 | 9976 | 0x61ba54 |
| Дембель / bodi_pantera1 / bodi_pantera1 | 4.08, -7.31, 14.06 | 9968 | 0x61bc04 |
| Монорох / bodi_pantera2 / bodi_pantera2 | 4.70, -7.31, 8.97 | None | 0x61be4c |
| warlab_ystreb_naemnik1 / warlab_ystreb_naemnik1 / warlab_ystreb_naemnik1 | -4.65, -7.31, 14.68 | None | 0x61c094 |
| warlab_ystreb_naemnik2 / warlab_ystreb_naemnik2 / warlab_ystreb_naemnik2 | -8.91, -7.23, 7.89 | None | 0x61c26f |
| warlab_okno_naemnik3 / warlab_okno_naemnik3 / warlab_okno_naemnik3 | 7.83, 1.15, -7.30 | None | 0x61c480 |
| warlab_sekret_naemnik4 / warlab_sekret_naemnik4 / warlab_sekret_naemnik4 | 12.07, -0.55, 17.64 | None | 0x61c68b |
| warlab_u_bochek_camp_naemnik5 / warlab_u_bochek_camp_naemnik5 / warlab_u_bochek_camp_naemnik5 | -14.44, -15.39, 11.92 | None | 0x61c89c |
| warlab_u_bochek_camp_naemnik6 / warlab_u_bochek_camp_naemnik6 / warlab_u_bochek_camp_naemnik6 | -14.44, -15.39, 11.92 | None | 0x61cad4 |
| warlab_u_bochek_walk_naemnik7 / warlab_u_bochek_walk_naemnik7 / warlab_u_bochek_walk_naemnik7 | -24.95, -11.47, -5.81 | None | 0x61cd07 |
| warlab_verx_camp_naemnik8 / warlab_verx_camp_naemnik8 / warlab_verx_camp_naemnik8 | 0.18, 1.07, 15.16 | None | 0x61cf37 |
| warlab_verx_camp_naemnik9 / warlab_verx_camp_naemnik9 / warlab_verx_camp_naemnik9 | 0.18, 1.07, 15.16 | None | 0x61d15f |
| warlab_verx_walk_naemnik10 / warlab_verx_walk_naemnik10 / warlab_verx_walk_naemnik10 | -14.76, 1.07, 5.23 | None | 0x61d387 |
| warlab_u_lestniz_camp_naemnik11 / warlab_u_lestniz_camp_naemnik11 / warlab_u_lestniz_camp_naemnik11 | -8.56, -7.08, -34.21 | None | 0x61d5aa |
| warlab_u_lestniz_camp_naemnik12 / warlab_u_lestniz_camp_naemnik12 / warlab_u_lestniz_camp_naemnik12 | -8.56, -7.08, -34.21 | None | 0x61d7e5 |
| warlab_u_lestniz_walk_naemnik13 / warlab_u_lestniz_walk_naemnik13 / warlab_u_lestniz_walk_naemnik13 | -16.55, -1.42, -33.70 | None | 0x61da1b |
| warlab_podval_naemnik14 / warlab_podval_naemnik14 / warlab_podval_naemnik14 | -37.86, -11.89, -34.93 | None | 0x61dc50 |
| warlab_podval_naemnik15 / warlab_podval_naemnik15 / warlab_podval_naemnik15 | -4.97, -11.72, -34.97 | None | 0x61de67 |
| warlab_zenter_naemnik16 / warlab_zenter_naemnik16 / warlab_zenter_naemnik16 | 14.55, -3.15, -5.40 | None | 0x61e083 |
| warlab_krusha_taynik_naemnik17 / warlab_krusha_taynik_naemnik17 / warlab_krusha_taynik_naemnik17 | 12.07, 0.77, -16.77 | None | 0x61e298 |
| Костолом / warlab_kostolom_dead / warlab_kostolom_dead | 4.35, -7.31, 12.15 | None | 0x61f0cf |

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|
| warlab_golog_restrictor | 26.24, -4.99, 10.00 | None | cfg=scripts\war\warlab_golog_restrictor.ltx | 0x614973 |
| warlab_restrictor_viamin | 5.79, -7.31, 13.40 | None | cfg=scripts\war\warlab_restrictor_viamin.ltx | 0x614a5f |
| restr_tel_war_1 | 15.80, -8.10, 11.21 | None | cfg=scripts\volazar\vol_restr\war\restr_tel_war_1.ltx | 0x6220bf |
| war_particle_restr_1 | 32.03, -1.84, -2.05 | None | cfg=scripts\volazar\vol_restr\war\war_particle_restr_1.ltx | 0x6221ad |
| war_particle_restr_2 | 31.85, -0.49, -10.50 | None | cfg=scripts\volazar\vol_restr\war\war_particle_restr_2.ltx | 0x6222a5 |
| war_particle_restr_3 | 31.85, -1.49, -10.50 | None | cfg=scripts\volazar\vol_restr\war\war_particle_restr_3.ltx | 0x62239d |
| war_particle_restr_4 | 31.12, 1.62, -11.28 | None | cfg=scripts\volazar\vol_restr\war\war_particle_restr_4.ltx | 0x622495 |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
| restr_spawn.dell_uchen_gen_povtorno_sr@184 space_restrictor | 5.85, 5.00, 11.19 | 3210/5399 | scripts/restr_spawn.script:184 |
| restr_spawn.otsroch_sms_pantera_sr@157 space_restrictor | 13.96, -11.35, -1.04 | 3209/6695 | scripts/restr_spawn.script:157 |
| restr_spawn.pantera_timer_sr@115 space_restrictor | 2.24, -7.31, 10.24 | 3185/4794 | scripts/restr_spawn.script:115 |
| restr_spawn.pili_zayti_after_antenna_sr@175 space_restrictor | 15.17, -0.54, 26.82 | 3215/6941 | scripts/restr_spawn.script:175 |
| restr_spawn.war_psi_sr@100 space_restrictor | 38.21, -3.54, -2.93 | 3223/7757 | scripts/restr_spawn.script:100 |
| restr_spawn.warlab_arhara_spawn_krov_sr@139 space_restrictor | 9.78, -19.70, 17.96 | 3205/6142 | scripts/restr_spawn.script:139 |
| restr_spawn.warlab_kolmogor_sms_sr@166 space_restrictor | 13.96, -11.35, -1.04 | 3209/6695 | scripts/restr_spawn.script:166 |
| restr_spawn.warlab_oso_sr@121 space_restrictor | 19.51, -3.13, 2.26 | 3217/7215 | scripts/restr_spawn.script:121 |
| restr_spawn.warlab_sms2_sr@130 space_restrictor | 12.50, -0.55, 17.58 | 3208/6515 | scripts/restr_spawn.script:130 |
| restr_spawn.warlab_spawn_sklad_sr@106 space_restrictor | -1.10, -7.31, 8.05 | 3185/4214 | scripts/restr_spawn.script:106 |
| restr_spawn.warlab_sr@148 space_restrictor | 0.66, 10.43, 22.88 | 3210/4607 | scripts/restr_spawn.script:148 |
