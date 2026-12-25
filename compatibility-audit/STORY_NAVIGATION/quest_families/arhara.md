# Ветка tasks_arhara

Файл активной регистрации. Принадлежность ветке не означает обязательность, порядок или достижимость. Для каждого задания — исходный ID, info-start, objective и явные item/callback effects.

## "Долг" Сидоровича — esc_razvod
- Источник: configs/gameplay/tasks_arhara.xml:1296.
- Локации: l01_escape.
- Запуск через info: escape_razvod_sey.
- Цель 0: escape_razvod_sey_done: completion_condition; kidala_trup: fail_condition (configs/gameplay/tasks_arhara.xml:1298)
- Цель 1: escape_razvod_sey_done: completion_condition; esc_kidalo: target_story_id (configs/gameplay/tasks_arhara.xml:1305)

## "От каждой твари по части" — doc_tvar
- Источник: configs/gameplay/tasks_arhara.xml:2251.
- Локации: l01_escape.
- Запуск через info: started_doc_tvar.
- Цель 0: doc_tvar_done: completion_condition (configs/gameplay/tasks_arhara.xml:2253)
- Цель 1: akim_parts.have_doc_tvar: completion_condition (configs/gameplay/tasks_arhara.xml:2259)
- Цель 2: doc_tvar_done: completion_condition; esc_akim: target_story_id (configs/gameplay/tasks_arhara.xml:2263)

## "Скальп контролёра" — pda_sh_strelok
- Источник: configs/gameplay/tasks_arhara.xml:339.
- Локации: peshera.
- Запуск через info: pda_shaxt_strelok_naity_start.
- Цель 0: pda_shaxt_strelok_naity_done: completion_condition (configs/gameplay/tasks_arhara.xml:341)
- Цель 1: arhara_dialog.pda_shaxt_strelok_naity_have: completion_condition (configs/gameplay/tasks_arhara.xml:347)
- Цель 2: pda_shaxt_strelok_naity_done: completion_condition; peshera_shaxter: target_story_id (configs/gameplay/tasks_arhara.xml:351)
- Явные предметы: af_armor_4 count=1 (scripts/arhara_dialog.script:419)

## Аккумуляторы — jora_accumul_seif
- Источник: configs/gameplay/tasks_arhara.xml:815.
- Локации: aver.
- Запуск через info: jora_accumul_start.
- Цель 0: jora_accumul_done: completion_condition (configs/gameplay/tasks_arhara.xml:817)
- Цель 1: arhara_dialog.jora_accumul_have: completion_condition; jora_accumul_have: gives_on_completion (configs/gameplay/tasks_arhara.xml:823)
- Цель 2: jora_accumul_done: completion_condition; gora_anomalia: target_story_id (configs/gameplay/tasks_arhara.xml:828)
- Явные предметы: acumm count=2 (scripts/arhara_dialog.script:1454)

## Артефакты для Креста — qeast_q_1
- Источник: configs/gameplay/tasks_arhara.xml:2271.
- Локации: puzir.
- Запуск через info: p_started_q.
- Цель 0: otdan_q: completion_condition (configs/gameplay/tasks_arhara.xml:2273)
- Цель 1: arhara_dialog.have_art1: completion_condition (configs/gameplay/tasks_arhara.xml:2279)
- Цель 2: otdan_q: completion_condition; puzir_crest: target_story_id (configs/gameplay/tasks_arhara.xml:2283)
- Явные предметы: af_cristall_flower count=5 (scripts/arhara_dialog.script:642); af_fireball count=5 (scripts/arhara_dialog.script:642); af_medusa count=5 (scripts/arhara_dialog.script:642)

## Арты для Клёнова — klenov_vse
- Источник: configs/gameplay/tasks_arhara.xml:1274.
- Локации: warlab.
- Запуск через info: klenov_vse_ok_start.
- Цель 0: klenov_vse_ok_done: completion_condition (configs/gameplay/tasks_arhara.xml:1276)
- Цель 1: arhara_dialog.klenov_vse_ok_have: completion_condition; klenov_vse_ok_have: gives_on_completion (configs/gameplay/tasks_arhara.xml:1282)
- Цель 2: klenov_vse_ok_done: completion_condition; warlab_stalker_oso: target_story_id (configs/gameplay/tasks_arhara.xml:1287)
- Явные предметы: af_buliz count=10 (scripts/arhara_dialog.script:2291); af_part_monolit count=1 (scripts/arhara_dialog.script:2291)

## Арты Клёнова — kl_na_walk
- Источник: configs/gameplay/tasks_arhara.xml:1629.
- Локации: warlab.
- Запуск через info: kluk_na_walk.
- Цель 0: polt_art_done: completion_condition (configs/gameplay/tasks_arhara.xml:1631)
- Цель 1: polt_art_done: completion_condition; warlab_stalker_oso: target_story_id (configs/gameplay/tasks_arhara.xml:1637)

## Бортовой самописец — voronin_samopisez
- Источник: configs/gameplay/tasks_arhara.xml:1667.
- Локации: l05_bar.
- Запуск через info: voronin_samopisez_start.
- Цель 0: voronin_samopisez_done: completion_condition (configs/gameplay/tasks_arhara.xml:1669)
- Цель 1: arhara_dialog.voronin_samopisez_have: completion_condition; voronin_samopisez_have: gives_on_completion (configs/gameplay/tasks_arhara.xml:1675)
- Цель 2: voronin_samopisez_done: completion_condition; bar_dolg_general_voronin: target_story_id (configs/gameplay/tasks_arhara.xml:1680)
- Явные предметы: samopisez count=1 (scripts/arhara_dialog.script:4499)

## Брат за брата — kolmogor_say
- Источник: configs/gameplay/tasks_arhara.xml:1332.
- Локации: lost_village.
- Запуск через info: kolmogor_say_start.
- Цель 0: kolmogor_say_done: completion_condition (configs/gameplay/tasks_arhara.xml:1334)
- Цель 1: kolmogor_say_done: completion_condition; kolmogor: target_story_id (configs/gameplay/tasks_arhara.xml:1340)

## В осаде — kalinin_btr
- Источник: configs/gameplay/tasks_arhara.xml:603.
- Локации: atp_for_test22.
- Запуск через info: kalinin_btr_vzyt_start.
- Цель 0: kalinin_btr_vzyt_done: completion_condition (configs/gameplay/tasks_arhara.xml:605)
- Цель 1: arhara_dialog.kalinin_btr_vzyt_have: completion_condition (configs/gameplay/tasks_arhara.xml:611)
- Цель 2: kalinin_btr_vzyt_done: completion_condition; atp_kalinin: target_story_id (configs/gameplay/tasks_arhara.xml:615)
- Явные предметы: ammo_og-7b count=6 (scripts/arhara_dialog.script:913); wpn_rpg7 count=1 (scripts/arhara_dialog.script:913)

## Вести от гонца — gonets_atp
- Источник: configs/gameplay/tasks_arhara.xml:581.
- Локации: atp_for_test22.
- Запуск через info: gonets_spasti_start.
- Цель 0: gonets_spasti_done: completion_condition (configs/gameplay/tasks_arhara.xml:583)
- Цель 1: arhara_dialog.gonets_spasti_have: completion_condition; gonets_spasti_have: gives_on_completion (configs/gameplay/tasks_arhara.xml:589)
- Цель 2: gonets_spasti_done: completion_condition; atp_kalinin: target_story_id (configs/gameplay/tasks_arhara.xml:594)
- Явные предметы: gonets_flash count=1 (scripts/arhara_dialog.script:843)

## Воздушная тревога — zemlyk_zadanie1
- Источник: configs/gameplay/tasks_arhara.xml:1470.
- Локации: generators.
- Запуск через info: zemlyk_zadanie1_start.
- Цель 0: frits_prohodi: completion_condition; vert_zadanie_proval_actor: fail_condition (configs/gameplay/tasks_arhara.xml:1472)
- Цель 1: zemlyk_zadanie1_have: completion_condition (configs/gameplay/tasks_arhara.xml:1479)
- Цель 2: frits_prohodi: completion_condition; zemlyk: target_story_id (configs/gameplay/tasks_arhara.xml:1483)

## Вороньи яйца — vorona_povar
- Источник: configs/gameplay/tasks_arhara.xml:199.
- Локации: l07_military.
- Запуск через info: arhara_omlet_start.
- Цель 0: arhara_omlet_done: completion_condition (configs/gameplay/tasks_arhara.xml:201)
- Цель 1: arhara_dialog.arhara_omlet_have: completion_condition (configs/gameplay/tasks_arhara.xml:207)
- Цель 2: arhara_omlet_done: completion_condition; mil_Svoboda_cook: target_story_id (configs/gameplay/tasks_arhara.xml:211)
- Явные предметы: vorona_egg count=10 (scripts/arhara_dialog.script:238)

## Вредная привычка — garik_vop
- Источник: configs/gameplay/tasks_arhara.xml:423.
- Локации: l05_bar.
- Запуск через info: garik_vopros_start.
- Цель 0: garik_vopros_done: completion_condition (configs/gameplay/tasks_arhara.xml:425)
- Цель 1: arhara_dialog.garik_vopros_have: completion_condition (configs/gameplay/tasks_arhara.xml:431)
- Цель 2: garik_vopros_done: completion_condition; bar_bar_guard: target_story_id (configs/gameplay/tasks_arhara.xml:435)
- Явные предметы: sigaret count=10 (scripts/arhara_dialog.script:472)

## Встреча с Молнией — podval_sarkofag
- Источник: configs/gameplay/tasks_arhara.xml:1756.
- Локации: не подтверждено.
- Запуск через info: podval_sarkofag_nayti.
- Цель 0: podval_sarkofag_done: completion_condition (configs/gameplay/tasks_arhara.xml:1758)
- Цель 1: podval_sarkofag_done: completion_condition (configs/gameplay/tasks_arhara.xml:1764)

