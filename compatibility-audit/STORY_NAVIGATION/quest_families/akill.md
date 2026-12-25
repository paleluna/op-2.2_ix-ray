# Ветка tasks_akill

Файл активной регистрации. Принадлежность ветке не означает обязательность, порядок или достижимость. Для каждого задания — исходный ID, info-start, objective и явные item/callback effects.

## "Бейлиз" — hamster_kuznec8
- Источник: configs/gameplay/tasks_akill.xml:423.
- Локации: l01_escape, l05_bar.
- Запуск через info: hamster_kuznec8_start.
- Цель 0: taynik_kuznec: completion_condition (configs/gameplay/tasks_akill.xml:425)
- Цель 1: liker_sidor: completion_condition; Escape_Trader: target_story_id (configs/gameplay/tasks_akill.xml:431)
- Цель 2: liker_barmen: completion_condition; bar_Barman: target_story_id (configs/gameplay/tasks_akill.xml:437)
- Цель 3: hamster_kuznec8.hamster_kuznec8_have: completion_condition (configs/gameplay/tasks_akill.xml:443)
- Цель 4: taynik_kuznec: completion_condition; esc_kuznetsov: target_story_id (configs/gameplay/tasks_akill.xml:447)
- Явные предметы: liker_baileys count=10 (scripts/akill/hamster_kuznec8.script:13)

## "Глаза ворона" — voron_eyes
- Источник: configs/gameplay/tasks_akill.xml:2090.
- Локации: l01_escape.
- Запуск через info: voron_eyes_start.
- Цель 0: voron_kostya_done: completion_condition (configs/gameplay/tasks_akill.xml:2092)
- Цель 1: voron_eyes.voron_eyes_have: completion_condition (configs/gameplay/tasks_akill.xml:2098)
- Цель 2: voron_eyes_done: completion_condition; esc_akim: target_story_id (configs/gameplay/tasks_akill.xml:2102)
- Цель 3: voron_kostya_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_akill.xml:2108)
- Явные предметы: af_eye_voron count=3 (scripts/akill/voron_eyes.script:12)
- Эффекты callback (не гарантированная награда): removes_item af_eye_voron count=3 (scripts/akill/voron_eyes.script:9)

## "Гуманный" способ — ohota_himera
- Источник: configs/gameplay/tasks_akill.xml:1873.
- Локации: l11_pripyat.
- Запуск через info: ohota_himera_start.
- Цель 0: ohota_himera_done: completion_condition; ohota_himera_fail: fail_condition (configs/gameplay/tasks_akill.xml:1875)
- Цель 1: ohota_himera_have: completion_condition (configs/gameplay/tasks_akill.xml:1882)
- Цель 2: ohota_himera_done: completion_condition; Doktor: target_story_id (configs/gameplay/tasks_akill.xml:1886)

## "Подарок" Оружейника — chertez_podarok
- Источник: configs/gameplay/tasks_akill.xml:4103.
- Локации: не подтверждено.
- Запуск через info: chertez_podarok_start.
- Цель 0: chertez_podarok_have: completion_condition (configs/gameplay/tasks_akill.xml:4105)
- Цель 1: chertez_dimak.chertez_podarok_have: completion_condition; chertez_podarok_have: gives_on_completion (configs/gameplay/tasks_akill.xml:4111)
- Явные предметы: chertez_aug count=1 (scripts/akill/chertez_dimak.script:40)
- Эффекты callback (не гарантированная награда): removes_money 10000 count=default_or_computed (scripts/akill/chertez_dimak.script:48); removes_money 40000 count=default_or_computed (scripts/akill/chertez_dimak.script:51); gives_item device_pda_npc count=1 (scripts/akill/chertez_dimak.script:35)

## "Поцелуй" фантома — taynik_phantom
- Источник: configs/gameplay/tasks_akill.xml:1435.
- Локации: не подтверждено.
- Запуск через info: taynik_phantom_start.
- Цель 0: taynik_phantom_have: completion_condition (configs/gameplay/tasks_akill.xml:1437)
- Цель 1: akill_vision_have: completion_condition (configs/gameplay/tasks_akill.xml:1443)
- Цель 2: taynik_phantom.taynik_phantom_have: completion_condition; taynik_phantom_have: gives_on_completion (configs/gameplay/tasks_akill.xml:1447)
- Явные предметы: flash_phantom count=1 (scripts/akill/taynik_phantom.script:36)

## "Привет" от Сидоровича — privet_leshyi
- Источник: configs/gameplay/tasks_akill.xml:1170.
- Локации: l01_escape.
- Запуск через info: privet_leshyi_start.
- Цель 0: privet_leshyi_done: completion_condition (configs/gameplay/tasks_akill.xml:1172)
- Цель 1: docent_art_done: completion_condition (configs/gameplay/tasks_akill.xml:1178)
- Цель 2: privet_leshyi.privet_leshyi_have: completion_condition (configs/gameplay/tasks_akill.xml:1182)
- Цель 3: privet_leshyi.privet_leshyi_dead: completion_condition (configs/gameplay/tasks_akill.xml:1186)
- Цель 4: privet_leshyi.doc_x7_have: completion_condition (configs/gameplay/tasks_akill.xml:1190)
- Цель 5: privet_leshyi_done: completion_condition; Escape_Trader: target_story_id (configs/gameplay/tasks_akill.xml:1194)
- Явные предметы: doc_x7 count=1 (scripts/akill/privet_leshyi.script:50); leshyi_zapiska count=1 (scripts/akill/privet_leshyi.script:10)

## "Страшная" месть — messer_kaban
- Источник: configs/gameplay/tasks_akill.xml:4449.
- Локации: l04_darkvalley.
- Запуск через info: messer_kaban_start.
- Цель 0: messer_kaban_done: completion_condition; messer_kaban_fail: fail_condition (configs/gameplay/tasks_akill.xml:4451)
- Цель 1: messer_kaban_have: completion_condition (configs/gameplay/tasks_akill.xml:4458)
- Цель 2: messer_kaban_done: completion_condition; val_sos_stalker: target_story_id (configs/gameplay/tasks_akill.xml:4462)

## "Чёрный" копатель — taynik_bandit_td
- Источник: configs/gameplay/tasks_akill.xml:872.
- Локации: l04_darkvalley.
- Запуск через info: taynik_gila_done.
- Цель 0: taynik_gila.taynik_bandit_td_have: completion_condition (configs/gameplay/tasks_akill.xml:874)
- Цель 1: taynik_gila.taynik_bandit_td_have: completion_condition (configs/gameplay/tasks_akill.xml:880)
- Явные предметы: metall_detector count=1 (scripts/akill/taynik_gila.script:3); rukzak_kopatel count=default_or_computed (scripts/akill/taynik_gila.script:117)
- Эффекты callback (не гарантированная награда): gives_item ammo_7.92x57_ap count=1 (scripts/akill/taynik_gila.script:62); gives_item ammo_7.92x57_fmj count=1 (scripts/akill/taynik_gila.script:61); gives_item ammo_9x21_10 count=1 (scripts/akill/taynik_gila.script:64); gives_item ammo_9x21_11 count=1 (scripts/akill/taynik_gila.script:63); gives_item wpn_pp2000 count=1 (scripts/akill/taynik_gila.script:60); removes_item metall_detector count=1 (scripts/akill/taynik_gila.script:57)

## Автоугонщик — ratcatcher_gta
- Источник: configs/gameplay/tasks_akill.xml:5773.
- Локации: l03_agroprom.
- Запуск через info: ratcatcher_gta_start.
- Цель 0: ratcatcher_gta_done: completion_condition (configs/gameplay/tasks_akill.xml:5775)
- Цель 1: ratcatcher_gta_have: completion_condition (configs/gameplay/tasks_akill.xml:5781)
- Цель 2: ratcatcher_gta.key_have: completion_condition (configs/gameplay/tasks_akill.xml:5785)
- Цель 3: ratcatcher_gta.skat_have: completion_condition (configs/gameplay/tasks_akill.xml:5789)
- Цель 4: ratcatcher_gta.propusk_have: completion_condition (configs/gameplay/tasks_akill.xml:5793)
- Цель 5: ratcatcher_gta.kanistra_have: completion_condition (configs/gameplay/tasks_akill.xml:5797)
- Цель 6: ratcatcher_gta.kanistra_used: completion_condition; ratcatcher_gta_kanistra_use: gives_on_completion (configs/gameplay/tasks_akill.xml:5801)
- Цель 7: ratcatcher_gta_peregon: completion_condition (configs/gameplay/tasks_akill.xml:5806)
- Цель 8: ratcatcher_gta_done: completion_condition; agr_ratcatcher: target_story_id (configs/gameplay/tasks_akill.xml:5810)
- Явные предметы: amk_kanistra count=2 (scripts/akill/ratcatcher_gta.script:34); zaz_key count=default_or_computed (scripts/akill/ratcatcher_gta.script:25); ratcatcher_propusk count=1 (scripts/akill/ratcatcher_gta.script:31); military_outfit count=1 (scripts/akill/ratcatcher_gta.script:28); militaryspec_outfit count=1 (scripts/akill/ratcatcher_gta.script:28)

## Адрес Оружейника — adres_chertez
- Источник: configs/gameplay/tasks_akill.xml:504.
- Локации: l05_bar, marsh.
- Запуск через info: adres_chertez_start.
- Цель 0: adres_chertez_done: completion_condition (configs/gameplay/tasks_akill.xml:506)
- Цель 1: ohota_biblik_done: completion_condition; dyak: target_story_id (configs/gameplay/tasks_akill.xml:512)
- Цель 2: adres_chertez_done: completion_condition; bar_bar_osvedomitel: target_story_id (configs/gameplay/tasks_akill.xml:518)

## Аннигиляция — dragunov_koleso
- Источник: configs/gameplay/tasks_akill.xml:1025.
- Локации: не подтверждено.
- Запуск через info: dragunov_koleso_start.
- Цель 0: dragunov_koleso_done: completion_condition (configs/gameplay/tasks_akill.xml:1027)
- Цель 1: dragunov_koleso.check_less: completion_condition; dragunov_koleso_have: gives_on_completion (configs/gameplay/tasks_akill.xml:1033)
- Цель 2: dragunov_koleso_done: completion_condition; dragunof_npc: target_story_id (configs/gameplay/tasks_akill.xml:1038)

## Аномальные гранаты — anomaly_grenade
- Источник: configs/gameplay/tasks_akill.xml:2687.
- Локации: l03_agroprom.
- Запуск через info: anomaly_grenade_start.
- Цель 0: anomaly_grenade_done: completion_condition (configs/gameplay/tasks_akill.xml:2689)
- Цель 1: anomaly_grenade.anomaly_grenade_have: completion_condition (configs/gameplay/tasks_akill.xml:2695)
- Цель 2: anomaly_grenade_done: completion_condition; agro_adrenalin: target_story_id (configs/gameplay/tasks_akill.xml:2699)
- Явные предметы: chertez_grenade count=default_or_computed (scripts/akill/anomaly_grenade.script:61)
- Эффекты callback (не гарантированная награда): gives_item ammo_12.7x108 count=4 (scripts/akill/anomaly_grenade.script:3)

## Апгрейд гравикостюма — new_gravikostum
- Источник: configs/gameplay/tasks_akill.xml:774.
- Локации: marsh.
- Запуск через info: new_gravikostum_start.
- Цель 0: new_gravikostum_done: completion_condition (configs/gameplay/tasks_akill.xml:776)
- Цель 1: new_gravikostum.new_gravikostum_have: completion_condition (configs/gameplay/tasks_akill.xml:782)
- Цель 2: new_gravikostum_est: completion_condition; marsh_remont: target_story_id (configs/gameplay/tasks_akill.xml:786)
- Цель 3: new_gravikostum_done: completion_condition; marsh_remont: target_story_id (configs/gameplay/tasks_akill.xml:792)
- Явные предметы: chertez_gravik count=default_or_computed (scripts/akill/new_gravikostum.script:30)

## Армейские инструменты — dolgovazyi_voen2
- Источник: configs/gameplay/tasks_akill.xml:477.
- Локации: l05_bar.
- Запуск через info: dolgovazyi_voen2_start.
- Цель 0: dolgovazyi_voen2_done: completion_condition (configs/gameplay/tasks_akill.xml:479)
- Цель 1: plichko_toolkit: completion_condition; bar_dolg_guard_commander: target_story_id (configs/gameplay/tasks_akill.xml:485)
- Цель 2: dolgovazyi_toolkit.dolgovazyi_voen2_have: completion_condition (configs/gameplay/tasks_akill.xml:491)
- Цель 3: dolgovazyi_voen2_done: completion_condition; dolgovazyi: target_story_id (configs/gameplay/tasks_akill.xml:495)
- Явные предметы: voen2_toolkit count=1 (scripts/akill/dolgovazyi_toolkit.script:42)

## Безопасный маршрут — volna_burbon
- Источник: configs/gameplay/tasks_akill.xml:5840.
- Локации: l11_pripyat.
- Запуск через info: volna_burbon_start.
- Цель 0: volna_burbon_done: completion_condition (configs/gameplay/tasks_akill.xml:5842)
- Цель 1: volna_burbon.volna_burbon_have: completion_condition (configs/gameplay/tasks_akill.xml:5848)
- Цель 2: volna_burbon_done: completion_condition; pri_burbon: target_story_id (configs/gameplay/tasks_akill.xml:5852)
- Эффекты callback (не гарантированная награда): gives_item fosfor_light count=23 (scripts/akill/volna_burbon.script:3)

## Бешеные псы — ohota_psevdodogs
- Источник: configs/gameplay/tasks_akill.xml:151.
- Локации: l02_garbage.
- Запуск через info: ohota_psevdodogs_start.
- Цель 0: ohota_psevdodogs_done: completion_condition (configs/gameplay/tasks_akill.xml:153)
- Цель 1: voron_dogs.voron_dogs_have: completion_condition (configs/gameplay/tasks_akill.xml:159)
- Цель 2: ohota_psevdodogs_done: completion_condition; amk_vitek_voron: target_story_id (configs/gameplay/tasks_akill.xml:163)

## Бинокль Кэпа — binocle_kep
- Источник: configs/gameplay/tasks_akill.xml:2117.
- Локации: l07_military.
- Запуск через info: binocle_kep_start.
- Цель 0: binocle_kep_done: completion_condition (configs/gameplay/tasks_akill.xml:2119)
- Цель 1: binocle_kep.binocle_kep_have: completion_condition (configs/gameplay/tasks_akill.xml:2125)
- Цель 2: binocle_kep_done: completion_condition; Mil_Kap: target_story_id (configs/gameplay/tasks_akill.xml:2129)
- Явные предметы: kep_binocular count=1 (scripts/akill/binocle_kep.script:17)

## Близкий контакт — ohota_burer
- Источник: configs/gameplay/tasks_akill.xml:957.
- Локации: generators, l10_radar.
- Запуск через info: ohota_burer_start.
- Цель 0: ohota_burer_done: completion_condition; ohota_burer_fail: fail_condition (configs/gameplay/tasks_akill.xml:959)
- Цель 1: ohota_burer.ohota_burer_have: completion_condition (configs/gameplay/tasks_akill.xml:966)
- Цель 2: ohota_burer.ohota_burer_pda_have: completion_condition (configs/gameplay/tasks_akill.xml:970)
- Цель 3: ohota_burer_done: completion_condition; new_prizrak: target_story_id (configs/gameplay/tasks_akill.xml:974)
- Явные предметы: af_sandstown count=default_or_computed (scripts/akill/ohota_burer.script:11); burer_pda count=default_or_computed (scripts/akill/ohota_burer.script:14)

## Блокпост на Болотах — marsh_blokpost
- Источник: configs/gameplay/tasks_akill.xml:737.
- Локации: marsh.
- Запуск через info: sviblov_ugroza_done.
- Цель 0: marsh_blokpost_have: completion_condition (configs/gameplay/tasks_akill.xml:739)
- Цель 1: sviblov_ugroza.marsh_blokpost_have: completion_condition; marsh_blokpost_have: gives_on_completion (configs/gameplay/tasks_akill.xml:745)
- Явные предметы: major_navigator count=1 (scripts/akill/sviblov_ugroza.script:38); secret_prikaz2 count=1 (scripts/akill/sviblov_ugroza.script:38); major_navigator count=default_or_computed (scripts/akill/sviblov_ugroza.script:11); secret_prikaz1 count=default_or_computed (scripts/akill/sviblov_ugroza.script:11)
- Эффекты callback (не гарантированная награда): gives_item ammo_7.62x51_ap count=1 (scripts/akill/sviblov_ugroza.script:17); gives_item ammo_7.62x51_fmj count=2 (scripts/akill/sviblov_ugroza.script:16); removes_item major_navigator count=1 (scripts/akill/sviblov_ugroza.script:15); removes_item secret_prikaz1 count=1 (scripts/akill/sviblov_ugroza.script:14)

## Брошенный БТР — dolg_btr
- Источник: configs/gameplay/tasks_akill.xml:5441.
- Локации: l05_bar.
- Запуск через info: dolg_btr_start.
- Цель 0: dolg_btr_done: completion_condition (configs/gameplay/tasks_akill.xml:5443)
- Цель 1: dolg_btr_gps: completion_condition (configs/gameplay/tasks_akill.xml:5449)
- Цель 2: dolg_btr_done: completion_condition; bar_dolg_general_voronin: target_story_id (configs/gameplay/tasks_akill.xml:5453)

## В западне — mercenary_zapadny
- Источник: configs/gameplay/tasks_akill.xml:1673.
- Локации: не подтверждено.
- Запуск через info: mercenary_zapadny_start.
- Цель 0: mercenary_zapadny_done: completion_condition (configs/gameplay/tasks_akill.xml:1675)
- Цель 1: mercenary_zapadny.mercenary_zapadny_have: completion_condition (configs/gameplay/tasks_akill.xml:1681)
- Цель 2: mercenary_zapadny_done: completion_condition; akill_npc: target_story_id (configs/gameplay/tasks_akill.xml:1685)
- Эффекты callback (не гарантированная награда): gives_item grenade_f1_double count=2 (scripts/akill/mercenary_zapadny.script:5); gives_item quest_mina count=6 (scripts/akill/mercenary_zapadny.script:4)

## В обличье зверя — venom_dream
- Источник: configs/gameplay/tasks_akill.xml:4834.
- Локации: marsh.
- Запуск через info: venom_dream_start.
- Цель 0: venom_dream_done: completion_condition (configs/gameplay/tasks_akill.xml:4836)
- Цель 1: venom_dream_have: completion_condition (configs/gameplay/tasks_akill.xml:4842)
- Цель 2: venom_dream_done: completion_condition; kalmyak: target_story_id (configs/gameplay/tasks_akill.xml:4846)
- Явные предметы: flower_ameliya count=1 (scripts/akill/grom_poison.script:83); part_winger_liver count=5 (scripts/akill/grom_poison.script:83)
- Эффекты callback (не гарантированная награда): gives_item flower_ameliya count=1 (scripts/akill/grom_poison.script:87); removes_item part_winger_liver count=5 (scripts/akill/grom_poison.script:86); gives_item kalmyk_poison count=default_or_computed (scripts/akill/venom_dream.script:3)

## В плену — volna_plen
- Источник: configs/gameplay/tasks_akill.xml:2902.
- Локации: l07_military.
- Запуск через info: scryaga_dok.
- Цель 0: novikov_stop: completion_condition (configs/gameplay/tasks_akill.xml:2904)
- Цель 1: volna_plen_start: completion_condition (configs/gameplay/tasks_akill.xml:2910)
- Цель 2: skryga_taina.skryga_taina_have: completion_condition (configs/gameplay/tasks_akill.xml:2914)
- Цель 3: novikov_stop: completion_condition (configs/gameplay/tasks_akill.xml:2918)
- Явные предметы: psyhodelin count=default_or_computed (scripts/akill/skryga_taina.script:55)

## В тылу врага — marsh_razvedchik
- Источник: configs/gameplay/tasks_akill.xml:753.
- Локации: marsh.
- Запуск через info: marsh_razvedchik_start.
- Цель 0: marsh_razvedchik_done: completion_condition (configs/gameplay/tasks_akill.xml:755)
- Цель 1: sviblov_ugroza.marsh_razvedchik_have: completion_condition (configs/gameplay/tasks_akill.xml:761)
- Цель 2: marsh_razvedchik_done: completion_condition; clear_scy_leader: target_story_id (configs/gameplay/tasks_akill.xml:765)

## Взлом сейфа — hamster_kuznec3
- Источник: configs/gameplay/tasks_akill.xml:304.
- Локации: l01_escape.
- Запуск через info: hamster_kuznec3_start.
- Цель 0: hamster_kuznec3_done: completion_condition (configs/gameplay/tasks_akill.xml:306)
- Цель 1: hamster_kuznec3_spawn: completion_condition (configs/gameplay/tasks_akill.xml:312)
- Цель 2: hamster_kuznec3_code: completion_condition (configs/gameplay/tasks_akill.xml:316)
- Цель 3: hamster_kuznec3.hamster_kuznec3_have: completion_condition; hamster_kuznec3_have: gives_on_completion (configs/gameplay/tasks_akill.xml:320)
- Цель 4: hamster_kuznec3_done: completion_condition; esc_kuznetsov: target_story_id (configs/gameplay/tasks_akill.xml:325)
- Явные предметы: kuznec_seif_docs count=default_or_computed (scripts/akill/hamster_kuznec3.script:18)

## Видеомагнитофон — dimak_video
- Источник: configs/gameplay/tasks_akill.xml:4142.
- Локации: limansk.
- Запуск через info: dimak_video_start.
- Цель 0: dimak_video_done: completion_condition (configs/gameplay/tasks_akill.xml:4144)
- Цель 1: borman_turret_done: completion_condition; borman: target_story_id (configs/gameplay/tasks_akill.xml:4150)
- Цель 2: borman_turret.dimak_video_have: completion_condition (configs/gameplay/tasks_akill.xml:4156)
- Цель 3: dimak_video_done: completion_condition; pri_dimak: target_story_id (configs/gameplay/tasks_akill.xml:4160)
- Явные предметы: vidik count=1 (scripts/akill/borman_turret.script:3)

## Внезапное нападение — volna_voronin
- Источник: configs/gameplay/tasks_akill.xml:2823.
- Локации: l05_bar.
- Запуск через info: volna_voronin.
- Цель 0: volna_diversya_start: completion_condition (configs/gameplay/tasks_akill.xml:2825)
- Цель 1: volna_voronin.volna_voronin_have: completion_condition (configs/gameplay/tasks_akill.xml:2831)
- Цель 2: volna_diversya_start: completion_condition; bar_dolg_general_voronin: target_story_id (configs/gameplay/tasks_akill.xml:2835)
- Явные предметы: diversya_detonator count=5 (scripts/akill/volna_voronin.script:37); diversya_pda count=1 (scripts/akill/volna_voronin.script:37)

## Водитель со стажем — volna_arhara
- Источник: configs/gameplay/tasks_akill.xml:4684.
- Локации: zaton.
- Запуск через info: volna_arhara_start.
- Цель 0: volna_arhara_done: completion_condition (configs/gameplay/tasks_akill.xml:4686)
- Цель 1: volna_arhara_done: completion_condition (configs/gameplay/tasks_akill.xml:4692)

## Волна: День второй — volna_day2
- Источник: configs/gameplay/tasks_akill.xml:3329.
- Локации: не подтверждено.
- Запуск через info: volna_day2_start.
- Цель 0: volna_day2_done: completion_condition (configs/gameplay/tasks_akill.xml:3331)
- Цель 1: volna_day2.volna_day2_have: completion_condition; volna_day2_have: gives_on_completion (configs/gameplay/tasks_akill.xml:3337)
- Цель 2: volna_day2_done: completion_condition; kogot_volna: target_story_id (configs/gameplay/tasks_akill.xml:3342)

