# Ветка tasks_storyline

Файл активной регистрации. Принадлежность ветке не означает обязательность, порядок или достижимость. Для каждого задания — исходный ID, info-start, objective и явные item/callback effects.

## "Изумрудная медуза" — strelok_pda2
- Источник: configs/gameplay/tasks_storyline.xml:166.
- Локации: l11_pripyat.
- Запуск через info: strelok_pda2_start.
- Цель 0: strelok_pda2_done: completion_condition (configs/gameplay/tasks_storyline.xml:168)
- Цель 1: sak_dialog.strelok_pda2_have: completion_condition; strelok_pda2_have: gives_on_completion; gar_secret_0010: target_story_id (configs/gameplay/tasks_storyline.xml:174)
- Цель 2: strelok_pda2_done: completion_condition; Doktor: target_story_id (configs/gameplay/tasks_storyline.xml:181)
- Явные предметы: af_medusa_green count=1 (scripts/sak_dialog.script:685)

## "Ночная звезда" — esc_test_art_task
- Источник: configs/gameplay/tasks_storyline.xml:1696.
- Локации: l01_escape.
- Запуск через info: kvest_art_started.
- Цель 0: test_quest_art_otdan: completion_condition (configs/gameplay/tasks_storyline.xml:1698)
- Цель 1: test_quest_art_vziat: completion_condition (configs/gameplay/tasks_storyline.xml:1703)
- Цель 2: test_quest_art_otdan: completion_condition; Escape_Trader: target_story_id (configs/gameplay/tasks_storyline.xml:1708)
- Эффекты callback (не гарантированная награда): gives_item arc_art_box_1basic count=default_or_computed (scripts/escape_dialog.script:13)

## "Рубиновая батарейка" — doktor_teleport_11
- Источник: configs/gameplay/tasks_storyline.xml:404.
- Локации: l11_pripyat.
- Запуск через info: doktor_teleport_11_start.
- Цель 0: doktor_teleport_11_done: completion_condition (configs/gameplay/tasks_storyline.xml:406)
- Цель 1: sak_dialog.dummy_battery_red_have: completion_condition; doktor_teleport_11_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:412)
- Цель 2: doktor_teleport_11_done: completion_condition; Doktor: target_story_id (configs/gameplay/tasks_storyline.xml:417)
- Явные предметы: af_dummy_battery_red count=1 (scripts/sak_dialog.script:739)

## "Рубиновая плёнка" — doktor_teleport_12
- Источник: configs/gameplay/tasks_storyline.xml:425.
- Локации: l11_pripyat.
- Запуск через info: doktor_teleport_12_start.
- Цель 0: doktor_teleport_12_done: completion_condition (configs/gameplay/tasks_storyline.xml:427)
- Цель 1: sak_dialog.dummy_pellicle_red_have: completion_condition; doktor_teleport_12_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:433)
- Цель 2: doktor_teleport_12_done: completion_condition; Doktor: target_story_id (configs/gameplay/tasks_storyline.xml:438)
- Явные предметы: af_dummy_pellicle_red count=1 (scripts/sak_dialog.script:745)

## "Рубиновая пружина" — doktor_teleport_10
- Источник: configs/gameplay/tasks_storyline.xml:384.
- Локации: l11_pripyat.
- Запуск через info: doktor_teleport_10_start.
- Цель 0: doktor_teleport_10_done: completion_condition (configs/gameplay/tasks_storyline.xml:386)
- Цель 1: doktor_teleport_10_have: completion_condition (configs/gameplay/tasks_storyline.xml:392)
- Цель 2: doktor_teleport_10_done: completion_condition; Doktor: target_story_id (configs/gameplay/tasks_storyline.xml:396)

## bar_dolg_svoboda_leader_kill_quest — bar_dolg_svoboda_leader_kill_quest
- Источник: configs/gameplay/tasks_storyline.xml:2162.
- Локации: l05_bar, l07_military.
- Запуск через info: bar_kill_svoboda_leader_start.
- Цель 0: bar_kill_svoboda_leader_done: completion_condition (configs/gameplay/tasks_storyline.xml:2164)
- Цель 1: mil_kill_svoboda_leader_killed: completion_condition; mil_Svoboda_leader: target_story_id (configs/gameplay/tasks_storyline.xml:2169)
- Цель 2: mil_kill_svoboda_leader_killed: completion_condition; mil_Svoboda_leader: target_story_id (configs/gameplay/tasks_storyline.xml:2175)
- Цель 3: bar_kill_svoboda_leader_done: completion_condition; bar_dolg_general_voronin: target_story_id (configs/gameplay/tasks_storyline.xml:2181)

## bar_dolg_test_quest — bar_dolg_test_quest
- Источник: configs/gameplay/tasks_storyline.xml:2113.
- Локации: l05_bar.
- Запуск через info: bar_dolg_veteran_start.
- Цель 0: bar_dolg_veteran_done: completion_condition (configs/gameplay/tasks_storyline.xml:2115)
- Цель 1: bar_arena_pseudodog_defeated: completion_condition (configs/gameplay/tasks_storyline.xml:2120)
- Цель 2: bar_dolg_veteran_done: completion_condition; bar_dolg_captain_ivancov: target_story_id (configs/gameplay/tasks_storyline.xml:2124)

## pl_task_1 — pl_task_1
- Источник: configs/gameplay/tasks_storyline.xml:1332.
- Локации: не подтверждено.
- Запуск через info: неявный/скриптовый.
- Цель 0: yan_labx16_switcher_3_off: completion_condition (configs/gameplay/tasks_storyline.xml:1334)
- Цель 1: yan_labx16_switcher_1_off: completion_condition (configs/gameplay/tasks_storyline.xml:1339)
- Цель 2: yan_labx16_switcher_2_off: completion_condition (configs/gameplay/tasks_storyline.xml:1343)

## pl_task_2 — pl_task_2
- Источник: configs/gameplay/tasks_storyline.xml:1348.
- Локации: не подтверждено.
- Запуск через info: неявный/скриптовый.
- Цель 0: yan_labx16_switcher_2_off: completion_condition (configs/gameplay/tasks_storyline.xml:1350)
- Цель 1: yan_labx16_switcher_2_off: completion_condition; yan_labx16switcher_lamp2: target_story_id (configs/gameplay/tasks_storyline.xml:1355)

## pl_task_3 — pl_task_3
- Источник: configs/gameplay/tasks_storyline.xml:1362.
- Локации: не подтверждено.
- Запуск через info: неявный/скриптовый.
- Цель 0: yan_labx16_switcher_3_off: completion_condition (configs/gameplay/tasks_storyline.xml:1364)
- Цель 1: yan_labx16_switcher_3_off: completion_condition; yan_labx16switcher_lamp3: target_story_id (configs/gameplay/tasks_storyline.xml:1369)

## task_1 — task_1
- Источник: configs/gameplay/tasks_storyline.xml:1378.
- Локации: l01_escape.
- Запуск через info: неявный/скриптовый.
- Цель 0: нет literal условных полей (configs/gameplay/tasks_storyline.xml:1380)
- Цель 1: Escape_Trader: target_story_id (configs/gameplay/tasks_storyline.xml:1384)
- Цель 2: Escape_Tutorial_Artefact: target_story_id (configs/gameplay/tasks_storyline.xml:1389)

## task_2 — task_2
- Источник: configs/gameplay/tasks_storyline.xml:1396.
- Локации: не подтверждено.
- Запуск через info: неявный/скриптовый.
- Цель 0: нет literal условных полей (configs/gameplay/tasks_storyline.xml:1398)
- Цель 1: Escape_anomaly_field: target_story_id (configs/gameplay/tasks_storyline.xml:1402)
- Цель 2: Escape_blockpost_case: target_story_id (configs/gameplay/tasks_storyline.xml:1407)

## task_3 — task_3
- Источник: configs/gameplay/tasks_storyline.xml:1414.
- Локации: l01_escape.
- Запуск через info: неявный/скриптовый.
- Цель 0: нет literal условных полей (configs/gameplay/tasks_storyline.xml:1416)
- Цель 1: Escape_bridge_stalkers: target_story_id (configs/gameplay/tasks_storyline.xml:1420)
- Цель 2: Escape_dinamite: target_story_id (configs/gameplay/tasks_storyline.xml:1425)

## user defined map location — user_task
- Источник: configs/gameplay/tasks_storyline.xml:1322.
- Локации: не подтверждено.
- Запуск через info: неявный/скриптовый.
- Цель 0: нет literal условных полей (configs/gameplay/tasks_storyline.xml:1324)

## Аптечки для Лиса — esc_fox_medkit
- Источник: configs/gameplay/tasks_storyline.xml:599.
- Локации: l01_escape.
- Запуск через info: esc_fox_medkit_start.
- Цель 0: esc_fox_medkit_done: completion_condition (configs/gameplay/tasks_storyline.xml:601)
- Цель 1: sak_dialog.esc_fox_medkit_have: completion_condition; esc_fox_medkit_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:607)
- Цель 2: esc_fox_medkit_done: completion_condition; Escape_stalker_from_raid: target_story_id (configs/gameplay/tasks_storyline.xml:612)
- Явные предметы: medkit count=10 (scripts/sak_dialog.script:893); medkit_army count=10 (scripts/sak_dialog.script:893); medkit_scientic count=10 (scripts/sak_dialog.script:893)

## Бритва Волка — esc_test_britva_task
- Источник: configs/gameplay/tasks_storyline.xml:1446.
- Локации: l01_escape.
- Запуск через info: info_huy_start.
- Цель 0: info_huy_done: completion_condition (configs/gameplay/tasks_storyline.xml:1448)
- Цель 1: new_dialog.kvest_britva_have: completion_condition; info_huy_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:1453)
- Цель 2: info_huy_done: completion_condition; Escape_novice_lager_volk: target_story_id (configs/gameplay/tasks_storyline.xml:1458)
- Явные предметы: britva count=default_or_computed (scripts/new_dialog.script:732)

## Бронежилет для Беса — gar_hellcar_outfit
- Источник: configs/gameplay/tasks_storyline.xml:662.
- Локации: l02_garbage.
- Запуск через info: gar_hellcar_outfit_start.
- Цель 0: gar_hellcar_outfit_done: completion_condition (configs/gameplay/tasks_storyline.xml:664)
- Цель 1: sak_dialog.gar_hellcar_outfit_have: completion_condition; gar_hellcar_outfit_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:670)
- Цель 2: gar_hellcar_outfit_done: completion_condition; gar_hellcar: target_story_id (configs/gameplay/tasks_storyline.xml:675)
- Явные предметы: stalker_outfit_m3 count=1 (scripts/sak_dialog.script:828)

## Взять документы — yan_find_ghost_task
- Источник: configs/gameplay/tasks_storyline.xml:3064.
- Локации: l08_yantar, l08u_brainlab.
- Запуск через info: yantar_find_ghost_task_start.
- Цель 0: yantar_find_ghost_task_end: completion_condition (configs/gameplay/tasks_storyline.xml:3066)
- Цель 1: labx16_find: completion_condition; yan_mapspot_from_vasilyev: target_story_id (configs/gameplay/tasks_storyline.xml:3072)
- Цель 2: yantar_tasks.has_labx16_documents: completion_condition; yan_ghost: target_story_id (configs/gameplay/tasks_storyline.xml:3078)

## Встретиться с группой сталкеров — pripyat_task_1
- Источник: configs/gameplay/tasks_storyline.xml:2799.
- Локации: l11_pripyat.
- Запуск через info: неявный/скриптовый.
- Цель 0: pri_stadium_reached: completion_condition; pri_stadium_scene_start: completion_condition (configs/gameplay/tasks_storyline.xml:2801)
- Цель 1: pri_wave7_end: completion_condition; pri_followers_all_dead: fail_condition; pri_bomber: target_story_id (configs/gameplay/tasks_storyline.xml:2807)
- Цель 2: pri_stadium_reached: completion_condition; pri_stadium_scene_start: completion_condition; pri_stadium_entrance: target_story_id (configs/gameplay/tasks_storyline.xml:2814)

## Встретиться с Доктором — doctor_meet
- Источник: configs/gameplay/tasks_storyline.xml:1604.
- Локации: l01_escape, l03u_agr_underground.
- Запуск через info: esc_find_doctor_start.
- Цель 0: esc_find_doctor_done: completion_condition (configs/gameplay/tasks_storyline.xml:1606)
- Цель 1: agr_doctor_spot: target_story_id (configs/gameplay/tasks_storyline.xml:1612)
- Явные предметы: karta_provodnik count=1 (scripts/sak_dialog.script:1219)
- Эффекты callback (не гарантированная награда): removes_item karta_provodnik count=default_or_computed (scripts/sak_dialog.script:1222)

## Встретиться с Кругловым — bar_resque_information
- Источник: configs/gameplay/tasks_storyline.xml:1971.
- Локации: l06_rostok.
- Запуск через info: bar_rescue_research_start.
- Цель 0: bar_kruglov_follow_actor: completion_condition; bar_rescue_research_fail: fail_condition; bar_ecolog_professor: target_story_id (configs/gameplay/tasks_storyline.xml:1973)
- Цель 1: rostok_objective_1: completion_condition; rostok_tainyi_hod: target_story_id (configs/gameplay/tasks_storyline.xml:1982)
- Цель 2: bar_kruglov_follow_actor: completion_condition; bar_ecolog_professor: target_story_id (configs/gameplay/tasks_storyline.xml:1988)

