# Ветка tasks_buusty

Файл активной регистрации. Принадлежность ветке не означает обязательность, порядок или достижимость. Для каждого задания — исходный ID, info-start, objective и явные item/callback effects.

## "Инферно" — sidor_new_kvest_task
- Источник: configs/gameplay/tasks_buusty.xml:270.
- Локации: l01_escape.
- Запуск через info: sidor_stvol_start.
- Цель 0: sidor_stvol_done: completion_condition (configs/gameplay/tasks_buusty.xml:272)
- Цель 1: buusty_dialog.sidor_inferno_have: completion_condition; sidor_stvol_have: gives_on_completion (configs/gameplay/tasks_buusty.xml:278)
- Цель 2: sidor_stvol_done: completion_condition; Escape_Trader: target_story_id (configs/gameplay/tasks_buusty.xml:283)
- Явные предметы: af_inferno count=1 (scripts/buusty_dialog.script:1713)
- Эффекты callback (не гарантированная награда): gives_item ammo_12x70_kart count=3 (scripts/buusty_dialog.script:1683); gives_item ammo_5.45x39_fmj count=3 (scripts/buusty_dialog.script:1684)

## "Чёрный ангел" — black_angel_quest_task
- Источник: configs/gameplay/tasks_buusty.xml:1.
- Локации: l01_escape.
- Запуск через info: info_angel_start.
- Цель 0: info_angel_done: completion_condition (configs/gameplay/tasks_buusty.xml:3)
- Цель 1: buusty_dialog.black_angel_have: completion_condition; info_angel_have: gives_on_completion (configs/gameplay/tasks_buusty.xml:9)
- Цель 2: info_angel_done: completion_condition; Escape_novice_lager_volk: target_story_id (configs/gameplay/tasks_buusty.xml:14)
- Явные предметы: af_black_angel count=1 (scripts/buusty_dialog.script:110)
- Эффекты callback (не гарантированная награда): gives_item af_dik_3 count=default_or_computed (scripts/buusty_dialog.script:105)

## «Курчатовский котёл» — help_kur_zashita
- Источник: configs/gameplay/tasks_buusty.xml:629.
- Локации: l37_kurchatov.
- Запуск через info: kur_zashita_start.
- Цель 0: kur_zashita_done: completion_condition (configs/gameplay/tasks_buusty.xml:631)
- Цель 1: buusty_dialog.kur_zashita_have: completion_condition; kur_zashita_have: completion_condition (configs/gameplay/tasks_buusty.xml:637)
- Цель 2: kur_zashita_done: completion_condition; katana_npc: target_story_id (configs/gameplay/tasks_buusty.xml:642)

## Архивные документы — dimak_doki_naity_task
- Источник: configs/gameplay/tasks_buusty.xml:204.
- Локации: не подтверждено.
- Запуск через info: dimak_doki_start.
- Цель 0: doki_dimak_done: completion_condition (configs/gameplay/tasks_buusty.xml:206)
- Цель 1: buusty_dialog.doki_dimak_have: completion_condition; doki_dimak_have: gives_on_completion (configs/gameplay/tasks_buusty.xml:212)
- Цель 2: doki_dimak_done: completion_condition; pri_dimak: target_story_id (configs/gameplay/tasks_buusty.xml:217)
- Явные предметы: old_document_dimak_1 count=1 (scripts/buusty_dialog.script:1096); old_document_dimak_2 count=1 (scripts/buusty_dialog.script:1097); old_document_dimak_3 count=1 (scripts/buusty_dialog.script:1098)

## Безвыходная ситуация — help_team_savickiy
- Источник: configs/gameplay/tasks_buusty.xml:586.
- Локации: l57_outskirts.
- Запуск через info: savickiy_snaryaga_start.
- Цель 0: savickiy_snaryaga_done: completion_condition (configs/gameplay/tasks_buusty.xml:588)
- Цель 1: buusty_dialog.savickiy_snaryaga_have: completion_condition; savickiy_snaryaga_have: completion_condition (configs/gameplay/tasks_buusty.xml:594)
- Цель 2: savickiy_snaryaga_done: completion_condition; out_kapitan_savickiy: target_story_id (configs/gameplay/tasks_buusty.xml:599)
- Явные предметы: ammo_9x39_pab9 count=16 (scripts/buusty_dialog.script:3817); ammo_vog-25 count=20 (scripts/buusty_dialog.script:3818); bread count=20 (scripts/buusty_dialog.script:3821); conserva count=20 (scripts/buusty_dialog.script:3823); flaska count=20 (scripts/buusty_dialog.script:3824); kolbasa count=20 (scripts/buusty_dialog.script:3822); repair_item_outfit count=10 (scripts/buusty_dialog.script:3819); repair_item_weapon count=10 (scripts/buusty_dialog.script:3820)

