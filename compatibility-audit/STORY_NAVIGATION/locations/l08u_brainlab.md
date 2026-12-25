# l08u_brainlab

Статическая карта, не инструкция телепорта. Координаты — authored center; проходимость и условия проверяются обычной игрой.

## Переходы

| Переход / packet | Центр XYZ | Цель graph / заявленное имя | Story ID | Silent |
|---|---|---|---:|---|
| exit_to_yantar_tunnel_01 0x22bc28 | -122.482, 15.214, -17.249 | l08_yantar (l08_yantar) / -240.737, -19.115, -43.083 | None | True |
| exit_to_yantarl_01 0x22bd6a | 151.061, 39.933, -14.887 | l08_yantar (l08_yantar) / 5.004, -1.266, -13.964 | None | False |

## Задачи с привязкой / подсказкой

| Задача | ID | Основание | Источник |
|---|---|---|---|
| Взять документы | yan_find_ghost_task | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:3064 |

## NPC: реальные места из all.spawn

| NPC / profile | XYZ | story ID | Packet |
|---|---|---:|---|
| brainlab_ecolog_trupik / brainlab_ecolog_trupik / bar_ecolog_guard | -42.10, 27.13, -10.47 | None | 0x22a92f |
| Автофокус настроен. Фотоаппарат готов. Выньте оружие из автоматного слота. / foto_monolitovets / foto_monolitovets | -45.12, 17.61, -8.74 | None | 0x22af4a |
| x16_exozombied / x16_exozombied / yan_zombied_master | 118.10, 30.65, -18.05 | None | 0x22bea6 |
| x16_exozombied_0000 / x16_exozombied_0000 / yan_zombied_veteran | 116.43, 30.65, -13.64 | None | 0x22c27f |
| x16_zombied_stalker_0001 / x16_zombied_stalker_0001 / yan_zombied_veteran | 79.13, 10.18, -19.55 | None | 0x22c48b |
| x16_zombied_0004 / x16_zombied_0004 / ekolog_zombi_zelen | -49.35, 3.47, -18.93 | None | 0x22c72f |
| x16_zombied_0005 / x16_zombied_0005 / yan_zombied_veteran | -38.10, 3.47, -9.06 | None | 0x22c8f9 |
| x16_zombied_0007 / x16_zombied_0007 / yan_zombied | -40.91, 11.57, -18.78 | None | 0x22cac1 |
| Призрак / x16_stalker_ghost / yan_ghost | -122.67, 21.59, -31.51 | 918 | 0x22d1ef |
| level_prefix_stalker_zombied / level_prefix_stalker_zombied / ekolog_zombied_zheltuy | 39.14, 5.55, 9.15 | None | 0x22e0a6 |
| level_prefix_stalker_zombied_0001 / level_prefix_stalker_zombied_0001 / yan_Zombied_ambush | 41.22, 5.57, 8.47 | None | 0x22e2cf |
| level_prefix_stalker_zombied_0003 / level_prefix_stalker_zombied_0003 / yan_Zombied_ambush | 35.68, 5.67, -9.29 | None | 0x22e4f4 |
| x16_zombied_0000 / x16_zombied_0000 / yan_zombied | -6.32, 1.10, -1.34 | None | 0x22efe9 |
| x16_zombied_0003 / x16_zombied_0003 / yan_fresh_Zombied | -6.16, 1.18, -16.18 | None | 0x22f1d9 |
| x16_zombied_0009 / x16_zombied_0009 / yan_fresh_Zombied | -16.27, 0.13, -13.39 | None | 0x22f3ce |
| x16_zombied_0018 / x16_zombied_0018 / yan_zombied_veteran | -91.14, 21.58, -19.96 | None | 0x22f5c3 |
| x16_zombied_0017 / x16_zombied_0017 / yan_zombied_veteran | -81.65, 21.58, -11.54 | None | 0x22f7c1 |
| x16_zombied_0013 / x16_zombied_0013 / yan_zombied | -66.05, 19.37, -10.98 | None | 0x22f9bf |
| x16_zombied_0019 / x16_zombied_0019 / yan_zombied_veteran | -63.64, 3.36, -18.80 | None | 0x22fbaf |
| x16_zombied_0021 / x16_zombied_0021 / yan_zombied_veteran | -42.06, 11.55, 3.98 | None | 0x22fd77 |
| level_prefix_stalker_zombied_0000 / level_prefix_stalker_zombied_0000 / yan_Zombied_ambush | 75.58, 10.18, -20.69 | None | 0x230525 |
| level_prefix_stalker_zombied_0002 / level_prefix_stalker_zombied_0002 / yan_Zombied_ambush | 62.59, 5.59, -10.35 | None | 0x231a3e |

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|
| saxar_teleport_done_restrictor | -47.05, 27.13, -10.97 | None | active=sr_idle; on_actor_inside={+kvest_saxar_teleport_start} sr_idle@time | 0x22a6bf |
| perehov_naruzhu_restrictor | -45.40, 18.98, -12.35 | None | active=sr_idle; on_actor_inside={+kvest_saxar_teleport_done} sr_idle@time | 0x22aad3 |
| spawn_zivnost_restrictor | -91.17, 21.58, -25.79 | None | active=sr_idle; on_actor_inside=sr_idle@time | 0x22b10e |
| spawn_foto_monolitovets_restrictor | -61.78, 18.82, -8.33 | None | active=sr_idle; on_actor_inside={+izomorf_dialog_start} sr_idle@time | 0x22b251 |
| spawn_exhimera_restrictor | -95.70, 21.55, -31.01 | None | active=sr_idle; on_actor_inside={+spawn_foto_monolitovets} sr_idle@time | 0x22b3ad |
| x16_space_restrictor | 133.77, 38.30, -15.69 | None |  | 0x22c65b |
| x16_space_restrictor_2 | 114.14, 19.45, -12.98 | None |  | 0x22d362 |
| x16_space_restrictor_0000 | -45.01, 14.29, -12.54 | None | cfg=scripts\x16\x16_brain_system_message.ltx | 0x22d438 |
| x16_space_restrictor_03 | -122.45, 24.94, -30.10 | None |  | 0x22d527 |
| x16_timer_restrictor | -42.00, 7.30, -11.48 | None | active=sr_idle; on_actor_inside={+yan_labx16_switcher_primary_off} nil, sr_timer@1 %=play_snd(characters_voice\scenario\radar\rad_hat_1)% | 0x22d5fe |
| x16_space_restrictor_ghost_pda | -75.06, 5.59, -10.24 | None | active=sr_idle; on_info={-yan_provodnik_spawn +yan_has_ghost_pda} nil %=yan_ghost_pda% | 0x22dbb2 |
| x16_restrictor_main_pult | -45.17, 22.63, 11.57 | None |  | 0x22dcdc |
| x16_space_restrictor_0001 | -120.54, 14.85, -18.21 | None |  | 0x22ddb4 |
| yan_zasada_restrictor | 48.35, 5.55, -6.54 | None | active=sr_idle; on_actor_inside={-yan_test_info} nil %+yan_test_info =play_snd_from_obj(923:ambient\x16\x16_grate_fall)% | 0x22e719 |
| yan_controller_respawn_01 | -92.13, 24.94, -13.73 | None | active=sr_idle; on_actor_inside=%+yan_controller_respawn_01% | 0x22ea78 |
| yan_controller_respawn_01_0000 | 100.54, 5.57, -16.33 | None | active=sr_idle; on_actor_inside={-brain_snork_respawn_01} nil %+brain_snork_respawn_01 =play_snd_from_obj(923:monsters\bloodsucker\bloodsucker_script_attack_0)% | 0x22ed83 |
| yantar_psi_radiotion_75 | -41.31, 5.87, -10.80 | None | cfg=scripts\x16\x16_psi_radiotion_75.ltx | 0x22ff57 |
| x18_sound_restrictor_0001 | 68.81, 5.59, -12.15 | None | active=ph_idle; on_actor_inside=ph_sound | 0x230040 |
| x18_sound_restrictor_0000 | 96.44, 5.62, -27.74 | None | active=ph_idle; on_actor_inside=ph_sound | 0x230191 |
| yan_zasada_restrictor_2 | 125.11, 30.65, -16.92 | None | active=sr_idle; on_actor_inside=nil %+x16_zasada_2% | 0x2302e2 |
| yan_zasada_restrictor_0000 | 106.07, 5.57, -14.87 | None | active=sr_idle; on_actor_inside=nil %+x16_zasada_3% | 0x230402 |
| x18_sound_restrictor_0004 | 7.59, 5.59, 15.92 | None | active=ph_idle; on_actor_inside=ph_sound | 0x23071f |
| x18_sound_restrictor_0005 | 25.27, 5.59, 12.90 | None | active=ph_idle; on_actor_inside=ph_sound | 0x230870 |
| yan_zasada_restrictor_0001 | 25.27, 5.59, 13.50 | None | active=sr_idle; on_actor_inside={-x16_zasada_4} nil %+x16_zasada_4 =play_snd_from_obj(923:monsters\bloodsucker\bloodsucker_script_attack_0)% | 0x230db7 |
| yan_light_rest | 92.06, 5.57, -16.33 | None |  | 0x231d6a |
| x16_main_generator_sound | -45.66, 25.07, -10.09 | None | cfg=scripts\x16\x16_main_generator_sound.ltx | 0x23274e |
| x16_generator_sound_1 | -53.47, 11.52, -11.85 | None | cfg=scripts\x16\x16_generator_sound_1.ltx | 0x23283c |
| x16_generator_sound_2 | -47.00, 4.35, -11.53 | None | cfg=scripts\x16\x16_generator_sound_2.ltx | 0x232924 |
| x16_generator_sound_3 | -48.99, 1.94, 8.06 | None | cfg=scripts\x16\x16_generator_sound_3.ltx | 0x232a0c |
| x16_pult_sound_3 | -50.25, 12.05, -8.34 | None | cfg=scripts\x16\x16_pult_sound_3.ltx | 0x232af4 |
| yantar_psi_radiotion_sound | -41.31, 5.87, -10.80 | None | active=sr_idle; on_actor_inside=sr_sound_act | 0x232bd2 |
| x16_sound_restrictor | 113.39, 30.67, -12.97 | None | active=sr_idle; on_actor_inside=ph_sound | 0x232d3f |
| camp_fire_0001 | 151.18, 52.02, -13.76 | None |  | 0x233ccf |
| camp_fire_0000 | 143.96, 36.30, -17.44 | None |  | 0x233f68 |
| camp_fire_0002 | 48.75, 6.12, 10.38 | None |  | 0x235107 |
| camp_fire_0003 | 29.03, 6.11, 17.33 | None |  | 0x2353a0 |
| camp_fire_0004 | -117.90, 14.73, -16.86 | None |  | 0x2369cf |
| x16_pult_sound_1 | -52.27, -3.61, -19.43 | None | cfg=scripts\x16\x16_pult_sound_1.ltx | 0x236e43 |
| x16_pult_sound_2 | -47.39, 3.94, -5.03 | None | cfg=scripts\x16\x16_pult_sound_2.ltx | 0x237182 |
| x16_saharov_pda_message | 146.10, 35.77, -16.70 | None | active=sr_idle; on_actor_inside={-yan_find_laboratory_end} sr_idle@2 %+yan_find_laboratory_end =yan_saharov_message% | 0x238a8a |
| controller_scream | -93.70, 21.70, -31.24 | None |  | 0x23ac24 |
| floor_3_space_restrictor | -45.27, 11.43, -12.43 | None |  | 0x23acf5 |
| floor_1_space_restrictor | -44.92, -3.99, -10.37 | None |  | 0x23adcd |
| restr_tel_x16_1 | 112.04, 10.54, -20.25 | None | cfg=scripts\volazar\vol_restr\x16\restr_tel_x16_1.ltx | 0x23ce41 |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
| chess_rest.direction_restrictor_x16@134 space_restrictor | 136.80, 30.64, -14.17 | 1542/7339 | scripts/chess_rest.script:134 |
| chess_rest.emergence_double_x16@149 space_restrictor | -95.49, 21.57, -31.19 | 1529/594 | scripts/chess_rest.script:149 |
| chess_rest.restrictor_final_x16@32 space_restrictor | 137.01, 30.64, -14.22 | 1542/7348 | scripts/chess_rest.script:32 |
| chess_rest.restrictor_x16@39 space_restrictor | 137.01, 30.64, -14.22 | 1542/7348 | scripts/chess_rest.script:39 |
| chess_rest.x16_delete_zhivnost_alive@503 space_restrictor | 146.51, 36.64, -13.28 | 1541/7724 | scripts/chess_rest.script:503 |
| spawn_restrictor.ohota_suker_end_sr@2012 space_restrictor | -124.03, 18.86, -21.04 | 1529/84 | scripts/spawn_restrictor.script:2012 |
| spawn_restrictor.x16_zombi_sr@308 space_restrictor | 65.33, 5.57, -11.96 | 1538/5666 | scripts/spawn_restrictor.script:308 |