## Встретиться с проводником — yan_provodnik_task
- Источник: configs/gameplay/tasks_storyline.xml:3085.
- Локации: l01_escape.
- Запуск через info: yan_provodnik_spawn.
- Цель 0: esc_find_doctor_start: completion_condition (configs/gameplay/tasks_storyline.xml:3087)
- Цель 1: esc_find_doctor_start: completion_condition; esc_provodnik: target_story_id (configs/gameplay/tasks_storyline.xml:3093)

## Встретиться с Серым. — garbage_meet_stalker
- Источник: configs/gameplay/tasks_storyline.xml:1716.
- Локации: l01_escape, l02_garbage.
- Запуск через info: garbage_meetstalker_start.
- Цель 0: garbage_meetstalker_done: completion_condition; garbage_meetstalker_die: fail_condition (configs/gameplay/tasks_storyline.xml:1718)
- Цель 1: garbage_meetstalker_done: completion_condition; garbage_meetstalker_die: fail_condition; garbage_meetstalker_end: gives_on_completion; garbage_meetstalker_end: gives_on_failure; Garbage_Seriy: target_story_id (configs/gameplay/tasks_storyline.xml:1725)

## Вступление в группировку "Долг" — bar_dolg_community_quest
- Источник: configs/gameplay/tasks_storyline.xml:2076.
- Локации: l05_bar.
- Запуск через info: неявный/скриптовый.
- Цель 0: bar_dolg_community_leader_done: completion_condition (configs/gameplay/tasks_storyline.xml:2078)
- Цель 1: bar_svoboda_rg6_done: completion_condition; bar_dolg_general_voronin: target_story_id (configs/gameplay/tasks_storyline.xml:2083)
- Цель 2: bar_dolg_community_leader_done: completion_condition; bar_dolg_general_voronin: target_story_id (configs/gameplay/tasks_storyline.xml:2089)

## Выбраться из лаборатории — yan_kill_brain_task_2
- Источник: configs/gameplay/tasks_storyline.xml:2941.
- Локации: l08_yantar.
- Запуск через info: yantar_find_ghost_task_end.
- Цель 0: yan_kill_brain_done: completion_condition (configs/gameplay/tasks_storyline.xml:2943)
- Цель 1: yantar_tunnel_finish: completion_condition; yan_secret_exit: target_story_id (configs/gameplay/tasks_storyline.xml:2949)
- Цель 2: yan_kill_brain_done: completion_condition; yan_general_ecolog: target_story_id (configs/gameplay/tasks_storyline.xml:2955)

## Выбраться из Темной Долины — val_come_to_trader
- Источник: configs/gameplay/tasks_storyline.xml:2606.
- Локации: l04_darkvalley.
- Запуск через info: val_come_to_trader_task.
- Цель 0: esc_return: completion_condition; bar_darklab_document_done: fail_condition (configs/gameplay/tasks_storyline.xml:2608)
- Цель 1: esc_return: completion_condition; val_exit_gate: target_story_id (configs/gameplay/tasks_storyline.xml:2613)

## Вывести Круглова на Янтарь — bar_resque_information_2
- Источник: configs/gameplay/tasks_storyline.xml:1996.
- Локации: l06_rostok.
- Запуск через info: bar_kruglov_follow_actor.
- Цель 0: bar_rescue_research_done: completion_condition; bar_rescue_research_fail: fail_condition; bar_ecolog_professor: target_story_id (configs/gameplay/tasks_storyline.xml:1998)
- Цель 1: bar_rescue_research_follow: completion_condition; bar_rescue_research_fail: fail_condition; bar_ecolog_professor: target_story_id (configs/gameplay/tasks_storyline.xml:2007)
- Цель 2: bar_rescue_research_done: completion_condition; bar_rescue_research_fail: fail_condition; bar_ecolog_professor: target_story_id (configs/gameplay/tasks_storyline.xml:2014)

## Выгодный обмен — bar_dolg_petrenko_exo
- Источник: configs/gameplay/tasks_storyline.xml:987.
- Локации: l05_bar.
- Запуск через info: bar_dolg_petrenko_exo_start.
- Цель 0: bar_dolg_petrenko_exo_done: completion_condition (configs/gameplay/tasks_storyline.xml:989)
- Цель 1: sak_dialog.bar_dolg_petrenko_exo_have: completion_condition; bar_dolg_petrenko_exo_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:995)
- Цель 2: bar_dolg_petrenko_exo_done: completion_condition; bar_dolg_petrenko: target_story_id (configs/gameplay/tasks_storyline.xml:1000)
- Явные предметы: exo_outfit count=2 (scripts/sak_dialog.script:1083)
- Эффекты callback (не гарантированная награда): gives_item inventory_sakbox_05 count=default_or_computed (scripts/sak_dialog.script:1066)

## Глаза для Прапора — gar_dolg_flesh_eye
- Источник: configs/gameplay/tasks_storyline.xml:683.
- Локации: l02_garbage.
- Запуск через info: gar_dolg_flesh_eye_start.
- Цель 0: gar_dolg_flesh_eye_done: completion_condition (configs/gameplay/tasks_storyline.xml:685)
- Цель 1: sak_dialog.gar_dolg_flesh_eye_have: completion_condition; gar_dolg_flesh_eye_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:691)
- Цель 2: gar_dolg_flesh_eye_done: completion_condition; gar_spot_dolg_blokpost: target_story_id (configs/gameplay/tasks_storyline.xml:696)
- Явные предметы: part_flesh_eye count=4 (scripts/sak_dialog.script:843)

## Гнездо арахнидов — val_pula_boar_leg
- Источник: configs/gameplay/tasks_storyline.xml:878.
- Локации: l04_darkvalley.
- Запуск через info: val_pula_boar_leg_start.
- Цель 0: val_pula_boar_leg_done: completion_condition (configs/gameplay/tasks_storyline.xml:880)
- Цель 1: arahnid_egg.arahnid_egg_have: completion_condition; val_pula_boar_leg_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:886)
- Цель 2: val_pula_boar_leg_done: completion_condition; val_escort_captive: target_story_id (configs/gameplay/tasks_storyline.xml:891)
- Явные предметы: arahnid_egg count=default_or_computed (scripts/akill/arahnid_egg.script:11)

## Документы для Сахарова — yan_scientist_find_case
- Источник: configs/gameplay/tasks_storyline.xml:1239.
- Локации: l03_agroprom, l08_yantar.
- Запуск через info: yan_scientist_find_case_start.
- Цель 0: yan_scientist_find_case_done: completion_condition (configs/gameplay/tasks_storyline.xml:1241)
- Цель 1: sak_dialog.yan_scientist_find_case_have: completion_condition; yan_scientist_find_case_have: gives_on_completion; agr_ratcatcher: target_story_id (configs/gameplay/tasks_storyline.xml:1247)
- Цель 2: yan_scientist_find_case_done: completion_condition; yan_general_ecolog: target_story_id (configs/gameplay/tasks_storyline.xml:1254)
- Явные предметы: quest_case_06 count=1 (scripts/sak_dialog.script:1237)

## Доставка боеприпасов — val_pula_ammo
- Источник: configs/gameplay/tasks_storyline.xml:862.
- Локации: l02_garbage.
- Запуск через info: val_pula_ammo_start.
- Цель 0: val_pula_ammo_done: completion_condition (configs/gameplay/tasks_storyline.xml:864)
- Цель 1: val_pula_ammo_done: completion_condition; gar_hellcar: target_story_id (configs/gameplay/tasks_storyline.xml:870)

## Достать Бульдог 6 у Свободы — mil_freedom_rg6_task
- Источник: configs/gameplay/tasks_storyline.xml:2502.
- Локации: l05_bar, l07_military.
- Запуск через info: bar_svoboda_rg6_start.
- Цель 0: bar_svoboda_rg6_done: completion_condition (configs/gameplay/tasks_storyline.xml:2504)
- Цель 1: mil_cook_question_already: completion_condition; mil_tasks.fail_rg6_task: fail_condition; Mil_Freedom_base: target_story_id (configs/gameplay/tasks_storyline.xml:2510)
- Цель 2: mil_freedom_cook_rg6_ask: completion_condition; mil_tasks.fail_rg6_task: fail_condition; mil_cook_question_already: gives_on_completion; mil_Svoboda_cook: target_story_id (configs/gameplay/tasks_storyline.xml:2517)
- Цель 3: mil_tasks.mil_task_rg6_have: completion_condition; mil_svoboda_rg6_gain: gives_on_completion (configs/gameplay/tasks_storyline.xml:2525)
- Цель 4: bar_svoboda_rg6_done: completion_condition; bar_dolg_general_voronin: target_story_id (configs/gameplay/tasks_storyline.xml:2530)

## Дружок Доктора — doctor_drug
- Источник: configs/gameplay/tasks_storyline.xml:189.
- Локации: l04_darkvalley, l11_pripyat.
- Запуск через info: doctor_drug_start.
- Цель 0: doctor_drug_done: completion_condition; doctor_drug_filed: fail_condition (configs/gameplay/tasks_storyline.xml:191)
- Цель 1: doctor_drug_faze1: completion_condition; val_escort_captive: target_story_id (configs/gameplay/tasks_storyline.xml:198)
- Цель 2: doctor_drug_have: completion_condition (configs/gameplay/tasks_storyline.xml:204)
- Цель 3: doctor_drug_done: completion_condition; Doktor: target_story_id (configs/gameplay/tasks_storyline.xml:208)

## Забрать информацию у разведчика — esc_flash_task
- Источник: configs/gameplay/tasks_storyline.xml:1621.
- Локации: l01_escape.
- Запуск через info: tutorial_wounded_start.
- Цель 0: esc_serious_talk: completion_condition (configs/gameplay/tasks_storyline.xml:1623)
- Цель 1: esc_kill_bandits_quest_have: completion_condition; escape_tasks.task_volk_fail: fail_condition; Escape_novice_lager_volk: target_story_id (configs/gameplay/tasks_storyline.xml:1629)
- Цель 2: escape_tasks.petruha_talk: completion_condition; esc_petruha_die: fail_condition; Escape_bridge_stalkers: target_story_id (configs/gameplay/tasks_storyline.xml:1636)
- Цель 3: esc_kill_bandits_quest_kill: completion_condition; esc_bandits_factory: target_story_id (configs/gameplay/tasks_storyline.xml:1643)
- Цель 4: tutorial_wounded_give_info: completion_condition; Escape_tutorial_wounded: target_story_id (configs/gameplay/tasks_storyline.xml:1649)
- Цель 5: esc_serious_talk: completion_condition; Escape_Trader: target_story_id (configs/gameplay/tasks_storyline.xml:1655)
- Эффекты callback (не гарантированная награда): gives_item wpn_knife count=default_or_computed (scripts/escape_dialog.script:322); gives_item ammo_9x18_fmj count=default_or_computed (scripts/escape_dialog.script:179); gives_item ammo_9x18_fmj count=default_or_computed (scripts/escape_dialog.script:180); gives_item vodka count=default_or_computed (scripts/escape_dialog.script:178)

## Загадка Зоны — sar_warlab
- Источник: configs/gameplay/tasks_storyline.xml:3176.
- Локации: l12u_sarcofag.
- Запуск через info: sar_monolith_recharged.
- Цель 0: нет literal условных полей (configs/gameplay/tasks_storyline.xml:3178)
- Цель 1: warlab: target_story_id (configs/gameplay/tasks_storyline.xml:3182)

## Загадка Монолита — sar_monolith_destroy
- Источник: configs/gameplay/tasks_storyline.xml:3162.
- Локации: l12u_sarcofag.
- Запуск через info: sar_enter_command_center.
- Цель 0: sar_monolith_destroy: completion_condition (configs/gameplay/tasks_storyline.xml:3164)
- Цель 1: sar_monolith_destroy: completion_condition (configs/gameplay/tasks_storyline.xml:3170)

## Закуска из тушканов — mil_cook_teleport_09
- Источник: configs/gameplay/tasks_storyline.xml:301.
- Локации: l07_military.
- Запуск через info: mil_cook_teleport_09_start.
- Цель 0: mil_cook_teleport_09_done: completion_condition (configs/gameplay/tasks_storyline.xml:303)
- Цель 1: sak_dialog.tushkano_have: completion_condition; mil_cook_teleport_09_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:309)
- Цель 2: mil_cook_teleport_09_done: completion_condition; mil_Svoboda_cook: target_story_id (configs/gameplay/tasks_storyline.xml:314)
- Явные предметы: part_face_tushkano count=10 (scripts/sak_dialog.script:994); vodka count=10 (scripts/sak_dialog.script:994)