## Волна: День первый — volna_day1
- Источник: configs/gameplay/tasks_akill.xml:3307.
- Локации: не подтверждено.
- Запуск через info: volna_day1_start.
- Цель 0: volna_day1_done: completion_condition (configs/gameplay/tasks_akill.xml:3309)
- Цель 1: volna_day1.volna_day1_have: completion_condition; volna_day1_have: gives_on_completion (configs/gameplay/tasks_akill.xml:3315)
- Цель 2: volna_day1_done: completion_condition; noi_npc: target_story_id (configs/gameplay/tasks_akill.xml:3320)

## Волна: День третий — volna_day3
- Источник: configs/gameplay/tasks_akill.xml:3376.
- Локации: не подтверждено.
- Запуск через info: volna_day3_start.
- Цель 0: volna_day3_done: completion_condition (configs/gameplay/tasks_akill.xml:3378)
- Цель 1: volna_day3.volna_day3_have: completion_condition; volna_day3_have: gives_on_completion (configs/gameplay/tasks_akill.xml:3384)
- Цель 2: volna_day3_done: completion_condition; fenix_volna: target_story_id (configs/gameplay/tasks_akill.xml:3389)

## Волна: Последняя битва — volna_day4
- Источник: configs/gameplay/tasks_akill.xml:3398.
- Локации: не подтверждено.
- Запуск через info: volna_day4_start.
- Цель 0: volna_day4_done: completion_condition (configs/gameplay/tasks_akill.xml:3400)
- Цель 1: ohota_mutant1_dead: completion_condition (configs/gameplay/tasks_akill.xml:3406)
- Цель 2: ohota_mutant2_dead: completion_condition (configs/gameplay/tasks_akill.xml:3410)
- Цель 3: volna_day4.volna_day4_have: completion_condition; volna_day4_have: gives_on_completion (configs/gameplay/tasks_akill.xml:3414)
- Цель 4: volna_day4_filatov: completion_condition (configs/gameplay/tasks_akill.xml:3419)
- Цель 5: volna_day4_done: completion_condition; noi_npc: target_story_id (configs/gameplay/tasks_akill.xml:3423)

## Волчье логово — ohota_wolf
- Источник: configs/gameplay/tasks_akill.xml:1780.
- Локации: не подтверждено.
- Запуск через info: ohota_wolf_start.
- Цель 0: ohota_wolf_done: completion_condition (configs/gameplay/tasks_akill.xml:1782)
- Цель 1: keis_oruzeinik.ohota_wolf_have: completion_condition (configs/gameplay/tasks_akill.xml:1788)
- Цель 2: foto_ohota_white_wolf: completion_condition (configs/gameplay/tasks_akill.xml:1792)
- Цель 3: ohota_wolf_done: completion_condition; aaz_upi: target_story_id (configs/gameplay/tasks_akill.xml:1796)

## Вынужденная мера — mera_kogot
- Источник: configs/gameplay/tasks_akill.xml:2236.
- Локации: l05_bar.
- Запуск через info: mera_kogot_start.
- Цель 0: mera_kogot_done: completion_condition (configs/gameplay/tasks_akill.xml:2238)
- Цель 1: mera_kogot_have: completion_condition; akill_npc: target_story_id (configs/gameplay/tasks_akill.xml:2244)
- Цель 2: hlist_zombied_dead: completion_condition (configs/gameplay/tasks_akill.xml:2250)
- Цель 3: mera_kogot_headshot: completion_condition (configs/gameplay/tasks_akill.xml:2254)
- Цель 4: mera_kogot_done: completion_condition; bar_arena_locator: target_story_id (configs/gameplay/tasks_akill.xml:2258)

## Газовая атака — ohota_suker
- Источник: configs/gameplay/tasks_akill.xml:2545.
- Локации: l08_yantar.
- Запуск через info: ohota_suker_start.
- Цель 0: ohota_suker_done: completion_condition (configs/gameplay/tasks_akill.xml:2547)
- Цель 1: ohota_suker.ohota_suker_have: completion_condition (configs/gameplay/tasks_akill.xml:2553)
- Цель 2: ohota_suker_have1: completion_condition (configs/gameplay/tasks_akill.xml:2557)
- Цель 3: ohota_suker_have2: completion_condition (configs/gameplay/tasks_akill.xml:2561)
- Цель 4: ohota_suker_have3: completion_condition (configs/gameplay/tasks_akill.xml:2565)
- Цель 5: ohota_suker_end: completion_condition (configs/gameplay/tasks_akill.xml:2569)
- Цель 6: ohota_suker_done: completion_condition; yan_general_ecolog: target_story_id (configs/gameplay/tasks_akill.xml:2573)
- Явные предметы: poison_gaz_ballon count=3 (scripts/akill/ohota_suker.script:27)

## Гаусс-установка — volna_foto
- Источник: configs/gameplay/tasks_akill.xml:3030.
- Локации: l05_bar.
- Запуск через info: volna_foto_start.
- Цель 0: volna_foto_done: completion_condition (configs/gameplay/tasks_akill.xml:3032)
- Цель 1: volna_foto_gauss1: completion_condition; volna_foto_gauss2: completion_condition; volna_foto_gauss3: completion_condition; volna_foto_gauss4: completion_condition (configs/gameplay/tasks_akill.xml:3038)
- Цель 2: volna_foto_done: completion_condition; dolgovazyi: target_story_id (configs/gameplay/tasks_akill.xml:3045)

## Генераторы помех — doctor_pomehi
- Источник: configs/gameplay/tasks_akill.xml:2708.
- Локации: l11_pripyat.
- Запуск через info: doctor_pomehi_start.
- Цель 0: doctor_pomehi_done: completion_condition (configs/gameplay/tasks_akill.xml:2710)
- Цель 1: doctor_pomehi_have: completion_condition (configs/gameplay/tasks_akill.xml:2716)
- Цель 2: doctor_pomehi_done: completion_condition; Doktor: target_story_id (configs/gameplay/tasks_akill.xml:2720)

## Гладиатор — arny_gladiator
- Источник: configs/gameplay/tasks_akill.xml:5556.
- Локации: l05_bar.
- Запуск через info: arny_gladiator_start.
- Цель 0: arny_gladiator_done: completion_condition (configs/gameplay/tasks_akill.xml:5558)
- Цель 1: arny_gladiator.arny_gladiator_have1: completion_condition (configs/gameplay/tasks_akill.xml:5564)
- Цель 10: arny_gladiator.arny_gladiator_have5_check: completion_condition (configs/gameplay/tasks_akill.xml:5600)
- Цель 11: arny_gladiator.arny_gladiator_have6: completion_condition (configs/gameplay/tasks_akill.xml:5604)
- Цель 12: arny_gladiator.arny_gladiator_have6_check: completion_condition (configs/gameplay/tasks_akill.xml:5608)
- Цель 13: arny_gladiator_done: completion_condition; bar_arena_locator: target_story_id (configs/gameplay/tasks_akill.xml:5612)
- Цель 2: arny_gladiator.arny_gladiator_have1_check: completion_condition (configs/gameplay/tasks_akill.xml:5568)
- Цель 3: arny_gladiator.arny_gladiator_have2: completion_condition (configs/gameplay/tasks_akill.xml:5572)
- Цель 4: arny_gladiator.arny_gladiator_have2_check: completion_condition (configs/gameplay/tasks_akill.xml:5576)
- Цель 5: arny_gladiator.arny_gladiator_have3: completion_condition (configs/gameplay/tasks_akill.xml:5580)
- Цель 6: arny_gladiator.arny_gladiator_have3_check: completion_condition (configs/gameplay/tasks_akill.xml:5584)
- Цель 7: arny_gladiator.arny_gladiator_have4: completion_condition (configs/gameplay/tasks_akill.xml:5588)
- Цель 8: arny_gladiator.arny_gladiator_have4_check: completion_condition (configs/gameplay/tasks_akill.xml:5592)
- Цель 9: arny_gladiator.arny_gladiator_have5: completion_condition (configs/gameplay/tasks_akill.xml:5596)
- Явные предметы: headphones_peltor count=1 (scripts/akill/arny_gladiator.script:84); headphones_razor count=1 (scripts/akill/arny_gladiator.script:84); headphones_comtac count=1 (scripts/akill/arny_gladiator.script:128); headphones_razor count=1 (scripts/akill/arny_gladiator.script:128); headphones_comtac count=1 (scripts/akill/arny_gladiator.script:172); headphones_sordin count=1 (scripts/akill/arny_gladiator.script:172); headphones_sordin count=1 (scripts/akill/arny_gladiator.script:216); headphones_xcel count=1 (scripts/akill/arny_gladiator.script:216); headphones_opsmen count=1 (scripts/akill/arny_gladiator.script:264); headphones_xcel count=1 (scripts/akill/arny_gladiator.script:264); headphones_opsmen count=1 (scripts/akill/arny_gladiator.script:312); headphones_peltor count=1 (scripts/akill/arny_gladiator.script:312)

## Гостинцы для Дружка — drug_food
- Источник: configs/gameplay/tasks_akill.xml:1314.
- Локации: l04_darkvalley.
- Запуск через info: drug_food_start.
- Цель 0: drug_food_done: completion_condition (configs/gameplay/tasks_akill.xml:1316)
- Цель 1: drug_food.drug_food_have: completion_condition (configs/gameplay/tasks_akill.xml:1322)
- Цель 2: drug_food_done: completion_condition; val_escort_captive: target_story_id (configs/gameplay/tasks_akill.xml:1326)
- Явные предметы: part_flesh_meat count=6 (scripts/akill/drug_food.script:21)

## Дальний выстрел — long_shot
- Источник: configs/gameplay/tasks_akill.xml:5346.
- Локации: l05_bar.
- Запуск через info: long_shot_start.
- Цель 0: long_shot_done: completion_condition (configs/gameplay/tasks_akill.xml:5348)
- Цель 1: long_shot.long_shot_have: completion_condition (configs/gameplay/tasks_akill.xml:5354)
- Цель 2: long_shot_done: completion_condition; bar_Barman: target_story_id (configs/gameplay/tasks_akill.xml:5358)

## Датчики обнаружения — detection_sensor
- Источник: configs/gameplay/tasks_akill.xml:5063.
- Локации: l56_rostok_factory.
- Запуск через info: detection_sensor_start.
- Цель 0: detection_sensor_done: completion_condition (configs/gameplay/tasks_akill.xml:5065)
- Цель 1: detection_sensor_have: completion_condition (configs/gameplay/tasks_akill.xml:5071)
- Цель 2: detection_sensor_done: completion_condition; rosf_docent_zagorsky: target_story_id (configs/gameplay/tasks_akill.xml:5075)

## Детектор движения — moving_detector
- Источник: configs/gameplay/tasks_akill.xml:2582.
- Локации: l08_yantar.
- Запуск через info: ohota_suker_done.
- Цель 0: moving_detector_spawn: completion_condition (configs/gameplay/tasks_akill.xml:2584)
- Цель 1: moving_detector_spawn: completion_condition (configs/gameplay/tasks_akill.xml:2590)
- Эффекты callback (не гарантированная награда): gives_item moving_detector count=default_or_computed (scripts/akill/ohota_suker.script:58)

## Дешифровка КПК — docent_art
- Источник: configs/gameplay/tasks_akill.xml:1203.
- Локации: l05_bar.
- Запуск через info: docent_art_start.
- Цель 0: docent_art_done: completion_condition (configs/gameplay/tasks_akill.xml:1205)
- Цель 1: docent_silence.docent_art_have: completion_condition (configs/gameplay/tasks_akill.xml:1211)
- Цель 2: docent_art_done: completion_condition; bar_docent: target_story_id (configs/gameplay/tasks_akill.xml:1215)
- Явные предметы: deshifrator count=1 (scripts/akill/docent_silence.script:44); device_pda_npc count=30 (scripts/akill/docent_silence.script:44)

## Добытый трофей — lukash_counter
- Источник: configs/gameplay/tasks_akill.xml:983.
- Локации: l07_military.
- Запуск через info: lukash_counter_start.
- Цель 0: lukash_counter_done: completion_condition (configs/gameplay/tasks_akill.xml:985)
- Цель 1: lukash_counter.lukash_counter_have: completion_condition (configs/gameplay/tasks_akill.xml:991)
- Цель 2: lukash_counter_done: completion_condition; mil_Svoboda_leader: target_story_id (configs/gameplay/tasks_akill.xml:995)
- Явные предметы: army_counter count=50 (scripts/akill/lukash_counter.script:3)

## Доводы Ноя — noi_dovod
- Источник: configs/gameplay/tasks_akill.xml:2353.
- Локации: не подтверждено.
- Запуск через info: noi_dovod_start.
- Цель 0: noi_dovod_done: completion_condition (configs/gameplay/tasks_akill.xml:2355)
- Цель 1: ohota_mutant1_dead: completion_condition; ohota_mutant2_dead: completion_condition (configs/gameplay/tasks_akill.xml:2361)
- Цель 2: noi_dovod_done: completion_condition; noi_npc: target_story_id (configs/gameplay/tasks_akill.xml:2366)

## Договор с военными — kuznec_dogovor
- Источник: configs/gameplay/tasks_akill.xml:1087.
- Локации: l01_escape.
- Запуск через info: kuznec_dogovor_start.
- Цель 0: kuznec_dogovor_done: completion_condition (configs/gameplay/tasks_akill.xml:1089)
- Цель 1: kuznec_dogovor.kuznec_dogovor_have: completion_condition (configs/gameplay/tasks_akill.xml:1095)
- Цель 2: kuznec_dogovor.kuznec_ballon_have: completion_condition (configs/gameplay/tasks_akill.xml:1099)
- Цель 3: kuznec_dogovor_done: completion_condition; esc_kuznetsov: target_story_id (configs/gameplay/tasks_akill.xml:1103)
- Явные предметы: kuznec_ballon_quest count=1 (scripts/akill/kuznec_dogovor.script:17); wpn_p38 count=default_or_computed (scripts/akill/kuznec_dogovor.script:14)

## Дом духов — souls_house
- Источник: configs/gameplay/tasks_akill.xml:909.
- Локации: l07_military.
- Запуск через info: souls_house_start.
- Цель 0: souls_house_done: completion_condition; souls_house_fail: fail_condition (configs/gameplay/tasks_akill.xml:911)
- Цель 1: ohota_polter_spawn: completion_condition (configs/gameplay/tasks_akill.xml:918)
- Цель 2: souls_house.souls_house_have: completion_condition; souls_house_have: gives_on_completion (configs/gameplay/tasks_akill.xml:922)
- Цель 3: souls_house_done: completion_condition; Mil_Miser: target_story_id (configs/gameplay/tasks_akill.xml:927)

## Друг человека — kalinin_dog
- Источник: configs/gameplay/tasks_akill.xml:4423.
- Локации: atp_for_test22.
- Запуск через info: kalinin_dog_start.
- Цель 0: kalinin_dog_done: completion_condition (configs/gameplay/tasks_akill.xml:4425)
- Цель 1: kalinin_dog_have: completion_condition (configs/gameplay/tasks_akill.xml:4431)
- Цель 2: kalinin_dog.kalinin_dog_taynik: completion_condition; kalinin_dog_taynik: gives_on_completion (configs/gameplay/tasks_akill.xml:4435)
- Цель 3: kalinin_dog_done: completion_condition; atp_kalinin: target_story_id (configs/gameplay/tasks_akill.xml:4440)
- Явные предметы: wpn_m79_m1 count=1 (scripts/akill/kalinin_dog.script:38)
- Эффекты callback (не гарантированная награда): gives_item kolbasa count=1 (scripts/akill/kalinin_dog.script:6)

## Живые мертвецы — living_dead
- Источник: configs/gameplay/tasks_akill.xml:2638.
- Локации: не подтверждено.
- Запуск через info: living_dead_start.
- Цель 0: living_dead_done: completion_condition (configs/gameplay/tasks_akill.xml:2640)
- Цель 1: ohota_zombi1_dead: completion_condition; ohota_zombi2_dead: completion_condition (configs/gameplay/tasks_akill.xml:2646)
- Цель 2: living_dead_have: completion_condition; nazar_npc: target_story_id (configs/gameplay/tasks_akill.xml:2651)
- Цель 3: living_dead_done: completion_condition; aaz_upi: target_story_id (configs/gameplay/tasks_akill.xml:2657)

## Журнал полётов — akim_journal
- Источник: configs/gameplay/tasks_akill.xml:4242.
- Локации: l01_escape.
- Запуск через info: akim_journal_start.
- Цель 0: kostya_journal_done: completion_condition (configs/gameplay/tasks_akill.xml:4244)
- Цель 1: akim_journal.akim_journal_have: completion_condition (configs/gameplay/tasks_akill.xml:4250)
- Цель 2: akim_journal_done: completion_condition; esc_akim: target_story_id (configs/gameplay/tasks_akill.xml:4254)
- Цель 3: kostya_journal_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_akill.xml:4260)
- Явные предметы: journal_poletov count=default_or_computed (scripts/akill/akim_journal.script:52)

## Загадка Зоны — find_chip
- Источник: configs/gameplay/tasks_akill.xml:2171.
- Локации: peshera.
- Запуск через info: find_chip_start.
- Цель 0: taynik_cube_start: completion_condition (configs/gameplay/tasks_akill.xml:2173)
- Цель 1: find_chip.find_chip_have: completion_condition (configs/gameplay/tasks_akill.xml:2179)
- Цель 2: taynik_cube_start: completion_condition (configs/gameplay/tasks_akill.xml:2183)
- Явные предметы: cube_chip count=20 (scripts/akill/find_chip.script:38)

## Запасной фотоаппарат — fotograf_fotik
- Источник: configs/gameplay/tasks_akill.xml:1112.
- Локации: не подтверждено.
- Запуск через info: fotograf_fotik_start.
- Цель 0: fotograf_fotik_done: completion_condition (configs/gameplay/tasks_akill.xml:1114)
- Цель 1: fotograf_fotik.fotograf_fotik_have: completion_condition (configs/gameplay/tasks_akill.xml:1120)
- Цель 2: fotograf_fotik_done: completion_condition; fotograf_npc: target_story_id (configs/gameplay/tasks_akill.xml:1124)
- Явные предметы: photo_device count=default_or_computed (scripts/akill/fotograf_fotik.script:24)

## Зачистка города — dragunov_aks
- Источник: configs/gameplay/tasks_akill.xml:1004.
- Локации: не подтверждено.
- Запуск через info: dragunov_aks_start.
- Цель 0: dragunov_aks_done: completion_condition (configs/gameplay/tasks_akill.xml:1006)
- Цель 1: major_akulov_dead: completion_condition (configs/gameplay/tasks_akill.xml:1012)
- Цель 2: dragunov_aks_done: completion_condition; dragunof_npc: target_story_id (configs/gameplay/tasks_akill.xml:1016)

## Защита госпиталя — defend_hospital
- Источник: configs/gameplay/tasks_akill.xml:4522.
- Локации: не подтверждено.
- Запуск через info: defend_hospital_start.
- Цель 0: defend_hospital_done: completion_condition; defend_hospital_fail: fail_condition (configs/gameplay/tasks_akill.xml:4524)
- Цель 1: defend_hospital.defend_hospital_have: completion_condition; defend_hospital_have: gives_on_completion (configs/gameplay/tasks_akill.xml:4531)
- Цель 2: defend_hospital_done: completion_condition; noi_npc: target_story_id (configs/gameplay/tasks_akill.xml:4536)

## Защита периметра — turret_kep
- Источник: configs/gameplay/tasks_akill.xml:2138.
- Локации: l05_bar, l07_military.
- Запуск через info: turret_kep_start.
- Цель 0: turret_kep_done: completion_condition (configs/gameplay/tasks_akill.xml:2140)
- Цель 1: turret_kep.turret_kep_have: completion_condition (configs/gameplay/tasks_akill.xml:2146)
- Цель 2: turret_kep_end: completion_condition; Mil_Kap: target_story_id (configs/gameplay/tasks_akill.xml:2150)
- Цель 3: docent_chimera_done: completion_condition; bar_docent: target_story_id (configs/gameplay/tasks_akill.xml:2156)
- Цель 4: turret_kep_done: completion_condition; Mil_Kap: target_story_id (configs/gameplay/tasks_akill.xml:2162)
- Явные предметы: kep_turret count=1 (scripts/akill/turret_kep.script:7)

## Зона поражения — ohota_vypolzen
- Источник: configs/gameplay/tasks_akill.xml:4302.
- Локации: red_forest.
- Запуск через info: ohota_vypolzen_start.
- Цель 0: ohota_vypolzen_done: completion_condition (configs/gameplay/tasks_akill.xml:4304)
- Цель 1: ohota_vypolzen.ohota_vypolzen_have: completion_condition (configs/gameplay/tasks_akill.xml:4310)
- Цель 2: ohota_vypolzen_spawn: completion_condition (configs/gameplay/tasks_akill.xml:4314)
- Цель 3: ohota_vypolzen_done: completion_condition; forest_lesnik: target_story_id (configs/gameplay/tasks_akill.xml:4318)
- Явные предметы: lesnik_detonator count=1 (scripts/akill/ohota_vypolzen.script:20)

## Игрушки — sak_kukla
- Источник: configs/gameplay/tasks_akill.xml:5259.
- Локации: l10_radar.
- Запуск через info: sak_kukla_start.
- Цель 0: sak_kukla_done: completion_condition (configs/gameplay/tasks_akill.xml:5261)
- Цель 1: muha_kukla.sak_kukla_have: completion_condition (configs/gameplay/tasks_akill.xml:5267)
- Цель 2: sak_kukla_have: completion_condition (configs/gameplay/tasks_akill.xml:5271)
- Цель 3: sak_kukla_done: completion_condition; Sak: target_story_id (configs/gameplay/tasks_akill.xml:5275)

## Из огня да в полымя — sledopyt_bomba
- Источник: configs/gameplay/tasks_akill.xml:1470.
- Локации: не подтверждено.
- Запуск через info: sledopyt_bomba_start.
- Цель 0: sledopyt_bomba_done: completion_condition; sledopyt_bomba_fail: fail_condition (configs/gameplay/tasks_akill.xml:1472)
- Цель 1: sledopyt_bomba_have: completion_condition (configs/gameplay/tasks_akill.xml:1479)
- Цель 2: sledopyt_bomba_done: completion_condition (configs/gameplay/tasks_akill.xml:1483)

## Изделие №58 — izdelie_gp
- Источник: configs/gameplay/tasks_akill.xml:1335.
- Локации: l05_bar.
- Запуск через info: izdelie_gp_start.
- Цель 0: izdelie_gp_done: completion_condition (configs/gameplay/tasks_akill.xml:1337)
- Цель 1: izdelie_gp.izdelie_gp_have: completion_condition (configs/gameplay/tasks_akill.xml:1343)
- Цель 2: izdelie_gp_done: completion_condition; bar_docent: target_story_id (configs/gameplay/tasks_akill.xml:1347)
- Явные предметы: flash_akill count=1 (scripts/akill/izdelie_gp.script:13); flash_partizan count=1 (scripts/akill/izdelie_gp.script:16); flash_phantom count=1 (scripts/akill/izdelie_gp.script:14); flash_sledopyt count=1 (scripts/akill/izdelie_gp.script:15); flash_virus count=1 (scripts/akill/izdelie_gp.script:17); prototip_gp count=1 (scripts/akill/izdelie_gp.script:12); doc_x7 count=1 (scripts/akill/izdelie_gp.script:3); flash_leshyi count=1 (scripts/akill/izdelie_gp.script:3)
- Эффекты callback (не гарантированная награда): removes_item doc_x7 count=1 (scripts/akill/izdelie_gp.script:8); removes_item flash_leshyi count=1 (scripts/akill/izdelie_gp.script:6); removes_item leshyi_zapiska count=1 (scripts/akill/izdelie_gp.script:7)

