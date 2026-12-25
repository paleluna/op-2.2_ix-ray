# Ветка tasks_new

Файл активной регистрации. Принадлежность ветке не означает обязательность, порядок или достижимость. Для каждого задания — исходный ID, info-start, objective и явные item/callback effects.

## "Золотой ломоть" — gold_art
- Источник: configs/gameplay/tasks_new.xml:676.
- Локации: generators, l10_radar.
- Запуск через info: gold_art_start.
- Цель 0: gold_art_done: completion_condition (configs/gameplay/tasks_new.xml:678)
- Цель 1: gold_art.gold_art_have: completion_condition; gold_art_have: gives_on_completion (configs/gameplay/tasks_new.xml:683)
- Цель 2: gold_art_done: completion_condition; new_prizrak: target_story_id (configs/gameplay/tasks_new.xml:688)
- Явные предметы: af_gold_mincer_meat count=10 (scripts/akill/gold_art.script:50)

## "Пустынный Орёл" — freeman_eagle
- Источник: configs/gameplay/tasks_new.xml:107.
- Локации: l05_bar.
- Запуск через info: freeman_eagle_start.
- Цель 0: freeman_eagle_done: completion_condition (configs/gameplay/tasks_new.xml:109)
- Цель 1: new_dialog.freeman_eagle_have: completion_condition; freeman_eagle_have: gives_on_completion (configs/gameplay/tasks_new.xml:114)
- Цель 2: freeman_eagle_done: completion_condition; rostok_stalker: target_story_id (configs/gameplay/tasks_new.xml:119)
- Явные предметы: wpn_eagle_m1 count=default_or_computed (scripts/new_dialog.script:132)

## Брат Луис — brat_luis
- Источник: configs/gameplay/tasks_new.xml:1054.
- Локации: l05_bar.
- Запуск через info: brat_luis_start.
- Цель 0: brat_luis_have: completion_condition (configs/gameplay/tasks_new.xml:1056)
- Цель 1: brat_luis_have: completion_condition (configs/gameplay/tasks_new.xml:1062)

## Глушитель радиосигнала — borman_glushitel
- Источник: configs/gameplay/tasks_new.xml:936.
- Локации: l07_military, limansk.
- Запуск через info: borman_glushitel_start.
- Цель 0: borman_glushitel_done: completion_condition (configs/gameplay/tasks_new.xml:938)
- Цель 1: borman_glushitel_begin: completion_condition (configs/gameplay/tasks_new.xml:944)
- Цель 2: borman_glushitel_next: completion_condition; Mil_Miser: target_story_id (configs/gameplay/tasks_new.xml:948)
- Цель 3: borman_glushitel_have: completion_condition (configs/gameplay/tasks_new.xml:954)
- Цель 4: borman_glushitel_done: completion_condition; borman: target_story_id (configs/gameplay/tasks_new.xml:958)

## Дневник Призрака — treasure_ecolog
- Источник: configs/gameplay/tasks_new.xml:304.
- Локации: l08_yantar.
- Запуск через info: treasure_ecolog_start.
- Цель 0: treasure_ecolog_done: completion_condition (configs/gameplay/tasks_new.xml:306)
- Цель 1: new_dialog.treasure_ecolog_have: completion_condition; treasure_ecolog_have: gives_on_completion (configs/gameplay/tasks_new.xml:311)
- Цель 2: treasure_ecolog_done: completion_condition; yan_ecolog_help: target_story_id (configs/gameplay/tasks_new.xml:316)
- Явные предметы: new_book_prizrak count=default_or_computed (scripts/new_dialog.script:261)

## Дневники монолитовца — tri_tainik
- Источник: configs/gameplay/tasks_new.xml:696.
- Локации: generators, l10_radar.
- Запуск через info: tri_tainik_start.
- Цель 0: tri_tainik_done: completion_condition (configs/gameplay/tasks_new.xml:698)
- Цель 1: tri_tainik.tri_tainik_first: completion_condition (configs/gameplay/tasks_new.xml:703)
- Цель 2: tri_tainik.tri_tainik_second: completion_condition (configs/gameplay/tasks_new.xml:707)
- Цель 3: tri_tainik.tri_tainik_third: completion_condition (configs/gameplay/tasks_new.xml:711)
- Цель 4: tri_tainik_done: completion_condition; new_prizrak: target_story_id (configs/gameplay/tasks_new.xml:715)
- Явные предметы: new_prizrak_document1 count=default_or_computed (scripts/akill/tri_tainik.script:28); new_prizrak_document2 count=default_or_computed (scripts/akill/tri_tainik.script:31); new_prizrak_document3 count=default_or_computed (scripts/akill/tri_tainik.script:34)

## Документы для Клыка — klyak_forest_doc
- Источник: configs/gameplay/tasks_new.xml:1201.
- Локации: l05_bar.
- Запуск через info: klyak_forest_doc_start.
- Цель 0: klyak_forest_doc_done: completion_condition (configs/gameplay/tasks_new.xml:1203)
- Цель 1: new_dialog.klyak_forest_doc_have: completion_condition; klyak_forest_doc_have: gives_on_completion (configs/gameplay/tasks_new.xml:1209)
- Цель 2: klyak_forest_doc_done: completion_condition (configs/gameplay/tasks_new.xml:1214)
- Явные предметы: klyak_forest_doc count=1 (scripts/new_dialog.script:724)