## Безумный доктор — crazy_surgery
- Источник: configs/gameplay/tasks_buusty.xml:400.
- Локации: l57_outskirts.
- Запуск через info: crazy_surgery_start.
- Цель 0: crazy_surgery_have: completion_condition (configs/gameplay/tasks_buusty.xml:402)
- Цель 1: crazy_surgery_shurup: completion_condition (configs/gameplay/tasks_buusty.xml:408)
- Цель 2: crazy_surgery_laperuz: completion_condition (configs/gameplay/tasks_buusty.xml:412)
- Цель 3: crazy_surgery_have: completion_condition (configs/gameplay/tasks_buusty.xml:416)

## Бермудский треугольник — sych_dshor_quest_task
- Источник: configs/gameplay/tasks_buusty.xml:716.
- Локации: zaton.
- Запуск через info: sych_dshor_quest.
- Цель 0: sych_dshor_done: completion_condition; sych_quest_proval: fail_condition (configs/gameplay/tasks_buusty.xml:718)
- Цель 1: sych_dshor_done: completion_condition; sych_quest_proval: fail_condition; zat_sc_sych: target_story_id (configs/gameplay/tasks_buusty.xml:725)

## Блокнот Димака — dimak_bloknot_naity_task
- Источник: configs/gameplay/tasks_buusty.xml:121.
- Локации: не подтверждено.
- Запуск через info: dimak_bloknot_start.
- Цель 0: dimak_bloknot_done: completion_condition (configs/gameplay/tasks_buusty.xml:123)
- Цель 1: buusty_dialog.dimak_bloknot_have: completion_condition; dimak_bloknot_have: gives_on_completion (configs/gameplay/tasks_buusty.xml:129)
- Цель 2: dimak_bloknot_done: completion_condition; pri_dimak: target_story_id (configs/gameplay/tasks_buusty.xml:134)
- Явные предметы: dimak_book count=1 (scripts/buusty_dialog.script:779)

## Брешь в защите — hiko_targeting
- Источник: configs/gameplay/tasks_buusty.xml:542.
- Локации: l57_outskirts.
- Запуск через info: hiko_support_done.
- Цель 0: hiko_targeting_done: completion_condition (configs/gameplay/tasks_buusty.xml:544)
- Цель 1: hiko_targeting_have: completion_condition (configs/gameplay/tasks_buusty.xml:550)
- Цель 2: hiko_targeting_done: completion_condition; hiko_outskirts: target_story_id (configs/gameplay/tasks_buusty.xml:554)

## Доклад Верницкого — katana_doklad_quest
- Источник: configs/gameplay/tasks_buusty.xml:651.
- Локации: не подтверждено.
- Запуск через info: katana_doklad_start.
- Цель 0: katana_doklad_done: completion_condition (configs/gameplay/tasks_buusty.xml:653)
- Цель 1: buusty_dialog.doclad_x14_have: completion_condition (configs/gameplay/tasks_buusty.xml:659)
- Цель 2: katana_doklad_done: completion_condition; sci_prof_lucenko: target_story_id (configs/gameplay/tasks_buusty.xml:663)
- Явные предметы: doclad_x14 count=default_or_computed (scripts/buusty_dialog.script:5659)

## Доступ в Х-17 — karlik_ystinov
- Источник: configs/gameplay/tasks_buusty.xml:447.
- Локации: не подтверждено.
- Запуск через info: karlik_ystinov_start.
- Цель 0: first_visit_x17: completion_condition (configs/gameplay/tasks_buusty.xml:449)
- Цель 1: karlik_ystinov_have: completion_condition (configs/gameplay/tasks_buusty.xml:455)
- Цель 2: karlik_ystinov_done: completion_condition (configs/gameplay/tasks_buusty.xml:459)
- Цель 3: first_visit_x17: completion_condition (configs/gameplay/tasks_buusty.xml:463)

## Загадка изделия «Фотон» — izdelie_foton
- Источник: configs/gameplay/tasks_buusty.xml:423.
- Локации: не подтверждено.
- Запуск через info: izdelie_foton_start.
- Цель 0: modfire_outfit_start: completion_condition (configs/gameplay/tasks_buusty.xml:425)
- Цель 1: buusty_dialog.izdelie_foton_have: completion_condition; izdelie_foton_have: gives_on_completion (configs/gameplay/tasks_buusty.xml:431)
- Цель 2: izdelie_foton_foto: completion_condition (configs/gameplay/tasks_buusty.xml:436)
- Цель 3: modfire_outfit_start: completion_condition (configs/gameplay/tasks_buusty.xml:440)

