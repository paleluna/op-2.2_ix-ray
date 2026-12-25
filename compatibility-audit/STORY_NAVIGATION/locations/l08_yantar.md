# l08_yantar

Статическая карта, не инструкция телепорта. Координаты — authored center; проходимость и условия проверяются обычной игрой.

## Переходы

| Переход / packet | Центр XYZ | Цель graph / заявленное имя | Story ID | Silent |
|---|---|---|---:|---|
| yantar_to_av_peshera 0x20d191 | 13.501, -3.613, -200.760 | av_peshera (av_peshera) / -373.547, 84.837, 208.230 | 11515 | False |
| exit_to_agroprom_103 0x20d818 | -69.850, 3.838, -362.128 | l03_agroprom (L03_agroprom) / -122.430, 11.380, 185.540 | 9103 | False |
| exit_to_radar_106 0x20d937 | 181.980, 19.408, 83.348 | l10_radar (L10_radar) / -30.963, 2.100, -91.593 | 9106 | False |
| exit_to_brainlab_01 0x216398 | 3.436, -5.593, -12.540 | l08u_brainlab (l08u_brainlab) / 146.514, 36.650, -13.285 | None | False |
| exit_to_rostok_01 0x21aa13 | 216.440, 6.548, -250.478 | l06_rostok (L06_rostok) / -156.874, -11.278, -286.142 | 925 | False |

## Задачи с привязкой / подсказкой

| Задача | ID | Основание | Источник |
|---|---|---|---|
| Анализ укола | prick_analysis | explicit authored target or giver | configs/gameplay/tasks_oksana579.xml:609 |
| Безобразная Эльза | ugly_elza | explicit authored target or giver | configs/gameplay/tasks_oksana579.xml:1409 |
| Взять документы | yan_find_ghost_task | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:3064 |
| Выбраться из лаборатории | yan_kill_brain_task_2 | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:2941 |
| Газовая атака | ohota_suker | explicit authored target or giver | configs/gameplay/tasks_akill.xml:2545 |
| Детектор движения | moving_detector | explicit authored target or giver | configs/gameplay/tasks_akill.xml:2582 |
| Дневник Призрака | treasure_ecolog | explicit authored target or giver | configs/gameplay/tasks_new.xml:304 |
| Документы для Сахарова | yan_scientist_find_case | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1239 |
| Дурман Обыкновенный | dope_ordinary | explicit authored target or giver | configs/gameplay/tasks_oksana579.xml:754 |
| Женские сантименты | female_sentimentality | explicit authored target or giver | configs/gameplay/tasks_oksana579.xml:732 |
| Звуковой сигнал | baty_zadan | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:24 |
| Информация о "Звезде Пророка" | snpt_jupiter3 | explicit authored target or giver | configs/gameplay/tasks_snp.xml:511 |
| Инъекция | kontrik_electro | explicit authored target or giver | configs/gameplay/tasks_akill.xml:4394 |
| Контейнер для эмбрионов | emb_container | explicit authored target or giver | configs/gameplay/tasks_snp.xml:1181 |
| КПК Васильева | sacharov_pda | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2932 |
| КПК Призрака | saharov_pda | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1 |
| Кругом одна вода | sugar_poll_on | explicit authored target or giver | configs/gameplay/tasks_oksana579.xml:227 |
| Крысиные бега | yan_scientist_find_af_dummy_glassbeads | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1219 |
| Курьерская доставка | doc_need | explicit authored target or giver | configs/gameplay/tasks_new.xml:1144 |
| Ленивый контрактник | sugar_contract_on | explicit authored target or giver | configs/gameplay/tasks_oksana579.xml:382 |
| Медсумка Сахарова | sahar_sumka | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:157 |
| Найти документы в лаборатории X16 | bar_x16_documents | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:2189 |
| Научные образцы | saharov_obrazec | explicit authored target or giver | configs/gameplay/tasks_akill.xml:643 |
| Научные трактаты | yan_scientist_books | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1156 |
| Непримиримые дуэлянты | last_duel | explicit authored target or giver | configs/gameplay/tasks_oksana579.xml:1437 |
| Обследование путепровода | snpt_2chaes2 | explicit authored target or giver | configs/gameplay/tasks_snp.xml:439 |
| Отключить пси-излучение | yan_kill_brain_task | identifier hint only | configs/gameplay/tasks_storyline.xml:2907 |
| Охота на контролёров | akill_kontr_yantar | identifier hint only | configs/gameplay/tasks_akill.xml:89 |
| Падшие | yan_kruglov_decoder | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1090 |
| Поговорить с Сахаровым | yan_scientist_return_task | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:3025 |
| Подшивка "Плейбоя" | mil_max_teleport_08 | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:279 |
| Поиск данных: "Гидра" | yan_kruglov_art | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1114 |
| Помощь ученым | yan_scientist_job | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:3102 |
| Последний День Эльзы | last_day_captivity | explicit authored target or giver | configs/gameplay/tasks_oksana579.xml:651 |
| Проникнуть в лабораторию | yan_find_vasilyev_task | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:3041 |
| Пропавшая экспедиция | ara_flash | explicit authored target or giver | configs/gameplay/tasks_new.xml:612 |
| Пропавшая экспедиция | ucen_talk | explicit authored target or giver | configs/gameplay/tasks_new.xml:635 |
| Прощание и всепрощение | farewell_amnesty | explicit authored target or giver | configs/gameplay/tasks_oksana579.xml:1456 |
| Пси-фактор | fantoms_pda | explicit authored target or giver | configs/gameplay/tasks_akill.xml:2190 |
| Ремонт БТР | remont_btr | explicit authored target or giver | configs/gameplay/tasks_akill.xml:5462 |
| Рецепт "Живого сердца" | about_life_heart | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:70 |
| Сделать замеры излучения | yan_find_scientist | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:2963 |
| Сделать замеры излучения | yan_find_scientist_semenov | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:2994 |
| Системный блок | system_ecolog | explicit authored target or giver | configs/gameplay/tasks_new.xml:345 |
| Слёзы Янтаря | amber_tears | explicit authored target or giver | configs/gameplay/tasks_oksana579.xml:1387 |
| Сорвать сделку | upiter_sdelka_task | explicit authored target or giver | configs/gameplay/tasks_buusty.xml:356 |
| Тайник бандита | taynik_bandit_x18 | explicit authored target or giver | configs/gameplay/tasks_akill.xml:1925 |
| Уникальный артефакт | yan_kruglov_green_art | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1135 |
| Установка прибора: Армейские Склады | yan_scientist_teleport_01 | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:216 |
| Установка прибора: Кордон | yan_scientist_teleport_02 | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:230 |
| Установка прибора: Центральная Припять | yan_scientist_teleport_03 | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:244 |
| Установка прибора: ЧАЭС-1 | life_heart_sahar | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:104 |
| Хрупкий союз | volna_union | explicit authored target or giver | configs/gameplay/tasks_akill.xml:2396 |
| Экологическая проблема | sahar_ekolog | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:492 |