## Документы из Х-10 — gavr_doc
- Источник: configs/gameplay/tasks_new.xml:149.
- Локации: l10u_bunker.
- Запуск через info: gavr_doc_start.
- Цель 0: gavr_doc_done: completion_condition (configs/gameplay/tasks_new.xml:151)
- Цель 1: new_dialog.gavr_doc_have: completion_condition; gavr_doc_have: gives_on_completion; radar_monolit_dead: target_story_id (configs/gameplay/tasks_new.xml:156)
- Цель 2: gavr_doc_done: completion_condition; mil_trader_gavr: target_story_id (configs/gameplay/tasks_new.xml:163)
- Явные предметы: lab_x10_documents count=default_or_computed (scripts/new_dialog.script:196)

## Заложники — kot_agro_mono
- Источник: configs/gameplay/tasks_new.xml:1033.
- Локации: l05_bar.
- Запуск через info: kot_agro_mono_start.
- Цель 0: kot_agro_mono_done: completion_condition; kot_agro_mono_fail: fail_condition (configs/gameplay/tasks_new.xml:1035)
- Цель 1: kot_agro_mono_have: completion_condition (configs/gameplay/tasks_new.xml:1042)
- Цель 2: kot_agro_mono_done: completion_condition; bkot: target_story_id (configs/gameplay/tasks_new.xml:1046)

## Записная книжка — yakut_help
- Источник: configs/gameplay/tasks_new.xml:245.
- Локации: l03_agroprom, zaton.
- Запуск через info: yakut_help_start.
- Цель 0: yakut_help_done: completion_condition (configs/gameplay/tasks_new.xml:247)
- Цель 1: new_dialog.yakut_help_have: completion_condition (configs/gameplay/tasks_new.xml:253)
- Цель 2: yakut_help_done: completion_condition; yakut_agro: target_story_id (configs/gameplay/tasks_new.xml:257)
- Явные предметы: new_book count=default_or_computed (scripts/new_dialog.script:252)

## Захват моста — shadowman_forest
- Источник: configs/gameplay/tasks_new.xml:1181.
- Локации: red_forest.
- Запуск через info: shadowman_forest_start.
- Цель 0: shadowman_forest_done: completion_condition (configs/gameplay/tasks_new.xml:1183)
- Цель 1: shadowman_forest_have: completion_condition (configs/gameplay/tasks_new.xml:1189)
- Цель 2: shadowman_forest_done: completion_condition; shadowman: target_story_id (configs/gameplay/tasks_new.xml:1193)

## Исчезнувший курьер — nebo_kurier
- Источник: configs/gameplay/tasks_new.xml:1124.
- Локации: marsh.
- Запуск через info: nebo_kurier_start.
- Цель 0: nebo_kurier_done: completion_condition (configs/gameplay/tasks_new.xml:1126)
- Цель 1: nebo_kurier_have: completion_condition (configs/gameplay/tasks_new.xml:1132)
- Цель 2: nebo_kurier_done: completion_condition; clear_scy_leader: target_story_id (configs/gameplay/tasks_new.xml:1136)

## Капкан для Зверя — prizrak_zver
- Источник: configs/gameplay/tasks_new.xml:384.
- Локации: generators, l10_radar, marsh.
- Запуск через info: prizrak_zver_start.
- Цель 0: prizrak_zver_done: completion_condition (configs/gameplay/tasks_new.xml:386)
- Цель 1: prizrak_zver_begin: completion_condition; stalker_marsh_sysh: target_story_id (configs/gameplay/tasks_new.xml:391)
- Цель 2: new_dialog.prizrak_zver_have: completion_condition; prizrak_zver_have: gives_on_completion; marsh_kosoi: target_story_id (configs/gameplay/tasks_new.xml:397)
- Цель 3: prizrak_zver_done: completion_condition; new_prizrak: target_story_id (configs/gameplay/tasks_new.xml:404)
- Явные предметы: sniper_flash count=default_or_computed (scripts/new_dialog.script:310)

## Капкан для Зверя, часть 2 — prizrak_finalzver
- Источник: configs/gameplay/tasks_new.xml:412.
- Локации: generators, l10_radar.
- Запуск через info: prizrak_finalzver_start.
- Цель 0: prizrak_finalzver_done: completion_condition (configs/gameplay/tasks_new.xml:414)
- Цель 1: prizrak_finalzver_begin: completion_condition; esc_tirex: target_story_id (configs/gameplay/tasks_new.xml:419)
- Цель 2: new_dialog.prizrak_finalzver_have: completion_condition; prizrak_finalzver_have: gives_on_completion; esc_zver: target_story_id (configs/gameplay/tasks_new.xml:425)
- Цель 3: prizrak_finalzver_done: completion_condition; new_prizrak: target_story_id (configs/gameplay/tasks_new.xml:432)
- Явные предметы: new_document_sniper count=default_or_computed (scripts/new_dialog.script:320)

## Карта монолитовца — kot_need_doc
- Источник: configs/gameplay/tasks_new.xml:835.
- Локации: marsh.
- Запуск через info: kot_need_doc_start.
- Цель 0: kot_need_doc_done: completion_condition (configs/gameplay/tasks_new.xml:837)
- Цель 1: new_dialog.kot_need_doc_have: completion_condition; kot_need_doc_have: gives_on_completion (configs/gameplay/tasks_new.xml:842)
- Цель 2: kot_need_doc_done: completion_condition; kot: target_story_id (configs/gameplay/tasks_new.xml:847)
- Явные предметы: mono_dead_doc count=1 (scripts/new_dialog.script:447)