## Иллюзия — electro_burer
- Источник: configs/gameplay/tasks_akill.xml:4592.
- Локации: l02_garbage.
- Запуск через info: angar_prapor.
- Цель 0: angar_prapor_have: completion_condition (configs/gameplay/tasks_akill.xml:4594)
- Цель 1: burer_phantom.burer_phantom_have: completion_condition (configs/gameplay/tasks_akill.xml:4600)
- Цель 2: burer_phantom.burer_electro_have: completion_condition (configs/gameplay/tasks_akill.xml:4604)
- Цель 3: angar_prapor_have: completion_condition; gar_spot_dolg_blokpost: target_story_id (configs/gameplay/tasks_akill.xml:4608)

## Инструменты для Василия — vasily_toolkit
- Источник: configs/gameplay/tasks_akill.xml:570.
- Локации: marsh.
- Запуск через info: vasily_chertez_start.
- Цель 0: vasily_toolkit_done: completion_condition (configs/gameplay/tasks_akill.xml:572)
- Цель 1: night_ohota.vasily_toolkit_have: completion_condition (configs/gameplay/tasks_akill.xml:578)
- Цель 2: vasily_toolkit_done: completion_condition; marsh_remont: target_story_id (configs/gameplay/tasks_akill.xml:582)
- Явные предметы: akill_toolkit count=1 (scripts/akill/night_ohota.script:3); tonk_toolkit count=1 (scripts/akill/night_ohota.script:3)

## Инструменты для Димака — dimak_toolkit
- Источник: configs/gameplay/tasks_akill.xml:2597.
- Локации: не подтверждено.
- Запуск через info: dimak_toolkit_start.
- Цель 0: dimak_toolkit_done: completion_condition (configs/gameplay/tasks_akill.xml:2599)
- Цель 1: greshnik_trap.dimak_toolkit_have: completion_condition (configs/gameplay/tasks_akill.xml:2605)
- Цель 2: dimak_toolkit_done: completion_condition; pri_dimak: target_story_id (configs/gameplay/tasks_akill.xml:2609)
- Явные предметы: voen1_toolkit count=default_or_computed (scripts/akill/greshnik_trap.script:9)

## Инструменты для ремонта — dolgovazyi_toolkit
- Источник: configs/gameplay/tasks_akill.xml:456.
- Локации: l05_bar.
- Запуск через info: dolgovazyi_toolkit_start.
- Цель 0: dolgovazyi_toolkit_done: completion_condition (configs/gameplay/tasks_akill.xml:458)
- Цель 1: dolgovazyi_toolkit.dolgovazyi_toolkit_have: completion_condition (configs/gameplay/tasks_akill.xml:464)
- Цель 2: dolgovazyi_toolkit_done: completion_condition; dolgovazyi: target_story_id (configs/gameplay/tasks_akill.xml:468)
- Явные предметы: grub_toolkit count=default_or_computed (scripts/akill/dolgovazyi_toolkit.script:20)

## Интоксикация — kuzmat_toxic
- Источник: configs/gameplay/tasks_akill.xml:4663.
- Локации: zaton.
- Запуск через info: kuzmat_toxic_start.
- Цель 0: kuzmat_toxic_done: completion_condition (configs/gameplay/tasks_akill.xml:4665)
- Цель 1: kuzmat_toxic.kuzmat_toxic_have: completion_condition (configs/gameplay/tasks_akill.xml:4671)
- Цель 2: kuzmat_toxic_done: completion_condition; kuzmat_zaton: target_story_id (configs/gameplay/tasks_akill.xml:4675)
- Явные предметы: biomassa_probirka count=3 (scripts/akill/kuzmat_toxic.script:24)

## Инъекция — kontrik_electro
- Источник: configs/gameplay/tasks_akill.xml:4394.
- Локации: l08_yantar.
- Запуск через info: kontrik_electro_start.
- Цель 0: kontrik_electro_done: completion_condition (configs/gameplay/tasks_akill.xml:4396)
- Цель 1: ohota_suker_have1: completion_condition (configs/gameplay/tasks_akill.xml:4402)
- Цель 2: ohota_suker_have2: completion_condition (configs/gameplay/tasks_akill.xml:4406)
- Цель 3: ohota_suker_have3: completion_condition (configs/gameplay/tasks_akill.xml:4410)
- Цель 4: kontrik_electro_done: completion_condition; yan_general_ecolog: target_story_id (configs/gameplay/tasks_akill.xml:4414)
- Эффекты callback (не гарантированная награда): gives_item injector count=3 (scripts/akill/kontrik_electro.script:3)

## Искусство стрельбы — den_test
- Источник: configs/gameplay/tasks_akill.xml:5861.
- Локации: marsh.
- Запуск через info: den_test_start.
- Цель 0: den_test_done: completion_condition (configs/gameplay/tasks_akill.xml:5863)
- Цель 1: test_ammo.zhekan_have: completion_condition (configs/gameplay/tasks_akill.xml:5869)
- Цель 2: test_ammo.dart_have: completion_condition (configs/gameplay/tasks_akill.xml:5873)
- Цель 3: test_ammo.dart_410_have: completion_condition (configs/gameplay/tasks_akill.xml:5877)
- Цель 4: test_ammo.mob_zhekan_have: completion_condition (configs/gameplay/tasks_akill.xml:5881)
- Цель 5: test_ammo.mob_dart_have: completion_condition (configs/gameplay/tasks_akill.xml:5885)
- Цель 6: test_ammo.mob_410_have: completion_condition (configs/gameplay/tasks_akill.xml:5889)
- Цель 7: den_test_done: completion_condition; marsh_dan: target_story_id (configs/gameplay/tasks_akill.xml:5893)

## Испытание Оружейника — chertez_zagadka
- Источник: configs/gameplay/tasks_akill.xml:1993.
- Локации: marsh.
- Запуск через info: chertez_zagadka_start.
- Цель 0: chertez_zagadka_done: completion_condition (configs/gameplay/tasks_akill.xml:1995)
- Цель 1: chertez_zagadka_have: completion_condition (configs/gameplay/tasks_akill.xml:2001)
- Цель 2: chertez_zagadka.chertez_zagadka_done: completion_condition; chertez_zagadka_done: gives_on_completion (configs/gameplay/tasks_akill.xml:2005)
- Явные предметы: hostel_pda count=default_or_computed (scripts/akill/chertez_zagadka.script:36)

## Каратель — akill_punisher
- Источник: configs/gameplay/tasks_akill.xml:5325.
- Локации: не подтверждено.
- Запуск через info: akill_punisher_start.
- Цель 0: akill_punisher_done: completion_condition (configs/gameplay/tasks_akill.xml:5327)
- Цель 1: knife_akill.akill_punisher_have: completion_condition (configs/gameplay/tasks_akill.xml:5333)
- Цель 2: akill_punisher_done: completion_condition; akill_npc: target_story_id (configs/gameplay/tasks_akill.xml:5337)

## Кейс Оружейника — keis_oruzeinik
- Источник: configs/gameplay/tasks_akill.xml:1764.
- Локации: не подтверждено.
- Запуск через info: ohota_wolf_start.
- Цель 0: keis_oruzeinik_have: completion_condition (configs/gameplay/tasks_akill.xml:1766)
- Цель 1: keis_oruzeinik.keis_oruzeinik_have: completion_condition; keis_oruzeinik_have: gives_on_completion (configs/gameplay/tasks_akill.xml:1772)
- Явные предметы: chertez_keis count=default_or_computed (scripts/akill/keis_oruzeinik.script:3); keis_key count=2 (scripts/akill/keis_oruzeinik.script:3)

## Колода Кузнецова — koloda_kuznec
- Источник: configs/gameplay/tasks_akill.xml:172.
- Локации: l01_escape.
- Запуск через info: koloda_kuznec_start.
- Цель 0: koloda_kuznec_done: completion_condition (configs/gameplay/tasks_akill.xml:174)
- Цель 1: koloda_kuznec.koloda_kuznec_have: completion_condition (configs/gameplay/tasks_akill.xml:180)
- Цель 2: koloda_kuznec_code: completion_condition (configs/gameplay/tasks_akill.xml:184)
- Цель 3: koloda_kuznec.koloda_kuznec_have_albom: completion_condition (configs/gameplay/tasks_akill.xml:188)
- Цель 4: koloda_kuznec_done: completion_condition; esc_kuznetsov: target_story_id (configs/gameplay/tasks_akill.xml:192)
- Явные предметы: kuznec_albom count=default_or_computed (scripts/akill/koloda_kuznec.script:16)

## Короткое перемирие — dolg_peremirie
- Источник: configs/gameplay/tasks_akill.xml:1829.
- Локации: l05_bar, l07_military.
- Запуск через info: dolg_peremirie_start.
- Цель 0: dolg_peremirie_done: completion_condition (configs/gameplay/tasks_akill.xml:1831)
- Цель 1: dolg_peremirie_have: completion_condition; mil_Svoboda_leader: target_story_id (configs/gameplay/tasks_akill.xml:1837)
- Цель 2: dolg_peremirie_done: completion_condition; bar_dolg_general_voronin: target_story_id (configs/gameplay/tasks_akill.xml:1843)

## Кошки-мышки — cat_kulon
- Источник: configs/gameplay/tasks_akill.xml:4373.
- Локации: l03_agroprom.
- Запуск через info: cat_kulon_start.
- Цель 0: cat_kulon_done: completion_condition (configs/gameplay/tasks_akill.xml:4375)
- Цель 1: cat_kulon.cat_kulon_have: completion_condition (configs/gameplay/tasks_akill.xml:4381)
- Цель 2: cat_kulon_done: completion_condition; agro_adrenalin: target_story_id (configs/gameplay/tasks_akill.xml:4385)
- Явные предметы: kulon count=default_or_computed (scripts/akill/cat_kulon.script:25)

## Кротовая нора — volna_sak
- Источник: configs/gameplay/tasks_akill.xml:3108.
- Локации: l10_radar.
- Запуск через info: volna_sak_start.
- Цель 0: volna_sak_done: completion_condition (configs/gameplay/tasks_akill.xml:3110)
- Цель 1: volna_sak_have: completion_condition (configs/gameplay/tasks_akill.xml:3116)
- Цель 2: volna_sak_done: completion_condition; Sak: target_story_id (configs/gameplay/tasks_akill.xml:3120)

## Кулинарные изыски — plov_kulinar
- Источник: configs/gameplay/tasks_akill.xml:130.
- Локации: l02_garbage.
- Запуск через info: plov_kulinar_start.
- Цель 0: plov_kulinar_done: completion_condition (configs/gameplay/tasks_akill.xml:132)
- Цель 1: povar_crows_done: completion_condition (configs/gameplay/tasks_akill.xml:138)
- Цель 2: plov_kulinar_done: completion_condition; amk_artem_kulinar: target_story_id (configs/gameplay/tasks_akill.xml:142)

## Легенда о рыцаре — teuton_knight
- Источник: configs/gameplay/tasks_akill.xml:216.
- Локации: не подтверждено.
- Запуск через info: teuton_knight_start.
- Цель 0: teuton_knight_done: completion_condition (configs/gameplay/tasks_akill.xml:218)
- Цель 1: teuton_knight_done: completion_condition (configs/gameplay/tasks_akill.xml:224)

## Ловец мутантов — volna_kogot
- Источник: configs/gameplay/tasks_akill.xml:2750.
- Локации: l05_bar, marsh.
- Запуск через info: volna_kogot_start.
- Цель 0: volna_kogot_done: completion_condition (configs/gameplay/tasks_akill.xml:2752)
- Цель 1: volna_kogot.volna_kogot_have: completion_condition (configs/gameplay/tasks_akill.xml:2758)
- Цель 2: volna_holod: completion_condition; marsh_barman: target_story_id (configs/gameplay/tasks_akill.xml:2762)
- Цель 3: volna_kogot_done: completion_condition; bar_arena_locator: target_story_id (configs/gameplay/tasks_akill.xml:2768)
- Явные предметы: kogot_snotvornoe count=15 (scripts/akill/volna_kogot.script:55)

## Ловушка — greshnik_trap
- Источник: configs/gameplay/tasks_akill.xml:2618.
- Локации: не подтверждено.
- Запуск через info: greshnik_trap_start.
- Цель 0: greshnik_trap_done: completion_condition; greshnik_trap_fail: fail_condition (configs/gameplay/tasks_akill.xml:2620)
- Цель 1: greshnik_trap_have: completion_condition (configs/gameplay/tasks_akill.xml:2627)
- Цель 2: greshnik_trap_done: completion_condition (configs/gameplay/tasks_akill.xml:2631)

## Маленькая диверсия — kalinin_diversya
- Источник: configs/gameplay/tasks_akill.xml:3238.
- Локации: atp_for_test22, l02_garbage.
- Запуск через info: kalinin_diversya_start.
- Цель 0: kalinin_diversya_done: completion_condition (configs/gameplay/tasks_akill.xml:3240)
- Цель 1: ohota_tushkan_done: completion_condition; amk_artem_kulinar: target_story_id (configs/gameplay/tasks_akill.xml:3246)
- Цель 2: kalinin_diversya_have: completion_condition (configs/gameplay/tasks_akill.xml:3252)
- Цель 3: kalinin_diversya_done: completion_condition; atp_kalinin: target_story_id (configs/gameplay/tasks_akill.xml:3256)

## Маскировка — max_camouflage
- Источник: configs/gameplay/tasks_akill.xml:4545.
- Локации: l07_military.
- Запуск через info: max_camouflage_start.
- Цель 0: max_camouflage_done: completion_condition (configs/gameplay/tasks_akill.xml:4547)
- Цель 1: max_camouflage.max_camouflage_have: completion_condition (configs/gameplay/tasks_akill.xml:4553)
- Цель 2: max_camouflage_done: completion_condition; Mil_Master_Max: target_story_id (configs/gameplay/tasks_akill.xml:4557)
- Явные предметы: camouflage count=8 (scripts/akill/max_camouflage.script:46)

## Мастер-класс — hamster_kuznec7
- Источник: configs/gameplay/tasks_akill.xml:401.
- Локации: l01_escape.
- Запуск через info: hamster_kuznec7_start.
- Цель 0: hamster_kuznec7_done: completion_condition; hamster_kuznec7_fail: fail_condition (configs/gameplay/tasks_akill.xml:403)
- Цель 1: kuznec_sucker_dead: completion_condition (configs/gameplay/tasks_akill.xml:410)
- Цель 2: hamster_kuznec7_done: completion_condition; esc_kuznetsov: target_story_id (configs/gameplay/tasks_akill.xml:414)
- Эффекты callback (не гарантированная награда): gives_item wpn_knife count=1 (scripts/akill/koloda_kuznec.script:70)

## Место убийства — taynik_virus
- Источник: configs/gameplay/tasks_akill.xml:1420.
- Локации: не подтверждено.
- Запуск через info: unknown_gp_start.
- Цель 0: taynik_virus.haker_soft_have: completion_condition (configs/gameplay/tasks_akill.xml:1422)
- Цель 1: taynik_virus.haker_soft_have: completion_condition (configs/gameplay/tasks_akill.xml:1428)
- Явные предметы: virus_soft count=3 (scripts/akill/taynik_virus.script:50)

## Металлолом — shurup_metall
- Источник: configs/gameplay/tasks_akill.xml:5284.
- Локации: l07_military.
- Запуск через info: shurup_metall_start.
- Цель 0: shurup_metall_done: completion_condition (configs/gameplay/tasks_akill.xml:5286)
- Цель 1: tank_gps_use_1: completion_condition (configs/gameplay/tasks_akill.xml:5292)
- Цель 2: tank_gps_use_2: completion_condition (configs/gameplay/tasks_akill.xml:5296)
- Цель 3: tank_gps_use_3: completion_condition (configs/gameplay/tasks_akill.xml:5300)
- Цель 4: tank_gps_use_4: completion_condition (configs/gameplay/tasks_akill.xml:5304)
- Цель 5: tank_gps_use_5: completion_condition (configs/gameplay/tasks_akill.xml:5308)
- Цель 6: shurup_metall.shurup_metall_have: completion_condition (configs/gameplay/tasks_akill.xml:5312)
- Цель 7: shurup_metall_done: completion_condition; mil_Svoboda_engineer: target_story_id (configs/gameplay/tasks_akill.xml:5316)
- Явные предметы: tank_akb count=default_or_computed (scripts/akill/shurup_metall.script:33)
- Эффекты callback (не гарантированная награда): gives_item amk_metka count=3 (scripts/akill/shurup_metall.script:3)

## Меткий стрелок — borov_bottle
- Источник: configs/gameplay/tasks_akill.xml:3212.
- Локации: l04_darkvalley.
- Запуск через info: borov_bottle_start.
- Цель 0: borov_bottle_done: completion_condition; borov_bottle_fail: fail_condition (configs/gameplay/tasks_akill.xml:3214)
- Цель 1: borov_bottle_spawn: completion_condition (configs/gameplay/tasks_akill.xml:3221)
- Цель 2: borov_bottle_have: completion_condition (configs/gameplay/tasks_akill.xml:3225)
- Цель 3: borov_bottle_done: completion_condition; val_borov: target_story_id (configs/gameplay/tasks_akill.xml:3229)

## Минное поле — mines_dyak
- Источник: configs/gameplay/tasks_akill.xml:527.
- Локации: marsh.
- Запуск через info: mines_dyak_start.
- Цель 0: mines_dyak_done: completion_condition (configs/gameplay/tasks_akill.xml:529)
- Цель 1: mines_dyak.mines_dyak_have: completion_condition; mines_dyak_have: gives_on_completion (configs/gameplay/tasks_akill.xml:535)
- Цель 2: mines_dyak_done: completion_condition; dyak: target_story_id (configs/gameplay/tasks_akill.xml:540)
- Явные предметы: quest_mina count=20 (scripts/akill/mines_dyak.script:65)

## Научные образцы — saharov_obrazec
- Источник: configs/gameplay/tasks_akill.xml:643.
- Локации: l08_yantar.
- Запуск через info: saharov_obrazec_start.
- Цель 0: saharov_obrazec_done: completion_condition (configs/gameplay/tasks_akill.xml:645)
- Цель 1: saharov_obrazec.saharov_obrazec_have: completion_condition (configs/gameplay/tasks_akill.xml:651)
- Цель 2: saharov_obrazec.saharov_microscope_have: completion_condition (configs/gameplay/tasks_akill.xml:655)
- Цель 3: saharov_obrazec_done: completion_condition; yan_general_ecolog: target_story_id (configs/gameplay/tasks_akill.xml:659)
- Явные предметы: microscope count=default_or_computed (scripts/akill/saharov_obrazec.script:47); part_biomassa_growth count=15 (scripts/akill/saharov_obrazec.script:44)

## Незваные гости — volna_reid
- Источник: configs/gameplay/tasks_akill.xml:2798.
- Локации: marsh.
- Запуск через info: volna_reid_start.
- Цель 0: volna_reid_done: completion_condition (configs/gameplay/tasks_akill.xml:2800)
- Цель 1: volna_reid.volna_reid_have: completion_condition (configs/gameplay/tasks_akill.xml:2806)
- Цель 2: volna_reid.volna_reid_vert: completion_condition (configs/gameplay/tasks_akill.xml:2810)
- Цель 3: volna_reid_done: completion_condition; clear_scy_leader: target_story_id (configs/gameplay/tasks_akill.xml:2814)

## Немецкий орден — nazar_orden
- Источник: configs/gameplay/tasks_akill.xml:4352.
- Локации: не подтверждено.
- Запуск через info: nazar_orden_start.
- Цель 0: nazar_orden_done: completion_condition (configs/gameplay/tasks_akill.xml:4354)
- Цель 1: nazar_orden.nazar_orden_have: completion_condition (configs/gameplay/tasks_akill.xml:4360)
- Цель 2: nazar_orden_done: completion_condition; nazar_volna: target_story_id (configs/gameplay/tasks_akill.xml:4364)
- Явные предметы: spain_krest count=default_or_computed (scripts/akill/nazar_orden.script:20)

## Неудачное приземление — hamster_kuznec4
- Источник: configs/gameplay/tasks_akill.xml:334.
- Локации: l01_escape.
- Запуск через info: hamster_kuznec4_start.
- Цель 0: hamster_kuznec4_done: completion_condition (configs/gameplay/tasks_akill.xml:336)
- Цель 1: hamster_kuznec4.hamster_kuznec4_have: completion_condition (configs/gameplay/tasks_akill.xml:342)
- Цель 2: hamster_kuznec4_done: completion_condition; esc_kuznetsov: target_story_id (configs/gameplay/tasks_akill.xml:346)
- Явные предметы: kuznec_keis_quest count=default_or_computed (scripts/akill/hamster_kuznec4.script:12)

## Нож Акилла — knife_akill
- Источник: configs/gameplay/tasks_akill.xml:1694.
- Локации: l05_bar.
- Запуск через info: knife_akill_start.
- Цель 0: knife_akill_done: completion_condition (configs/gameplay/tasks_akill.xml:1696)
- Цель 1: knife_akill_hunter: completion_condition; bar_hunter: target_story_id (configs/gameplay/tasks_akill.xml:1702)
- Цель 2: knife_akill.knife_akill_have: completion_condition (configs/gameplay/tasks_akill.xml:1708)
- Цель 3: knife_akill_done: completion_condition; akill_npc: target_story_id (configs/gameplay/tasks_akill.xml:1712)
- Явные предметы: wpn_knif4 count=1 (scripts/akill/knife_akill.script:6)
- Эффекты callback (не гарантированная награда): gives_money 10000 count=default_or_computed (scripts/akill/knife_akill.script:3)

## Ночная охота — night_ohota
- Источник: configs/gameplay/tasks_akill.xml:591.
- Локации: marsh.
- Запуск через info: night_ohota_start.
- Цель 0: night_ohota_done: completion_condition (configs/gameplay/tasks_akill.xml:593)
- Цель 1: night_ohota.night_ohota_have: completion_condition (configs/gameplay/tasks_akill.xml:599)
- Цель 2: night_ohota_give: completion_condition; marsh_dan: target_story_id (configs/gameplay/tasks_akill.xml:603)
- Цель 3: night_ohota.night_ohota_end: completion_condition (configs/gameplay/tasks_akill.xml:609)
- Цель 4: night_ohota_done: completion_condition; marsh_dan: target_story_id (configs/gameplay/tasks_akill.xml:613)
- Явные предметы: nv_good count=1 (scripts/akill/night_ohota.script:19); repair_item_outfit count=3 (scripts/akill/night_ohota.script:17); repair_item_weapon count=3 (scripts/akill/night_ohota.script:18)

## Ночной дозор — night_watch
- Источник: configs/gameplay/tasks_akill.xml:4493.
- Локации: l04_darkvalley.
- Запуск через info: night_watch_start.
- Цель 0: night_watch_done: completion_condition (configs/gameplay/tasks_akill.xml:4495)
- Цель 1: night_watch.borov_polter1_have: completion_condition (configs/gameplay/tasks_akill.xml:4501)
- Цель 2: night_watch.borov_polter2_have: completion_condition (configs/gameplay/tasks_akill.xml:4505)
- Цель 3: night_watch.borov_polter3_have: completion_condition (configs/gameplay/tasks_akill.xml:4509)
- Цель 4: night_watch_done: completion_condition; val_borov: target_story_id (configs/gameplay/tasks_akill.xml:4513)

## Ночные рейды — kalinin_voen1
- Источник: configs/gameplay/tasks_akill.xml:822.
- Локации: atp_for_test22.
- Запуск через info: kalinin_voen1_start.
- Цель 0: kalinin_voen1_done: completion_condition (configs/gameplay/tasks_akill.xml:824)
- Цель 1: ohota_gigant.kalinin_voen1_have: completion_condition (configs/gameplay/tasks_akill.xml:830)
- Цель 2: kalinin_voen1_done: completion_condition; atp_kalinin: target_story_id (configs/gameplay/tasks_akill.xml:834)
- Явные предметы: nv_bad count=8 (scripts/akill/ohota_gigant.script:3)