## Защитить лагерь новичков от наемников — esc_defend_lager
- Источник: configs/gameplay/tasks_storyline.xml:1580.
- Локации: l01_escape.
- Запуск через info: escape_lager_help.
- Цель 0: escape_tasks.task_lager_complete: completion_condition; escape_tasks.is_actor_enemy_lager: fail_condition; esc_lager_destroyed: fail_condition (configs/gameplay/tasks_storyline.xml:1582)
- Цель 1: escape_lager_killers_die: completion_condition; esc_leader_killers: target_story_id (configs/gameplay/tasks_storyline.xml:1589)
- Цель 2: escape_lager_complete: completion_condition; esc_fanat_die: fail_condition; esc_lager_leader: target_story_id (configs/gameplay/tasks_storyline.xml:1595)

## Исполнитель желаний — sar_monolith
- Источник: configs/gameplay/tasks_storyline.xml:3117.
- Локации: l12u_sarcofag.
- Запуск через info: sar_monolith_call.
- Цель 0: sar_monolith_destroy: completion_condition (configs/gameplay/tasks_storyline.xml:3119)
- Цель 1: sar_monolith_find: completion_condition; sar_monolith_find: target_story_id (configs/gameplay/tasks_storyline.xml:3125)
- Цель 2: sar_monolith_destroy: completion_condition; sar_monolith: target_story_id (configs/gameplay/tasks_storyline.xml:3131)

## Кейс с блокпоста — esc_reward_case
- Источник: configs/gameplay/tasks_storyline.xml:1306.
- Локации: l01_escape, l05_bar.
- Запуск через info: esc_reward_case_start.
- Цель 0: esc_reward_case_done: completion_condition (configs/gameplay/tasks_storyline.xml:1308)
- Цель 1: esc_reward_case_done: completion_condition; bar_Barman: target_story_id (configs/gameplay/tasks_storyline.xml:1314)
- Эффекты callback (не гарантированная награда): gives_item quest_case_01 count=default_or_computed (scripts/sak_dialog.script:1208)

## Контейнер с артефактом — life_heart_sidor
- Источник: configs/gameplay/tasks_storyline.xml:124.
- Локации: l01_escape.
- Запуск через info: life_heart_sidor_start.
- Цель 0: life_heart_sidor_done: completion_condition (configs/gameplay/tasks_storyline.xml:126)
- Цель 1: life_heart_sidor.life_heart_sidor_have: completion_condition; life_heart_sidor_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:132)
- Цель 2: life_heart_sidor_done: completion_condition; Escape_Trader: target_story_id (configs/gameplay/tasks_storyline.xml:137)
- Явные предметы: life_heart_sidor_box count=1 (scripts/akill/life_heart_sidor.script:18)

## КПК Крота — agr_krot_PDA
- Источник: configs/gameplay/tasks_storyline.xml:767.
- Локации: l03_agroprom.
- Запуск через info: agr_krot_PDA_start.
- Цель 0: agr_krot_PDA_done: completion_condition (configs/gameplay/tasks_storyline.xml:769)
- Цель 1: sak_dialog.agr_krot_PDA_have: completion_condition; agr_krot_PDA_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:775)
- Цель 2: agr_krot_PDA_done: completion_condition; agr_krot: target_story_id (configs/gameplay/tasks_storyline.xml:780)
- Явные предметы: agroprom_pda count=1 (scripts/sak_dialog.script:835)

## КПК Крысюка — bandit_krisyk
- Источник: configs/gameplay/tasks_storyline.xml:43.
- Локации: l04_darkvalley.
- Запуск через info: bandit_krisyk_start.
- Цель 0: bandit_krisyk_finish2: completion_condition; bandit_krisyk_umer2: fail_condition (configs/gameplay/tasks_storyline.xml:45)
- Цель 1: sak_dialog.have_pda_krysyka: completion_condition; bandit_krisyk_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:55)
- Цель 2: bandit_krisyk_finish2: completion_condition; val_borov: target_story_id (configs/gameplay/tasks_storyline.xml:60)
- Явные предметы: pda_krysyka count=1 (scripts/sak_dialog.script:125)

## КПК Макса Любера — val_escort_PDA
- Источник: configs/gameplay/tasks_storyline.xml:920.
- Локации: l04_darkvalley.
- Запуск через info: val_escort_PDA_start.
- Цель 0: val_escort_PDA_done: completion_condition (configs/gameplay/tasks_storyline.xml:922)
- Цель 1: sak_dialog.val_escort_PDA_have: completion_condition; val_escort_PDA_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:928)
- Цель 2: val_escort_PDA_done: completion_condition; val_escort_captive: target_story_id (configs/gameplay/tasks_storyline.xml:933)
- Явные предметы: und_pda count=default_or_computed (scripts/sak_dialog.script:1042)

## КПК Призрака — saharov_pda
- Источник: configs/gameplay/tasks_storyline.xml:1.
- Локации: l08_yantar.
- Запуск через info: saharov_pda_start.
- Цель 0: saharov_pda_done: completion_condition (configs/gameplay/tasks_storyline.xml:3)
- Цель 1: new_dialog.saharov_pda_have: completion_condition; saharov_pda_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:8)
- Цель 2: saharov_pda_done: completion_condition; yan_general_ecolog: target_story_id (configs/gameplay/tasks_storyline.xml:13)
- Явные предметы: pda_priz count=default_or_computed (scripts/new_dialog.script:123)

## КПК Стрелка — strelok_pda
- Источник: configs/gameplay/tasks_storyline.xml:145.
- Локации: l11_pripyat.
- Запуск через info: strelok_pda_start.
- Цель 0: strelok_pda_done: completion_condition (configs/gameplay/tasks_storyline.xml:147)
- Цель 1: sak_dialog.strelok_pda_have: completion_condition; strelok_pda_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:153)
- Цель 2: strelok_pda_done: completion_condition; Doktor: target_story_id (configs/gameplay/tasks_storyline.xml:158)
- Явные предметы: strelok_pda count=1 (scripts/sak_dialog.script:675)

## Крушение вертолёта — borov_11
- Источник: configs/gameplay/tasks_storyline.xml:21.
- Локации: l04_darkvalley.
- Запуск через info: borov_11_start.
- Цель 0: borov_11_done: completion_condition; borov_11_failed: fail_condition (configs/gameplay/tasks_storyline.xml:23)
- Цель 1: sak_dialog.have_borov_11: completion_condition; borov_11_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:30)
- Цель 2: borov_11_done: completion_condition; val_borov: target_story_id (configs/gameplay/tasks_storyline.xml:35)
- Явные предметы: inventory_sakbox_05 count=1 (scripts/sak_dialog.script:133); scaintist_docs count=1 (scripts/sak_dialog.script:132)

## Крысиные бега — yan_scientist_find_af_dummy_glassbeads
- Источник: configs/gameplay/tasks_storyline.xml:1219.
- Локации: l08_yantar.
- Запуск через info: yan_scientist_find_af_dummy_glassbeads_start.
- Цель 0: yan_scientist_find_af_dummy_glassbeads_done: completion_condition (configs/gameplay/tasks_storyline.xml:1221)
- Цель 1: rat_saharov.rat_saharov_have: completion_condition (configs/gameplay/tasks_storyline.xml:1227)
- Цель 2: yan_scientist_find_af_dummy_glassbeads_done: completion_condition; yan_general_ecolog: target_story_id (configs/gameplay/tasks_storyline.xml:1231)

## Лесничий — krest_topor
- Источник: configs/gameplay/tasks_storyline.xml:1432.
- Локации: puzir.
- Запуск через info: krest_topor.
- Цель 0: krest_topor_done: completion_condition (configs/gameplay/tasks_storyline.xml:1434)
- Цель 1: krest_topor_done: completion_condition (configs/gameplay/tasks_storyline.xml:1440)

## Магическое число — mil_trader_teleport_07
- Источник: configs/gameplay/tasks_storyline.xml:258.
- Локации: l07_military.
- Запуск через info: mil_trader_teleport_07_start.
- Цель 0: mil_trader_teleport_07_done: completion_condition (configs/gameplay/tasks_storyline.xml:260)
- Цель 1: sak_dialog.chimera_kogot_have: completion_condition; mil_trader_teleport_07_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:266)
- Цель 2: mil_trader_teleport_07_done: completion_condition; Mil_Miser: target_story_id (configs/gameplay/tasks_storyline.xml:271)
- Явные предметы: part_chimera_kogot count=7 (scripts/sak_dialog.script:694)

## Между молотом и наковальней — sak_gold_fish
- Источник: configs/gameplay/tasks_storyline.xml:1028.
- Локации: l10_radar.
- Запуск через info: sak_gold_fish_start.
- Цель 0: sak_gold_fish_done: completion_condition; sak_gold_fish_fail: fail_condition (configs/gameplay/tasks_storyline.xml:1030)
- Цель 1: sak_gold_fish_have: completion_condition (configs/gameplay/tasks_storyline.xml:1037)
- Цель 2: sak_gold_fish_done: completion_condition; Sak: target_story_id (configs/gameplay/tasks_storyline.xml:1041)

## Мешок "плана" — mil_Svoboda_trader_plan
- Источник: configs/gameplay/tasks_storyline.xml:830.
- Локации: l03_agroprom, l07_military.
- Запуск через info: mil_Svoboda_trader_plan_start.
- Цель 0: mil_Svoboda_trader_plan_done: completion_condition (configs/gameplay/tasks_storyline.xml:832)
- Цель 1: sak_dialog.ratcatcher_food_have: completion_condition; mil_Svoboda_trader_plan_faze: gives_on_completion (configs/gameplay/tasks_storyline.xml:838)
- Цель 2: mil_Svoboda_trader_plan_2faze: completion_condition; agr_ratcatcher: target_story_id (configs/gameplay/tasks_storyline.xml:843)
- Цель 3: sak_dialog.mil_Svoboda_trader_plan_have: completion_condition; mil_Svoboda_trader_plan_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:849)
- Цель 4: mil_Svoboda_trader_plan_done: completion_condition; Mil_Miser: target_story_id (configs/gameplay/tasks_storyline.xml:854)
- Явные предметы: sak_plan count=1 (scripts/sak_dialog.script:1001); bread count=20 (scripts/sak_dialog.script:988); conserva count=20 (scripts/sak_dialog.script:989); kolbasa count=20 (scripts/sak_dialog.script:991); vodka count=5 (scripts/sak_dialog.script:990)

## Найти артефакт — tutorial_find_artefact
- Источник: configs/gameplay/tasks_storyline.xml:1483.
- Локации: l01_escape.
- Запуск через info: неявный/скриптовый.
- Цель 0: tutorial_artefact_done: completion_condition (configs/gameplay/tasks_storyline.xml:1485)
- Цель 1: tutorial_artefact_gain: completion_condition; Escape_Tutorial_Artefact: target_story_id (configs/gameplay/tasks_storyline.xml:1490)
- Цель 2: tutorial_artefact_done: completion_condition; Escape_Trader: target_story_id (configs/gameplay/tasks_storyline.xml:1496)

## Найти вход в Саркофаг на ЧАЭС — rad_get_to_aes
- Источник: configs/gameplay/tasks_storyline.xml:2763.
- Локации: l11_pripyat, l12_stancia.
- Запуск через info: rad_task_aes.
- Цель 0: aes_found_sarcofag: completion_condition (configs/gameplay/tasks_storyline.xml:2765)
- Цель 1: pri_followers_leader_phrase1_end: completion_condition; pri_bomber: target_story_id (configs/gameplay/tasks_storyline.xml:2771)
- Цель 2: pri_aes_mapspot: completion_condition; pri_followers_all_dead: fail_condition; pri_bomber: target_story_id (configs/gameplay/tasks_storyline.xml:2777)
- Цель 3: pri_stadium_reached: completion_condition; pri_stadium_entrance: target_story_id (configs/gameplay/tasks_storyline.xml:2784)
- Цель 4: aes_found_sarcofag: completion_condition; aes_sarcofag: target_story_id (configs/gameplay/tasks_storyline.xml:2790)

## Найти документы в лаборатории X16 — bar_x16_documents
- Источник: configs/gameplay/tasks_storyline.xml:2189.
- Локации: l05_bar, l08_yantar.
- Запуск через info: bar_x16_documents_start.
- Цель 0: bar_x16_documents_done: completion_condition (configs/gameplay/tasks_storyline.xml:2191)
- Цель 1: yan_x16_documents_gain: completion_condition; yan_general_ecolog: target_story_id (configs/gameplay/tasks_storyline.xml:2197)
- Цель 2: bar_x16_documents_done: completion_condition; bar_Barman: target_story_id (configs/gameplay/tasks_storyline.xml:2203)

## Найти документы в подземной лаборатории — bar_darklab_documents
- Источник: configs/gameplay/tasks_storyline.xml:2661.
- Локации: l04_darkvalley, l05_bar.
- Запуск через info: bar_darklab_document_start.
- Цель 0: val_x18_door_open: completion_condition (configs/gameplay/tasks_storyline.xml:2663)
- Цель 1: val_actor_on_bandits_base: completion_condition; val_zone_pipe: target_story_id (configs/gameplay/tasks_storyline.xml:2668)
- Цель 2: val_actor_has_borov_key: completion_condition; val_borov: target_story_id (configs/gameplay/tasks_storyline.xml:2674)
- Цель 3: val_actor_leave_bandits_base: completion_condition; val_zone_exit_tunnel: target_story_id (configs/gameplay/tasks_storyline.xml:2680)
- Цель 4: val_x18_door_open: completion_condition; val_door_to_x18: target_story_id (configs/gameplay/tasks_storyline.xml:2686)
- Эффекты callback (не гарантированная награда): gives_item stalker_outfit count=default_or_computed (scripts/bar_dialogs.script:130)