## Изготовление мази — kalmyak_ingr_naity_task
- Источник: configs/gameplay/tasks_buusty.xml:101.
- Локации: marsh.
- Запуск через info: kalmyak_ingr_start.
- Цель 0: kalmyak_ingr_done: completion_condition (configs/gameplay/tasks_buusty.xml:103)
- Цель 1: buusty_dialog.kalmyak_ingr_have: completion_condition; kalmyak_ingr_have: gives_on_completion (configs/gameplay/tasks_buusty.xml:109)
- Цель 2: kalmyak_ingr_done: completion_condition; kalmyak: target_story_id (configs/gameplay/tasks_buusty.xml:114)
- Явные предметы: d_pantenol count=1 (scripts/buusty_dialog.script:692); part_burer_red_hand count=1 (scripts/buusty_dialog.script:694); part_krovosos_red_jaw count=1 (scripts/buusty_dialog.script:693); red_mozg count=1 (scripts/buusty_dialog.script:695)

## Код от двери в Подземке Припяти — damned_codedoor
- Источник: configs/gameplay/tasks_buusty.xml:1005.
- Локации: l49u_damned.
- Запуск через info: damned_door_closed.
- Цель 0: damned_password_info: completion_condition (configs/gameplay/tasks_buusty.xml:1007)
- Цель 1: damned_password_info: completion_condition (configs/gameplay/tasks_buusty.xml:1013)

## Компьютерный шмон — lucenko_hd_quest
- Источник: configs/gameplay/tasks_buusty.xml:693.
- Локации: не подтверждено.
- Запуск через info: lucenko_hd_start.
- Цель 0: lucenko_hd_done: completion_condition (configs/gameplay/tasks_buusty.xml:695)
- Цель 1: buusty_dialog.x14_inventory_have: completion_condition (configs/gameplay/tasks_buusty.xml:701)
- Цель 2: lucenko_hd_done: completion_condition; sci_prof_lucenko: target_story_id (configs/gameplay/tasks_buusty.xml:705)
- Явные предметы: flash_x14 count=1 (scripts/buusty_dialog.script:5701); hard_disk_x14 count=2 (scripts/buusty_dialog.script:5700)

## КПК Димака — dimak_pda_naity_task
- Источник: configs/gameplay/tasks_buusty.xml:162.
- Локации: не подтверждено.
- Запуск через info: dimak_pda_start.
- Цель 0: pda_dimak_done: completion_condition (configs/gameplay/tasks_buusty.xml:164)
- Цель 1: buusty_dialog.pda_dimak_have: completion_condition; pda_dimak_have: gives_on_completion (configs/gameplay/tasks_buusty.xml:170)
- Цель 2: pda_dimak_done: completion_condition; pri_dimak: target_story_id (configs/gameplay/tasks_buusty.xml:175)
- Явные предметы: pda_dimak count=1 (scripts/buusty_dialog.script:1023)

## Лекарство для Кузькиной Матери — kuzmat_new_kvest_task
- Источник: configs/gameplay/tasks_buusty.xml:333.
- Локации: l01_escape, zaton.
- Запуск через info: kuzmat_lek_start.
- Цель 0: kuzmat_lek_done: completion_condition; upiter_baty_proval: fail_condition (configs/gameplay/tasks_buusty.xml:335)
- Цель 1: buusty_dialog.kuzmat_lek_have: completion_condition; kuzmat_lek_have: gives_on_completion (configs/gameplay/tasks_buusty.xml:342)
- Цель 2: kuzmat_lek_done: completion_condition (configs/gameplay/tasks_buusty.xml:347)
- Явные предметы: lekarstvo_kuzmat count=10 (scripts/buusty_dialog.script:1916)
- Эффекты callback (не гарантированная награда): gives_money 120000 count=default_or_computed (scripts/buusty_dialog.script:1906)

## Лекарство для отца Ариадны — ari_lek_naity_task
- Источник: configs/gameplay/tasks_buusty.xml:81.
- Локации: не подтверждено.
- Запуск через info: ari_lek_start.
- Цель 0: ari_lek_done: completion_condition (configs/gameplay/tasks_buusty.xml:83)
- Цель 1: buusty_dialog.ari_lek_have: completion_condition; ari_lek_have: gives_on_completion (configs/gameplay/tasks_buusty.xml:89)
- Цель 2: ari_lek_done: completion_condition; marsh_ariadna: target_story_id (configs/gameplay/tasks_buusty.xml:94)
- Явные предметы: lekar_batya_ari count=1 (scripts/buusty_dialog.script:713)
- Эффекты callback (не гарантированная награда): gives_item ammo_7.62x39_k count=3 (scripts/buusty_dialog.script:641)

## Миссия выполнима — mission_possible
- Источник: configs/gameplay/tasks_buusty.xml:563.
- Локации: l57_outskirts.
- Запуск через info: mission_possible_start.
- Цель 0: mission_possible_done: completion_condition; mission_possible_proval: fail_condition (configs/gameplay/tasks_buusty.xml:565)
- Цель 1: buusty_dialog.mission_possible_have: completion_condition; mission_possible_have: completion_condition (configs/gameplay/tasks_buusty.xml:572)
- Цель 2: mission_possible_done: completion_condition; hiko_outskirts: target_story_id (configs/gameplay/tasks_buusty.xml:577)