## Оборона комплекса — adrenalin_oborona
- Источник: configs/gameplay/tasks_akill.xml:716.
- Локации: l03_agroprom.
- Запуск через info: adrenalin_oborona_start.
- Цель 0: adrenalin_oborona_done: completion_condition (configs/gameplay/tasks_akill.xml:718)
- Цель 1: adrenalin_oborona.adrenalin_oborona_have: completion_condition (configs/gameplay/tasks_akill.xml:724)
- Цель 2: adrenalin_oborona_done: completion_condition; agro_adrenalin: target_story_id (configs/gameplay/tasks_akill.xml:728)
- Эффекты callback (не гарантированная награда): gives_item ammo_7.62x39_fmj count=3 (scripts/akill/adrenalin_oborona.script:11)

## Огневая поддержка — varg_support
- Источник: configs/gameplay/tasks_akill.xml:4992.
- Локации: l01_escape.
- Запуск через info: varg_support_start.
- Цель 0: varg_support_done: completion_condition; varg_support_fail: fail_condition (configs/gameplay/tasks_akill.xml:4994)
- Цель 1: varg_target_dead: completion_condition (configs/gameplay/tasks_akill.xml:5001)
- Цель 2: varg_support_spawn: completion_condition (configs/gameplay/tasks_akill.xml:5005)
- Цель 3: varg_support_have: completion_condition (configs/gameplay/tasks_akill.xml:5009)
- Цель 4: varg_support_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_akill.xml:5013)
- Эффекты callback (не гарантированная награда): gives_item wpn_shmel count=1 (scripts/akill/varg_support.script:29)

## Один в темноте — volna_darkness
- Источник: configs/gameplay/tasks_akill.xml:2777.
- Локации: l07_military.
- Запуск через info: volna_darkness_start.
- Цель 0: volna_darkness_done: completion_condition (configs/gameplay/tasks_akill.xml:2779)
- Цель 1: volna_darkness.volna_darkness_have: completion_condition (configs/gameplay/tasks_akill.xml:2785)
- Цель 2: volna_darkness_done: completion_condition; mil_Svoboda_leader: target_story_id (configs/gameplay/tasks_akill.xml:2789)
- Явные предметы: volna_keis count=4 (scripts/akill/volna_darkness.script:45)

## Опасная работа — find_mina
- Источник: configs/gameplay/tasks_akill.xml:3292.
- Локации: не подтверждено.
- Запуск через info: find_mina_start.
- Цель 0: find_mina_have: completion_condition (configs/gameplay/tasks_akill.xml:3294)
- Цель 1: find_mina_have: completion_condition (configs/gameplay/tasks_akill.xml:3300)

## Опасные связи — kontrik_vodka
- Источник: configs/gameplay/tasks_akill.xml:4206.
- Локации: не подтверждено.
- Запуск через info: kontrik_vodka_start.
- Цель 0: kontrik_vodka_have: completion_condition (configs/gameplay/tasks_akill.xml:4208)
- Цель 1: kontrik_vodka_have: completion_condition (configs/gameplay/tasks_akill.xml:4214)

## Операция "Буревестник" — kuznec_gps
- Источник: configs/gameplay/tasks_akill.xml:5667.
- Локации: l01_escape.
- Запуск через info: kuznec_gps_start.
- Цель 0: kuznec_gps_done: completion_condition (configs/gameplay/tasks_akill.xml:5669)
- Цель 1: kuznec_gps.kuznec_gps_have: completion_condition (configs/gameplay/tasks_akill.xml:5675)
- Цель 2: kuznec_gps_done: completion_condition; esc_kuznetsov: target_story_id (configs/gameplay/tasks_akill.xml:5679)

## Оружие Монолита — taynik_cube
- Источник: configs/gameplay/tasks_akill.xml:2282.
- Локации: peshera, warlab.
- Запуск через info: taynik_cube_start.
- Цель 0: taynik_cube_done: completion_condition (configs/gameplay/tasks_akill.xml:2284)
- Цель 1: taynik_cube_generators: completion_condition (configs/gameplay/tasks_akill.xml:2290)
- Цель 2: taynik_cube_have: completion_condition (configs/gameplay/tasks_akill.xml:2294)
- Цель 3: taynik_cube_done: completion_condition; peshera_shaxter: target_story_id (configs/gameplay/tasks_akill.xml:2298)

## Осиное гнездо — ammo_sidor
- Источник: configs/gameplay/tasks_akill.xml:549.
- Локации: l01_escape.
- Запуск через info: ammo_sidor_start.
- Цель 0: ammo_sidor_done: completion_condition (configs/gameplay/tasks_akill.xml:551)
- Цель 1: ammo_sidor.ammo_sidor_have: completion_condition (configs/gameplay/tasks_akill.xml:557)
- Цель 2: ammo_sidor_done: completion_condition; Escape_Trader: target_story_id (configs/gameplay/tasks_akill.xml:561)
- Явные предметы: detonator count=15 (scripts/akill/ammo_sidor.script:30)

## Осмотреть Свалку — akill_kontr_svalka
- Источник: configs/gameplay/tasks_akill.xml:2.
- Локации: l02_garbage, l05_bar.
- Запуск через info: akill_ohota_svalka.
- Цель 0: akill_give_kulinar: completion_condition (configs/gameplay/tasks_akill.xml:4)
- Цель 1: akill_kulinar: completion_condition (configs/gameplay/tasks_akill.xml:10)
- Цель 2: zahar_ohota.ohota_svalka_done: completion_condition; ohota_svalka_done: gives_on_completion (configs/gameplay/tasks_akill.xml:14)
- Цель 3: akill_give_kulinar: completion_condition; amk_artem_kulinar: target_story_id (configs/gameplay/tasks_akill.xml:19)
- Эффекты callback (не гарантированная награда): gives_item ammo_12x70_buck count=2 (scripts/akill/zahar_ohota.script:4); gives_item grenade_rgd5 count=2 (scripts/akill/zahar_ohota.script:3)

## Осмотреть Тёмную Долину — akill_kontr_dolina
- Источник: configs/gameplay/tasks_akill.xml:48.
- Локации: l04_darkvalley.
- Запуск через info: ohota_forest_done.
- Цель 0: ohota_dolina_done: completion_condition (configs/gameplay/tasks_akill.xml:50)
- Цель 1: akill_borov: completion_condition; val_borov: target_story_id (configs/gameplay/tasks_akill.xml:56)
- Цель 2: zahar_ohota.ohota_svalka_done: completion_condition; ohota_dolina_done: gives_on_completion (configs/gameplay/tasks_akill.xml:62)

## Остаться в живых — survival_quest
- Источник: configs/gameplay/tasks_akill.xml:1280.
- Локации: не подтверждено.
- Запуск через info: survival_quest_start.
- Цель 0: survival_quest_done: completion_condition (configs/gameplay/tasks_akill.xml:1282)
- Цель 1: survival_quest_done: completion_condition (configs/gameplay/tasks_akill.xml:1288)
- Цель 2: survival_quest_fail: fail_condition (configs/gameplay/tasks_akill.xml:1292)

## Охота в Ржавом лесу — akill_kontr_radar
- Источник: configs/gameplay/tasks_akill.xml:69.
- Локации: l10_radar.
- Запуск через info: ohota_dolina_done.
- Цель 0: ohota_radar_done: completion_condition (configs/gameplay/tasks_akill.xml:71)
- Цель 1: zahar_ohota.ohota_radar_have: completion_condition; ohota_radar_have: gives_on_completion (configs/gameplay/tasks_akill.xml:77)
- Цель 2: zahar_ohota.ohota_radar_done: completion_condition; ohota_radar_done: gives_on_completion (configs/gameplay/tasks_akill.xml:82)
- Явные предметы: akill_mono_note count=1 (scripts/akill/zahar_ohota.script:108)

## Охота на грызунов — ohota_tushkan
- Источник: configs/gameplay/tasks_akill.xml:3265.
- Локации: l02_garbage.
- Запуск через info: ohota_tushkan_start.
- Цель 0: ohota_tushkan_done: completion_condition; ohota_tushkan_fail: fail_condition (configs/gameplay/tasks_akill.xml:3267)
- Цель 1: ohota_tushkan_spawn: completion_condition (configs/gameplay/tasks_akill.xml:3274)
- Цель 2: ohota_tushkan.ohota_tushkan_have: completion_condition; ohota_tushkan_have: gives_on_completion (configs/gameplay/tasks_akill.xml:3278)
- Цель 3: ohota_tushkan_done: completion_condition; amk_artem_kulinar: target_story_id (configs/gameplay/tasks_akill.xml:3283)

## Охота на контролёров — akill_kontr_yantar
- Источник: configs/gameplay/tasks_akill.xml:89.
- Локации: l08_yantar.
- Запуск через info: ohota_radar_done.
- Цель 0: ohota_yantar_done: completion_condition (configs/gameplay/tasks_akill.xml:91)
- Цель 1: zahar_ohota.ohota_yantar_done: completion_condition; ohota_yantar_done: gives_on_completion (configs/gameplay/tasks_akill.xml:97)

## Охота на снайпера — ohota_sniper
- Источник: configs/gameplay/tasks_akill.xml:1743.
- Локации: не подтверждено.
- Запуск через info: knife_akill_done.
- Цель 0: ohota_sniper_done: completion_condition (configs/gameplay/tasks_akill.xml:1745)
- Цель 1: knife_akill.ohota_sniper_have: completion_condition (configs/gameplay/tasks_akill.xml:1751)
- Цель 2: ohota_sniper_done: completion_condition; akill_npc: target_story_id (configs/gameplay/tasks_akill.xml:1755)
- Явные предметы: wpn_knif4 count=1 (scripts/akill/knife_akill.script:6)
- Эффекты callback (не гарантированная награда): gives_item ammo_12.7x55_fmj count=3 (scripts/akill/knife_akill.script:36); gives_item medkit_army count=1 (scripts/akill/knife_akill.script:35); removes_item wpn_knif4 count=default_or_computed (scripts/akill/knife_akill.script:34)

## Охота на чудовищ — ohota_biblik
- Источник: configs/gameplay/tasks_akill.xml:2307.
- Локации: marsh.
- Запуск через info: mines_dyak_done.
- Цель 0: ohota_biblik_done: completion_condition (configs/gameplay/tasks_akill.xml:2309)
- Цель 1: mines_dyak.ohota_biblik_have: completion_condition (configs/gameplay/tasks_akill.xml:2315)
- Цель 2: ohota_biblik_done: completion_condition; dyak: target_story_id (configs/gameplay/tasks_akill.xml:2319)
- Явные предметы: quest_mina count=20 (scripts/akill/mines_dyak.script:65)
- Эффекты callback (не гарантированная награда): gives_item ammo_12x70_kart count=5 (scripts/akill/mines_dyak.script:81); gives_item quest_mina count=20 (scripts/akill/mines_dyak.script:88); gives_item wpn_mp153 count=1 (scripts/akill/mines_dyak.script:80); gives_item ammo_balon count=1 (scripts/akill/mines_dyak.script:74); gives_item grenade_fb count=2 (scripts/akill/mines_dyak.script:75); gives_item quest_mina count=20 (scripts/akill/mines_dyak.script:76)

## Охота начинается — akill_kontr_forest
- Источник: configs/gameplay/tasks_akill.xml:27.
- Локации: puzir.
- Запуск через info: ohota_svalka_done.
- Цель 0: ohota_forest_done: completion_condition (configs/gameplay/tasks_akill.xml:29)
- Цель 1: akill_krest: completion_condition; puzir_crest: target_story_id (configs/gameplay/tasks_akill.xml:35)
- Цель 2: zahar_ohota.ohota_forest_done: completion_condition; ohota_forest_done: gives_on_completion (configs/gameplay/tasks_akill.xml:41)

## Охотник и добыча — kill_predator
- Источник: configs/gameplay/tasks_akill.xml:4221.
- Локации: l05_bar.
- Запуск через info: kill_predator_start.
- Цель 0: kill_predator_done: completion_condition (configs/gameplay/tasks_akill.xml:4223)
- Цель 1: predator_npc_dead: completion_condition (configs/gameplay/tasks_akill.xml:4229)
- Цель 2: kill_predator_done: completion_condition; stalker_green_zahar: target_story_id (configs/gameplay/tasks_akill.xml:4233)

## Охранные турели — merc_turret
- Источник: configs/gameplay/tasks_akill.xml:4642.
- Локации: zaton.
- Запуск через info: merc_turret_start.
- Цель 0: merc_turret_done: completion_condition (configs/gameplay/tasks_akill.xml:4644)
- Цель 1: merc_turret.merc_turret_have: completion_condition (configs/gameplay/tasks_akill.xml:4650)
- Цель 2: merc_turret_done: completion_condition; mercaushiy_zaton: target_story_id (configs/gameplay/tasks_akill.xml:4654)
- Явные предметы: strelok_turret count=3 (scripts/akill/merc_turret.script:17)

## Очищение — arhara_ameba
- Источник: configs/gameplay/tasks_akill.xml:5238.
- Локации: l03_agroprom, zaton.
- Запуск через info: arhara_ameba_start.
- Цель 0: arhara_ameba_done: completion_condition (configs/gameplay/tasks_akill.xml:5240)
- Цель 1: arhara_ameba.ameba_removed_have: completion_condition (configs/gameplay/tasks_akill.xml:5246)
- Цель 2: arhara_ameba_done: completion_condition; yakut_agro: target_story_id (configs/gameplay/tasks_akill.xml:5250)
- Явные предметы: af_black_hole count=default_or_computed (scripts/akill/dragunov_ohota.script:49)
- Эффекты callback (не гарантированная награда): gives_item art_acumm count=20 (scripts/akill/arhara_ameba.script:3)

## Паучья сеть — nazar_spider
- Источник: configs/gameplay/tasks_akill.xml:4269.
- Локации: не подтверждено.
- Запуск через info: nazar_spider_start.
- Цель 0: nazar_spider_done: completion_condition (configs/gameplay/tasks_akill.xml:4271)
- Цель 1: nazar_spider_dead: completion_condition (configs/gameplay/tasks_akill.xml:4277)
- Цель 2: nazar_spider_have: completion_condition (configs/gameplay/tasks_akill.xml:4281)
- Цель 3: nazar_spider_end: completion_condition (configs/gameplay/tasks_akill.xml:4285)
- Цель 4: nazar_spider_use: completion_condition (configs/gameplay/tasks_akill.xml:4289)
- Цель 5: nazar_spider_done: completion_condition; nazar_volna: target_story_id (configs/gameplay/tasks_akill.xml:4293)
- Эффекты callback (не гарантированная награда): gives_item bomba_big count=15 (scripts/akill/nazar_spider.script:3); gives_item detonator count=1 (scripts/akill/nazar_spider.script:4)

## Перевозчик — kalinin_box
- Источник: configs/gameplay/tasks_akill.xml:4699.
- Локации: atp_for_test22.
- Запуск через info: kalinin_box_start.
- Цель 0: kalinin_box_done: completion_condition; kalinin_box_fail: fail_condition (configs/gameplay/tasks_akill.xml:4701)
- Цель 1: kalinin_box_have: completion_condition (configs/gameplay/tasks_akill.xml:4708)
- Цель 2: kalinin_box_peregon: completion_condition (configs/gameplay/tasks_akill.xml:4712)
- Цель 3: kalinin_box_done: completion_condition; atp_kalinin: target_story_id (configs/gameplay/tasks_akill.xml:4716)

## Перевёртыши — adrenalin_obves
- Источник: configs/gameplay/tasks_akill.xml:4327.
- Локации: l03_agroprom.
- Запуск через info: adrenalin_obves_start.
- Цель 0: adrenalin_obves_done: completion_condition (configs/gameplay/tasks_akill.xml:4329)
- Цель 1: adrenalin_obves.adrenalin_obves_have: completion_condition (configs/gameplay/tasks_akill.xml:4335)
- Цель 2: adrenalin_obves.adrenalin_xrail_have: completion_condition (configs/gameplay/tasks_akill.xml:4339)
- Цель 3: adrenalin_obves_done: completion_condition; agro_adrenalin: target_story_id (configs/gameplay/tasks_akill.xml:4343)
- Явные предметы: magpul_afg count=3 (scripts/akill/adrenalin_obves.script:21); periscope count=3 (scripts/akill/adrenalin_obves.script:20); tactic_fonar count=3 (scripts/akill/adrenalin_obves.script:19); shotgun_reload count=1 (scripts/akill/adrenalin_obves.script:27)

## Перегон — ugon_baggi
- Источник: configs/gameplay/tasks_akill.xml:3992.
- Локации: l01_escape.
- Запуск через info: ugon_baggi_start.
- Цель 0: ugon_baggi_done: completion_condition (configs/gameplay/tasks_akill.xml:3994)
- Цель 1: ugon_baggi_have: completion_condition (configs/gameplay/tasks_akill.xml:4000)
- Цель 2: ugon_baggi_done: completion_condition; Escape_Trader: target_story_id (configs/gameplay/tasks_akill.xml:4004)

## Печатная машинка — ziklop_mashinka
- Источник: configs/gameplay/tasks_akill.xml:4119.
- Локации: aver.
- Запуск через info: ziklop_mashinka_start.
- Цель 0: ziklop_mashinka_done: completion_condition (configs/gameplay/tasks_akill.xml:4121)
- Цель 1: ziklop_mashinka.ziklop_mashinka_have: completion_condition (configs/gameplay/tasks_akill.xml:4127)
- Цель 2: kontrik_babka_dead: completion_condition (configs/gameplay/tasks_akill.xml:4131)
- Цель 3: ziklop_mashinka_done: completion_condition (configs/gameplay/tasks_akill.xml:4135)
- Явные предметы: pechat_mashinka count=default_or_computed (scripts/akill/ziklop_mashinka.script:20)

## Плейбой-майор — hamster_kuznec6
- Источник: configs/gameplay/tasks_akill.xml:380.
- Локации: l01_escape.
- Запуск через info: hamster_kuznec6_start.
- Цель 0: hamster_kuznec6_done: completion_condition (configs/gameplay/tasks_akill.xml:382)
- Цель 1: hamster_kuznec6.hamster_kuznec6_have: completion_condition (configs/gameplay/tasks_akill.xml:388)
- Цель 2: hamster_kuznec6_done: completion_condition; esc_kuznetsov: target_story_id (configs/gameplay/tasks_akill.xml:392)
- Явные предметы: playboy1 count=1 (scripts/akill/hamster_kuznec6.script:4); playboy11 count=1 (scripts/akill/hamster_kuznec6.script:13); playboy12 count=1 (scripts/akill/hamster_kuznec6.script:14); playboy13 count=1 (scripts/akill/hamster_kuznec6.script:15); playboy2 count=1 (scripts/akill/hamster_kuznec6.script:5); playboy3 count=1 (scripts/akill/hamster_kuznec6.script:6); playboy4 count=1 (scripts/akill/hamster_kuznec6.script:7); playboy5 count=1 (scripts/akill/hamster_kuznec6.script:8); playboy6 count=1 (scripts/akill/hamster_kuznec6.script:9); playboy7 count=1 (scripts/akill/hamster_kuznec6.script:10); playboy8 count=1 (scripts/akill/hamster_kuznec6.script:11); playboy9 count=1 (scripts/akill/hamster_kuznec6.script:12)

## Плечом к плечу — angar_oborona
- Источник: configs/gameplay/tasks_akill.xml:1245.
- Локации: l01_escape, l02_garbage.
- Запуск через info: angar_oborona_start.
- Цель 0: angar_kulinar_have: completion_condition (configs/gameplay/tasks_akill.xml:1247)
- Цель 1: angar_prapor_have: completion_condition; gar_spot_dolg_blokpost: target_story_id (configs/gameplay/tasks_akill.xml:1253)
- Цель 2: angar_fanat_have: completion_condition; esc_lager_leader: target_story_id (configs/gameplay/tasks_akill.xml:1259)
- Цель 3: angar_kulinar: completion_condition; amk_artem_kulinar: target_story_id (configs/gameplay/tasks_akill.xml:1265)
- Цель 4: angar_kulinar_have: completion_condition; amk_artem_kulinar: target_story_id (configs/gameplay/tasks_akill.xml:1271)

## По следам Следопыта — sledopyt_sled
- Источник: configs/gameplay/tasks_akill.xml:1455.
- Локации: не подтверждено.
- Запуск через info: sledopyt_sled_start.
- Цель 0: sledopyt_bomba.sledopyt_sled_have: completion_condition (configs/gameplay/tasks_akill.xml:1457)
- Цель 1: sledopyt_bomba.sledopyt_sled_have: completion_condition (configs/gameplay/tasks_akill.xml:1463)
- Явные предметы: flash_sledopyt count=1 (scripts/akill/sledopyt_bomba.script:11)

## По ту сторону волков — aaz_oboroten
- Источник: configs/gameplay/tasks_akill.xml:2666.
- Локации: не подтверждено.
- Запуск через info: living_dead_done.
- Цель 0: aaz_oboroten_done: completion_condition (configs/gameplay/tasks_akill.xml:2668)
- Цель 1: aaz_oboroten.oboroten_dead: completion_condition (configs/gameplay/tasks_akill.xml:2674)
- Цель 2: aaz_oboroten_done: completion_condition; aaz_upi: target_story_id (configs/gameplay/tasks_akill.xml:2678)

## Побег из Зоны — fotograf_pobeg
- Источник: configs/gameplay/tasks_akill.xml:1047.
- Локации: не подтверждено.
- Запуск через info: fotograf_pobeg_start.
- Цель 0: fotograf_pobeg_done: completion_condition (configs/gameplay/tasks_akill.xml:1049)
- Цель 1: kuznec_dogovor_done: completion_condition (configs/gameplay/tasks_akill.xml:1055)
- Цель 2: fotograf_pobeg.fotograf_pobeg_have: completion_condition (configs/gameplay/tasks_akill.xml:1059)
- Цель 3: fotograf_pobeg_done: completion_condition; fotograf_npc: target_story_id (configs/gameplay/tasks_akill.xml:1063)
- Явные предметы: af_black_angel count=default_or_computed (scripts/akill/fotograf_pobeg.script:5); af_kol_4 count=default_or_computed (scripts/akill/fotograf_pobeg.script:8); af_phantom count=default_or_computed (scripts/akill/fotograf_pobeg.script:6); af_serafim count=default_or_computed (scripts/akill/fotograf_pobeg.script:7); det_artefact_indy count=default_or_computed (scripts/akill/fotograf_pobeg.script:9); detector_simple count=default_or_computed (scripts/akill/fotograf_pobeg.script:10); treasure_item count=3 (scripts/akill/fotograf_pobeg.script:4)

## Под прицелом — akill_vision
- Источник: configs/gameplay/tasks_akill.xml:1603.
- Локации: не подтверждено.
- Запуск через info: mercenary_dogovor_start.
- Цель 0: akill_vision_done: completion_condition (configs/gameplay/tasks_akill.xml:1605)
- Цель 1: akill_vision_spawn: completion_condition (configs/gameplay/tasks_akill.xml:1611)
- Цель 2: akill_vision.monolith_invisible_have1: completion_condition (configs/gameplay/tasks_akill.xml:1615)
- Цель 3: akill_vision.monolith_invisible_have2: completion_condition (configs/gameplay/tasks_akill.xml:1619)
- Цель 4: akill_vision.monolith_invisible_have3: completion_condition (configs/gameplay/tasks_akill.xml:1623)
- Цель 5: akill_vision.monolith_invisible_have4: completion_condition (configs/gameplay/tasks_akill.xml:1627)
- Цель 6: akill_vision.nv_bad_have: completion_condition (configs/gameplay/tasks_akill.xml:1631)
- Цель 7: akill_vision.akill_vision_have: completion_condition; akill_vision_have: gives_on_completion (configs/gameplay/tasks_akill.xml:1635)
- Цель 8: akill_vision.vihlop_camo_dead: completion_condition (configs/gameplay/tasks_akill.xml:1640)
- Цель 9: akill_vision_done: completion_condition; akill_npc: target_story_id (configs/gameplay/tasks_akill.xml:1644)
- Явные предметы: nightscope count=default_or_computed (scripts/akill/akill_vision.script:75); nv_bad count=15 (scripts/akill/akill_vision.script:66); wpn_gungauss_gp count=1 (scripts/akill/mercenary_dogovor.script:3)
- Эффекты callback (не гарантированная награда): gives_item ammo_8.6x70_jsp count=2 (scripts/akill/akill_vision.script:4); gives_item wpn_vihlop_camo_quest count=1 (scripts/akill/akill_vision.script:3)

