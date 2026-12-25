# l12_stancia_2

Статическая карта, не инструкция телепорта. Координаты — authored center; проходимость и условия проверяются обычной игрой.

## Переходы

| Переход / packet | Центр XYZ | Цель graph / заявленное имя | Story ID | Silent |
|---|---|---|---:|---|
| chaes2_chaes_level_changer 0x2d7645 | -41.984, -0.026, 55.605 | l12_stancia (L12_Stancia) / -43.592, -0.100, -71.053 | 97102 | False |
| exit_to_pripyat_from_st2 0x2d7764 | 555.294, 150.606, 201.863 | l11_pripyat (L11_Pripyat) / 96.730, 0.730, 188.710 | 6000 | True |
| exit_to_control_monolith_01 0x2f075a | 9.499, 3.578, 65.028 | l12u_control_monolith (l12u_control_monolith) / 36.417, -34.998, 19.187 | None | False |

## Задачи с привязкой / подсказкой

| Задача | ID | Основание | Источник |
|---|---|---|---|
| Наблюдательная позиция | kluk_ch2 | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1726 |

## NPC: реальные места из all.spawn

| NPC / profile | XYZ | story ID | Packet |
|---|---|---:|---|
| chees2_trup_vzruv_beter1 / chees2_trup_vzruv_beter1 / generators_monolit4_krusha | 298.67, -0.00, 224.53 | None | 0x2d2c85 |
| chees2_trup_vzruv_beter2 / chees2_trup_vzruv_beter2 / generators_monolit14_perimetr3 | 299.56, -0.10, 232.43 | None | 0x2d2e26 |
| chees2_trup_vzruv_beter3 / chees2_trup_vzruv_beter3 / chaes2_mono_fugas | 297.67, -0.00, 220.28 | None | 0x2d2fc8 |
| chees2_trup_vzruv_beter4 / chees2_trup_vzruv_beter4 / chaes2_mono_fugas | 301.82, -0.00, 234.49 | None | 0x2d3160 |
| chees2_gorit_vzruv_beter5 / chees2_gorit_vzruv_beter5 / chaes2_mono_fugas | 299.20, -0.10, 227.33 | None | 0x2d32f8 |
| chees2_gorit_vzruv_beter6 / chees2_gorit_vzruv_beter6 / generators_monolit4_krusha | 299.20, -0.10, 227.33 | None | 0x2d350c |
| Клык / kluk_chaes2 / kluk_chaes2 | 505.26, -0.00, 212.44 | None | 0x2d3814 |
| chees2_mono1_za_zdaniem1 / chees2_mono1_za_zdaniem1 / generators_monolit1_vushka1 | 792.73, -0.00, 132.21 | None | 0x2d3bce |
| chees2_mono2_za_zdaniem2 / chees2_mono2_za_zdaniem2 / generators_monolit1_vushka1 | 792.73, -0.00, 132.21 | None | 0x2d3df1 |
| chees2_mono3_pod_truboy1 / chees2_mono3_pod_truboy1 / generators_monolit4_krusha | 809.99, -0.00, 170.46 | None | 0x2d4014 |
| chees2_mono3_krusha1 / chees2_mono3_krusha1 / generators_monolit14_perimetr3 | 866.40, 8.22, 126.43 | None | 0x2d4236 |
| chees2_mono4_krusha2 / chees2_mono4_krusha2 / generators_monolit14_perimetr3 | 873.79, 8.22, 147.32 | None | 0x2d4494 |
| chees2_mono5_krusha_verh / chees2_mono5_krusha_verh / generators_monolit14_perimetr3 | 866.59, 18.05, 120.01 | None | 0x2d46ab |
| chees2_mono6_za_uglom / chees2_mono6_za_uglom / generators_monolit11_chas_vorota | 873.04, -0.10, 89.11 | None | 0x2d48ce |
| chaes2_mono_fugas / chaes2_mono_fugas / chaes2_mono_fugas | 412.00, -0.03, 239.27 | 9992 | 0x2d53f3 |
| Поручик Голицын / trupak_vert_krusha / trupak_vert_krusha | 154.00, 70.87, 112.27 | None | 0x2d5dff |
| trupak_na_2verte / trupak_na_2verte / trupaki_u_vertov | 245.80, 25.24, 159.17 | None | 0x2d5f6c |
| trupak_2vert_s_zapiskoy / trupak_2vert_s_zapiskoy / trupaki_u_vertov | 242.41, 20.60, 152.14 | None | 0x2d60d5 |
| trupak_truba / trupak_truba / trupaki_u_vertov | 558.25, 112.81, 204.70 | None | 0x2d6245 |
| monolit_kran_zad / monolit_kran_zad / aes_Monolit_sniper | 502.68, 59.43, 144.56 | None | 0x2d6864 |
| monolit_kran_kabina / monolit_kran_kabina / aes_Monolit_sniper_gauss | 482.87, 59.44, 146.18 | None | 0x2d6a47 |
| monolit_truba / monolit_truba / rad_monolit_rpg | 420.36, 36.88, 123.53 | None | 0x2d6c39 |
| aes2_stalker_0002 / aes2_stalker_0002 / aes_Monolit_rpg | 148.91, 21.80, 190.67 | None | 0x2d9857 |
| aes2_monolit_stalker_0003 / aes2_monolit_stalker_0003 / aes_Monolit_specnaz | 99.74, 38.51, 141.32 | None | 0x2d9bb0 |
| aes2_monolit_stalker_0000 / aes2_monolit_stalker_0000 / aes_Monolit_specnaz | 117.40, 38.51, 141.73 | None | 0x2d9daa |
| aes2_monolit_stalker_0001 / aes2_monolit_stalker_0001 / aes_Monolit_specnaz | 140.13, 38.51, 141.61 | None | 0x2d9fa4 |
| aes2_stalker_0003 / aes2_stalker_0003 / aes_Monolit_sniper_gauss | 169.63, 26.51, 163.72 | None | 0x2da27c |
| aes2_stalker_0004 / aes2_stalker_0004 / aes_Monolit_sniper_gauss | 47.31, 28.20, 270.12 | None | 0x2da5c8 |
| aes2_stalker_0005 / aes2_stalker_0005 / aes_Monolit_sniper_gauss | 34.37, 28.20, 317.86 | None | 0x2da80e |
| aes2_monolit_stalker_0002 / aes2_monolit_stalker_0002 / aes_Monolit_specnaz | 145.37, 16.76, 292.95 | None | 0x2dac72 |
| aes2_monolit_stalker_0004 / aes2_monolit_stalker_0004 / aes_Monolit_specnaz | 182.82, 21.80, 163.21 | None | 0x2dae95 |
| aes2_monolit_stalker_0005 / aes2_monolit_stalker_0005 / aes_Monolit_specnaz | 204.92, 21.80, 182.66 | None | 0x2db08f |
| aes2_monolit_stalker_0006 / aes2_monolit_stalker_0006 / aes_Monolit_specnaz | 383.82, 15.32, 291.78 | None | 0x2db289 |
| aes2_monolit_stalker_0007 / aes2_monolit_stalker_0007 / aes_Monolit_specnaz | 365.11, 14.60, 294.31 | None | 0x2db561 |
| aes2_monolit_stalker_0008 / aes2_monolit_stalker_0008 / aes_Monolit_specnaz | 12.41, 28.20, 321.15 | None | 0x2db75b |
| aes2_monolit_stalker_0009 / aes2_monolit_stalker_0009 / aes_Monolit_specnaz | 18.79, 28.20, 269.12 | None | 0x2db955 |
| aes2_monolit_stalker_0010 / aes2_monolit_stalker_0010 / aes_Monolit_specnaz | 18.20, 28.19, 291.90 | None | 0x2dbb51 |
| aes2_monolit_stalker_0011 / aes2_monolit_stalker_0011 / aes_Monolit_rpg | 11.30, 28.20, 307.60 | None | 0x2dbe7c |
| aes2_monolit_stalker_0012 / aes2_monolit_stalker_0012 / aes_Monolit_specnaz | 145.16, 16.76, 294.77 | None | 0x2dc09b |
| aes2_monolit_stalker_0013 / aes2_monolit_stalker_0013 / aes_Monolit_rpg | 200.42, 16.76, 344.86 | None | 0x2dc8ff |
| aes2_stalker_0008 / aes2_stalker_0008 / aes_Monolit_sniper_gauss | 172.69, 36.31, 148.17 | None | 0x2dd1cf |
| aes2_monolit_stalker_0015 / aes2_monolit_stalker_0015 / aes_Monolit_rpg | 188.22, 36.31, 148.15 | None | 0x2dd518 |
| aes2_monolit_stalker_0016 / aes2_monolit_stalker_0016 / aes_Monolit_master | 190.15, 70.37, 141.52 | None | 0x2dd948 |
| aes2_monolit_stalker_0018 / aes2_monolit_stalker_0018 / aes_Monolit_rpg | 264.83, 16.76, 419.38 | None | 0x2de3de |
| aes2_monolit_stalker_0017 / aes2_monolit_stalker_0017 / aes2_tank_master | 332.23, 11.81, 110.11 | None | 0x2deb32 |
| aes2_stalker_0010 / aes2_stalker_0010 / aes_Monolit_sniper_gauss | 418.28, 36.88, 122.88 | None | 0x2dee39 |
| aes2_stalker_0011 / aes2_stalker_0011 / aes_Monolit_sniper_gauss | 481.58, 13.13, 202.87 | None | 0x2df134 |
| aes2_monolit_stalker_0019 / aes2_monolit_stalker_0019 / aes_Monolit_master | 444.26, 11.87, 208.98 | None | 0x2df35e |
| aes2_monolit_stalker_0020 / aes2_monolit_stalker_0020 / aes_Monolit_master | 447.66, 11.84, 199.37 | None | 0x2df562 |
| aes2_monolit_stalker_0022 / aes2_monolit_stalker_0022 / aes2_tank_master | 443.22, 11.56, 211.58 | None | 0x2df9a5 |
| aes2_monolit_stalker_0023 / aes2_monolit_stalker_0023 / aes_Monolit_master | 452.89, 10.15, 156.40 | None | 0x2dfbce |
| aes2_monolit_stalker_0024 / aes2_monolit_stalker_0024 / aes2_tank_master | 265.21, 4.50, 393.71 | None | 0x2dfdd2 |
| aes2_monolit_stalker_0025 / aes2_monolit_stalker_0025 / aes_Monolit_master | 243.44, 4.50, 331.85 | None | 0x2dfff7 |
| aes2_monolit_stalker_0027 / aes2_monolit_stalker_0027 / aes_Monolit_master | 570.05, 25.00, 203.58 | None | 0x2e0365 |
| aes2_monolit_stalker_0028 / aes2_monolit_stalker_0028 / aes2_tank_master | 567.53, 25.00, 200.30 | None | 0x2e0595 |
| aes2_monolit_stalker_0030 / aes2_monolit_stalker_0030 / aes_Monolit_master | 412.85, 16.76, 436.09 | None | 0x2e0aac |
| aes2_monolit_stalker_0026 / aes2_monolit_stalker_0026 / aes_Monolit_rpg | 273.29, 4.50, 382.19 | None | 0x2e1596 |
| aes2_monolit_stalker_0032 / aes2_monolit_stalker_0032 / fantoms_specnaz_elite3 | 246.00, 4.50, 332.21 | None | 0x2e2606 |
| aes2_monolit_stalker_0034 / aes2_monolit_stalker_0034 / aes_Monolit_master | 221.97, 50.01, 142.39 | None | 0x2e2c7a |
| aes2_monolit_stalker_0035 / aes2_monolit_stalker_0035 / fantoms_specnaz5 | 248.99, 50.01, 142.26 | None | 0x2e2eaa |
| aes2_monolit_stalker_0036 / aes2_monolit_stalker_0036 / aes_Monolit_master | 237.03, 50.01, 141.66 | None | 0x2e30d6 |
| aes2_monolit_stalker_0038 / aes2_monolit_stalker_0038 / aes_Monolit_master | 256.54, 50.01, 125.43 | None | 0x2e3436 |
| aes2_monolit_stalker_0039 / aes2_monolit_stalker_0039 / aes2_tank_master | 260.24, 50.01, 104.94 | None | 0x2e3666 |
| aes2_monolit_stalker_0042 / aes2_monolit_stalker_0042 / aes_Monolit_master | 502.79, 18.21, 281.78 | None | 0x2e3d7f |
| aes2_monolit_stalker_0043 / aes2_monolit_stalker_0043 / fantoms_specnaz5 | 508.52, 18.21, 268.27 | None | 0x2e3faf |
| aes2_monolit_stalker_0046 / aes2_monolit_stalker_0046 / aes_Monolit_master | 541.76, 18.21, 277.03 | None | 0x2e41db |
| aes2_monolit_stalker_0047 / aes2_monolit_stalker_0047 / fantoms_specnaz_elite3 | 548.81, 18.21, 275.60 | None | 0x2e440b |
| aes2_monolit_stalker_0048 / aes2_monolit_stalker_0048 / aes_Monolit_master | 85.15, 16.76, 304.56 | None | 0x2e7804 |
| aes2_monolit_stalker_0050 / aes2_monolit_stalker_0050 / aes_Monolit_specnaz | 25.08, 28.20, 306.35 | None | 0x2e7d08 |
| aes2_monolit_stalker_0051 / aes2_monolit_stalker_0051 / aes_Monolit_specnaz | 46.13, 28.20, 291.55 | None | 0x2e7f0c |
| aes2_monolit_stalker_0052 / aes2_monolit_stalker_0052 / aes_Monolit_specnaz | 204.75, 21.80, 156.55 | None | 0x2e8110 |
| aes2_monolit_stalker_0053 / aes2_monolit_stalker_0053 / aes_Monolit_specnaz | 196.30, 21.80, 156.26 | None | 0x2e8314 |
| aes2_stalker_0030 / aes2_stalker_0030 / aes_Monolit_sniper_gauss | 863.15, 17.91, 122.09 | None | 0x2e85f6 |
| aes2_stalker_0032 / aes2_stalker_0032 / aes_Monolit_rpg | 900.22, 18.05, 121.40 | None | 0x2e8875 |
| aes2_monolit_stalker_0054 / aes2_monolit_stalker_0054 / aes_Monolit_master | 899.38, 8.22, 202.17 | None | 0x2e8c1c |
| aes2_monolit_stalker_0055 / aes2_monolit_stalker_0055 / aes_Monolit_master | 867.12, 8.22, 208.03 | None | 0x2e8e4f |
| aes2_monolit_stalker_0056 / aes2_monolit_stalker_0056 / aes2_tank_master | 878.29, 8.22, 191.96 | None | 0x2e9082 |
| aes2_monolit_stalker_0062 / aes2_monolit_stalker_0062 / aes_Monolit_master | 888.12, 8.22, 149.03 | None | 0x2e987a |
| aes2_monolit_stalker_0063 / aes2_monolit_stalker_0063 / aes_Monolit_master | 903.26, 8.22, 151.04 | None | 0x2e9b02 |
| aes2_monolit_stalker_0064 / aes2_monolit_stalker_0064 / fantoms_specnaz_elite3 | 871.84, 11.17, 125.97 | None | 0x2ea071 |
| aes2_monolit_stalker_0065 / aes2_monolit_stalker_0065 / aes_Monolit_master | 891.35, 10.67, 125.36 | None | 0x2ea2fc |
| aes2_monolit_stalker_0066 / aes2_monolit_stalker_0066 / aes_Monolit_master | 909.62, 8.22, 131.68 | None | 0x2ea586 |
| aes2_monolit_stalker_0067 / aes2_monolit_stalker_0067 / fantoms_specnaz_elite1 | 861.50, 8.22, 182.81 | None | 0x2ea810 |
| aes2_monolit_stalker_0068 / aes2_monolit_stalker_0068 / aes_Monolit_master | 873.94, 12.13, 175.33 | None | 0x2eaa96 |
| aes2_monolit_stalker_0069 / aes2_monolit_stalker_0069 / aes2_tank_master | 895.74, 12.77, 176.36 | None | 0x2ead20 |
| aes2_stalker_0035 / aes2_stalker_0035 / aes_Monolit_sniper_gauss | 910.17, 18.05, 110.73 | None | 0x2eb201 |
| aes2_stalker_0036 / aes2_stalker_0036 / aes_Monolit_rpg | 898.45, 12.77, 172.24 | None | 0x2eb47d |
| aes2_monolit_stalker_0070 / aes2_monolit_stalker_0070 / aes_Monolit_master | 731.71, 23.13, 98.37 | None | 0x2eb9ce |
| aes2_monolit_stalker_0071 / aes2_monolit_stalker_0071 / aes_Monolit_master | 747.55, 23.13, 98.28 | None | 0x2ebbfd |
| aes2_monolit_stalker_0073 / aes2_monolit_stalker_0073 / aes_Monolit_master | 760.05, 19.23, 102.09 | None | 0x2ebf5d |
| aes2_monolit_stalker_0074 / aes2_monolit_stalker_0074 / aes_Monolit_master | 747.41, 19.23, 88.78 | None | 0x2ec32f |
| aes2_monolit_stalker_0075 / aes2_monolit_stalker_0075 / fantoms_specnaz2 | 744.33, 19.23, 122.40 | None | 0x2ec55e |
| aes2_monolit_stalker_0078 / aes2_monolit_stalker_0078 / aes_Monolit_master | 732.95, 19.23, 97.17 | None | 0x2ec926 |
| aes2_stalker_0037 / aes2_stalker_0037 / aes_Monolit_rpg | 150.60, 21.80, 190.62 | None | 0x2ece87 |
| aes2_stalker_0038 / aes2_stalker_0038 / aes_Monolit_rpg | 160.18, 21.80, 190.66 | None | 0x2ed12c |
| aes2_stalker_0039 / aes2_stalker_0039 / aes_Monolit_sniper_gauss | 503.52, 59.44, 145.53 | None | 0x2efe7e |
| aes2_stalker_0040 / aes2_stalker_0040 / aes_Monolit_sniper_gauss | 210.50, 21.80, 189.00 | None | 0x2f00b4 |
| aes2_stalker_0041 / aes2_stalker_0041 / aes_Monolit_sniper_gauss | 363.28, 14.60, 325.44 | None | 0x2f02ff |
| aes2_monolit_stalker_0049 / aes2_monolit_stalker_0049 / aes_Monolit_master | 184.44, 70.37, 122.90 | None | 0x2f052c |
| aes2_monolit_stalker_0029 / aes2_monolit_stalker_0029 / aes_Monolit_master | 15.89, 4.73, 127.30 | None | 0x2f230d |
| aes2_monolit_stalker_0044 / aes2_monolit_stalker_0044 / aes_Monolit_master | 43.58, 5.00, 126.63 | None | 0x2f264a |
| aes2_monolit_stalker_0045 / aes2_monolit_stalker_0045 / aes_Monolit_master | 28.73, 4.98, 100.32 | None | 0x2f2985 |
| aes2_stalker / aes2_stalker / aes_Monolit_master | 78.87, 17.60, 71.15 | None | 0x2f2ca7 |
| aes2_monolit_stalker_0014 / aes2_monolit_stalker_0014 / aes_Monolit_master | 893.92, 15.10, 105.53 | None | 0x2f6ab4 |
| aes2_monolit_stalker_0021 / aes2_monolit_stalker_0021 / aes_Monolit_master | 892.48, 15.10, 105.55 | None | 0x2f6d44 |
| aes2_monolit_stalker_0031 / aes2_monolit_stalker_0031 / aes_Monolit_master | 895.27, 15.10, 105.57 | None | 0x2f6fd4 |
| aes2_monolit_stalker_0033 / aes2_monolit_stalker_0033 / aes_Monolit_master | 876.32, 15.10, 105.35 | None | 0x2f7264 |
| aes2_monolit_stalker_0037 / aes2_monolit_stalker_0037 / aes_Monolit_master | 877.82, 15.10, 105.33 | None | 0x2f74f4 |
| aes2_monolit_stalker_0040 / aes2_monolit_stalker_0040 / aes_Monolit_master | 879.13, 15.10, 105.31 | None | 0x2f7784 |

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|
| reakshon_vzruv_sms_restrictor | 330.86, -0.00, 235.31 | None | active=sr_idle; on_info={+mono_ogon_spawn} sr_idle@time | 0x2d2b34 |
| mesto_gg_na_chaes2_restrictor | 815.51, -0.02, 139.21 | None | active=sr_idle; on_actor_inside={+kluk_chaes2_bazar_start} nil %+kluk_chaes2_bazar_done =arhara_dialog.mesto_gg_na_chaes2_sms% | 0x2d3a7d |
| kluk_pogib_restrictor | 861.31, 18.41, 123.00 | None | active=sr_idle; on_info={+nas_obmanuli} sr_idle@time | 0x2d4c33 |
| kluk_btr_restrictor | 520.90, -0.10, 211.75 | None | cfg=scripts\aes2\aes2_kluk_btr_restrictor.ltx | 0x2d4fef |
| chaes2_musik_restrictor | 344.66, -0.10, 228.81 | None | active=sr_idle; on_actor_inside={+beter_kluk_spawn} sr_idle@shooting | 0x2d55f1 |
| chaes_spawn_vse_restrictor | 198.35, 73.28, 113.97 | None | active=sr_idle; on_actor_inside={+voronin_samopisez_start} nil %+chaes_spawn_vse =arhara_dialog.spawn_chaes_pilot_zapiska% | 0x2d58b0 |
| teleport_1_arhara_spawn_restrictor | 244.67, 24.35, 167.00 | None | active=sr_idle; on_actor_inside={+chaes_spawn_vse} nil %=arhara_dialog.spawn_teleport_1_chaes2% | 0x2d63aa |
| teleport_3_arhara_spawn_restrictor | 550.28, 112.81, 201.20 | None | active=sr_idle; on_actor_inside=nil %=arhara_dialog.spawn_teleport_3_chaes2% | 0x2d64e1 |
| mono_chaes2_truba_1_restrictor | 554.21, 80.10, 197.25 | None | active=sr_idle; on_actor_inside=nil %=arhara_dialog.spawn_teleport_2_chaes2 =arhara_dialog.mono_chaes2_truba_1% | 0x2d6605 |
| mono_chaes2_truba_2_restrictor | 555.30, 112.81, 206.52 | None | active=sr_idle; on_actor_inside=nil %=arhara_dialog.mono_chaes2_truba_2% | 0x2d6748 |
| mono_kabina_truba_spawn_restrictor | 577.62, 93.09, 178.01 | None | active=sr_idle; on_actor_inside=nil %+spawn_mono_kabina_truba% | 0x2d6e10 |
| chaes2_kluk_sms_restrictor | 190.49, 81.43, 104.39 | None | cfg=scripts\aes2\chaes2_kluk_sms_restrictor.ltx | 0x2d6f26 |
| aes2_teleport_0002 | 190.05, 70.37, 121.40 | None | active=sr_teleport | 0x2d8e13 |
| aes2_teleport_0003 | 279.46, 16.82, 69.67 | None | active=sr_teleport | 0x2d8f3f |
| aes2_teleport_0004 | 204.97, 16.76, 349.96 | None | active=sr_teleport | 0x2d906b |
| aes2_teleport_0005 | 405.95, 28.49, 130.47 | None | active=sr_teleport | 0x2d9197 |
| aes2_teleport_0006 | 243.25, 4.50, 282.05 | None | active=sr_teleport | 0x2d92c3 |
| aes2_teleport_0009 | 581.30, 9.09, 172.00 | None | active=sr_teleport | 0x2d93ef |
| aes2_teleport_0010 | 561.21, 25.00, 202.03 | None | active=sr_teleport | 0x2d951d |
| aes2_teleport_0011 | 394.82, 16.76, 436.67 | None | active=sr_teleport | 0x2d964b |
| aes2_space_restrictor_roof0000 | 178.44, 18.71, 171.22 | None |  | 0x2d9779 |
| aes2_space_restrictor_roof0001 | 126.54, 39.11, 143.30 | None |  | 0x2d9ad2 |
| aes2_space_restrictor_roof0002 | 174.32, 26.52, 164.89 | None |  | 0x2da19e |
| aes2_space_restrictor_ambush_0001 | 191.10, 17.44, 196.14 | None | active=sr_idle1; on_actor_inside=%+aes2_sniper_ambush1% | 0x2da499 |
| aes2_space_restrictor_roof0003 | 27.68, 28.20, 283.07 | None |  | 0x2daa54 |
| aes2_space_restrictor_roof0004 | 159.37, 16.76, 295.28 | None |  | 0x2dab32 |
| aes2_space_restrictor_roof0005 | 375.51, 11.28, 305.76 | None |  | 0x2db483 |
| aes2_space_restrictor_ambush_0000 | 182.37, 16.76, 220.54 | None | active=sr_idle1; on_actor_inside=%+aes2_sniper_ambush3% | 0x2dbd4d |
| aes2_space_restrictor_ambush_0002 | 113.46, 16.76, 298.84 | None | active=sr_idle1; on_actor_inside=%+aes2_sniper_ambush2 +aes2_monolit_teleport2% | 0x2dc2c0 |
| aes2_space_restrictor_roof0007 | 67.69, 40.50, 130.58 | None |  | 0x2dc407 |
| aes2_space_restrictor_death_0000 | 500.00, -4.40, 65.04 | None |  | 0x2dc741 |
| aes2_space_restrictor_roof0008 | 191.07, 12.49, 332.84 | None |  | 0x2dc821 |
| aes2_space_restrictor_ambush_0003 | 288.37, 16.82, 72.18 | None | active=sr_idle1; on_actor_inside=%+aes2_rpg_ambush1% | 0x2dcb21 |
| aes2_space_restrictor_roof0009 | 331.47, 9.68, 105.05 | None |  | 0x2dcc4d |
| aes2_space_restrictor_ambush_0004 | 169.72, 70.37, 131.83 | None | active=sr_idle1; on_actor_inside=%+aes2_rpg_ambush2% | 0x2dcd2b |
| aes2_space_restrictor_roof0010 | 405.36, 34.66, 103.31 | None |  | 0x2dce57 |
| aes2_space_restrictor_roof0011 | 93.84, 50.30, 97.05 | None |  | 0x2dcf35 |
| aes2_space_restrictor_roof0012 | 172.09, 35.01, 146.11 | None |  | 0x2dd013 |
| aes2_space_restrictor_roof0013 | 189.22, 36.06, 145.04 | None |  | 0x2dd0f1 |
| aes2_space_restrictor_ambush_0005 | 194.58, 21.80, 177.84 | None | active=sr_idle1; on_actor_inside=%+aes2_rpg_ambush3% | 0x2dd3ec |
| aes2_space_restrictor_ambush_0006 | 123.20, 63.25, 125.83 | None | active=sr_idle1; on_actor_inside=%+aes2_monolit_ambush1% | 0x2dd73a |
| aes2_space_restrictor_roof0014 | 180.39, 79.28, 131.27 | None |  | 0x2dd86a |
| aes2_space_restrictor_roof0016 | 285.91, 12.05, 71.94 | None |  | 0x2ddb76 |
| aes2_space_restrictor_ambush_0007 | 401.50, 36.88, 105.62 | None | active=sr_idle1; on_actor_inside=%+aes2_rpg_ambush4% | 0x2de1d4 |
| aes2_space_restrictor_roof0017 | 252.46, 14.28, 406.11 | None |  | 0x2de300 |
| aes2_space_restrictor_roof0018 | 273.41, 5.44, 407.49 | None |  | 0x2de600 |
| aes2_space_restrictor_eartquake | -37.12, -0.00, 213.38 | None | active=sr_idle1; on_timer=30000 \| %=aes_earthshake% sr_idle2 | 0x2de8c8 |
| aes2_space_restrictor_ambush_0008 | 249.48, 19.35, 403.06 | None | active=sr_idle1; on_actor_inside=%+aes2_monolit_ambush2% | 0x2dea02 |
| aes2_space_restrictor_roof0019 | 426.92, 42.34, 119.05 | None |  | 0x2ded5b |
| aes2_space_restrictor_roof0020 | 442.51, 14.10, 204.83 | None |  | 0x2df056 |
| aes2_space_restrictor_roof0021 | 436.87, 9.29, 159.42 | None |  | 0x2df766 |
| aes2_space_restrictor_ambush_0009 | 450.84, 9.84, 169.89 | None | active=sr_idle1; on_actor_inside=%+aes2_monolit_ambush3% | 0x2df875 |
| aes2_space_restrictor_ambush_0010 | 467.72, 9.64, 177.10 | None | active=sr_idle1; on_actor_inside=%+aes2_monolit_ambush4 +aes2_snork_wall1% | 0x2e0223 |
| aes2_space_restrictor_roof0022 | 569.81, 34.46, 168.69 | None |  | 0x2e07c0 |
| aes2_space_restrictor_ambush_0011 | 577.64, 9.36, 164.74 | None | active=sr_idle1; on_actor_inside=%+aes2_monolit_ambush5% | 0x2e089e |
| aes2_space_restrictor_roof0023 | 577.91, 30.52, 127.72 | None |  | 0x2e09ce |
| aes2_space_restrictor_roof0024 | 417.28, 12.42, 436.69 | None |  | 0x2e0cdc |
| aes2_teleport_0012 | 290.39, 3.74, 93.38 | None | active=sr_teleport | 0x2e0dba |
| aes2_space_restrictor_trader | -247.05, -18.78, -134.40 | None | cfg=scripts\aes2\aes2_restrictor_trader1.ltx | 0x2e21e8 |
| aes2_teleport_trader | -247.11, -18.78, -134.50 | None | cfg=scripts\aes2\aes2_restrictor_trader2.ltx | 0x2e22fa |
| aes2_teleport_0014 | 595.42, 16.74, 158.23 | None | active=sr_teleport | 0x2e2404 |
| aes2_space_restrictor_yard | 26.61, 0.76, 150.74 | None |  | 0x2e288f |
| aes2_space_restrictor_ambush_0013 | 414.62, 17.82, 436.70 | None | active=sr_idle1; on_actor_inside=%+aes2_monolit_ambush6% | 0x2e2a3b |
| aes2_space_restrictor_roof0025 | 258.25, 50.01, 105.80 | None |  | 0x2e2b6b |
| aes2_space_restrictor_ambush_0014 | 232.27, 50.01, 137.96 | None | active=sr_idle1; on_actor_inside=%+aes2_monolit_ambush7% | 0x2e3306 |
| aes2_space_restrictor_roof0026 | 519.51, 29.61, 290.25 | None |  | 0x2e3891 |
| aes2_space_restrictor_roof0027 | 534.32, 18.91, 279.54 | None |  | 0x2e396f |
| aes2_space_restrictor_ambush_0015 | 258.07, 50.01, 102.66 | None | active=sr_idle1; on_actor_inside=%+aes2_monolit_ambush8% | 0x2e3a4d |
| aes2_space_restrictor_ambush_0016 | 517.09, 19.16, 273.57 | None | active=sr_idle1; on_actor_inside=%+aes2_monolit_ambush9% | 0x2e3c4f |
| aes2_teleport_0016 | 258.12, 50.01, 78.78 | None | active=sr_teleport | 0x2e7238 |
| aes2_teleport_0015 | 567.44, 18.21, 280.10 | None | active=sr_teleport | 0x2e7366 |
| aes2_space_restrictor_particle_0000 | -69.67, 0.11, 58.74 | None | active=sr_idle1; on_info={+aes2_monolit_teleport1} sr_particle | 0x2e749e |
| aes2_space_restrictor_particle_0001 | -69.63, 0.10, 60.76 | None | active=sr_idle1; on_info={+aes2_monolit_teleport2} sr_particle | 0x2e7651 |
| aes2_space_restrictor_ambush_0017 | 272.77, 4.50, 332.27 | None | active=sr_idle1; on_actor_inside=%+aes2_monolit_teleport1% | 0x2e7a8c |
| aes2_space_restrictor_zombies | -58.57, 0.02, 59.04 | None | active=sr_idle1; on_timer=3000 \| %=aes_zombie_hit1% sr_idle2 | 0x2e7bbe |
| aes2_space_restrictor_roof0028 | 886.28, 9.94, 174.87 | None |  | 0x2e8518 |
| aes2_space_restrictor_ambush_0012 | 752.19, 22.17, 93.68 | None | active=sr_idle1; on_actor_inside=%+aes2_monolit_ambush10% | 0x2e8aeb |
| aes2_space_restrictor_ambush_0018 | 886.07, 8.22, 209.28 | None | active=sr_idle1; on_actor_inside=%+aes2_monolit_teleport4% | 0x2e92b0 |
| aes2_space_restrictor_particle_0003 | -69.51, 0.07, 66.60 | None | active=sr_idle1; on_info={+aes2_monolit_teleport4} sr_particle | 0x2e93e2 |
| aes2_space_restrictor_ambush_0019 | 886.08, 8.22, 181.01 | None | active=sr_idle1; on_actor_inside=%+aes2_monolit_teleport5% | 0x2e9595 |
| aes2_space_restrictor_particle_0004 | -69.41, 0.05, 69.24 | None | active=sr_idle1; on_info={+aes2_monolit_teleport5} sr_particle | 0x2e96c7 |
| aes2_space_restrictor_ambush_0020 | 886.08, 8.18, 154.71 | None | active=sr_idle1; on_actor_inside=%+aes2_monolit_teleport6% | 0x2e9d8c |
| aes2_space_restrictor_particle_0005 | -69.20, 0.03, 71.63 | None | active=sr_idle1; on_info={+aes2_monolit_teleport6} sr_particle | 0x2e9ebe |
| aes2_space_restrictor_ambush_0021 | 886.08, 8.18, 167.81 | None | active=sr_idle1; on_actor_inside=%+aes2_sniper_ready1% | 0x2eafa5 |
| aes2_space_restrictor_ambush_0022 | 886.88, 11.14, 128.46 | None | active=sr_idle1; on_actor_inside=%+aes2_sniper_ready2% | 0x2eb0d3 |
| aes2_teleport_0018 | 752.38, 22.17, 93.38 | None | active=sr_teleport | 0x2eb6f0 |
| aes2_space_restrictor_roof0029 | 739.37, 22.38, 99.59 | None |  | 0x2eb8f0 |
| aes2_space_restrictor_ambush_0023 | 719.01, 19.23, 87.96 | None | active=sr_idle1; on_actor_inside=%+aes2_monolit_roof29_1% | 0x2ebe2c |
| aes2_space_restrictor_ambush_0024 | 731.27, 21.64, 105.98 | None | active=sr_idle1; on_actor_inside=%+aes2_monolit_roof29_2% | 0x2ec18c |
| aes2_space_restrictor_ambush_0025 | 746.44, 19.23, 102.05 | None | active=sr_idle1; on_actor_inside=%+aes2_monolit_roof29_3% | 0x2ec783 |
| aes2_teleport_0020 | 884.28, 15.10, 97.20 | None | active=sr_teleport | 0x2ecc27 |
| aes2_space_restrictor_ambush_0026 | 92.47, 50.27, 124.29 | None | active=sr_idle1; on_actor_inside=%+aes2_monolit_ambush_rpg1% | 0x2ecd53 |
| aes2_space_restrictor_ambush_0027 | 873.17, 13.14, 272.30 | None | active=sr_idle1; on_actor_inside=%+aes2_snork_jumper1% | 0x2edc78 |
| aes2_space_restrictor_ambush_0028 | 884.06, 13.17, 271.87 | None | active=sr_idle1; on_actor_inside=%+aes2_snork_jumper2% | 0x2ee027 |
| aes2_space_restrictor_ambush_0029 | 895.68, 13.17, 271.94 | None | active=sr_idle1; on_actor_inside=%+aes2_snork_jumper3% | 0x2ee657 |
| aes2_space_restrictor_ambush_0030 | 907.49, 13.17, 271.94 | None | active=sr_idle1; on_actor_inside=%+aes2_snork_jumper4% | 0x2eef08 |
| aes2_space_restrictor_death_0001 | 129.06, 41.33, 105.85 | None |  | 0x2ef036 |
| aes2_space_restrictor_ambush_0031 | 401.34, 14.89, 203.61 | None | active=sr_idle1; on_actor_inside=%+aes2_snork_ambush1% | 0x2ef116 |
| aes2_space_restrictor_ambush_0033 | 308.54, 12.35, 104.30 | None | active=sr_idle1; on_actor_inside=%+aes2_snork_ambush3% | 0x2efaf2 |
| aes2_teleport_0000 | 3.87, 28.20, 265.22 | None | active=sr_teleport | 0x2f0b4b |
| warlab_pointer | 992.93, 0.00, 364.46 | 1400 |  | 0x2f0c77 |
| aes2_space_restrictor | 770.93, -0.07, 93.10 | None |  | 0x2f0d25 |
| aes2_space_restrictor_death_0002 | 133.85, 37.25, 133.72 | None |  | 0x2f0dda |
| aes2_space_restrictor_death_0003 | 210.94, 71.37, 118.78 | None |  | 0x2f0eba |
| aes2_teleport_0019 | 243.25, 4.50, 255.45 | None | active=sr_teleport | 0x2f12e9 |
| aes2_teleport_0021 | 371.48, 4.50, 69.04 | None | active=sr_teleport | 0x2f1420 |
| aes2_teleport_0022 | 265.64, 8.24, 191.53 | None | active=sr_teleport | 0x2f1557 |
| aes2_teleport_0023 | 44.31, 38.38, 328.34 | None | active=sr_teleport | 0x2f1904 |
| aes2_teleport_0024 | 26.80, 4.78, 133.05 | None | active=sr_teleport | 0x2f1ef3 |
| aes2_space_restrictor_first_ambush | 16.77, 2.57, 116.50 | None | active=sr_idle1; on_actor_inside=%+aes2_snork_attack% | 0x2f202d |
| aes2_space_restrictor_particle_0002 | -69.16, 0.01, 74.64 | None | active=sr_idle1; on_info={+aes2_snork_attack} sr_particle | 0x2f215b |
| aes2_teleport_0001 | 267.78, 16.76, 424.57 | None | active=sr_teleport | 0x2f2e8c |
| aes2_space_restrictor_death_0004 | -19.73, 5.37, 76.67 | None |  | 0x2f308a |
| aes2_space_restrictor_death_0005 | 109.22, 6.32, 200.24 | None |  | 0x2f316a |
| aes2_teleport_0007 | 54.15, 6.73, 184.71 | None | active=sr_teleport | 0x2f331c |
| aes2_space_restrictor_0000 | 554.52, 150.61, 201.01 | None | active=sr_idle; on_actor_inside=nil %=aes_final_movie% | 0x2f3442 |
| aes2_teleport_0008 | 62.93, 16.76, 307.79 | None | active=sr_teleport | 0x2f5b3e |
| aes2_space_restrictor_ambush_0032 | 886.28, 17.03, 121.34 | None | active=sr_idle1; on_actor_inside=%+aes2_monolit_teleport_final_1% | 0x2f7a14 |
| aes2_space_restrictor_particle_final | 893.29, 15.10, 98.82 | None | active=sr_idle1; on_info={+aes2_monolit_teleport_final_1} sr_particle | 0x2f7b4d |
| aes2_space_restrictor_particle_final_0000 | 895.69, 15.10, 98.82 | None | active=sr_idle1; on_info={+aes2_monolit_teleport_final_1} sr_particle | 0x2f7d13 |
| aes2_final_roof_restr | 886.20, 15.10, 108.79 | None |  | 0x2f7ede |
| camp_fire_0005 | 567.80, 18.74, 270.54 | None |  | 0x2f8624 |
| camp_fire_0008 | 575.19, 18.74, 274.59 | None |  | 0x2f88bd |
| camp_fire_0009 | 577.10, 18.74, 283.14 | None |  | 0x2f8b56 |
| camp_fire_0010 | 569.98, 18.74, 290.72 | None |  | 0x2f8def |
| camp_fire_0011 | 561.29, 18.74, 288.93 | None |  | 0x2f9088 |
| camp_fire_0012 | 557.03, 18.74, 281.25 | None |  | 0x2f9321 |
| camp_fire_0013 | 560.01, 18.74, 274.11 | None |  | 0x2f95ba |
| camp_fire_0001 | 10.54, 28.73, 271.64 | None |  | 0x2f9853 |
| camp_fire_0000 | 42.06, 5.57, 186.22 | None |  | 0x2f9aec |
| camp_fire_0002 | 14.94, 5.00, 159.32 | None |  | 0x2f9d85 |
| camp_fire_0003 | 47.44, 5.35, 132.15 | None |  | 0x2fa01e |
| camp_fire_0004 | 10.13, 5.11, 195.11 | None |  | 0x2fa2b7 |
| camp_fire_0006 | 31.94, 5.46, 126.65 | None |  | 0x2fa550 |
| camp_fire_0007 | 17.04, 5.41, 106.90 | None |  | 0x2fa7e9 |
| aes2_space_restrictor_0001 | 2.81, 5.40, 65.16 | None | active=sr_idle; on_actor_inside=nil %=enable_ui% | 0x2fa8b7 |
| restr_tel_chs_1 | -35.65, 8.14, 472.62 | None | cfg=scripts\volazar\vol_restr\chs\restr_tel_chs_1.ltx | 0x2fa9b7 |
| aes2_krysha_kill_restrictor | 210.38, 79.39, 120.04 | None | cfg=scripts\aes2\aes2_krysha_kill_restrictor.ltx | 0x2fb6ae |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