## Кейс наёмников — freeman_case
- Источник: configs/gameplay/tasks_new.xml:127.
- Локации: l05_bar, l06_rostok.
- Запуск через info: freeman_case_start.
- Цель 0: freeman_case_done: completion_condition (configs/gameplay/tasks_new.xml:129)
- Цель 1: new_dialog.freeman_case_have: completion_condition; freeman_case_have: gives_on_completion; bar_rostok_james: target_story_id (configs/gameplay/tasks_new.xml:134)
- Цель 2: freeman_case_done: completion_condition; rostok_stalker: target_story_id (configs/gameplay/tasks_new.xml:141)
- Явные предметы: case_freeman count=default_or_computed (scripts/new_dialog.script:152)

## Контейнер Калмыка — kalmyak_need
- Источник: configs/gameplay/tasks_new.xml:746.
- Локации: marsh.
- Запуск через info: kalmyak_need_start.
- Цель 0: kalmyak_need_done: completion_condition (configs/gameplay/tasks_new.xml:748)
- Цель 1: new_dialog.kalmyak_need_have: completion_condition; kalmyak_need_have: gives_on_completion (configs/gameplay/tasks_new.xml:754)
- Цель 2: kalmyak_need_done: completion_condition; kalmyak: target_story_id (configs/gameplay/tasks_new.xml:759)
- Явные предметы: box_kalmyak count=1 (scripts/new_dialog.script:398)
- Эффекты callback (не гарантированная награда): gives_item medkit count=2 (scripts/new_dialog.script:394)

## КПК Болта — gavr_pda
- Источник: configs/gameplay/tasks_new.xml:87.
- Локации: не подтверждено.
- Запуск через info: gavr_pda_start.
- Цель 0: gavr_pda_done: completion_condition (configs/gameplay/tasks_new.xml:89)
- Цель 1: new_dialog.gavr_pda_have: completion_condition; gavr_pda_have: gives_on_completion (configs/gameplay/tasks_new.xml:94)
- Цель 2: gavr_pda_done: completion_condition; mil_trader_gavr: target_story_id (configs/gameplay/tasks_new.xml:99)
- Явные предметы: mil_bolt_pda count=default_or_computed (scripts/new_dialog.script:113)

## КПК военного — bandranen_pda
- Источник: configs/gameplay/tasks_new.xml:538.
- Локации: l02_garbage.
- Запуск через info: bandranen_pda_need.
- Цель 0: prapor_apt_done: completion_condition (configs/gameplay/tasks_new.xml:540)
- Цель 1: bandranen_pda_est: completion_condition; gar_wounded: target_story_id (configs/gameplay/tasks_new.xml:545)
- Цель 2: prapor_talk_need: completion_condition (configs/gameplay/tasks_new.xml:551)
- Цель 3: prapor_apt_done: completion_condition (configs/gameplay/tasks_new.xml:555)

## КПК покойного Крысюка — bandit_krisyk_pomer
- Источник: configs/gameplay/tasks_new.xml:1272.
- Локации: l04_darkvalley.
- Запуск через info: bandit_krisyk_pomer_start.
- Цель 0: bandit_krisyk_done: completion_condition (configs/gameplay/tasks_new.xml:1274)
- Цель 1: sak_dialog.have_pda_krysyka: completion_condition; bandit_krisyk_have: gives_on_completion (configs/gameplay/tasks_new.xml:1280)
- Цель 2: bandit_krisyk_done: completion_condition; val_borov: target_story_id (configs/gameplay/tasks_new.xml:1285)
- Явные предметы: pda_krysyka count=1 (scripts/sak_dialog.script:125)

## КПК Тирана — informator_pda
- Источник: configs/gameplay/tasks_new.xml:63.
- Локации: l05_bar.
- Запуск через info: informator_pda_start.
- Цель 0: informator_pda_done: completion_condition (configs/gameplay/tasks_new.xml:65)
- Цель 1: informator_pda_give: completion_condition (configs/gameplay/tasks_new.xml:71)
- Цель 2: informator_pda.informator_pda_have: completion_condition (configs/gameplay/tasks_new.xml:75)
- Цель 3: informator_pda_done: completion_condition; bar_bar_osvedomitel: target_story_id (configs/gameplay/tasks_new.xml:79)
- Явные предметы: bar_tiran_pda count=default_or_computed (scripts/akill/informator_pda.script:34)

## Круговая оборона — atak_larger
- Источник: configs/gameplay/tasks_new.xml:488.
- Локации: l01_escape, l05_bar.
- Запуск через info: atak_larger_start.
- Цель 0: atak_larger_done: completion_condition; neud_kvest: fail_condition (configs/gameplay/tasks_new.xml:490)
- Цель 1: atak_larger_begin: completion_condition; esc_hunter_zaschita_2: target_story_id (configs/gameplay/tasks_new.xml:497)
- Цель 2: braad_test.atak_larger_have: completion_condition; atak_larger_have: gives_on_completion (configs/gameplay/tasks_new.xml:503)
- Цель 3: atak_larger_done: completion_condition; stalker_green_zahar: target_story_id (configs/gameplay/tasks_new.xml:508)

## Курьерская доставка — doc_need
- Источник: configs/gameplay/tasks_new.xml:1144.
- Локации: l08_yantar, l10_radar.
- Запуск через info: nebo_kurier_have.
- Цель 0: nebo_kurier_doc_est: completion_condition (configs/gameplay/tasks_new.xml:1146)
- Цель 1: nebo_kurier_doc_est: completion_condition; yan_general_ecolog: target_story_id (configs/gameplay/tasks_new.xml:1151)
- Эффекты callback (не гарантированная награда): gives_item case_nebo count=default_or_computed (scripts/new_dialog.script:593)

