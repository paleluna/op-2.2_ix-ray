# l10u_bunker

Статическая карта, не инструкция телепорта. Координаты — authored center; проходимость и условия проверяются обычной игрой.

## Переходы

| Переход / packet | Центр XYZ | Цель graph / заявленное имя | Story ID | Silent |
|---|---|---|---:|---|
| exit_to_radar_01 0x277e2c | -0.243, -7.450, -88.201 | l10_radar (l10_radar) / 147.633, -9.269, -26.690 | None | False |

## Задачи с привязкой / подсказкой

| Задача | ID | Основание | Источник |
|---|---|---|---|
| Документы из Х-10 | gavr_doc | explicit authored target or giver | configs/gameplay/tasks_new.xml:149 |
| Отключить Выжигатель Мозгов | bar_radar_deactivate | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:2211 |
| Тайник радиста | taynik_radista | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1856 |

## NPC: реальные места из all.spawn

| NPC / profile | XYZ | story ID | Packet |
|---|---|---:|---|
| Корн / stalk_radist / stalk_radist | 5.34, -19.41, 40.58 | 19022 | 0x26e434 |
| bunker_last1 / bunker_last1 / bunker_last1 | 6.75, -19.51, 41.21 | None | 0x26e7c8 |
| bunker_last2 / bunker_last2 / bunker_last1 | 4.13, -19.37, 39.98 | None | 0x26e972 |
| bunker_last3 / bunker_last3 / bunker_last1 | 6.78, -19.49, 42.68 | None | 0x26eb1c |
| bunker_last4 / bunker_last4 / bunker_last1 | 6.64, -19.46, 44.12 | None | 0x26ecc6 |
| bunker_last5 / bunker_last5 / bunker_last5 | 6.76, -19.47, 46.94 | None | 0x26ee70 |
| bunker_last6 / bunker_last6 / bunker_last5 | 6.82, -21.42, 50.56 | None | 0x26f01a |
| Клык / bunker_kluk / bunker_kluk | 4.47, -19.47, 38.82 | None | 0x26f1c4 |
| ecolog_dead_bunker1 / ecolog_dead_bunker1 / ecolog_dead_bunker | 14.28, -8.99, 15.83 | None | 0x26f6fa |
| ecolog_dead_bunker2 / ecolog_dead_bunker2 / ecolog_dead_bunker | 19.23, -9.00, 13.13 | None | 0x26f883 |
| dead_military_bunker1 / dead_military_bunker1 / dead_military_bunker | -0.38, -9.98, 26.82 | None | 0x26fa0c |
| dead_military_bunker2 / dead_military_bunker2 / dead_military_bunker | 5.49, -9.97, 16.58 | None | 0x26fb7d |
| Ерофеев / ecolog_wound_bunker / ecolog_wound_bunker | 16.89, -8.99, 25.61 | 9610 | 0x26fcee |
| radar_monolit_dead / radar_monolit_dead / radar_monolit_dead | -53.73, -23.59, -13.23 | 9615 | 0x271592 |
| bun_stalker_monolith / bun_stalker_monolith / rad_monolit_bunker | 12.09, -21.86, 51.42 | None | 0x2788ad |
| bun_stalker_monolith_0000 / bun_stalker_monolith_0000 / rad_monolit_bunker | 1.29, -21.67, 49.64 | None | 0x278a56 |
| bun_stalker_monolith_0001 / bun_stalker_monolith_0001 / rad_monolit_bunker | -25.37, -17.45, 53.54 | None | 0x279dfb |
| bun_stalker_monolith_0005 / bun_stalker_monolith_0005 / rad_monolit_bunker | -35.54, -21.84, 50.20 | None | 0x279fa9 |
| bun_stalker_monolith_0006 / bun_stalker_monolith_0006 / rad_monolit_bunker | -38.81, -19.25, 52.07 | None | 0x27a156 |
| bun_stalker_monolith_0007 / bun_stalker_monolith_0007 / rad_monolit_bunker | -65.81, -21.84, 36.18 | None | 0x27a304 |
| bun_stalker_monolith_0008 / bun_stalker_monolith_0008 / rad_monolit_bunker | -55.88, -21.89, 27.20 | None | 0x27a4b2 |
| bun_stalker_monolith_0009 / bun_stalker_monolith_0009 / rad_monolit_bunker | -53.97, -23.59, -7.78 | None | 0x27a660 |
| bun_stalker_monolith_0010 / bun_stalker_monolith_0010 / rad_monolit_bunker | -38.39, -23.52, -20.57 | None | 0x27a80e |
| bun_stalker_monolith_0011 / bun_stalker_monolith_0011 / rad_monolit_bunker | 11.28, -23.53, -2.04 | None | 0x27a9bc |
| bun_stalker_monolith_0012 / bun_stalker_monolith_0012 / rad_monolit_bunker | -24.26, -23.52, -7.68 | None | 0x27ab6b |
| bun_stalker_monolith_0013 / bun_stalker_monolith_0013 / rad_monolit_bunker | 11.52, -9.07, -8.25 | None | 0x27ad1a |
| bun_stalker_monolith_0014 / bun_stalker_monolith_0014 / rad_monolit_bunker | -7.84, -8.99, -12.53 | None | 0x27aec9 |
| bun_stalker_monolith_0015 / bun_stalker_monolith_0015 / rad_monolit_bunker | -2.50, -9.29, -46.26 | None | 0x27b078 |
| bun_stalker_monolith_0016 / bun_stalker_monolith_0016 / rad_monolit_bunker | -13.55, -8.88, 6.51 | None | 0x27b227 |
| bun_stalker_monolith_0017 / bun_stalker_monolith_0017 / rad_monolit_bunker | -8.40, -8.21, 24.07 | None | 0x27b3d6 |
| bun_stalker_monolith_0018 / bun_stalker_monolith_0018 / rad_monolit_bunker | 1.49, -9.97, 27.90 | None | 0x27b585 |
| bun_stalker_monolith_0019 / bun_stalker_monolith_0019 / rad_monolit_bunker | 8.59, -8.21, 27.10 | None | 0x27b734 |
| bun_stalker_monolith_0020 / bun_stalker_monolith_0020 / rad_monolit_bunker | -17.75, -8.77, 19.71 | None | 0x27b8e3 |
| bun_stalker_monolith_0021 / bun_stalker_monolith_0021 / rad_monolit_bunker | -43.18, -9.26, 11.51 | None | 0x27ba92 |
| bun_stalker_monolith_0022 / bun_stalker_monolith_0022 / rad_monolit_bunker | -23.32, -9.55, -3.07 | None | 0x27bc41 |
| bun_stalker_monolith_0023 / bun_stalker_monolith_0023 / rad_monolit_bunker | 2.01, -7.39, -76.30 | None | 0x27bdf0 |
| bun_stalker_monolith_0002 / bun_stalker_monolith_0002 / rad_monolit_master | -50.24, -23.58, -4.50 | None | 0x27c187 |
| bun_stalker_monolith_0003 / bun_stalker_monolith_0003 / rad_monolit_master | -49.42, -23.59, -5.39 | None | 0x27c332 |
| bun_stalker_monolith_0004 / bun_stalker_monolith_0004 / rad_monolit_master | 6.72, -23.70, -6.79 | None | 0x27c4dd |
| bun_stalker_monolith_0024 / bun_stalker_monolith_0024 / rad_monolit_master | 7.82, -23.70, -6.27 | None | 0x27c688 |
| bun_stalker_monolith_0025 / bun_stalker_monolith_0025 / rad_monolit_master | -4.40, -9.97, 34.44 | None | 0x27c833 |
| bun_stalker_monolith_0026 / bun_stalker_monolith_0026 / rad_monolit_master | -3.15, -9.97, 35.40 | None | 0x27c9de |
| bun_stalker_monolith_0027 / bun_stalker_monolith_0027 / rad_monolit_master | -3.73, -7.45, -69.93 | None | 0x27cb89 |
| bun_stalker_monolith_0028 / bun_stalker_monolith_0028 / rad_monolit_master | -2.70, -7.45, -69.19 | None | 0x27cd34 |

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|
| bun_sp_kluk_restrictor | 4.54, -23.52, 22.56 | None | active=sr_idle; on_info={+mesto_v_bunkere_proval} sr_idle@time | 0x26e1f6 |
| bunker_art_v_spiral_restrictor | -6.26, -23.52, 33.90 | None | cfg=scripts\x10\x10_bunker_art_v_spiral_restrictor.ltx | 0x26e336 |
| pozisiy_bunker_gg_restrictor | 22.30, -23.28, 19.60 | None | cfg=scripts\x10\x10_pozisiy_bunker_gg_restrictor.ltx | 0x26e5d6 |
| radist_open_door_restrictor | 9.66, -23.52, 15.96 | None | cfg=scripts\x10\x10_radist_open_door_restrictor.ltx | 0x26e6d0 |
| my_sr_x10 | -18.71, -23.52, -21.88 | None | active=sr_idle; on_actor_inside={+kostya_x10_taynik_have} nil %=play_snd_from_obj(9809:monsters\bloodsucker\bloodsucker_script_attack_0) =spawn_zombi.spawn_krovosos4 =spawn_zombi.spawn_krovosos5 =spawn_zombi.spawn_krovosos6 =spawn_zombi.spawn_krovosos7% | 0x26f453 |
| bun_space_restrictor_sound1 | 26.25, -18.02, 26.46 | None | active=ph_sound@on; on_info={+bar_deactivate_radar_done} ph_sound@off | 0x277145 |
| bun_space_restrictor_sound1_0000 | -1.65, -8.92, 69.26 | None | active=ph_sound@on; on_info={+bar_deactivate_radar_done} ph_sound@off | 0x2772ce |
| bun_space_restrictor_sound1_0001 | -77.45, -18.02, 46.66 | None | active=ph_sound@on; on_info={+bar_deactivate_radar_done} ph_sound@off | 0x27745c |
| bun_space_restrictor_sound1_0002 | -61.95, -18.02, -24.34 | None | active=ph_sound@on; on_info={+bar_deactivate_radar_done} ph_sound@off | 0x2775ea |
| bun_space_restrictor_sound1_0003 | -47.75, -3.44, -7.24 | None | active=ph_sound@on; on_info={+bar_deactivate_radar_done} ph_sound@off | 0x277778 |
| bun_space_restrictor_sound1_0004 | 25.45, -1.64, -1.64 | None | active=ph_sound@on; on_info={+bar_deactivate_radar_done} ph_sound@off | 0x277906 |
| bun_deactivate_radar | 4.92, -19.42, 25.02 | None | cfg=scripts\x10\x10_deactivate_radar.ltx | 0x277d26 |
| bun_space_restrictor_0001 | 7.66, -23.52, 6.29 | None |  | 0x27862a |
| bun_space_restrictor_0002 | 4.19, -18.32, 25.38 | 1006 |  | 0x278703 |
| bun_krovosos_border1 | 0.05, -9.97, 26.01 | None |  | 0x27d2a4 |
| bun_krovosos_border2 | -37.30, -23.59, -13.44 | None |  | 0x27d378 |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
| chess_rest.direction_restrictor_x10@139 space_restrictor | -6.87, -7.38, -56.42 | 2663/4518 | scripts/chess_rest.script:139 |
| chess_rest.restrictor_x10@45 space_restrictor | -6.87, -7.38, -56.42 | 2663/4518 | scripts/chess_rest.script:45 |
| spawn_restrictor.create_sr14@2205 space_restrictor | -40.40, -21.84, 56.54 | 2737/1324 | scripts/spawn_restrictor.script:2205 |
| spawn_restrictor.taynik_phantom_sr@2041 space_restrictor | -60.43, -21.21, 18.47 | 2723/269 | scripts/spawn_restrictor.script:2041 |
| xr_effects.create_sr15@2296 space_restrictor | -19.99, -9.55, -35.60 | 2665/3400 | scripts/xr_effects.script:2296 |
| xr_effects.create_sr16@2360 space_restrictor | -1.30, -7.45, -73.98 | 2661/5456 | scripts/xr_effects.script:2360 |
| xr_effects.create_sr17@2389 space_restrictor | -32.94, -9.45, 1.06 | 2669/2026 | scripts/xr_effects.script:2389 |
| xr_effects.create_sr18@2508 space_restrictor | -30.39, -21.02, 55.94 | 2738/1962 | scripts/xr_effects.script:2508 |
