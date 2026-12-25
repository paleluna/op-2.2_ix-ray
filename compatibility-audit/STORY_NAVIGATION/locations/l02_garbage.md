# l02_garbage

Статическая карта, не инструкция телепорта. Координаты — authored center; проходимость и условия проверяются обычной игрой.

## Переходы

| Переход / packet | Центр XYZ | Цель graph / заявленное имя | Story ID | Silent |
|---|---|---|---:|---|
| svalka_to_aver_level_changer 0xfc4c0 | 173.145, -1.382, 252.558 | aver (aver) / -325.690, 1.970, -378.210 | 12506 | False |
| exit_to_peshera_from_garbage 0xfc5cc | -274.698, 0.353, 31.655 | peshera (peshera) / -0.068, -2.069, -12.294 | 11502 | False |
| exit_to_puzir_from_garbage 0xfc6db | 229.537, -1.224, -200.540 | puzir (puzir) / -212.900, -2.310, 213.160 | 11500 | False |
| exit_to_agroprom_02 0x107cd3 | -293.051, 11.196, -20.980 | l03_agroprom (L03_Agroprom) / 273.589, 0.313, 0.272 | 192 | False |
| exit_to_bar_01 0x107e11 | -11.488, 9.864, 297.525 | l05_bar (L05_Bar) / 380.080, 8.890, -443.270 | 194 | False |
| exit_to_darkvalley_01 0x107f45 | 298.926, 9.900, 143.497 | l04_darkvalley (l04_darkvalley) / -188.878, 3.948, -193.696 | 196 | False |
| exit_to_escape_01 0x108087 | 33.572, 0.484, -310.035 | l01_escape (L01_Escape) / 31.399, 16.556, 677.265 | 193 | False |

## Задачи с привязкой / подсказкой

| Задача | ID | Основание | Источник |
|---|---|---|---|
| Бешеные псы | ohota_psevdodogs | explicit authored target or giver | configs/gameplay/tasks_akill.xml:151 |
| Бронежилет для Беса | gar_hellcar_outfit | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:662 |
| Встретиться с Серым. | garbage_meet_stalker | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1716 |
| Глаза для Прапора | gar_dolg_flesh_eye | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:683 |
| Доставка боеприпасов | val_pula_ammo | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:862 |
| Иллюзия | electro_burer | explicit authored target or giver | configs/gameplay/tasks_akill.xml:4592 |
| КПК военного | bandranen_pda | explicit authored target or giver | configs/gameplay/tasks_new.xml:538 |
| Кулинарные изыски | plov_kulinar | explicit authored target or giver | configs/gameplay/tasks_akill.xml:130 |
| Маленькая диверсия | kalinin_diversya | explicit authored target or giver | configs/gameplay/tasks_akill.xml:3238 |
| Научные аптечки | prapor_apt | explicit authored target or giver | configs/gameplay/tasks_new.xml:561 |
| Осмотреть Свалку | akill_kontr_svalka | explicit authored target or giver | configs/gameplay/tasks_akill.xml:2 |
| Отбить рейд бандитов | gar_help_dymon | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1758 |
| Ответить на призыв о помощи | gar_car_graveyard_quest | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1783 |
| Охота на грызунов | ohota_tushkan | explicit authored target or giver | configs/gameplay/tasks_akill.xml:3265 |
| Пистолет-пулемёт для Юрика | gar_dram_novice_mp5_m1 | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:620 |
| Плечом к плечу | angar_oborona | explicit authored target or giver | configs/gameplay/tasks_akill.xml:1245 |
| Получить информацию о Стрелке | agr_meet_krot_band | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1825 |
| Помочь заставе Долга | gar_kill_boars | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1736 |
| Просьба Юрика | gar_dram_novice_burer_hand | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:641 |
| Сухопутный мичман | information_ensign | explicit authored target or giver | configs/gameplay/tasks_oksana579.xml:592 |
| Хабар сталкера | plot_dialog | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1965 |
| Хвосты для Прапора | gar_dolg_psevdodog_tail | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:725 |
| Части монстров | voron_new_kvest_task | explicit authored target or giver | configs/gameplay/tasks_buusty.xml:246 |
| Штык-нож | prapor_jaw | explicit authored target or giver | configs/gameplay/tasks_new.xml:42 |
| Щупальца для Прапора | gar_dolg_krovosos_jaw | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:704 |
| Я Буду Твоим Плащом | be_your_cloak | identifier hint only | configs/gameplay/tasks_oksana579.xml:1927 |

## NPC: реальные места из all.spawn