## Детали для перфузора — akkum_and_mikposx
- Источник: configs/gameplay/tasks_arhara.xml:950.
- Локации: aver.
- Запуск через info: akkum_and_mikposx_nayti_start.
- Цель 0: akkum_and_mikposx_nayti_done: completion_condition (configs/gameplay/tasks_arhara.xml:952)
- Цель 1: arhara_dialog.akkum_and_mikposx_nayti_have: completion_condition; akkum_and_mikposx_nayti_have: gives_on_completion (configs/gameplay/tasks_arhara.xml:958)
- Цель 2: akkum_and_mikposx_nayti_done: completion_condition; land_medik: target_story_id (configs/gameplay/tasks_arhara.xml:963)
- Явные предметы: ekza_akkumul count=2 (scripts/arhara_dialog.script:1648); elek_plata count=2 (scripts/arhara_dialog.script:1648); kolba_pustay count=3 (scripts/arhara_dialog.script:1637)
- Эффекты callback (не гарантированная награда): removes_item kluk_karta count=1 (scripts/arhara_dialog.script:1642); removes_item kolba_pustay count=3 (scripts/arhara_dialog.script:1643)

## Джойстик Андерсена — ander_joystik
- Источник: configs/gameplay/tasks_arhara.xml:1545.
- Локации: generators.
- Запуск через info: ander_joystik_say_start.
- Цель 0: ander_joystik_say_done: completion_condition (configs/gameplay/tasks_arhara.xml:1547)
- Цель 1: arhara_dialog.ander_joystik_say_have: completion_condition; ander_joystik_say_have: gives_on_completion (configs/gameplay/tasks_arhara.xml:1553)
- Цель 2: ander_joystik_say_done: completion_condition; andersen: target_story_id (configs/gameplay/tasks_arhara.xml:1558)
- Явные предметы: pult_anders count=1 (scripts/arhara_dialog.script:4351)

## Диск для Адреналина — adrenalin_disk
- Источник: configs/gameplay/tasks_arhara.xml:136.
- Локации: l03_agroprom.
- Запуск через info: arh_disk_start.
- Цель 0: arh_disk_done: completion_condition (configs/gameplay/tasks_arhara.xml:138)
- Цель 1: arhara_dialog.arh_disk_have: completion_condition (configs/gameplay/tasks_arhara.xml:144)
- Цель 2: arh_disk_done: completion_condition; agro_adrenalin: target_story_id (configs/gameplay/tasks_arhara.xml:148)
- Явные предметы: disk_adren count=1 (scripts/arhara_dialog.script:111)

## Диск для Пантеры — pant_zadan
- Источник: configs/gameplay/tasks_arhara.xml:1161.
- Локации: warlab.
- Запуск через info: pantera_zadanie2_start.
- Цель 0: pantera_zadanie2_done: completion_condition; zadanie2_proval: fail_condition (configs/gameplay/tasks_arhara.xml:1163)
- Цель 1: arhara_dialog.pantera_zadanie2_have: completion_condition; zadanie2_proval: fail_condition; pantera_zadanie2_have: gives_on_completion (configs/gameplay/tasks_arhara.xml:1170)
- Цель 2: pantera_zadanie2_done: completion_condition; zadanie2_proval: fail_condition; pantera: target_story_id (configs/gameplay/tasks_arhara.xml:1176)
- Явные предметы: disk_pantera count=1 (scripts/arhara_dialog.script:2033)

## Запуск генератора — vkluchit_generator
- Источник: configs/gameplay/tasks_arhara.xml:1689.
- Локации: не подтверждено.
- Запуск через info: vkluchit_generator_start.
- Цель 0: vkluchit_generator_done: completion_condition (configs/gameplay/tasks_arhara.xml:1691)
- Цель 1: vkluchit_generator_done: completion_condition (configs/gameplay/tasks_arhara.xml:1697)

## Засада — mesto_v_bunkere
- Источник: configs/gameplay/tasks_arhara.xml:1824.
- Локации: не подтверждено.
- Запуск через info: mesto_v_bunkere_start.
- Цель 0: mesto_v_bunkere_done: completion_condition; mesto_v_bunkere_proval: fail_condition (configs/gameplay/tasks_arhara.xml:1826)
- Цель 1: mesto_v_bunkere_done: completion_condition (configs/gameplay/tasks_arhara.xml:1833)

## Зачистка — boloto_provod
- Источник: configs/gameplay/tasks_arhara.xml:1447.
- Локации: marsh.
- Запуск через info: boloto_provod_vstrecha_start.
- Цель 0: boloto_provod_vstrecha_done: completion_condition; boloto_zadan_proval: fail_condition (configs/gameplay/tasks_arhara.xml:1449)
- Цель 1: arhara_dialog.boloto_provod_vstrecha_have: completion_condition; boloto_provod_vstrecha_have: gives_on_completion (configs/gameplay/tasks_arhara.xml:1456)
- Цель 2: boloto_provod_vstrecha_done: completion_condition; boloto_provodnik: target_story_id (configs/gameplay/tasks_arhara.xml:1461)

## Защита деревни — derevny_zashita
- Источник: configs/gameplay/tasks_arhara.xml:1404.
- Локации: lost_village.
- Запуск через info: derevny_zashita_start.
- Цель 0: derevny_zashita_done: completion_condition (configs/gameplay/tasks_arhara.xml:1406)
- Цель 1: derevny_zashita_have: completion_condition (configs/gameplay/tasks_arhara.xml:1412)
- Цель 2: derevny_zashita_done: completion_condition; kolmogor: target_story_id (configs/gameplay/tasks_arhara.xml:1416)

## Звуковой сигнал — baty_zadan
- Источник: configs/gameplay/tasks_arhara.xml:24.
- Локации: l08_yantar.
- Запуск через info: baty_zadanie_start.
- Цель 0: baty_zadanie_done: completion_condition; minigan_proval: fail_condition (configs/gameplay/tasks_arhara.xml:26)
- Цель 1: arhara_dialog.baty_zadanie_have: completion_condition; baty_zadanie_have: gives_on_completion (configs/gameplay/tasks_arhara.xml:33)
- Цель 2: baty_zadanie_done: completion_condition; yan_general_ecolog: target_story_id (configs/gameplay/tasks_arhara.xml:38)
- Явные предметы: detektor_baty count=1 (scripts/arhara_dialog.script:5456); video_kasseta count=1 (scripts/arhara_dialog.script:5455)

## Кладоискатель — lysyi_klad
- Источник: configs/gameplay/tasks_arhara.xml:318.
- Локации: l05_bar.
- Запуск через info: lysyi_klad_nayti_start.
- Цель 0: lysyi_klad_nayti_done: completion_condition (configs/gameplay/tasks_arhara.xml:320)
- Цель 1: arhara_dialog.lysyi_klad_nayti_have: completion_condition (configs/gameplay/tasks_arhara.xml:326)
- Цель 2: lysyi_klad_nayti_done: completion_condition; bar_bar_lisiy: target_story_id (configs/gameplay/tasks_arhara.xml:330)
- Явные предметы: money1 count=3 (scripts/arhara_dialog.script:346); money2 count=3 (scripts/arhara_dialog.script:347); money3 count=3 (scripts/arhara_dialog.script:348); money4 count=3 (scripts/arhara_dialog.script:345)

## Книга Шахтёра — shaxter_kniga
- Источник: configs/gameplay/tasks_arhara.xml:297.
- Локации: peshera.
- Запуск через info: shax_kniga_naity_start.
- Цель 0: shax_kniga_naity_done: completion_condition (configs/gameplay/tasks_arhara.xml:299)
- Цель 1: shaxter_kniga.shax_kniga_naity_have: completion_condition (configs/gameplay/tasks_arhara.xml:305)
- Цель 2: shax_kniga_naity_done: completion_condition; peshera_shaxter: target_story_id (configs/gameplay/tasks_arhara.xml:309)
- Явные предметы: book_xabarych count=default_or_computed (scripts/akill/shaxter_kniga.script:17)

## Кодовый замок — tretiy_kod
- Источник: configs/gameplay/tasks_arhara.xml:721.
- Локации: peshera.
- Запуск через info: tretiy_kod_dost_start.
- Цель 0: tretiy_kod_dost_done: completion_condition (configs/gameplay/tasks_arhara.xml:723)
- Цель 1: arhara_dialog.tretiy_kod_dost_have: completion_condition; tretiy_kod_dost_have: gives_on_completion (configs/gameplay/tasks_arhara.xml:729)
- Цель 2: tretiy_kod_dost_done: completion_condition; peshera_shaxter: target_story_id (configs/gameplay/tasks_arhara.xml:734)
- Явные предметы: arhara_seif count=1 (scripts/arhara_dialog.script:1145)

## Колбы для Гинеколога — ginek_vlip
- Источник: configs/gameplay/tasks_arhara.xml:1021.
- Локации: aver.
- Запуск через info: ginek_vlip_start.
- Цель 0: ginek_vlip_done: completion_condition (configs/gameplay/tasks_arhara.xml:1023)
- Цель 1: arhara_dialog.ginek_vlip_have: completion_condition; ginek_vlip_have: gives_on_completion (configs/gameplay/tasks_arhara.xml:1029)
- Цель 2: ginek_vlip_done: completion_condition; land_medik: target_story_id (configs/gameplay/tasks_arhara.xml:1034)
- Явные предметы: kolba_orand_poln count=1 (scripts/arhara_dialog.script:1725); kolba_siniy_poln count=1 (scripts/arhara_dialog.script:1725)
- Эффекты callback (не гарантированная награда): gives_money 30000 count=default_or_computed (scripts/arhara_dialog.script:1715)

## Компромат — kuzy_artmodifik
- Источник: configs/gameplay/tasks_arhara.xml:1926.
- Локации: l01_escape.
- Запуск через info: kuzy_artmodifikator_start.
- Цель 0: kuzy_artmodifikator_done: completion_condition; zadanie_kuzy_proval: fail_condition (configs/gameplay/tasks_arhara.xml:1928)
- Цель 1: arhara_dialog.kuzy_artmodifikator_have: completion_condition; kuzy_artmodifikator_have: gives_on_completion (configs/gameplay/tasks_arhara.xml:1935)
- Цель 2: kuzy_artmodifikator_done: completion_condition; esc_kuznetsov: target_story_id (configs/gameplay/tasks_arhara.xml:1940)
- Явные предметы: chemodan_piyan count=1 (scripts/arhara_dialog.script:6039)
- Эффекты callback (не гарантированная награда): gives_item vodka count=5 (scripts/arhara_dialog.script:6033)