## Подарок друга — krest_zapas
- Источник: configs/gameplay/tasks_akill.xml:936.
- Локации: aver.
- Запуск через info: krest_zapas_start.
- Цель 0: krest_zapas_done: completion_condition (configs/gameplay/tasks_akill.xml:938)
- Цель 1: krest_zapas.krest_zapas_have: completion_condition (configs/gameplay/tasks_akill.xml:944)
- Цель 2: krest_zapas_done: completion_condition; land_medik: target_story_id (configs/gameplay/tasks_akill.xml:948)
- Явные предметы: zajigalka count=default_or_computed (scripts/akill/krest_zapas.script:64)

## Подготовка к волне — noi_pripas
- Источник: configs/gameplay/tasks_akill.xml:2375.
- Локации: не подтверждено.
- Запуск через info: noi_dovod_done.
- Цель 0: noi_pripas_done: completion_condition (configs/gameplay/tasks_akill.xml:2377)
- Цель 1: noi_dovod.noi_pripas_have: completion_condition (configs/gameplay/tasks_akill.xml:2383)
- Цель 2: noi_pripas_done: completion_condition; noi_npc: target_story_id (configs/gameplay/tasks_akill.xml:2387)
- Явные предметы: af_life_heart count=2 (scripts/akill/noi_dovod.script:52); treasure_item count=50 (scripts/akill/noi_dovod.script:52)

## Подзарядка — docent_chimera
- Источник: configs/gameplay/tasks_akill.xml:4471.
- Локации: l05_bar.
- Запуск через info: docent_chimera_start.
- Цель 0: docent_chimera_done: completion_condition (configs/gameplay/tasks_akill.xml:4473)
- Цель 1: docent_chimera.docent_chimera_have: completion_condition; docent_chimera_have: gives_on_completion (configs/gameplay/tasks_akill.xml:4479)
- Цель 2: docent_chimera_done: completion_condition; bar_docent: target_story_id (configs/gameplay/tasks_akill.xml:4484)
- Явные предметы: docent_acumm count=26 (scripts/akill/docent_chimera.script:17); block_turret count=1 (scripts/akill/turret_kep.script:14)
- Эффекты callback (не гарантированная награда): gives_item af_dummy_battery count=2 (scripts/akill/docent_chimera.script:13); removes_item block_turret count=1 (scripts/akill/docent_chimera.script:3)

## Подрыв — buusty_gigant
- Источник: configs/gameplay/tasks_akill.xml:4617.
- Локации: zaton.
- Запуск через info: buusty_gigant_start.
- Цель 0: buusty_gigant_done: completion_condition (configs/gameplay/tasks_akill.xml:4619)
- Цель 1: buusty_gigant_find: completion_condition (configs/gameplay/tasks_akill.xml:4625)
- Цель 2: buusty_gigant_have: completion_condition (configs/gameplay/tasks_akill.xml:4629)
- Цель 3: buusty_gigant_done: completion_condition; buusty_zaton: target_story_id (configs/gameplay/tasks_akill.xml:4633)
- Эффекты callback (не гарантированная награда): gives_item ammo_12x70_kart count=3 (scripts/akill/buusty_gigant.script:42); gives_item bomba_big count=14 (scripts/akill/buusty_gigant.script:41)

## Подрывник — jila_saper
- Источник: configs/gameplay/tasks_akill.xml:5819.
- Локации: l04_darkvalley.
- Запуск через info: jila_saper_start.
- Цель 0: jila_saper_done: completion_condition (configs/gameplay/tasks_akill.xml:5821)
- Цель 1: ratcatcher_gta.jila_saper_have: completion_condition (configs/gameplay/tasks_akill.xml:5827)
- Цель 2: jila_saper_done: completion_condition; val_bandit_trader: target_story_id (configs/gameplay/tasks_akill.xml:5831)

## Поединок гигантов — ohota_gigant
- Источник: configs/gameplay/tasks_akill.xml:887.
- Локации: atp_for_test22.
- Запуск через info: ohota_gigant_start.
- Цель 0: ohota_gigant_done: completion_condition; ohota_gigant_fail: fail_condition (configs/gameplay/tasks_akill.xml:889)
- Цель 1: ohota_gigant_dead: completion_condition (configs/gameplay/tasks_akill.xml:896)
- Цель 2: ohota_gigant_done: completion_condition; atp_kalinin: target_story_id (configs/gameplay/tasks_akill.xml:900)
- Эффекты callback (не гарантированная награда): gives_item mutant_gigant_cocoon count=1 (scripts/akill/ohota_gigant.script:16)

## Поиск комплектующих — new_gp
- Источник: configs/gameplay/tasks_akill.xml:1356.
- Локации: l05_bar.
- Запуск через info: izdelie_gp_done.
- Цель 0: new_gp_give: completion_condition (configs/gameplay/tasks_akill.xml:1358)
- Цель 1: izdelie_gp.new_gp_have: completion_condition (configs/gameplay/tasks_akill.xml:1364)
- Цель 2: new_gp_done: completion_condition; bar_docent: target_story_id (configs/gameplay/tasks_akill.xml:1368)
- Цель 3: new_gp_give: completion_condition; bar_docent: target_story_id (configs/gameplay/tasks_akill.xml:1374)
- Явные предметы: flash_akill count=1 (scripts/akill/izdelie_gp.script:13); flash_partizan count=1 (scripts/akill/izdelie_gp.script:16); flash_phantom count=1 (scripts/akill/izdelie_gp.script:14); flash_sledopyt count=1 (scripts/akill/izdelie_gp.script:15); flash_virus count=1 (scripts/akill/izdelie_gp.script:17); prototip_gp count=1 (scripts/akill/izdelie_gp.script:12); wpn_gauss count=2 (scripts/akill/izdelie_gp.script:41); af_dummy_battery count=3 (scripts/akill/izdelie_gp.script:39); af_electra_flash count=3 (scripts/akill/izdelie_gp.script:38); art_acumm count=6 (scripts/akill/izdelie_gp.script:40)
- Эффекты callback (не гарантированная награда): removes_item flash_akill count=1 (scripts/akill/izdelie_gp.script:21); removes_item flash_partizan count=1 (scripts/akill/izdelie_gp.script:24); removes_item flash_phantom count=1 (scripts/akill/izdelie_gp.script:22); removes_item flash_sledopyt count=1 (scripts/akill/izdelie_gp.script:23); removes_item flash_virus count=1 (scripts/akill/izdelie_gp.script:25); removes_item prototip_gp count=1 (scripts/akill/izdelie_gp.script:20)

## Пороховая бочка — volna_diversya
- Источник: configs/gameplay/tasks_akill.xml:2844.
- Локации: l05_bar.
- Запуск через info: volna_diversya_start.
- Цель 0: volna_diversya_done: completion_condition (configs/gameplay/tasks_akill.xml:2846)
- Цель 1: info_scaner_1: completion_condition (configs/gameplay/tasks_akill.xml:2852)
- Цель 2: info_scaner_2: completion_condition (configs/gameplay/tasks_akill.xml:2856)
- Цель 3: info_scaner_3: completion_condition (configs/gameplay/tasks_akill.xml:2860)
- Цель 4: info_scaner_4: completion_condition (configs/gameplay/tasks_akill.xml:2864)
- Цель 5: info_scaner_5: completion_condition (configs/gameplay/tasks_akill.xml:2868)
- Цель 6: volna_diversya_done: completion_condition; bar_dolg_general_voronin: target_story_id (configs/gameplay/tasks_akill.xml:2872)
- Явные предметы: diversya_detonator count=5 (scripts/akill/volna_voronin.script:37); diversya_pda count=1 (scripts/akill/volna_voronin.script:37)
- Эффекты callback (не гарантированная награда): removes_item diversya_detonator count=5 (scripts/akill/volna_voronin.script:42); removes_item diversya_pda count=1 (scripts/akill/volna_voronin.script:43)

## Потерявшийся — krest_boar
- Источник: configs/gameplay/tasks_akill.xml:4566.
- Локации: puzir.
- Запуск через info: krest_boar_start.
- Цель 0: krest_boar_done: completion_condition; krest_boar_fail: fail_condition (configs/gameplay/tasks_akill.xml:4568)
- Цель 1: krest_boar_find: completion_condition (configs/gameplay/tasks_akill.xml:4575)
- Цель 2: krest_boar_have: completion_condition (configs/gameplay/tasks_akill.xml:4579)
- Цель 3: krest_boar_done: completion_condition; puzir_crest: target_story_id (configs/gameplay/tasks_akill.xml:4583)

## Практическая стрельба — borov_bottle2
- Источник: configs/gameplay/tasks_akill.xml:4808.
- Локации: l04_darkvalley.
- Запуск через info: borov_bottle2_start.
- Цель 0: borov_bottle2_done: completion_condition (configs/gameplay/tasks_akill.xml:4810)
- Цель 1: borov_bottle2_spawn: completion_condition (configs/gameplay/tasks_akill.xml:4816)
- Цель 2: borov_bottle2_have: completion_condition; borov_target_fail: fail_condition (configs/gameplay/tasks_akill.xml:4820)
- Цель 3: borov_bottle2_done: completion_condition; val_borov: target_story_id (configs/gameplay/tasks_akill.xml:4825)

## Приказано уничтожить — kuznecov_ugroza2
- Источник: configs/gameplay/tasks_akill.xml:4918.
- Локации: l01_escape.
- Запуск через info: kuznecov_ugroza2.
- Цель 0: kuznecov_ugroza2_done: completion_condition (configs/gameplay/tasks_akill.xml:4920)
- Цель 1: info_convoy_1: completion_condition (configs/gameplay/tasks_akill.xml:4926)
- Цель 2: info_convoy_2: completion_condition (configs/gameplay/tasks_akill.xml:4930)
- Цель 3: info_convoy_3: completion_condition (configs/gameplay/tasks_akill.xml:4934)
- Цель 4: info_convoy_4: completion_condition (configs/gameplay/tasks_akill.xml:4938)
- Цель 5: info_convoy_5: completion_condition (configs/gameplay/tasks_akill.xml:4942)
- Цель 6: info_convoy_6: completion_condition (configs/gameplay/tasks_akill.xml:4946)
- Цель 7: kuznecov_ugroza2_done: completion_condition; esc_kuznetsov: target_story_id (configs/gameplay/tasks_akill.xml:4950)
- Эффекты callback (не гарантированная награда): gives_item ammo_og-7b count=2 (scripts/akill/kuznecov_ugroza2.script:3)

## Приманка — akim_test
- Источник: configs/gameplay/tasks_akill.xml:5367.
- Локации: l01_escape.
- Запуск через info: akim_test_start.
- Цель 0: akim_test_done: completion_condition (configs/gameplay/tasks_akill.xml:5369)
- Цель 1: test_caps.mosquito_bald_have: completion_condition (configs/gameplay/tasks_akill.xml:5375)
- Цель 2: test_caps.gravi_have: completion_condition (configs/gameplay/tasks_akill.xml:5379)
- Цель 3: test_caps.mincer_have: completion_condition (configs/gameplay/tasks_akill.xml:5383)
- Цель 4: test_caps.electra_have: completion_condition (configs/gameplay/tasks_akill.xml:5387)
- Цель 5: test_caps.zharka_have: completion_condition (configs/gameplay/tasks_akill.xml:5391)
- Цель 6: test_caps.ice_have: completion_condition (configs/gameplay/tasks_akill.xml:5395)
- Цель 7: akim_test_done: completion_condition; esc_akim: target_story_id (configs/gameplay/tasks_akill.xml:5399)
- Эффекты callback (не гарантированная награда): gives_item action_camera count=1 (scripts/akill/test_caps.script:43); gives_item caps_electra count=1 (scripts/akill/test_caps.script:40); gives_item caps_gravi count=1 (scripts/akill/test_caps.script:38); gives_item caps_ice count=1 (scripts/akill/test_caps.script:42); gives_item caps_mincer count=1 (scripts/akill/test_caps.script:39); gives_item caps_mosquito_bald count=1 (scripts/akill/test_caps.script:37); gives_item caps_zharka count=1 (scripts/akill/test_caps.script:41)

## Проверка на прочность — viking_proverka
- Источник: configs/gameplay/tasks_akill.xml:3150.
- Локации: l05_bar.
- Запуск через info: viking_proverka_start.
- Цель 0: viking_proverka_done: completion_condition; viking_proverka_fail: fail_condition (configs/gameplay/tasks_akill.xml:3152)
- Цель 1: viking_proverka_have: completion_condition (configs/gameplay/tasks_akill.xml:3159)
- Цель 2: ivancov_proverka_done: completion_condition; bar_dolg_captain_ivancov: target_story_id (configs/gameplay/tasks_akill.xml:3163)
- Цель 3: viking_proverka_done: completion_condition (configs/gameplay/tasks_akill.xml:3169)
- Эффекты callback (не гарантированная награда): removes_item ammo_12x70_kart count=5 (scripts/akill/viking_proverka.script:13)

## Пропавший сержант — hamster_kuznec1
- Источник: configs/gameplay/tasks_akill.xml:253.
- Локации: l01_escape.
- Запуск через info: hamster_kuznec1_start.
- Цель 0: hamster_kuznec1_done: completion_condition (configs/gameplay/tasks_akill.xml:255)
- Цель 1: hamster_kuznec1.hamster_kuznec1_have: completion_condition (configs/gameplay/tasks_akill.xml:261)
- Цель 2: hamster_kuznec1_done: completion_condition; esc_kuznetsov: target_story_id (configs/gameplay/tasks_akill.xml:265)
- Явные предметы: sergeant_counter count=default_or_computed (scripts/akill/hamster_kuznec1.script:14)

## Прорыв — borman_turret
- Источник: configs/gameplay/tasks_akill.xml:4169.
- Локации: limansk.
- Запуск через info: borman_turret_start.
- Цель 0: borman_turret_done: completion_condition (configs/gameplay/tasks_akill.xml:4171)
- Цель 1: ohota_btr1_dead: completion_condition (configs/gameplay/tasks_akill.xml:4177)
- Цель 2: ohota_btr2_dead: completion_condition (configs/gameplay/tasks_akill.xml:4181)
- Цель 3: ohota_btr3_dead: completion_condition (configs/gameplay/tasks_akill.xml:4185)
- Цель 4: ohota_btr4_dead: completion_condition (configs/gameplay/tasks_akill.xml:4189)
- Цель 5: ohota_btr5_dead: completion_condition (configs/gameplay/tasks_akill.xml:4193)
- Цель 6: borman_turret_done: completion_condition; borman: target_story_id (configs/gameplay/tasks_akill.xml:4197)

## Противоядие — grom_poison
- Источник: configs/gameplay/tasks_akill.xml:1940.
- Локации: l11_pripyat, marsh.
- Запуск через info: grom_poison_start.
- Цель 0: taynik_bandit_x18_start: completion_condition (configs/gameplay/tasks_akill.xml:1942)
- Цель 1: grom_poison.grom_smoke_have: completion_condition (configs/gameplay/tasks_akill.xml:1948)
- Цель 2: kalmyk_poison: completion_condition; kalmyak: target_story_id (configs/gameplay/tasks_akill.xml:1952)
- Цель 3: grom_poison.grom_poison_have: completion_condition (configs/gameplay/tasks_akill.xml:1958)
- Цель 4: grom_poison.flower_darkscape_have: completion_condition (configs/gameplay/tasks_akill.xml:1962)
- Цель 5: kalmyk_poison_done: completion_condition; kalmyak: target_story_id (configs/gameplay/tasks_akill.xml:1966)
- Цель 6: grom_poison_done: completion_condition; Doktor: target_story_id (configs/gameplay/tasks_akill.xml:1972)
- Цель 7: doctor_poison: completion_condition; Doktor: target_story_id (configs/gameplay/tasks_akill.xml:1978)
- Цель 8: taynik_bandit_x18_start: completion_condition; grom_npc: target_story_id (configs/gameplay/tasks_akill.xml:1984)
- Явные предметы: flower_ameliya count=1 (scripts/akill/grom_poison.script:72); stinger_sting count=5 (scripts/akill/grom_poison.script:90); smoke_bomba count=15 (scripts/akill/grom_poison.script:16)

## Прототип армейского бронекостюма — new_prototip
- Источник: configs/gameplay/tasks_akill.xml:689.
- Локации: marsh.
- Запуск через info: new_prototip_start.
- Цель 0: old_prototip_done: completion_condition (configs/gameplay/tasks_akill.xml:691)
- Цель 1: sviblov_ugroza.new_prototip_have: completion_condition (configs/gameplay/tasks_akill.xml:697)
- Цель 2: new_prototip_done: completion_condition; marsh_remont: target_story_id (configs/gameplay/tasks_akill.xml:701)
- Цель 3: old_prototip_done: completion_condition; marsh_remont: target_story_id (configs/gameplay/tasks_akill.xml:707)
- Явные предметы: gagarin_outfit count=default_or_computed (scripts/akill/sviblov_ugroza.script:70)

## Пси-фактор — fantoms_pda
- Источник: configs/gameplay/tasks_akill.xml:2190.
- Локации: l08_yantar.
- Запуск через info: fantoms_saharov.
- Цель 0: fantoms_pda_done: completion_condition (configs/gameplay/tasks_akill.xml:2192)
- Цель 1: psydog_phantom_use: completion_condition (configs/gameplay/tasks_akill.xml:2198)
- Цель 2: psydog_phantom_dead: completion_condition (configs/gameplay/tasks_akill.xml:2202)
- Цель 3: fantoms_pda_have: completion_condition; yan_general_ecolog: target_story_id (configs/gameplay/tasks_akill.xml:2206)
- Цель 4: fantoms_pda_done: completion_condition; akill_npc: target_story_id (configs/gameplay/tasks_akill.xml:2212)
- Явные предметы: spekulyant_pda count=1 (scripts/akill/fantoms_pda.script:9)
- Эффекты callback (не гарантированная награда): gives_item psydog_helmet count=1 (scripts/akill/fantoms_pda.script:13); removes_item spekulyant_pda count=1 (scripts/akill/fantoms_pda.script:12)

## Радиодетали — docent_detail
- Источник: configs/gameplay/tasks_akill.xml:622.
- Локации: l05_bar.
- Запуск через info: docent_detail_start.
- Цель 0: docent_detail_done: completion_condition (configs/gameplay/tasks_akill.xml:624)
- Цель 1: saharov_obrazec.docent_detail_have: completion_condition (configs/gameplay/tasks_akill.xml:630)
- Цель 2: docent_detail_done: completion_condition; bar_docent: target_story_id (configs/gameplay/tasks_akill.xml:634)
- Явные предметы: akill_condensators count=1 (scripts/akill/saharov_obrazec.script:4); akill_kanifol count=1 (scripts/akill/saharov_obrazec.script:5); akill_textolite count=5 (scripts/akill/saharov_obrazec.script:7); akill_transistors count=1 (scripts/akill/saharov_obrazec.script:6); akill_wire count=4 (scripts/akill/saharov_obrazec.script:8)

## Радиоподавление — docent_silence
- Источник: configs/gameplay/tasks_akill.xml:4751.
- Локации: l05_bar.
- Запуск через info: docent_silence_start.
- Цель 0: docent_art_start: completion_condition (configs/gameplay/tasks_akill.xml:4753)
- Цель 1: info_mina_1: completion_condition (configs/gameplay/tasks_akill.xml:4759)
- Цель 10: info_mina_10: completion_condition (configs/gameplay/tasks_akill.xml:4795)
- Цель 11: docent_art_start: completion_condition; bar_docent: target_story_id (configs/gameplay/tasks_akill.xml:4799)
- Цель 2: info_mina_2: completion_condition (configs/gameplay/tasks_akill.xml:4763)
- Цель 3: info_mina_3: completion_condition (configs/gameplay/tasks_akill.xml:4767)
- Цель 4: info_mina_4: completion_condition (configs/gameplay/tasks_akill.xml:4771)
- Цель 5: info_mina_8: completion_condition (configs/gameplay/tasks_akill.xml:4775)
- Цель 6: info_mina_5: completion_condition (configs/gameplay/tasks_akill.xml:4779)
- Цель 7: info_mina_6: completion_condition (configs/gameplay/tasks_akill.xml:4783)
- Цель 8: info_mina_7: completion_condition (configs/gameplay/tasks_akill.xml:4787)
- Цель 9: info_mina_9: completion_condition (configs/gameplay/tasks_akill.xml:4791)

## Рандеву со смертью — poisk_partizan
- Источник: configs/gameplay/tasks_akill.xml:1490.
- Локации: не подтверждено.
- Запуск через info: poisk_partizan_start.
- Цель 0: mina_partizan.poisk_partizan_have: completion_condition (configs/gameplay/tasks_akill.xml:1492)
- Цель 1: mina_partizan.poisk_partizan_have: completion_condition (configs/gameplay/tasks_akill.xml:1498)
- Явные предметы: flash_partizan count=1 (scripts/akill/mina_partizan.script:13)

## Раритетное оружие — taynik_gila
- Источник: configs/gameplay/tasks_akill.xml:1895.
- Локации: l04_darkvalley.
- Запуск через info: taynik_gila_start.
- Цель 0: taynik_gila_done: completion_condition (configs/gameplay/tasks_akill.xml:1897)
- Цель 1: taynik_gila.metall_detector_have: completion_condition; metall_detector_have: gives_on_completion (configs/gameplay/tasks_akill.xml:1903)
- Цель 2: taynik_gila.hand_shovel_have: completion_condition (configs/gameplay/tasks_akill.xml:1908)
- Цель 3: taynik_gila_have: completion_condition (configs/gameplay/tasks_akill.xml:1912)
- Цель 4: taynik_gila_done: completion_condition; val_bandit_trader: target_story_id (configs/gameplay/tasks_akill.xml:1916)
- Явные предметы: wpn_hand_shovel count=1 (scripts/akill/taynik_gila.script:6); metall_detector count=1 (scripts/akill/taynik_gila.script:9)

## Расследование убийства — volna_barmen
- Источник: configs/gameplay/tasks_akill.xml:2945.
- Локации: l05_bar.
- Запуск через info: volna_barmen_start.
- Цель 0: volna_barmen_done: completion_condition (configs/gameplay/tasks_akill.xml:2947)
- Цель 1: barmen_dopros: completion_condition; bar_Barman: target_story_id (configs/gameplay/tasks_akill.xml:2953)
- Цель 10: ivancov_dopros: completion_condition; bar_dolg_captain_ivancov: target_story_id (configs/gameplay/tasks_akill.xml:3007)
- Цель 11: svidetel_dopros: completion_condition (configs/gameplay/tasks_akill.xml:3013)
- Цель 12: volna_barmen_have: completion_condition (configs/gameplay/tasks_akill.xml:3017)
- Цель 13: volna_barmen_done: completion_condition; bar_Barman: target_story_id (configs/gameplay/tasks_akill.xml:3021)
- Цель 2: garik_dopros: completion_condition; bar_bar_guard: target_story_id (configs/gameplay/tasks_akill.xml:2959)
- Цель 3: lysyi_dopros: completion_condition; bar_bar_lisiy: target_story_id (configs/gameplay/tasks_akill.xml:2965)
- Цель 4: freeman_dopros: completion_condition; rostok_stalker: target_story_id (configs/gameplay/tasks_akill.xml:2971)
- Цель 5: brom_dopros: completion_condition; bar_drunk_dolg: target_story_id (configs/gameplay/tasks_akill.xml:2977)
- Цель 6: hunter_dopros: completion_condition; bar_hunter: target_story_id (configs/gameplay/tasks_akill.xml:2983)
- Цель 7: informator_dopros: completion_condition; bar_bar_osvedomitel: target_story_id (configs/gameplay/tasks_akill.xml:2989)
- Цель 8: arny_dopros: completion_condition; bar_arena_locator: target_story_id (configs/gameplay/tasks_akill.xml:2995)
- Цель 9: zahar_dopros: completion_condition; stalker_green_zahar: target_story_id (configs/gameplay/tasks_akill.xml:3001)