## Найти документы в Х-18 — bar_darklab_documents2
- Источник: configs/gameplay/tasks_storyline.xml:2695.
- Локации: l05_bar.
- Запуск через info: dar_run_quest.
- Цель 0: bar_darklab_document_done: completion_condition (configs/gameplay/tasks_storyline.xml:2697)
- Цель 1: darkvalley_tasks.has_darklab_documents: completion_condition; bar_darklab_document_gain: gives_on_completion; val_raid_start: gives_on_completion; bar_darklab_documents: target_story_id (configs/gameplay/tasks_storyline.xml:2702)
- Цель 2: bar_darklab_document_done: completion_condition; bar_Barman: target_story_id (configs/gameplay/tasks_storyline.xml:2710)
- Явные предметы: dar_document4 count=default_or_computed (scripts/darkvalley_tasks.script:75)

## Найти документы военных — agroprom_get_military_documents
- Источник: configs/gameplay/tasks_storyline.xml:1802.
- Локации: l01_escape, l05_bar.
- Запуск через info: agroprom_military_case.
- Цель 0: agroprom_military_case_done: completion_condition (configs/gameplay/tasks_storyline.xml:1804)
- Цель 1: agroprom_tasks.have_quest_case_02: completion_condition; agroprom_military_case_have: gives_on_completion; agr_military_documents: target_story_id (configs/gameplay/tasks_storyline.xml:1810)
- Цель 2: agroprom_military_case_done: completion_condition; bar_Barman: target_story_id (configs/gameplay/tasks_storyline.xml:1818)
- Явные предметы: quest_case_02 count=default_or_computed (scripts/agroprom_tasks.script:65)

## Найти Призрака — agroprom_find_stalker_phantom
- Источник: configs/gameplay/tasks_storyline.xml:1878.
- Локации: l03_agroprom.
- Запуск через info: agroprom_find_stalker_phantom.
- Цель 0: yan_provodnik_spawn: completion_condition (configs/gameplay/tasks_storyline.xml:1880)
- Цель 1: yan_provodnik_spawn: completion_condition (configs/gameplay/tasks_storyline.xml:1885)

## Найти тайник группировки Стрелка — agroprom_find_gunslinger_cache
- Источник: configs/gameplay/tasks_storyline.xml:1852.
- Локации: l03u_agr_underground.
- Запуск через info: agr_find_gunslinger_cache_start.
- Цель 0: agr_find_gunslinger_cache_final: completion_condition (configs/gameplay/tasks_storyline.xml:1854)
- Цель 1: agr_find_gunslinger_cache_found: completion_condition; agr_gunslinger_e3_documents: target_story_id (configs/gameplay/tasks_storyline.xml:1860)
- Цель 2: agroprom_tasks.have_gunslingers_flash: completion_condition (configs/gameplay/tasks_storyline.xml:1866)
- Цель 3: agr_find_gunslinger_cache_final: completion_condition; agr_zaz: target_story_id (configs/gameplay/tasks_storyline.xml:1871)
- Явные предметы: gunslinger_flash count=default_or_computed (scripts/agroprom_tasks.script:81)

## Найти фамильное ружье — bar_hunter_rifle
- Источник: configs/gameplay/tasks_storyline.xml:2023.
- Локации: l05_bar.
- Запуск через info: bar_bar_hunter_quest_start.
- Цель 0: bar_bar_hunter_quest_finish: completion_condition (configs/gameplay/tasks_storyline.xml:2025)
- Цель 1: bar_rostok_tasks.has_hunter_rifle: completion_condition; bar_bar_hunter_quest_find_rifle: gives_on_completion; bar_hunter_toz: target_story_id (configs/gameplay/tasks_storyline.xml:2031)
- Цель 2: bar_bar_hunter_quest_finish: completion_condition; bar_hunter: target_story_id (configs/gameplay/tasks_storyline.xml:2038)
- Явные предметы: wpn_toz count=default_or_computed (scripts/bar_rostok_tasks.script:28)

## Научные трактаты — yan_scientist_books
- Источник: configs/gameplay/tasks_storyline.xml:1156.
- Локации: l08_yantar.
- Запуск через info: yan_scientist_books_start.
- Цель 0: yan_scientist_books_done: completion_condition (configs/gameplay/tasks_storyline.xml:1158)
- Цель 1: sak_dialog.yan_scientist_books_have: completion_condition; yan_scientist_books_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:1164)
- Цель 2: yan_scientist_books_done: completion_condition; yan_general_ecolog: target_story_id (configs/gameplay/tasks_storyline.xml:1169)
- Явные предметы: sak_book1 count=1 (scripts/sak_dialog.script:1152); sak_book2 count=1 (scripts/sak_dialog.script:1153); sak_book3 count=1 (scripts/sak_dialog.script:1154); sak_book_warlab count=1 (scripts/sak_dialog.script:1155)

## Незаконный приказ — ratcatcher_order
- Источник: configs/gameplay/tasks_storyline.xml:899.
- Локации: l03_agroprom.
- Запуск через info: ratcatcher_order_start.
- Цель 0: ratcatcher_order_done: completion_condition (configs/gameplay/tasks_storyline.xml:901)
- Цель 1: sak_dialog.ratcatcher_order_have: completion_condition; ratcatcher_order_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:907)
- Цель 2: ratcatcher_order_done: completion_condition; agr_ratcatcher: target_story_id (configs/gameplay/tasks_storyline.xml:912)
- Явные предметы: rad_document7 count=1 (scripts/sak_dialog.script:1038)

## Необычный артефакт — bar_dolg_base_guard_art
- Источник: configs/gameplay/tasks_storyline.xml:746.
- Локации: l05_bar.
- Запуск через info: bar_dolg_base_guard_art_start.
- Цель 0: bar_dolg_base_guard_art_done: completion_condition (configs/gameplay/tasks_storyline.xml:748)
- Цель 1: sak_dialog.bar_dolg_base_guard_art_have: completion_condition; bar_dolg_base_guard_art_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:754)
- Цель 2: bar_dolg_base_guard_art_done: completion_condition; bar_dolg_guard_commander: target_story_id (configs/gameplay/tasks_storyline.xml:759)
- Явные предметы: af_vyvert_green count=1 (scripts/sak_dialog.script:871)

## Оказать помощь блокпосту Свободы "Барьер" — mil_blockpost_job
- Источник: configs/gameplay/tasks_storyline.xml:2472.
- Локации: l07_military.
- Запуск через info: mil_blockpost_free_task, mil_fblockpost_quest, mil_lukash_blockpost.
- Цель 0: mil_fblockpost_quest_reward: completion_condition; mil_tasks.fblockpost_job_failed: fail_condition (configs/gameplay/tasks_storyline.xml:2474)
- Цель 1: mil_freedom_commander_talk: completion_condition; mil_fblockpost_commander_dead: fail_condition; Mil_Kap: target_story_id (configs/gameplay/tasks_storyline.xml:2481)
- Цель 2: mil_fblockpost_quest_complete: completion_condition; mil_fblockpost_quest_fail: fail_condition (configs/gameplay/tasks_storyline.xml:2488)
- Цель 3: mil_fblockpost_quest_reward: completion_condition; mil_fblockpost_commander_dead: fail_condition; Mil_Kap: target_story_id (configs/gameplay/tasks_storyline.xml:2493)

## Операция "Монолит" — aes_military_task
- Источник: configs/gameplay/tasks_storyline.xml:2824.
- Локации: l12_stancia.
- Запуск через info: неявный/скриптовый.
- Цель 0: нет literal условных полей (configs/gameplay/tasks_storyline.xml:2826)
- Цель 1: aes_found_sarcofag: completion_condition; aes_gate: target_story_id (configs/gameplay/tasks_storyline.xml:2829)
- Цель 10: aes_found_sarcofag: completion_condition; aes_sokol: target_story_id (configs/gameplay/tasks_storyline.xml:2881)
- Цель 11: aes_found_sarcofag: completion_condition; aes_grif: target_story_id (configs/gameplay/tasks_storyline.xml:2887)
- Цель 12: aes_found_sarcofag: completion_condition; aes_sova: target_story_id (configs/gameplay/tasks_storyline.xml:2893)
- Цель 13: aes_found_sarcofag: completion_condition; aes_lun: target_story_id (configs/gameplay/tasks_storyline.xml:2899)
- Цель 2: aes_found_sarcofag: completion_condition (configs/gameplay/tasks_storyline.xml:2835)
- Цель 3: aes_found_sarcofag: completion_condition; aes_sarcofag: target_story_id (configs/gameplay/tasks_storyline.xml:2839)
- Цель 4: aes_found_sarcofag: completion_condition; aes_monolit1: target_story_id (configs/gameplay/tasks_storyline.xml:2845)
- Цель 5: aes_found_sarcofag: completion_condition; aes_monolit2: target_story_id (configs/gameplay/tasks_storyline.xml:2851)
- Цель 6: aes_found_sarcofag: completion_condition; aes_sapsan: target_story_id (configs/gameplay/tasks_storyline.xml:2857)
- Цель 7: aes_found_sarcofag: completion_condition; aes_korshun: target_story_id (configs/gameplay/tasks_storyline.xml:2863)
- Цель 8: aes_found_sarcofag: completion_condition; aes_yastreb: target_story_id (configs/gameplay/tasks_storyline.xml:2869)
- Цель 9: aes_found_sarcofag: completion_condition; aes_pustelga: target_story_id (configs/gameplay/tasks_storyline.xml:2875)

## Особый журнал — bar_ivancov_playboy
- Источник: configs/gameplay/tasks_storyline.xml:1198.
- Локации: l05_bar.
- Запуск через info: bar_ivancov_playboy_start.
- Цель 0: bar_ivancov_playboy_done: completion_condition (configs/gameplay/tasks_storyline.xml:1200)
- Цель 1: sak_dialog.bar_ivancov_playboy_have: completion_condition; bar_ivancov_playboy_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:1206)
- Цель 2: bar_ivancov_playboy_done: completion_condition; bar_dolg_captain_ivancov: target_story_id (configs/gameplay/tasks_storyline.xml:1211)
- Явные предметы: playboy10 count=1 (scripts/sak_dialog.script:682)

## Отбить долговца — val_captive_help
- Источник: configs/gameplay/tasks_storyline.xml:2637.
- Локации: l04_darkvalley.
- Запуск через info: val_escort_task_start.
- Цель 0: darkvalley_tasks.escort_task_done: completion_condition; darkvalley_tasks.escort_task_fail: fail_condition; val_escort_nap1_dead: fail_condition (configs/gameplay/tasks_storyline.xml:2639)
- Цель 1: val_escort_actor_at_ambush: completion_condition; val_escort_nap1_dead: fail_condition; val_escort_nap1: target_story_id (configs/gameplay/tasks_storyline.xml:2646)
- Цель 2: val_escort_captive: target_story_id (configs/gameplay/tasks_storyline.xml:2653)

## Отбить рейд бандитов — gar_help_dymon
- Источник: configs/gameplay/tasks_storyline.xml:1758.
- Локации: l02_garbage.
- Запуск через info: gar_hellcar_help.
- Цель 0: garbage_tasks.task_hellcar_complete: completion_condition; garbage_tasks.task_hellcar_fail: fail_condition (configs/gameplay/tasks_storyline.xml:1760)
- Цель 1: gar_bandits_killed: completion_condition; gar_bandits_leader: target_story_id (configs/gameplay/tasks_storyline.xml:1767)
- Цель 2: gar_hellcar_dialog_end: completion_condition; gar_hellcar_death: fail_condition; gar_hellcar_death: gives_on_failure; gar_hellcar: target_story_id (configs/gameplay/tasks_storyline.xml:1773)

## Ответить на призыв о помощи — gar_car_graveyard_quest
- Источник: configs/gameplay/tasks_storyline.xml:1783.
- Локации: l02_garbage.
- Запуск через info: gar_start_quest.
- Цель 0: gar_hellcar_help: completion_condition; garbage_tasks.task_hellcar_fail2: fail_condition; gar_hellcar_reject: fail_condition; gar_hellcar: target_story_id (configs/gameplay/tasks_storyline.xml:1785)
- Цель 1: gar_hellcar: target_story_id (configs/gameplay/tasks_storyline.xml:1795)