## NPC: реальные места из all.spawn

| NPC / profile | XYZ | story ID | Packet |
|---|---|---:|---|
| Черномор / chernomor_zombi / chernomor_zombi | 11.42, 0.28, 15.87 | None | 0x20b9d7 |
| Черномор / yantar_chernomor / yantar_chernomor | 7.58, 0.14, 13.97 | 19028 | 0x20bb9d |
| Батя / yantar_baty / yantar_baty | 38.08, -11.88, -248.90 | 19008 | 0x20c264 |
| yantar_stalk_ranen / yantar_stalk_ranen / yantar_stalk_ranen | 169.58, 4.21, -242.97 | None | 0x20c73f |
| bandit1_na_yantare / bandit1_na_yantare / bandit1_na_yantare | 167.06, 4.12, -239.07 | None | 0x20c95b |
| bandit2_na_yantare / bandit2_na_yantare / bandit2_na_yantare | 165.29, 3.98, -245.31 | None | 0x20cb58 |
| Лёнька Эйнштейн / arhara_ecolog_guard1 / arhara_ecolog_guard1 | 205.85, 6.87, -241.26 | None | 0x20d28d |
| Витя Астроном / arhara_ecolog_guard2 / arhara_ecolog_guard2 | 204.30, 7.06, -239.53 | None | 0x20d50f |
| yantar_stalker_zombied_0000 / yantar_stalker_zombied_0000 / yan_zombied | 146.59, 0.37, -173.79 | None | 0x213f46 |
| yantar_stalker_zombied_0001 / yantar_stalker_zombied_0001 / yan_zombied_veteran | 80.86, -10.56, -270.60 | None | 0x214131 |
| yantar_stalker_zombied_0002 / yantar_stalker_zombied_0002 / yan_zombied | 64.31, -11.17, -255.41 | None | 0x21432b |
| yantar_stalker_zombied_0005 / yantar_stalker_zombied_0005 / yan_zombied_veteran | 41.67, -11.88, -292.68 | None | 0x21451d |
| yantar_stalker_zombied_0007 / yantar_stalker_zombied_0007 / yan_zombied | -55.93, -12.12, -255.93 | None | 0x214717 |
| yantar_stalker_zombied_0008 / yantar_stalker_zombied_0008 / yan_zombied_veteran | -37.42, -11.76, -218.75 | None | 0x214906 |
| ekolog_zombied_zheltuy / ekolog_zombied_zheltuy / ekolog_zombied_zheltuy | 103.77, 1.29, -81.13 | None | 0x214afd |
| yantar_stalker_zombied_0046 / yantar_stalker_zombied_0046 / yan_zombied | 160.07, -7.84, -103.05 | None | 0x214cf3 |
| yantar_gulag_zombies_03 / yantar_gulag_zombies_03 / yan_zombied | 67.88, 0.83, -18.42 | None | 0x214f0d |
| yantar_gulag_zombies_01 / yantar_gulag_zombies_01 / yan_zombied | 59.66, 0.09, -70.61 | None | 0x2150d2 |
| yantar_gulag_zombies_05 / yantar_gulag_zombies_05 / yan_zombied | 13.59, 0.03, -1.36 | None | 0x215297 |
| ekolog_zombi_zelen / ekolog_zombi_zelen / ekolog_zombi_zelen | -86.54, -12.51, -240.87 | None | 0x21555f |
| yantar_stalker_zombied_0021 / yantar_stalker_zombied_0021 / yan_zombied_veteran | -92.98, -9.64, -293.97 | None | 0x21574f |
| yantar_stalker_zombied_0022 / yantar_stalker_zombied_0022 / yan_zombied_veteran | -96.08, -12.28, -260.49 | None | 0x215974 |
| yantar_stalker_zombied_0032 / yantar_stalker_zombied_0032 / yan_zombied | -112.75, -9.30, -272.52 | None | 0x215b6a |
| yantar_stalker_zombied_0044 / yantar_stalker_zombied_0044 / yan_zombied | 9.16, -6.66, -319.20 | None | 0x215d87 |
| yantar_stalker_zombied_0049 / yantar_stalker_zombied_0049 / yan_zombied | 11.39, -7.56, -205.89 | None | 0x215f76 |
| Васильев / yantar_dead_scientist_01 / yan_ecolog_vasilyev | -92.44, -11.46, -278.09 | 903 | 0x217a35 |
| Сахаров / yantar_ecolog_general / yan_general_ecolog | 29.67, -11.72, -272.27 | 902 | 0x217bbc |
| Проф. Круглов / yan_scientist_help / yan_ecolog_help | 33.83, -11.72, -277.01 | 900 | 0x217d73 |
| yantar_stalker_zombied_0003 / yantar_stalker_zombied_0003 / yan_zombied_veteran | 87.80, -10.20, -257.96 | None | 0x217fec |
| yantar_stalker_zombied_0004 / yantar_stalker_zombied_0004 / yan_zombied_veteran | 110.73, -8.09, -234.16 | None | 0x218213 |
| yantar_stalker_zombied_0006 / yantar_stalker_zombied_0006 / yan_zombied_veteran | 128.99, -8.78, -129.10 | None | 0x21843a |
| yantar_stalker_zombied_0009 / yantar_stalker_zombied_0009 / yan_zombied_veteran | 172.28, -8.09, -119.62 | None | 0x218661 |
| yantar_stalker_zombied_0010 / yantar_stalker_zombied_0010 / yan_zombied_veteran | 174.90, -7.89, -86.93 | None | 0x218888 |
| yantar_stalker_zombied_0011 / yantar_stalker_zombied_0011 / yan_zombied_veteran | 155.78, -7.45, -90.65 | None | 0x218aaf |
| yantar_stalker_zombied_0012 / yantar_stalker_zombied_0012 / yan_zombied | 136.11, -8.76, -122.92 | None | 0x218cd6 |
| yantar_stalker_zombied_0013 / yantar_stalker_zombied_0013 / yan_zombied_veteran | 130.53, -1.39, -74.41 | None | 0x218ef5 |
| yantar_stalker_zombied_0014 / yantar_stalker_zombied_0014 / yan_zombied | 116.69, 1.46, -181.43 | None | 0x219203 |
| yantar_gulag_zombies_0000 / yantar_gulag_zombies_0000 / yan_zombied_veteran | 27.70, 0.05, -62.94 | None | 0x219b56 |
| yantar_gulag_zombies_0002 / yantar_gulag_zombies_0002 / yan_zombied_veteran | 30.54, 0.04, 18.60 | None | 0x219d25 |
| yantar_stalker_zombied_0017 / yantar_stalker_zombied_0017 / yan_zombied_veteran | 123.84, -8.78, -182.70 | None | 0x219ef4 |
| yantar_stalker_zombied_0018 / yantar_stalker_zombied_0018 / yan_zombied_veteran | 132.24, -8.73, -125.01 | None | 0x21a10c |
| yantar_stalker_zombied_0019 / yantar_stalker_zombied_0019 / yan_zombied_veteran | 83.15, -10.21, -255.02 | None | 0x21a324 |
| yantar_stalker_zombied_0020 / yantar_stalker_zombied_0020 / yan_zombied_veteran | 53.27, -11.88, -271.30 | None | 0x21a53c |
| Семенов / yantar_semenov / yan_Semenov | 32.78, -11.72, -276.72 | 905 | 0x21d4f4 |
| yantar_stalker_zombied_0023 / yantar_stalker_zombied_0023 / yan_zombied_veteran | 39.18, 0.36, -61.92 | None | 0x21f578 |
| yantar_stalker_zombied_0024 / yantar_stalker_zombied_0024 / yan_zombied_veteran | 13.14, 0.03, -4.79 | None | 0x21f74b |
| yantar_stalker_zombied_0026 / yantar_stalker_zombied_0026 / yan_zombied_veteran | 12.97, 0.04, -50.52 | None | 0x21f91e |
| yantar_stalker_zombied_0027 / yantar_stalker_zombied_0027 / yan_zombied_veteran | -26.18, -18.04, -94.17 | None | 0x21fc4e |
| yantar_stalker_zombied_0029 / yantar_stalker_zombied_0029 / yan_zombied_veteran | -25.00, -18.04, -91.61 | None | 0x21fe3b |
| yantar_stalker_zombied_0030 / yantar_stalker_zombied_0030 / yan_zombied_veteran | -73.74, -18.54, -34.61 | None | 0x220028 |
| yan_stalker / yan_stalker / bar_Stalker_general | -203.74, -18.12, -44.08 | None | 0x2234d4 |
| yantar_stalker_zombied_0015 / yantar_stalker_zombied_0015 / yan_zombied_veteran | 9.71, 0.03, -35.17 | None | 0x223620 |
| yantar_stalker_zombied_0025 / yantar_stalker_zombied_0025 / yan_zombied_veteran | 46.61, 0.22, -33.53 | None | 0x2237fb |
| yantar_stalker_zombied_0031 / yantar_stalker_zombied_0031 / yan_zombied_veteran | 56.84, 0.05, -62.61 | None | 0x2239cf |
| yantar_stalker_zombied_0033 / yantar_stalker_zombied_0033 / yan_zombied_veteran | -7.97, 0.10, -22.10 | None | 0x223baa |
| yan_specnaz_dead / yan_specnaz_dead / sim_soldier_specnaz | -9.09, 0.73, -41.74 | 922 | 0x22553f |
| yantar_stalker_zombied_0028 / yantar_stalker_zombied_0028 / yan_zombied_dolg | -101.88, -8.94, -287.87 | None | 0x229183 |
| yantar_stalker_zombied_0034 / yantar_stalker_zombied_0034 / yan_zombied_dolg | -109.33, -5.83, -293.27 | None | 0x229353 |
| yantar_stalker_zombied_0035 / yantar_stalker_zombied_0035 / yan_zombied_dolg | -109.10, -7.14, -287.61 | None | 0x229523 |
| yantar_stalker_zombied_0036 / yantar_stalker_zombied_0036 / yan_zombied_dolg | -106.39, -7.97, -286.65 | None | 0x2296f3 |
| yantar_stalker_zombied_0037 / yantar_stalker_zombied_0037 / yan_zombied_dolg | -105.77, -8.74, -283.37 | None | 0x2298c3 |

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|
| spawn_cern_stalk_restrictor | -48.93, -11.43, -201.67 | None | cfg=scripts\yan\yan_spawn_cern_stalk_restrictor.ltx | 0x20b3f2 |
| dovel_chernomora_restrictor | 187.68, -7.78, -100.05 | None | active=sr_idle; on_npc_in_zone=19028 \|dovel_chernomora_restrictor\| nil %+dovel_chernomora_done% | 0x20b4ea |
| snayperka_zombi_restrictor | 29.35, -11.69, -280.21 | None | cfg=scripts\yan\yan_snayperka_zombi_restrictor.ltx | 0x20b61a |
| ynt_after_perexod_sms_restrictor | 40.57, -11.88, -253.84 | None | cfg=scripts\yan\yan_after_perexod_sms_restrictor.ltx | 0x20b710 |
| spawn_chernomor_restrictor | 97.25, -0.02, -37.66 | None | active=sr_idle; on_actor_inside={+yantar_kontroller_yazva_spawn} sr_idle@time | 0x20c009 |
| baty_otlet_heli_restrictor | 34.59, -11.88, -251.69 | None | active=sr_idle; on_npc_in_zone=19008 \|baty_otlet_heli_restrictor\| nil %+baty_otlet_heli =arhara_dialog.delete_yantar_baty% | 0x20c408 |
| yantar_sms_barmen_restrictor | 45.84, -11.88, -272.26 | None | active=sr_idle; on_actor_inside={+have_listok} nil %=arhara_dialog.yan_sms_barmen +sms_barmen_otvet% | 0x20ce25 |
| sms_barm_otvet_restr | 104.88, -8.85, -213.92 | None | active=sr_idle; on_actor_inside={+sms_barmen_otvet} nil %=arhara_dialog.yan_barmen_otvet% | 0x20cf5b |
| yantar_rostok_band5_prerestrictor | -86.44, -0.28, -200.43 | None | active=sr_idle; on_actor_inside=nil %+rostok_band5_prespawn% | 0x20d07e |
| camp_fire_0001 | 94.62, 0.56, -2.99 | None |  | 0x20ec05 |
| camp_fire_0000 | 60.50, 2.43, -48.78 | None |  | 0x20ee9e |
| camp_fire_0002 | 44.10, 0.89, -65.05 | None |  | 0x20f137 |
| camp_fire_0003 | -9.31, 0.68, -19.86 | None |  | 0x20f3d0 |
| camp_fire_0004 | 5.70, 7.45, -10.32 | None |  | 0x20f669 |
| camp_fire_0005 | 36.94, 0.81, 14.37 | None |  | 0x20f902 |
| camp_fire_0006 | -0.37, 2.62, -41.66 | None |  | 0x20fb9b |
| camp_fire_0007 | -6.53, 1.83, -35.31 | None |  | 0x20fe34 |
| camp_fire_0008 | 160.10, -5.73, -89.75 | None |  | 0x2100cd |
| camp_fire_0009 | -56.16, -18.12, -21.55 | None |  | 0x210366 |
| camp_fire_0010 | 116.62, 2.64, -129.13 | None |  | 0x21098c |
| camp_fire_0011 | -13.57, 1.67, -0.62 | None |  | 0x210c25 |
| camp_fire_0012 | -26.49, -17.89, -73.22 | None |  | 0x210ebe |
| camp_fire_0013 | -54.09, -17.16, -33.60 | None |  | 0x211157 |
| camp_fire_0014 | -56.51, -17.08, -64.01 | None |  | 0x2113f0 |
| camp_fire_0015 | -71.73, -17.40, -95.51 | None |  | 0x211689 |
| camp_fire_0016 | -84.88, -18.55, -74.90 | None |  | 0x211922 |
| camp_fire_0017 | -113.06, -18.55, -96.25 | None |  | 0x211bbb |
| camp_fire_0018 | -145.00, -18.00, -64.33 | None |  | 0x211e54 |
| camp_fire_0019 | -160.50, -18.03, -44.17 | None |  | 0x2120ed |
| camp_fire_0020 | -201.59, -17.46, -44.15 | None |  | 0x212386 |
| camp_fire_0021 | -245.29, -18.27, -44.14 | None |  | 0x21261f |
| camp_fire_0022 | 25.05, -2.85, -47.65 | None |  | 0x2128b8 |
| camp_fire_0023 | -85.02, -16.79, -189.66 | None |  | 0x212b51 |
| camp_fire_0024 | -57.00, -18.55, -135.39 | None |  | 0x212dea |
| camp_fire_0025 | -24.61, -18.39, -118.87 | None |  | 0x213083 |
| camp_fire_0026 | -13.52, -17.83, -98.13 | None |  | 0x21331c |
| camp_fire_0027 | -77.74, -18.55, -36.38 | None |  | 0x2135b5 |
| camp_fire_0028 | -2.26, -8.46, -12.92 | None |  | 0x21384e |
| camp_fire_0029 | -65.76, -18.49, -160.30 | None |  | 0x213ae7 |
| camp_fire_0030 | -144.63, -18.55, -94.41 | None |  | 0x213d80 |
| yan_zombied_respawn_05 | -2.07, 0.32, -10.94 | None | active=sr_idle; on_actor_inside=%+yan_zombied_respawn_05% | 0x2165b6 |
| yan_spawn_snork_3 | 38.80, -0.85, -57.83 | None | active=sr_idle; on_actor_inside=%+yan_zombied_respawn_03% | 0x2166db |
| yan_spawn_snork_4 | 11.27, -0.85, -34.97 | None | active=sr_idle; on_actor_inside=%+yan_zombied_respawn_04% | 0x216819 |
| yantar_psi_radiotion_30 | 0.85, 20.73, -10.82 | None | cfg=scripts\yan\yan_psi_radiotion_30.ltx | 0x216957 |
| yantar_psi_radiotion_5 | 0.85, 20.73, -10.82 | None | cfg=scripts\yan\yan_psi_radiotion_5.ltx | 0x216a40 |
| yantar_psi_radiotion_55 | 0.85, 20.73, -10.82 | None | cfg=scripts\yan\yan_psi_radiotion_55.ltx | 0x216b27 |
| yantar_tunnel_start | -247.87, -17.80, -43.09 | None | active=sr_idle; on_actor_inside=%+yantar_tunnel_start% | 0x216c10 |
| yantar_tunnel_finish | -84.70, -4.63, -208.17 | 921 | active=sr_idle; on_actor_inside={+yantar_tunnel_start -yantar_tunnel_finish} nil %+yantar_tunnel_finish =yan_saharov_message_3% | 0x216d2f |
| yan_ecolog_spam_space_restrictor | 170.45, 13.16, -164.02 | None | cfg=scripts\yan\yan_ecolog_spam_space_restrictor.ltx | 0x216ef9 |
| yan_ucheniy_talk | 31.43, -11.72, -272.44 | None | active=sr_idle@1; on_actor_inside=sr_idle@2 %+yan_actor_talk_ucheniy% | 0x216ff7 |
| yan_bunker_door_1_zone | 42.82, -11.88, -272.31 | None | active=sr_idle; on_actor_inside=%+yan_bunker_door_1_open% | 0x217169 |
| yantar_scientist_extra_task_restr | 43.08, -11.88, -272.36 | None | active=sr_idle; on_actor_inside=%=scientist_extra_task% | 0x2172bb |
| yantar_bunker_space_restrictor | 32.27, -11.00, -272.78 | None | active=sr_light | 0x2173e9 |
| yan_bunker_door_2_zone | 37.55, -10.92, -274.49 | None | active=sr_idle; on_actor_inside=%+yan_bunker_door_2_open +yantar_scientists_talk% | 0x2174fe |
| yan_spawn_snork_6 | 31.76, -0.85, 10.35 | None | active=sr_idle; on_actor_inside=%+yan_zombied_respawn_06% | 0x217699 |
| yan_spawn_snork_5 | 86.43, 0.03, 11.84 | None | active=sr_idle; on_actor_inside=%+yan_zombied_respawn_05% | 0x2177d7 |
| yan_spawn_snork_7 | 62.52, -0.85, -1.51 | None | active=sr_idle; on_actor_inside=%+yan_zombied_respawn_07% | 0x2178f7 |
| test_space_restrictor | 231.55, 6.35, -264.71 | None | cfg=scripts\yan\yan_sleep_restrictor.ltx | 0x217ee5 |
| yan_spawn_01 | -8.92, -0.85, -8.02 | None | active=sr_idle; on_actor_inside=%+yan_zombied_respawn_08% | 0x2190e8 |
| yan_zombie_zone_mapspot | 61.19, 0.99, -15.01 | 906 |  | 0x2193ee |
| yan_mapspot_from_vasiliev | -1.55, 0.32, -13.86 | 907 |  | 0x2194a5 |
| yantar_snork_restrictor_1 | 0.95, 10.26, 8.05 | None |  | 0x21955e |
| yantar_snork_restrictor_2 | 24.49, 6.04, -18.18 | None |  | 0x219637 |
| yantar_snork_restrictor_3 | 34.29, 8.29, -57.72 | None |  | 0x219710 |
| yantar_snork_restrictor_4 | -8.01, 4.88, -41.65 | None |  | 0x2197e9 |
| yantar_snork_restrictor_0000 | -1.11, 4.85, -22.03 | None |  | 0x2198c2 |
| yantar_snork_restrictor_0001 | 90.68, 6.41, -11.89 | None |  | 0x21999e |
| yantar_snork_restrictor_0002 | 32.21, 6.54, 34.30 | None |  | 0x219a7a |
| yantar_tunnel_restrictor_2 | -51.56, -19.55, -32.20 | None |  | 0x21a754 |
| yantar_tunnel_restrictor_3 | -39.82, -19.55, -129.66 | None |  | 0x21a82e |
| yantar_tunnel_restrictor_4 | -179.88, -19.55, -69.98 | None |  | 0x21a908 |
| yan_bunker_door_zomby_restrictor | 42.89, -11.88, -272.25 | None |  | 0x21ab4d |
| yan_to_deadcity_restrictor | -43.37, 0.84, 22.12 | None |  | 0x21dc3f |
| yan_helmet | 24.17, -10.86, -271.94 | 920 |  | 0x21dd19 |
| yan_space_restrictor | 175.80, 12.80, -161.00 | None | active=sr_idle; on_info={+cit_jail_start_waking} nil %+cit_leave_forever% | 0x21deae |
| yan_spawn_giand_1 | -47.53, -19.09, -118.38 | None | active=sr_idle; on_actor_inside=nil %+yan_giant_spawner_01 =play_snd_from_obj(924:monsters\giant\giant_underground_0)% | 0x21faf1 |
| yan_space_restrictor_0000 | -99.91, -18.60, -97.21 | None | active=sr_idle; on_actor_inside=nil %+yan_tonnel_snork_spawn_1% | 0x2243db |
| yan_space_restrictor_0001 | -146.31, -19.09, -69.95 | None | active=sr_idle; on_actor_inside=nil %+yan_tonnel_snork_spawn_2% | 0x224509 |
| yan_space_restrictor_0002 | -55.62, -18.68, -40.53 | None | active=sr_idle; on_actor_inside=nil %+yan_tonnel_snork_spawn_3% | 0x224637 |
| yan_space_restrictor_0003 | -55.76, -19.09, -91.44 | None | active=sr_idle; on_actor_inside=nil %+yan_tonnel_snork_spawn_4% | 0x2249cb |
| yan_space_restrictor_0004 | 167.63, 13.21, -170.42 | None | active=sr_idle; on_info={+bar_rescue_research_start} nil | 0x225784 |
| yantar_space_restrictor_0000 | 43.08, -11.88, -272.36 | None | active=sr_idle; on_actor_inside={+yan_find_scientist_start +yan_kruglov_after_actor} nil %+yan_scientist_point_to_1% , {+yan_find_scientist_semenov_start +yan_kruglov_after_actor} nil %+yan_scientist_point_to_1% | 0x229a93 |
| yan_campfire1_restr | 53.18, -11.63, -260.14 | None |  | 0x22a341 |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
| chess_rest.farewell_hero_10@333 space_restrictor | 55.17, -11.88, -271.78 | 1480/67754 | scripts/chess_rest.script:333 |
| chess_rest.farewell_hero_11@338 space_restrictor | 51.77, -11.88, -294.58 | 1480/65838 | scripts/chess_rest.script:338 |
| chess_rest.farewell_hero_12@343 space_restrictor | 35.74, -11.91, -296.80 | 1479/56763 | scripts/chess_rest.script:343 |
| chess_rest.farewell_hero_13@348 space_restrictor | 13.91, -11.88, -297.24 | 1479/45800 | scripts/chess_rest.script:348 |
| chess_rest.farewell_hero_14@353 space_restrictor | -2.31, -11.88, -282.79 | 1448/38082 | scripts/chess_rest.script:353 |
| chess_rest.farewell_hero_15@358 space_restrictor | 3.87, -11.88, -264.03 | 1448/41235 | scripts/chess_rest.script:358 |
| chess_rest.farewell_hero_16@363 space_restrictor | 25.23, -11.88, -246.18 | 1478/51274 | scripts/chess_rest.script:363 |
| chess_rest.farewell_hero_1@288 space_restrictor | 34.35, -11.72, -278.55 | 1480/56084 | scripts/chess_rest.script:288 |
| chess_rest.farewell_hero_2@293 space_restrictor | 55.17, -11.88, -271.78 | 1480/67754 | scripts/chess_rest.script:293 |
| chess_rest.farewell_hero_3@298 space_restrictor | 51.77, -11.88, -294.58 | 1480/65838 | scripts/chess_rest.script:298 |
| chess_rest.farewell_hero_4@303 space_restrictor | 35.74, -11.91, -296.80 | 1479/56763 | scripts/chess_rest.script:303 |
| chess_rest.farewell_hero_5@308 space_restrictor | 13.91, -11.88, -297.24 | 1479/45800 | scripts/chess_rest.script:308 |
| chess_rest.farewell_hero_6@313 space_restrictor | -2.31, -11.88, -282.79 | 1448/38082 | scripts/chess_rest.script:313 |
| chess_rest.farewell_hero_7@318 space_restrictor | 3.87, -11.88, -264.03 | 1448/41235 | scripts/chess_rest.script:318 |
| chess_rest.farewell_hero_8@323 space_restrictor | 25.23, -11.88, -246.18 | 1478/51274 | scripts/chess_rest.script:323 |
| chess_rest.farewell_hero_9@328 space_restrictor | 49.80, -11.79, -254.73 | 1480/64823 | scripts/chess_rest.script:328 |
| chess_rest.restrictor_mistake_resident@122 space_restrictor | 40.39, -11.69, -272.31 | 1480/59226 | scripts/chess_rest.script:122 |
| chess_rest.restrictor_yantar@2 space_restrictor | 28.76, -11.88, -284.73 | 1479/53156 | scripts/chess_rest.script:2 |
| chess_rest.restrictor_yantar_1@8 space_restrictor | 62.74, -11.86, -269.87 | 1480/72295 | scripts/chess_rest.script:8 |
| chess_rest.restrictor_yantar_2@14 space_restrictor | 50.26, -11.88, -275.66 | 1480/65142 | scripts/chess_rest.script:14 |
| chess_rest.tear_restriktor@264 space_restrictor | -52.14, -12.31, -255.69 | 1454/20944 | scripts/chess_rest.script:264 |
| chess_rest.tear_restriktor@267 space_restrictor | 126.45, -3.08, 42.37 | 1523/109689 | scripts/chess_rest.script:267 |
| chess_rest.tear_restriktor@270 space_restrictor | -0.13, 20.73, -10.70 | 1525/39364 | scripts/chess_rest.script:270 |
| dolg_btr.petrenko_compas_done@131 space_restrictor | 73.13, -11.11, -277.58 | 1480/77715 | scripts/akill/dolg_btr.script:131 |
| spawn_restrictor.crazy_surgery_x16_sr1@731 space_restrictor | -0.17, 0.31, -12.37 | 1525/39353 | scripts/spawn_restrictor.script:731 |
| spawn_restrictor.create_sr12@2193 space_restrictor | 70.54, 0.08, 53.52 | 1527/23064 | scripts/spawn_restrictor.script:2193 |
| spawn_restrictor.grom_poison_sr@2050 space_restrictor | 27.64, -10.94, -280.30 | 1480/54978 | scripts/spawn_restrictor.script:2050 |
| spawn_restrictor.ktdt3_sr1@152 space_restrictor | -67.09, 1.25, -154.02 | 1490/15216 | scripts/spawn_restrictor.script:152 |
| spawn_restrictor.survival_quest_sr1@1454 space_restrictor | 43.58, 0.02, -13.32 | 1507/61259 | scripts/spawn_restrictor.script:1454 |
| xr_effects.create_sr13@2211 space_restrictor | 41.42, 0.24, -101.44 | 1513/77962 | scripts/xr_effects.script:2211 |