## Лагерь наёмников — zahar_naemnik
- Источник: configs/gameplay/tasks_new.xml:516.
- Локации: l05_bar, l06_rostok.
- Запуск через info: zahar_naemnik_start.
- Цель 0: zahar_naemnik_done: completion_condition (configs/gameplay/tasks_new.xml:518)
- Цель 1: braad_test.zahar_naemnik_have: completion_condition; zahar_naemnik_have: gives_on_completion; naem_zahar1: target_story_id (configs/gameplay/tasks_new.xml:523)
- Цель 2: zahar_naemnik_done: completion_condition; stalker_green_zahar: target_story_id (configs/gameplay/tasks_new.xml:530)

## Лекарство для Кота — kot_kalmyak_lekar
- Источник: configs/gameplay/tasks_new.xml:966.
- Локации: l05_bar, marsh.
- Запуск через info: kot_kalmyak_lekar_start.
- Цель 0: kot_kalmyak_lekar_done: completion_condition (configs/gameplay/tasks_new.xml:968)
- Цель 1: kot_kalmyak_lekar_have: completion_condition; kalmyak: target_story_id (configs/gameplay/tasks_new.xml:973)
- Цель 2: kot_kalmyak_lekar_done: completion_condition; bkot: target_story_id (configs/gameplay/tasks_new.xml:979)

## Лечебная мазь — marsh_remont
- Источник: configs/gameplay/tasks_new.xml:767.
- Локации: marsh.
- Запуск через info: marsh_remont_start.
- Цель 0: marsh_remont_done: completion_condition (configs/gameplay/tasks_new.xml:769)
- Цель 1: new_dialog.marsh_remont_have: completion_condition; marsh_remont_have: gives_on_completion (configs/gameplay/tasks_new.xml:775)
- Цель 2: marsh_remont_done: completion_condition; marsh_remont: target_story_id (configs/gameplay/tasks_new.xml:780)
- Явные предметы: maz count=3 (scripts/new_dialog.script:420)

## Ликвидация снайпера — borman_sniper
- Источник: configs/gameplay/tasks_new.xml:916.
- Локации: limansk.
- Запуск через info: borman_sniper_start.
- Цель 0: borman_sniper_done: completion_condition (configs/gameplay/tasks_new.xml:918)
- Цель 1: borman_sniper_have: completion_condition (configs/gameplay/tasks_new.xml:924)
- Цель 2: borman_sniper_done: completion_condition; borman: target_story_id (configs/gameplay/tasks_new.xml:928)

## Личные блокноты — kot_need_next
- Источник: configs/gameplay/tasks_new.xml:855.
- Локации: marsh.
- Запуск через info: kot_need_next_start.
- Цель 0: kot_need_next_done: completion_condition (configs/gameplay/tasks_new.xml:857)
- Цель 1: new_dialog.kot_need_next_have: completion_condition; kot_need_next_have: gives_on_completion (configs/gameplay/tasks_new.xml:863)
- Цель 2: kot_need_next_done: completion_condition; kot: target_story_id (configs/gameplay/tasks_new.xml:868)
- Явные предметы: mono_note count=1 (scripts/new_dialog.script:455)

## Нападение мутантов — shadowman_zver
- Источник: configs/gameplay/tasks_new.xml:1159.
- Локации: red_forest.
- Запуск через info: shadowman_zver_start.
- Цель 0: shadowman_zver_done: completion_condition; shadowman_zver_fail: fail_condition (configs/gameplay/tasks_new.xml:1161)
- Цель 1: new_dialog.shadowman_zver_have: completion_condition; shadowman_zver_have: gives_on_completion (configs/gameplay/tasks_new.xml:1168)
- Цель 2: shadowman_zver_done: completion_condition; shadowman: target_story_id (configs/gameplay/tasks_new.xml:1173)

## Научные аптечки — prapor_apt
- Источник: configs/gameplay/tasks_new.xml:561.
- Локации: l02_garbage.
- Запуск через info: prapor_apt_start.
- Цель 0: prapor_apt_done: completion_condition (configs/gameplay/tasks_new.xml:563)
- Цель 1: new_dialog.prapor_apt_have: completion_condition; prapor_apt_have: gives_on_completion (configs/gameplay/tasks_new.xml:568)
- Цель 2: prapor_apt_done: completion_condition; gar_spot_dolg_blokpost: target_story_id (configs/gameplay/tasks_new.xml:573)
- Явные предметы: medkit_scientic count=10 (scripts/new_dialog.script:342)

## Необычная посылка — dan_grab
- Источник: configs/gameplay/tasks_new.xml:217.
- Локации: l03_agroprom, marsh.
- Запуск через info: dan_grab_start.
- Цель 0: dan_grab_done: completion_condition (configs/gameplay/tasks_new.xml:219)
- Цель 1: dan_grab_begin: completion_condition; yakut_agro: target_story_id (configs/gameplay/tasks_new.xml:224)
- Цель 2: new_dialog.dan_grab_have: completion_condition; dan_grab_have: gives_on_completion; military_ecolog_agro1: target_story_id (configs/gameplay/tasks_new.xml:230)
- Цель 3: dan_grab_done: completion_condition; marsh_dan: target_story_id (configs/gameplay/tasks_new.xml:237)
- Явные предметы: dan_keis count=default_or_computed (scripts/new_dialog.script:243)