## Отключить Выжигатель Мозгов — bar_radar_deactivate
- Источник: configs/gameplay/tasks_storyline.xml:2211.
- Локации: l05_bar, l10_radar, l10u_bunker.
- Запуск через info: bar_deactivate_radar_start.
- Цель 0: bar_deactivate_radar_done: completion_condition (configs/gameplay/tasks_storyline.xml:2213)
- Цель 1: rad_antennas_reached: completion_condition; rad_antenna: target_story_id (configs/gameplay/tasks_storyline.xml:2217)
- Цель 2: rad_bun_found: completion_condition; rad_bunker: target_story_id (configs/gameplay/tasks_storyline.xml:2223)
- Цель 3: bar_deactivate_radar_done: completion_condition; rad_swith: target_story_id (configs/gameplay/tasks_storyline.xml:2229)

## Отключить пси-излучение — yan_kill_brain_task
- Источник: configs/gameplay/tasks_storyline.xml:2907.
- Локации: l08_yantar.
- Запуск через info: yantar_vasilyev_info.
- Цель 0: yan_labx16_switcher_primary_off: completion_condition (configs/gameplay/tasks_storyline.xml:2909)
- Цель 1: yan_labx16_switcher_3_off: completion_condition; yan_labx16switcher_lamp3: target_story_id (configs/gameplay/tasks_storyline.xml:2915)
- Цель 2: yan_labx16_switcher_2_off: completion_condition; yan_labx16switcher_lamp2: target_story_id (configs/gameplay/tasks_storyline.xml:2921)
- Цель 3: yan_labx16_switcher_1_off: completion_condition; yan_labx16switcher_lamp1: target_story_id (configs/gameplay/tasks_storyline.xml:2927)
- Цель 4: yan_labx16_switcher_primary_off: completion_condition; yan_labx16switcher_primary_1_green: target_story_id (configs/gameplay/tasks_storyline.xml:2933)

## Открыть дверь в командный центр — dar_codedoor_2
- Источник: configs/gameplay/tasks_storyline.xml:2742.
- Локации: l04u_labx18.
- Запуск через info: dar_door2_closed.
- Цель 0: dar_open_door2: completion_condition (configs/gameplay/tasks_storyline.xml:2744)
- Цель 1: dar_password_info2: completion_condition; dar_corpse_2: target_story_id (configs/gameplay/tasks_storyline.xml:2749)
- Цель 2: dar_codedoor_2: target_story_id (configs/gameplay/tasks_storyline.xml:2755)

## Открыть кодовую дверь — dar_codedoor_1
- Источник: configs/gameplay/tasks_storyline.xml:2719.
- Локации: l04u_labx18.
- Запуск через info: dar_door1_closed.
- Цель 0: dar_open_door1: completion_condition (configs/gameplay/tasks_storyline.xml:2721)
- Цель 1: dar_password_info1: completion_condition; dar_corpse_1: target_story_id (configs/gameplay/tasks_storyline.xml:2726)
- Цель 2: dar_codedoor_1: target_story_id (configs/gameplay/tasks_storyline.xml:2733)

## Отметиться у начальника охраны Долга — bar_dolg_base_rules
- Источник: configs/gameplay/tasks_storyline.xml:2097.
- Локации: l05_bar.
- Запуск через info: неявный/скриптовый.
- Цель 0: bar_dolg_base_rules_finish: completion_condition; bar_dolg_territory_kill_notify: fail_condition (configs/gameplay/tasks_storyline.xml:2099)
- Цель 1: bar_dolg_base_rules_finish: completion_condition; bar_dolg_guard_commander: target_story_id (configs/gameplay/tasks_storyline.xml:2104)

## Падшие — yan_kruglov_decoder
- Источник: configs/gameplay/tasks_storyline.xml:1090.
- Локации: l08_yantar.
- Запуск через info: yan_kruglov_decoder_start.
- Цель 0: yan_kruglov_decoder_done: completion_condition (configs/gameplay/tasks_storyline.xml:1092)
- Цель 1: kruglov_decoder.kruglov_decoder_have: completion_condition (configs/gameplay/tasks_storyline.xml:1098)
- Цель 2: yan_kruglov_decoder_mi8: completion_condition (configs/gameplay/tasks_storyline.xml:1102)
- Цель 3: yan_kruglov_decoder_done: completion_condition; yan_ecolog_help: target_story_id (configs/gameplay/tasks_storyline.xml:1106)
- Явные предметы: decoder1 count=default_or_computed (scripts/akill/kruglov_decoder.script:17)

## Пистолет-пулемёт для Юрика — gar_dram_novice_mp5_m1
- Источник: configs/gameplay/tasks_storyline.xml:620.
- Локации: l02_garbage.
- Запуск через info: gar_dram_novice_mp5_m1_start.
- Цель 0: gar_dram_novice_mp5_m1_done: completion_condition (configs/gameplay/tasks_storyline.xml:622)
- Цель 1: sak_dialog.gar_dram_novice_mp5_m1_have: completion_condition; gar_dram_novice_mp5_m1_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:628)
- Цель 2: gar_dram_novice_mp5_m1_done: completion_condition; gar_dm_novice: target_story_id (configs/gameplay/tasks_storyline.xml:633)
- Явные предметы: wpn_mp5_m1 count=1 (scripts/sak_dialog.script:815)

## Поговорить с Сахаровым — yan_scientist_return_task
- Источник: configs/gameplay/tasks_storyline.xml:3025.
- Локации: l08_yantar.
- Запуск через info: yan_scientist_return_task.
- Цель 0: yan_find_vasilyev_start: completion_condition (configs/gameplay/tasks_storyline.xml:3027)
- Цель 1: yan_find_vasilyev_start: completion_condition; yan_general_ecolog: target_story_id (configs/gameplay/tasks_storyline.xml:3033)

## Подарок на юбилей — esc_bridge_vodka
- Источник: configs/gameplay/tasks_storyline.xml:578.
- Локации: l01_escape.
- Запуск через info: esc_bridge_vodka_start.
- Цель 0: esc_bridge_vodka_done: completion_condition (configs/gameplay/tasks_storyline.xml:580)
- Цель 1: sak_dialog.esc_bridge_vodka_have: completion_condition; esc_bridge_vodka_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:586)
- Цель 2: esc_bridge_vodka_done: completion_condition; esc_kuznetsov: target_story_id (configs/gameplay/tasks_storyline.xml:591)
- Явные предметы: vodka count=10 (scripts/sak_dialog.script:881)

## Подшивка "Плейбоя" — mil_max_teleport_08
- Источник: configs/gameplay/tasks_storyline.xml:279.
- Локации: l07_military, l08_yantar.
- Запуск через info: mil_max_teleport_08_start.
- Цель 0: mil_max_teleport_08_done: completion_condition (configs/gameplay/tasks_storyline.xml:281)
- Цель 1: mil_max_teleport_08_have: completion_condition; yan_ecolog_help: target_story_id (configs/gameplay/tasks_storyline.xml:287)
- Цель 2: mil_max_teleport_08_done: completion_condition; Mil_Master_Max: target_story_id (configs/gameplay/tasks_storyline.xml:293)

## Поиск данных: "Гидра" — yan_kruglov_art
- Источник: configs/gameplay/tasks_storyline.xml:1114.
- Локации: l08_yantar.
- Запуск через info: yan_kruglov_art_start.
- Цель 0: yan_kruglov_art_done: completion_condition (configs/gameplay/tasks_storyline.xml:1116)
- Цель 1: sak_dialog.yan_kruglov_art_have: completion_condition; yan_kruglov_art_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:1122)
- Цель 2: yan_kruglov_art_done: completion_condition; yan_ecolog_help: target_story_id (configs/gameplay/tasks_storyline.xml:1127)
- Явные предметы: flash_notebook count=1 (scripts/sak_dialog.script:1186)

## Поиск данных: "Скиф" — bar_ivancov_rg6
- Источник: configs/gameplay/tasks_storyline.xml:1177.
- Локации: l05_bar.
- Запуск через info: bar_ivancov_rg6_start.
- Цель 0: bar_ivancov_rg6_done: completion_condition (configs/gameplay/tasks_storyline.xml:1179)
- Цель 1: sak_dialog.bar_ivancov_rg6_have: completion_condition; bar_ivancov_rg6_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:1185)
- Цель 2: bar_ivancov_rg6_done: completion_condition; bar_dolg_captain_ivancov: target_story_id (configs/gameplay/tasks_storyline.xml:1190)
- Явные предметы: flash_computer count=1 (scripts/sak_dialog.script:1204)

## Поиск данных: карта памяти — mil_Svoboda_trader_ammo
- Источник: configs/gameplay/tasks_storyline.xml:809.
- Локации: l07_military.
- Запуск через info: mil_Svoboda_trader_ammo_start.
- Цель 0: mil_Svoboda_trader_ammo_done: completion_condition (configs/gameplay/tasks_storyline.xml:811)
- Цель 1: sak_dialog.mil_Svoboda_trader_ammo_have: completion_condition; mil_Svoboda_trader_ammo_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:817)
- Цель 2: mil_Svoboda_trader_ammo_done: completion_condition; Mil_Miser: target_story_id (configs/gameplay/tasks_storyline.xml:822)
- Явные предметы: flash_pda count=1 (scripts/sak_dialog.script:972)

## Поиск данных: рецепты — sak_reward_outfit
- Источник: configs/gameplay/tasks_storyline.xml:1070.
- Локации: l10_radar.
- Запуск через info: sak_reward_outfit_start.
- Цель 0: sak_reward_outfit_done: completion_condition (configs/gameplay/tasks_storyline.xml:1072)
- Цель 1: sak_reward_outfit_have: completion_condition (configs/gameplay/tasks_storyline.xml:1078)
- Цель 2: sak_reward_outfit_done: completion_condition; Sak: target_story_id (configs/gameplay/tasks_storyline.xml:1082)

## Получить информацию о Стрелке — agr_meet_krot_band
- Источник: configs/gameplay/tasks_storyline.xml:1825.
- Локации: l02_garbage, l03_agroprom.
- Запуск через info: agr_krot_band_start.
- Цель 0: agr_krot_task_complete: completion_condition; agroprom_tasks.agr_actor_enemy: fail_condition; agr_find_gunslinger_cache_found: fail_condition; agr_krot_band_done: gives_on_completion (configs/gameplay/tasks_storyline.xml:1827)
- Цель 1: agr_meet_krot_band_done: completion_condition; agr_krot_dead: fail_condition; agr_factory_skirmish1: target_story_id (configs/gameplay/tasks_storyline.xml:1836)
- Цель 2: agr_krot_secret_info: completion_condition; agr_krot: target_story_id (configs/gameplay/tasks_storyline.xml:1844)
- Эффекты callback (не гарантированная награда): gives_money 2500 count=default_or_computed (scripts/garbage_dialogs.script:20)

## Получить награду за убитых кровососов — mil_go_to_miser
- Источник: configs/gameplay/tasks_storyline.xml:2564.
- Локации: l07_military.
- Запуск через info: mil_go_to_miser.
- Цель 0: mil_go_to_miser_end: completion_condition; mil_miser_dead: fail_condition (configs/gameplay/tasks_storyline.xml:2566)
- Цель 1: mil_go_to_miser_end: completion_condition; mil_miser_dead: fail_condition; Mil_Miser: target_story_id (configs/gameplay/tasks_storyline.xml:2572)

## Получить флешку у безумного снайпера — mil_mad_job
- Источник: configs/gameplay/tasks_storyline.xml:2359.
- Локации: l07_military.
- Запуск через info: mil_max_job.
- Цель 0: mil_max_job_complete: completion_condition; mil_tasks.max_job_failed: fail_condition (configs/gameplay/tasks_storyline.xml:2361)
- Цель 1: mil_tasks.mil_task_crazy_flash_have: completion_condition; mil_max_dead: fail_condition; Mil_Crazy: target_story_id (configs/gameplay/tasks_storyline.xml:2368)
- Цель 2: mil_max_job_complete: completion_condition; mil_max_dead: fail_condition; Mil_Master_Max: target_story_id (configs/gameplay/tasks_storyline.xml:2375)

## Помочь заставе Долга — gar_kill_boars
- Источник: configs/gameplay/tasks_storyline.xml:1736.
- Локации: l02_garbage.
- Запуск через info: gar_kill_boars_quest.
- Цель 0: gar_kill_boars_request: completion_condition (configs/gameplay/tasks_storyline.xml:1738)
- Цель 1: gar_kill_boars_done: completion_condition; gar_boars_nest: target_story_id (configs/gameplay/tasks_storyline.xml:1744)
- Цель 2: gar_kill_boars_request: completion_condition; gar_dolg_blockpost: target_story_id (configs/gameplay/tasks_storyline.xml:1750)

## Помочь сталкерам — agr_help_stalkers
- Источник: configs/gameplay/tasks_storyline.xml:1890.
- Локации: l03_agroprom.
- Запуск через info: agr_help_stalkers_start.
- Цель 0: agr_help_stalkers_assault_dead: completion_condition; agroprom_tasks.agr_actor_enemy: fail_condition; agr_help_stalkers_defence_dead: fail_condition (configs/gameplay/tasks_storyline.xml:1892)
- Цель 1: agr_help_stalkers_assault_dead: completion_condition; agr_help_stalkers_defence_dead: fail_condition; agr_factory_skirmish1: target_story_id (configs/gameplay/tasks_storyline.xml:1900)

