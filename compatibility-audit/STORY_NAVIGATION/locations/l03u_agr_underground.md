# l03u_agr_underground

Статическая карта, не инструкция телепорта. Координаты — authored center; проходимость и условия проверяются обычной игрой.

## Переходы

| Переход / packet | Центр XYZ | Цель graph / заявленное имя | Story ID | Silent |
|---|---|---|---:|---|
| exit_to_agroprom_02 0x1415eb | -130.094, -0.032, -139.035 | l03_agroprom (L03_Agroprom) / -129.327, -0.199, -137.085 | None | False |
| exit_to_agroprom_06 0x14172a | -38.979, 1.726, 39.849 | l03_agroprom (L03_Agroprom) / -75.113, 1.793, 11.223 | 30184 | False |

## Задачи с привязкой / подсказкой

| Задача | ID | Основание | Источник |
|---|---|---|---|
| Встретиться с Доктором | doctor_meet | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1604 |
| Найти тайник группировки Стрелка | agroprom_find_gunslinger_cache | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1852 |

## NPC: реальные места из all.spawn

| NPC / profile | XYZ | story ID | Packet |
|---|---|---:|---|
| kat_bandit / kat_bandit / agr_bandit_general | -52.67, -6.52, 11.20 | None | 0x140041 |
| kat_bandit_0000 / kat_bandit_0000 / agr_bandit_general | -51.15, -6.51, 10.50 | None | 0x14018a |
| kat_bandit_0001 / kat_bandit_0001 / agr_bandit_general | -50.31, -6.52, 10.68 | None | 0x1402d8 |
| kat_bandit_0002 / kat_bandit_0002 / agr_bandit_general | -52.74, -6.51, 10.34 | None | 0x140426 |
| kat_bandit_0003 / kat_bandit_0003 / agr_bandit_general | -51.44, -6.49, 11.09 | None | 0x140574 |
| kat_bandit_0004 / kat_bandit_0004 / agr_bandit_general | -50.93, -6.53, 12.05 | None | 0x1406c2 |
| kat_bandit_0005 / kat_bandit_0005 / agr_bandit_general | -52.20, -6.52, 12.19 | None | 0x140810 |
| kat_soldier_0006 / kat_soldier_0006 / agr_soldier_regular | -70.34, -4.01, -134.11 | None | 0x14095e |
| kat_soldier_0007 / kat_soldier_0007 / agr_soldier_regular | -70.07, -4.01, -133.15 | None | 0x140aaf |
| kat_soldier_0008 / kat_soldier_0008 / agr_soldier_regular | -69.10, -4.01, -133.99 | None | 0x140c00 |
| kat_soldier_0009 / kat_soldier_0009 / agr_soldier_regular | -70.82, -3.97, -132.80 | None | 0x140d51 |
| kat_soldier_0010 / kat_soldier_0010 / agr_soldier_regular | -69.45, -4.01, -131.88 | None | 0x140ea2 |
| kat_soldier_0011 / kat_soldier_0011 / agr_soldier_regular | -70.44, -3.95, -132.26 | None | 0x140ff3 |
| kat_soldier_0012 / kat_soldier_0012 / agr_soldier_regular | -68.59, -4.01, -133.38 | None | 0x141144 |
| kat_soldier_0013 / kat_soldier_0013 / agr_soldier_regular | -68.35, -4.01, -132.39 | None | 0x141295 |
| kat_bandit_0006 / kat_bandit_0006 / bar_Stalker_general | -37.85, -3.89, 36.29 | None | 0x1414b0 |
| Доктор / kat_stalker / cit_doctor | -69.76, -6.87, -70.50 | 350 | 0x143b08 |
| kat_soldier_0000 / kat_soldier_0000 / agr_soldier_regular | -97.39, -16.46, -79.01 | None | 0x145c5c |
| kat_soldier_0001 / kat_soldier_0001 / agr_soldier_regular | -86.60, -16.46, -43.12 | None | 0x145e16 |
| kat_soldier_0002 / kat_soldier_0002 / agr_soldier_regular | -87.86, -16.46, -75.14 | None | 0x145fd0 |
| Фраер / sim_stalker_fraer / sim_bandit_master_fraer | -62.43, -6.49, 11.48 | 22071 | 0x157cb8 |

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|
| kat_soldier_trigger1 | -70.18, -4.01, -126.94 | None |  | 0x13d7e3 |
| kat_soldier_trigger2 | -105.68, -3.97, -143.53 | 307 |  | 0x13d8a8 |
| kat_soldier_trigger3 | -119.77, -3.96, -141.12 | None |  | 0x13d96d |
| kat_gunslinger_cache_room | -76.02, -5.18, -71.06 | None | active=sr_idle; on_actor_inside=%+agr_find_gunslinger_cache_found +agr_krot_secret_info% nil | 0x13da52 |
| kat_bandit_trigger3 | -72.58, -6.50, 13.57 | None |  | 0x13db9d |
| kat_bandit_trigger4 | -45.26, -11.46, -37.58 | None |  | 0x13dc72 |
| kat_space_restrictor_monsters | -79.46, -16.47, 15.07 | None |  | 0x13dd36 |
| level_prefix_space_restrictor | -82.89, -4.32, -70.96 | 395 | cfg=scripts\agru\agru_doctor_meet_restr.ltx | 0x13f408 |
| level_prefix_space_restrictor_0000 | -75.43, -6.87, -74.65 | None | cfg=scripts\agru\agru_knockdown.ltx | 0x13f4fa |
| agr_und_space_restrictor_soldiers | -79.46, -16.47, 15.07 | None |  | 0x13f5e9 |
| agr_u_zombie_rest | -105.41, -16.66, -63.77 | None | active=sr_idle; on_actor_inside=nil %+agr_u_zombie_start% | 0x13f807 |
| agr_u_controller_rest | -112.35, -2.75, -141.90 | None | active=sr_idle; on_actor_inside={+agr_u_controller_start} sr_idle@2 , sr_idle@2 %+agr_u_controller_start =play_snd_from_obj(397:monsters\controller\controller_script_attack_0)% | 0x13f927 |
| agr_u_bloodsucker_rest | -114.40, -16.66, -25.78 | None |  | 0x13fb8d |
| agr_blood_growl | -104.30, -15.17, -14.25 | None | active=sr_idle; on_actor_inside={+agr_u_bloodsucker_start} nil, nil %+agr_u_bloodsucker_start =play_snd_from_obj(396:monsters\bloodsucker\bloodsucker_script_attack_0)% | 0x13feb5 |
| kat_gunslinger_cache_restr | -77.41, -9.63, -71.09 | None |  | 0x145b82 |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
| chess_rest.direction_underground_1@155 space_restrictor | -96.05, -16.46, -5.24 | 761/1972 | scripts/chess_rest.script:155 |
| chess_rest.direction_underground_1@158 space_restrictor | -50.01, -16.46, -38.05 | 742/4241 | scripts/chess_rest.script:158 |
| chess_rest.direction_underground_2@163 space_restrictor | -40.62, -3.89, 24.56 | 725/4628 | scripts/chess_rest.script:163 |
| spawn_restrictor.create_sr1@2136 space_restrictor | -79.75, -5.07, -70.74 | 717/2803 | scripts/spawn_restrictor.script:2136 |
| spawn_restrictor.create_sr2@2148 space_restrictor | -44.47, -11.46, -37.09 | 738/4455 | scripts/spawn_restrictor.script:2148 |
| spawn_restrictor.foto_ohota_sr1@1629 space_restrictor | -65.45, -4.44, -143.69 | 704/3724 | scripts/spawn_restrictor.script:1629 |
| spawn_restrictor.mortal_kombat_sr1@1885 space_restrictor | -40.70, -3.89, 24.45 | 725/4638 | scripts/spawn_restrictor.script:1885 |
| spawn_restrictor.podzemka_journal_sr1@1675 space_restrictor | -106.22, -16.38, -84.90 | 781/860 | scripts/spawn_restrictor.script:1675 |
| xr_effects.create_sr3@2100 space_restrictor | -95.30, -16.46, -4.99 | 761/1998 | scripts/xr_effects.script:2100 |
| xr_effects.create_sr4@2110 space_restrictor | -103.36, -16.21, -44.56 | 755/1241 | scripts/xr_effects.script:2110 |
| xr_effects.create_sr5@2120 space_restrictor | -72.41, 2.49, -116.41 | 797/3256 | scripts/xr_effects.script:2120 |
| xr_effects.create_sr6@2130 space_restrictor | -113.44, -14.17, -29.28 | 780/369 | scripts/xr_effects.script:2130 |
| xr_effects.spawn_teleport27@2045 space_restrictor | -42.99, -6.23, -37.66 | 735/4573 | scripts/xr_effects.script:2045 |