## Компьютер и видеорация — voronin_stol
- Источник: configs/gameplay/tasks_arhara.xml:465.
- Локации: l05_bar.
- Запуск через info: voronin_stol_dostat_start.
- Цель 0: voronin_stol_dostat_done: completion_condition (configs/gameplay/tasks_arhara.xml:467)
- Цель 1: arhara_dialog.voronin_pribor_dostat_have: completion_condition; voronin_pribor_dostat_have: gives_on_completion (configs/gameplay/tasks_arhara.xml:473)
- Цель 2: arhara_dialog.voronin_stol_dostat_have: completion_condition; voronin_stol_dostat_have: gives_on_completion (configs/gameplay/tasks_arhara.xml:478)
- Цель 3: voronin_stol_dostat_done: completion_condition; bar_dolg_general_voronin: target_story_id (configs/gameplay/tasks_arhara.xml:483)
- Явные предметы: pribor count=1 (scripts/arhara_dialog.script:568); 3d_raziy count=1 (scripts/arhara_dialog.script:571)

## Кража СКАТ-15 — p_z_tri
- Источник: configs/gameplay/tasks_arhara.xml:1208.
- Локации: warlab.
- Запуск через info: pantera_zadanie3_start.
- Цель 0: pantera_zadanie3_done: completion_condition (configs/gameplay/tasks_arhara.xml:1210)
- Цель 1: arhara_dialog.pantera_zadanie3_have: completion_condition; pantera_zadanie3_have: gives_on_completion (configs/gameplay/tasks_arhara.xml:1216)
- Цель 2: pantera_zadanie3_done: completion_condition; pantera: target_story_id (configs/gameplay/tasks_arhara.xml:1221)
- Явные предметы: exo_mil_exoskeleton_p count=1 (scripts/arhara_dialog.script:2189)

## Кубик Рубика — akim_kubik_rubik
- Источник: configs/gameplay/tasks_arhara.xml:276.
- Локации: l01_escape.
- Запуск через info: akim_kubik_nayti_start.
- Цель 0: akim_kubik_nayti_done: completion_condition (configs/gameplay/tasks_arhara.xml:278)
- Цель 1: akim_kubik.akim_kubik_nayti_have: completion_condition (configs/gameplay/tasks_arhara.xml:284)
- Цель 2: akim_kubik_nayti_done: completion_condition; esc_akim: target_story_id (configs/gameplay/tasks_arhara.xml:288)
- Явные предметы: hazar_note count=1 (scripts/akill/akim_kubik.script:29)

## Кукла Мухи — muha_kukl
- Источник: configs/gameplay/tasks_arhara.xml:1646.
- Локации: aver.
- Запуск через info: muha_kukla_start.
- Цель 0: muha_kukla_done: completion_condition (configs/gameplay/tasks_arhara.xml:1648)
- Цель 1: muha_kukla.muha_kukla_have: completion_condition (configs/gameplay/tasks_arhara.xml:1654)
- Цель 2: muha_kukla_done: completion_condition; devchonka: target_story_id (configs/gameplay/tasks_arhara.xml:1658)
- Явные предметы: kukla_1 count=default_or_computed (scripts/akill/muha_kukla.script:6)
- Эффекты callback (не гарантированная награда): gives_item foto_kukla count=default_or_computed (scripts/akill/muha_kukla.script:3)

## Лекарства для Гинеколога — ginekolog_lekarstvo
- Источник: configs/gameplay/tasks_arhara.xml:789.
- Локации: aver.
- Запуск через info: ginekolog_lekarstvo_nayti_start.
- Цель 0: ginekolog_lekarstvo_nayti_done: completion_condition; medik_proval: fail_condition (configs/gameplay/tasks_arhara.xml:791)
- Цель 1: arhara_dialog.ginekolog_lekarstvo_nayti_have: completion_condition; medik_proval: fail_condition; ginekolog_lekarstvo_nayti_have: gives_on_completion (configs/gameplay/tasks_arhara.xml:798)
- Цель 2: ginekolog_lekarstvo_nayti_done: completion_condition; medik_proval: fail_condition; land_medik: target_story_id (configs/gameplay/tasks_arhara.xml:805)
- Явные предметы: shpriz count=5 (scripts/arhara_dialog.script:1438); tabletki_1 count=3 (scripts/arhara_dialog.script:1439); tabletki_2 count=3 (scripts/arhara_dialog.script:1440); tabletki_3 count=3 (scripts/arhara_dialog.script:1441); arhara_seif count=1 (scripts/arhara_dialog.script:1145)
- Эффекты callback (не гарантированная награда): removes_item arhara_seif count=1 (scripts/arhara_dialog.script:1422); removes_item parcel count=1 (scripts/arhara_dialog.script:1421)

## Ликвидация — kalinin_atp
- Источник: configs/gameplay/tasks_arhara.xml:560.
- Локации: atp_for_test22.
- Запуск через info: kalinin_zadan_start.
- Цель 0: kalinin_zadan_done: completion_condition (configs/gameplay/tasks_arhara.xml:562)
- Цель 1: kalinin_zadan_have: completion_condition (configs/gameplay/tasks_arhara.xml:568)
- Цель 2: kalinin_zadan_done: completion_condition; atp_kalinin: target_story_id (configs/gameplay/tasks_arhara.xml:572)

## Лучик света во тьме — shaxter_fonar
- Источник: configs/gameplay/tasks_arhara.xml:254.
- Локации: peshera.
- Запуск через info: shaxter_fonar_dost_start.
- Цель 0: shaxter_fonar_dost_done: completion_condition (configs/gameplay/tasks_arhara.xml:256)
- Цель 1: arhara_dialog.shaxter_fonar_dost_have: completion_condition; shaxter_fonar_dost_have: gives_on_completion (configs/gameplay/tasks_arhara.xml:262)
- Цель 2: shaxter_fonar_dost_done: completion_condition; peshera_shaxter: target_story_id (configs/gameplay/tasks_arhara.xml:267)
- Явные предметы: doc_medal count=1 (scripts/arhara_dialog.script:197); fonarik count=2 (scripts/arhara_dialog.script:334)
- Эффекты callback (не гарантированная награда): removes_item doc_medal count=1 (scripts/arhara_dialog.script:202)

## Маскировочный экзоскелет — arhara_ekza
- Источник: configs/gameplay/tasks_arhara.xml:47.
- Локации: l05_bar.
- Запуск через info: arhara_ekza_start.
- Цель 0: arhara_ekza_done: completion_condition (configs/gameplay/tasks_arhara.xml:49)
- Цель 1: meceniy_work.have_meceniy_outfit: completion_condition (configs/gameplay/tasks_arhara.xml:55)
- Цель 2: arhara_ekza_done: completion_condition; bar_dolg_general_voronin: target_story_id (configs/gameplay/tasks_arhara.xml:59)
- Явные предметы: meceniy_outfit_new count=default_or_computed (scripts/meceniy_work.script:121); meceniy_outfit_used count=default_or_computed (scripts/meceniy_work.script:121)

## Медальон Доктора — arhara_doctor
- Источник: configs/gameplay/tasks_arhara.xml:178.
- Локации: l11_pripyat, peshera.
- Запуск через info: med_dok_start.
- Цель 0: shaxter_fonar_dost_start: completion_condition (configs/gameplay/tasks_arhara.xml:180)
- Цель 1: arhara_dialog.med_dok_have: completion_condition (configs/gameplay/tasks_arhara.xml:186)
- Цель 2: shaxter_fonar_dost_start: completion_condition; peshera_shaxter: target_story_id (configs/gameplay/tasks_arhara.xml:190)
- Явные предметы: doc_medal count=1 (scripts/arhara_dialog.script:197)
- Эффекты callback (не гарантированная награда): gives_item doc_8 count=default_or_computed (scripts/arhara_dialog.script:192)

## Медсумка Сахарова — sahar_sumka
- Источник: configs/gameplay/tasks_arhara.xml:157.
- Локации: l08_yantar.
- Запуск через info: sahar_sumka_start.
- Цель 0: sahar_sumka_done: completion_condition (configs/gameplay/tasks_arhara.xml:159)
- Цель 1: arhara_dialog.sahar_sumka_have: completion_condition (configs/gameplay/tasks_arhara.xml:165)
- Цель 2: sahar_sumka_done: completion_condition; yan_general_ecolog: target_story_id (configs/gameplay/tasks_arhara.xml:169)
- Явные предметы: sumka_arhara count=1 (scripts/arhara_dialog.script:179)
- Эффекты callback (не гарантированная награда): gives_item af_pudd_3 count=default_or_computed (scripts/arhara_dialog.script:169)

## Микросхемы — dolgovyzui
- Источник: configs/gameplay/tasks_arhara.xml:381.
- Локации: l05_bar.
- Запуск через info: dolgovyzui_lentyi_start.
- Цель 0: dolgovyzui_lentyi_done: completion_condition (configs/gameplay/tasks_arhara.xml:383)
- Цель 1: arhara_dialog.dolgovyzui_lentyi_have: completion_condition (configs/gameplay/tasks_arhara.xml:389)
- Цель 2: dolgovyzui_lentyi_done: completion_condition; bar_docent: target_story_id (configs/gameplay/tasks_arhara.xml:393)
- Явные предметы: af_vyvert count=5 (scripts/arhara_dialog.script:447); microshema count=10 (scripts/arhara_dialog.script:447)

## Миниган — atp_propusk
- Источник: configs/gameplay/tasks_arhara.xml:2.
- Локации: l03_agroprom.
- Запуск через info: atp_propusk_start.
- Цель 0: atp_propusk_done: completion_condition; minigan_proval: fail_condition (configs/gameplay/tasks_arhara.xml:4)
- Цель 1: arhara_dialog.atp_propusk_have: completion_condition (configs/gameplay/tasks_arhara.xml:11)
- Цель 2: atp_propusk_done: completion_condition; agro_adrenalin: target_story_id (configs/gameplay/tasks_arhara.xml:15)
- Явные предметы: wpn_m_134_baty count=1 (scripts/arhara_dialog.script:24)

## Мозги контролёра — atp_mozg
- Источник: configs/gameplay/tasks_arhara.xml:115.
- Локации: l07_military.
- Запуск через info: svoboda_lukash_start.
- Цель 0: svoboda_lukash_done: completion_condition (configs/gameplay/tasks_arhara.xml:117)
- Цель 1: lukash_mozg.anarh_mozg_have: completion_condition (configs/gameplay/tasks_arhara.xml:123)
- Цель 2: svoboda_lukash_done: completion_condition; mil_Svoboda_leader: target_story_id (configs/gameplay/tasks_arhara.xml:127)
- Явные предметы: mozg count=2 (scripts/akill/lukash_mozg.script:29)

