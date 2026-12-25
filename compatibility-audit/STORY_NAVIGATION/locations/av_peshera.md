# av_peshera

Статическая карта, не инструкция телепорта. Координаты — authored center; проходимость и условия проверяются обычной игрой.

## Переходы

| Переход / packet | Центр XYZ | Цель graph / заявленное имя | Story ID | Silent |
|---|---|---|---:|---|
| av_peshera_na_aver 0x143b2 | -335.890, 99.605, 343.714 | aver (aver) / -324.740, 2.254, -379.900 | 11511 | False |
| av_peshera_to_yantar 0x15703 | -398.186, 87.562, 180.498 | l08_yantar (l08_yantar) / -252.939, -18.863, -42.917 | 11512 | False |
| labirint_arhara_to_peshera 0x216e2 | -113.079, 16.131, 359.424 | peshera (peshera) / -190.720, -9.800, 14.480 | 97081 | False |

## Задачи с привязкой / подсказкой

| Задача | ID | Основание | Источник |
|---|---|---|---|
| Брат Тени Монолита | stealth_find_tm_brother | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2978 |

## NPC: реальные места из all.spawn

| NPC / profile | XYZ | story ID | Packet |
|---|---|---:|---|
| Тень Монолита / labirint_shade_monolit / labirint_shade_monolit | -273.09, 42.47, 196.00 | 9972 | 0x1d42d |
| labirint_monolit1 / labirint_monolit1 / sim_av_mono_regular | -294.35, 94.50, 196.23 | None | 0x1d86c |
| labirint_monolit2 / labirint_monolit2 / labirint_monolit1 | -279.21, 94.48, 205.04 | None | 0x1d9e9 |
| labirint_monolit3 / labirint_monolit3 / sim_av_mono_regular | -196.34, 96.13, 208.46 | None | 0x1db74 |
| labirint_monolit4 / labirint_monolit4 / sim_av_mono_veteran | -181.18, 96.84, 248.81 | None | 0x1dcfe |
| labirint_monolit5 / labirint_monolit5 / labirint_monolit4 | -286.42, 60.47, 202.41 | None | 0x1de7b |
| labirint_monolit6 / labirint_monolit6 / sim_av_mono_veteran | -296.38, 60.45, 209.77 | None | 0x1e00f |
| labirint_monolit7 / labirint_monolit7 / sim_av_mono_veteran | -319.86, 42.47, 185.53 | None | 0x1e18c |
| labirint_monolit8 / labirint_monolit8 / sim_av_mono_master | -303.20, 42.47, 187.56 | None | 0x1e309 |
| labirint_monolit9 / labirint_monolit9 / labirint_monolit8 | -253.37, 42.47, 215.02 | None | 0x1e482 |
| labirint_monolit10 / labirint_monolit10 / sim_av_mono_master | -263.05, 42.47, 155.35 | None | 0x1e5fa |
| labirint_monolit11 / labirint_monolit11 / labirint_monolit10 | -281.75, 42.47, 191.00 | None | 0x1e774 |
| labirint_monolit12 / labirint_monolit12 / sim_av_mono_master | -310.03, 42.47, 224.42 | None | 0x1e8ee |
| labirint_monolit13 / labirint_monolit13 / sim_av_mono_master | -285.36, 85.67, 300.18 | None | 0x1ea68 |
| labirint_monolit14 / labirint_monolit14 / labirint_monolit13 | -307.99, 94.57, 200.18 | None | 0x1ebe2 |
| labirint_monolit15 / labirint_monolit15 / sim_av_mono_master | -294.16, 94.56, 200.81 | None | 0x1ed5c |
| labirint_monolit16 / labirint_monolit16 / labirint_monolit15 | -282.49, 60.70, 202.32 | None | 0x1eed6 |
| labirint_monolit17 / labirint_monolit17 / sim_av_mono_master | -287.47, 60.40, 195.18 | None | 0x1f050 |
| labirint_monolit18 / labirint_monolit18 / labirint_monolit17 | -284.84, 42.47, 210.03 | None | 0x1f1ca |
| labirint_monolit19 / labirint_monolit19 / labirint_monolit17 | -276.33, 42.47, 209.75 | None | 0x1f344 |
| labirint_monolit20 / labirint_monolit20 / labirint_monolit17 | -276.64, 42.47, 198.87 | None | 0x1f4be |
| av_peshera_mono1_bunker_u_vxoda / av_peshera_mono1_bunker_u_vxoda / av_peshera_mono1_bunker_u_vxoda | -321.51, 42.47, 193.02 | None | 0x1f638 |
| av_peshera_mono2_bunker_niz / av_peshera_mono2_bunker_niz / av_peshera_mono1_bunker_u_vxoda | -320.67, 42.45, 205.34 | None | 0x1f879 |
| av_peshera_mono3_bunker_lestn / av_peshera_mono3_bunker_lestn / av_peshera_mono3_bunker_lestn | -317.49, 46.64, 203.23 | None | 0x1faae |
| av_peshera_mono4_bunker_verx1 / av_peshera_mono4_bunker_verx1 / av_peshera_mono4_bunker_verx1 | -321.03, 46.64, 193.21 | None | 0x1fce1 |
| av_peshera_mono5_bunker_verx_holl / av_peshera_mono5_bunker_verx_holl / av_peshera_mono4_bunker_verx1 | -316.44, 46.64, 206.21 | None | 0x1ff15 |
| av_peshera_mono6_bunker_verx_posled / av_peshera_mono6_bunker_verx_posled / av_peshera_mono6_bunker_verx_posled | -311.60, 46.64, 194.06 | None | 0x20155 |
| av_peshera_mono7_bunker_presklad1 / av_peshera_mono7_bunker_presklad1 / av_peshera_mono6_bunker_verx_posled | -322.40, 52.75, 206.45 | None | 0x203a8 |
| av_peshera_mono8_bunker_presklad2 / av_peshera_mono8_bunker_presklad2 / av_peshera_mono6_bunker_verx_posled | -313.88, 52.75, 201.18 | None | 0x205f4 |
| Фима Уголь / labirint_monolit_shahter / labirint_monolit_shahter | -259.66, 61.66, 199.10 | None | 0x217c1 |
| Часовой / labirint_chasovoi_monolit / labirint_chasovoi_monolit | -278.15, 60.95, 200.29 | None | 0x21fc4 |
| Нежить / dead_mono_labirint / dead_mono_labirint | -78.76, 42.78, 470.22 | None | 0x22922 |
| av_peshera_mono9_bunker_sklad1 / av_peshera_mono9_bunker_sklad1 / av_peshera_mono9_bunker_sklad1 | -319.10, 62.23, 197.86 | None | 0x239d0 |
| av_peshera_mono10_bunker_sklad2 / av_peshera_mono10_bunker_sklad2 / av_peshera_mono9_bunker_sklad1 | -315.10, 62.23, 205.73 | None | 0x23c06 |
| av_mono1_posle_bunkera / av_mono1_posle_bunkera / av_peshera_mono3_bunker_lestn | -293.67, 60.49, 216.25 | None | 0x24308 |
| av_mono2_posle_bunkera / av_mono2_posle_bunkera / av_peshera_mono9_bunker_sklad1 | -294.83, 60.49, 203.11 | None | 0x2452a |
| av_mono3_posle_bunkera / av_mono3_posle_bunkera / av_peshera_mono6_bunker_verx_posled | -303.88, 60.48, 194.34 | None | 0x2474c |

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
| spawn_restrictor.av_bunker_mat_mono_sr@2282 space_restrictor | -310.44, 62.05, 202.43 | 2987/41087 | scripts/spawn_restrictor.script:2282 |
| spawn_restrictor.avp_shahter_sr@585 space_restrictor | -259.66, 61.65, 199.09 | 2939/77939 | scripts/spawn_restrictor.script:585 |
| spawn_restrictor.spawn_grot_controller_sr@2288 space_restrictor | -192.91, 20.36, 369.30 | 2967/123214 | scripts/spawn_restrictor.script:2288 |
| spawn_restrictor.spawn_mono7_bunker_presklad1_sr@2255 space_restrictor | -311.34, 52.75, 203.49 | 2987/40171 | scripts/spawn_restrictor.script:2255 |
| spawn_restrictor.spawn_mono8_bunker_presklad2_sr@2264 space_restrictor | -317.92, 52.75, 206.27 | 2987/35949 | scripts/spawn_restrictor.script:2264 |
| spawn_restrictor.spawn_mono_bunker_lestn_sr@2228 space_restrictor | -315.56, 42.68, 206.52 | 2928/37283 | scripts/spawn_restrictor.script:2228 |
| spawn_restrictor.spawn_mono_bunker_sklad_sr@2273 space_restrictor | -311.84, 58.28, 193.78 | 2987/40129 | scripts/spawn_restrictor.script:2273 |
| spawn_restrictor.spawn_mono_bunker_verh_posled_sr@2246 space_restrictor | -321.02, 46.64, 196.40 | 2924/33676 | scripts/spawn_restrictor.script:2246 |
| spawn_restrictor.spawn_mono_bunker_verh_sr@2237 space_restrictor | -317.17, 46.64, 203.58 | 2926/36360 | scripts/spawn_restrictor.script:2237 |