## Ноутбук для Ааза — aaz_note_naity_task
- Источник: configs/gameplay/tasks_buusty.xml:183.
- Локации: не подтверждено.
- Запуск через info: aaz_note_start.
- Цель 0: aaz_note_done: completion_condition (configs/gameplay/tasks_buusty.xml:185)
- Цель 1: buusty_dialog.aaz_note_have: completion_condition; aaz_note_have: gives_on_completion (configs/gameplay/tasks_buusty.xml:191)
- Цель 2: aaz_note_done: completion_condition; aaz_upi: target_story_id (configs/gameplay/tasks_buusty.xml:196)
- Явные предметы: notebook_aaz count=1 (scripts/buusty_dialog.script:1012)

## Особый бронекостюм — modfire_outfit
- Источник: configs/gameplay/tasks_buusty.xml:470.
- Локации: marsh.
- Запуск через info: modfire_outfit_start.
- Цель 0: modfire_outfit_done: completion_condition (configs/gameplay/tasks_buusty.xml:472)
- Цель 1: buusty_dialog.modfire_outfit_have: completion_condition; modfire_outfit_have: gives_on_completion (configs/gameplay/tasks_buusty.xml:478)
- Цель 2: modfire_outfit_end: completion_condition (configs/gameplay/tasks_buusty.xml:483)
- Цель 3: modfire_outfit_done: completion_condition; marsh_remont: target_story_id (configs/gameplay/tasks_buusty.xml:487)
- Явные предметы: af_armor_4 count=2 (scripts/buusty_dialog.script:3355); af_buliz count=3 (scripts/buusty_dialog.script:3357); caps_zharka count=1 (scripts/buusty_dialog.script:3356); fire_outfit count=1 (scripts/buusty_dialog.script:3353); scientist_suit_white count=1 (scripts/buusty_dialog.script:3354)

## Отстрел гигантов — fanat_bronik_quest_task
- Источник: configs/gameplay/tasks_buusty.xml:21.
- Локации: l01_escape.
- Запуск через info: fanat_bronik_start.
- Цель 0: info_hands_done: completion_condition (configs/gameplay/tasks_buusty.xml:23)
- Цель 1: info_hands_have: completion_condition (configs/gameplay/tasks_buusty.xml:29)
- Цель 2: info_hands_done: completion_condition; esc_lager_leader: target_story_id (configs/gameplay/tasks_buusty.xml:33)
- Явные предметы: fanat_zapiska count=1 (scripts/buusty_dialog.script:180)
- Эффекты callback (не гарантированная награда): removes_item fanat_zapiska count=default_or_computed (scripts/buusty_dialog.script:185)

## Побег из Шоушенка — obmorok_zadanie_task
- Источник: configs/gameplay/tasks_buusty.xml:855.
- Локации: не подтверждено.
- Запуск через info: obmorok_uletel.
- Цель 0: pobeg_iz_shawshank3: completion_condition (configs/gameplay/tasks_buusty.xml:857)
- Цель 1: tumenskiy_find: completion_condition; dshor_tumenskiy: target_story_id (configs/gameplay/tasks_buusty.xml:863)
- Цель 2: pobeg_iz_shawshank3: completion_condition (configs/gameplay/tasks_buusty.xml:869)

## Подгон на юбилей — vanga_beylis_quest
- Источник: configs/gameplay/tasks_buusty.xml:672.
- Локации: не подтверждено.
- Запуск через info: vanga_beylis_start.
- Цель 0: vanga_beylis_done: completion_condition (configs/gameplay/tasks_buusty.xml:674)
- Цель 1: buusty_dialog.vanga_beylis_have: completion_condition (configs/gameplay/tasks_buusty.xml:680)
- Цель 2: vanga_beylis_done: completion_condition; vanga_npc: target_story_id (configs/gameplay/tasks_buusty.xml:684)
- Явные предметы: leker_beylis count=20 (scripts/buusty_dialog.script:5646)
- Эффекты callback (не гарантированная награда): gives_item ammo_12x70_kart count=3 (scripts/buusty_dialog.script:5629); gives_item ammo_5.56x45_ap count=2 (scripts/buusty_dialog.script:5625); gives_item ammo_5.56x45_ss190 count=2 (scripts/buusty_dialog.script:5624); gives_item ammo_m209 count=4 (scripts/buusty_dialog.script:5626); gives_item conserva count=2 (scripts/buusty_dialog.script:5630); gives_item grenade_m61 count=2 (scripts/buusty_dialog.script:5628); gives_item grenade_napalm count=2 (scripts/buusty_dialog.script:5627); gives_item medkit_army count=2 (scripts/buusty_dialog.script:5631); gives_item sigaret count=2 (scripts/buusty_dialog.script:5632); gives_item wpn_addon_grenade_launcher_m203 count=default_or_computed (scripts/buusty_dialog.script:5623); gives_item wpn_g36e count=default_or_computed (scripts/buusty_dialog.script:5622)