## Необычный контролёр — controller_hutor
- Источник: configs/gameplay/tasks_new.xml:788.
- Локации: marsh.
- Запуск через info: controller_hutor_start.
- Цель 0: controller_hutor_done: completion_condition (configs/gameplay/tasks_new.xml:790)
- Цель 1: new_dialog.controller_hutor_have: completion_condition; controller_hutor_have: gives_on_completion (configs/gameplay/tasks_new.xml:796)
- Цель 2: controller_hutor_done: completion_condition; clear_scy_leader: target_story_id (configs/gameplay/tasks_new.xml:801)
- Явные предметы: red_mozg count=1 (scripts/new_dialog.script:429)

## Неудачная сделка — xalyava_nebo
- Источник: configs/gameplay/tasks_new.xml:1011.
- Локации: marsh.
- Запуск через info: xalyava_nebo_start.
- Цель 0: xalyava_nebo_done: completion_condition; xalyava_dead: fail_condition (configs/gameplay/tasks_new.xml:1013)
- Цель 1: new_dialog.xalyava_nebo_have: completion_condition; xalyava_nebo_have: gives_on_completion (configs/gameplay/tasks_new.xml:1020)
- Цель 2: xalyava_nebo_done: completion_condition; clear_scy_leader: target_story_id (configs/gameplay/tasks_new.xml:1025)

## Ноутбук Архары — yakut_treasure
- Источник: configs/gameplay/tasks_new.xml:265.
- Локации: l07_military, marsh.
- Запуск через info: dan_flash_done.
- Цель 0: yakut_treasure_done: completion_condition (configs/gameplay/tasks_new.xml:267)
- Цель 1: yakut_treasure.yakut_treasure_have: completion_condition (configs/gameplay/tasks_new.xml:272)
- Цель 2: yakut_treasure_done: completion_condition; yakut_agro2: target_story_id (configs/gameplay/tasks_new.xml:276)
- Явные предметы: nauch_flash count=default_or_computed (scripts/akill/dan_flash.script:17); notebook_new count=default_or_computed (scripts/akill/yakut_treasure.script:22)
- Эффекты callback (не гарантированная награда): gives_item ammo_12x70_buck count=2 (scripts/akill/dan_flash.script:21); gives_item ammo_12x70_kart count=2 (scripts/akill/dan_flash.script:22); removes_item nauch_flash count=default_or_computed (scripts/akill/dan_flash.script:20)

## Ограбление — yakut_ograblen
- Источник: configs/gameplay/tasks_new.xml:440.
- Локации: l07_military.
- Запуск через info: yakut_ograblen_before.
- Цель 0: yakut_ograblen_done: completion_condition (configs/gameplay/tasks_new.xml:442)
- Цель 1: yakut_ograblen_start: completion_condition; yakut_agro2: target_story_id (configs/gameplay/tasks_new.xml:447)
- Цель 2: yakut_ograblen_have: completion_condition; mil_naemnik_zondr: target_story_id (configs/gameplay/tasks_new.xml:453)
- Цель 3: yakut_ograblen_done: completion_condition; yakut_agro2: target_story_id (configs/gameplay/tasks_new.xml:459)

## Особенное пиво — yurik_pomer_pivo
- Источник: configs/gameplay/tasks_new.xml:1293.
- Локации: marsh.
- Запуск через info: yurik_pomer_pivo_start.
- Цель 0: yurik_pomer_pivo_done: completion_condition (configs/gameplay/tasks_new.xml:1295)
- Цель 1: wawka_dialog.have_pivo10: completion_condition; yurik_pomer_pivo_have: gives_on_completion (configs/gameplay/tasks_new.xml:1301)
- Цель 2: yurik_pomer_pivo_done: completion_condition; marsh_dan: target_story_id (configs/gameplay/tasks_new.xml:1306)
- Явные предметы: oceanic815 count=20 (scripts/wawka_dialog.script:481)

## Особый рецепт — kalmyak_lekar
- Источник: configs/gameplay/tasks_new.xml:987.
- Локации: marsh.
- Запуск через info: kot_kalmyak_lekar_begin.
- Цель 0: kot_kalmyak_lekar_est: completion_condition (configs/gameplay/tasks_new.xml:989)
- Цель 1: kalmyk_lekar.hand_shovel_have: completion_condition (configs/gameplay/tasks_new.xml:995)
- Цель 2: kalmyk_lekar.kalmyk_lekar_have: completion_condition (configs/gameplay/tasks_new.xml:999)
- Цель 3: kot_kalmyak_lekar_est: completion_condition; kalmyak: target_story_id (configs/gameplay/tasks_new.xml:1003)
- Явные предметы: wpn_hand_shovel count=1 (scripts/akill/kalmyk_lekar.script:13)

## План Выжигателя — prizrak_tainiy
- Источник: configs/gameplay/tasks_new.xml:648.
- Локации: generators, l05_bar, l10_radar.
- Запуск через info: prizrak_tainiy_start.
- Цель 0: prizrak_tainiy_done: completion_condition (configs/gameplay/tasks_new.xml:650)
- Цель 1: prizrak_tainiy_begin: completion_condition; rostok_stalker: target_story_id (configs/gameplay/tasks_new.xml:655)
- Цель 2: new_dialog.prizrak_tainiy_have: completion_condition; prizrak_tainiy_have: gives_on_completion; tamaz_garbage: target_story_id (configs/gameplay/tasks_new.xml:661)
- Цель 3: prizrak_tainiy_done: completion_condition; rostok_stalker: target_story_id (configs/gameplay/tasks_new.xml:668)
- Явные предметы: plan_document count=1 (scripts/new_dialog.script:356)