## Мыло для Фимы — fima_mulo
- Источник: configs/gameplay/tasks_arhara.xml:678.
- Локации: peshera.
- Запуск через info: fima_mulo_nayti_start.
- Цель 0: fima_mulo_nayti_done: completion_condition (configs/gameplay/tasks_arhara.xml:680)
- Цель 1: arhara_dialog.fima_mulo_nayti_have: completion_condition (configs/gameplay/tasks_arhara.xml:686)
- Цель 2: fima_mulo_nayti_done: completion_condition; peshera_plennyi: target_story_id (configs/gameplay/tasks_arhara.xml:690)
- Явные предметы: fima_soap_quest count=5 (scripts/arhara_dialog.script:1085)
- Эффекты callback (не гарантированная награда): gives_item grenade_impulse count=10 (scripts/arhara_dialog.script:1074)

## Наблюдательная позиция — kluk_ch2
- Источник: configs/gameplay/tasks_arhara.xml:1726.
- Локации: l12_stancia_2.
- Запуск через info: kluk_chaes2_bazar_start.
- Цель 0: kluk_chaes2_bazar_done: completion_condition (configs/gameplay/tasks_arhara.xml:1728)
- Цель 1: kluk_chaes2_bazar_done: completion_condition (configs/gameplay/tasks_arhara.xml:1734)
- Эффекты callback (не гарантированная награда): gives_item chaes2_karta_kluk count=default_or_computed (scripts/arhara_dialog.script:4710)

## Невидимки — qeast_b
- Источник: configs/gameplay/tasks_arhara.xml:2291.
- Локации: puzir.
- Запуск через info: started_q.
- Цель 0: otda: completion_condition (configs/gameplay/tasks_arhara.xml:2293)
- Цель 1: krest_bizon.krest_bizon_one_dead: completion_condition (configs/gameplay/tasks_arhara.xml:2299)
- Цель 2: krest_bizon.krest_bizon_dead: completion_condition (configs/gameplay/tasks_arhara.xml:2303)
- Цель 3: krest_bizon.krest_bizon_have: completion_condition (configs/gameplay/tasks_arhara.xml:2307)
- Цель 4: krest_bizon.krest_bizon_drop: completion_condition (configs/gameplay/tasks_arhara.xml:2311)
- Цель 5: krest_bizon_check: completion_condition (configs/gameplay/tasks_arhara.xml:2315)
- Цель 6: otda: completion_condition; puzir_crest: target_story_id (configs/gameplay/tasks_arhara.xml:2319)
- Явные предметы: wpn_bizon1 count=6 (scripts/akill/krest_bizon.script:21)

## Неожиданная встреча — dci_kontrik
- Источник: configs/gameplay/tasks_arhara.xml:2085.
- Локации: не подтверждено.
- Запуск через info: dcity_kontrik_start.
- Цель 0: dcity_kontrik_done: completion_condition (configs/gameplay/tasks_arhara.xml:2087)
- Цель 1: dcity_kontrik_done: completion_condition (configs/gameplay/tasks_arhara.xml:2093)

## Оборона Бара — naemn_shturm
- Источник: configs/gameplay/tasks_arhara.xml:538.
- Локации: l05_bar.
- Запуск через info: naemn_shturm_poluch_start.
- Цель 0: naemn_shturm_poluch_done: completion_condition; naemn_shturm_poluch_fail: fail_condition (configs/gameplay/tasks_arhara.xml:540)
- Цель 1: naemn_shturm_poluch_have: completion_condition (configs/gameplay/tasks_arhara.xml:547)
- Цель 2: naemn_shturm_poluch_done: completion_condition; bar_dolg_general_voronin: target_story_id (configs/gameplay/tasks_arhara.xml:551)

## Ограбление бандитов — starsh_say
- Источник: configs/gameplay/tasks_arhara.xml:2063.
- Локации: dead_city.
- Запуск через info: starshoy_say_one_start.
- Цель 0: starshoy_say_one_done: completion_condition (configs/gameplay/tasks_arhara.xml:2065)
- Цель 1: arhara_dialog.starshoy_say_one_have: completion_condition; starshoy_say_one_have: gives_on_completion (configs/gameplay/tasks_arhara.xml:2071)
- Цель 2: starshoy_say_one_done: completion_condition; city_starshoy: target_story_id (configs/gameplay/tasks_arhara.xml:2076)
- Явные предметы: ammo_5.45x39_ap count=10 (scripts/arhara_dialog.script:6482); conserva count=20 (scripts/arhara_dialog.script:6483); medkit count=10 (scripts/arhara_dialog.script:6479); vodka count=5 (scripts/arhara_dialog.script:6481); wpn_ak74u count=2 (scripts/arhara_dialog.script:6480)
- Эффекты callback (не гарантированная награда): gives_item ammo_12x70_buck count=1 (scripts/arhara_dialog.script:6474); gives_item wpn_win101_obrez count=1 (scripts/arhara_dialog.script:6473)

## Освобождение — spasty_doka
- Источник: configs/gameplay/tasks_arhara.xml:2136.
- Локации: dead_city.
- Запуск через info: spasty_doka_start.
- Цель 0: spasty_doka_done: completion_condition (configs/gameplay/tasks_arhara.xml:2138)
- Цель 1: spasty_doka_done: completion_condition (configs/gameplay/tasks_arhara.xml:2144)
- Эффекты callback (не гарантированная награда): gives_item streyndzher count=default_or_computed (scripts/arhara_dialog.script:6733)

## Освобождение Пантеры — priz_shturm
- Источник: configs/gameplay/tasks_arhara.xml:1584.
- Локации: generators.
- Запуск через info: priz_shturm_say1_start.
- Цель 0: qwest_priz_shturm_proval: completion_condition (configs/gameplay/tasks_arhara.xml:1586)
- Цель 1: qwest_priz_shturm_proval: completion_condition (configs/gameplay/tasks_arhara.xml:1592)
- Эффекты callback (не гарантированная награда): gives_item ammo_12.7x55_fmj count=3 (scripts/arhara_dialog.script:5356); gives_item wpn_ash12 count=1 (scripts/arhara_dialog.script:5355)

## Осмотр деревни — kolm_obsledov
- Источник: configs/gameplay/tasks_arhara.xml:1383.
- Локации: lost_village.
- Запуск через info: kolmogor_obsledovanie_start.
- Цель 0: kolmogor_obsledovanie_done: completion_condition (configs/gameplay/tasks_arhara.xml:1385)
- Цель 1: kolmogor_obsledovanie_have: completion_condition (configs/gameplay/tasks_arhara.xml:1391)
- Цель 2: kolmogor_obsledovanie_done: completion_condition; kolmogor: target_story_id (configs/gameplay/tasks_arhara.xml:1395)

## Отключение генераторов помех — solv_say
- Источник: configs/gameplay/tasks_arhara.xml:1704.
- Локации: generators.
- Запуск через info: solvador_say_start.
- Цель 0: solvador_say_done: completion_condition (configs/gameplay/tasks_arhara.xml:1706)
- Цель 1: arhara_dialog.solvador_say_have: completion_condition; solvador_say_have: gives_on_completion (configs/gameplay/tasks_arhara.xml:1712)
- Цель 2: solvador_say_done: completion_condition; gen_andersen1: target_story_id (configs/gameplay/tasks_arhara.xml:1717)
- Явные предметы: mini_antenna1 count=1 (scripts/arhara_dialog.script:4631); mini_antenna2 count=1 (scripts/arhara_dialog.script:4632); mini_antenna3 count=1 (scripts/arhara_dialog.script:4633); mini_antenna4 count=1 (scripts/arhara_dialog.script:4634); mini_antenna5 count=1 (scripts/arhara_dialog.script:4635)

## Отключение пси-антенн — udav_pabota
- Источник: configs/gameplay/tasks_arhara.xml:1567.
- Локации: generators.
- Запуск через info: udav_pabota_start.
- Цель 0: udav_pabota_done: completion_condition (configs/gameplay/tasks_arhara.xml:1569)
- Цель 1: udav_pabota_done: completion_condition; generators_udav: target_story_id (configs/gameplay/tasks_arhara.xml:1575)
- Эффекты callback (не гарантированная награда): removes_item pult_anders count=1 (scripts/arhara_dialog.script:4368)

## Печатка Лукаша — lukash_pechatka
- Источник: configs/gameplay/tasks_arhara.xml:1086.
- Локации: l07_military.
- Запуск через info: lukash_pechatka_nayti_start.
- Цель 0: lukash_pechatka_nayti_done: completion_condition; lukash_pechatka_proval: fail_condition (configs/gameplay/tasks_arhara.xml:1088)
- Цель 1: arhara_dialog.lukash_pechatka_nayti_have: completion_condition; lukash_pechatka_nayti_have: gives_on_completion (configs/gameplay/tasks_arhara.xml:1095)
- Цель 2: arhara_dialog.is_killer_outfit_dressed: completion_condition; lukash_pechatka_proval: fail_condition (configs/gameplay/tasks_arhara.xml:1100)
- Цель 3: lukash_pechatka_nayti_done: completion_condition; lukash_pechatka_proval: fail_condition; mil_Svoboda_leader: target_story_id (configs/gameplay/tasks_arhara.xml:1105)
- Явные предметы: amul_naemn count=1 (scripts/arhara_dialog.script:1936)

## Пленник — shax_plennik
- Источник: configs/gameplay/tasks_arhara.xml:657.
- Локации: peshera.
- Запуск через info: shax_plennik_nayti_start.
- Цель 0: shax_plennik_nayti_done: completion_condition (configs/gameplay/tasks_arhara.xml:659)
- Цель 1: arhara_dialog.shax_plennik_nayti_have: completion_condition (configs/gameplay/tasks_arhara.xml:665)
- Цель 2: shax_plennik_nayti_done: completion_condition; peshera_shaxter: target_story_id (configs/gameplay/tasks_arhara.xml:669)
- Явные предметы: kod_kamera count=1 (scripts/arhara_dialog.script:1064)

## Побег из Мёртвого Города — uhod_iz_mg
- Источник: configs/gameplay/tasks_arhara.xml:2100.
- Локации: не подтверждено.
- Запуск через info: uhod_iz_mg_start.
- Цель 0: uhod_iz_mg_done: completion_condition; obmorok_umer: fail_condition (configs/gameplay/tasks_arhara.xml:2102)
- Цель 1: arhara_dialog.uhod_iz_mg_have: completion_condition; uhod_iz_mg_have: gives_on_completion (configs/gameplay/tasks_arhara.xml:2109)
- Цель 2: uhod_iz_mg_done: completion_condition (configs/gameplay/tasks_arhara.xml:2114)
- Явные предметы: wpn_crossbow_m1 count=1 (scripts/arhara_dialog.script:6422)

