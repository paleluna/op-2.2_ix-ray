# l40_dshor

Статическая карта, не инструкция телепорта. Координаты — authored center; проходимость и условия проверяются обычной игрой.

## Переходы

| Переход / packet | Центр XYZ | Цель graph / заявленное имя | Story ID | Silent |
|---|---|---|---:|---|

## Задачи с привязкой / подсказкой

| Задача | ID | Основание | Источник |
|---|---|---|---|
| Работа на Дану | dana_zadanie_first_task | explicit authored target or giver | configs/gameplay/tasks_buusty.xml:918 |
| Работа на Дану | dana_zadanie_second_task | explicit authored target or giver | configs/gameplay/tasks_buusty.xml:939 |
| Работа на Дану | dana_zadanie_third_task | explicit authored target or giver | configs/gameplay/tasks_buusty.xml:960 |
| Работа на Хана | han_zadanie_first_task | explicit authored target or giver | configs/gameplay/tasks_buusty.xml:876 |
| Работа на Хана | han_zadanie_second_task | explicit authored target or giver | configs/gameplay/tasks_buusty.xml:897 |

## NPC: реальные места из all.spawn

| NPC / profile | XYZ | story ID | Packet |
|---|---|---:|---|
| dshor_killer1 / dshor_killer1 / bar_Killer_regular | -311.07, -3.09, 354.35 | None | 0x36cd22 |
| dshor_killer13 / dshor_killer13 / bar_Killer_regular | -337.16, -3.32, 338.69 | None | 0x372a40 |
| Саня Тюменский / tumenskiy_new / dshor_tumenskiy | -348.93, -10.00, -203.24 | None | 0x373b98 |
| Гульнара / dshor_leila / dshor_leila | 116.58, -12.90, -314.79 | 30116 | 0x38d42b |
| dshor_killer14 / dshor_killer14 / bar_Killer_regular | -337.16, -3.32, 338.69 | None | 0x392781 |
| dshor_killer15 / dshor_killer15 / bar_Killer_regular | -306.48, -15.48, 349.17 | None | 0x3929e9 |
| dshor_killer2 / dshor_killer2 / bar_Killer_regular | -311.07, -3.09, 354.35 | None | 0x3a3ee2 |
| dshor_killer16 / dshor_killer16 / bar_Killer_regular | -306.48, -15.48, 349.17 | None | 0x3bde2f |
| dshor_otstoiynik_kamp1 / dshor_otstoiynik_kamp1 / plennik_dshor_sleep_2 | -148.75, -7.01, 161.93 | None | 0x3bdfba |
| dshor_killer11 / dshor_killer11 / bar_Killer_regular | -295.22, -2.66, 382.42 | None | 0x3bf232 |
| dshor_killer12 / dshor_killer12 / bar_Killer_regular | -298.53, -2.57, 387.85 | None | 0x3bf3bc |
| dshor_killer3 / dshor_killer3 / bar_Killer_regular | -344.41, -0.54, 331.92 | None | 0x3bfd2f |
| dshor_killer4 / dshor_killer4 / bar_Killer_regular | -333.41, -0.54, 332.20 | None | 0x3bfeb9 |
| dshor_killer5 / dshor_killer5 / bar_Killer_regular | -285.14, -3.31, 366.93 | None | 0x3c0043 |
| dshor_killer6 / dshor_killer6 / bar_Killer_regular | -301.65, -15.48, 353.39 | None | 0x3c01cd |
| dshor_killer7 / dshor_killer7 / bar_Killer_regular | -301.65, -15.48, 353.39 | None | 0x3c0357 |
| dshor_killer8 / dshor_killer8 / bar_Killer_regular | -301.65, -15.48, 353.39 | None | 0x3c04e1 |
| dshor_otstoiynik_kamp / dshor_otstoiynik_kamp / plennik_dshor_sleep_1 | -150.97, -7.01, 160.25 | None | 0x3c078b |
| dshor_killer17 / dshor_killer17 / bar_Killer_regular | -337.16, -3.32, 338.69 | None | 0x3c133f |
| dshor_killer9 / dshor_killer9 / bar_Killer_regular | -277.08, -2.68, 362.98 | None | 0x3ca60b |
| dshor_killer10 / dshor_killer10 / esc_killer_specnaz | -295.22, -2.66, 382.42 | None | 0x3ca794 |
| Дана / dshor_dana_new / dshor_dana | -112.78, -3.50, 133.51 | 30110 | 0x3cb5a6 |
| Пирогов / dshor_pirogov / dshor_pirogov | -451.54, -9.39, 304.58 | 30114 | 0x3cb743 |
| Хан / dshor_han / dshor_han | -0.27, -8.85, 143.71 | 30196 | 0x3cb8b9 |
| Дана / dshor_dana / dshor_dana | -27.25, -3.11, 123.74 | 30107 | 0x3cba21 |

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|
| dshor_koster_band_lager2_restr | -133.31, -6.71, 402.87 | None |  | 0x3ad590 |
| restrictor_dshor_zone_door | 57.64, -5.51, -332.14 | None | cfg=scripts\dshor\restrictor_dshor_zone_door.ltx | 0x3bf66e |
| dshor_kont_baza_1_koster_restr | -43.83, 0.38, 115.89 | None |  | 0x3c2587 |
| dshor_kont_baza_2_koster_restr | -24.28, -3.11, 119.35 | None |  | 0x3c2834 |
| dshor_kont_baza_3_koster_restr | -31.07, -2.82, 138.94 | None |  | 0x3c2ae1 |
| dshor_kont_baza_4_koster_restr | -44.09, 0.38, 149.20 | None |  | 0x3c2d8e |
| dshor_kont_baza_5_koster_restr | -17.07, -8.55, 148.11 | None |  | 0x3c303b |
| dshor_forpost_koster_restr | -323.04, -4.41, 75.31 | None |  | 0x3c32e0 |
| dshor_baza_krai_1_koster_restr | -311.18, -3.21, 354.59 | None |  | 0x3c3589 |
| dshor_baza_krai_2_koster_restr | -337.09, -3.45, 338.43 | None |  | 0x3c3836 |
| dshor_lager_peshera_vhod_koster_restr | 474.81, -3.69, 198.39 | None |  | 0x3c3af1 |
| dshor_baza_first_1_koster_restr | 317.55, -3.19, 313.32 | None |  | 0x3c3da7 |
| dshor_baza_first_2_koster_restr | 308.41, -2.94, 286.01 | None |  | 0x3c4057 |
| dshor_lager_zil_koster_restr | -295.74, -2.67, 382.55 | None |  | 0x3c4301 |
| dshor_lager2_koster_restr | 162.92, -5.74, -65.35 | None |  | 0x3c45a2 |
| dshor_ukritie_podzem1_koster_restr | 355.18, -11.99, 51.46 | None |  | 0x3c4852 |
| dshor_ukritie_podzem2_koster_restr | 318.90, -9.16, -239.04 | None |  | 0x3c4b0b |
| dshor_campfire1_restr | 257.75, 0.39, 215.28 | None |  | 0x3c6809 |
| dshor_campfire2_restr | 268.64, -5.42, 242.62 | None |  | 0x3c6a9e |
| dshor_campfire3_restr | 333.48, -3.22, 334.22 | None |  | 0x3c6d33 |
| dshor_campfire4_restr | 118.65, -2.70, 309.85 | None |  | 0x3c6fc8 |
| dshor_campfire5_restr | 87.08, -6.90, 308.27 | None |  | 0x3c725d |
| dshor_campfire6_restr | -394.72, -11.82, 145.07 | None |  | 0x3c74f2 |
| dshor_campfire7_restr | 149.72, -2.90, 72.39 | None |  | 0x3c7787 |
| dshor_campfire8_restr | 55.63, -8.15, -120.69 | None |  | 0x3c7a1c |
| dshor_campfire9_restr | 67.70, -14.44, -101.63 | None |  | 0x3c7cb1 |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
| spawn_restrictor.conserva_pozhalel_sr@1130 space_restrictor | 180.19, -5.08, -329.66 | 3953/505251 | scripts/spawn_restrictor.script:1130 |
| spawn_restrictor.dshor_clear_inventar_sr@941 space_restrictor | 52.25, -5.33, -330.86 | 4188/371205 | scripts/spawn_restrictor.script:941 |
| spawn_restrictor.dshor_han_agrim_sr@985 space_restrictor | -0.49, -8.85, 142.34 | 3911/323901 | scripts/spawn_restrictor.script:985 |
| spawn_restrictor.dshor_naimy_boss_sr@974 space_restrictor | -314.75, -12.53, 362.67 | 4104/71594 | scripts/spawn_restrictor.script:974 |
| spawn_restrictor.dshor_ohrannik_stop_sr@961 space_restrictor | -4.36, -8.85, 154.92 | 3911/320276 | scripts/spawn_restrictor.script:961 |
| spawn_restrictor.dshor_zaslonka_sdvig_sr@1052 space_restrictor | -128.13, -8.52, 161.48 | 4196/223785 | scripts/spawn_restrictor.script:1052 |
| spawn_restrictor.dshor_zone_timer_sr@913 space_restrictor | 64.04, -5.51, -332.14 | 4188/379770 | scripts/spawn_restrictor.script:913 |
| spawn_restrictor.gondurasy_poperly_sr@1110 space_restrictor | -406.13, -11.27, 155.04 | 3862/8606 | scripts/spawn_restrictor.script:1110 |
| spawn_restrictor.nagrada_dshor_bandit_sr@996 space_restrictor | -222.41, -0.19, 108.10 | 3879/144276 | scripts/spawn_restrictor.script:996 |
| spawn_restrictor.north_pesherka_sr@1019 space_restrictor | 93.54, -6.78, 317.14 | 4096/404169 | scripts/spawn_restrictor.script:1019 |
| spawn_restrictor.ohrannik_pesherka_sr@1007 space_restrictor | -137.33, -6.12, 153.49 | 4196/217030 | scripts/spawn_restrictor.script:1007 |
| spawn_restrictor.plennik_eshafot_sr@950 space_restrictor | 154.03, -6.01, -330.89 | 3953/472467 | scripts/spawn_restrictor.script:950 |
| spawn_restrictor.pobeg_iz_shawshank_sr@1041 space_restrictor | -126.60, -12.69, 161.68 | 4196/224810 | scripts/spawn_restrictor.script:1041 |
| spawn_restrictor.sokamernik_dshor_sr@1098 space_restrictor | 410.17, -16.77, 225.47 | 4113/783171 | scripts/spawn_restrictor.script:1098 |
| spawn_restrictor.tumenskiy_gulnara_sr@1120 space_restrictor | 180.19, -5.08, -329.66 | 3953/505251 | scripts/spawn_restrictor.script:1120 |
| spawn_restrictor.zashita_pesherka_sr@1030 space_restrictor | -130.03, -6.74, 160.94 | 4196/222211 | scripts/spawn_restrictor.script:1030 |
