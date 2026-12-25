# dead_city

Статическая карта, не инструкция телепорта. Координаты — authored center; проходимость и условия проверяются обычной игрой.

## Переходы

| Переход / packet | Центр XYZ | Цель graph / заявленное имя | Story ID | Silent |
|---|---|---|---:|---|
| dcity_to_limansk 0x51881 | -248.876, -0.143, 311.989 | limansk (limansk) / -34.400, 1.505, -325.983 | 97109 | False |
| dead_city_to_atp 0x5198c | 145.792, 1.081, -138.935 | atp_for_test22 (atp_for_test22) / -231.590, 3.400, -3.360 | 97110 | False |
| dead_city_to_newrostok 0x51a9a | -263.788, 4.035, -143.533 | l08_yantar (l08_yantar) / -23.663, 0.396, -0.028 | 97111 | False |
| dcity_to_zaton 0x5cfb0 | -150.985, -1.824, 43.229 | l61u_d6 (l61u_d6) / -408.460, -43.060, -134.230 | 97113 | False |

## Задачи с привязкой / подсказкой

| Задача | ID | Основание | Источник |
|---|---|---|---|
| Журналистское расследование | journalist_investigation | explicit authored target or giver | configs/gameplay/tasks_oksana579.xml:697 |
| Ограбление бандитов | starsh_say | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:2063 |
| Освобождение | spasty_doka | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:2136 |

## NPC: реальные места из all.spawn

