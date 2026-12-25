# limansk

Статическая карта, не инструкция телепорта. Координаты — authored center; проходимость и условия проверяются обычной игрой.

## Переходы

| Переход / packet | Центр XYZ | Цель graph / заявленное имя | Story ID | Silent |
|---|---|---|---:|---|
| lima_to_dead_city 0x57a92d | 40.041, -0.533, -266.707 | dead_city (dead_city) / -237.160, -2.090, 298.200 | 97114 | False |
| limansk_to_generators 0x57e698 | 28.391, -1.716, 130.002 | generators (generators) / -211.885, 52.275, -520.895 | 97107 | False |
| exit_from_limansk 0x5902e9 | 12.814, 0.160, -387.279 | red_forest (red_forest) / -175.063, 0.137, -281.817 | 11517 | False |
| exit_to_hospital 0x590408 | 60.935, 3.300, 362.756 | hospital (hospital) / -75.280, 31.860, 854.550 | 11518 | False |

## Задачи с привязкой / подсказкой

| Задача | ID | Основание | Источник |
|---|---|---|---|
| Видеомагнитофон | dimak_video | explicit authored target or giver | configs/gameplay/tasks_akill.xml:4142 |
| Глушитель радиосигнала | borman_glushitel | explicit authored target or giver | configs/gameplay/tasks_new.xml:936 |
| Ликвидация снайпера | borman_sniper | explicit authored target or giver | configs/gameplay/tasks_new.xml:916 |
| Прорыв | borman_turret | explicit authored target or giver | configs/gameplay/tasks_akill.xml:4169 |

## NPC: реальные места из all.spawn

| NPC / profile | XYZ | story ID | Packet |
|---|---|---:|---|
| borm_lima_freedom1 / borm_lima_freedom1 / sim_borm_lima_veteran | -29.98, -0.96, -257.72 | None | 0x57ac2a |
| borm_lima_freedom2 / borm_lima_freedom2 / sim_borm_lima_veteran | -29.98, -0.96, -257.72 | None | 0x57ada0 |
| borm_lima_freedom3 / borm_lima_freedom3 / sim_borm_lima_veteran | -29.98, -0.96, -257.72 | None | 0x57af16 |
| borm_lima_freedom4 / borm_lima_freedom4 / sim_borm_lima_veteran | -29.98, -0.96, -257.72 | None | 0x57b090 |
| borm_lima_freedom5 / borm_lima_freedom5 / sim_borm_lima_master | -29.98, -0.96, -257.72 | None | 0x57b20a |
| borm_lima_freedom6 / borm_lima_freedom6 / sim_borm_lima_master | -29.98, -0.96, -257.72 | None | 0x57b384 |
| borm_lima_freedom7 / borm_lima_freedom7 / sim_borm_lima_master | -29.98, -0.96, -257.72 | None | 0x57b4fe |
| Юрий Семецкий / stalk_semetskiy / stalk_semetskiy | 64.40, 7.34, 270.60 | None | 0x57e508 |
| Странник / lim_strannik_dead / lim_strannik_dead | 67.08, 14.32, 179.15 | None | 0x57e7b0 |
| lim_zombied_ekza_skelet / lim_zombied_ekza_skelet / lim_zombied_ekza_skelet | -51.02, -4.98, -138.62 | None | 0x57e937 |
| Борман / borman / borman | -29.98, -0.96, -257.72 | 14005 | 0x58075e |

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|
| vylozhit_oruzhie_restrictor | -52.71, -10.75, -179.93 | None | active=sr_idle; on_actor_inside={+kod_vveden_verno} sr_idle@time | 0x57aa05 |
| oblast_klucha_restrictor | -52.17, -11.91, -166.78 | 19037 | active=sr_idle; on_actor_inside={+kod_vveden_verno} sr_idle@time | 0x57c001 |
| del_blok_and_restr_restrictor | -47.37, -5.00, -139.00 | None | active=sr_idle; on_info={+dell_blok_tele} sr_idle@time | 0x57c146 |
| video_finish_dopa_restrictor | -51.97, -10.60, -182.67 | 17053 | cfg=scripts\limansk\lim_video_finish_dopa_restrictor.ltx | 0x57c2f4 |
| teleport_podval_ok_restrictor | -46.95, -4.99, -145.46 | 19038 | cfg=scripts\limansk\lim_teleport_podval_ok_restrictor.ltx | 0x57c3f2 |
| tele_na_vuxpod_restrictor | -52.32, -10.75, -179.08 | None | active=sr_idle; on_info={+tele_na_vuxpod_done} sr_idle@last | 0x57c4f2 |
| sp_zaschita_podval_restrictor | -51.29, -4.39, -153.21 | None | active=sr_idle; on_actor_inside={+portal_na_mg} sr_idle@last | 0x57c64c |
| sms_after_semetskiy_restrictor | 53.24, 10.50, 340.02 | None | active=sr_idle; on_info={+semetskiy_vstrecha_start} sr_idle@time | 0x57c8b9 |
| limansk_spawn_tele_krusha_restrictor | 94.80, 11.16, 246.55 | None | active=sr_idle; on_actor_inside={+podval_lima_nayti} nil %+sp_trup_strannik =arhara_dialog.spawn_blokn_strann =arhara_dialog.spawn_teleport_limansk_krusha% | 0x57e113 |
| strannik_lima_restrictor | 70.68, 14.25, 181.20 | None | cfg=scripts\limansk\lim_strannik_restrictor.ltx | 0x57e288 |
| semetskiy_lima_restrictor | 77.65, 3.30, 277.03 | None | active=sr_idle; on_actor_inside={+podval_lima_done} sr_idle@time %+semetskiy_lima_spawn% | 0x57e379 |
| limansk_kluk_vopros1_sms | 60.89, 3.30, 355.13 | None | active=sr_idle; on_actor_inside={+kolmogor_sestra_start} nil %=arhara_dialog.strelok_kluk_vopros1% | 0x57eb39 |
| lim_teleport_restr | 40.24, 12.97, 210.39 | None | cfg=scripts\limansk\lim_teleport_restr.ltx | 0x57ec69 |
| lim_zombi_restr | 5.89, 3.00, 142.17 | None | cfg=scripts\limansk\lim_zombi_restr.ltx | 0x57ed6f |
| restr_tel_lim_1 | 7.79, 2.90, -290.85 | None | cfg=scripts\volazar\vol_restr\lim\restr_tel_lim_1.ltx | 0x590533 |
| limansk_umost_koster_restr | 23.98, -2.99, 39.42 | None |  | 0x590905 |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
| chess_rest.idiot_flashcard_sr@514 space_restrictor | 49.70, 3.52, 305.80 | 3023/51650 | scripts/chess_rest.script:514 |
| spawn_restrictor.borman_glushitel_sr@2711 space_restrictor | -0.55, 28.29, 183.81 | 3003/24359 | scripts/spawn_restrictor.script:2711 |