## Помощь ученым — yan_scientist_job
- Источник: configs/gameplay/tasks_storyline.xml:3102.
- Локации: l08_yantar.
- Запуск через info: scientist_job.
- Цель 0: yan_find_vasilyev_start: completion_condition (configs/gameplay/tasks_storyline.xml:3104)
- Цель 1: yan_find_vasilyev_start: completion_condition; yan_general_ecolog: target_story_id (configs/gameplay/tasks_storyline.xml:3108)

## Поручение Шустрого — esc_shustryi_medusa
- Источник: configs/gameplay/tasks_storyline.xml:557.
- Локации: l01_escape.
- Запуск через info: esc_shustryi_medusa_start.
- Цель 0: esc_shustryi_medusa_done: completion_condition (configs/gameplay/tasks_storyline.xml:559)
- Цель 1: sak_dialog.esc_shustryi_medusa_have: completion_condition; esc_shustryi_medusa_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:565)
- Цель 2: esc_shustryi_medusa_done: completion_condition; Escape_tutorial_wounded: target_story_id (configs/gameplay/tasks_storyline.xml:570)
- Явные предметы: af_medusa count=1 (scripts/sak_dialog.script:812)

## Потерянный документ — escape_lager_volk_document
- Источник: configs/gameplay/tasks_storyline.xml:467.
- Локации: l01_escape.
- Запуск через info: escape_lager_volk_document_start.
- Цель 0: escape_lager_volk_document_done: completion_condition (configs/gameplay/tasks_storyline.xml:469)
- Цель 1: sak_dialog.escape_lager_volk_document_have: completion_condition; escape_lager_volk_document_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:475)
- Цель 2: escape_lager_volk_document_done: completion_condition; Escape_novice_lager_volk: target_story_id (configs/gameplay/tasks_storyline.xml:480)
- Явные предметы: sak_document2 count=1 (scripts/sak_dialog.script:704)

## Пробраться за железнодорожную насыпь — find_railroad_passage
- Источник: configs/gameplay/tasks_storyline.xml:1677.
- Локации: l01_escape.
- Запуск через info: esc_find_railroad_passage_start.
- Цель 0: esc_find_railroad_passage_done: completion_condition (configs/gameplay/tasks_storyline.xml:1679)
- Цель 1: esc_find_railroad_passage_find_stalker: completion_condition; esc_dead_tunel_novice: target_story_id (configs/gameplay/tasks_storyline.xml:1684)
- Цель 2: нет literal условных полей (configs/gameplay/tasks_storyline.xml:1690)

## Проникнуть в лабораторию — yan_find_vasilyev_task
- Источник: configs/gameplay/tasks_storyline.xml:3041.
- Локации: l08_yantar.
- Запуск через info: yan_find_vasilyev_start.
- Цель 0: yan_find_laboratory_end: completion_condition (configs/gameplay/tasks_storyline.xml:3043)
- Цель 1: yan_find_vasilyev_end: completion_condition; yan_vasilyev: target_story_id (configs/gameplay/tasks_storyline.xml:3049)
- Цель 2: yan_find_laboratory_end: completion_condition; yan_mapspot_from_vasilyev: target_story_id (configs/gameplay/tasks_storyline.xml:3056)
- Эффекты callback (не гарантированная награда): gives_item bad_psy_helmet count=default_or_computed (scripts/yantar_dialog.script:2); gives_item good_psy_helmet count=default_or_computed (scripts/yantar_dialog.script:5)

## Просьба Толика — esc_tolik_five_teil
- Источник: configs/gameplay/tasks_storyline.xml:515.
- Локации: l01_escape.
- Запуск через info: esc_tolik_five_teil_start.
- Цель 0: esc_tolik_five_teil_done: completion_condition (configs/gameplay/tasks_storyline.xml:517)
- Цель 1: sak_dialog.five_teil_have: completion_condition; esc_tolik_five_teil_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:523)
- Цель 2: esc_tolik_five_teil_done: completion_condition; Escape_dinamite: target_story_id (configs/gameplay/tasks_storyline.xml:528)
- Явные предметы: part_dog_tail count=5 (scripts/sak_dialog.script:701)

## Просьба Юрика — gar_dram_novice_burer_hand
- Источник: configs/gameplay/tasks_storyline.xml:641.
- Локации: l02_garbage.
- Запуск через info: gar_dram_novice_burer_hand_start.
- Цель 0: gar_dram_novice_burer_hand_done: completion_condition (configs/gameplay/tasks_storyline.xml:643)
- Цель 1: sak_dialog.gar_dram_novice_burer_hand_have: completion_condition; gar_dram_novice_burer_hand_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:649)
- Цель 2: gar_dram_novice_burer_hand_done: completion_condition; gar_dm_novice: target_story_id (configs/gameplay/tasks_storyline.xml:654)
- Явные предметы: part_burer_hand count=1 (scripts/sak_dialog.script:822)

## Прототип Гаусс-пистолета — bar_dolg_petrenko_gaussgan
- Источник: configs/gameplay/tasks_storyline.xml:941.
- Локации: l05_bar.
- Запуск через info: bar_dolg_petrenko_gaussgan_start.
- Цель 0: bar_dolg_petrenko_gaussgan_done: completion_condition (configs/gameplay/tasks_storyline.xml:943)
- Цель 1: shield_generator_have: completion_condition (configs/gameplay/tasks_storyline.xml:949)
- Цель 2: sak_dialog.bar_dolg_petrenko_gaussgan_have: completion_condition; bar_dolg_petrenko_gaussgan_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:953)
- Цель 3: bar_dolg_petrenko_gaussgan_done: completion_condition; bar_dolg_petrenko: target_story_id (configs/gameplay/tasks_storyline.xml:958)
- Явные предметы: prototip_gp count=1 (scripts/sak_dialog.script:1051)

## Проход в Тёмную Долину — mil_lukash_find_dinamit
- Источник: configs/gameplay/tasks_storyline.xml:1285.
- Локации: l07_military.
- Запуск через info: mil_lukash_find_dinamit_start.
- Цель 0: mil_lukash_find_dinamit_done: completion_condition (configs/gameplay/tasks_storyline.xml:1287)
- Цель 1: sak_dialog.mil_lukash_find_dinamit_have: completion_condition; mil_lukash_find_dinamit_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:1293)
- Цель 2: mil_lukash_find_dinamit_done: completion_condition; mil_Svoboda_leader: target_story_id (configs/gameplay/tasks_storyline.xml:1298)
- Явные предметы: dynamite count=1 (scripts/sak_dialog.script:1231)

## Работа на бармена — bar_barman_job_1
- Источник: configs/gameplay/tasks_storyline.xml:2238.
- Локации: l05_bar.
- Запуск через info: barman_job_1.
- Цель 0: bar_darklab_document_start: completion_condition (configs/gameplay/tasks_storyline.xml:2240)
- Цель 1: bar_darklab_document_start: completion_condition; bar_Barman: target_story_id (configs/gameplay/tasks_storyline.xml:2244)

## Работа на бармена — bar_barman_job_2
- Источник: configs/gameplay/tasks_storyline.xml:2251.
- Локации: l05_bar.
- Запуск через info: barman_job_2.
- Цель 0: bar_x16_documents_start: completion_condition (configs/gameplay/tasks_storyline.xml:2253)
- Цель 1: bar_x16_documents_start: completion_condition; bar_Barman: target_story_id (configs/gameplay/tasks_storyline.xml:2257)

## Работа на бармена — bar_barman_job_3
- Источник: configs/gameplay/tasks_storyline.xml:2264.
- Локации: l05_bar.
- Запуск через info: barman_job_3.
- Цель 0: bar_deactivate_radar_start: completion_condition (configs/gameplay/tasks_storyline.xml:2266)
- Цель 1: bar_deactivate_radar_start: completion_condition; bar_Barman: target_story_id (configs/gameplay/tasks_storyline.xml:2270)

## Работа на торговца — esc_trader_job
- Источник: configs/gameplay/tasks_storyline.xml:1663.
- Локации: l01_escape.
- Запуск через info: trader_job.
- Цель 0: agroprom_military_case: completion_condition (configs/gameplay/tasks_storyline.xml:1665)
- Цель 1: agroprom_military_case: completion_condition; Escape_Trader: target_story_id (configs/gameplay/tasks_storyline.xml:1669)

## Радиостанция — mil_volk_resiver
- Источник: configs/gameplay/tasks_storyline.xml:488.
- Локации: l01_escape.
- Запуск через info: mil_volk_resiver_start.
- Цель 0: mil_volk_resiver_done: completion_condition (configs/gameplay/tasks_storyline.xml:490)
- Цель 1: mil_volk_resiver_1have: completion_condition; Escape_dinamite: target_story_id (configs/gameplay/tasks_storyline.xml:496)
- Цель 2: sak_dialog.mil_volk_resiver_have: completion_condition; mil_volk_resiver_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:502)
- Цель 3: mil_volk_resiver_done: completion_condition; Escape_novice_lager_volk: target_story_id (configs/gameplay/tasks_storyline.xml:507)
- Явные предметы: sak_resiver count=1 (scripts/sak_dialog.script:719)

## Разобраться со стукачом — mil_courier_job
- Источник: configs/gameplay/tasks_storyline.xml:2420.
- Локации: l07_military.
- Запуск через info: mil_leader_quest2_start.
- Цель 0: mil_leader_quest2_complete: completion_condition; mil_tasks.courier_job_failed: fail_condition (configs/gameplay/tasks_storyline.xml:2422)
- Цель 1: mil_actor_in_khutor_zone: completion_condition; mil_courier_in_khutor_zone: completion_condition; mil_courier_see_actor: fail_condition; mil_leader_quest2_failed: gives_on_failure; Mil_Courier: target_story_id (configs/gameplay/tasks_storyline.xml:2430)
- Цель 2: mil_actor_in_khutor_zone: completion_condition; mil_courier_call: completion_condition; mil_courier_dead: fail_condition; mil_leader_quest2_failed: gives_on_failure; Mil_Courier: target_story_id (configs/gameplay/tasks_storyline.xml:2439)
- Цель 3: mil_courier_dead: completion_condition; mil_courier_khutor_leave: fail_condition; mil_leader_quest2_failed: gives_on_failure; Mil_Courier: target_story_id (configs/gameplay/tasks_storyline.xml:2448)
- Цель 4: mil_ara_dead: completion_condition; mil_ara_leave: fail_condition; mil_leader_quest2_failed: gives_on_failure; Mil_Informator: target_story_id (configs/gameplay/tasks_storyline.xml:2456)
- Цель 5: mil_leader_quest2_complete: completion_condition; mil_Svoboda_leader: target_story_id (configs/gameplay/tasks_storyline.xml:2464)

## Рецепт "Живого сердца" — about_life_heart
- Источник: configs/gameplay/tasks_storyline.xml:70.
- Локации: l01_escape, l05_bar, l08_yantar, l11_pripyat.
- Запуск через info: about_life_heart_start.
- Цель 0: life_heart_final: completion_condition (configs/gameplay/tasks_storyline.xml:72)
- Цель 1: life_heart_sahar_done: completion_condition; yan_general_ecolog: target_story_id (configs/gameplay/tasks_storyline.xml:78)
- Цель 2: long_shot_done: completion_condition; bar_Barman: target_story_id (configs/gameplay/tasks_storyline.xml:84)
- Цель 3: life_heart_sidor_done: completion_condition; Escape_Trader: target_story_id (configs/gameplay/tasks_storyline.xml:90)
- Цель 4: life_heart_final: completion_condition; Doktor: target_story_id (configs/gameplay/tasks_storyline.xml:96)

## Сделать замеры излучения — yan_find_scientist
- Источник: configs/gameplay/tasks_storyline.xml:2963.
- Локации: l08_yantar.
- Запуск через info: yan_find_scientist_start.
- Цель 0: yan_find_scientist_done: completion_condition; yantar_tasks.yan_scientist_task_fail: fail_condition; yan_ecolog_help: target_story_id (configs/gameplay/tasks_storyline.xml:2965)
- Цель 1: yan_kruglov_after_actor: completion_condition; yan_ecolog_help: target_story_id (configs/gameplay/tasks_storyline.xml:2974)
- Цель 2: yan_scientist_return_to_bunker: completion_condition; yan_ecolog_help: target_story_id (configs/gameplay/tasks_storyline.xml:2980)
- Цель 3: yan_find_scientist_done: completion_condition; yan_general_ecolog: target_story_id (configs/gameplay/tasks_storyline.xml:2986)

## Сделать замеры излучения — yan_find_scientist_semenov
- Источник: configs/gameplay/tasks_storyline.xml:2994.
- Локации: l08_yantar.
- Запуск через info: yan_find_scientist_semenov_start.
- Цель 0: yan_find_scientist_done: completion_condition; yantar_tasks.yan_scientist_task_fail: fail_condition; yan_semenov_help: target_story_id (configs/gameplay/tasks_storyline.xml:2996)
- Цель 1: yan_kruglov_after_actor: completion_condition; yan_semenov_help: target_story_id (configs/gameplay/tasks_storyline.xml:3005)
- Цель 2: yan_scientist_return_to_bunker: completion_condition; yan_semenov_help: target_story_id (configs/gameplay/tasks_storyline.xml:3011)
- Цель 3: yan_find_scientist_done: completion_condition; yan_general_ecolog: target_story_id (configs/gameplay/tasks_storyline.xml:3017)