## Рации для Долга — new_radios
- Источник: configs/gameplay/tasks_akill.xml:801.
- Локации: l05_bar.
- Запуск через info: new_radios_start.
- Цель 0: new_radios_done: completion_condition (configs/gameplay/tasks_akill.xml:803)
- Цель 1: new_radios.new_radios_have: completion_condition (configs/gameplay/tasks_akill.xml:809)
- Цель 2: new_radios_done: completion_condition; bar_dolg_general_voronin: target_story_id (configs/gameplay/tasks_akill.xml:813)
- Явные предметы: akill_radio count=8 (scripts/akill/new_radios.script:41)

## Резервный схрон — shurup_shron
- Источник: configs/gameplay/tasks_akill.xml:3176.
- Локации: l07_military.
- Запуск через info: shurup_shron_start.
- Цель 0: shurup_shron_done: completion_condition (configs/gameplay/tasks_akill.xml:3178)
- Цель 1: shurup_shron_have: completion_condition (configs/gameplay/tasks_akill.xml:3184)
- Цель 2: shurup_shron_done: completion_condition; mil_Svoboda_engineer: target_story_id (configs/gameplay/tasks_akill.xml:3188)
- Эффекты callback (не гарантированная награда): gives_item ammo_5.56x45_ss190 count=5 (scripts/akill/shurup_shron.script:6); gives_item ammo_7.62x51_fmj count=4 (scripts/akill/shurup_shron.script:5); gives_item conserva count=6 (scripts/akill/shurup_shron.script:3); gives_item grenade_rgd5 count=5 (scripts/akill/shurup_shron.script:4)

## Рейдеры — borov_reid
- Источник: configs/gameplay/tasks_akill.xml:1224.
- Локации: l04_darkvalley.
- Запуск через info: borov_reid_start.
- Цель 0: borov_reid_done: completion_condition (configs/gameplay/tasks_akill.xml:1226)
- Цель 1: angar_oborona.borov_reid_dead: completion_condition (configs/gameplay/tasks_akill.xml:1232)
- Цель 2: borov_reid_done: completion_condition; val_borov: target_story_id (configs/gameplay/tasks_akill.xml:1236)

## Ремонт БТР — remont_btr
- Источник: configs/gameplay/tasks_akill.xml:5462.
- Локации: l05_bar, l08_yantar.
- Запуск через info: dolg_btr_done.
- Цель 0: remont_btr_done: completion_condition (configs/gameplay/tasks_akill.xml:5464)
- Цель 1: dolg_btr.remont_btr_toolkit_have: completion_condition (configs/gameplay/tasks_akill.xml:5470)
- Цель 10: remont_btr_kruglov: completion_condition; yan_ecolog_help: target_story_id (configs/gameplay/tasks_akill.xml:5511)
- Цель 11: remont_btr_done: completion_condition; bar_dolg_general_voronin: target_story_id (configs/gameplay/tasks_akill.xml:5517)
- Цель 2: dolg_btr.remont_btr_kanistra_have: completion_condition (configs/gameplay/tasks_akill.xml:5474)
- Цель 3: dolg_btr.remont_btr_akb_have: completion_condition (configs/gameplay/tasks_akill.xml:5478)
- Цель 4: petrenko_compas_start: completion_condition; bar_dolg_petrenko: target_story_id (configs/gameplay/tasks_akill.xml:5482)
- Цель 5: petrenko_compas_done: completion_condition; bar_dolg_petrenko: target_story_id (configs/gameplay/tasks_akill.xml:5488)
- Цель 6: dolg_btr.remont_btr_toolkit_use: completion_condition (configs/gameplay/tasks_akill.xml:5494)
- Цель 7: dolg_btr.remont_btr_kanistra_use: completion_condition; remont_btr_kanistra_use: gives_on_completion (configs/gameplay/tasks_akill.xml:5498)
- Цель 8: remont_btr_akb_use: completion_condition (configs/gameplay/tasks_akill.xml:5503)
- Цель 9: remont_btr_peregon: completion_condition (configs/gameplay/tasks_akill.xml:5507)
- Явные предметы: car_akb count=1 (scripts/akill/dolg_btr.script:46); amk_kanistra count=4 (scripts/akill/dolg_btr.script:43); voen3_toolkit count=default_or_computed (scripts/akill/dolg_btr.script:40)

## Ретранслятор — taynik_dragunov
- Источник: configs/gameplay/tasks_akill.xml:2267.
- Локации: не подтверждено.
- Запуск через info: mera_kogot_done.
- Цель 0: mera_kogot.find_retrans_have: completion_condition (configs/gameplay/tasks_akill.xml:2269)
- Цель 1: mera_kogot.find_retrans_have: completion_condition (configs/gameplay/tasks_akill.xml:2275)
- Явные предметы: retranslator count=default_or_computed (scripts/akill/mera_kogot.script:57)
- Эффекты callback (не гарантированная награда): gives_item ammo_17x83 count=3 (scripts/akill/mera_kogot.script:54); gives_item wpn_stutzer_m1 count=default_or_computed (scripts/akill/mera_kogot.script:53); gives_item device_pda_npc count=1 (scripts/akill/mera_kogot.script:48)

## С небес на землю — volna_bpla
- Источник: configs/gameplay/tasks_akill.xml:2729.
- Локации: l01_escape.
- Запуск через info: volna_bpla_start.
- Цель 0: volna_bpla_done: completion_condition (configs/gameplay/tasks_akill.xml:2731)
- Цель 1: volna_bpla.volna_bpla_have: completion_condition (configs/gameplay/tasks_akill.xml:2737)
- Цель 2: volna_bpla_done: completion_condition; Escape_Trader: target_story_id (configs/gameplay/tasks_akill.xml:2741)
- Явные предметы: hardware count=default_or_computed (scripts/akill/volna_bpla.script:18)

## Сапёр — fanat_saper
- Источник: configs/gameplay/tasks_akill.xml:5408.
- Локации: l01_escape.
- Запуск через info: fanat_saper_start.
- Цель 0: fanat_saper_done: completion_condition (configs/gameplay/tasks_akill.xml:5410)
- Цель 1: fanat_saper.fanat_saper_have: completion_condition (configs/gameplay/tasks_akill.xml:5416)
- Цель 2: fanat_saper.fanat_saper_have_use: completion_condition (configs/gameplay/tasks_akill.xml:5420)
- Цель 3: fanat_saper_end: completion_condition (configs/gameplay/tasks_akill.xml:5424)
- Цель 4: fanat_saper_use: completion_condition (configs/gameplay/tasks_akill.xml:5428)
- Цель 5: fanat_saper_done: completion_condition; esc_lager_leader: target_story_id (configs/gameplay/tasks_akill.xml:5432)
- Явные предметы: bomba_small count=8 (scripts/akill/fanat_saper.script:13); detonator count=1 (scripts/akill/fanat_saper.script:13)

## Сбежавшие — hamster_kuznec5
- Источник: configs/gameplay/tasks_akill.xml:355.
- Локации: l01_escape.
- Запуск через info: hamster_kuznec5_start.
- Цель 0: hamster_kuznec5_done: completion_condition (configs/gameplay/tasks_akill.xml:357)
- Цель 1: hor_npc_dead: completion_condition (configs/gameplay/tasks_akill.xml:363)
- Цель 2: koiot_npc_dead: completion_condition (configs/gameplay/tasks_akill.xml:367)
- Цель 3: hamster_kuznec5_done: completion_condition; esc_kuznetsov: target_story_id (configs/gameplay/tasks_akill.xml:371)

## Свой среди чужих — sviblov_ugroza
- Источник: configs/gameplay/tasks_akill.xml:668.
- Локации: marsh.
- Запуск через info: sviblov_ugroza_start.
- Цель 0: sviblov_ugroza_done: completion_condition (configs/gameplay/tasks_akill.xml:670)
- Цель 1: sviblov_ugroza.sviblov_ugroza_have: completion_condition (configs/gameplay/tasks_akill.xml:676)
- Цель 2: sviblov_ugroza_done: completion_condition; clear_scy_leader: target_story_id (configs/gameplay/tasks_akill.xml:680)
- Явные предметы: major_navigator count=default_or_computed (scripts/akill/sviblov_ugroza.script:11); secret_prikaz1 count=default_or_computed (scripts/akill/sviblov_ugroza.script:11)

## Сделка с наёмниками — mercenary_dogovor
- Источник: configs/gameplay/tasks_akill.xml:1653.
- Локации: не подтверждено.
- Запуск через info: akill_vision_done.
- Цель 0: mercenary_dogovor_find: completion_condition (configs/gameplay/tasks_akill.xml:1655)
- Цель 1: mercenary_dogovor_have: completion_condition (configs/gameplay/tasks_akill.xml:1661)
- Цель 2: mercenary_dogovor.mercenary_dogovor_find: completion_condition; mercenary_dogovor_find: gives_on_completion (configs/gameplay/tasks_akill.xml:1665)
- Явные предметы: nightscope count=default_or_computed (scripts/akill/akill_vision.script:75); nv_bad count=15 (scripts/akill/akill_vision.script:66); wpn_vihlop_camo_quest count=default_or_computed (scripts/akill/akill_vision.script:81); phantom_counter count=1 (scripts/akill/mercenary_dogovor.script:58)
- Эффекты callback (не гарантированная награда): gives_item ammo_408 count=2 (scripts/akill/akill_vision.script:88); removes_good_item wpn_vihlop_camo_quest count=1 (scripts/akill/akill_vision.script:87); removes_item nightscope count=default_or_computed (scripts/akill/akill_vision.script:85); removes_item nv_bad count=15 (scripts/akill/akill_vision.script:86)

## Сезон охоты — povar_crows
- Источник: configs/gameplay/tasks_akill.xml:4013.
- Локации: l07_military.
- Запуск через info: povar_crows_start.
- Цель 0: povar_crows_done: completion_condition (configs/gameplay/tasks_akill.xml:4015)
- Цель 1: plov_kulinar.povar_crows_have: completion_condition (configs/gameplay/tasks_akill.xml:4021)
- Цель 2: povar_crows_done: completion_condition; mil_Svoboda_cook: target_story_id (configs/gameplay/tasks_akill.xml:4025)
- Явные предметы: mutant_crow count=30 (scripts/akill/plov_kulinar.script:16); treasure_item count=1 (scripts/akill/plov_kulinar.script:18); vodka count=4 (scripts/akill/plov_kulinar.script:17)

## Секретный прототип — unknown_gp
- Источник: configs/gameplay/tasks_akill.xml:1383.
- Локации: не подтверждено.
- Запуск через info: unknown_gp_start.
- Цель 0: taynik_virus.unknown_gp_have: completion_condition (configs/gameplay/tasks_akill.xml:1385)
- Цель 1: taynik_virus.unknown_gp_have: completion_condition (configs/gameplay/tasks_akill.xml:1391)
- Явные предметы: prototip_gp count=1 (scripts/akill/taynik_virus.script:34)

## Сектор обстрела — fanat_minomet
- Источник: configs/gameplay/tasks_akill.xml:5084.
- Локации: l01_escape.
- Запуск через info: fanat_minomet_start.
- Цель 0: fanat_minomet_done: completion_condition (configs/gameplay/tasks_akill.xml:5086)
- Цель 1: fanat_minomet_btr: completion_condition (configs/gameplay/tasks_akill.xml:5092)
- Цель 2: info_convoy_1: completion_condition; info_convoy_4: completion_condition (configs/gameplay/tasks_akill.xml:5096)
- Цель 3: info_convoy_2: completion_condition; info_convoy_5: completion_condition (configs/gameplay/tasks_akill.xml:5101)
- Цель 4: info_convoy_3: completion_condition; info_convoy_6: completion_condition (configs/gameplay/tasks_akill.xml:5106)
- Цель 5: fanat_minomet.fanat_minomet_have: completion_condition; fanat_minomet_have: gives_on_completion (configs/gameplay/tasks_akill.xml:5111)
- Цель 6: darkscape_door_unlocked: completion_condition (configs/gameplay/tasks_akill.xml:5116)
- Цель 7: fanat_minomet.darkscape_pda_have: completion_condition; darkscape_pda_have: gives_on_completion (configs/gameplay/tasks_akill.xml:5120)
- Цель 8: fanat_minomet_done: completion_condition; esc_lager_leader: target_story_id (configs/gameplay/tasks_akill.xml:5125)
- Явные предметы: darkscape_pda count=1 (scripts/akill/fanat_minomet.script:59); darkscape_code_pda count=1 (scripts/akill/fanat_minomet.script:49)

## Секунды до смерти — saper_code
- Источник: configs/gameplay/tasks_akill.xml:2925.
- Локации: не подтверждено.
- Запуск через info: saper_code_start.
- Цель 0: saper_code_done: completion_condition; saper_code_fail: fail_condition (configs/gameplay/tasks_akill.xml:2927)
- Цель 1: saper_code_have: completion_condition (configs/gameplay/tasks_akill.xml:2934)
- Цель 2: saper_code_done: completion_condition (configs/gameplay/tasks_akill.xml:2938)

## Сканеры аномалий — sviblov_hostel
- Источник: configs/gameplay/tasks_akill.xml:2032.
- Локации: marsh.
- Запуск через info: sviblov_hostel.
- Цель 0: pda_zagadka_have: completion_condition; sviblov_hostel_fail: fail_condition (configs/gameplay/tasks_akill.xml:2034)
- Цель 1: info_use_scaner_1: completion_condition (configs/gameplay/tasks_akill.xml:2041)
- Цель 10: info_scaner_5: completion_condition (configs/gameplay/tasks_akill.xml:2077)
- Цель 11: pda_zagadka_have: completion_condition; clear_scy_leader: target_story_id (configs/gameplay/tasks_akill.xml:2081)
- Цель 2: info_scaner_1: completion_condition (configs/gameplay/tasks_akill.xml:2045)
- Цель 3: info_use_scaner_2: completion_condition (configs/gameplay/tasks_akill.xml:2049)
- Цель 4: info_scaner_2: completion_condition (configs/gameplay/tasks_akill.xml:2053)
- Цель 5: info_use_scaner_3: completion_condition (configs/gameplay/tasks_akill.xml:2057)
- Цель 6: info_scaner_3: completion_condition (configs/gameplay/tasks_akill.xml:2061)
- Цель 7: info_use_scaner_4: completion_condition (configs/gameplay/tasks_akill.xml:2065)
- Цель 8: info_scaner_4: completion_condition (configs/gameplay/tasks_akill.xml:2069)
- Цель 9: info_use_scaner_5: completion_condition (configs/gameplay/tasks_akill.xml:2073)
- Явные предметы: hostel_pda count=default_or_computed (scripts/akill/chertez_zagadka.script:36)
- Эффекты callback (не гарантированная награда): removes_item hostel_pda count=1 (scripts/akill/sviblov_hostel.script:3)

## Сквозь преграды — mina_partizan
- Источник: configs/gameplay/tasks_akill.xml:1505.
- Локации: не подтверждено.
- Запуск через info: mina_partizan_start.
- Цель 0: mina_partizan_have: completion_condition; mina_partizan_fail: fail_condition (configs/gameplay/tasks_akill.xml:1507)
- Цель 1: mina_partizan_have: completion_condition (configs/gameplay/tasks_akill.xml:1514)
- Цель 2: mina_partizan_have: completion_condition (configs/gameplay/tasks_akill.xml:1518)

## Склад горючего — sklad_barrel
- Источник: configs/gameplay/tasks_akill.xml:2328.
- Локации: не подтверждено.
- Запуск через info: sklad_barrel_start.
- Цель 0: sklad_barrel_done: completion_condition (configs/gameplay/tasks_akill.xml:2330)
- Цель 1: sklad_barrel.sklad_convoi_have: completion_condition (configs/gameplay/tasks_akill.xml:2336)
- Цель 2: sklad_barrel_have: completion_condition (configs/gameplay/tasks_akill.xml:2340)
- Цель 3: sklad_barrel_done: completion_condition; aaz_upi: target_story_id (configs/gameplay/tasks_akill.xml:2344)

## Скрытая угроза — kuznecov_ugroza
- Источник: configs/gameplay/tasks_akill.xml:4881.
- Локации: l01_escape.
- Запуск через info: kuznecov_ugroza.
- Цель 0: kuznecov_ugroza_done: completion_condition (configs/gameplay/tasks_akill.xml:4883)
- Цель 1: ohota_btr1_dead: completion_condition (configs/gameplay/tasks_akill.xml:4889)
- Цель 2: ohota_btr2_dead: completion_condition (configs/gameplay/tasks_akill.xml:4893)
- Цель 3: ohota_btr3_dead: completion_condition (configs/gameplay/tasks_akill.xml:4897)
- Цель 4: ohota_btr4_dead: completion_condition (configs/gameplay/tasks_akill.xml:4901)
- Цель 5: ohota_btr5_dead: completion_condition (configs/gameplay/tasks_akill.xml:4905)
- Цель 6: kuznecov_ugroza_done: completion_condition; esc_kuznetsov: target_story_id (configs/gameplay/tasks_akill.xml:4909)
- Эффекты callback (не гарантированная награда): gives_item wpn_shmel count=1 (scripts/akill/kuznecov_ugroza.script:8)

## Слежка — petrenko_compas
- Источник: configs/gameplay/tasks_akill.xml:5526.
- Локации: l05_bar.
- Запуск через info: petrenko_compas_start.
- Цель 0: petrenko_compas_done: completion_condition; petrenko_compas_fail: fail_condition (configs/gameplay/tasks_akill.xml:5528)
- Цель 1: petrenko_compas_begin: completion_condition (configs/gameplay/tasks_akill.xml:5535)
- Цель 2: petrenko_compas_have: completion_condition (configs/gameplay/tasks_akill.xml:5539)
- Цель 3: dolg_btr.petrenko_compas_have: completion_condition (configs/gameplay/tasks_akill.xml:5543)
- Цель 4: petrenko_compas_done: completion_condition; bar_dolg_petrenko: target_story_id (configs/gameplay/tasks_akill.xml:5547)
- Явные предметы: compas_petrenko count=default_or_computed (scripts/akill/dolg_btr.script:125); car_akb count=1 (scripts/akill/dolg_btr.script:46)
- Эффекты callback (не гарантированная награда): removes_item car_akb count=1 (scripts/akill/dolg_btr.script:92)

## Смертельная битва — mortal_kombat
- Источник: configs/gameplay/tasks_akill.xml:4959.
- Локации: l01_escape, l03_agroprom.
- Запуск через info: mortal_kombat_start.
- Цель 0: angar_fanat_have: completion_condition; mortal_kombat_fail: fail_condition (configs/gameplay/tasks_akill.xml:4961)
- Цель 1: mortal_kombat_spawn: completion_condition (configs/gameplay/tasks_akill.xml:4968)
- Цель 2: mortal_kombat.mortal_kombat_have: completion_condition; mortal_kombat_have: gives_on_completion (configs/gameplay/tasks_akill.xml:4972)
- Цель 3: mortal_kombat_done: completion_condition; Sherstuk: target_story_id (configs/gameplay/tasks_akill.xml:4977)
- Цель 4: angar_fanat_have: completion_condition; esc_lager_leader: target_story_id (configs/gameplay/tasks_akill.xml:4983)
- Явные предметы: omon_armor count=4 (scripts/akill/mortal_kombat.script:12)

## Смерть во плоти — ohota_kogot
- Источник: configs/gameplay/tasks_akill.xml:3967.
- Локации: не подтверждено.
- Запуск через info: ohota_kogot_start.
- Цель 0: ohota_kogot_done: completion_condition (configs/gameplay/tasks_akill.xml:3969)
- Цель 1: volna_day4_have: completion_condition (configs/gameplay/tasks_akill.xml:3975)
- Цель 2: ohota_kogot.ohota_kogot_have: completion_condition (configs/gameplay/tasks_akill.xml:3979)
- Цель 3: ohota_kogot_done: completion_condition; noi_npc: target_story_id (configs/gameplay/tasks_akill.xml:3983)
- Эффекты callback (не гарантированная награда): gives_item ammo_igl_new count=1 (scripts/akill/ohota_kogot.script:8); gives_item wpn_awm_new count=1 (scripts/akill/ohota_kogot.script:7)

## Сострадание — knife_krest
- Источник: configs/gameplay/tasks_akill.xml:1721.
- Локации: puzir.
- Запуск через info: knife_akill_krest.
- Цель 0: knife_akill_find: completion_condition; knife_akill_fail: fail_condition (configs/gameplay/tasks_akill.xml:1723)
- Цель 1: knife_akill.knife_akill_have: completion_condition (configs/gameplay/tasks_akill.xml:1730)
- Цель 2: knife_akill_find: completion_condition; puzir_crest: target_story_id (configs/gameplay/tasks_akill.xml:1734)
- Явные предметы: wpn_knif4 count=1 (scripts/akill/knife_akill.script:6)

## Старая икона — volna_zahar
- Источник: configs/gameplay/tasks_akill.xml:3087.
- Локации: l05_bar.
- Запуск через info: volna_zahar_start.
- Цель 0: volna_zahar_done: completion_condition (configs/gameplay/tasks_akill.xml:3089)
- Цель 1: volna_zahar.volna_zahar_have: completion_condition (configs/gameplay/tasks_akill.xml:3095)
- Цель 2: volna_zahar_done: completion_condition; stalker_green_zahar: target_story_id (configs/gameplay/tasks_akill.xml:3099)
- Явные предметы: icona count=default_or_computed (scripts/akill/volna_zahar.script:10)

## Старый друг — arny_kogot
- Источник: configs/gameplay/tasks_akill.xml:2221.
- Локации: не подтверждено.
- Запуск через info: arny_kogot_start.
- Цель 0: arny_kogot_have: completion_condition (configs/gameplay/tasks_akill.xml:2223)
- Цель 1: arny_kogot_have: completion_condition (configs/gameplay/tasks_akill.xml:2229)

## Странные цифры — pda_zagadka
- Источник: configs/gameplay/tasks_akill.xml:2013.
- Локации: не подтверждено.
- Запуск через info: chertez_zagadka_done.
- Цель 0: sviblov_hostel.pda_zagadka_done: completion_condition (configs/gameplay/tasks_akill.xml:2015)
- Цель 1: pda_zagadka_have: completion_condition (configs/gameplay/tasks_akill.xml:2021)
- Цель 2: sviblov_hostel.pda_zagadka_done: completion_condition (configs/gameplay/tasks_akill.xml:2025)
- Явные предметы: wpn_addon_sil_hostel count=default_or_computed (scripts/akill/sviblov_hostel.script:88)

