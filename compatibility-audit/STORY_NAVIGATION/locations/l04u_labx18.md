# l04u_labx18

Статическая карта, не инструкция телепорта. Координаты — authored center; проходимость и условия проверяются обычной игрой.

## Переходы

| Переход / packet | Центр XYZ | Цель graph / заявленное имя | Story ID | Silent |
|---|---|---|---:|---|
| x18_level_changer_to_warlab 0x17b7cf | 39.786, -6.331, -37.561 | warlab (warlab) / -9.142, -13.758, 14.757 | 97098 | False |
| exit_to_darkvalley_01 0x189bab | -2.127, 10.561, -13.890 | l04_darkvalley (l04_darkvalley) / 122.864, -2.870, -255.920 | 453 | False |

## Задачи с привязкой / подсказкой

| Задача | ID | Основание | Источник |
|---|---|---|---|
| Открыть дверь в командный центр | dar_codedoor_2 | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:2742 |
| Открыть кодовую дверь | dar_codedoor_1 | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:2719 |

## NPC: реальные места из all.spawn

| NPC / profile | XYZ | story ID | Packet |
|---|---|---:|---|
| x18_gorit1 / x18_gorit1 / x18_gorit1 | 20.11, 4.19, -0.70 | None | 0x17aa4e |
| x18_gorit2 / x18_gorit2 / x18_gorit2 | 24.21, 4.19, 4.18 | None | 0x17ac0a |
| x18_gorit3 / x18_gorit3 / x18_gorit2 | 24.21, 4.19, 4.18 | None | 0x17adc6 |
| x18_gorit4 / x18_gorit4 / x18_gorit4 | 24.21, 4.19, 4.18 | None | 0x17af82 |
| x18_gorit5 / x18_gorit5 / x18_gorit5 | 24.21, 4.19, 4.18 | None | 0x17b13e |
| dar_stalker0000 / dar_stalker0000 / dar_corpse_kalugin | 24.94, 4.19, 18.68 | 450 | 0x18153b |
| dar_stalker0001 / dar_stalker0001 / dar_corpse | 31.56, 4.19, 11.22 | None | 0x181c8b |
| dar_stalker / dar_stalker / dar_corpse | 0.76, 9.47, -2.72 | None | 0x181dc6 |
| dar_stalker0000_0000 / dar_stalker0000_0000 / bar_ecolog_guard | 19.60, -16.35, 75.60 | 451 | 0x189ced |
| dar_stalker_0000 / dar_stalker_0000 / dar_military_scout | -0.73, 4.19, -12.62 | None | 0x18a9c5 |
| dar_stalker_0002 / dar_stalker_0002 / dar_military_scout | -8.20, 4.19, -9.09 | None | 0x18ab19 |
| dar_stalker_0004 / dar_stalker_0004 / dar_military_scout | 3.18, 4.19, 0.46 | None | 0x18ac6d |
| dar_stalker_0005 / dar_stalker_0005 / dar_military_scout | -3.51, 9.37, -9.04 | None | 0x18adc1 |

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|
| x18_proverka_art1_vhod_restrictor | -3.91, 9.39, -7.05 | None | active=sr_idle; on_actor_inside=nil %=arhara_dialog.laba_dell_art =arhara_dialog.laba_bul =arhara_dialog.laba_skan_arts_sms1% | 0x17a22e |
| x18_proverka_art2_lestn_restrictor | -6.30, -3.31, -12.60 | None | active=sr_idle; on_actor_inside=nil %=arhara_dialog.laba_dell_art =arhara_dialog.laba_bul =arhara_dialog.laba_skan_arts_sms2% | 0x17a382 |
| x18_proverka_art3_gigant_restrictor | 1.69, -14.18, 29.40 | None | active=sr_idle; on_actor_inside=nil %=arhara_dialog.laba_dell_art =arhara_dialog.laba_bul% | 0x17a91b |
| spawn_goryt1_restrictor | 14.46, 4.19, -9.63 | None | active=sr_idle; on_actor_inside=nil %+spawn_goryt% | 0x17b303 |
| spawn_goryt2_restrictor | 15.94, 4.21, 15.77 | None | active=sr_idle; on_actor_inside=nil %+spawn_goryt% | 0x17b402 |
| labx18_btr_space_restrictor | 16.40, -6.62, -14.49 | None | active=sr_idle; on_actor_inside=nil %+dark_btr_prespawn =arhara_dialog.vrag_speznaza% | 0x17b6a9 |
| my_sr_x18 | 0.82, -10.82, 19.53 | None | active=sr_idle; on_actor_inside={+kostya_x18_taynik_have} nil %=play_snd_from_obj(9807:ambient\x18\h_tal5)% | 0x17b8ae |
| my_sr2_x18 | -0.42, -10.81, -14.54 | None | active=sr_idle; on_actor_inside={+kostya_x18_taynik_have} nil %=play_snd_from_obj(9807:ambient\random\rnd_scr2)% | 0x17b9f9 |
| dar_poltergeist_territory | 22.79, -6.92, -21.40 | None |  | 0x189e8b |
| dar_com_center_tushkano_rest | 41.46, -6.36, -25.07 | None |  | 0x18a47e |
| dar_poltergeist_tele_restr | -29.63, -10.91, -18.13 | None |  | 0x18a7e4 |
| dar_poltergeist_tele_round_restr | -21.52, -8.81, 10.84 | None |  | 0x18b2c9 |
| second_door_marker | 23.30, -10.81, -3.40 | 433 | active=sr_idle; on_actor_inside=nil %+dar_door2_closed% | 0x18bb9c |
| dar_space_restrictor_0001 | -0.98, 4.19, -10.30 | 432 | active=sr_idle; on_actor_inside=nil %+dar_door1_closed% | 0x18bccc |
| x18_sound_restrictor | -4.97, 8.09, 0.73 | None | active=sr_idle; on_actor_inside=ph_sound | 0x18dd60 |
| x18_sound_restrictor_0001 | 5.78, 4.19, 7.84 | None | active=sr_idle; on_actor_inside=ph_sound | 0x18debc |
| x18_sound_restrictor_0002 | -7.00, 4.19, -3.09 | None | active=sr_idle; on_actor_inside=ph_sound | 0x18e01e |
| x18_sound_restrictor_0003 | -6.68, 5.02, 7.72 | None | active=sr_idle; on_actor_inside=ph_sound | 0x18e17f |
| x18_sound_restrictor_0004 | 17.49, 5.31, -12.10 | None | active=sr_idle; on_actor_inside=ph_sound | 0x18e2e1 |
| x18_sound_restrictor_0005 | 18.47, 4.19, -4.17 | None | active=sr_idle; on_actor_inside=ph_sound | 0x18e442 |
| x18_sound_restrictor_0006 | 3.04, 4.19, 15.23 | None | active=sr_idle; on_actor_inside=ph_sound | 0x18e5a3 |
| x18_sound_restrictor_0007 | -0.80, -10.81, -8.63 | None | active=sr_idle; on_actor_inside=ph_sound | 0x18e984 |
| x18_sound_restrictor_0008 | -2.19, -10.81, 19.63 | None | active=sr_idle; on_actor_inside=ph_sound | 0x18eae5 |
| x18_sound_restrictor_0009 | 40.24, -6.36, -19.79 | None | active=sr_idle; on_actor_inside=ph_sound | 0x18ec46 |
| x18_poltergeist_door_closer | 21.77, -6.92, -23.06 | None | cfg=scripts\x18\x18_poltergeist_door_closer.ltx | 0x18f0d7 |
| dar_angar_gigant_territory | 11.56, -11.25, 57.32 | None |  | 0x1945ca |
| x18_sound_restrictor_0000 | 6.41, 4.20, -7.80 | None | active=sr_idle; on_actor_inside=ph_sound | 0x1946a4 |
| x18_sound_restrictor_0010 | -2.79, 0.27, -13.99 | None | active=sr_idle; on_actor_inside=ph_sound | 0x194806 |
| x18_sound_restrictor_0011 | -28.30, -10.81, -3.74 | None | active=sr_idle; on_actor_inside=ph_sound | 0x194967 |
| x18_sound_restrictor_0012 | -18.39, -11.11, 4.60 | None | active=sr_idle; on_actor_inside=ph_sound | 0x194ac8 |
| level_prefix_space_restrictor_0000 | 29.54, -10.81, -5.58 | None | active=sr_idle; on_info={+dar_door3_free} nil, {+dar_door3_closed} sr_idle@2 | 0x194c29 |
| level_prefix_space_restrictor_0002 | 29.54, -10.81, -5.58 | None | active=sr_idle; on_info={+dar_door3_free} nil, {+dar_door3_closed} sr_idle@2 | 0x194e01 |
| level_prefix_space_restrictor_0003 | 29.54, -10.81, -5.58 | None | active=sr_idle; on_info={+dar_door3_free} nil, {+dar_door3_closed} sr_idle@2 | 0x194fd9 |
| level_prefix_space_restrictor_0004 | 29.54, -10.81, -5.58 | None | active=sr_idle; on_info={+dar_door3_free} nil, {+dar_door3_closed} sr_idle@2 | 0x1951b0 |
| level_prefix_space_restrictor_0006 | 29.54, -10.81, -5.58 | None | active=sr_idle; on_info={+dar_door3_free} nil, {+dar_door3_closed} sr_idle@2 | 0x195388 |
| dar_space_restrictor_0002 | 27.93, -9.23, -10.16 | None | active=ph_idle; on_info={+dar_door3_free} nil, {+dar_door3_closed} ph_idle@2 | 0x195560 |
| dar_close_door_zone | 14.07, -10.82, -22.31 | None |  | 0x19aebb |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
| chess_rest.direction_restrictor_x18@144 space_restrictor | -7.92, 9.32, -1.42 | 1110/1841 | scripts/chess_rest.script:144 |
| chess_rest.restrictor_fritz@20 space_restrictor | -2.21, 4.19, 6.88 | 1125/2429 | scripts/chess_rest.script:20 |
| chess_rest.restrictor_x18@51 space_restrictor | -7.92, 9.32, -1.42 | 1110/1841 | scripts/chess_rest.script:51 |
| spawn_restrictor.create_sr10@2170 space_restrictor | -1.98, -10.82, 19.75 | 1144/2451 | scripts/spawn_restrictor.script:2170 |
| spawn_restrictor.create_sr11@2181 space_restrictor | -0.46, -10.82, -8.19 | 1134/2676 | scripts/spawn_restrictor.script:2181 |
| spawn_restrictor.create_sr7@2160 space_restrictor | -0.76, 4.35, -10.84 | 1127/2671 | scripts/spawn_restrictor.script:2160 |
| spawn_restrictor.poisk_partizan_sr1@1464 space_restrictor | -7.26, 9.31, -2.74 | 1110/1895 | scripts/spawn_restrictor.script:1464 |
| xr_effects.create_sr8@2141 space_restrictor | -0.84, -10.82, -9.82 | 1134/2672 | scripts/xr_effects.script:2141 |
| xr_effects.create_sr9@2151 space_restrictor | -0.64, -10.76, -10.32 | 1133/2670 | scripts/xr_effects.script:2151 |
