# l12u_control_monolith

Статическая карта, не инструкция телепорта. Координаты — authored center; проходимость и условия проверяются обычной игрой.

## Переходы

| Переход / packet | Центр XYZ | Цель graph / заявленное имя | Story ID | Silent |
|---|---|---|---:|---|
| exit_to_sarcofag_01 0x2fe0f0 | -17.950, -34.573, -0.878 | l12u_sarcofag (L12U_Sarcofag) / 60.308, 16.659, 28.045 | None | False |
| exit_to_stancia2_01 0x2fe5c1 | 36.635, -30.736, 27.205 | l12_stancia_2 (L12_Stancia_2) / 2.708, 5.410, 64.443 | None | True |

## Задачи с привязкой / подсказкой

| Задача | ID | Основание | Источник |
|---|---|---|---|
| Странник | podval_lima | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1771 |

## NPC: реальные места из all.spawn

| NPC / profile | XYZ | story ID | Packet |
|---|---|---:|---|
| Молния / molniy / molniy | -42.11, -34.48, 18.31 | 19036 | 0x2fbc3e |
| mon_stalker_walker3_0003 / mon_stalker_walker3_0003 / sar_monolith_specnaz | -36.02, -34.48, -20.46 | None | 0x2fc100 |
| mon_stalker_walker3_0002 / mon_stalker_walker3_0002 / sar_monolith_exo | -36.37, -34.40, -28.07 | None | 0x2fc290 |
| mon_stalker_walker3_0001 / mon_stalker_walker3_0001 / sar_monolith_specnaz | -36.37, -34.40, -34.15 | None | 0x2fc419 |
| mon_stalker_walker2_0006 / mon_stalker_walker2_0006 / sar_monolith_specnaz | -15.31, -34.35, -36.89 | None | 0x2fc5a9 |
| mon_stalker_walker2_0005 / mon_stalker_walker2_0005 / sar_monolith_exo | -6.38, -34.48, -36.97 | None | 0x2fc735 |
| mon_stalker_walker2_0004 / mon_stalker_walker2_0004 / sar_monolith_specnaz | 4.77, -34.48, -37.09 | None | 0x2fc8ba |
| mon_stalker_walker2_0003 / mon_stalker_walker2_0003 / sar_monolith_exo | 13.26, -34.48, -36.90 | None | 0x2fca46 |
| mon_stalker_walker2_0002 / mon_stalker_walker2_0002 / sar_monolith_specnaz | 21.42, -34.48, -36.87 | None | 0x2fcbcb |
| mon_stalker_walker2_0001 / mon_stalker_walker2_0001 / sar_monolith_exo | 33.93, -34.40, -36.89 | None | 0x2fcd57 |
| mon_stalker_walker_0006 / mon_stalker_walker_0006 / sar_monolith_specnaz | 30.88, -34.48, -12.93 | None | 0x2fcedc |
| mon_stalker_walker_0004 / mon_stalker_walker_0004 / sar_monolith_exo | 16.78, -34.48, -13.04 | None | 0x2fd06b |
| mon_stalker_walker_0003 / mon_stalker_walker_0003 / sar_monolith_exo | 14.28, -34.49, -19.01 | None | 0x2fd1f3 |
| mon_stalker_walker_0001 / mon_stalker_walker_0001 / sar_monolith_exo | -29.30, -34.49, -18.14 | None | 0x2fd37b |
| mon_stalker_walker_0002 / mon_stalker_walker_0002 / sar2_monolith_specnaz | -23.42, -34.49, -18.60 | None | 0x2fd504 |
| mon_stalker_walker_0005 / mon_stalker_walker_0005 / sar2_monolith_specnaz2 | 17.18, -34.49, -18.49 | None | 0x2fd695 |
| mon_stalker_monolith_post1 / mon_stalker_monolith_post1 / sar_monolith_commander | -36.52, -34.48, -13.64 | None | 0x2fd826 |
| mon_stalker_monolith_post2 / mon_stalker_monolith_post2 / sar_monolith_commander | -36.29, -34.48, -12.45 | None | 0x2fd9ed |
| mon_stalker_camper_0001 / mon_stalker_camper_0001 / sar_monolith_specnaz | 42.70, -34.48, -24.37 | None | 0x2fdbb4 |
| mon_stalker_camper_0002 / mon_stalker_camper_0002 / sar_monolith_specnaz | -15.09, -34.48, -42.52 | None | 0x2fdd73 |
| mon_stalker_camper_0003 / mon_stalker_camper_0003 / sar_monolith_specnaz | -42.10, -34.48, 17.89 | None | 0x2fdf31 |
| mon_stalker_walker3_0004 / mon_stalker_walker3_0004 / sar_monolith_exo | -40.18, -34.47, -17.87 | None | 0x2fe700 |
| mon_stalker_monolith_post3 / mon_stalker_monolith_post3 / sar_monolith_commander | -42.22, -34.48, -36.82 | None | 0x2fee45 |
| mon_stalker_walker4_0002 / mon_stalker_walker4_0002 / sar_monolith_exo | -16.37, -34.47, 27.87 | None | 0x2ff0e3 |
| mon_stalker_walker4_0003 / mon_stalker_walker4_0003 / sar_monolith_specnaz | -12.65, -33.00, 20.27 | None | 0x2ff2a4 |
| mon_stalker_walker4_0004 / mon_stalker_walker4_0004 / sar_monolith_specnaz | -12.06, -34.47, 27.19 | None | 0x2ff46c |
| mon_stalker_walker4_0005 / mon_stalker_walker4_0005 / sar_monolith_specnaz | -18.42, -34.47, 22.59 | None | 0x2ff634 |
| mon_stalker_walker4_0001 / mon_stalker_walker4_0001 / sar_monolith_exo | -19.56, -34.40, 26.02 | None | 0x2ff7fc |
| mon_stalker / mon_stalker / osoznanie | 17.65, -41.47, 25.95 | 1307 | 0x2ffc3e |
| mon_stalker_monolith / mon_stalker_monolith / sar_monolith_guard | 0.29, -34.48, 25.57 | None | 0x304352 |
| mon_stalker_monolith_0000 / mon_stalker_monolith_0000 / sar_monolith_guard | -0.81, -34.48, 25.57 | None | 0x3044d0 |
| mon_stalker_monolith_0001 / mon_stalker_monolith_0001 / sar_monolith_guard | 1.39, -34.48, 25.57 | None | 0x304653 |

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|
| molniy_tretiy_dialog_restrictor | 1.91, -34.48, -12.21 | None | active=sr_idle; on_info={+molniy_after_chernomor_start} sr_idle@time | 0x2fb7a3 |
| oblast_transmutazii_restrictor | -42.20, -34.48, 21.29 | None | active=sr_idle; on_actor_inside=sr_idle@last %+kaktus_izo_resept% | 0x2fb8fb |
| perehov_na_yantar_restrictor | -0.06, -34.36, 17.45 | None | cfg=scripts\mon\mon_perehov_na_yantar_restrictor.ltx | 0x2fba50 |
| udalyem_molniu_restrictor | -42.34, -34.48, 21.26 | None | cfg=scripts\mon\mon_udalyem_molniu_restrictor.ltx | 0x2fbb4a |
| control_monolith_molniy_restrictor | -36.60, -34.49, 13.17 | None | active=sr_idle; on_actor_inside={+podval_sarkofag_nayti} nil %+podval_sarkofag_done =arhara_dialog.spawn_portal_control% | 0x2fbde3 |
| mon_enter_command_center | -17.31, -33.58, -6.57 | None | active=sr_idle; on_actor_inside=nil %+sar_enter_command_center% | 0x2fe22f |
| mon_enter_monolith_control | -15.33, -34.49, 22.99 | None | active=sr_idle; on_actor_inside=nil %+sar_monolith_generator_find% | 0x2fe35c |
| mon_entrance_right_restr | -24.24, -34.11, -18.59 | None |  | 0x2febc3 |
| mon_entrance_left_restr | 22.81, -34.49, -18.75 | None |  | 0x2fec9b |
| mon_long_hall_restr | -0.65, -34.30, -40.17 | None |  | 0x2fed72 |
| mon_entrance_post_restr | -40.05, -34.47, -28.04 | None |  | 0x2ff00c |
| mon_contorol_room_restr | -16.40, -34.47, 27.06 | None |  | 0x2ff9bd |
| mon_monolith_proektor_restr | 17.42, -44.37, 25.93 | None |  | 0x2ffa94 |
| mon_guard_restr | -6.36, -32.20, 20.07 | None |  | 0x2ffb6f |
| mon_space_restrictor | 17.78, -43.42, 31.28 | None | cfg=scripts\mon\mon_osoznanie_restr.ltx | 0x2ffdc3 |
| mon_space_restrictor_0000 | 7.12, -34.47, 27.77 | None | cfg=scripts\mon\mon_monolith_gen_main.ltx | 0x302f86 |
| mon_guard_offline_restr | -0.75, -34.23, 17.94 | None |  | 0x30427b |
| mon_particle_poltergeist | 5.78, -34.48, 13.97 | None | cfg=scripts\mon\mon_particle_poltergeist.ltx | 0x304f12 |
| sar_monolith_combat | -20.34, -34.48, 13.45 | None |  | 0x305000 |
| mon_close_door_restr | -5.54, -34.48, 24.91 | None |  | 0x3050d3 |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
| spawn_restrictor.kuznec_dogovor_sr1@1876 space_restrictor | -14.63, -34.48, 27.56 | 2482/1294 | scripts/spawn_restrictor.script:1876 |