## Пленный лазутчик — dyak_help
- Источник: configs/gameplay/tasks_new.xml:723.
- Локации: marsh.
- Запуск через info: dyak_help_start.
- Цель 0: dyak_help_done: completion_condition; esc_saha_dead: fail_condition (configs/gameplay/tasks_new.xml:725)
- Цель 1: dyak_help_have: completion_condition; esc_saha: target_story_id (configs/gameplay/tasks_new.xml:732)
- Цель 2: dyak_help_done: completion_condition; dyak: target_story_id (configs/gameplay/tasks_new.xml:738)
- Эффекты callback (не гарантированная награда): gives_item ammo_5.45x39_ap count=3 (scripts/new_dialog.script:381); gives_item medkit count=2 (scripts/new_dialog.script:380)

## Поиск Француза — francuz_start
- Источник: configs/gameplay/tasks_new.xml:1068.
- Локации: l05_bar, marsh.
- Запуск через info: francuz_start.
- Цель 0: francuz_done: completion_condition (configs/gameplay/tasks_new.xml:1070)
- Цель 1: new_dialog.francuz_have: completion_condition; francuz_have: gives_on_completion (configs/gameplay/tasks_new.xml:1076)
- Цель 2: francuz_done: completion_condition; stalker_green_zahar: target_story_id (configs/gameplay/tasks_new.xml:1081)
- Явные предметы: pda_francuz count=1 (scripts/new_dialog.script:579)

## Призрачная надежда — yakut_true
- Источник: configs/gameplay/tasks_new.xml:369.
- Локации: l07_military, l10_radar.
- Запуск через info: yakut_true_start.
- Цель 0: yakut_true_done: completion_condition (configs/gameplay/tasks_new.xml:371)
- Цель 1: yakut_true_done: completion_condition; new_prizrak: target_story_id (configs/gameplay/tasks_new.xml:376)

## Пропавшая экспедиция — ara_flash
- Источник: configs/gameplay/tasks_new.xml:612.
- Локации: l05_bar, l08_yantar.
- Запуск через info: ara_pda_need.
- Цель 0: sah_talk_est: completion_condition (configs/gameplay/tasks_new.xml:614)
- Цель 1: ara_pda_done: completion_condition (configs/gameplay/tasks_new.xml:619)
- Цель 2: sah_talk_need: completion_condition (configs/gameplay/tasks_new.xml:623)
- Цель 3: sah_talk_est: completion_condition; yan_general_ecolog: target_story_id (configs/gameplay/tasks_new.xml:627)
- Явные предметы: shotgun_choke count=3 (scripts/akill/shotgun_choke.script:29)
- Эффекты callback (не гарантированная награда): gives_item wpn_usp_9 count=default_or_computed (scripts/akill/shotgun_choke.script:33); removes_item shotgun_choke count=5 (scripts/akill/shotgun_choke.script:32)

## Пропавшая экспедиция — ucen_talk
- Источник: configs/gameplay/tasks_new.xml:635.
- Локации: l08_yantar.
- Запуск через info: ucen_talk_need.
- Цель 0: ucen_talk_est: completion_condition (configs/gameplay/tasks_new.xml:637)
- Цель 1: ucen_talk_est: completion_condition (configs/gameplay/tasks_new.xml:642)

## Прощальная записка — treasure_sysh
- Источник: configs/gameplay/tasks_new.xml:467.
- Локации: l10_radar.
- Запуск через info: treasure_sysh_start.
- Цель 0: treasure_sysh_done: completion_condition (configs/gameplay/tasks_new.xml:469)
- Цель 1: akill.treasure_sysh_have: completion_condition; treasure_sysh_have: gives_on_completion (configs/gameplay/tasks_new.xml:475)
- Цель 2: treasure_sysh_done: completion_condition; new_prizrak: target_story_id (configs/gameplay/tasks_new.xml:480)
- Явные предметы: sysh_document count=default_or_computed (scripts/akill.script:179)

## Псевдоохота — gigant_red
- Источник: configs/gameplay/tasks_new.xml:895.
- Локации: marsh.
- Запуск через info: gigant_red_start.
- Цель 0: gigant_red_done: completion_condition; gigant_red_strong1_dead: fail_condition (configs/gameplay/tasks_new.xml:897)
- Цель 1: gigant_red_strong1_hit: completion_condition (configs/gameplay/tasks_new.xml:904)
- Цель 2: gigant_red_done: completion_condition; marsh_barman: target_story_id (configs/gameplay/tasks_new.xml:908)
- Эффекты callback (не гарантированная награда): gives_item ammo_igl_new count=default_or_computed (scripts/new_dialog.script:472); gives_item wpn_awm_new count=default_or_computed (scripts/new_dialog.script:471)

## Пулемёт для Свиблова — sveeblov_ferma
- Источник: configs/gameplay/tasks_new.xml:809.
- Локации: marsh.
- Запуск через info: sveeblov_ferma_start.
- Цель 0: sveeblov_ferma_done: completion_condition; sveeblov_ferma_fail: fail_condition (configs/gameplay/tasks_new.xml:811)
- Цель 1: sveeblov_ferma_begin: completion_condition (configs/gameplay/tasks_new.xml:818)
- Цель 2: new_dialog.sveeblov_ferma_have: completion_condition; sveeblov_ferma_have: gives_on_completion (configs/gameplay/tasks_new.xml:822)
- Цель 3: sveeblov_ferma_done: completion_condition; clear_scy_leader: target_story_id (configs/gameplay/tasks_new.xml:827)
- Явные предметы: wpn_pkm_kashei count=1 (scripts/new_dialog.script:439)

