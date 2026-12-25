# l12_stancia

Статическая карта, не инструкция телепорта. Координаты — authored center; проходимость и условия проверяются обычной игрой.

## Переходы

| Переход / packet | Центр XYZ | Цель graph / заявленное имя | Story ID | Silent |
|---|---|---|---:|---|
| chaes_to_generators 0x2b4486 | 369.924, 0.150, -247.828 | generators (generators) / 228.941, 18.856, -105.262 | 97103 | False |
| exit_to_pripyat_from_st1 0x2b4af4 | 917.930, -0.100, -404.117 | l11_pripyat (L11_Pripyat) / 31.500, 1.600, 424.000 | 6001 | False |
| exit_to_sarcofag_01 0x2cb54c | 367.740, -8.040, 34.910 | l12u_sarcofag (L12U_Sarcofag) / -31.220, 0.230, 45.930 | 97120 | False |

## Задачи с привязкой / подсказкой

| Задача | ID | Основание | Источник |
|---|---|---|---|
| Найти вход в Саркофаг на ЧАЭС | rad_get_to_aes | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:2763 |
| Операция "Монолит" | aes_military_task | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:2824 |

## NPC: реальные места из all.spawn

| NPC / profile | XYZ | story ID | Packet |
|---|---|---:|---|
| Призрак / chaes1_prizrak / chaes1_prizrak | -61.46, -0.00, -84.71 | 9990 | 0x2b459d |
| Василь Невезучий / aes_stalker_0000 / aes_Soldier_specnaz_aes | 919.37, -0.10, -217.26 | None | 0x2b4fde |
| aes_monolit_stalker_0000 / aes_monolit_stalker_0000 / aes_Monolit_specnaz | 885.80, -0.10, -45.26 | None | 0x2b589c |
| aes_monolit_stalker_0001 / aes_monolit_stalker_0001 / aes_Monolit_specnaz | 883.30, -0.00, -36.21 | None | 0x2b5a89 |
| aes_monolit_stalker_0004 / aes_monolit_stalker_0004 / aes_Monolit_specnaz | 887.67, -0.10, -43.74 | None | 0x2b5c76 |
| aes_monolit_stalker_0006 / aes_monolit_stalker_0006 / aes_Monolit_specnaz | 880.53, -0.00, -20.16 | None | 0x2b5e63 |
| aes_monolit_stalker_0007 / aes_monolit_stalker_0007 / aes_Monolit_sniper | 877.94, 0.04, -64.07 | None | 0x2b6050 |
| aes_monolit_stalker_0008 / aes_monolit_stalker_0008 / aes_Monolit_sniper | 908.86, 0.00, -56.10 | None | 0x2b6279 |
| aes_monolit_heli_hunter / aes_monolit_heli_hunter / aes_Monolit_rpg | 835.38, 0.00, -121.17 | None | 0x2b64a4 |
| aes_soldier_desant_wave_0000 / aes_soldier_desant_wave_0000 / aes_Soldier_specnaz | 933.06, -0.03, 41.46 | None | 0x2b6815 |
| aes_soldier_desant_wave_0001 / aes_soldier_desant_wave_0001 / aes_Soldier_specnaz | 934.62, -0.03, 41.32 | None | 0x2b6a88 |
| aes_soldier_desant_wave_0002 / aes_soldier_desant_wave_0002 / aes_Soldier_specnaz | 936.18, -0.04, 41.10 | None | 0x2b6cfb |
| aes_soldier_desant_wave_0006 / aes_soldier_desant_wave_0006 / aes_Soldier_military | 934.47, -0.04, 39.02 | 1104 | 0x2b6f6e |
| aes_stalker_0002 / aes_stalker_0002 / aes_Monolit_rpg | 1062.35, -0.10, -109.62 | None | 0x2b7358 |
| aes_stalker_0004 / aes_stalker_0004 / aes_Monolit_sniper | 961.53, 0.00, -139.16 | None | 0x2b7541 |
| aes_stalker_0005 / aes_stalker_0005 / aes_Soldier_sniper | 971.20, -0.00, 39.13 | None | 0x2b772d |
| aes_stalker_0006 / aes_stalker_0006 / aes_Soldier_sniper | 999.53, -0.00, 3.86 | None | 0x2b7935 |
| aes_soldier_desant_wave_0023 / aes_soldier_desant_wave_0023 / aes_Soldier_military | 821.19, 0.00, -210.29 | 1107 | 0x2b7c45 |
| aes_soldier_desant_wave_0024 / aes_soldier_desant_wave_0024 / aes_Soldier_specnaz | 822.52, -0.00, -211.43 | None | 0x2b7ebf |
| aes_soldier_desant_wave_0025 / aes_soldier_desant_wave_0025 / aes_Soldier_specnaz | 819.97, -0.00, -211.60 | None | 0x2b810e |
| aes_stalker_0007 / aes_stalker_0007 / aes_Monolit_sniper | 887.80, -0.00, -141.49 | None | 0x2b84be |
| aes_stalker_0008 / aes_stalker_0008 / aes_Monolit_sniper | 930.44, -0.00, -104.60 | None | 0x2b86aa |
| aes_stalker_0009 / aes_stalker_0009 / aes_Monolit_rpg | 560.08, 4.80, -97.38 | None | 0x2b9fad |
| aes_stalker_0011 / aes_stalker_0011 / aes_Monolit_rpg | 628.69, 4.80, -94.56 | None | 0x2ba1a7 |
| aes_soldier_desant_wave_0029 / aes_soldier_desant_wave_0029 / aes_Soldier_military | 880.48, -0.10, 16.00 | 1103 | 0x2ba3a1 |
| aes_soldier_desant_wave_0031 / aes_soldier_desant_wave_0031 / aes_Soldier_specnaz | 879.22, -0.10, 18.14 | None | 0x2ba611 |
| aes_soldier_desant_wave_0032 / aes_soldier_desant_wave_0032 / aes_Soldier_specnaz | 881.12, -0.10, 18.04 | None | 0x2ba826 |
| aes_soldier_desant_wave_0033 / aes_soldier_desant_wave_0033 / aes_Soldier_specnaz | 882.69, -0.10, 17.17 | None | 0x2baa3b |
| aes_monolit_stalker_0010 / aes_monolit_stalker_0010 / aes_Monolit_sniper_gauss | 724.96, 17.46, -106.81 | None | 0x2bb156 |
| aes_monolit_stalker_0012 / aes_monolit_stalker_0012 / aes_Monolit_rpg | 739.24, -0.32, -120.97 | None | 0x2bb3d5 |
| aes_monolit_stalker_0016 / aes_monolit_stalker_0016 / aes_Monolit_specnaz | 714.56, 0.00, -76.56 | None | 0x2bb910 |
| aes_monolit_stalker_0017 / aes_monolit_stalker_0017 / aes_Monolit_specnaz | 721.01, 0.01, -9.07 | None | 0x2bbb2b |
| aes_monolit_stalker_0018 / aes_monolit_stalker_0018 / aes_Monolit_master | 784.57, -0.02, -11.32 | None | 0x2bc517 |
| aes_monolit_stalker_0021 / aes_monolit_stalker_0021 / aes_Monolit_master | 760.79, -0.10, -44.73 | None | 0x2bc719 |
| aes_monolit_stalker_0023 / aes_monolit_stalker_0023 / aes_Monolit_specnaz | 648.20, 4.94, -98.52 | None | 0x2bccdc |
| aes_monolit_stalker_0024 / aes_monolit_stalker_0024 / aes_Monolit_specnaz | 643.47, 1.51, -86.69 | None | 0x2bd016 |
| aes_monolit_stalker_0025 / aes_monolit_stalker_0025 / aes_Monolit_specnaz | 640.52, 1.99, -86.55 | None | 0x2bd22b |
| aes_monolit_stalker_0026 / aes_monolit_stalker_0026 / aes_Monolit_specnaz | 650.46, 1.76, -189.81 | None | 0x2bd440 |
| aes_monolit_stalker_0027 / aes_monolit_stalker_0027 / aes_Monolit_specnaz | 645.22, 1.88, -189.50 | None | 0x2bd655 |
| aes_monolit_stalker_0029 / aes_monolit_stalker_0029 / aes_Monolit_sniper_gauss | 518.36, 17.46, -107.84 | None | 0x2be50b |
| aes_monolit_stalker_0033 / aes_monolit_stalker_0033 / aes_Monolit_specnaz | 589.79, -0.00, -67.06 | None | 0x2be751 |
| aes_monolit_stalker_0034 / aes_monolit_stalker_0034 / aes_Monolit_rpg | 664.99, 17.46, -108.83 | None | 0x2be964 |
| aes_soldier_desant_wave_0042 / aes_soldier_desant_wave_0042 / aes_Soldier_military | 852.32, -0.04, -223.86 | 1108 | 0x2bec81 |
| aes_soldier_desant_wave_0044 / aes_soldier_desant_wave_0044 / aes_Soldier_specnaz | 855.65, -0.04, -223.26 | None | 0x2beefb |
| aes_soldier_desant_wave_0045 / aes_soldier_desant_wave_0045 / aes_Soldier_specnaz | 854.57, -0.05, -224.82 | None | 0x2bf14b |
| aes_soldier_desant_wave_0046 / aes_soldier_desant_wave_0046 / aes_Soldier_specnaz | 853.32, -0.06, -226.17 | None | 0x2bf39b |
| aes_monolit_stalker_0036 / aes_monolit_stalker_0036 / aes_Monolit_master | 387.11, 0.15, 17.81 | None | 0x2bf8a9 |
| aes_monolit_stalker_0037 / aes_monolit_stalker_0037 / aes_Monolit_master | 385.35, 0.20, 20.36 | None | 0x2bfab9 |
| aes_monolit_stalker_0038 / aes_monolit_stalker_0038 / aes_Monolit_master | 388.71, 0.10, 14.24 | None | 0x2bfcc9 |
| aes_monolit_stalker_0039 / aes_monolit_stalker_0039 / aes_Monolit_master | 390.22, 0.24, 11.08 | None | 0x2bfed9 |
| aes_monolit_stalker_0040 / aes_monolit_stalker_0040 / aes_Monolit_master | 383.92, -0.00, 22.07 | None | 0x2c00e9 |
| aes_monolit_stalker_0041 / aes_monolit_stalker_0041 / aes_Monolit_rpg | 381.96, -0.00, 23.49 | None | 0x2c02f9 |
| aes_soldier_desant_wave_0050 / aes_soldier_desant_wave_0050 / aes_Soldier_sniper | 386.14, 24.65, -111.68 | None | 0x2c0610 |
| aes_soldier_desant_wave_0051 / aes_soldier_desant_wave_0051 / aes_Soldier_sniper | 384.25, 24.65, -111.42 | None | 0x2c0874 |
| aes_soldier_desant_wave_0052 / aes_soldier_desant_wave_0052 / aes_Soldier_sniper | 382.41, 24.65, -111.61 | 1110 | 0x2c0aae |
| aes_monolit_stalker_0042 / aes_monolit_stalker_0042 / aes_Monolit_master | 441.51, 4.83, -101.17 | None | 0x2c0ce8 |
| aes_soldier_desant_wave_0053 / aes_soldier_desant_wave_0053 / aes_Soldier_military | 268.02, 0.00, -41.43 | 1109 | 0x2c1000 |
| aes_stalker_0013 / aes_stalker_0013 / aes_Monolit_sniper_gauss | 274.55, 17.46, -95.64 | None | 0x2c1209 |
| aes_soldier_desant_wave_0054 / aes_soldier_desant_wave_0054 / aes_Soldier_specnaz | 267.43, 0.00, -39.96 | None | 0x2c144d |
| aes_soldier_desant_wave_0055 / aes_soldier_desant_wave_0055 / aes_Soldier_specnaz | 266.89, 0.00, -38.30 | None | 0x2c1652 |
| aes_soldier_desant_wave_0056 / aes_soldier_desant_wave_0056 / aes_Soldier_specnaz | 267.24, 0.00, -42.93 | None | 0x2c1857 |
| aes_soldier_desant_wave_0057 / aes_soldier_desant_wave_0057 / aes_Soldier_specnaz | 267.05, 0.00, -44.53 | None | 0x2c1a5c |
| aes_soldier_commander / aes_soldier_commander / aes_Soldier_commander | 273.51, 0.00, -217.24 | None | 0x2c286e |
| aes_monolit_stalker_0046 / aes_monolit_stalker_0046 / aes_Monolit_specnaz | 564.85, 0.00, -228.03 | None | 0x2c2dbf |
| aes_monolit_stalker_0047 / aes_monolit_stalker_0047 / aes_Monolit_specnaz | 565.76, 4.98, -171.59 | None | 0x2c2fcf |
| aes_monolit_stalker_0048 / aes_monolit_stalker_0048 / aes_Monolit_specnaz | 497.28, -0.03, -13.49 | None | 0x2c33ed |
| aes_stalker_0014 / aes_stalker_0014 / aes_Monolit_sniper_gauss | 445.07, 17.46, -107.26 | None | 0x2c36e4 |
| aes_monolit_stalker_0051 / aes_monolit_stalker_0051 / aes_Monolit_sniper_gauss | 790.48, 28.92, 2.39 | None | 0x2c392b |
| aes_soldier_desant_wave_0003 / aes_soldier_desant_wave_0003 / aes_Soldier_specnaz | 937.00, -0.04, 39.44 | None | 0x2c6711 |
| aes_stalker_0012 / aes_stalker_0012 / aes_Monolit_rpg | 444.32, 17.46, -113.40 | None | 0x2c6984 |
| aes_monolit_stalker_0032 / aes_monolit_stalker_0032 / aes_Monolit_specnaz | 581.22, 0.00, -50.74 | None | 0x2c6bc0 |
| aes_monolit_stalker_0045 / aes_monolit_stalker_0045 / aes_Monolit_specnaz | 593.03, 0.01, -21.01 | None | 0x2c6dd3 |
| aes_monolit_stalker_0030 / aes_monolit_stalker_0030 / aes_Monolit_specnaz | 593.14, 0.00, -12.17 | None | 0x2c6fe2 |
| aes_monolit_stalker_0049 / aes_monolit_stalker_0049 / aes_Monolit_specnaz | 497.35, -0.04, -19.80 | None | 0x2c71f5 |
| aes_monolit_stalker_0050 / aes_monolit_stalker_0050 / aes_Monolit_specnaz | 697.50, -0.00, -4.81 | None | 0x2c8597 |
| aes_soldier_desant_wave_0007 / aes_soldier_desant_wave_0007 / aes_Soldier_military | 898.18, -0.00, -345.62 | 1105 | 0x2cd9ef |
| aes_soldier_desant_wave_0008 / aes_soldier_desant_wave_0008 / aes_Soldier_specnaz | 896.67, -0.00, -346.28 | None | 0x2cdba1 |
| aes_soldier_desant_wave_0014 / aes_soldier_desant_wave_0014 / aes_Soldier_specnaz | 901.37, -0.00, -345.92 | None | 0x2cdd4f |
| aes_soldier_desant_wave_0015 / aes_soldier_desant_wave_0015 / aes_Soldier_military | 934.89, -0.10, -321.73 | 1106 | 0x2cdefd |
| aes_soldier_desant_wave_0016 / aes_soldier_desant_wave_0016 / aes_Soldier_specnaz | 938.30, -0.00, -322.90 | None | 0x2ce0af |
| aes_soldier_desant_wave_0010 / aes_soldier_desant_wave_0010 / aes_Soldier_specnaz | 893.50, -0.00, -345.30 | None | 0x2ce25d |
| aes_monolit_stalker_0014 / aes_monolit_stalker_0014 / aes_Monolit_rpg | 738.26, 0.41, -142.40 | None | 0x2ce40b |
| aes_stalker / aes_stalker / aes_Soldier_specnaz | 923.32, -0.10, -182.43 | None | 0x2ce998 |

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|
| priz_walk1_restrictor | -58.10, -0.00, -84.06 | None | active=sr_idle; on_actor_inside={+spawn_prizrak_na_chaes1} nil %+priz_walk1% | 0x2b436f |
| chaes1_prizrak_way1_restrictor | -18.99, -0.00, -158.05 | None | active=sr_idle; on_npc_in_zone=9990 \|chaes1_prizrak_way1_restrictor\| nil %+chaes1_prizrak_way2% | 0x2b475b |
| chaes1_prizrak_way2_restrictor | 86.70, 0.09, -201.90 | None | active=sr_idle; on_npc_in_zone=9990 \|chaes1_prizrak_way2_restrictor\| nil %+chaes1_prizrak_way3% | 0x2b488e |
| chaes1_prizrak_way3_restrictor | 302.70, -0.00, -219.28 | None | active=sr_idle; on_npc_in_zone=9990 \|chaes1_prizrak_way3_restrictor\| nil %+chaes1_prizrak_way4% | 0x2b49c1 |
| aes_space_restrictor_sound_battle1 | 409.58, 43.08, -45.06 | None | active=ph_sound; on_info={+aes_actor_road} nil | 0x2b564e |
| aes_space_restrictor_sound_battle2 | 388.92, 32.27, -203.79 | None | active=ph_sound; on_info={+aes_actor_road} nil | 0x2b5775 |
| aes_space_restrictor_actor_ready | 926.01, -0.10, -170.62 | None | active=sr_idle1; on_actor_inside=%+aes_desant_go% | 0x2b66ed |
| aes_space_restrictor_gate | 859.33, -1.72, -42.89 | None | active=sr_idle1; on_actor_inside=%+aes_actor_gate +aes_monolit_blockpost2% | 0x2b8384 |
| aes_space_restrictor_btr | 924.14, 0.77, -62.93 | None | active=sr_idle; on_actor_inside=%+aes_actor_btr% | 0x2b89e6 |
| aes_space_restrictor_sound_0000 | 1059.97, -0.10, 19.74 | None | active=sr_idle1; on_info={+aes_first_sound} sr_sound_act | 0x2b8b04 |
| aes_space_restrictor_sound_0001 | 1060.42, 0.30, 17.51 | None | active=sr_idle1; on_info={+aes_desant_go} sr_sound_act | 0x2b8c98 |
| aes_space_restrictor_sound_0002 | 1060.13, -0.10, 15.25 | None | active=sr_idle1; on_info={+aes_choper_anomaly} sr_sound_act | 0x2b8e28 |
| aes_space_restrictor_sound_0003 | 1059.64, 0.19, 12.30 | None | active=sr_idle1; on_info={+aes_2chopers_attack} sr_sound_act | 0x2b8fbc |
| aes_space_restrictor_sound_0004 | 1059.81, 0.19, 10.23 | None | active=sr_idle1; on_info={+aes_first_wave_sound} sr_sound_act | 0x2b9152 |
| aes_space_restrictor_sound_0005 | 1060.49, -0.03, 6.89 | None | active=sr_idle1; on_info={+aes_choper_hunt_1} sr_sound_act | 0x2b92eb |
| aes_space_restrictor_sound_0006 | 1060.54, -0.03, 2.99 | None | active=sr_idle1; on_info={+aes_desant_wave2} sr_sound_act | 0x2b947d |
| aes_space_restrictor_sound_0007 | 1060.60, -0.03, 0.46 | None | active=sr_idle1; on_info={+aes_desant_wave1} sr_sound_act | 0x2b9612 |
| aes_space_restrictor_sound_0008 | 1060.60, -0.03, -1.81 | None | active=sr_idle1; on_info={+aes_desant_proceed1} sr_sound_act | 0x2b97a8 |
| aes_space_restrictor_sound_0009 | 1060.80, -0.03, -4.80 | None | active=sr_idle1; on_info={+aes_desant_proceed2} sr_sound_act | 0x2b9944 |
| aes_space_restrictor_sound_0010 | 1071.83, 0.06, -15.49 | None | active=sr_idle1; on_info={+aes_desant_proceed3} sr_sound_act | 0x2b9ae0 |
| aes_space_restrictor_sound_0011 | 1072.60, 0.28, -18.43 | None | active=sr_idle1; on_info={+aes_desant_proceed4} sr_sound_act | 0x2b9c7c |
| aes_space_restrictor_sound_0012 | 1071.70, 0.29, -21.68 | None | active=sr_idle1; on_info={+aes_gonduras_sound} sr_sound_act | 0x2b9e18 |
| aes_actor_heli | 781.80, 0.00, -162.15 | None |  | 0x2bad58 |
| aes_space_restrictor_sound_0013 | 1072.50, 0.30, -25.03 | None | active=sr_idle1; on_info={+aes_choper_hunt_2} sr_sound_act | 0x2baeea |
| aes_space_restrictor_roof1 | 698.88, 17.46, -106.33 | None |  | 0x2bb07c |
| aes_space_restrictor_sound_0014 | 1072.37, 0.47, -28.72 | None | active=sr_idle1; on_info={+aes_desant_proceed_part2} sr_sound_act | 0x2bb5da |
| aes_space_restrictor_sound_0015 | 1072.80, 0.30, -32.33 | None | active=sr_idle1; on_info={+aes_desant_proceed_part3} sr_sound_act | 0x2bb775 |
| aes_space_restrictor_sound_0016 | 1073.04, 0.28, -34.87 | None | active=sr_idle1; on_info={+aes_desant_wave4} sr_sound_act | 0x2bbd46 |
| aes_space_restrictor_sound_0017 | 1068.24, -0.10, -38.59 | None | active=sr_idle1; on_info={+aes_desant_gate} sr_sound_act | 0x2bbedb |
| aes_space_restrictor_sound_0018 | 1068.38, -0.10, -41.98 | None | active=sr_idle1; on_info={+aes_desant_gate2} sr_sound_act | 0x2bc069 |
| aes_space_restrictor_sound_0019 | 1068.32, -0.10, -44.81 | None | active=sr_idle1; on_info={+aes_monster_sound} sr_sound_act | 0x2bc1f9 |
| aes_space_restrictor_sound_0020 | 1068.26, -0.10, -49.47 | None | active=sr_idle1; on_info={+aes_desant_wave5} sr_sound_act | 0x2bc386 |
| aes_actor_heli2 | 730.81, 0.00, -46.23 | None |  | 0x2bc8fc |
| aes_space_restrictor_road | 719.46, 2.88, -99.01 | None | active=sr_idle1; on_actor_inside=%+aes_actor_road% | 0x2bca2d |
| aes_space_restrictor_sound_0021 | 1067.99, -0.10, -53.02 | None | active=sr_idle1; on_info={+aes_actor_road} sr_sound_act | 0x2bcb4f |
| aes_space_restrictor | 641.15, 5.06, -138.89 | None | active=sr_idle1; on_actor_inside=%+aes_actor_bridge% | 0x2bcef7 |
| aes_space_restrictor_roof2 | 489.41, 17.46, -106.33 | None |  | 0x2bd86c |
| aes_space_restrictor_roof4 | 286.91, 16.29, -106.33 | None |  | 0x2bd946 |
| aes_space_restrictor_roof5 | 383.61, 13.27, -107.11 | None |  | 0x2bda20 |
| aes_space_restrictor_bas1 | 596.13, -2.92, -140.25 | None |  | 0x2bdafa |
| aes_space_restrictor_bas2 | 181.57, -2.92, -140.25 | None |  | 0x2bdbd3 |
| aes_actor_heli1 | 628.09, -0.00, -55.22 | None |  | 0x2bdcac |
| aes_actor_heli3 | 470.65, -0.04, -14.90 | None |  | 0x2bde0e |
| aes_space_restrictor_momsters | 821.05, 0.00, -127.93 | None | active=sr_idle1; on_actor_inside=%+aes_monster_ambush% | 0x2bdfa1 |
| aes_space_restrictor_sound_0022 | 1068.84, -0.20, -57.37 | None | active=sr_idle1; on_info={+aes_monster_ambush} sr_sound_act | 0x2be0cb |
| aes_space_restrictor_sound_battle_0000 | 461.18, 69.05, 107.76 | None | active=sr_idle1; on_info={+aes_actor_road} ph_sound | 0x2be259 |
| aes_space_restrictor_sound_battle_0001 | 676.64, 81.97, 128.84 | None | active=sr_idle1; on_info={+aes_actor_road} ph_sound | 0x2be3b2 |
| aes_space_restrictor_sound_0023 | 1068.07, -0.21, -60.51 | None | active=sr_idle1; on_info={+aes_desant_wave6} sr_sound_act | 0x2bf5eb |
| aes_space_restrictor_road2 | 573.81, 2.88, -99.01 | None | active=sr_idle1; on_actor_inside=%+aes_actor_road2% | 0x2bf785 |
| aes_space_restrictor_ambush | 629.04, 0.00, -95.92 | None | active=sr_idle1; on_actor_inside=%+aes_actor_ambush% | 0x2c2b74 |
| aes_space_restrictor_0000 | 606.56, 6.20, -190.28 | None | active=sr_idle1; on_actor_inside=%+aes_actor_ambush2% | 0x2c2c9a |
| aes_space_restrictor_ambush_0000 | 534.90, 2.14, -82.52 | None | active=sr_idle1; on_actor_inside=%+aes_actor_ambush3% | 0x2c32c1 |
| aes_space_restrictor_zabor | 920.86, -0.05, -67.53 | None | active=sr_idle1; on_actor_inside=%+aes_zabor =aes_grenade_explode% nil | 0x2c3c9b |
| aes_space_restrictor_grenade | 1054.55, -0.10, -135.10 | None | active=sr_idle; on_info={+aes_zabor} %=aes_grenade_explode% nil | 0x2c3dd2 |
| aes_space_restrictor_sound_0024 | 1068.23, -0.21, -63.80 | None | active=sr_idle1; on_info={+aes_blockpost_sound} sr_sound_act | 0x2c3ee3 |
| aes_space_restrictor_sound_0025 | 1068.23, -0.21, -67.70 | None | active=sr_idle1; on_info={+aes_actor_hunt} sr_sound_act | 0x2c407a |
| aes_space_restrictor_sound_0026 | 1068.33, -0.21, -71.89 | None | active=sr_idle1; on_info={+aes_uknown_sound} sr_sound_act | 0x2c420b |
| aes_space_restrictor_sound_0028 | 1068.49, -0.21, -75.07 | None | active=sr_idle1; on_info={+aes_grif_sound} sr_sound_act | 0x2c43a2 |
| aes_space_restrictor_sound_0029 | 1068.19, -0.21, -78.50 | None | active=sr_idle1; on_info={+aes_bridge_ambush_sound} sr_sound_act | 0x2c4538 |
| aes_space_restrictor_sound_0027 | 1068.69, -0.01, -82.04 | None | active=sr_idle1; on_info={+aes_rpg_sound1} sr_sound_act | 0x2c46d7 |
| aes_space_restrictor_sound_0030 | 1068.70, -0.01, -86.37 | None | active=sr_idle1; on_info={+aes_rpg_sound2} sr_sound_act | 0x2c4863 |
| aes_space_restrictor_actor_sound | 404.40, -0.10, -107.73 | None | active=sr_idle1; on_actor_inside=%+aes_actor_hunt% | 0x2c49ef |
| aes_space_restrictor_timer | 1010.25, -0.10, -201.02 | None | cfg=scripts\aes\aes_start_death_timer.ltx | 0x2c4af8 |
| aes_space_restrictor_sound_0031 | 1060.38, -0.03, -7.16 | None | active=sr_idle1; on_info={+aes_choper_patrol_sound} sr_sound_act | 0x2c4ca8 |
| aes_space_restrictor_sound_0032 | 1072.12, 0.05, -12.12 | None | active=sr_idle1; on_info={+aes_choper_crush_sound} sr_sound_act | 0x2c4e40 |
| aes_space_restrictor_sound_0033 | 1068.71, -0.01, -90.75 | None | active=sr_idle1; on_info={+aes_sniper_desant_sound} sr_sound_act | 0x2c4fd6 |
| aes_space_restrictor_sound_0034 | 1069.50, -0.12, -94.22 | None | active=sr_idle1; on_info={+aes_lun_desant_sound} sr_sound_act | 0x2c5173 |
| aes_space_restrictor_sound_0035 | 1058.56, -0.10, -97.45 | None | active=sr_idle1; on_info={+aes_sniper_talk_1} sr_sound_act | 0x2c530f |
| aes_space_restrictor_btr_actor | 336.55, 0.63, -193.29 | None | active=sr_idle1; on_actor_inside=%+aes_actor_btr_move% | 0x2c54a4 |
| aes_space_restrictor_btr_ambush | 459.66, 0.00, -120.33 | None | active=sr_idle1; on_actor_inside=%+aes_actor_btr_ambush% | 0x2c55cf |
| aes_space_restrictor_sound_0036 | 1069.08, -0.11, -101.58 | None | active=sr_idle1; on_info={+aes_actor_ambush} sr_sound_act | 0x2c5810 |
| aes_space_restrictor_sound_0037 | 1068.32, -0.21, -105.03 | None | active=sr_idle1; on_info={+aes_actor_road2} sr_sound_act | 0x2c59a6 |
| aes_space_restrictor_sound_0038 | 1067.92, -0.10, -108.34 | None | active=sr_idle1; on_info={+aes_rpg_sound3} sr_sound_act | 0x2c5b3b |
| aes_space_restrictor_sound_0039 | 1067.27, -0.10, -111.66 | None | active=sr_idle1; on_info={+aes_actor_btr_ambush} sr_sound_act | 0x2c5cc7 |
| aes_space_restrictor_sound_0040 | 1067.22, -0.10, -114.42 | None | active=sr_idle1; on_info={+aes_actor_ambush2} sr_sound_act | 0x2c5e61 |
| aes_space_restrictor_sound_0041 | 1067.01, -0.10, -117.36 | None | active=sr_idle1; on_info={+aes_actor_btr_move} sr_sound_act | 0x2c5ff8 |
| aes_space_restrictor_road_sound | 473.05, 0.99, -203.39 | None | active=sr_idle1; on_actor_inside=%+aes_road_sound1% | 0x2c6190 |
| aes_space_restrictor_sound_0042 | 1066.55, -0.10, -120.66 | None | active=sr_idle1; on_info={+aes_road_sound1} sr_sound_act | 0x2c62b9 |
| aes_space_restrictor_road_sound_0000 | 674.96, -0.00, -96.16 | None | active=sr_idle1; on_actor_inside=%+aes_road_sound2% | 0x2c644e |
| aes_space_restrictor_sound_0043 | 1066.46, -0.10, -124.57 | None | active=sr_idle1; on_info={+aes_road_sound2} sr_sound_act | 0x2c657c |
| aes_space_restrictor_task | 919.07, 0.00, -292.64 | None | active=sr_idle1; on_actor_inside=%+rad_task_aes +aes_arrive_to% | 0x2c7405 |
| aes_space_restrictor_task_0000 | 387.62, 0.15, -0.92 | 1102 | active=sr_idle1; on_actor_inside=%+aes_found_sarcofag% | 0x2c7514 |
| aes_space_restrictor_sound_0044 | 1066.01, -0.10, -127.21 | None | active=sr_idle1; on_info={+aes_commander_out_sound} sr_sound_act | 0x2c761f |
| aes_space_restrictor_sound_0045 | 1065.16, -0.10, -130.25 | None | active=sr_idle1; on_info={+aes_choper_down_1} sr_sound_act | 0x2c77bc |
| aes_space_restrictor_sound_0046 | 1064.99, -0.10, -132.85 | None | active=sr_idle1; on_info={+aes_choper_down_2} sr_sound_act | 0x2c7953 |
| aes_space_restrictor_sound_0047 | 1064.95, -0.01, -135.38 | None | active=sr_idle1; on_info={+aes_choper_down_3} sr_sound_act | 0x2c7aea |
| aes_space_restrictor_sound_0048 | 1064.95, -0.02, -138.14 | None | active=sr_idle1; on_info={+aes_enter_battle_sound} sr_sound_act | 0x2c7c81 |
| aes_space_restrictor_sound_0049 | 1064.84, -0.03, -141.69 | None | active=sr_idle1; on_info={+aes_sniper_out_sound} sr_sound_act | 0x2c7e1e |
| aes_space_restrictor_sound_0050 | 1063.96, -0.04, -145.06 | None | active=sr_idle1; on_info={+aes_timer_180000} sr_sound_act | 0x2c7fb6 |
| aes_space_restrictor_sound_0051 | 1063.72, -0.05, -148.25 | None | active=sr_idle1; on_info={+aes_timer_120000} sr_sound_act | 0x2c8148 |
| aes_space_restrictor_sound_0052 | 1062.91, -0.06, -151.23 | None | active=sr_idle1; on_info={+aes_timer_60000} sr_sound_act | 0x2c82da |
| aes_space_restrictor_ambush_0001 | 723.98, 0.02, -23.90 | None | active=sr_idle1; on_actor_inside=%+aes_actor_ambush5% | 0x2c846b |
| aes_space_restrictor_timer_go | 1000.17, -0.10, -206.17 | None | active=sr_idle1; on_info={+aes_desant_go} sr_idle2 | 0x2c87a7 |
| aes_space_restrictor_map_spot | 871.22, 0.00, -39.63 | 1115 |  | 0x2c92fe |
| aes_space_restrictor_map_spot_0000 | 726.42, -0.10, -41.75 | 1116 |  | 0x2c93bb |
| aes_space_restrictor_map_spot_0001 | 630.57, -0.10, -42.49 | 1117 |  | 0x2c947d |
| aes_space_restrictor_weather | 1042.19, 0.00, -146.25 | None | cfg=scripts\aes\aes_vybros_weather_restr.ltx | 0x2c953f |
| aes_space_restrictor_sound_0053 | 1060.37, -0.04, -154.16 | None | active=sr_idle1; on_info={+aes_timer_5000} sr_sound_act | 0x2c9631 |
| aes2_space_restrictor_death_0000 | 502.67, 0.00, -76.69 | None | cfg=scripts\aes\aes_deadzone.ltx | 0x2cb66b |
| aes_death_sound_restrictor | 1018.28, -0.10, -199.23 | None | active=sr_idle; on_info={+aes_activate_sound} sr_sound_act | 0x2cb775 |
| aes_desant_go_restrictor | 921.81, -0.10, -204.82 | None | active=sr_idle; on_actor_inside=%+aes_desant_go% nil | 0x2cd1e0 |
| camp_fire_0000 | 384.33, 0.53, -3.47 | None |  | 0x2cd5c0 |
| aes_space_restrictor_death_0001 | 594.11, -2.92, -138.66 | None | cfg=scripts\aes\aes_deadzone_1.ltx | 0x2ce610 |
| aes_space_restrictor_death_0000 | 181.19, -2.92, -139.42 | None | active=sr_aes_deadzone | 0x2ce71b |
| aes_space_restrictor_btr_ambush_0000 | 403.02, 0.00, -69.85 | None | active=sr_idle1; on_actor_inside=%+aes_actor_btr_ambush% | 0x2ce865 |
| restr_tel_chs1_1 | 930.73, 4.18, -199.13 | None | cfg=scripts\volazar\vol_restr\chs1\restr_tel_chs1_1.ltx | 0x2d0879 |
| aes1_zalocation_restrictor_00 | 821.84, -0.00, -344.71 | None | cfg=scripts\aes\aes1_zalocation_restrictor.ltx | 0x2d2670 |
| aes1_zalocation_restrictor_01 | 876.57, -7.92, -268.85 | None | cfg=scripts\aes\aes1_zalocation_restrictor.ltx | 0x2d2765 |
| aes1_zalocation_restrictor_02 | 930.46, -1.41, -300.12 | None | cfg=scripts\aes\aes1_zalocation_restrictor.ltx | 0x2d285a |
| aes1_zalocation_restrictor_03 | 950.01, -7.92, -256.23 | None | cfg=scripts\aes\aes1_zalocation_restrictor.ltx | 0x2d294f |
| aes_actor_road_restrictor | 919.54, -0.10, -379.53 | None | cfg=scripts\aes\aes_actor_road_restrictor.ltx | 0x2d2a44 |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
| spawn_restrictor.sarco_monolith_zasada_delete_sr@1401 space_restrictor | 376.09, -0.00, 33.48 | 2384/162117 | scripts/spawn_restrictor.script:1401 |