## Подслушивание — kvest_vstrecha
- Источник: configs/gameplay/tasks_arhara.xml:2017.
- Локации: l07_military.
- Запуск через info: kvest_vstrecha_start.
- Цель 0: kvest_vstrecha_done: completion_condition; proval_strelki: fail_condition (configs/gameplay/tasks_arhara.xml:2019)
- Цель 1: kvest_vstrecha_done: completion_condition (configs/gameplay/tasks_arhara.xml:2026)
- Явные предметы: kisluy count=1 (scripts/arhara_dialog.script:6216)

## Поиск артефактов — vuxod_atp
- Источник: configs/gameplay/tasks_arhara.xml:1043.
- Локации: atp_for_test22.
- Запуск через info: vuxod_atp_start.
- Цель 0: vuxod_atp_done: completion_condition (configs/gameplay/tasks_arhara.xml:1045)
- Цель 1: arhara_dialog.vuxod_atp_have: completion_condition (configs/gameplay/tasks_arhara.xml:1051)
- Цель 2: vuxod_atp_done: completion_condition; atp_kalinin: target_story_id (configs/gameplay/tasks_arhara.xml:1055)
- Явные предметы: af_dummy_glassbeads count=1 (scripts/arhara_dialog.script:887); af_electra_flash count=1 (scripts/arhara_dialog.script:888); af_electra_moonlight count=1 (scripts/arhara_dialog.script:886)

## Поиск дискеты — medik_pribor_1
- Источник: configs/gameplay/tasks_arhara.xml:928.
- Локации: aver.
- Запуск через info: medik_pribor_1_nayti_start.
- Цель 0: medik_pribor_1_nayti_done: completion_condition (configs/gameplay/tasks_arhara.xml:930)
- Цель 1: arhara_dialog.medik_pribor_1_nayti_have: completion_condition; medik_pribor_1_nayti_have: gives_on_completion (configs/gameplay/tasks_arhara.xml:936)
- Цель 2: medik_pribor_1_nayti_done: completion_condition; land_medik: target_story_id (configs/gameplay/tasks_arhara.xml:941)
- Явные предметы: land_disketka count=1 (scripts/arhara_dialog.script:1577)

## Поиски Боцмана — black_dok_gener
- Источник: configs/gameplay/tasks_arhara.xml:1492.
- Локации: generators, marsh.
- Запуск через info: black_dok_gener_say_start.
- Цель 0: black_dok_gener_say_done: completion_condition (configs/gameplay/tasks_arhara.xml:1494)
- Цель 1: black_dok_gener_say_done: completion_condition; marsh_udav: target_story_id (configs/gameplay/tasks_arhara.xml:1500)

## Помощь Клыку — neud_pomozch
- Источник: configs/gameplay/tasks_arhara.xml:1741.
- Локации: не подтверждено.
- Запуск через info: neudachnay_pomozch.
- Цель 0: pomozch_proval: completion_condition (configs/gameplay/tasks_arhara.xml:1743)
- Цель 1: pomozch_proval: completion_condition (configs/gameplay/tasks_arhara.xml:1749)

## Помощь Черномору — dovesti_muzhika
- Источник: configs/gameplay/tasks_arhara.xml:1949.
- Локации: не подтверждено.
- Запуск через info: dovel_chernomora_start.
- Цель 0: dovel_chernomora_done: completion_condition; chernomor_umer: fail_condition (configs/gameplay/tasks_arhara.xml:1951)
- Цель 1: dovel_chernomora_done: completion_condition (configs/gameplay/tasks_arhara.xml:1958)

## Портал в Лиманске — port_na_mg
- Источник: configs/gameplay/tasks_arhara.xml:2048.
- Локации: не подтверждено.
- Запуск через info: portal_na_mg.
- Цель 0: portal_na_mg_done: completion_condition (configs/gameplay/tasks_arhara.xml:2050)
- Цель 1: portal_na_mg_done: completion_condition (configs/gameplay/tasks_arhara.xml:2056)

## Починка огнемёта — flamethrower_quest_task
- Источник: configs/gameplay/tasks_arhara.xml:2348.
- Локации: l07_military.
- Запуск через info: flamethrower_quest_start.
- Цель 0: game_over: completion_condition; mil_freedom_member0002_umer: fail_condition (configs/gameplay/tasks_arhara.xml:2350)
- Цель 1: flamethrower.have_a_af_fireball: completion_condition; flamethrower_quest_fireball: gives_on_completion (configs/gameplay/tasks_arhara.xml:2357)
- Цель 2: flamethrower.have_a_trubka2: completion_condition; flamethrower_quest_trubki: gives_on_completion (configs/gameplay/tasks_arhara.xml:2362)
- Цель 3: flamethrower.have_a_manometr2: completion_condition; flamethrower_quest_manometr: gives_on_completion (configs/gameplay/tasks_arhara.xml:2367)
- Цель 4: flamethrower_quest_gorelka: completion_condition (configs/gameplay/tasks_arhara.xml:2372)
- Цель 5: flamethrower.have_10_vodka: completion_condition; flamethrower_quest_vodka: gives_on_completion (configs/gameplay/tasks_arhara.xml:2376)
- Цель 6: game_over: completion_condition; mil_Svoboda_engineer: target_story_id (configs/gameplay/tasks_arhara.xml:2381)
- Явные предметы: vodka count=10 (scripts/flamethrower.script:33); af_fireball count=default_or_computed (scripts/flamethrower.script:156); flamethrower_bad count=default_or_computed (scripts/flamethrower.script:125); manometr count=default_or_computed (scripts/flamethrower.script:150); trubka count=default_or_computed (scripts/flamethrower.script:153)

## Преступление и наказание — lekarstvo_bandita_nayti
- Источник: configs/gameplay/tasks_arhara.xml:220.
- Локации: l01_escape.
- Запуск через info: arhara_omlet_akim_start.
- Цель 0: arhara_omlet_akim_done: completion_condition; akim_omlet.akim_omlet_fail: fail_condition (configs/gameplay/tasks_arhara.xml:222)
- Цель 1: akim_omlet.akim_soldier1_have: completion_condition (configs/gameplay/tasks_arhara.xml:229)
- Цель 2: akim_omlet.akim_soldier2_have: completion_condition (configs/gameplay/tasks_arhara.xml:233)
- Цель 3: akim_omlet.akim_soldier3_have: completion_condition (configs/gameplay/tasks_arhara.xml:237)
- Цель 4: akim_omlet.akim_soldier4_have: completion_condition (configs/gameplay/tasks_arhara.xml:241)
- Цель 5: arhara_omlet_akim_done: completion_condition; esc_akim: target_story_id (configs/gameplay/tasks_arhara.xml:245)
- Эффекты callback (не гарантированная награда): gives_item ammo_arbolt count=1 (scripts/akill/akim_omlet.script:4); gives_item wpn_crossbow count=1 (scripts/akill/akim_omlet.script:3)

## Прикрытие — defend_udav
- Источник: configs/gameplay/tasks_arhara.xml:1509.
- Локации: marsh.
- Запуск через info: vert_bandosu_ataks.
- Цель 0: vse_banditu_death: completion_condition; qwest_marsh_udav_proval: fail_condition (configs/gameplay/tasks_arhara.xml:1511)
- Цель 1: arhara_dialog.defend_udav_have: completion_condition; vse_banditu_death: gives_on_completion; marsh_udav: target_story_id (configs/gameplay/tasks_arhara.xml:1517)

## Противостояние — btr_ataka
- Источник: configs/gameplay/tasks_arhara.xml:624.
- Локации: atp_for_test22.
- Запуск через info: btr_ataka_start.
- Цель 0: btr_ataka_done: completion_condition (configs/gameplay/tasks_arhara.xml:626)
- Цель 1: btr_ataka_have: completion_condition (configs/gameplay/tasks_arhara.xml:632)
- Цель 2: kalinin_btr1_dead: completion_condition (configs/gameplay/tasks_arhara.xml:636)
- Цель 3: kalinin_btr2_dead: completion_condition (configs/gameplay/tasks_arhara.xml:640)
- Цель 4: kalinin_btr3_dead: completion_condition (configs/gameplay/tasks_arhara.xml:644)
- Цель 5: btr_ataka_done: completion_condition; atp_kalinin: target_story_id (configs/gameplay/tasks_arhara.xml:648)

## Проценты — za_bablom
- Источник: configs/gameplay/tasks_arhara.xml:1314.
- Локации: l01_escape.
- Запуск через info: za_bablom_ksidoru.
- Цель 0: za_bablom_ksidoru_done: completion_condition; kidala_trup: fail_condition (configs/gameplay/tasks_arhara.xml:1316)
- Цель 1: za_bablom_ksidoru_done: completion_condition; Escape_Trader: target_story_id (configs/gameplay/tasks_arhara.xml:1323)
- Эффекты callback (не гарантированная награда): removes_money 70000 count=default_or_computed (scripts/arhara_dialog.script:2386)

## Пси-антенна — klenov_antena
- Источник: configs/gameplay/tasks_arhara.xml:1425.
- Локации: warlab.
- Запуск через info: klenov_antena_start.
- Цель 0: klenov_antena_done: completion_condition (configs/gameplay/tasks_arhara.xml:1427)
- Цель 1: arhara_dialog.klenov_antena_have: completion_condition; klenov_antena_have: gives_on_completion (configs/gameplay/tasks_arhara.xml:1433)
- Цель 2: klenov_antena_done: completion_condition; warlab_stalker_oso: target_story_id (configs/gameplay/tasks_arhara.xml:1438)
- Явные предметы: x_ray_antenna count=1 (scripts/arhara_dialog.script:4002)
- Эффекты callback (не гарантированная награда): gives_item af_spirit_3 count=default_or_computed (scripts/arhara_dialog.script:3988)