## Сейсмокарты Армейских Складов — fanat_teleport_04
- Источник: configs/gameplay/tasks_storyline.xml:322.
- Локации: l01_escape.
- Запуск через info: fanat_teleport_04_start.
- Цель 0: fanat_teleport_04_done: completion_condition (configs/gameplay/tasks_storyline.xml:324)
- Цель 1: sak_dialog.notebook_have: completion_condition; fanat_teleport_04_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:330)
- Цель 2: fanat_teleport_04_done: completion_condition; esc_lager_leader: target_story_id (configs/gameplay/tasks_storyline.xml:335)
- Явные предметы: notebook count=1 (scripts/sak_dialog.script:730)

## Сейсмокарты Припяти — fanat_teleport_06
- Источник: configs/gameplay/tasks_storyline.xml:364.
- Локации: l01_escape.
- Запуск через info: fanat_teleport_06_start.
- Цель 0: fanat_teleport_06_done: completion_condition (configs/gameplay/tasks_storyline.xml:366)
- Цель 1: fanat_teleport.fanat_teleport_06_have: completion_condition (configs/gameplay/tasks_storyline.xml:372)
- Цель 2: fanat_teleport_06_done: completion_condition; esc_lager_leader: target_story_id (configs/gameplay/tasks_storyline.xml:376)

## Сейсмокарты Янтаря — fanat_teleport_05
- Источник: configs/gameplay/tasks_storyline.xml:343.
- Локации: l01_escape.
- Запуск через info: fanat_teleport_05_start.
- Цель 0: fanat_teleport_05_done: completion_condition (configs/gameplay/tasks_storyline.xml:345)
- Цель 1: sak_dialog.diplomat_have: completion_condition; fanat_teleport_05_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:351)
- Цель 2: fanat_teleport_05_done: completion_condition; esc_lager_leader: target_story_id (configs/gameplay/tasks_storyline.xml:356)
- Явные предметы: diplomat count=1 (scripts/sak_dialog.script:769)

## Сейф — sak_find_seif
- Источник: configs/gameplay/tasks_storyline.xml:1049.
- Локации: l10_radar.
- Запуск через info: sak_find_seif_start.
- Цель 0: sak_find_seif_done: completion_condition (configs/gameplay/tasks_storyline.xml:1051)
- Цель 1: sak_dialog.sak_find_seif_have: completion_condition; sak_find_seif_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:1057)
- Цель 2: sak_find_seif_done: completion_condition; Sak: target_story_id (configs/gameplay/tasks_storyline.xml:1062)
- Явные предметы: inventory_sakbox_03 count=1 (scripts/sak_dialog.script:1109)

## Секретная лаборатория — sar_secret_lab
- Источник: configs/gameplay/tasks_storyline.xml:3139.
- Локации: l12u_sarcofag.
- Запуск через info: pri_monolith_decoder_got.
- Цель 0: sar_enter_command_center: completion_condition (configs/gameplay/tasks_storyline.xml:3141)
- Цель 1: sar_secret_door_find: completion_condition (configs/gameplay/tasks_storyline.xml:3146)
- Цель 2: sar_finish_decoding: completion_condition; sar_secret_door: target_story_id (configs/gameplay/tasks_storyline.xml:3150)
- Цель 3: sar_enter_command_center: completion_condition (configs/gameplay/tasks_storyline.xml:3156)

## Секретные материалы — bar_dolg_leader_find_case
- Источник: configs/gameplay/tasks_storyline.xml:1262.
- Локации: l05_bar.
- Запуск через info: bar_dolg_leader_find_case_start.
- Цель 0: bar_dolg_leader_find_case_done: completion_condition (configs/gameplay/tasks_storyline.xml:1264)
- Цель 1: find_case.find_case_have: completion_condition; bar_dolg_leader_find_case_have: gives_on_completion; val_door_to_x18: target_story_id (configs/gameplay/tasks_storyline.xml:1270)
- Цель 2: bar_dolg_leader_find_case_done: completion_condition; bar_dolg_general_voronin: target_story_id (configs/gameplay/tasks_storyline.xml:1277)
- Явные предметы: quest_case_05 count=1 (scripts/akill/find_case.script:7)

## Спасти долговца — val_prisoner_help
- Источник: configs/gameplay/tasks_storyline.xml:2621.
- Локации: l04_darkvalley.
- Запуск через info: val_escort_help_prisoner_task.
- Цель 0: val_prisoner_free: completion_condition; val_prisoner_dead: fail_condition (configs/gameplay/tasks_storyline.xml:2623)
- Цель 1: val_prisoner: target_story_id (configs/gameplay/tasks_storyline.xml:2629)

## Спасти Крота — agr_help_krot
- Источник: configs/gameplay/tasks_storyline.xml:1908.
- Локации: l03_agroprom.
- Запуск через info: agr_help_krot_start.
- Цель 0: agr_find_gunslinger_cache_start: completion_condition; agroprom_tasks.agr_actor_enemy: fail_condition; agr_krot_dead: fail_condition; agr_help_krot_done: gives_on_failure (configs/gameplay/tasks_storyline.xml:1910)
- Цель 1: agr_help_krot_done: completion_condition; agr_krot: target_story_id (configs/gameplay/tasks_storyline.xml:1919)
- Цель 2: agr_krot_dead: fail_condition; agr_krot: target_story_id (configs/gameplay/tasks_storyline.xml:1925)

## Тайник на Припяти. — cit_doctor_task
- Источник: configs/gameplay/tasks_storyline.xml:1946.
- Локации: l11_pripyat.
- Запуск через info: cit_jail_doctor_pryp_task.
- Цель 0: pri_monolith_decoder_got: completion_condition (configs/gameplay/tasks_storyline.xml:1948)
- Цель 1: pri_actor_in_hotel: completion_condition; pri_hotel_zone: target_story_id (configs/gameplay/tasks_storyline.xml:1952)
- Цель 2: pri_actor_in_hiding_place: completion_condition; pri_decoder_room_door: target_story_id (configs/gameplay/tasks_storyline.xml:1958)
- Цель 3: pri_monolith_decoder_got: completion_condition (configs/gameplay/tasks_storyline.xml:1964)

## ТОЗ для Петрухи — esc_petruha_toz
- Источник: configs/gameplay/tasks_storyline.xml:536.
- Локации: l01_escape.
- Запуск через info: esc_petruha_toz_start.
- Цель 0: esc_petruha_toz_done: completion_condition (configs/gameplay/tasks_storyline.xml:538)
- Цель 1: sak_dialog.esc_petruha_toz_have: completion_condition; esc_petruha_toz_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:544)
- Цель 2: esc_petruha_toz_done: completion_condition; Escape_bridge_stalkers: target_story_id (configs/gameplay/tasks_storyline.xml:549)
- Явные предметы: wpn_toz34 count=default_or_computed (scripts/sak_dialog.script:784)

## Убить кровососов — mil_kill_controller
- Источник: configs/gameplay/tasks_storyline.xml:2581.
- Локации: l07_military.
- Запуск через info: mil_controller_ready.
- Цель 0: mil_hunt_end: completion_condition; mil_ugrumy_dead: fail_condition (configs/gameplay/tasks_storyline.xml:2583)
- Цель 1: mil_tasks.bloodsuckers_dead: completion_condition; mil_controller_dead: gives_on_completion; mil_controller_ready: gives_on_completion; Mil_WaterTower: target_story_id (configs/gameplay/tasks_storyline.xml:2589)
- Цель 2: mil_hunt_end: completion_condition; mil_ugrumy_dead: fail_condition; Mil_Hunter3: target_story_id (configs/gameplay/tasks_storyline.xml:2597)

## Убить Лукаша — mil_kill_lukash
- Источник: configs/gameplay/tasks_storyline.xml:2308.
- Локации: l07_military.
- Запуск через info: mil_dolg_final_task.
- Цель 0: mil_tasks.final_subtask_dolg_main: completion_condition; mil_dolg_task_final: completion_condition; mil_tasks.dolg_job_fail2: fail_condition; mil_dolg_lukash_kill_fail: fail_condition; mil_dolg_mission_complete: gives_on_completion (configs/gameplay/tasks_storyline.xml:2310)
- Цель 1: mil_sniper1_dead: completion_condition; mil_tasks.dolg_job_fail2: fail_condition; Mil_Sniper1: target_story_id (configs/gameplay/tasks_storyline.xml:2320)
- Цель 2: mil_sniper2_dead: completion_condition; mil_tasks.dolg_job_fail2: fail_condition; Mil_Sniper2: target_story_id (configs/gameplay/tasks_storyline.xml:2327)
- Цель 3: mil_sniper3_dead: completion_condition; mil_tasks.dolg_job_fail2: fail_condition; Mil_Sniper3: target_story_id (configs/gameplay/tasks_storyline.xml:2334)
- Цель 4: mil_lukash_dead: completion_condition; mil_tasks.dolg_job_fail2: fail_condition; mil_dolg_lukash_kill_fail: gives_on_failure; mil_Svoboda_leader: target_story_id (configs/gameplay/tasks_storyline.xml:2341)
- Цель 5: mil_dolg_task_final: completion_condition; mil_tasks.dolg_job_fail2: fail_condition; mil_dolg_dead: fail_condition; Mil_Dolg_Khutor: target_story_id (configs/gameplay/tasks_storyline.xml:2349)

## Убить снайпера на вышке — mil_kill_sniper
- Источник: configs/gameplay/tasks_storyline.xml:2278.
- Локации: l07_military.
- Запуск через info: mil_sniper_get_job.
- Цель 0: mil_dolg_skull_sniper_end: completion_condition; mil_dolg_task_fail: fail_condition (configs/gameplay/tasks_storyline.xml:2280)
- Цель 1: mil_sniper_dead: completion_condition; mil_tasks.dolg_job_fail1: fail_condition; mil_dolg_dead: fail_condition; mil_dolg_task_fail: gives_on_failure; Mil_Sniper: target_story_id (configs/gameplay/tasks_storyline.xml:2287)
- Цель 2: mil_dolg_skull_talk: completion_condition; mil_tasks.sniper_task_fail: fail_condition; mil_dolg_auto_attack: fail_condition; mil_dolg_skull_sniper_end: gives_on_completion; mil_dolg_skull_sniper_end: gives_on_failure; Mil_Dolg_Zoneguard: target_story_id (configs/gameplay/tasks_storyline.xml:2296)

## Убить Стрелка — storyline_eliminate_gunslinger
- Источник: configs/gameplay/tasks_storyline.xml:1466.
- Локации: l01_escape.
- Запуск через info: esc_kill_gunslinger, zvezdochet_talk_start.
- Цель 0: cit_fail_first_task: completion_condition; acv_has_cheated: fail_condition (configs/gameplay/tasks_storyline.xml:1468)
- Цель 1: нет literal условных полей (configs/gameplay/tasks_storyline.xml:1475)
- Цель 2: нет literal условных полей (configs/gameplay/tasks_storyline.xml:1478)
- Эффекты callback (не гарантированная награда): gives_item medkit count=default_or_computed (scripts/arhara_dialog.script:903); gives_item wpn_pm count=default_or_computed (scripts/arhara_dialog.script:902)

## Узнать о судьбе Призрака — agr_find_ghost
- Источник: configs/gameplay/tasks_storyline.xml:1932.
- Локации: l03_agroprom.
- Запуск через info: agr_find_ghost_start.
- Цель 0: yan_find_vasilyev_end: completion_condition (configs/gameplay/tasks_storyline.xml:1934)
- Цель 1: yan_find_vasilyev_end: completion_condition (configs/gameplay/tasks_storyline.xml:1941)

## Узнать у Лиса о Стрелке — esc_help_wounded_from_raid
- Источник: configs/gameplay/tasks_storyline.xml:1504.
- Локации: l01_escape.
- Запуск через info: escape_stalker_meet.
- Цель 0: escape_tasks.task_fox_complete: completion_condition; garbage_meetstalker_start: gives_on_completion (configs/gameplay/tasks_storyline.xml:1506)
- Цель 1: escape_fox_heal: completion_condition; esc_dogs_return: fail_condition; Escape_stalker_from_raid: target_story_id (configs/gameplay/tasks_storyline.xml:1513)
- Цель 2: escape_stalker_done: completion_condition; Escape_stalker_from_raid: target_story_id (configs/gameplay/tasks_storyline.xml:1520)

## Украсть ящик с блокпоста — esc_blockpost_case_to_trader
- Источник: configs/gameplay/tasks_storyline.xml:1529.
- Локации: l01_escape.
- Запуск через info: escape_blockpost_case.
- Цель 0: escape_blockpost_case_done: completion_condition (configs/gameplay/tasks_storyline.xml:1531)
- Цель 1: escape_blockpost_case_have: completion_condition; Escape_blockpost_case: target_story_id (configs/gameplay/tasks_storyline.xml:1536)
- Цель 2: escape_blockpost_case_done: completion_condition; Escape_Trader: target_story_id (configs/gameplay/tasks_storyline.xml:1542)