## Поиск Александрыча — alexandrych_find
- Источник: configs/gameplay/tasks_buusty.xml:292.
- Локации: marsh.
- Запуск через info: holod_alex.
- Цель 0: alexandrych_box_start: completion_condition (configs/gameplay/tasks_buusty.xml:294)
- Цель 1: alexandrych_box_start: completion_condition; alexandrych_marsh: target_story_id (configs/gameplay/tasks_buusty.xml:299)

## Работа на Дану — dana_zadanie_first_task
- Источник: configs/gameplay/tasks_buusty.xml:918.
- Локации: l40_dshor.
- Запуск через info: dana_zadanie_first.
- Цель 0: dana_zadanie_first_done: completion_condition (configs/gameplay/tasks_buusty.xml:920)
- Цель 1: buusty_dialog.chernobyl_wine_have: completion_condition (configs/gameplay/tasks_buusty.xml:926)
- Цель 2: dana_zadanie_first_done: completion_condition; dshor_dana: target_story_id (configs/gameplay/tasks_buusty.xml:930)
- Явные предметы: chernobyl_wine count=2 (scripts/buusty_dialog.script:7041)

## Работа на Дану — dana_zadanie_second_task
- Источник: configs/gameplay/tasks_buusty.xml:939.
- Локации: l40_dshor.
- Запуск через info: dana_zadanie_second.
- Цель 0: dana_zadanie_second_done: completion_condition (configs/gameplay/tasks_buusty.xml:941)
- Цель 1: buusty_dialog.beloe_wine_have: completion_condition (configs/gameplay/tasks_buusty.xml:947)
- Цель 2: dana_zadanie_second_done: completion_condition; dshor_dana: target_story_id (configs/gameplay/tasks_buusty.xml:951)
- Явные предметы: beloe_wine count=2 (scripts/buusty_dialog.script:7073)

## Работа на Дану — dana_zadanie_third_task
- Источник: configs/gameplay/tasks_buusty.xml:960.
- Локации: l40_dshor.
- Запуск через info: dana_zadanie_third.
- Цель 0: dana_zadanie_third_done: completion_condition (configs/gameplay/tasks_buusty.xml:962)
- Цель 1: buusty_dialog.leker_dana_have: completion_condition (configs/gameplay/tasks_buusty.xml:968)
- Цель 2: dana_zadanie_third_done: completion_condition; dshor_dana: target_story_id (configs/gameplay/tasks_buusty.xml:972)
- Явные предметы: leker_beylis count=3 (scripts/buusty_dialog.script:7148)

## Работа на паразитов — homa_zadanie_fifth_task
- Источник: configs/gameplay/tasks_buusty.xml:831.
- Локации: не подтверждено.
- Запуск через info: homa_zadanie_fifth.
- Цель 0: homa_zadanie_fifth_done: completion_condition; homa_zadanie_proval: fail_condition (configs/gameplay/tasks_buusty.xml:833)
- Цель 1: buusty_dialog.karta_dshor_have: completion_condition; homa_zadanie_proval: fail_condition (configs/gameplay/tasks_buusty.xml:840)
- Цель 2: homa_zadanie_fifth_done: completion_condition; homa_zadanie_proval: fail_condition; dshor_homa: target_story_id (configs/gameplay/tasks_buusty.xml:845)
- Явные предметы: karta_dshor count=default_or_computed (scripts/buusty_dialog.script:6494)
- Эффекты callback (не гарантированная награда): gives_item ammo_9x19_fmj count=3 (scripts/buusty_dialog.script:6481); gives_item wpn_beretta count=default_or_computed (scripts/buusty_dialog.script:6480); gives_item ammo_9x18_fmj count=2 (scripts/buusty_dialog.script:6488); gives_item wpn_pm count=default_or_computed (scripts/buusty_dialog.script:6487)