## Разведка боем — atp_shurup_propusk
- Источник: configs/gameplay/tasks_arhara.xml:68.
- Локации: l07_military.
- Запуск через info: atp_propusk_shurup_start.
- Цель 0: atp_propusk_shurup_done: completion_condition (configs/gameplay/tasks_arhara.xml:70)
- Цель 1: fanat_minomet_start: completion_condition (configs/gameplay/tasks_arhara.xml:76)
- Цель 2: arhara_dialog.atp_propusk_shurup_have: completion_condition; atp_propusk_shurup_have: gives_on_completion (configs/gameplay/tasks_arhara.xml:80)
- Цель 3: atp_propusk_shurup_done: completion_condition; mil_Svoboda_engineer: target_story_id (configs/gameplay/tasks_arhara.xml:85)
- Явные предметы: tisku_arhara count=1 (scripts/arhara_dialog.script:55)

## Разведка территории — kluk_vstrecha
- Источник: configs/gameplay/tasks_arhara.xml:1064.
- Локации: aver.
- Запуск через info: kluk_vstrecha_start.
- Цель 0: kluk_vstrecha_done: completion_condition (configs/gameplay/tasks_arhara.xml:1066)
- Цель 1: arhara_dialog.kluk_vstrecha_have: completion_condition; kluk_vstrecha_have: gives_on_completion (configs/gameplay/tasks_arhara.xml:1072)
- Цель 2: kluk_vstrecha_done: completion_condition; stalk_kluk: target_story_id (configs/gameplay/tasks_arhara.xml:1077)
- Явные предметы: naem_bloknot count=1 (scripts/arhara_dialog.script:1847)

## Резная шкатулка — adr_shkatulka
- Источник: configs/gameplay/tasks_arhara.xml:699.
- Локации: l03_agroprom.
- Запуск через info: adr_shkatulka_dost_start.
- Цель 0: adr_shkatulka_dost_done: completion_condition (configs/gameplay/tasks_arhara.xml:701)
- Цель 1: arhara_dialog.adr_shkatulka_dost_have: completion_condition; adr_shkatulka_dost_have: gives_on_completion (configs/gameplay/tasks_arhara.xml:707)
- Цель 2: adr_shkatulka_dost_done: completion_condition; agro_adrenalin: target_story_id (configs/gameplay/tasks_arhara.xml:712)
- Явные предметы: shkatulka count=1 (scripts/arhara_dialog.script:1118)

## Ремкомплекты — petr_sidor
- Источник: configs/gameplay/tasks_arhara.xml:444.
- Локации: l01_escape.
- Запуск через info: petr_sidor_vzyt_start.
- Цель 0: petr_sidor_vzyt_done: completion_condition (configs/gameplay/tasks_arhara.xml:446)
- Цель 1: arhara_dialog.petr_sidor_vzyt_have: completion_condition (configs/gameplay/tasks_arhara.xml:452)
- Цель 2: petr_sidor_vzyt_done: completion_condition; Escape_Trader: target_story_id (configs/gameplay/tasks_arhara.xml:456)
- Явные предметы: kluch count=2 (scripts/arhara_dialog.script:528); kuvalda count=2 (scripts/arhara_dialog.script:528); otvertka count=2 (scripts/arhara_dialog.script:528)

## Ремонтные ящики — sidor_amulet
- Источник: configs/gameplay/tasks_arhara.xml:743.
- Локации: l01_escape.
- Запуск через info: sidor_amulet_vzyt_start.
- Цель 0: sidor_amulet_vzyt_done: completion_condition; sidor_amulet_proval: fail_condition (configs/gameplay/tasks_arhara.xml:745)
- Цель 1: arhara_dialog.sidor_amulet_vzyt_have: completion_condition; sidor_amulet_vzyt_have: gives_on_completion (configs/gameplay/tasks_arhara.xml:752)
- Цель 2: sidor_amulet_vzyt_done: completion_condition; sidor_amulet_proval: fail_condition; Escape_Trader: target_story_id (configs/gameplay/tasks_arhara.xml:757)
- Явные предметы: amulet count=1 (scripts/arhara_dialog.script:1160); remontnyi_box count=2 (scripts/arhara_dialog.script:1160)
- Эффекты callback (не гарантированная награда): gives_item amulet count=default_or_computed (scripts/arhara_dialog.script:1155)

## Решительные меры — voronin_infa
- Источник: configs/gameplay/tasks_arhara.xml:517.
- Локации: l05_bar.
- Запуск через info: voronin_infa_gg_start.
- Цель 0: voronin_infa_gg_done: completion_condition (configs/gameplay/tasks_arhara.xml:519)
- Цель 1: arhara_dialog.voronin_infa_gg_have: completion_condition (configs/gameplay/tasks_arhara.xml:525)
- Цель 2: voronin_infa_gg_done: completion_condition; bar_dolg_general_voronin: target_story_id (configs/gameplay/tasks_arhara.xml:529)
- Явные предметы: wpn_m60 count=1 (scripts/arhara_dialog.script:828); wpn_peceneg count=1 (scripts/arhara_dialog.script:827); wpn_pkm count=1 (scripts/arhara_dialog.script:827); wpn_pkm_m1 count=1 (scripts/arhara_dialog.script:827); ammo_7.62x51_box count=1 (scripts/arhara_dialog.script:828); ammo_7.62x54r count=1 (scripts/arhara_dialog.script:827)

## Ручной телепорт — teleporter
- Источник: configs/gameplay/tasks_arhara.xml:2327.
- Локации: puzir.
- Запуск через info: starte_q.
- Цель 0: otan_aq: completion_condition (configs/gameplay/tasks_arhara.xml:2329)
- Цель 1: arhara_dialog.have_true: completion_condition; have_true: gives_on_completion (configs/gameplay/tasks_arhara.xml:2335)
- Цель 2: otan_aq: completion_condition; puzir_crest: target_story_id (configs/gameplay/tasks_arhara.xml:2340)
- Явные предметы: hand_teleporter_arhara count=1 (scripts/arhara_dialog.script:804)

## Сборка детектора — golo_detektor
- Источник: configs/gameplay/tasks_arhara.xml:906.
- Локации: aver.
- Запуск через info: golo_detektor_nayti_start.
- Цель 0: golo_detektor_nayti_done: completion_condition (configs/gameplay/tasks_arhara.xml:908)
- Цель 1: arhara_dialog.golo_detektor_nayti_have: completion_condition; golo_detektor_nayti_have: gives_on_completion (configs/gameplay/tasks_arhara.xml:914)
- Цель 2: golo_detektor_nayti_done: completion_condition; land_lazaret_stalker2: target_story_id (configs/gameplay/tasks_arhara.xml:919)
- Явные предметы: af_caterpillar count=1 (scripts/arhara_dialog.script:1549); detector_elite count=2 (scripts/arhara_dialog.script:1549)

## Секретное досье — black_vstrecha
- Источник: configs/gameplay/tasks_arhara.xml:1599.
- Локации: не подтверждено.
- Запуск через info: black_vstrecha_dosye.
- Цель 0: idu_na_nz: completion_condition (configs/gameplay/tasks_arhara.xml:1601)
- Цель 1: idu_na_nz: completion_condition (configs/gameplay/tasks_arhara.xml:1607)

## Сестра Колмогора — sestra_start
- Источник: configs/gameplay/tasks_arhara.xml:1349.
- Локации: lost_village.
- Запуск через info: kolmogor_sestra_start.
- Цель 0: kolmogor_sestra_done: completion_condition (configs/gameplay/tasks_arhara.xml:1351)
- Цель 1: kolmogor_sestra_done: completion_condition; kolmogor: target_story_id (configs/gameplay/tasks_arhara.xml:1357)

## Скрытая пещера — peshera_nz
- Источник: configs/gameplay/tasks_arhara.xml:1614.
- Локации: peshera.
- Запуск через info: peshera_nz_poisk_start.
- Цель 0: peshera_nz_poisk_ok: completion_condition (configs/gameplay/tasks_arhara.xml:1616)
- Цель 1: peshera_nz_poisk_ok: completion_condition (configs/gameplay/tasks_arhara.xml:1622)

## Снайперская дуэль — lesnik_say
- Источник: configs/gameplay/tasks_arhara.xml:1887.
- Локации: red_forest.
- Запуск через info: lesnik_say_snip_start.
- Цель 0: lesnik_say_snip_done: completion_condition; forest_last_snip_proval: fail_condition (configs/gameplay/tasks_arhara.xml:1889)
- Цель 1: lesnik_say_snip_done: completion_condition (configs/gameplay/tasks_arhara.xml:1896)

## Сокрытое в сейфе — otkrut_seif_sadik
- Источник: configs/gameplay/tasks_arhara.xml:1871.
- Локации: не подтверждено.
- Запуск через info: spawn_kluk_na_pripyti.
- Цель 0: seif_sadik_done: completion_condition; radist_pogib: fail_condition (configs/gameplay/tasks_arhara.xml:1873)
- Цель 1: seif_sadik_done: completion_condition (configs/gameplay/tasks_arhara.xml:1880)

## Сопровождение — gologr
- Источник: configs/gameplay/tasks_arhara.xml:1230.
- Локации: aver.
- Запуск через info: gologr_tehnik_start.
- Цель 0: gologr_tehnik_done: completion_condition; gologr_trup: fail_condition (configs/gameplay/tasks_arhara.xml:1232)
- Цель 1: gologr_tehnik_have: completion_condition (configs/gameplay/tasks_arhara.xml:1239)
- Цель 2: gologr_tehnik_done: completion_condition; tehnik_golograma: target_story_id (configs/gameplay/tasks_arhara.xml:1243)

## Сопровождение, часть 2 — klenov_gol
- Источник: configs/gameplay/tasks_arhara.xml:1252.
- Локации: warlab.
- Запуск через info: klenov_gol_nayti_start.
- Цель 0: klenov_gol_nayti_done: completion_condition; gologr_trup: fail_condition (configs/gameplay/tasks_arhara.xml:1254)
- Цель 1: klenov_gol_nayti_have: completion_condition (configs/gameplay/tasks_arhara.xml:1261)
- Цель 2: klenov_gol_nayti_done: completion_condition; warlab_stalker_oso: target_story_id (configs/gameplay/tasks_arhara.xml:1265)

## Спасение радиста — radist_zhiv
- Источник: configs/gameplay/tasks_arhara.xml:1840.
- Локации: не подтверждено.
- Запуск через info: spawn_radist.
- Цель 0: radist_ok: completion_condition; radist_trupak: fail_condition (configs/gameplay/tasks_arhara.xml:1842)
- Цель 1: radist_ok: completion_condition (configs/gameplay/tasks_arhara.xml:1849)