## Пушка Лиса — fox_kriss
- Источник: configs/gameplay/tasks_new.xml:21.
- Локации: l01_escape.
- Запуск через info: fox_kriss_start.
- Цель 0: fox_kriss_done: completion_condition (configs/gameplay/tasks_new.xml:23)
- Цель 1: arhara_dialog.fox_kriss_have: completion_condition; fox_kriss_have: gives_on_completion (configs/gameplay/tasks_new.xml:29)
- Цель 2: fox_kriss_done: completion_condition; Escape_stalker_from_raid: target_story_id (configs/gameplay/tasks_new.xml:34)
- Явные предметы: wpn_spas12 count=1 (scripts/arhara_dialog.script:8)

## Разговор с Сидоровичем — dead_sms_sidor
- Источник: configs/gameplay/tasks_new.xml:1220.
- Локации: l01_escape.
- Запуск через info: mitya_dead_sms_sidor.
- Цель 0: mitya_dead_sms_sidor_est: completion_condition (configs/gameplay/tasks_new.xml:1222)
- Цель 1: mitya_dead_sms_sidor_est: completion_condition; Escape_Trader: target_story_id (configs/gameplay/tasks_new.xml:1227)

## Розыск Рабиновича — kot_find_rabi
- Источник: configs/gameplay/tasks_new.xml:1089.
- Локации: l05_bar.
- Запуск через info: kot_find_rabi_start.
- Цель 0: kot_find_rabi_done: completion_condition (configs/gameplay/tasks_new.xml:1091)
- Цель 1: kot_find_rabi_have: completion_condition (configs/gameplay/tasks_new.xml:1097)
- Цель 2: kot_find_rabi_done: completion_condition; bkot: target_story_id (configs/gameplay/tasks_new.xml:1101)

## Секреты учёных — dan_flash
- Источник: configs/gameplay/tasks_new.xml:284.
- Локации: marsh.
- Запуск через info: dan_flash_start.
- Цель 0: dan_flash_done: completion_condition (configs/gameplay/tasks_new.xml:286)
- Цель 1: dan_flash.dan_flash_have: completion_condition (configs/gameplay/tasks_new.xml:292)
- Цель 2: dan_flash_done: completion_condition; marsh_dan: target_story_id (configs/gameplay/tasks_new.xml:296)
- Явные предметы: nauch_flash count=default_or_computed (scripts/akill/dan_flash.script:17)

## Серьёзный разговор — kurier_first
- Источник: configs/gameplay/tasks_new.xml:1109.
- Локации: marsh.
- Запуск через info: nebo_kurier_first.
- Цель 0: nebo_kurier_start: completion_condition (configs/gameplay/tasks_new.xml:1111)
- Цель 1: nebo_kurier_start: completion_condition; clear_scy_leader: target_story_id (configs/gameplay/tasks_new.xml:1116)

## Системный блок — system_ecolog
- Источник: configs/gameplay/tasks_new.xml:345.
- Локации: l08_yantar.
- Запуск через info: system_ecolog_start.
- Цель 0: system_ecolog_done: completion_condition (configs/gameplay/tasks_new.xml:347)
- Цель 1: system_ecolog_arhara: completion_condition (configs/gameplay/tasks_new.xml:352)
- Цель 2: new_dialog.system_ecolog_have: completion_condition; system_ecolog_have: gives_on_completion (configs/gameplay/tasks_new.xml:356)
- Цель 3: system_ecolog_done: completion_condition; yan_ecolog_help: target_story_id (configs/gameplay/tasks_new.xml:361)
- Явные предметы: computer_new count=default_or_computed (scripts/new_dialog.script:301)

## Сияние — dan_pda
- Источник: configs/gameplay/tasks_new.xml:193.
- Локации: marsh.
- Запуск через info: dan_pda_need.
- Цель 0: dan_pda_sdal: completion_condition (configs/gameplay/tasks_new.xml:195)
- Цель 1: dan_shine.dan_fosfor_have: completion_condition (configs/gameplay/tasks_new.xml:201)
- Цель 2: dan_shine.dan_shine_have: completion_condition (configs/gameplay/tasks_new.xml:205)
- Цель 3: dan_pda_sdal: completion_condition; marsh_dan: target_story_id (configs/gameplay/tasks_new.xml:209)
- Явные предметы: fosfor_light count=1 (scripts/akill/dan_shine.script:3)

## Скверное происшествие — barrem_talk
- Источник: configs/gameplay/tasks_new.xml:581.
- Локации: l05_bar.
- Запуск через info: barrem_talk_need.
- Цель 0: barrem_talk_est: completion_condition (configs/gameplay/tasks_new.xml:583)
- Цель 1: barrem_kicenko_talk: completion_condition; bar_zastava_commander: target_story_id (configs/gameplay/tasks_new.xml:589)
- Цель 2: shotgun_choke.shotgun_choke_have: completion_condition; barrem_talk_have: gives_on_completion (configs/gameplay/tasks_new.xml:595)
- Цель 3: barrem_psyonik_dead: completion_condition (configs/gameplay/tasks_new.xml:600)
- Цель 4: barrem_talk_est: completion_condition; bar_Barman: target_story_id (configs/gameplay/tasks_new.xml:604)
- Явные предметы: shotgun_choke count=3 (scripts/akill/shotgun_choke.script:29)
- Эффекты callback (не гарантированная награда): removes_item voen_pda count=default_or_computed (scripts/new_dialog.script:352)