## Работа на паразитов — homa_zadanie_first_task
- Источник: configs/gameplay/tasks_buusty.xml:735.
- Локации: не подтверждено.
- Запуск через info: homa_zadanie_first.
- Цель 0: homa_zadanie_first_done: completion_condition; homa_zadanie_proval: fail_condition (configs/gameplay/tasks_buusty.xml:737)
- Цель 1: buusty_dialog.is_complete_quest: completion_condition; homa_zadanie_proval: fail_condition (configs/gameplay/tasks_buusty.xml:744)
- Цель 2: homa_zadanie_first_done: completion_condition; homa_zadanie_proval: fail_condition; dshor_homa: target_story_id (configs/gameplay/tasks_buusty.xml:749)
- Эффекты callback (не гарантированная награда): gives_item arc_art_box_8basic count=default_or_computed (scripts/buusty_dialog.script:6197); gives_item det_artefact_indy count=default_or_computed (scripts/buusty_dialog.script:6196); gives_item novice_outfit count=default_or_computed (scripts/buusty_dialog.script:6195); gives_item wpn_knife count=default_or_computed (scripts/buusty_dialog.script:6194)

## Работа на паразитов — homa_zadanie_fourth_task
- Источник: configs/gameplay/tasks_buusty.xml:807.
- Локации: не подтверждено.
- Запуск через info: homa_zadanie_fourth.
- Цель 0: homa_zadanie_fourth_done: completion_condition; homa_zadanie_proval: fail_condition (configs/gameplay/tasks_buusty.xml:809)
- Цель 1: homa_zadanie_fourth_have: completion_condition; homa_zadanie_proval: fail_condition (configs/gameplay/tasks_buusty.xml:816)
- Цель 2: homa_zadanie_fourth_done: completion_condition; homa_zadanie_proval: fail_condition; dshor_homa: target_story_id (configs/gameplay/tasks_buusty.xml:821)

## Работа на паразитов — homa_zadanie_second_task
- Источник: configs/gameplay/tasks_buusty.xml:759.
- Локации: не подтверждено.
- Запуск через info: homa_zadanie_second.
- Цель 0: homa_zadanie_second_done: completion_condition; homa_zadanie_proval: fail_condition (configs/gameplay/tasks_buusty.xml:761)
- Цель 1: buusty_dialog.dshor_electra_green_have: completion_condition; homa_zadanie_proval: fail_condition (configs/gameplay/tasks_buusty.xml:768)
- Цель 2: homa_zadanie_second_done: completion_condition; homa_zadanie_proval: fail_condition; dshor_homa: target_story_id (configs/gameplay/tasks_buusty.xml:773)
- Явные предметы: af_electra_green count=default_or_computed (scripts/buusty_dialog.script:6348)

## Работа на паразитов — homa_zadanie_third_task
- Источник: configs/gameplay/tasks_buusty.xml:783.
- Локации: не подтверждено.
- Запуск через info: homa_zadanie_third.
- Цель 0: homa_zadanie_third_done: completion_condition; homa_zadanie_proval: fail_condition (configs/gameplay/tasks_buusty.xml:785)
- Цель 1: buusty_dialog.flesh_meat_have: completion_condition; homa_zadanie_proval: fail_condition (configs/gameplay/tasks_buusty.xml:792)
- Цель 2: homa_zadanie_third_done: completion_condition; homa_zadanie_proval: fail_condition; dshor_homa: target_story_id (configs/gameplay/tasks_buusty.xml:797)
- Явные предметы: part_flesh_meat count=20 (scripts/buusty_dialog.script:6410)

## Работа на Хана — han_zadanie_first_task
- Источник: configs/gameplay/tasks_buusty.xml:876.
- Локации: l40_dshor.
- Запуск через info: han_zadanie_first.
- Цель 0: han_zadanie_first_done: completion_condition (configs/gameplay/tasks_buusty.xml:878)
- Цель 1: buusty_dialog.han_yachik_have: completion_condition (configs/gameplay/tasks_buusty.xml:884)
- Цель 2: han_zadanie_first_done: completion_condition; dshor_han: target_story_id (configs/gameplay/tasks_buusty.xml:888)
- Явные предметы: yachik_edy count=3 (scripts/buusty_dialog.script:6987)

## Работа на Хана — han_zadanie_second_task
- Источник: configs/gameplay/tasks_buusty.xml:897.
- Локации: l40_dshor.
- Запуск через info: han_zadanie_second.
- Цель 0: han_zadanie_second_done: completion_condition (configs/gameplay/tasks_buusty.xml:899)
- Цель 1: buusty_dialog.han_sguschenka_have: completion_condition (configs/gameplay/tasks_buusty.xml:905)
- Цель 2: han_zadanie_second_done: completion_condition; dshor_han: target_story_id (configs/gameplay/tasks_buusty.xml:909)
- Явные предметы: sguschenka count=80 (scripts/buusty_dialog.script:7023)

## Ружьё для Креста — krest_stvol_quest_task
- Источник: configs/gameplay/tasks_buusty.xml:40.
- Локации: puzir.
- Запуск через info: info_krest_start.
- Цель 0: krest_stvol_done: completion_condition (configs/gameplay/tasks_buusty.xml:42)
- Цель 1: buusty_dialog.stvol_krest_have: completion_condition; krest_stvol_have: gives_on_completion (configs/gameplay/tasks_buusty.xml:48)
- Цель 2: krest_stvol_done: completion_condition; puzir_crest: target_story_id (configs/gameplay/tasks_buusty.xml:53)
- Явные предметы: wpn_aa12_m1 count=1 (scripts/buusty_dialog.script:274)