## Уникальные костюмы — mil_Svoboda_trader_outfit
- Источник: configs/gameplay/tasks_storyline.xml:788.
- Локации: l07_military.
- Запуск через info: mil_Svoboda_trader_outfit_start.
- Цель 0: mil_Svoboda_trader_outfit_done: completion_condition (configs/gameplay/tasks_storyline.xml:790)
- Цель 1: sak_dialog.mil_Svoboda_trader_outfit_have: completion_condition; mil_Svoboda_trader_outfit_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:796)
- Цель 2: mil_Svoboda_trader_outfit_done: completion_condition; Mil_Miser: target_story_id (configs/gameplay/tasks_storyline.xml:801)
- Явные предметы: soldier_outfit count=2 (scripts/sak_dialog.script:1005)

## Уникальный артефакт — yan_kruglov_green_art
- Источник: configs/gameplay/tasks_storyline.xml:1135.
- Локации: l08_yantar.
- Запуск через info: yan_kruglov_green_art_start.
- Цель 0: yan_kruglov_green_art_done: completion_condition (configs/gameplay/tasks_storyline.xml:1137)
- Цель 1: sak_dialog.yan_kruglov_green_art_have: completion_condition; yan_kruglov_green_art_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:1143)
- Цель 2: yan_kruglov_green_art_done: completion_condition; yan_ecolog_help: target_story_id (configs/gameplay/tasks_storyline.xml:1148)
- Явные предметы: af_blood_green count=1 (scripts/sak_dialog.script:802)

## Уничтожить бандитов на АТП — esc_dinamit_to_volk
- Источник: configs/gameplay/tasks_storyline.xml:1550.
- Локации: l01_escape.
- Запуск через info: неявный/скриптовый.
- Цель 0: esc_kill_bandits_quest_done: completion_condition; esc_wolf_dead: fail_condition (configs/gameplay/tasks_storyline.xml:1552)
- Цель 1: escape_tasks.petruha_talk: completion_condition; esc_petruha_die: fail_condition; Escape_bridge_stalkers: target_story_id (configs/gameplay/tasks_storyline.xml:1559)
- Цель 2: esc_kill_bandits_quest_kill: completion_condition; esc_bandits_factory: target_story_id (configs/gameplay/tasks_storyline.xml:1566)
- Цель 3: esc_kill_bandits_quest_done: completion_condition; Escape_novice_lager_volk: target_story_id (configs/gameplay/tasks_storyline.xml:1572)

## Уничтожить безумных ветеранов — bar_crazy_veterans_quest
- Источник: configs/gameplay/tasks_storyline.xml:2046.
- Локации: l05_bar.
- Запуск через info: bar_kill_veteran_start.
- Цель 0: bar_kill_veteran_done: completion_condition (configs/gameplay/tasks_storyline.xml:2048)
- Цель 1: bar_rostok_tasks.has_lucky_pda: completion_condition; bar_dolg_veteran_gain: gives_on_completion; bar_crazy_veterans_leader: target_story_id (configs/gameplay/tasks_storyline.xml:2054)
- Цель 2: bar_rostok_tasks.has_lucky_pda: completion_condition; bar_crazy_veterans_leader: target_story_id (configs/gameplay/tasks_storyline.xml:2061)
- Цель 3: bar_kill_veteran_done: completion_condition; bar_Barman: target_story_id (configs/gameplay/tasks_storyline.xml:2067)
- Явные предметы: bar_lucky_pda count=default_or_computed (scripts/bar_rostok_tasks.script:32)

## Уничтожить группу Долга — mil_lukash_job
- Источник: configs/gameplay/tasks_storyline.xml:2384.
- Локации: l07_military.
- Запуск через info: mil_leader_task_set, mil_lukash_dolg_task, mil_lukash_get_job.
- Цель 0: mil_lukash_dolg_task_complete: completion_condition; mil_tasks.lukash_job_fail: fail_condition; mil_lukash_task_dolg_end: gives_on_completion; mil_lukash_task_dolg_end: gives_on_failure (configs/gameplay/tasks_storyline.xml:2386)
- Цель 1: mil_max_arrive: completion_condition; mil_tasks.lukash_job_fail: fail_condition; mil_max_dead: fail_condition; mil_lukash_dolg_task_fail: gives_on_failure; Mil_Master_Max: target_story_id (configs/gameplay/tasks_storyline.xml:2395)
- Цель 2: mil_dolg_dead: completion_condition; mil_tasks.lukash_job_fail: fail_condition; Mil_Dolg_Zoneguard: target_story_id (configs/gameplay/tasks_storyline.xml:2404)
- Цель 3: mil_lukash_dolg_task_complete: completion_condition; mil_tasks.lukash_job_fail: fail_condition; mil_Svoboda_leader: target_story_id (configs/gameplay/tasks_storyline.xml:2411)

## Уничтожить кровососов в деревне — mil_hunters_task
- Источник: configs/gameplay/tasks_storyline.xml:2538.
- Локации: l07_military.
- Запуск через info: mil_miser_task.
- Цель 0: mil_miser_task_complete: completion_condition; mil_tasks.miser_task_failed: fail_condition (configs/gameplay/tasks_storyline.xml:2540)
- Цель 1: mil_tasks.bloodsuckers_dead: completion_condition; mil_miser_task_failed: fail_condition; mil_controller_dead: gives_on_completion; mil_hunt_ready: gives_on_completion; Mil_WaterTower: target_story_id (configs/gameplay/tasks_storyline.xml:2546)
- Цель 2: mil_miser_task_complete: completion_condition; mil_miser_task_failed: fail_condition; Mil_Miser: target_story_id (configs/gameplay/tasks_storyline.xml:2555)

## Уничтожить наемников — bar_dolg_svoboda_ambush_quest
- Источник: configs/gameplay/tasks_storyline.xml:2132.
- Локации: l05_bar.
- Запуск через info: bar_kill_svoboda_ambush_start.
- Цель 0: bar_kill_svoboda_ambush_done: completion_condition (configs/gameplay/tasks_storyline.xml:2134)
- Цель 1: bar_rostok_tasks.has_tiran_pda: completion_condition; bar_kill_svoboda_ambush_killed: gives_on_completion; bar_svoboda_ambush_tiran: target_story_id (configs/gameplay/tasks_storyline.xml:2140)
- Цель 2: bar_rostok_tasks.has_tiran_pda: completion_condition; bar_svoboda_ambush_tiran: target_story_id (configs/gameplay/tasks_storyline.xml:2147)
- Цель 3: bar_kill_svoboda_ambush_done: completion_condition; bar_dolg_general_voronin: target_story_id (configs/gameplay/tasks_storyline.xml:2153)
- Явные предметы: bar_tiran_pda count=default_or_computed (scripts/bar_rostok_tasks.script:36)

## Установка прибора: Армейские Склады — yan_scientist_teleport_01
- Источник: configs/gameplay/tasks_storyline.xml:216.
- Локации: l08_yantar.
- Запуск через info: yan_scientist_teleport_01_start.
- Цель 0: yan_scientist_teleport_01_done: completion_condition (configs/gameplay/tasks_storyline.xml:218)
- Цель 1: yan_scientist_teleport_01_done: completion_condition (configs/gameplay/tasks_storyline.xml:224)
- Эффекты callback (не гарантированная награда): gives_item sak_resiver_yantar count=default_or_computed (scripts/sak_dialog.script:716)

## Установка прибора: Кордон — yan_scientist_teleport_02
- Источник: configs/gameplay/tasks_storyline.xml:230.
- Локации: l08_yantar.
- Запуск через info: yan_scientist_teleport_02_start.
- Цель 0: yan_scientist_teleport_02_done: completion_condition (configs/gameplay/tasks_storyline.xml:232)
- Цель 1: yan_scientist_teleport_02_done: completion_condition (configs/gameplay/tasks_storyline.xml:238)
- Эффекты callback (не гарантированная награда): gives_item sak_resiver_yantar count=default_or_computed (scripts/sak_dialog.script:716)

## Установка прибора: Центральная Припять — yan_scientist_teleport_03
- Источник: configs/gameplay/tasks_storyline.xml:244.
- Локации: l08_yantar.
- Запуск через info: yan_scientist_teleport_03_start.
- Цель 0: yan_scientist_teleport_03_done: completion_condition (configs/gameplay/tasks_storyline.xml:246)
- Цель 1: yan_scientist_teleport_03_done: completion_condition (configs/gameplay/tasks_storyline.xml:252)
- Эффекты callback (не гарантированная награда): gives_item sak_resiver_yantar count=default_or_computed (scripts/sak_dialog.script:716)

## Установка прибора: ЧАЭС-1 — life_heart_sahar
- Источник: configs/gameplay/tasks_storyline.xml:104.
- Локации: l08_yantar.
- Запуск через info: life_heart_sahar_start.
- Цель 0: life_heart_sahar_done: completion_condition (configs/gameplay/tasks_storyline.xml:106)
- Цель 1: life_heart_sahar_have: completion_condition (configs/gameplay/tasks_storyline.xml:112)
- Цель 2: life_heart_sahar_done: completion_condition; yan_general_ecolog: target_story_id (configs/gameplay/tasks_storyline.xml:116)
- Эффекты callback (не гарантированная награда): gives_item sak_resiver_yantar count=default_or_computed (scripts/sak_dialog.script:716)

## Фото эмбриона — bar_dolg_petrenko_electra_flash
- Источник: configs/gameplay/tasks_storyline.xml:966.
- Локации: l05_bar.
- Запуск через info: bar_dolg_petrenko_electra_flash_start.
- Цель 0: bar_dolg_petrenko_electra_flash_done: completion_condition (configs/gameplay/tasks_storyline.xml:968)
- Цель 1: sak_dialog.bar_dolg_petrenko_electra_flash_have: completion_condition; bar_dolg_petrenko_electra_flash_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:974)
- Цель 2: bar_dolg_petrenko_electra_flash_done: completion_condition; bar_dolg_petrenko: target_story_id (configs/gameplay/tasks_storyline.xml:979)

## Хвосты для Прапора — gar_dolg_psevdodog_tail
- Источник: configs/gameplay/tasks_storyline.xml:725.
- Локации: l02_garbage.
- Запуск через info: gar_dolg_psevdodog_tail_start.
- Цель 0: gar_dolg_psevdodog_tail_done: completion_condition (configs/gameplay/tasks_storyline.xml:727)
- Цель 1: sak_dialog.gar_dolg_psevdodog_tail_have: completion_condition; gar_dolg_psevdodog_tail_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:733)
- Цель 2: gar_dolg_psevdodog_tail_done: completion_condition; gar_spot_dolg_blokpost: target_story_id (configs/gameplay/tasks_storyline.xml:738)
- Явные предметы: part_psevdodog_tail count=5 (scripts/sak_dialog.script:862)

## Хитрая нычка — esc_provodnik_groza
- Источник: configs/gameplay/tasks_storyline.xml:446.
- Локации: l01_escape.
- Запуск через info: esc_find_groza_start.
- Цель 0: esc_find_groza_done: completion_condition (configs/gameplay/tasks_storyline.xml:448)
- Цель 1: sak_dialog.esc_find_groza_have: completion_condition; esc_find_groza_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:454)
- Цель 2: esc_find_groza_done: completion_condition; esc_provodnik: target_story_id (configs/gameplay/tasks_storyline.xml:459)
- Явные предметы: karta_provodnik count=1 (scripts/sak_dialog.script:1219)

## Щупальца для Прапора — gar_dolg_krovosos_jaw
- Источник: configs/gameplay/tasks_storyline.xml:704.
- Локации: l02_garbage.
- Запуск через info: gar_dolg_krovosos_jaw_start.
- Цель 0: gar_dolg_krovosos_jaw_done: completion_condition (configs/gameplay/tasks_storyline.xml:706)
- Цель 1: sak_dialog.gar_dolg_krovosos_jaw_have: completion_condition; gar_dolg_krovosos_jaw_have: gives_on_completion (configs/gameplay/tasks_storyline.xml:712)
- Цель 2: gar_dolg_krovosos_jaw_done: completion_condition; gar_spot_dolg_blokpost: target_story_id (configs/gameplay/tasks_storyline.xml:717)
- Явные предметы: part_krovosos_jaw count=3 (scripts/sak_dialog.script:854)

## Ящик с инструментом — sak_repair_box
- Источник: configs/gameplay/tasks_storyline.xml:1008.
- Локации: l10_radar.
- Запуск через info: sak_repair_box_start.
- Цель 0: sak_repair_box_done: completion_condition (configs/gameplay/tasks_storyline.xml:1010)
- Цель 1: sak_repair_box_have: completion_condition (configs/gameplay/tasks_storyline.xml:1016)
- Цель 2: sak_repair_box_done: completion_condition; Sak: target_story_id (configs/gameplay/tasks_storyline.xml:1020)
- Эффекты callback (не гарантированная награда): gives_item inventory_sakbox_05 count=default_or_computed (scripts/sak_dialog.script:1087)