| NPC / profile | XYZ | story ID | Packet |
|---|---|---:|---|
| Злобный / dead_city_zlobnuy / dead_city_zlobnuy | -228.49, -2.09, 288.24 | None | 0x45f34 |
| dcity_last_vhod_1 / dcity_last_vhod_1 / dcity_last_vhod_1 | -222.71, -2.18, 287.56 | None | 0x460ed |
| dcity_last_vhod_2 / dcity_last_vhod_2 / dcity_last_vhod_2 | -228.33, -2.02, 275.66 | None | 0x4628b |
| dcity_last_vhod_3 / dcity_last_vhod_3 / dcity_last_vhod_3 | -242.37, -1.47, 304.05 | None | 0x46429 |
| dcity_last_vhod_4 / dcity_last_vhod_4 / dcity_last_vhod_4 | -241.73, -1.73, 301.74 | None | 0x465c7 |
| Саня Тюменский / city_starshoy / city_starshoy | 262.48, -2.33, 36.98 | 19048 | 0x46765 |
| dcity_neytral1 / dcity_neytral1 / sim_dcity_stalk_novice | 270.41, -3.05, 57.34 | None | 0x46bc6 |
| dcity_neytral2 / dcity_neytral2 / sim_dcity_stalk_regular | 248.57, -2.28, 76.33 | None | 0x46d40 |
| dcity_neytral3 / dcity_neytral3 / sim_dcity_stalk_veteran | 272.32, -2.06, 35.29 | None | 0x46ebb |
| dcity_neytral4 / dcity_neytral4 / sim_dcity_stalk_veteran | 253.20, -2.67, 74.97 | None | 0x47036 |
| dcity_neytral5 / dcity_neytral5 / sim_dcity_stalk_master | 248.65, -2.74, 51.01 | None | 0x471b1 |
| Парфюмер / dcity_parfumer / dcity_parfumer | 55.45, -8.50, 192.66 | None | 0x4815f |
| Тёма Ликвидатор / city_tema_likvidator / city_tema_likvidator | -264.44, 8.90, -62.28 | None | 0x488bd |
| Хаммер / dcity_dozor_stalk / dcity_dozor_stalk | -264.44, 8.90, -62.28 | None | 0x48a8a |
| pregulag_bandit1 / pregulag_bandit1 / atp_ataker_bandit1 | -309.75, 7.32, 22.84 | None | 0x48c30 |
| pregulag_bandit2 / pregulag_bandit2 / atp_ataker_bandit6 | -345.31, 9.85, 103.45 | None | 0x48df9 |
| pregulag_bandit3 / pregulag_bandit3 / atp_ataker_bandit7 | -307.16, 9.51, 79.78 | None | 0x48fa1 |
| pregulag_bandit4 / pregulag_bandit4 / atp_ataker_bandit12 | -307.19, 9.78, 119.72 | None | 0x49175 |
| pregulag_bandit5 / pregulag_bandit5 / atp_ataker_bandit15 | -307.71, 9.55, 45.70 | None | 0x4931e |
| pregulag_bandit6 / pregulag_bandit6 / atp_ataker_bandit2 | -307.43, 9.52, 45.64 | None | 0x494c7 |
| pregulag_bandit_naemnik1 / pregulag_bandit_naemnik1 / garbage_naemnik3_grup1 | -303.26, 8.67, 43.04 | None | 0x4967f |
| pregulag_bandit_naemnik2 / pregulag_bandit_naemnik2 / garbage_naemnik5_grup1 | -303.26, 8.67, 43.04 | None | 0x4983b |
| Норман / dcity_kontrol_stalk / dcity_kontrol_stalk | -58.91, -4.35, -274.08 | None | 0x4b5e6 |
| dcity_kontr_last1 / dcity_kontr_last1 / bunker_last1 | -172.01, 6.46, -177.41 | None | 0x4b7b8 |
| dcity_kontr_last2 / dcity_kontr_last2 / bunker_last1 | -172.01, 6.46, -177.41 | None | 0x4b9b9 |
| dcity_kontr_last3 / dcity_kontr_last3 / bunker_last1 | -197.19, -2.33, -151.92 | None | 0x4bbba |
| dcity_kontr_last4 / dcity_kontr_last4 / dcity_last_vhod_3 | -197.19, -2.33, -151.92 | None | 0x4bdbb |
| dcity_kontr_last5 / dcity_kontr_last5 / dcity_last_vhod_4 | -194.60, -1.51, -192.08 | None | 0x4bfa5 |
| dcity_kontr_last6 / dcity_kontr_last6 / dcity_last_vhod_3 | -126.86, 7.38, -154.38 | None | 0x4c180 |
| Обморок / dcity_obmorok / dcity_obmorok | -309.84, 9.61, 48.33 | None | 0x4c45e |
| Янис / dcity_bodyguard_obmorok / dcity_bodyguard_obmorok | -306.42, 9.58, 49.24 | None | 0x4c60a |
| dcity_bandit1 / dcity_bandit1 / sim_dcity_banda_novice | -309.75, 7.32, 22.84 | None | 0x4cc0e |
| dcity_bandit2 / dcity_bandit2 / sim_dcity_banda_novice | -307.43, 9.52, 45.64 | None | 0x4cda9 |
| dcity_bandit3 / dcity_bandit3 / sim_dcity_banda_general | -345.31, 9.85, 103.45 | None | 0x4cf33 |
| dcity_bandit4 / dcity_bandit4 / sim_dcity_banda_general | -307.16, 9.51, 79.78 | None | 0x4d0ae |
| dcity_bandit5 / dcity_bandit5 / sim_dcity_banda_veteran | -307.19, 9.78, 119.72 | None | 0x4d247 |
| dcity_bandit6 / dcity_bandit6 / sim_dcity_banda_master | -307.71, 9.55, 45.70 | None | 0x4d3c2 |
| dcity_bandit7 / dcity_bandit7 / sim_dcity_banda_master | -303.26, 8.67, 43.04 | None | 0x4d53c |
| dcity_bandit8 / dcity_bandit8 / sim_dcity_banda_master | -303.26, 8.67, 43.04 | None | 0x4d6b6 |
| dcity_naemnik1 / dcity_naemnik1 / sim_dcity_naem_regular | -146.57, 1.08, 88.56 | None | 0x4e809 |
| dcity_naemnik2 / dcity_naemnik2 / sim_dcity_naem_regular | -125.78, 1.31, 114.35 | None | 0x4e989 |
| dcity_naemnik3 / dcity_naemnik3 / sim_dcity_naem_regular | -146.09, 1.08, 89.32 | None | 0x4eb09 |
| dcity_naemnik4 / dcity_naemnik4 / sim_dcity_naem_veteran | -83.48, 2.31, 172.88 | None | 0x4ec89 |
| dcity_naemnik5 / dcity_naemnik5 / sim_dcity_naem_veteran | -89.05, 2.81, 170.61 | None | 0x4ee09 |
| dcity_naemnik6 / dcity_naemnik6 / sim_dcity_naem_master | -84.06, 2.39, 171.78 | None | 0x4ef89 |
| dcity_naemnik7 / dcity_naemnik7 / sim_dcity_naem_master | -132.53, 1.47, 115.99 | None | 0x4f11f |
| dcity_naemnik8 / dcity_naemnik8 / sim_dcity_naem_master | -127.27, 1.24, 145.22 | None | 0x4f2b5 |
| dsity_rasstrel1 / dsity_rasstrel1 / dsity_rasstrel1 | -104.07, 2.19, 41.25 | 19041 | 0x5039e |
| dsity_rasstrel2 / dsity_rasstrel2 / dsity_rasstrel2 | -104.75, 2.19, 40.67 | 19042 | 0x5053c |
| dcity_last_rasstrel1 / dcity_last_rasstrel1 / dcity_last_rasstrel1 | -106.50, 3.15, 39.14 | 19043 | 0x506da |
| dcity_last_rasstrel2 / dcity_last_rasstrel2 / dcity_last_rasstrel2 | -108.33, 3.15, 39.45 | None | 0x50888 |
| Начальник охраны площади / dcity_nach_oxran / dcity_nach_oxran | -27.30, 1.74, 95.45 | 30185 | 0x50b29 |
| dcity_oxran_1 / dcity_oxran_1 / dcity_oxran_1 | -106.50, 3.15, 39.07 | None | 0x50cce |
| dcity_oxran_2 / dcity_oxran_2 / dcity_oxran_1 | -106.50, 3.15, 39.07 | None | 0x50e92 |
| dcity_oxran_3 / dcity_oxran_3 / dcity_oxran_1 | -28.20, 1.74, 99.32 | None | 0x51056 |
| dcity_oxran_4 / dcity_oxran_4 / dcity_oxran_1 | -28.20, 1.74, 99.32 | None | 0x5121a |
| Доктор / dcity_dok_bolot / dcity_dok_bolot | -52.64, 6.27, -15.44 | None | 0x530a0 |
| Доктор / dcity_dok_nevidim / dcity_dok_nevidim | -54.18, 6.27, -13.78 | None | 0x53269 |
| last_dokplen_vhod_1 / last_dokplen_vhod_1 / dcity_last_vhod_1 | -79.06, 1.82, -31.54 | None | 0x5343d |
| last_dokplen_vhod_zad / last_dokplen_vhod_zad / last_dokplen_vhod_zad | -53.58, 2.02, -50.99 | None | 0x535e5 |
| last_dokplen_koster1 / last_dokplen_koster1 / dcity_last_vhod_4 | -67.20, 1.05, -58.92 | None | 0x53798 |
| last_dokplen_koster2 / last_dokplen_koster2 / dcity_last_vhod_2 | -67.20, 1.05, -58.92 | None | 0x53942 |
| last_dokplen_1koridor1 / last_dokplen_1koridor1 / garbage_naemnik5_grup1 | -56.41, 2.02, -25.71 | None | 0x53aec |
| Дуда / last_dokplen_nachalnik / last_dokplen_nachalnik | -57.27, 6.26, -39.05 | None | 0x53ca6 |
| last_dokplen_ox_dok / last_dokplen_ox_dok / last_dokplen_ox_dok | -54.73, 6.27, -20.30 | None | 0x53e63 |
| last_dokplen_2koridor1 / last_dokplen_2koridor1 / garbage_naemnik3_grup1 | -72.36, 6.26, -29.53 | None | 0x54017 |
| last_dokplen_2koridor2 / last_dokplen_2koridor2 / dcity_last_vhod_3 | -76.24, 6.27, -42.34 | None | 0x541ca |
| last1_dokplen_spawn_one1 / last1_dokplen_spawn_one1 / bunker_last1 | -51.76, 6.27, -23.51 | None | 0x54378 |
| last2_dokplen_spawn_one2 / last2_dokplen_spawn_one2 / bunker_last5 | -49.58, 6.27, -18.39 | None | 0x54590 |
| last1_dokplen_spawn_two1 / last1_dokplen_spawn_two1 / bunker_last5 | -84.76, 6.27, -53.47 | None | 0x547a8 |
| last2_dokplen_spawn_two2 / last2_dokplen_spawn_two2 / bunker_last5 | -85.19, 6.27, -42.36 | None | 0x549c0 |
| last3_dokplen_spawn_two3 / last3_dokplen_spawn_two3 / bunker_last1 | -67.01, 6.27, -36.66 | None | 0x54bd8 |
| last_dokplen_dvor_pered / last_dokplen_dvor_pered / garbage_naemnik4_grup1 | -95.50, 1.25, -33.79 | None | 0x54df0 |
| last_snayper_shtab1 / last_snayper_shtab1 / last_snayper_shtab1 | -96.85, 13.70, 32.05 | None | 0x56558 |
| last_snayper_shtab2 / last_snayper_shtab2 / last_snayper_shtab2 | -112.68, 13.70, 40.75 | None | 0x5670d |
| last_snayper_shtab3 / last_snayper_shtab3 / last_snayper_shtab2 | -109.80, 13.69, 48.93 | None | 0x568c2 |
| last_snayper_kultorg1 / last_snayper_kultorg1 / last_snayper_kultorg1 | -23.07, 16.33, 91.73 | None | 0x56a77 |
| last_snayper_kultorg2 / last_snayper_kultorg2 / last_snayper_shtab2 | -43.32, 16.33, 109.53 | None | 0x56c32 |
| sniper1_krusha1 / sniper1_krusha1 / dcity_last_vhod_4 | -101.63, 13.70, 25.77 | None | 0x56deb |
| sniper2_1_krusha1 / sniper2_1_krusha1 / dcity_last_vhod_4 | -112.11, 13.70, 46.20 | None | 0x56f95 |
| sniper2_2_krusha1 / sniper2_2_krusha1 / last_snayper_shtab2 | -112.11, 13.70, 46.20 | None | 0x57145 |
| Доктор / dcity2_dok2_bolot2_vid / dcity2_dok2_bolot2_vid | -211.18, 1.28, 94.78 | None | 0x572f7 |
| shtab_chasovoy_pered1 / shtab_chasovoy_pered1 / sim_dcity_lastday_master | -98.19, 2.19, 46.05 | None | 0x57724 |
| shtab_chasovoy_pered2 / shtab_chasovoy_pered2 / sim_dcity_lastday_master | -98.19, 2.19, 46.05 | None | 0x578b0 |
| shtab_chasovoy_zad1 / shtab_chasovoy_zad1 / sim_dcity_lastday_master | -117.09, 2.19, 39.22 | None | 0x57a3c |
| shtab_chasovoy_zad2 / shtab_chasovoy_zad2 / sim_dcity_lastday_master | -111.74, 1.08, 20.35 | None | 0x57bc6 |
| chasovoy_kultorg_pered / chasovoy_kultorg_pered / sim_dcity_lastday_master | -35.99, 1.25, 82.23 | None | 0x57d50 |
| kultorg_kemper1 / kultorg_kemper1 / sim_dcity_lastday_master | -22.87, 7.38, 96.60 | None | 0x57edd |
| kultorg_vxod_bok / kultorg_vxod_bok / sim_dcity_lastday_master | -14.71, 1.25, 86.47 | None | 0x58063 |
| kultorg_2etazh / kultorg_2etazh / sim_dcity_lastday_master | -37.05, 7.38, 108.55 | None | 0x581ea |
| stab_1etazh2 / stab_1etazh2 / sim_dcity_lastday_master | -106.35, 2.19, 32.19 | None | 0x5836f |
| stab_vnutr_ohrana1 / stab_vnutr_ohrana1 / sim_dcity_lastday_master | -94.86, 2.19, 33.94 | None | 0x584f2 |
| stab_vnutr_ohrana2 / stab_vnutr_ohrana2 / sim_dcity_lastday_master | -94.65, 7.40, 33.53 | None | 0x5867b |
| kultorg_kemper2 / kultorg_kemper2 / sim_dcity_lastday_veteran | -22.87, 7.38, 96.60 | None | 0x58804 |
| shtab_fontan1 / shtab_fontan1 / sim_dcity_lastday_veteran | -126.58, 1.24, 8.18 | None | 0x5898b |
| patrul_kultorg_pered / patrul_kultorg_pered / sim_dcity_lastday_veteran | -27.63, 1.25, 70.08 | None | 0x58b10 |
| patrul_lenin / patrul_lenin / sim_dcity_lastday_veteran | -72.07, 2.21, 77.41 | None | 0x58c9c |
| vxod_kultorg_zad / vxod_kultorg_zad / sim_dcity_lastday_veteran | -3.45, 1.25, 110.99 | None | 0x58e37 |
| kultorg_1etazh / kultorg_1etazh / sim_dcity_lastday_veteran | -32.69, 1.74, 117.92 | None | 0x58fd6 |
| stab_1etazh1 / stab_1etazh1 / sim_dcity_lastday_veteran | -97.17, 2.19, 37.77 | None | 0x5915c |
| stab_vnutr_ohrana3 / stab_vnutr_ohrana3 / sim_dcity_lastday_veteran | -100.79, 7.40, 31.32 | None | 0x592f7 |
| dcity_bandit_garazh1 / dcity_bandit_garazh1 / sim_dcity_garazh_master | -6.29, 1.25, 143.06 | None | 0x59d10 |
| dcity_bandit_garazh2 / dcity_bandit_garazh2 / sim_dcity_garazh_master | -6.29, 1.25, 143.06 | None | 0x59e6e |
| last_snayper_razvalinu1 / last_snayper_razvalinu1 / last_snayper_razvalinu1 | -113.92, 15.63, 100.71 | None | 0x59fcc |
| last_snayper_razvalinu2 / last_snayper_razvalinu2 / last_snayper_razvalinu1 | -111.67, 15.63, 101.18 | None | 0x5a23c |
| dcity_sniper1_shtab / dcity_sniper1_shtab / dcity_sniper1_shtab | -94.91, 2.19, 36.30 | None | 0x5bfae |
| dcity_sniper2_shtab / dcity_sniper2_shtab / dcity_sniper1_shtab | -106.17, 7.40, 41.57 | None | 0x5c18c |
| dcity_sniper3_shtab / dcity_sniper3_shtab / bunker_last1 | -103.70, 7.40, 44.17 | None | 0x5c36a |
| dcity_sniper4_shtab / dcity_sniper4_shtab / last_snayper_razvalinu1 | -104.53, 7.40, 28.84 | None | 0x5c55f |
| Молния / dead_city_molniy / dead_city_molniy | -12.50, 7.39, 96.40 | None | 0x5c743 |
| last_nevid_kultorg1 / last_nevid_kultorg1 / bunker_last1 | -20.63, 7.38, 88.46 | None | 0x5c9d4 |
| last_nevid_kultorg2 / last_nevid_kultorg2 / bunker_last1 | -20.63, 7.38, 88.46 | None | 0x5cbc8 |
| last_nevid_kultorg3 / last_nevid_kultorg3 / bunker_last5 | -20.63, 7.38, 88.46 | None | 0x5cdbc |
| Парфюмер / parfumer_dcity_shtab / parfumer_dcity_shtab | -94.36, 1.76, 46.40 | None | 0x5e501 |
| mg_bandit1 / mg_bandit1 / sim_mg_bandit_master | -7.76, 3.24, -15.75 | None | 0x5e96c |
| mg_bandit2 / mg_bandit2 / sim_mg_bandit_veteran | -11.96, 3.39, -9.08 | None | 0x5eaea |
| mg_bandit3 / mg_bandit3 / sim_mg_bandit_master | -0.44, 4.03, -11.06 | None | 0x5ec69 |
| mg_bandit4 / mg_bandit4 / sim_mg_bandit_master | -3.99, 3.63, -15.69 | None | 0x5ede7 |
| dcity_sniper_tarakan / dcity_sniper_tarakan / dcity_last_vhod_3 | -172.34, 2.88, 48.23 | None | 0x5fb32 |

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|
| dcity_bandosu_doza_timer_restrictor | -313.87, 8.36, 63.88 | 17026 | cfg=scripts\dead_city\dc_bandosu_doza_timer_restrictor.ltx | 0x4b4df |
| dcity_gorod_doza_timer_restrictor | -80.31, 1.08, 53.93 | 17027 | cfg=scripts\dead_city\dc_gorod_doza_timer_restrictor.ltx | 0x4d90d |
| dcity_gorod1_doza1_timer_restrictor | -80.31, 1.08, 53.93 | 17028 | cfg=scripts\dead_city\dc_gorod1_doza1_timer_restrictor.ltx | 0x4da10 |
| dcity_zenter_doza_timer_restrictor | -77.78, 2.21, 63.24 | 17029 | cfg=scripts\dead_city\dcity_zenter4_doza_timer_restrictor.ltx | 0x4db17 |
| pomoshnik_timer_zenter_doza_restrictor | -77.78, 2.21, 63.24 | 17030 | cfg=scripts\dead_city\pomoshnik4_timer_zenter4_doza_restrictor.ltx | 0x4dc20 |
| dcity_zenter1_doza_timer_restrictor | -43.15, 1.25, 88.79 | 17031 | cfg=scripts\dead_city\dcity_zenter4_doza_timer_restrictor.ltx | 0x4dd32 |
| pomoshnik1_timer_zenter1_doza_restrictor | -43.15, 1.25, 88.79 | 17032 | cfg=scripts\dead_city\pomoshnik4_timer_zenter4_doza_restrictor.ltx | 0x4de3c |
| dcity_zenter2_doza_timer_restrictor | -86.35, 1.76, 29.46 | 17033 | cfg=scripts\dead_city\dcity_zenter4_doza_timer_restrictor.ltx | 0x4df50 |
| pomoshnik2_timer_zenter2_doza_restrictor | -86.35, 1.76, 29.46 | 17034 | cfg=scripts\dead_city\pomoshnik4_timer_zenter4_doza_restrictor.ltx | 0x4e05a |
| dcity_zenter3_doza_timer_restrictor | -78.75, 1.08, 121.71 | 17035 | cfg=scripts\dead_city\dcity_zenter4_doza_timer_restrictor.ltx | 0x4e16e |
| pomoshnik3_timer_zenter3_doza_restrictor | -78.75, 1.08, 121.71 | 17036 | cfg=scripts\dead_city\pomoshnik4_timer_zenter4_doza_restrictor.ltx | 0x4e278 |
| dcity_zenter4_doza_timer_restrictor | -140.85, 1.16, 61.70 | 17037 | cfg=scripts\dead_city\dcity_zenter4_doza_timer_restrictor.ltx | 0x4e38c |
| pomoshnik4_timer_zenter4_doza_restrictor | -140.85, 1.16, 61.70 | 17038 | cfg=scripts\dead_city\pomoshnik4_timer_zenter4_doza_restrictor.ltx | 0x4e496 |
| dcity_rastrell_restrictor | -95.61, 1.42, 56.35 | None | cfg=scripts\dead_city\dc_rastrell_restrictor.ltx | 0x50a36 |
| dcity_plendok_doza_timer_restrictor | -63.46, 2.02, -40.77 | 17041 | cfg=scripts\dead_city\dcity_plendok_doza_timer_restrictor.ltx | 0x55192 |
| pomoshnik_timer_plendok_doza_restrictor | -63.46, 2.02, -40.77 | 17042 | cfg=scripts\dead_city\pomoshnik_timer_plendok_doza_restrictor.ltx | 0x5529c |
| restr_tel_mg_1 | -28.92, 10.80, 22.96 | None | cfg=scripts\volazar\vol_restr\mg\restr_tel_mg_1.ltx | 0x61461 |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
| spawn_restrictor.actor_chely_shtab_restrictor@2621 space_restrictor | -103.47, 2.19, 41.82 | 3622/239136 | scripts/spawn_restrictor.script:2621 |
| spawn_restrictor.actor_v_dead_city_restrictor@2468 space_restrictor | -239.46, -2.08, 299.48 | 3593/100961 | scripts/spawn_restrictor.script:2468 |
| spawn_restrictor.babki_hutor_restrictor@2492 space_restrictor | -153.74, 8.91, -158.94 | 3606/184359 | scripts/spawn_restrictor.script:2492 |
| spawn_restrictor.chely1_shtab1_lestnisa_restrictor@2627 space_restrictor | -107.40, 7.40, 38.58 | 3622/234780 | scripts/spawn_restrictor.script:2627 |
| spawn_restrictor.dcity_duda_zvonok_restrictor@2561 space_restrictor | 79.40, -4.19, -102.58 | 3650/432703 | scripts/spawn_restrictor.script:2561 |
| spawn_restrictor.dcity_gg_neytral_restrictor@2585 space_restrictor | -57.71, 6.27, -18.88 | 3620/290644 | scripts/spawn_restrictor.script:2585 |
| spawn_restrictor.dcity_iskra_zvonok_restrictor@2567 space_restrictor | -54.72, 6.27, -20.32 | 3620/293752 | scripts/spawn_restrictor.script:2567 |
| spawn_restrictor.dcity_nachalnik_zvonok_restrictor@2573 space_restrictor | -71.47, 6.26, -38.17 | 3620/275226 | scripts/spawn_restrictor.script:2573 |
| spawn_restrictor.dcity_otkl_zona_shtab_restrictor@2597 space_restrictor | -109.46, 14.85, 42.28 | 3615/232321 | scripts/spawn_restrictor.script:2597 |
| spawn_restrictor.dcity_otvet_ok_obmor_restrictor@2555 space_restrictor | 80.20, -4.17, -100.13 | 3650/432707 | scripts/spawn_restrictor.script:2555 |
| spawn_restrictor.dcity_poltergeist_flame_restrictor@2690 space_restrictor | 94.81, 1.47, 2.11 | 3652/444950 | scripts/spawn_restrictor.script:2690 |
| spawn_restrictor.dcity_sp_dok_vid_restrictor@2591 space_restrictor | -56.30, 6.27, -20.61 | 3620/292198 | scripts/spawn_restrictor.script:2591 |
| spawn_restrictor.dcity_spawn_ludi_hutor_restrictor@2498 space_restrictor | -146.38, 9.38, -168.92 | 3610/191021 | scripts/spawn_restrictor.script:2498 |
| spawn_restrictor.dcity_tarakashki_restrictor@2684 space_restrictor | -175.97, 14.10, 52.59 | 3600/160105 | scripts/spawn_restrictor.script:2684 |
| spawn_restrictor.dcity_tema_kamp_restrictor@2480 space_restrictor | 268.39, -2.24, 44.71 | 3659/542423 | scripts/spawn_restrictor.script:2480 |
| spawn_restrictor.dinam_nevid_vzryv_restrictor@2666 space_restrictor | -87.62, 1.25, -14.82 | 3620/256815 | scripts/spawn_restrictor.script:2666 |
| spawn_restrictor.dokplen_spawn_one_restrictor@2534 space_restrictor | -59.09, 6.27, -24.11 | 3620/289105 | scripts/spawn_restrictor.script:2534 |
| spawn_restrictor.dokplen_spawn_two_restrictor@2540 space_restrictor | -77.95, 6.27, -42.32 | 3620/267759 | scripts/spawn_restrictor.script:2540 |
| spawn_restrictor.kanaliy_dinamit1_vzryv_restrictor@2639 space_restrictor | -108.74, -1.82, -5.12 | 3615/233051 | scripts/spawn_restrictor.script:2639 |
| spawn_restrictor.kanaliy_dinamit2_vzryv_restrictor@2648 space_restrictor | -143.43, -1.83, 34.25 | 3615/228144 | scripts/spawn_restrictor.script:2648 |
| spawn_restrictor.kanaliy_dinamit_nevid_vzryv_restrictor@2657 space_restrictor | -101.10, -0.89, -15.15 | 3620/242393 | scripts/spawn_restrictor.script:2657 |
| spawn_restrictor.kanaliy_imitator_hit_restrictor@2699 space_restrictor | -95.05, -1.82, -20.23 | 3620/248713 | scripts/spawn_restrictor.script:2699 |
| spawn_restrictor.otkr_perex_zaton@2672 space_restrictor | -127.55, -1.82, 16.53 | 3615/228144 | scripts/spawn_restrictor.script:2672 |
| spawn_restrictor.parfum_sms_kontrik_restrictor@2486 space_restrictor | 240.20, -2.80, 64.84 | 3658/534052 | scripts/spawn_restrictor.script:2486 |
| spawn_restrictor.parfumer_shtab_restrictor@2678 space_restrictor | -110.11, 3.15, 37.15 | 3622/231503 | scripts/spawn_restrictor.script:2678 |
| spawn_restrictor.poziciy_cherdak_zanyta_restrictor@2516 space_restrictor | -107.82, 19.05, 98.47 | 3609/234015 | scripts/spawn_restrictor.script:2516 |
| spawn_restrictor.prevraschenie_dok_restrictor@2579 space_restrictor | -106.85, 2.19, 42.71 | 3622/234797 | scripts/spawn_restrictor.script:2579 |
| spawn_restrictor.sms_obmorok_restrictor@2504 space_restrictor | -304.38, 11.40, 28.40 | 3585/51158 | scripts/spawn_restrictor.script:2504 |
| spawn_restrictor.sms_parfumer1_restrictor@2474 space_restrictor | -121.46, 1.08, 111.74 | 3609/218518 | scripts/spawn_restrictor.script:2474 |
| spawn_restrictor.sms_zlobnomu_rasstrel_restrictor@2528 space_restrictor | -88.23, 3.91, -2.65 | 3615/256097 | scripts/spawn_restrictor.script:2528 |
| spawn_restrictor.sniper1_spawn_krusha1_restrictor@2603 space_restrictor | -104.02, 11.46, 23.78 | 3615/238189 | scripts/spawn_restrictor.script:2603 |
| spawn_restrictor.sniper2_spawn_krusha2_restrictor@2612 space_restrictor | -105.30, 13.59, 24.13 | 3615/236449 | scripts/spawn_restrictor.script:2612 |
| spawn_restrictor.spawn_babki_dcity_restrictor@2546 space_restrictor | 57.18, 15.62, 49.81 | 3644/414186 | scripts/spawn_restrictor.script:2546 |
| spawn_restrictor.spawn_molniy2_restrictor@2633 space_restrictor | -17.05, 7.39, 100.03 | 3630/338496 | scripts/spawn_restrictor.script:2633 |
| spawn_restrictor.spawn_nach_oxran_restrictor@2522 space_restrictor | -48.83, 1.07, 40.86 | 3634/300047 | scripts/spawn_restrictor.script:2522 |
| spawn_restrictor.strelka_obmorok_restrictor@2510 space_restrictor | -354.05, -4.97, -15.51 | 3584/23919 | scripts/spawn_restrictor.script:2510 |