## Страховка — taynik_dimak
- Источник: configs/gameplay/tasks_akill.xml:1398.
- Локации: не подтверждено.
- Запуск через info: dimak_toolkit_done.
- Цель 0: taynik_dimak_have: completion_condition (configs/gameplay/tasks_akill.xml:1400)
- Цель 1: dimak_decoder1_use: completion_condition; dimak_decoder2_use: completion_condition; dimak_decoder3_use: completion_condition (configs/gameplay/tasks_akill.xml:1406)
- Цель 2: taynik_dimak.taynik_dimak_have: completion_condition; taynik_dimak_have: gives_on_completion (configs/gameplay/tasks_akill.xml:1412)
- Явные предметы: voen1_toolkit count=default_or_computed (scripts/akill/greshnik_trap.script:9); wpn_rg6_m2 count=default_or_computed (scripts/akill/taynik_dimak.script:32)
- Эффекты callback (не гарантированная награда): gives_item ammo_17x83 count=3 (scripts/akill/greshnik_trap.script:20); removes_item voen1_toolkit count=default_or_computed (scripts/akill/greshnik_trap.script:12)

## Сумасшедший доктор — akill_kontr_labx16
- Источник: configs/gameplay/tasks_akill.xml:104.
- Локации: l05_bar.
- Запуск через info: ohota_yantar_done.
- Цель 0: akill_zahar_done: completion_condition (configs/gameplay/tasks_akill.xml:106)
- Цель 1: crazy_doktor: completion_condition (configs/gameplay/tasks_akill.xml:112)
- Цель 2: zahar_ohota.ohota_radar_done: completion_condition; ohota_labx16_done: gives_on_completion (configs/gameplay/tasks_akill.xml:116)
- Цель 3: akill_zahar_done: completion_condition; stalker_green_zahar: target_story_id (configs/gameplay/tasks_akill.xml:121)

## Схватка — lukash_ugroza
- Источник: configs/gameplay/tasks_akill.xml:5022.
- Локации: l07_military.
- Запуск через info: lukash_ugroza_start.
- Цель 0: lukash_ugroza_done: completion_condition (configs/gameplay/tasks_akill.xml:5024)
- Цель 1: info_convoy_1: completion_condition (configs/gameplay/tasks_akill.xml:5030)
- Цель 2: info_convoy_2: completion_condition (configs/gameplay/tasks_akill.xml:5034)
- Цель 3: info_convoy_3: completion_condition (configs/gameplay/tasks_akill.xml:5038)
- Цель 4: info_convoy_4: completion_condition (configs/gameplay/tasks_akill.xml:5042)
- Цель 5: info_convoy_5: completion_condition (configs/gameplay/tasks_akill.xml:5046)
- Цель 6: info_convoy_6: completion_condition (configs/gameplay/tasks_akill.xml:5050)
- Цель 7: lukash_ugroza_done: completion_condition; mil_Svoboda_leader: target_story_id (configs/gameplay/tasks_akill.xml:5054)
- Эффекты callback (не гарантированная награда): gives_item wpn_shmel count=2 (scripts/akill/lukash_ugroza.script:7)

## Тайна Скряги — skryga_taina
- Источник: configs/gameplay/tasks_akill.xml:2881.
- Локации: l07_military, zaton.
- Запуск через info: novikov_stop.
- Цель 0: skryga_taina_done: completion_condition (configs/gameplay/tasks_akill.xml:2883)
- Цель 1: skryga_slavka: completion_condition (configs/gameplay/tasks_akill.xml:2889)
- Цель 2: skryga_taina_done: completion_condition; Mil_Miser: target_story_id (configs/gameplay/tasks_akill.xml:2893)
- Явные предметы: psyhodelin count=default_or_computed (scripts/akill/skryga_taina.script:55)

## Тайник бандита — taynik_bandit_x18
- Источник: configs/gameplay/tasks_akill.xml:1925.
- Локации: l08_yantar.
- Запуск через info: taynik_bandit_x18_start.
- Цель 0: taynik_bandit_x18_have: completion_condition (configs/gameplay/tasks_akill.xml:1927)
- Цель 1: taynik_bandit_x18_have: completion_condition (configs/gameplay/tasks_akill.xml:1933)
- Явные предметы: anti_poison count=1 (scripts/akill/grom_poison.script:126)
- Эффекты callback (не гарантированная награда): gives_item device_pda_npc count=1 (scripts/akill/grom_poison.script:152); removes_item anti_poison count=1 (scripts/akill/grom_poison.script:151)

## Тайник Голема — taynik_golem
- Источник: configs/gameplay/tasks_akill.xml:3197.
- Локации: не подтверждено.
- Запуск через info: taynik_golem_start.
- Цель 0: taynik_golem.taynik_golem_have: completion_condition (configs/gameplay/tasks_akill.xml:3199)
- Цель 1: taynik_golem.taynik_golem_have: completion_condition (configs/gameplay/tasks_akill.xml:3205)
- Явные предметы: af_serpantin count=default_or_computed (scripts/akill/taynik_golem.script:33)

## Тайник Кузнецова — taynik_kuznec
- Источник: configs/gameplay/tasks_akill.xml:201.
- Локации: l01_escape.
- Запуск через info: taynik_kuznec.
- Цель 0: koloda_kuznec.taynik_kuznec_have: completion_condition (configs/gameplay/tasks_akill.xml:203)
- Цель 1: koloda_kuznec.taynik_kuznec_have: completion_condition (configs/gameplay/tasks_akill.xml:209)
- Явные предметы: liker_baileys count=10 (scripts/akill/hamster_kuznec8.script:13); kuznec_note_code count=default_or_computed (scripts/akill/koloda_kuznec.script:13)
- Эффекты callback (не гарантированная награда): removes_item liker_baileys count=10 (scripts/akill/hamster_kuznec8.script:20)

## Тайник Лешего — taynik_leshyi
- Источник: configs/gameplay/tasks_akill.xml:1299.
- Локации: не подтверждено.
- Запуск через info: taynik_leshyi_start.
- Цель 0: privet_leshyi.taynik_leshyi_have: completion_condition (configs/gameplay/tasks_akill.xml:1301)
- Цель 1: privet_leshyi.taynik_leshyi_have: completion_condition (configs/gameplay/tasks_akill.xml:1307)
- Явные предметы: flash_leshyi count=1 (scripts/akill/privet_leshyi.script:62)

## Телохранитель — trofim_joke
- Источник: configs/gameplay/tasks_akill.xml:4725.
- Локации: l04_darkvalley.
- Запуск через info: trofim_joke_start.
- Цель 0: trofim_joke_borov_done: completion_condition; trofim_npc_dead: fail_condition (configs/gameplay/tasks_akill.xml:4727)
- Цель 1: trofim_joke_have: completion_condition (configs/gameplay/tasks_akill.xml:4734)
- Цель 2: trofim_joke_done: completion_condition (configs/gameplay/tasks_akill.xml:4738)
- Цель 3: trofim_joke_borov_done: completion_condition; val_borov: target_story_id (configs/gameplay/tasks_akill.xml:4742)

## Тепловизор — hamster_kuznec2
- Источник: configs/gameplay/tasks_akill.xml:274.
- Локации: l01_escape.
- Запуск через info: hamster_kuznec2_start.
- Цель 0: hamster_kuznec2_done: completion_condition (configs/gameplay/tasks_akill.xml:276)
- Цель 1: seriy_helm: completion_condition (configs/gameplay/tasks_akill.xml:282)
- Цель 2: hamster_kuznec2_spawn: completion_condition (configs/gameplay/tasks_akill.xml:286)
- Цель 3: hamster_kuznec2.hamster_kuznec2_have: completion_condition; hamster_kuznec2_have: gives_on_completion (configs/gameplay/tasks_akill.xml:290)
- Цель 4: hamster_kuznec2_done: completion_condition; esc_kuznetsov: target_story_id (configs/gameplay/tasks_akill.xml:295)
- Явные предметы: helm_teplovizor count=default_or_computed (scripts/akill/hamster_kuznec2.script:14)

## Тест пистолетов — arny_test
- Источник: configs/gameplay/tasks_akill.xml:5134.
- Локации: l05_bar.
- Запуск через info: arny_test_start.
- Цель 0: arny_test_done: completion_condition (configs/gameplay/tasks_akill.xml:5136)
- Цель 1: arny_test_tt: completion_condition (configs/gameplay/tasks_akill.xml:5142)
- Цель 10: arny_test_sig: completion_condition (configs/gameplay/tasks_akill.xml:5178)
- Цель 11: arny_test_usp: completion_condition (configs/gameplay/tasks_akill.xml:5182)
- Цель 12: arny_test_fnp: completion_condition (configs/gameplay/tasks_akill.xml:5186)
- Цель 13: arny_test_have: completion_condition (configs/gameplay/tasks_akill.xml:5190)
- Цель 14: arny_test_done: completion_condition; bar_arena_locator: target_story_id (configs/gameplay/tasks_akill.xml:5194)
- Цель 2: arny_test_pmm: completion_condition (configs/gameplay/tasks_akill.xml:5146)
- Цель 3: arny_test_mp444: completion_condition (configs/gameplay/tasks_akill.xml:5150)
- Цель 4: arny_test_beretta: completion_condition (configs/gameplay/tasks_akill.xml:5154)
- Цель 5: arny_test_hpsa: completion_condition (configs/gameplay/tasks_akill.xml:5158)
- Цель 6: arny_test_walther: completion_condition (configs/gameplay/tasks_akill.xml:5162)
- Цель 7: arny_test_cz: completion_condition (configs/gameplay/tasks_akill.xml:5166)
- Цель 8: arny_test_glock: completion_condition (configs/gameplay/tasks_akill.xml:5170)
- Цель 9: arny_test_colt: completion_condition (configs/gameplay/tasks_akill.xml:5174)

## Тихая охота — silent_hunt
- Источник: configs/gameplay/tasks_akill.xml:4034.
- Локации: l05_bar.
- Запуск через info: silent_hunt_start.
- Цель 0: silent_hunt_done: completion_condition (configs/gameplay/tasks_akill.xml:4036)
- Цель 1: monster_stealth_boar_s: completion_condition (configs/gameplay/tasks_akill.xml:4042)
- Цель 10: monster_stealth_fracture_s: completion_condition (configs/gameplay/tasks_akill.xml:4078)
- Цель 11: monster_stealth_gigant_s: completion_condition (configs/gameplay/tasks_akill.xml:4082)
- Цель 12: monster_stealth_tushkano_s: completion_condition (configs/gameplay/tasks_akill.xml:4086)
- Цель 13: monster_stealth_snork_s: completion_condition (configs/gameplay/tasks_akill.xml:4090)
- Цель 14: silent_hunt_done: completion_condition; stalker_green_zahar: target_story_id (configs/gameplay/tasks_akill.xml:4094)
- Цель 2: monster_stealth_bloodsucker_s: completion_condition (configs/gameplay/tasks_akill.xml:4046)
- Цель 3: monster_stealth_dog_s: completion_condition (configs/gameplay/tasks_akill.xml:4050)
- Цель 4: monster_stealth_flesh_s: completion_condition (configs/gameplay/tasks_akill.xml:4054)
- Цель 5: monster_stealth_pseudodog_s: completion_condition (configs/gameplay/tasks_akill.xml:4058)
- Цель 6: monster_stealth_burer_s: completion_condition (configs/gameplay/tasks_akill.xml:4062)
- Цель 7: monster_stealth_cat_s: completion_condition (configs/gameplay/tasks_akill.xml:4066)
- Цель 8: monster_stealth_chimera_s: completion_condition (configs/gameplay/tasks_akill.xml:4070)
- Цель 9: monster_stealth_controller_s: completion_condition (configs/gameplay/tasks_akill.xml:4074)

## Тренировочный день — borov_target
- Источник: configs/gameplay/tasks_akill.xml:4855.
- Локации: l04_darkvalley.
- Запуск через info: borov_target_start.
- Цель 0: borov_target_done: completion_condition (configs/gameplay/tasks_akill.xml:4857)
- Цель 1: borov_target_spawn: completion_condition (configs/gameplay/tasks_akill.xml:4863)
- Цель 2: borov_target_have: completion_condition; borov_target_fail: fail_condition (configs/gameplay/tasks_akill.xml:4867)
- Цель 3: borov_target_done: completion_condition; val_borov: target_story_id (configs/gameplay/tasks_akill.xml:4872)

## Трудная мишень — volna_petrenko
- Источник: configs/gameplay/tasks_akill.xml:3054.
- Локации: l05_bar.
- Запуск через info: volna_petrenko_start.
- Цель 0: volna_petrenko_done: completion_condition (configs/gameplay/tasks_akill.xml:3056)
- Цель 1: volna_petrenko.volna_petrenko_have1: completion_condition (configs/gameplay/tasks_akill.xml:3062)
- Цель 2: volna_petrenko.volna_petrenko_have2: completion_condition (configs/gameplay/tasks_akill.xml:3066)
- Цель 3: volna_petrenko.volna_petrenko_have3: completion_condition (configs/gameplay/tasks_akill.xml:3070)
- Цель 4: volna_petrenko.volna_petrenko_have: completion_condition (configs/gameplay/tasks_akill.xml:3074)
- Цель 5: volna_petrenko_done: completion_condition; bar_dolg_petrenko: target_story_id (configs/gameplay/tasks_akill.xml:3078)
- Явные предметы: rangefinder count=3 (scripts/akill/volna_petrenko.script:39); wpn_ksvk count=default_or_computed (scripts/akill/volna_petrenko.script:30); rangefinder count=default_or_computed (scripts/akill/volna_petrenko.script:30); wpn_v94 count=default_or_computed (scripts/akill/volna_petrenko.script:33); rangefinder count=default_or_computed (scripts/akill/volna_petrenko.script:33); wpn_cheytac count=default_or_computed (scripts/akill/volna_petrenko.script:36); rangefinder count=default_or_computed (scripts/akill/volna_petrenko.script:36)

## Удачная шутка — tolik_robbed
- Источник: configs/gameplay/tasks_akill.xml:3432.
- Локации: l01_escape.
- Запуск через info: tolik_robbed_start.
- Цель 0: tolik_robbed_done: completion_condition (configs/gameplay/tasks_akill.xml:3434)
- Цель 1: tolik_robbed.tolik_robbed_have: completion_condition (configs/gameplay/tasks_akill.xml:3440)
- Цель 2: tolik_robbed_done: completion_condition; Escape_dinamite: target_story_id (configs/gameplay/tasks_akill.xml:3444)
- Явные предметы: rukzak_tolik count=default_or_computed (scripts/akill/tolik_robbed.script:9)

## Упражнение — arny_box
- Источник: configs/gameplay/tasks_akill.xml:5645.
- Локации: l05_bar.
- Запуск через info: arny_box_start.
- Цель 0: arny_box_done: completion_condition (configs/gameplay/tasks_akill.xml:5647)
- Цель 1: arny_box_have: completion_condition; arny_box_fail: fail_condition (configs/gameplay/tasks_akill.xml:5653)
- Цель 2: arny_box_done: completion_condition; bar_arena_locator: target_story_id (configs/gameplay/tasks_akill.xml:5658)

## Урок выживания — koloda_den
- Источник: configs/gameplay/tasks_akill.xml:231.
- Локации: marsh.
- Запуск через info: koloda_den.
- Цель 0: koloda_den_done: completion_condition; koloda_den_fail: fail_condition (configs/gameplay/tasks_akill.xml:233)
- Цель 1: koloda_den_have: completion_condition (configs/gameplay/tasks_akill.xml:240)
- Цель 2: koloda_den_done: completion_condition; marsh_dan: target_story_id (configs/gameplay/tasks_akill.xml:244)
- Эффекты callback (не гарантированная награда): gives_item wpn_fist_m count=1 (scripts/akill/koloda_kuznec.script:45)

## Услуга за услугу — sherstuk_ammo
- Источник: configs/gameplay/tasks_akill.xml:843.
- Локации: l03_agroprom.
- Запуск через info: sherstuk_ammo_start.
- Цель 0: sherstuk_ammo_done: completion_condition (configs/gameplay/tasks_akill.xml:845)
- Цель 1: sherstuk_ammo.sherstuk_ammo_have1: completion_condition (configs/gameplay/tasks_akill.xml:851)
- Цель 2: sherstuk_ammo.sherstuk_ammo_have2: completion_condition (configs/gameplay/tasks_akill.xml:855)
- Цель 3: sherstuk_ammo.sherstuk_ammo_have: completion_condition (configs/gameplay/tasks_akill.xml:859)
- Цель 4: sherstuk_ammo_done: completion_condition; Sherstuk: target_story_id (configs/gameplay/tasks_akill.xml:863)
- Эффекты callback (не гарантированная награда): gives_item bomba_big count=3 (scripts/akill/sherstuk_ammo.script:3)

## Устранение помех — snipers_kuzya
- Источник: configs/gameplay/tasks_akill.xml:5621.
- Локации: l01_escape, marsh.
- Запуск через info: informator_pda_give.
- Цель 0: snipers_kuzya_done: completion_condition (configs/gameplay/tasks_akill.xml:5623)
- Цель 1: sniper_croker_death: completion_condition; sniper_harris_death: completion_condition; sniper_jonn_death: completion_condition; sniper_nick_death: completion_condition (configs/gameplay/tasks_akill.xml:5629)
- Цель 2: snipers_kuzya_done: completion_condition; esc_kuznetsov: target_story_id (configs/gameplay/tasks_akill.xml:5636)

## Фантомная боль — taynik_oruzeinik
- Источник: configs/gameplay/tasks_akill.xml:1805.
- Локации: не подтверждено.
- Запуск через info: keis_oruzeinik_have.
- Цель 0: taynik_oruzeinik_have: completion_condition (configs/gameplay/tasks_akill.xml:1807)
- Цель 1: taynik_oruzeinik_phantoms: completion_condition (configs/gameplay/tasks_akill.xml:1813)
- Цель 2: taynik_oruzeinik_end: completion_condition (configs/gameplay/tasks_akill.xml:1817)
- Цель 3: taynik_oruzeinik.taynik_oruzeinik_have: completion_condition; taynik_oruzeinik_have: gives_on_completion (configs/gameplay/tasks_akill.xml:1821)
- Явные предметы: chertez_hostel count=1 (scripts/akill/taynik_oruzeinik.script:39)

## Фото аномалий — foto_anomaly
- Источник: configs/gameplay/tasks_akill.xml:3902.
- Локации: l01_escape.
- Запуск через info: foto_ohota_start.
- Цель 0: foto_anomaly_done: completion_condition (configs/gameplay/tasks_akill.xml:3904)
- Цель 1: foto_anomaly_zharka: completion_condition (configs/gameplay/tasks_akill.xml:3910)
- Цель 10: foto_anomaly_tornado: completion_condition (configs/gameplay/tasks_akill.xml:3946)
- Цель 11: foto_anomaly_tuman: completion_condition (configs/gameplay/tasks_akill.xml:3950)
- Цель 12: foto_anomaly_oblako: completion_condition (configs/gameplay/tasks_akill.xml:3954)
- Цель 13: foto_anomaly_done: completion_condition; Escape_Trader: target_story_id (configs/gameplay/tasks_akill.xml:3958)
- Цель 2: foto_anomaly_electra: completion_condition (configs/gameplay/tasks_akill.xml:3914)
- Цель 3: foto_anomaly_holodec: completion_condition (configs/gameplay/tasks_akill.xml:3918)
- Цель 4: foto_anomaly_fontan: completion_condition (configs/gameplay/tasks_akill.xml:3922)
- Цель 5: foto_anomaly_karusel: completion_condition (configs/gameplay/tasks_akill.xml:3926)
- Цель 6: foto_anomaly_tramplin: completion_condition (configs/gameplay/tasks_akill.xml:3930)
- Цель 7: foto_anomaly_voronka: completion_condition (configs/gameplay/tasks_akill.xml:3934)
- Цель 8: foto_anomaly_snow: completion_condition (configs/gameplay/tasks_akill.xml:3938)
- Цель 9: foto_anomaly_puzyr: completion_condition (configs/gameplay/tasks_akill.xml:3942)

## Фото на память — fotograf_detector
- Источник: configs/gameplay/tasks_akill.xml:1133.
- Локации: не подтверждено.
- Запуск через info: fotograf_detector_start.
- Цель 0: fotograf_detector_done: completion_condition (configs/gameplay/tasks_akill.xml:1135)
- Цель 1: fotograf_foto_pripyat: completion_condition (configs/gameplay/tasks_akill.xml:1141)
- Цель 2: fotograf_foto_radar: completion_condition (configs/gameplay/tasks_akill.xml:1145)
- Цель 3: fotograf_foto_sklady: completion_condition (configs/gameplay/tasks_akill.xml:1149)
- Цель 4: fotograf_foto_yantar: completion_condition (configs/gameplay/tasks_akill.xml:1153)
- Цель 5: fotograf_foto_svalka: completion_condition (configs/gameplay/tasks_akill.xml:1157)
- Цель 6: fotograf_detector_done: completion_condition; fotograf_npc: target_story_id (configs/gameplay/tasks_akill.xml:1161)
- Эффекты callback (не гарантированная награда): gives_item ammo_sd count=1 (scripts/akill/fotograf_fotik.script:34)