## Снаряжение для штурма — hiko_support
- Источник: configs/gameplay/tasks_buusty.xml:521.
- Локации: l57_outskirts.
- Запуск через info: hiko_support_start.
- Цель 0: hiko_support_done: completion_condition (configs/gameplay/tasks_buusty.xml:523)
- Цель 1: hiko_support_have: completion_condition (configs/gameplay/tasks_buusty.xml:529)
- Цель 2: hiko_support_done: completion_condition; hiko_outskirts: target_story_id (configs/gameplay/tasks_buusty.xml:533)
- Эффекты callback (не гарантированная награда): gives_item amk_metka count=1 (scripts/buusty_dialog.script:3527)

## Совместный путь — morozko_kvest_task
- Источник: configs/gameplay/tasks_buusty.xml:381.
- Локации: jupiter.
- Запуск через info: morozko_start.
- Цель 0: morozko_done: completion_condition; morozko_proval: fail_condition (configs/gameplay/tasks_buusty.xml:383)
- Цель 1: morozko_done: completion_condition; morozko_proval: fail_condition (configs/gameplay/tasks_buusty.xml:389)

## Сорвать сделку — upiter_sdelka_task
- Источник: configs/gameplay/tasks_buusty.xml:356.
- Локации: l01_escape, l08_yantar, zaton.
- Запуск через info: upiter_sdelka_start.
- Цель 0: upiter_sdelka_done: completion_condition; upiter_sdelka_proval: fail_condition (configs/gameplay/tasks_buusty.xml:358)
- Цель 1: buusty_dialog.upiter_sdelka_have: completion_condition; upiter_sdelka_proval: fail_condition; upiter_sdelka_have: gives_on_completion (configs/gameplay/tasks_buusty.xml:365)
- Цель 2: upiter_sdelka_done: completion_condition; upiter_sdelka_proval: fail_condition; yan_general_ecolog: target_story_id (configs/gameplay/tasks_buusty.xml:371)

## Спуск в преисподнюю — x17_hell
- Источник: configs/gameplay/tasks_buusty.xml:496.
- Локации: не подтверждено.
- Запуск через info: x17_hell_start.
- Цель 0: x17_hell_escape: completion_condition (configs/gameplay/tasks_buusty.xml:498)
- Цель 1: x17_hell_have: completion_condition (configs/gameplay/tasks_buusty.xml:504)
- Цель 2: buusty_dialog.x17_hell_done: completion_condition; x17_hell_done: gives_on_completion (configs/gameplay/tasks_buusty.xml:508)
- Цель 3: buusty_dialog.x17_hell_escape: completion_condition; x17_hell_escape: gives_on_completion (configs/gameplay/tasks_buusty.xml:513)
- Явные предметы: karta_darkscape count=1 (scripts/buusty_dialog.script:3467); trubnikov_pda count=1 (scripts/buusty_dialog.script:3507)

## Тайник Креста — nayti_nychku_v_labe_task
- Источник: configs/gameplay/tasks_buusty.xml:61.
- Локации: puzir.
- Запуск через info: taynik_laba_start.
- Цель 0: taynik_laba_done: completion_condition (configs/gameplay/tasks_buusty.xml:63)
- Цель 1: buusty_dialog.zapiska_razvedka_have: completion_condition; taynik_laba_have: gives_on_completion (configs/gameplay/tasks_buusty.xml:69)
- Цель 2: taynik_laba_done: completion_condition; marsh_ariadna: target_story_id (configs/gameplay/tasks_buusty.xml:74)
- Явные предметы: wpn_aa12_m1 count=1 (scripts/buusty_dialog.script:274); razved_karta count=1 (scripts/buusty_dialog.script:636)
- Эффекты callback (не гарантированная награда): removes_money 80000 count=default_or_computed (scripts/buusty_dialog.script:289); removes_item wpn_aa12_m1 count=1 (scripts/buusty_dialog.script:279)

## Телевизор для Димака — dimak_tele_naity_task
- Источник: configs/gameplay/tasks_buusty.xml:141.
- Локации: не подтверждено.
- Запуск через info: dimak_tele_start.
- Цель 0: dimak_tele_done: completion_condition (configs/gameplay/tasks_buusty.xml:143)
- Цель 1: buusty_dialog.dimak_televizor_have: completion_condition; dimak_tele_have: gives_on_completion (configs/gameplay/tasks_buusty.xml:149)
- Цель 2: dimak_tele_done: completion_condition; pri_dimak: target_story_id (configs/gameplay/tasks_buusty.xml:154)
- Явные предметы: televizor count=1 (scripts/buusty_dialog.script:871)