## Старые документы: часть 1 — doc
- Источник: configs/gameplay/tasks_arhara.xml:2171.
- Локации: l01_escape.
- Запуск через info: doc_started.
- Цель 0: doc_otdan: completion_condition (configs/gameplay/tasks_arhara.xml:2173)
- Цель 1: arhara_dialog.have_a_doc: completion_condition (configs/gameplay/tasks_arhara.xml:2179)
- Цель 2: doc_otdan: completion_condition; esc_akim: target_story_id (configs/gameplay/tasks_arhara.xml:2183)
- Явные предметы: old_doc count=1 (scripts/arhara_dialog.script:707)

## Старые документы: часть 2 — doc_2
- Источник: configs/gameplay/tasks_arhara.xml:2191.
- Локации: l01_escape.
- Запуск через info: doc_p_started.
- Цель 0: doc_otdan_p: completion_condition (configs/gameplay/tasks_arhara.xml:2193)
- Цель 1: arhara_dialog.have_doc2: completion_condition (configs/gameplay/tasks_arhara.xml:2199)
- Цель 2: doc_otdan_p: completion_condition; esc_akim: target_story_id (configs/gameplay/tasks_arhara.xml:2203)
- Явные предметы: old_doc_2 count=1 (scripts/arhara_dialog.script:727)

## Старые документы: часть 3 — doc_3
- Источник: configs/gameplay/tasks_arhara.xml:2211.
- Локации: l01_escape.
- Запуск через info: doc_p_started_s.
- Цель 0: doc_otdan_s: completion_condition (configs/gameplay/tasks_arhara.xml:2213)
- Цель 1: arhara_dialog.have_a_doc_s: completion_condition (configs/gameplay/tasks_arhara.xml:2219)
- Цель 2: doc_otdan_s: completion_condition; esc_akim: target_story_id (configs/gameplay/tasks_arhara.xml:2223)
- Явные предметы: old_doc_3_1 count=1 (scripts/arhara_dialog.script:755); old_doc_3_2 count=1 (scripts/arhara_dialog.script:755); old_doc_3_3 count=1 (scripts/arhara_dialog.script:755); old_doc_3_4 count=1 (scripts/arhara_dialog.script:755)

## Старые документы: часть 4 — doc_4
- Источник: configs/gameplay/tasks_arhara.xml:2231.
- Локации: l01_escape.
- Запуск через info: doc_p_started_q.
- Цель 0: doc_otdan_q: completion_condition (configs/gameplay/tasks_arhara.xml:2233)
- Цель 1: arhara_dialog.have_a_doc_q: completion_condition (configs/gameplay/tasks_arhara.xml:2239)
- Цель 2: doc_otdan_q: completion_condition; esc_akim: target_story_id (configs/gameplay/tasks_arhara.xml:2243)
- Явные предметы: old_doc_4 count=1 (scripts/arhara_dialog.script:760); pda_info count=1 (scripts/arhara_dialog.script:760)

## Странник — podval_lima
- Источник: configs/gameplay/tasks_arhara.xml:1771.
- Локации: l12u_control_monolith.
- Запуск через info: podval_lima_nayti.
- Цель 0: podval_lima_done: completion_condition (configs/gameplay/tasks_arhara.xml:1773)
- Цель 1: podval_lima_done: completion_condition (configs/gameplay/tasks_arhara.xml:1779)

## Схрон Пилигрима — piligrim_britva
- Источник: configs/gameplay/tasks_arhara.xml:859.
- Локации: aver.
- Запуск через info: piligrim_britva_nayti_start.
- Цель 0: piligrim_britva_nayti_done: completion_condition; piligrim_proval: fail_condition (configs/gameplay/tasks_arhara.xml:861)
- Цель 1: arhara_dialog.piligrim_britva_nayti_have: completion_condition; piligrim_proval: fail_condition; piligrim_britva_nayti_have: gives_on_completion (configs/gameplay/tasks_arhara.xml:868)
- Цель 2: piligrim_britva_nayti_done: completion_condition; piligrim_proval: fail_condition; piligrim: target_story_id (configs/gameplay/tasks_arhara.xml:874)
- Явные предметы: acumm count=1 (scripts/arhara_dialog.script:1469); af_dik_1 count=1 (scripts/arhara_dialog.script:1470); af_vyvert_green count=1 (scripts/arhara_dialog.script:1471); britva count=1 (scripts/arhara_dialog.script:1472)

## Тайник на Агропроме — agro_tainik_norman
- Источник: configs/gameplay/tasks_arhara.xml:2121.
- Локации: не подтверждено.
- Запуск через info: agro_tainik_norman_start.
- Цель 0: agro_tainik_norman_done: completion_condition (configs/gameplay/tasks_arhara.xml:2123)
- Цель 1: agro_tainik_norman_done: completion_condition (configs/gameplay/tasks_arhara.xml:2129)

## Тайник радиста — taynik_radista
- Источник: configs/gameplay/tasks_arhara.xml:1856.
- Локации: l10u_bunker.
- Запуск через info: nayti_taynik_radista_start.
- Цель 0: nayti_taynik_radista_done: completion_condition (configs/gameplay/tasks_arhara.xml:1858)
- Цель 1: nayti_taynik_radista_done: completion_condition (configs/gameplay/tasks_arhara.xml:1864)

## Телепорт в Саркофаге — odnonog_first
- Источник: configs/gameplay/tasks_arhara.xml:1786.
- Локации: generators.
- Запуск через info: odnonogiy_first_start.
- Цель 0: odnonogiy_first_done: completion_condition (configs/gameplay/tasks_arhara.xml:1788)
- Цель 1: odnonogiy_first_done: completion_condition (configs/gameplay/tasks_arhara.xml:1794)

## Телепорт Сахарова — kvest_saxar_telep
- Источник: configs/gameplay/tasks_arhara.xml:2033.
- Локации: не подтверждено.
- Запуск через info: kvest_saxar_teleport_start.
- Цель 0: kvest_saxar_teleport_done: completion_condition (configs/gameplay/tasks_arhara.xml:2035)
- Цель 1: kvest_saxar_teleport_done: completion_condition (configs/gameplay/tasks_arhara.xml:2041)

## Телефон для Пантеры — pantera_fone
- Источник: configs/gameplay/tasks_arhara.xml:1136.
- Локации: warlab.
- Запуск через info: pantera_fone_nayti_start.
- Цель 0: pantera_fone_nayti_done: completion_condition; pantera_fone_nayti_proval: fail_condition (configs/gameplay/tasks_arhara.xml:1138)
- Цель 1: arhara_dialog.pantera_fone_nayti_have: completion_condition; pantera_fone_nayti_proval: fail_condition; pantera_fone_nayti_have: gives_on_completion (configs/gameplay/tasks_arhara.xml:1145)
- Цель 2: pantera_fone_nayti_done: completion_condition; pantera_fone_nayti_proval: fail_condition; pantera: target_story_id (configs/gameplay/tasks_arhara.xml:1151)
- Явные предметы: telefon count=1 (scripts/arhara_dialog.script:2017)

## Термоизоляция — voronin_termos
- Источник: configs/gameplay/tasks_arhara.xml:402.
- Локации: l05_bar.
- Запуск через info: voronin_termos_naity_start.
- Цель 0: voronin_termos_naity_done: completion_condition (configs/gameplay/tasks_arhara.xml:404)
- Цель 1: arhara_dialog.voronin_termos_naity_have: completion_condition (configs/gameplay/tasks_arhara.xml:410)
- Цель 2: voronin_termos_naity_done: completion_condition; bar_dolg_general_voronin: target_story_id (configs/gameplay/tasks_arhara.xml:414)
- Явные предметы: termos_big count=5 (scripts/arhara_dialog.script:499); termos_small count=5 (scripts/arhara_dialog.script:499)

## Точка эвакуации — udav_poshli
- Источник: configs/gameplay/tasks_arhara.xml:1527.
- Локации: generators, marsh.
- Запуск через info: udav_vstrecha_poshli_start.
- Цель 0: udav_vstrecha_poshli_done: completion_condition; qwest_marsh_udav_proval: fail_condition (configs/gameplay/tasks_arhara.xml:1529)
- Цель 1: udav_vstrecha_poshli_done: completion_condition; generators_udav: target_story_id (configs/gameplay/tasks_arhara.xml:1536)

## Убийство Сидоровича — chimaera_zadan
- Источник: configs/gameplay/tasks_arhara.xml:972.
- Локации: aver.
- Запуск через info: chimaera_zadan_nayti_start.
- Цель 0: chimaera_zadan_nayti_done: completion_condition (configs/gameplay/tasks_arhara.xml:974)
- Цель 1: arhara_dialog.chimaera_zadan_nayti_have: completion_condition; chimaera_zadan_nayti_have: gives_on_completion (configs/gameplay/tasks_arhara.xml:980)
- Цель 2: chimaera_zadan_nayti_done: completion_condition; land_sniper_chimaera: target_story_id (configs/gameplay/tasks_arhara.xml:985)
- Явные предметы: sidor_head count=1 (scripts/arhara_dialog.script:1704)
- Эффекты callback (не гарантированная награда): removes_item kluch_dell_teleport count=1 (scripts/arhara_dialog.script:1698); removes_item kluch_dell_teleport1 count=1 (scripts/arhara_dialog.script:1699)

## Убийца Пантеры — f_after_deaf
- Источник: configs/gameplay/tasks_arhara.xml:1987.
- Локации: l01_escape.
- Запуск через info: father_after_deaf_start.
- Цель 0: father_after_deaf_done: completion_condition (configs/gameplay/tasks_arhara.xml:1989)
- Цель 1: father_after_deaf_done: completion_condition (configs/gameplay/tasks_arhara.xml:1995)

## Ультрадетектор — otsh_pda
- Источник: configs/gameplay/tasks_arhara.xml:884.
- Локации: aver, l03_agroprom.
- Запуск через info: otsh_pda_nayti_start.
- Цель 0: otsh_pda_nayti_done: completion_condition (configs/gameplay/tasks_arhara.xml:886)
- Цель 1: arhara_dialog.otsh_pda_nayti_have: completion_condition; otsh_pda_nayti_have: gives_on_completion (configs/gameplay/tasks_arhara.xml:892)
- Цель 2: otsh_pda_nayti_done: completion_condition; agro_adrenalin: target_story_id (configs/gameplay/tasks_arhara.xml:897)
- Явные предметы: detector_elite_john count=1 (scripts/arhara_dialog.script:1538)