## Фотоохота — foto_ohota
- Источник: configs/gameplay/tasks_akill.xml:3453.
- Локации: l01_escape.
- Запуск через info: foto_ohota_start.
- Цель 0: foto_ohota_done: completion_condition (configs/gameplay/tasks_akill.xml:3455)
- Цель 1: foto_ohota_dog_red: completion_condition (configs/gameplay/tasks_akill.xml:3461)
- Цель 10: foto_ohota_psydog_grey: completion_condition (configs/gameplay/tasks_akill.xml:3497)
- Цель 100: foto_ohota_izlom_master: completion_condition (configs/gameplay/tasks_akill.xml:3857)
- Цель 101: foto_ohota_izlom_karlik: completion_condition (configs/gameplay/tasks_akill.xml:3861)
- Цель 102: foto_ohota_psyonik: completion_condition (configs/gameplay/tasks_akill.xml:3865)
- Цель 103: foto_ohota_biblik: completion_condition (configs/gameplay/tasks_akill.xml:3869)
- Цель 104: foto_ohota_biblik_black: completion_condition (configs/gameplay/tasks_akill.xml:3873)
- Цель 105: foto_ohota_kogot_normal: completion_condition (configs/gameplay/tasks_akill.xml:3877)
- Цель 106: foto_ohota_kogot: completion_condition (configs/gameplay/tasks_akill.xml:3881)
- Цель 107: foto_ohota_kogot_weak: completion_condition (configs/gameplay/tasks_akill.xml:3885)
- Цель 108: foto_ohota_new_hell: completion_condition (configs/gameplay/tasks_akill.xml:3889)
- Цель 109: foto_ohota_done: completion_condition; Escape_Trader: target_story_id (configs/gameplay/tasks_akill.xml:3893)
- Цель 11: foto_ohota_pseudodog_big: completion_condition (configs/gameplay/tasks_akill.xml:3501)
- Цель 12: foto_ohota_dog_wolf: completion_condition (configs/gameplay/tasks_akill.xml:3505)
- Цель 13: foto_ohota_volkodav: completion_condition (configs/gameplay/tasks_akill.xml:3509)
- Цель 14: foto_ohota_flesh: completion_condition (configs/gameplay/tasks_akill.xml:3513)
- Цель 15: foto_ohota_flesh_swamp: completion_condition (configs/gameplay/tasks_akill.xml:3517)
- Цель 16: foto_ohota_zanoza: completion_condition (configs/gameplay/tasks_akill.xml:3521)
- Цель 17: foto_ohota_spider: completion_condition (configs/gameplay/tasks_akill.xml:3525)
- Цель 18: foto_ohota_arahnid: completion_condition (configs/gameplay/tasks_akill.xml:3529)
- Цель 19: foto_ohota_arahnid_strong: completion_condition (configs/gameplay/tasks_akill.xml:3533)
- Цель 2: foto_ohota_dog_brown: completion_condition (configs/gameplay/tasks_akill.xml:3465)
- Цель 20: foto_ohota_molerat: completion_condition (configs/gameplay/tasks_akill.xml:3537)
- Цель 21: foto_ohota_boar: completion_condition (configs/gameplay/tasks_akill.xml:3541)
- Цель 22: foto_ohota_kikimora: completion_condition (configs/gameplay/tasks_akill.xml:3545)
- Цель 23: foto_ohota_snork: completion_condition (configs/gameplay/tasks_akill.xml:3549)
- Цель 24: foto_ohota_snork_stronger: completion_condition (configs/gameplay/tasks_akill.xml:3553)
- Цель 25: foto_ohota_snork_jumper: completion_condition (configs/gameplay/tasks_akill.xml:3557)
- Цель 26: foto_ohota_vypolzen: completion_condition (configs/gameplay/tasks_akill.xml:3561)
- Цель 27: foto_ohota_vypolzen_red: completion_condition (configs/gameplay/tasks_akill.xml:3565)
- Цель 28: foto_ohota_nosales: completion_condition (configs/gameplay/tasks_akill.xml:3569)
- Цель 29: foto_ohota_snork_nosach: completion_condition (configs/gameplay/tasks_akill.xml:3573)
- Цель 3: foto_ohota_dog_white: completion_condition (configs/gameplay/tasks_akill.xml:3469)
- Цель 30: foto_ohota_tushkan: completion_condition (configs/gameplay/tasks_akill.xml:3577)
- Цель 31: foto_ohota_tushkan_strong: completion_condition (configs/gameplay/tasks_akill.xml:3581)
- Цель 32: foto_ohota_winger: completion_condition (configs/gameplay/tasks_akill.xml:3585)
- Цель 33: foto_ohota_polter_tele: completion_condition (configs/gameplay/tasks_akill.xml:3589)
- Цель 34: foto_ohota_polter_flame: completion_condition (configs/gameplay/tasks_akill.xml:3593)
- Цель 35: foto_ohota_polter: completion_condition (configs/gameplay/tasks_akill.xml:3597)
- Цель 36: foto_ohota_poltergeist_dd: completion_condition (configs/gameplay/tasks_akill.xml:3601)
- Цель 37: foto_ohota_electro_polter: completion_condition (configs/gameplay/tasks_akill.xml:3605)
- Цель 38: foto_ohota_polter_xray: completion_condition (configs/gameplay/tasks_akill.xml:3609)
- Цель 39: foto_ohota_sucker: completion_condition (configs/gameplay/tasks_akill.xml:3613)
- Цель 4: foto_ohota_dog_orange: completion_condition (configs/gameplay/tasks_akill.xml:3473)
- Цель 40: foto_ohota_sucker_normal: completion_condition (configs/gameplay/tasks_akill.xml:3617)
- Цель 41: foto_ohota_sucker_boloto: completion_condition (configs/gameplay/tasks_akill.xml:3621)
- Цель 42: foto_ohota_sucker_albinos: completion_condition (configs/gameplay/tasks_akill.xml:3625)
- Цель 43: foto_ohota_sucker_child: completion_condition (configs/gameplay/tasks_akill.xml:3629)
- Цель 44: foto_ohota_sucker_hell: completion_condition (configs/gameplay/tasks_akill.xml:3633)
- Цель 45: foto_ohota_oboroten: completion_condition (configs/gameplay/tasks_akill.xml:3637)
- Цель 46: foto_ohota_controler: completion_condition (configs/gameplay/tasks_akill.xml:3641)
- Цель 47: foto_ohota_controler_senator: completion_condition (configs/gameplay/tasks_akill.xml:3645)
- Цель 48: foto_ohota_controler_babka: completion_condition (configs/gameplay/tasks_akill.xml:3649)
- Цель 49: foto_ohota_kontroler_act: completion_condition (configs/gameplay/tasks_akill.xml:3653)
- Цель 5: foto_ohota_dog_green: completion_condition (configs/gameplay/tasks_akill.xml:3477)
- Цель 50: foto_ohota_controler_flame: completion_condition (configs/gameplay/tasks_akill.xml:3657)
- Цель 51: foto_ohota_kontrik_electro: completion_condition (configs/gameplay/tasks_akill.xml:3661)
- Цель 52: foto_ohota_gigant: completion_condition (configs/gameplay/tasks_akill.xml:3665)
- Цель 53: foto_ohota_gigant_red: completion_condition (configs/gameplay/tasks_akill.xml:3669)
- Цель 54: foto_ohota_gigant_jumper: completion_condition (configs/gameplay/tasks_akill.xml:3673)
- Цель 55: foto_ohota_gigant_virus: completion_condition (configs/gameplay/tasks_akill.xml:3677)
- Цель 56: foto_ohota_burer: completion_condition (configs/gameplay/tasks_akill.xml:3681)
- Цель 57: foto_ohota_burer_strong: completion_condition (configs/gameplay/tasks_akill.xml:3685)
- Цель 58: foto_ohota_burer_build: completion_condition (configs/gameplay/tasks_akill.xml:3689)
- Цель 59: foto_ohota_burer_electro: completion_condition (configs/gameplay/tasks_akill.xml:3693)
- Цель 6: foto_ohota_dog_shill: completion_condition (configs/gameplay/tasks_akill.xml:3481)
- Цель 60: foto_ohota_burer_cop: completion_condition (configs/gameplay/tasks_akill.xml:3697)
- Цель 61: foto_ohota_carlic: completion_condition (configs/gameplay/tasks_akill.xml:3701)
- Цель 62: foto_ohota_karlito: completion_condition (configs/gameplay/tasks_akill.xml:3705)
- Цель 63: foto_ohota_chimera: completion_condition (configs/gameplay/tasks_akill.xml:3709)
- Цель 64: foto_ohota_chimera_red: completion_condition (configs/gameplay/tasks_akill.xml:3713)
- Цель 65: foto_ohota_chimera_electro: completion_condition (configs/gameplay/tasks_akill.xml:3717)
- Цель 66: foto_ohota_chimera_prizrak: completion_condition (configs/gameplay/tasks_akill.xml:3721)
- Цель 67: foto_ohota_new_electro: completion_condition (configs/gameplay/tasks_akill.xml:3725)
- Цель 68: foto_ohota_chimera_white: completion_condition (configs/gameplay/tasks_akill.xml:3729)
- Цель 69: foto_ohota_chimera_black: completion_condition (configs/gameplay/tasks_akill.xml:3733)
- Цель 7: foto_ohota_dog_doberman: completion_condition (configs/gameplay/tasks_akill.xml:3485)
- Цель 70: foto_ohota_fire_chimera: completion_condition (configs/gameplay/tasks_akill.xml:3737)
- Цель 71: foto_ohota_chimera_wolf: completion_condition (configs/gameplay/tasks_akill.xml:3741)
- Цель 72: foto_ohota_lican: completion_condition (configs/gameplay/tasks_akill.xml:3745)
- Цель 73: foto_ohota_bear: completion_condition (configs/gameplay/tasks_akill.xml:3749)
- Цель 74: foto_ohota_bear_big: completion_condition (configs/gameplay/tasks_akill.xml:3753)
- Цель 75: foto_ohota_dog_fox: completion_condition (configs/gameplay/tasks_akill.xml:3757)
- Цель 76: foto_ohota_tarakan: completion_condition (configs/gameplay/tasks_akill.xml:3761)
- Цель 77: foto_ohota_tarakan_strong: completion_condition (configs/gameplay/tasks_akill.xml:3765)
- Цель 78: foto_ohota_rat: completion_condition (configs/gameplay/tasks_akill.xml:3769)
- Цель 79: foto_ohota_cat: completion_condition (configs/gameplay/tasks_akill.xml:3773)
- Цель 8: foto_ohota_dog_black: completion_condition (configs/gameplay/tasks_akill.xml:3489)
- Цель 80: foto_ohota_frog: completion_condition (configs/gameplay/tasks_akill.xml:3777)
- Цель 81: foto_ohota_rotan: completion_condition (configs/gameplay/tasks_akill.xml:3781)
- Цель 82: foto_ohota_biomassa: completion_condition (configs/gameplay/tasks_akill.xml:3785)
- Цель 83: foto_ohota_bee_micro: completion_condition (configs/gameplay/tasks_akill.xml:3789)
- Цель 84: foto_ohota_stinger: completion_condition (configs/gameplay/tasks_akill.xml:3793)
- Цель 85: foto_ohota_fly: completion_condition (configs/gameplay/tasks_akill.xml:3797)
- Цель 86: foto_ohota_komar: completion_condition (configs/gameplay/tasks_akill.xml:3801)
- Цель 87: foto_ohota_zombie: completion_condition (configs/gameplay/tasks_akill.xml:3805)
- Цель 88: foto_ohota_zombie_babka: completion_condition (configs/gameplay/tasks_akill.xml:3809)
- Цель 89: foto_ohota_zombie_immortal: completion_condition (configs/gameplay/tasks_akill.xml:3813)
- Цель 9: foto_ohota_psydog_brown: completion_condition (configs/gameplay/tasks_akill.xml:3493)
- Цель 90: foto_ohota_zombie_ghost: completion_condition (configs/gameplay/tasks_akill.xml:3817)
- Цель 91: foto_ohota_scelet_strong: completion_condition (configs/gameplay/tasks_akill.xml:3821)
- Цель 92: foto_ohota_zombie_plague: completion_condition (configs/gameplay/tasks_akill.xml:3825)
- Цель 93: foto_ohota_zombie_plague_komar: completion_condition (configs/gameplay/tasks_akill.xml:3829)
- Цель 94: foto_ohota_zombie_parazit: completion_condition (configs/gameplay/tasks_akill.xml:3833)
- Цель 95: foto_ohota_zombie_hell15: completion_condition (configs/gameplay/tasks_akill.xml:3837)
- Цель 96: foto_ohota_vodjanoj: completion_condition (configs/gameplay/tasks_akill.xml:3841)
- Цель 97: foto_ohota_ghoul_strong: completion_condition (configs/gameplay/tasks_akill.xml:3845)
- Цель 98: foto_ohota_zombie_morlok: completion_condition (configs/gameplay/tasks_akill.xml:3849)
- Цель 99: foto_ohota_izlom: completion_condition (configs/gameplay/tasks_akill.xml:3853)

## Химическое равновесие — akill_ballon
- Источник: configs/gameplay/tasks_akill.xml:1525.
- Локации: не подтверждено.
- Запуск через info: akill_ballon_start.
- Цель 0: akill_ballon_done: completion_condition (configs/gameplay/tasks_akill.xml:1527)
- Цель 1: akill_ballon_use_1: completion_condition (configs/gameplay/tasks_akill.xml:1533)
- Цель 2: akill_ballon_use_2: completion_condition (configs/gameplay/tasks_akill.xml:1537)
- Цель 3: akill_ballon_use_3: completion_condition (configs/gameplay/tasks_akill.xml:1541)
- Цель 4: akill_ballon_use_4: completion_condition (configs/gameplay/tasks_akill.xml:1545)
- Цель 5: akill_ballon_use_5: completion_condition (configs/gameplay/tasks_akill.xml:1549)
- Цель 6: akill_ballon_use_6: completion_condition (configs/gameplay/tasks_akill.xml:1553)
- Цель 7: akill_ballon_use_7: completion_condition (configs/gameplay/tasks_akill.xml:1557)
- Цель 8: akill_ballon_use_8: completion_condition (configs/gameplay/tasks_akill.xml:1561)
- Цель 9: akill_ballon_done: completion_condition; akill_npc: target_story_id (configs/gameplay/tasks_akill.xml:1565)
- Эффекты callback (не гарантированная награда): gives_item amk_metka count=8 (scripts/akill/akill_ballon.script:3)

## Хрупкий союз — volna_union
- Источник: configs/gameplay/tasks_akill.xml:2396.
- Локации: l01_escape, l03_agroprom, l05_bar, l07_military, l08_yantar, l10_radar, l11_pripyat, marsh, zaton.
- Запуск через info: noi_dovod_done.
- Цель 0: volna_union_done: completion_condition (configs/gameplay/tasks_akill.xml:2398)
- Цель 1: volna_reid_done: completion_condition; clear_scy_leader: target_story_id (configs/gameplay/tasks_akill.xml:2404)
- Цель 10: volna_arhara_done: completion_condition; yakut_agro: target_story_id (configs/gameplay/tasks_akill.xml:2458)
- Цель 11: aaz_oboroten_done: completion_condition; aaz_upi: target_story_id (configs/gameplay/tasks_akill.xml:2464)
- Цель 12: ohota_suker_done: completion_condition; yan_general_ecolog: target_story_id (configs/gameplay/tasks_akill.xml:2470)
- Цель 13: volna_dimak: completion_condition; pri_dimak: target_story_id (configs/gameplay/tasks_akill.xml:2476)
- Цель 14: skryga_taina_done: completion_condition; Mil_Miser: target_story_id (configs/gameplay/tasks_akill.xml:2482)
- Цель 15: volna_petrenko_done: completion_condition; bar_dolg_petrenko: target_story_id (configs/gameplay/tasks_akill.xml:2488)
- Цель 16: volna_bpla_done: completion_condition; Escape_Trader: target_story_id (configs/gameplay/tasks_akill.xml:2494)
- Цель 17: volna_barmen_done: completion_condition; bar_Barman: target_story_id (configs/gameplay/tasks_akill.xml:2500)
- Цель 18: anomaly_grenade_done: completion_condition; agro_adrenalin: target_story_id (configs/gameplay/tasks_akill.xml:2506)
- Цель 19: doctor_pomehi_done: completion_condition; Doktor: target_story_id (configs/gameplay/tasks_akill.xml:2512)
- Цель 2: volna_diversya_done: completion_condition; bar_dolg_general_voronin: target_story_id (configs/gameplay/tasks_akill.xml:2410)
- Цель 20: volna_burbon_done: completion_condition; pri_burbon: target_story_id (configs/gameplay/tasks_akill.xml:2518)
- Цель 21: volna_kogot_done: completion_condition; bar_arena_locator: target_story_id (configs/gameplay/tasks_akill.xml:2524)
- Цель 22: volna_sak_done: completion_condition; Sak: target_story_id (configs/gameplay/tasks_akill.xml:2530)
- Цель 23: volna_union_done: completion_condition; noi_npc: target_story_id (configs/gameplay/tasks_akill.xml:2536)
- Цель 3: volna_darkness_done: completion_condition; mil_Svoboda_leader: target_story_id (configs/gameplay/tasks_akill.xml:2416)
- Цель 4: living_dead_done: completion_condition; Escape_novice_lager_volk: target_story_id (configs/gameplay/tasks_akill.xml:2422)
- Цель 5: volna_zahar_done: completion_condition; stalker_green_zahar: target_story_id (configs/gameplay/tasks_akill.xml:2428)
- Цель 6: find_mina_have: completion_condition; esc_kuznetsov: target_story_id (configs/gameplay/tasks_akill.xml:2434)
- Цель 7: buusty_gigant_done: completion_condition; buusty_zaton: target_story_id (configs/gameplay/tasks_akill.xml:2440)
- Цель 8: merc_turret_done: completion_condition; mercaushiy_zaton: target_story_id (configs/gameplay/tasks_akill.xml:2446)
- Цель 9: kuzmat_toxic_done: completion_condition; kuzmat_zaton: target_story_id (configs/gameplay/tasks_akill.xml:2452)

## Целеуказатели — max_gunsight
- Источник: configs/gameplay/tasks_akill.xml:3129.
- Локации: l07_military.
- Запуск через info: max_gunsight_start.
- Цель 0: max_gunsight_done: completion_condition (configs/gameplay/tasks_akill.xml:3131)
- Цель 1: max_gunsight.max_gunsight_have: completion_condition (configs/gameplay/tasks_akill.xml:3137)
- Цель 2: max_gunsight_done: completion_condition; Mil_Master_Max: target_story_id (configs/gameplay/tasks_akill.xml:3141)
- Явные предметы: gunsight count=2 (scripts/akill/max_gunsight.script:59); quest_barret count=2 (scripts/akill/max_gunsight.script:59)

## Чистильщик — volk_anomaly
- Источник: configs/gameplay/tasks_akill.xml:5732.
- Локации: l01_escape.
- Запуск через info: volk_anomaly_start.
- Цель 0: volk_anomaly_done: completion_condition (configs/gameplay/tasks_akill.xml:5734)
- Цель 1: foto_ohota_eltush_strong: completion_condition (configs/gameplay/tasks_akill.xml:5740)
- Цель 2: volk_anomaly.volk_anomaly_have1: completion_condition (configs/gameplay/tasks_akill.xml:5744)
- Цель 3: foto_ohota_eltush_normal: completion_condition (configs/gameplay/tasks_akill.xml:5748)
- Цель 4: volk_anomaly.volk_anomaly_have2: completion_condition (configs/gameplay/tasks_akill.xml:5752)
- Цель 5: foto_ohota_fyreflyzloy: completion_condition (configs/gameplay/tasks_akill.xml:5756)
- Цель 6: volk_anomaly.volk_anomaly_have3: completion_condition (configs/gameplay/tasks_akill.xml:5760)
- Цель 7: volk_anomaly_done: completion_condition; Escape_novice_lager_volk: target_story_id (configs/gameplay/tasks_akill.xml:5764)

## Чужое добро — taynik_fotograf_as
- Источник: configs/gameplay/tasks_akill.xml:1072.
- Локации: не подтверждено.
- Запуск через info: fotograf_pobeg_done.
- Цель 0: fotograf_pobeg.taynik_fotograf_as_have: completion_condition (configs/gameplay/tasks_akill.xml:1074)
- Цель 1: fotograf_pobeg.taynik_fotograf_as_have: completion_condition (configs/gameplay/tasks_akill.xml:1080)
- Явные предметы: af_black_angel count=default_or_computed (scripts/akill/fotograf_pobeg.script:5); af_kol_4 count=default_or_computed (scripts/akill/fotograf_pobeg.script:8); af_phantom count=default_or_computed (scripts/akill/fotograf_pobeg.script:6); af_serafim count=default_or_computed (scripts/akill/fotograf_pobeg.script:7); det_artefact_indy count=default_or_computed (scripts/akill/fotograf_pobeg.script:9); detector_simple count=default_or_computed (scripts/akill/fotograf_pobeg.script:10); treasure_item count=3 (scripts/akill/fotograf_pobeg.script:4); af_vinograd count=default_or_computed (scripts/akill/fotograf_pobeg.script:44)
- Эффекты callback (не гарантированная награда): gives_item af_fontan count=1 (scripts/akill/fotograf_pobeg.script:20); gives_item ammo_12.7x55_fmj count=1 (scripts/akill/fotograf_pobeg.script:22); gives_item wpn_ash12 count=1 (scripts/akill/fotograf_pobeg.script:21); removes_item af_black_angel count=1 (scripts/akill/fotograf_pobeg.script:14); removes_item af_kol_4 count=1 (scripts/akill/fotograf_pobeg.script:17); removes_item af_phantom count=1 (scripts/akill/fotograf_pobeg.script:15); removes_item af_serafim count=1 (scripts/akill/fotograf_pobeg.script:16); removes_item det_artefact_indy count=1 (scripts/akill/fotograf_pobeg.script:18); removes_item detector_simple count=1 (scripts/akill/fotograf_pobeg.script:19); removes_item treasure_item count=3 (scripts/akill/fotograf_pobeg.script:13)

## Чужой среди своих — svoboda_peremirie
- Источник: configs/gameplay/tasks_akill.xml:1852.
- Локации: l07_military.
- Запуск через info: svoboda_peremirie_start.
- Цель 0: dolg_peremirie_have: completion_condition (configs/gameplay/tasks_akill.xml:1854)
- Цель 1: svoboda_peremirie.svoboda_peremirie_have: completion_condition (configs/gameplay/tasks_akill.xml:1860)
- Цель 2: dolg_peremirie_have: completion_condition; mil_Svoboda_leader: target_story_id (configs/gameplay/tasks_akill.xml:1864)
- Явные предметы: thiev_pda count=1 (scripts/akill/svoboda_peremirie.script:3); wpn_zastava_m77 count=1 (scripts/akill/svoboda_peremirie.script:3)

## Штурм станции — shturm_station
- Источник: configs/gameplay/tasks_akill.xml:3351.
- Локации: не подтверждено.
- Запуск через info: volna_day2_end.
- Цель 0: shturm_station_done: completion_condition (configs/gameplay/tasks_akill.xml:3353)
- Цель 1: shturm_station_start: completion_condition (configs/gameplay/tasks_akill.xml:3359)
- Цель 2: shturm_station_have: completion_condition (configs/gameplay/tasks_akill.xml:3363)
- Цель 3: shturm_station_done: completion_condition; fenix_volna: target_story_id (configs/gameplay/tasks_akill.xml:3367)

## Экскурсия по Затону — lotsman_explorer_zaton
- Источник: configs/gameplay/tasks_akill.xml:5688.
- Локации: zaton.
- Запуск через info: lotsman_explorer_zaton_start.
- Цель 0: lotsman_explorer_done: completion_condition (configs/gameplay/tasks_akill.xml:5690)
- Цель 1: lotsman_explorer.lotsman_explorer_zaton_have: completion_condition; lotsman_explorer_have: gives_on_completion (configs/gameplay/tasks_akill.xml:5696)
- Цель 2: lotsman_explorer_done: completion_condition; zat_lotsman_guide: target_story_id (configs/gameplay/tasks_akill.xml:5701)

## Экскурсия по Юпитеру — lotsman_explorer_jupiter
- Источник: configs/gameplay/tasks_akill.xml:5710.
- Локации: zaton.
- Запуск через info: lotsman_explorer_jupiter_start.
- Цель 0: lotsman_explorer_done: completion_condition (configs/gameplay/tasks_akill.xml:5712)
- Цель 1: lotsman_explorer.lotsman_explorer_jupiter_have: completion_condition; lotsman_explorer_have: gives_on_completion (configs/gameplay/tasks_akill.xml:5718)
- Цель 2: lotsman_explorer_done: completion_condition; zat_lotsman_guide: target_story_id (configs/gameplay/tasks_akill.xml:5723)

## Эксперимент — quest_gorelka
- Источник: configs/gameplay/tasks_akill.xml:5203.
- Локации: marsh.
- Запуск через info: flamethrower_quest_gorelka_start.
- Цель 0: flamethrower_quest_gorelka: completion_condition (configs/gameplay/tasks_akill.xml:5205)
- Цель 1: mil_volk_resiver_done: completion_condition; plov_kulinar_done: completion_condition; val_pula_boar_leg_done: completion_condition (configs/gameplay/tasks_akill.xml:5211)
- Цель 2: flamethrower.mbald_removed_have: completion_condition (configs/gameplay/tasks_akill.xml:5217)
- Цель 3: flamethrower.galant_removed_have: completion_condition (configs/gameplay/tasks_akill.xml:5221)
- Цель 4: flamethrower.mincer_removed_have: completion_condition (configs/gameplay/tasks_akill.xml:5225)
- Цель 5: flamethrower_quest_gorelka: completion_condition; marsh_remont: target_story_id (configs/gameplay/tasks_akill.xml:5229)

## Ядовитое воздействие — taynik_akill
- Источник: configs/gameplay/tasks_akill.xml:1574.
- Локации: не подтверждено.
- Запуск через info: akill_ballon_done.
- Цель 0: taynik_akill_done: completion_condition (configs/gameplay/tasks_akill.xml:1576)
- Цель 1: akill_ballon.taynik_akill_have: completion_condition (configs/gameplay/tasks_akill.xml:1582)
- Цель 2: akill_venom_spawn: completion_condition (configs/gameplay/tasks_akill.xml:1586)
- Цель 3: akill_venom_dead: completion_condition (configs/gameplay/tasks_akill.xml:1590)
- Цель 4: taynik_akill_done: completion_condition; akill_npc: target_story_id (configs/gameplay/tasks_akill.xml:1594)
- Явные предметы: flash_akill count=1 (scripts/akill/akill_ballon.script:69)