| NPC / profile | XYZ | story ID | Packet |
|---|---|---:|---|
| Хог / svalka_plot_stalk / svalka_plot_stalk | 46.16, 0.35, -302.37 | None | 0xfb8a2 |
| garbage_naemnik1_grup1 / garbage_naemnik1_grup1 / garbage_naemnik1_grup1 | 191.81, 0.65, 144.03 | None | 0xfbb38 |
| garbage_naemnik2_grup1 / garbage_naemnik2_grup1 / garbage_naemnik2_grup1 | 191.81, 0.65, 144.03 | None | 0xfbd20 |
| garbage_naemnik3_grup1 / garbage_naemnik3_grup1 / garbage_naemnik3_grup1 | 191.81, 0.65, 144.03 | None | 0xfbf08 |
| garbage_naemnik4_grup1 / garbage_naemnik4_grup1 / garbage_naemnik4_grup1 | 172.85, -4.18, 101.74 | None | 0xfc0f0 |
| garbage_naemnik5_grup1 / garbage_naemnik5_grup1 / garbage_naemnik5_grup1 | 172.85, -4.18, 101.74 | None | 0xfc2d8 |
| gar_bandit_stroyka1 / gar_bandit_stroyka1 / gar_bandit_novice | 74.12, 0.40, -145.87 | None | 0xfcc84 |
| Юрик / gar_dm_novice / gar_dram_novice | 32.01, 0.54, -264.05 | 104 | 0xfcdda |
| gar_dm_bandit_1 / gar_dm_bandit_1 / gar_bandit_dm | 31.62, 0.47, -261.90 | 101 | 0xfcf8a |
| gar_dm_bandit_2 / gar_dm_bandit_2 / gar_bandit_dm | 34.53, 0.49, -263.70 | 102 | 0xfd128 |
| gar_dm_bandit_3 / gar_dm_bandit_3 / gar_bandit_dm | 32.23, 0.52, -266.25 | 103 | 0xfd2ed |
| gar_bandit_agr_1 / gar_bandit_agr_1 / gar_bandit_general | -227.04, -7.72, -143.50 | None | 0xfd838 |
| gar_bandit_agr_2 / gar_bandit_agr_2 / gar_bandit_general | -227.57, -7.83, -142.02 | None | 0xfd988 |
| gar_bandit_agr_3 / gar_bandit_agr_3 / gar_bandit_general | -226.72, -8.00, -140.68 | None | 0xfdad8 |
| gar_bandit_agr_4 / gar_bandit_agr_4 / gar_bandit_general | -226.07, -7.90, -141.86 | None | 0xfdc28 |
| gar_bandit_agr_5 / gar_bandit_agr_5 / gar_bandit_general | -182.45, -3.93, -156.94 | None | 0xfdd78 |
| gar_bandit_agr_6 / gar_bandit_agr_6 / gar_bandit_leader | -181.80, -4.27, -153.76 | 106 | 0xfdec8 |
| gar_bandit_agr_7 / gar_bandit_agr_7 / gar_bandit_novice | -178.99, -3.92, -156.17 | None | 0xfe017 |
| gar_bandit_agr_8 / gar_bandit_agr_8 / gar_bandit_novice | -178.92, -4.08, -154.80 | None | 0xfe166 |
| gar_bandit_agr_9 / gar_bandit_agr_9 / gar_bandit_novice | -180.11, -3.85, -157.14 | None | 0xfe2b5 |
| gar_bandit_agr_10 / gar_bandit_agr_10 / gar_bandit_novice | -224.00, -7.80, -142.65 | None | 0xfe404 |
| gar_bandit_agr_11 / gar_bandit_agr_11 / gar_bandit_novice | -179.80, -4.08, -154.95 | None | 0xfe554 |
| gar_dolg_blokpost_1 / gar_dolg_blokpost_1 / gar_dolg_blokpost | 41.46, 0.41, 225.60 | None | 0xfe6a4 |
| gar_dolg_blokpost_2 / gar_dolg_blokpost_2 / gar_dolg_blokpost | 45.18, 0.40, 212.55 | None | 0xfe7f9 |
| gar_dolg_blokpost_3 / gar_dolg_blokpost_3 / gar_dolg_blokpost | 39.15, 0.44, 207.78 | None | 0xfe94e |
| Прапор / gar_dolg_blokpost_4 / gar_dolg_blokpost_commander | 29.23, 0.49, 233.36 | 115 | 0xfeaa3 |
| gar_dolg_blokpost_5 / gar_dolg_blokpost_5 / gar_dolg_blokpost | 28.34, 0.40, 208.74 | None | 0xfec0d |
| gar_dolg_blokpost_6 / gar_dolg_blokpost_6 / gar_dolg_blokpost | 28.09, 0.48, 235.00 | None | 0xfed62 |
| gar_dolg_blokpost_7 / gar_dolg_blokpost_7 / gar_dolg_blokpost | 50.58, 0.40, 226.50 | None | 0xfeeb7 |
| gar_dolg_blokpost_8 / gar_dolg_blokpost_8 / gar_dolg_blokpost | 28.09, 0.49, 232.30 | None | 0xff00c |
| gar_bandit_seryi_1 / gar_bandit_seryi_1 / gar_bandit_general | -112.97, 0.44, 11.36 | None | 0xff873 |
| gar_bandit_seryi_2 / gar_bandit_seryi_2 / gar_bandit_general | -112.97, 0.44, 12.56 | None | 0xff9c8 |
| gar_bandit_seryi_3 / gar_bandit_seryi_3 / gar_bandit_general | -115.16, 0.44, 12.59 | None | 0xffb1d |
| gar_bandit_seryi_4 / gar_bandit_seryi_4 / gar_bandit_general | -113.97, 0.40, 10.56 | None | 0xffc72 |
| gar_bandit_seryi_5 / gar_bandit_seryi_5 / gar_bandit_general | -113.97, 0.44, 11.86 | None | 0xffdc7 |
| gar_bandit_seryi_6 / gar_bandit_seryi_6 / gar_bandit_general | -114.77, 0.44, 11.36 | None | 0xfff1c |
| gar_stalker_0000 / gar_stalker_0000 / gar_bandit_novice | -53.89, -2.06, -206.43 | None | 0x10062d |
| gar_stalker_0001 / gar_stalker_0001 / gar_bandit_novice | -75.60, -2.60, -219.86 | None | 0x100775 |
| gar_stalker_0002 / gar_stalker_0002 / gar_bandit_general | -59.87, -2.60, -202.53 | None | 0x1008bd |
| gar_seryi_drug2 / gar_seryi_drug2 / gar_stalker_general | -65.44, 0.95, 5.60 | None | 0x1013f1 |
| Серый / gar_seryi / gar_seriy | -64.80, 0.90, 9.60 | 100 | 0x10157d |
| gar_bandit_stroyka2 / gar_bandit_stroyka2 / gar_bandit_novice | 75.89, 0.40, -147.27 | None | 0x1019da |
| gar_bandit_stroyka3 / gar_bandit_stroyka3 / gar_bandit_novice_wounded | 76.42, 0.40, -145.79 | None | 0x101b30 |
| gar_bandit_stroyka4 / gar_bandit_stroyka4 / gar_bandit_novice | 75.38, 0.40, -146.28 | None | 0x101c8e |
| gar_bandit_stroyka5 / gar_bandit_stroyka5 / gar_bandit_novice | 75.43, 0.40, -144.81 | None | 0x101de4 |
| gar_bandit_agr_12 / gar_bandit_agr_12 / gar_bandit_general | -181.44, -3.99, -155.99 | None | 0x101f3a |
| gar_bandit_agr_13 / gar_bandit_agr_13 / gar_bandit_general | -180.58, -4.28, -153.46 | None | 0x10208b |
| gar_wounded_bandit / gar_wounded_bandit / gar_wounded_bandit | 146.42, -3.42, 147.29 | 109 | 0x10246c |
| gar_sniper_bandit / gar_sniper_bandit / gar_sniper | 108.51, 8.45, 160.33 | None | 0x1025e6 |
| gar_stalker / gar_stalker / gar_stalker_general | -278.39, 0.37, 25.55 | 124 | 0x10284a |
| gar_seryi_drug3 / gar_seryi_drug3 / gar_stalker_general | -62.38, 0.76, 7.68 | 123 | 0x102c62 |
| Бес / gar_hellcar / gar_hellcar | -62.99, -2.58, -213.14 | 107 | 0x1039ec |
| gar_hellcar_group_1 / gar_hellcar_group_1 / gar_stalker_general | -62.38, -2.54, -215.00 | None | 0x103b8d |
| gar_hellcar_group_2 / gar_hellcar_group_2 / gar_stalker_general | -102.87, -2.60, -203.54 | None | 0x103e0b |
| gar_bandit_post_1 / gar_bandit_post_1 / gar_bandit_general | -180.76, -0.28, -3.66 | None | 0x104089 |
| gar_bandit_post_3 / gar_bandit_post_3 / gar_bandit_general | -186.82, 0.40, 20.13 | None | 0x1041db |
| gar_bandit_post_4 / gar_bandit_post_4 / gar_bandit_general | -180.76, -0.30, -4.66 | None | 0x10432d |
| gar_bandit_post_2 / gar_bandit_post_2 / gar_bandit_general | -186.07, 0.40, 25.35 | None | 0x10447f |
| gar_bandit_post_5 / gar_bandit_post_5 / gar_bandit_general | -181.86, -0.29, -4.16 | None | 0x1045d1 |
| gar_bandit_post_6 / gar_bandit_post_6 / gar_bandit_general | -181.76, -0.27, -3.16 | None | 0x104723 |
| gar_bandit_post_7 / gar_bandit_post_7 / gar_bandit_general | -188.16, 0.40, 24.31 | None | 0x104875 |
| gar_stalker_0003 / gar_stalker_0003 / gar_stalker_general | 178.33, 0.36, -112.52 | None | 0x1049c7 |
| gar_stalker_0004 / gar_stalker_0004 / gar_stalker_general | -68.91, -2.60, -216.00 | None | 0x104b11 |
| gar_stalker_0005 / gar_stalker_0005 / gar_stalker_general | -197.17, 5.31, 211.47 | None | 0x10b29a |
| gar_stalker_0006 / gar_stalker_0006 / sim_stalker_novice_neumeha | -36.56, -0.34, -209.78 | None | 0x10bef0 |
| gar_stalker_0007 / gar_stalker_0007 / sim_stalker_general_upir | -142.09, 0.39, 67.89 | None | 0x10c022 |
| gar_stalker_0008 / gar_stalker_0008 / sim_bandit_veteran | 248.09, -5.16, -4.05 | None | 0x11318a |
| gar_stalker_0009 / gar_stalker_0009 / sim_bandit_veteran | 248.11, -5.37, -2.40 | None | 0x113337 |
| Артём Кулинар / amk_artem_kulinar / amk_artem_kulinar | -67.10, 0.97, 8.60 | 9509 | 0x114075 |
| Витёк Ворон / amk_vitek_voron / amk_vitek_voron | -49.42, 0.85, 37.68 | 9510 | 0x1141f6 |

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|
| gar_graveyard_car | -66.38, 3.16, -213.45 | None |  | 0xfd5b2 |
| gar_dolg_blokpost_zone_guard | 21.03, 2.36, 237.08 | None |  | 0xff255 |
| gar_dolg_blokpost_zone_warn | 28.32, 4.23, 232.59 | 108 |  | 0xff331 |
| gar_boars_territory2 | 188.47, 1.64, 33.21 | 105 | active=sr_idle; on_actor_inside={=gar_boars_nest2_dead +gar_kill_boars_quest} nil %+gar_kill_boars_done% | 0xff40c |
| gar_boars_rush | 33.39, 8.60, 220.80 | None | cfg=scripts\gar\gar_boars_rush.ltx | 0xff64a |
| gar_seryi_factory | -92.87, 8.67, -1.48 | None | active=sr_idle; on_actor_inside=sr_idle@time %+gar_seryi_actor_enter% | 0x100071 |
| gar_seryi_battle_restrictor | -69.39, -2.21, 11.80 | None |  | 0x101316 |
| gar_monster_rush_zone | 34.56, 10.56, 181.56 | None | cfg=scripts\gar\gar_monster_rush_zone.ltx | 0x101785 |
| gar_bandits_lager2 | -192.97, 4.84, 7.10 | 111 | active=sr_idle; on_actor_inside={=gulag_population_le(gar_bandit_post:0)} nil %+gar_help_newbie_done% | 0x10188d |
| gar_actor_mudak_vsu_scenu_sorval | -104.17, -2.60, -206.53 | None | cfg=scripts\gar\gar_actor_mudak_vsu_scenu_sorval.ltx | 0x1021dc |
| gar_seryi_igrok_durak_restrictor | -76.50, 3.19, 9.90 | None | active=sr_idle; on_actor_inside=nil %+gar_seryi_open_fire% | 0x10233c |
| gar_sniper_in_restrictor | 104.40, 8.87, 164.90 | None |  | 0x102772 |
| gar_space_restrictor_0003 | 109.10, 0.36, 161.44 | None | active=sr_idle; on_actor_inside=nil %+gar_wounded_fight% | 0x102b3b |
| gar_seryi_factory_0000 | -93.01, 8.67, -1.45 | None | cfg=scripts\gar\gar_seryi_factory_0000.ltx | 0x102dee |
| gar_seryi_factory_tips | -96.60, -2.87, 9.92 | None | cfg=scripts\gar\gar_seryi_factory_tips.ltx | 0x102ef8 |
| gar_fake_spot1 | 114.35, -1.70, -159.31 | 112 |  | 0x1030f9 |
| gar_fake_spot2 | 103.52, -1.98, -136.11 | 113 | active=sr_idle; on_actor_inside=nil %+gar_remove_fake_spot2% | 0x1031a7 |
| gar_fake_spot3 | 220.29, 0.03, -154.85 | 119 |  | 0x1032a7 |
| gar_fake_spot4 | -88.95, 0.43, 8.79 | 116 | cfg=scripts\gar\gar_fake_spot4.ltx | 0x103355 |
| gar_fake_spot5 | -207.63, 0.33, 10.07 | 118 |  | 0x10342f |
| gar_fake_spot6 | -86.44, -2.60, -208.73 | 114 |  | 0x1034dd |
| gar_fake_spot7 | -221.84, -7.31, -147.34 | 117 | active=sr_idle; on_info={+gar_add_fake_spot6 =gulag_population_le(gar_bandit_agr:0)} sr_idle@verify %+gar_remove_fake_spot6 -gar_add_fake_spot6% | 0x10358b |
| gar_fake_spot8 | 35.33, 0.48, 228.47 | None |  | 0x103732 |
| gar_fake_spot9 | 89.92, 14.90, 35.37 | 120 |  | 0x1037e0 |
| gar_fake_spot10 | -46.47, 20.17, 114.18 | 121 |  | 0x10388e |
| gar_fake_spot11 | -22.96, 17.01, -104.87 | 122 |  | 0x10393d |
| gar_bandits_fire | -195.21, -4.54, -199.68 | None | active=sr_idle; on_actor_inside={-gar_counter_fire} nil %+gar_counter_fire% | 0x1076bd |
| gar_vagon_in_restrictor | 43.31, 2.43, 239.62 | None |  | 0x1077ce |
| gar_bandits_shuher | -129.37, 5.46, -1.65 | None | active=sr_idle; on_actor_inside={-gar_seryi_open_fire} nil %+gar_seryi_open_fire% | 0x1081c1 |
| gar_bandits_restrictor | 38.42, 0.45, -248.89 | None | cfg=scripts\gar\gar_bandits_restrictor.ltx | 0x10b862 |
| gar_bandits_camp_rest | -223.37, -7.16, -147.40 | None |  | 0x10c729 |
| gar_stroyka_restrictor | 70.26, 0.31, -146.37 | None |  | 0x10c7fe |
| camp_fire_0006 | -71.66, -1.86, 17.11 | None |  | 0x10cbcb |
| camp_fire_0001 | -94.67, -0.94, -3.63 | None |  | 0x10cf98 |
| camp_fire_0002 | -60.92, 1.35, 5.23 | None |  | 0x10d231 |
| camp_fire_0003 | -60.86, -1.82, -217.79 | None |  | 0x10d4ca |
| camp_fire_0004 | -223.85, -7.75, -136.45 | None |  | 0x10d763 |
| camp_fire_0005 | 48.00, 0.94, 231.25 | None |  | 0x10d9fc |
| camp_fire_0000 | 102.78, -2.06, 168.69 | None |  | 0x10dc95 |
| gar_space_restrictor | -14.12, 0.45, 284.81 | None |  | 0x10e64e |
| amk_mini_bar_restrictor | -87.95, 0.20, 0.00 | None |  | 0x113e97 |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
| restr_spawn.garb_adren_sms_sr@922 space_restrictor | -159.43, 0.02, 2.05 | 318/59896 | scripts/restr_spawn.script:922 |
| restr_spawn.garbage_naemnik_grup1_sms_sr@931 space_restrictor | 144.31, -3.51, 146.11 | 374/301238 | scripts/restr_spawn.script:931 |
| restr_spawn.sms_lysyi_sr@940 space_restrictor | 27.44, 1.11, 231.35 | 359/200762 | scripts/restr_spawn.script:940 |
| restr_spawn.spawn_svalka_plot_stalk_sr@916 space_restrictor | -56.92, 16.84, 19.64 | 319/137004 | scripts/restr_spawn.script:916 |
| spawn_restrictor.babuin_bratva_spawn_sr@242 space_restrictor | 200.20, -1.16, -157.24 | 400/343131 | scripts/spawn_restrictor.script:242 |
| spawn_restrictor.burer_electro_sr1@1795 space_restrictor | -82.11, -2.60, -211.42 | 268/124034 | scripts/spawn_restrictor.script:1795 |
| spawn_restrictor.helm_zasada_sr1@1445 space_restrictor | 53.88, 0.48, -127.28 | 289/226351 | scripts/spawn_restrictor.script:1445 |