## Фляжка Петренко — petrenko_flyga
- Источник: configs/gameplay/tasks_arhara.xml:360.
- Локации: l05_bar.
- Запуск через info: flyga_naity_start.
- Цель 0: flyga_naity_done: completion_condition (configs/gameplay/tasks_arhara.xml:362)
- Цель 1: arhara_dialog.flyga_naity_have: completion_condition (configs/gameplay/tasks_arhara.xml:368)
- Цель 2: flyga_naity_done: completion_condition; bar_dolg_petrenko: target_story_id (configs/gameplay/tasks_arhara.xml:372)
- Явные предметы: flyga count=1 (scripts/arhara_dialog.script:461)

## Фото "Монолита" — odnonog_foto
- Источник: configs/gameplay/tasks_arhara.xml:1801.
- Локации: generators.
- Запуск через info: odnonogiy_foto_start.
- Цель 0: odnonogiy_foto_done: completion_condition; odnonogiy_proval: fail_condition (configs/gameplay/tasks_arhara.xml:1803)
- Цель 1: arhara_dialog.odnonogiy_foto_have: completion_condition; odnonogiy_foto_have: gives_on_completion (configs/gameplay/tasks_arhara.xml:1810)
- Цель 2: odnonogiy_foto_done: completion_condition; odnonogiy_stalk: target_story_id (configs/gameplay/tasks_arhara.xml:1815)
- Явные предметы: foto_monolit count=1 (scripts/arhara_dialog.script:5604)

## Фото для Клёнова — izomorf_dial
- Источник: configs/gameplay/tasks_arhara.xml:1903.
- Локации: warlab.
- Запуск через info: izomorf_dialog_start.
- Цель 0: izomorf_dialog_done: completion_condition; izomorf_dialog_proval: fail_condition (configs/gameplay/tasks_arhara.xml:1905)
- Цель 1: arhara_dialog.izomorf_dialog_have: completion_condition; izomorf_dialog_have: gives_on_completion (configs/gameplay/tasks_arhara.xml:1912)
- Цель 2: izomorf_dialog_done: completion_condition; warlab_stalker_oso: target_story_id (configs/gameplay/tasks_arhara.xml:1917)
- Явные предметы: wpn_eagle_m3 count=1 (scripts/arhara_dialog.script:5771); foto_kontroller_yazva count=1 (scripts/arhara_dialog.script:5881); foto_mozg_x16 count=1 (scripts/arhara_dialog.script:5882)
- Эффекты callback (не гарантированная награда): gives_item wpn_eagle_m2 count=default_or_computed (scripts/arhara_dialog.script:5781)

## Хабар сталкера — plot_dialog
- Источник: configs/gameplay/tasks_arhara.xml:1965.
- Локации: l02_garbage.
- Запуск через info: plot_dialog_say_start.
- Цель 0: plot_dialog_say_done: completion_condition (configs/gameplay/tasks_arhara.xml:1967)
- Цель 1: arhara_dialog.plot_dialog_say_have: completion_condition; plot_dialog_say_have: gives_on_completion (configs/gameplay/tasks_arhara.xml:1973)
- Цель 2: plot_dialog_say_done: completion_condition; svalka_plot_stalk: target_story_id (configs/gameplay/tasks_arhara.xml:1978)
- Явные предметы: pisma_stalka count=1 (scripts/arhara_dialog.script:6138); wpn_desert_eagle count=1 (scripts/arhara_dialog.script:6138)

## Ходячие мертвецы — hand_zombie
- Источник: configs/gameplay/tasks_arhara.xml:2151.
- Локации: l01_escape.
- Запуск через info: hand_started.
- Цель 0: hand_otdan: completion_condition (configs/gameplay/tasks_arhara.xml:2153)
- Цель 1: arhara_dialog.have_a_hand: completion_condition (configs/gameplay/tasks_arhara.xml:2159)
- Цель 2: hand_otdan: completion_condition; esc_akim: target_story_id (configs/gameplay/tasks_arhara.xml:2163)
- Явные предметы: part_zombie_hand count=40 (scripts/arhara_dialog.script:678)

## Хорошая сделка — ugrum_plaer
- Источник: configs/gameplay/tasks_arhara.xml:94.
- Локации: l07_military.
- Запуск через info: chaes_perexod_start.
- Цель 0: chaes_perexod_done: completion_condition (configs/gameplay/tasks_arhara.xml:96)
- Цель 1: arhara_dialog.chaes_perexod_have: completion_condition (configs/gameplay/tasks_arhara.xml:102)
- Цель 2: chaes_perexod_done: completion_condition; mil_Svoboda_zoneguard: target_story_id (configs/gameplay/tasks_arhara.xml:106)
- Явные предметы: antizombie count=1 (scripts/arhara_dialog.script:99)
- Эффекты callback (не гарантированная награда): removes_money 3000 count=default_or_computed (scripts/arhara_dialog.script:6992)

## Часы Старика — starik_zadanie
- Источник: configs/gameplay/tasks_arhara.xml:837.
- Локации: aver.
- Запуск через info: starik_zadanie_vzyt_start.
- Цель 0: starik_zadanie_vzyt_done: completion_condition (configs/gameplay/tasks_arhara.xml:839)
- Цель 1: arhara_dialog.starik_zadanie_vzyt_have: completion_condition; starik_zadanie_vzyt_have: gives_on_completion (configs/gameplay/tasks_arhara.xml:845)
- Цель 2: starik_zadanie_vzyt_done: completion_condition; land_lazaret_starik: target_story_id (configs/gameplay/tasks_arhara.xml:850)
- Явные предметы: starik_chasy count=1 (scripts/arhara_dialog.script:1507)

## Чужак — as_ubiysa
- Источник: configs/gameplay/tasks_arhara.xml:2002.
- Локации: l01_escape.
- Запуск через info: as_ubiysa_start.
- Цель 0: as_ubiysa_done: completion_condition (configs/gameplay/tasks_arhara.xml:2004)
- Цель 1: as_ubiysa_done: completion_condition (configs/gameplay/tasks_arhara.xml:2010)
- Явные предметы: shuher count=1 (scripts/arhara_dialog.script:6175)

## Чучело — land_oxot
- Источник: configs/gameplay/tasks_arhara.xml:994.
- Локации: aver.
- Запуск через info: land_oxot_nayti_start.
- Цель 0: land_oxot_nayti_done: completion_condition; land_oxot_nayti_fail: fail_condition (configs/gameplay/tasks_arhara.xml:996)
- Цель 1: controller_filin_dead: completion_condition (configs/gameplay/tasks_arhara.xml:1003)
- Цель 2: arhara_dialog.land_oxot_nayti_have: completion_condition; land_oxot_nayti_have: gives_on_completion (configs/gameplay/tasks_arhara.xml:1007)
- Цель 3: land_oxot_nayti_done: completion_condition; aver_filin: target_story_id (configs/gameplay/tasks_arhara.xml:1012)
- Явные предметы: trupak count=1 (scripts/arhara_dialog.script:1772)

## Чучело псевдопса — body_pantera
- Источник: configs/gameplay/tasks_arhara.xml:1186.
- Локации: warlab.
- Запуск через info: body_pantera_talk_start.
- Цель 0: body_pantera_talk_done: completion_condition (configs/gameplay/tasks_arhara.xml:1188)
- Цель 1: arhara_dialog.body_pantera_talk_have: completion_condition; body_pantera_talk_have: gives_on_completion (configs/gameplay/tasks_arhara.xml:1194)
- Цель 2: body_pantera_talk_done: completion_condition; bodi_pantera1: target_story_id (configs/gameplay/tasks_arhara.xml:1199)
- Явные предметы: chuchelo_body count=1 (scripts/arhara_dialog.script:2066)

## Штаб карателей — village_shtab
- Источник: configs/gameplay/tasks_arhara.xml:1366.
- Локации: lost_village.
- Запуск через info: village_shtab_start.
- Цель 0: village_shtab_done: completion_condition (configs/gameplay/tasks_arhara.xml:1368)
- Цель 1: village_shtab_done: completion_condition; kolmogor: target_story_id (configs/gameplay/tasks_arhara.xml:1374)

## Штурм Военной Лаборатории — vitamin_reyd
- Источник: configs/gameplay/tasks_arhara.xml:1115.
- Локации: l07_military, warlab.
- Запуск через info: vitamin_reyd_zadan_start.
- Цель 0: vitamin_reyd_zadan_done: completion_condition (configs/gameplay/tasks_arhara.xml:1117)
- Цель 1: vitamin_reyd_zadan_have: completion_condition (configs/gameplay/tasks_arhara.xml:1123)
- Цель 2: vitamin_reyd_zadan_done: completion_condition; warlab_vitamin: target_story_id (configs/gameplay/tasks_arhara.xml:1127)

## Экологическая проблема — sahar_ekolog
- Источник: configs/gameplay/tasks_arhara.xml:492.
- Локации: l08_yantar.
- Запуск через info: sahar_info_start.
- Цель 0: sahar_info_done: completion_condition (configs/gameplay/tasks_arhara.xml:494)
- Цель 1: stupid_ecolog_telefon: completion_condition (configs/gameplay/tasks_arhara.xml:500)
- Цель 2: arhara_dialog.sahar_info_have: completion_condition (configs/gameplay/tasks_arhara.xml:504)
- Цель 3: sahar_info_done: completion_condition; yan_general_ecolog: target_story_id (configs/gameplay/tasks_arhara.xml:508)
- Явные предметы: telefon count=1 (scripts/arhara_dialog.script:609)

## Ящик с оружием — otshelnik_yzik
- Источник: configs/gameplay/tasks_arhara.xml:767.
- Локации: aver.
- Запуск через info: otshelnik_yzik_nayti_start.
- Цель 0: otshelnik_yzik_nayti_done: completion_condition (configs/gameplay/tasks_arhara.xml:769)
- Цель 1: arhara_dialog.otshelnik_yzik_nayti_have: completion_condition; otshelnik_yzik_nayti_have: gives_on_completion (configs/gameplay/tasks_arhara.xml:775)
- Цель 2: otshelnik_yzik_nayti_done: completion_condition; otshelnik: target_story_id (configs/gameplay/tasks_arhara.xml:780)
- Явные предметы: box_with_weapon count=1 (scripts/arhara_dialog.script:1392)
- Эффекты callback (не гарантированная награда): gives_item parcel count=default_or_computed (scripts/arhara_dialog.script:1387)