## Тряхнуть наёмников на Юпитере — buusty_kvest_task
- Источник: configs/gameplay/tasks_buusty.xml:225.
- Локации: l01_escape, zaton.
- Запуск через info: buusty_kvest_start.
- Цель 0: buusty_kvest_done: completion_condition (configs/gameplay/tasks_buusty.xml:227)
- Цель 1: buusty_dialog.buusty_case_have: completion_condition; buusty_kvest_have: gives_on_completion (configs/gameplay/tasks_buusty.xml:233)
- Цель 2: buusty_kvest_done: completion_condition; esc_buusty: target_story_id (configs/gameplay/tasks_buusty.xml:238)
- Явные предметы: case_buusty count=1 (scripts/buusty_dialog.script:1355)

## Узнать, что случилось с группой Александрыча — alexandrych_new_kvest_task
- Источник: configs/gameplay/tasks_buusty.xml:307.
- Локации: не подтверждено.
- Запуск через info: alexandrych_box_start.
- Цель 0: alexandrych_box_done: completion_condition; alexandrych_new_kvest_proval: fail_condition (configs/gameplay/tasks_buusty.xml:309)
- Цель 1: buusty_dialog.box_alexandrych_have: completion_condition; alexandrych_new_kvest_proval: fail_condition; alexandrych_box_have: gives_on_completion (configs/gameplay/tasks_buusty.xml:316)
- Цель 2: alexandrych_box_done: completion_condition; alexandrych_new_kvest_proval: fail_condition; alexandrych_marsh: target_story_id (configs/gameplay/tasks_buusty.xml:322)
- Явные предметы: box_alexandrych count=3 (scripts/buusty_dialog.script:1828)

## Украденные карты — vernut_maps_task
- Источник: configs/gameplay/tasks_buusty.xml:982.
- Локации: не подтверждено.
- Запуск через info: vernut_maps_start.
- Цель 0: vernut_maps_done: completion_condition; vernut_maps_proval: fail_condition (configs/gameplay/tasks_buusty.xml:984)
- Цель 1: new_spawn.btm_prichindaly_have: completion_condition; vernut_maps_proval: fail_condition (configs/gameplay/tasks_buusty.xml:991)
- Цель 2: vernut_maps_done: completion_condition; vernut_maps_proval: fail_condition; tm_brother_2chaes: target_story_id (configs/gameplay/tasks_buusty.xml:996)
- Явные предметы: chemodan_monolita count=1 (scripts/new_spawn.script:1337); pda_mono_voen count=1 (scripts/new_spawn.script:1338); pda_sniper_voen count=1 (scripts/new_spawn.script:1339)

## Утерянный вольтметр — winsor_quest
- Источник: configs/gameplay/tasks_buusty.xml:608.
- Локации: не подтверждено.
- Запуск через info: voltmetr_winsor_start.
- Цель 0: voltmetr_winsor_done: completion_condition (configs/gameplay/tasks_buusty.xml:610)
- Цель 1: buusty_dialog.voltmetr_winsor_have: completion_condition (configs/gameplay/tasks_buusty.xml:616)
- Цель 2: voltmetr_winsor_done: completion_condition; npc_winsor: target_story_id (configs/gameplay/tasks_buusty.xml:620)
- Явные предметы: voltmetr_winsor count=1 (scripts/buusty_dialog.script:5404)

## Части монстров — voron_new_kvest_task
- Источник: configs/gameplay/tasks_buusty.xml:246.
- Локации: l02_garbage.
- Запуск через info: voron_new_kvest_start.
- Цель 0: voron_new_kvest_done: completion_condition (configs/gameplay/tasks_buusty.xml:248)
- Цель 1: buusty_dialog.voron_prichindaly_have: completion_condition; voron_prichindaly_have: gives_on_completion (configs/gameplay/tasks_buusty.xml:254)
- Цель 2: voron_new_kvest_done: completion_condition; amk_vitek_voron: target_story_id (configs/gameplay/tasks_buusty.xml:259)
- Явные предметы: part_deathclaw_antler count=10 (scripts/buusty_dialog.script:1391); part_digitis_biblio count=10 (scripts/buusty_dialog.script:1392); red_mozg count=1 (scripts/buusty_dialog.script:1393)

## Экскурсия в Курчатов — katana_find
- Источник: configs/gameplay/tasks_buusty.xml:1021.
- Локации: l01_escape, zaton.
- Запуск через info: katana_find_start.
- Цель 0: katana_find_done: completion_condition; katana_find_proval: fail_condition (configs/gameplay/tasks_buusty.xml:1023)
- Цель 1: katana_find_done: completion_condition; katana_find_proval: fail_condition (configs/gameplay/tasks_buusty.xml:1030)