## Спасение Дениса — denis_wound
- Источник: configs/gameplay/tasks_new.xml:1235.
- Локации: не подтверждено.
- Запуск через info: denis_wound_start.
- Цель 0: denis_wound_done: completion_condition; forest_wound_dead: fail_condition (configs/gameplay/tasks_new.xml:1237)
- Цель 1: denis_wound_have: completion_condition (configs/gameplay/tasks_new.xml:1244)
- Цель 2: denis_wound_next: completion_condition (configs/gameplay/tasks_new.xml:1248)
- Цель 3: denis_wound_done: completion_condition (configs/gameplay/tasks_new.xml:1252)

## Старинный обрез — yurik_pomer_plan
- Источник: configs/gameplay/tasks_new.xml:1314.
- Локации: marsh.
- Запуск через info: yurik_pomer_plan_start.
- Цель 0: yurik_pomer_plan_done: completion_condition (configs/gameplay/tasks_new.xml:1316)
- Цель 1: wawka_dialog.have_wpn_bm16: completion_condition; yurik_pomer_plan_end: gives_on_completion (configs/gameplay/tasks_new.xml:1322)
- Цель 2: yurik_pomer_plan_done: completion_condition; marsh_dan: target_story_id (configs/gameplay/tasks_new.xml:1327)
- Явные предметы: wpn_winch1887 count=1 (scripts/wawka_dialog.script:487)
- Эффекты callback (не гарантированная награда): gives_item travka count=default_or_computed (scripts/wawka_dialog.script:558)

## Тайник опытного сталкера — bitvakl
- Источник: configs/gameplay/tasks_new.xml:1258.
- Локации: red_forest.
- Запуск через info: bitvakl_start.
- Цель 0: bitvakl_done: completion_condition (configs/gameplay/tasks_new.xml:1260)
- Цель 1: bitvakl_done: completion_condition (configs/gameplay/tasks_new.xml:1266)

## Телевизор — need_televizor
- Источник: configs/gameplay/tasks_new.xml:876.
- Локации: не подтверждено.
- Запуск через info: need_televizor_start.
- Цель 0: need_televizor_done: completion_condition (configs/gameplay/tasks_new.xml:878)
- Цель 1: new_dialog.need_televizor_have: completion_condition; need_televizor_have: gives_on_completion (configs/gameplay/tasks_new.xml:884)
- Цель 2: need_televizor_done: completion_condition (configs/gameplay/tasks_new.xml:889)
- Явные предметы: televizor count=1 (scripts/new_dialog.script:463)

## Флешка Бленда — bland_flash
- Источник: configs/gameplay/tasks_new.xml:171.
- Локации: l04_darkvalley, l05_bar.
- Запуск через info: bland_flash_start.
- Цель 0: bland_flash_done: completion_condition (configs/gameplay/tasks_new.xml:173)
- Цель 1: new_dialog.bland_flash_have: completion_condition; bland_flash_have: gives_on_completion; dark_bland: target_story_id (configs/gameplay/tasks_new.xml:178)
- Цель 2: bland_flash_done: completion_condition; rostok_stalker: target_story_id (configs/gameplay/tasks_new.xml:185)
- Явные предметы: bland_flash count=default_or_computed (scripts/new_dialog.script:205)

## Флешка сумасшедшего сталкера — voronin_flesh
- Источник: configs/gameplay/tasks_new.xml:1.
- Локации: l05_bar.
- Запуск через info: voronin_flesh_start.
- Цель 0: voronin_flesh_done: completion_condition (configs/gameplay/tasks_new.xml:3)
- Цель 1: new_dialog.voronin_flesh_have: completion_condition; voronin_flesh_have: gives_on_completion (configs/gameplay/tasks_new.xml:8)
- Цель 2: voronin_flesh_done: completion_condition; bar_dolg_general_voronin: target_story_id (configs/gameplay/tasks_new.xml:13)
- Явные предметы: crazy_flash count=default_or_computed (scripts/new_dialog.script:95)

## Ценитель музыки — barmen_simbion
- Источник: configs/gameplay/tasks_new.xml:324.
- Локации: l05_bar.
- Запуск через info: barmen_simbion_start.
- Цель 0: barmen_simbion_done: completion_condition (configs/gameplay/tasks_new.xml:326)
- Цель 1: new_dialog.barmen_simbion_have: completion_condition; barmen_simbion_have: gives_on_completion (configs/gameplay/tasks_new.xml:332)
- Цель 2: barmen_simbion_done: completion_condition; bar_Barman: target_story_id (configs/gameplay/tasks_new.xml:337)
- Явные предметы: plastinka count=4 (scripts/new_dialog.script:285)

## Штык-нож — prapor_jaw
- Источник: configs/gameplay/tasks_new.xml:42.
- Локации: l02_garbage.
- Запуск через info: prapor_jaw_start.
- Цель 0: prapor_jaw_done: completion_condition (configs/gameplay/tasks_new.xml:44)
- Цель 1: new_dialog.prapor_jaw_have: completion_condition; prapor_jaw_have: gives_on_completion (configs/gameplay/tasks_new.xml:50)
- Цель 2: prapor_jaw_done: completion_condition; gar_spot_dolg_blokpost: target_story_id (configs/gameplay/tasks_new.xml:55)
- Явные предметы: wpn_addon_shtyk_nozh_knife count=default_or_computed (scripts/new_dialog.script:104)

