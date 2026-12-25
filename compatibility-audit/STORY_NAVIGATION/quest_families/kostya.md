# Ветка tasks_kostya

Файл активной регистрации. Принадлежность ветке не означает обязательность, порядок или достижимость. Для каждого задания — исходный ID, info-start, objective и явные item/callback effects.

## "Варка" артефактов — kostya_biznes1
- Источник: configs/gameplay/tasks_kostya.xml:1550.
- Локации: l01_escape.
- Запуск через info: kostya_biznes1_start.
- Цель 0: kostya_biznes1_done: completion_condition (configs/gameplay/tasks_kostya.xml:1552)
- Цель 1: kostya_dialog.kostya_biznes1_have: completion_condition (configs/gameplay/tasks_kostya.xml:1558)
- Цель 2: kostya_biznes1_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:1562)
- Явные предметы: af_buliz count=5 (scripts/kostya_dialog.script:905)

## "Золотая рыбка" — esc_kostya_art
- Источник: configs/gameplay/tasks_kostya.xml:2182.
- Локации: l01_escape.
- Запуск через info: kostya_art_start.
- Цель 0: kostya_art_done: completion_condition (configs/gameplay/tasks_kostya.xml:2184)
- Цель 1: kostya_dialog.esc_art_have: completion_condition; kostya_art_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2190)
- Цель 2: kostya_art_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2195)
- Явные предметы: kostya_af_gold_fish count=default_or_computed (scripts/kostya_dialog.script:1652)

## Артефакты Стрелка — strelok_taynik_pda0
- Источник: configs/gameplay/tasks_kostya.xml:1588.
- Локации: не подтверждено.
- Запуск через info: strelok_taynik_pda0_start.
- Цель 0: strelok_taynik_pda0_done: completion_condition; acv_has_cheated: fail_condition (configs/gameplay/tasks_kostya.xml:1590)
- Цель 1: strelok_taynik_pda0_done: completion_condition (configs/gameplay/tasks_kostya.xml:1597)

## Брат Тени Монолита — stealth_find_tm_brother
- Источник: configs/gameplay/tasks_kostya.xml:2978.
- Локации: av_peshera.
- Запуск через info: stealth1_done.
- Цель 0: stealth_find_tm_brother_done: completion_condition; tm_brother_2chaes_umer: fail_condition (configs/gameplay/tasks_kostya.xml:2980)
- Цель 1: stealth_find_tm_brother_done: completion_condition (configs/gameplay/tasks_kostya.xml:2987)
- Явные предметы: af_arhara_globus count=1 (scripts/arhara_dialog.script:1177); af_caterpillar count=1 (scripts/arhara_dialog.script:1177)

## Записи Альпиниста — kostya_taynik_pda1
- Источник: configs/gameplay/tasks_kostya.xml:1757.
- Локации: l01_escape.
- Запуск через info: kostya_taynik_pda1_start.
- Цель 0: kostya_taynik_pda1_done: completion_condition (configs/gameplay/tasks_kostya.xml:1759)
- Цель 1: kostya_dialog.kostya_taynik_pda1_have: completion_condition; kostya_taynik_pda1_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:1765)
- Цель 2: kostya_taynik_pda1_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:1770)

## Заслуженная награда — voronin_docs1_end
- Источник: configs/gameplay/tasks_kostya.xml:1536.
- Локации: l05_bar.
- Запуск через info: voronin_docs1_end_start.
- Цель 0: voronin_docs1_end_done: completion_condition (configs/gameplay/tasks_kostya.xml:1538)
- Цель 1: voronin_docs1_end_done: completion_condition (configs/gameplay/tasks_kostya.xml:1544)

## КПК Васильева — sacharov_pda
- Источник: configs/gameplay/tasks_kostya.xml:2932.
- Локации: l08_yantar.
- Запуск через info: kostya_sacharov_pda_start.
- Цель 0: kostya_sacharov_pda_done: completion_condition (configs/gameplay/tasks_kostya.xml:2934)
- Цель 1: kostya_dialog.sacharov_pda_have: completion_condition; kostya_sacharov_pda_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2940)
- Цель 2: kostya_sacharov_pda_done: completion_condition; yan_general_ecolog: target_story_id (configs/gameplay/tasks_kostya.xml:2945)
- Явные предметы: pda_vasilyev count=default_or_computed (scripts/kostya_dialog.script:1762)

## КПК стукача Монолита — stealth_find_pda
- Источник: configs/gameplay/tasks_kostya.xml:2992.
- Локации: не подтверждено.
- Запуск через info: stealth2_done.
- Цель 0: stealth_find_pda_done: completion_condition; stealth_find_pda_fail: fail_condition (configs/gameplay/tasks_kostya.xml:2994)
- Цель 1: stealth_find_pda_have1: completion_condition (configs/gameplay/tasks_kostya.xml:3001)
- Цель 2: stealth_find_pda_have2: completion_condition (configs/gameplay/tasks_kostya.xml:3005)
- Цель 3: stealth_find_pda_have3: completion_condition (configs/gameplay/tasks_kostya.xml:3009)
- Цель 4: stealth_find_pda_have4: completion_condition (configs/gameplay/tasks_kostya.xml:3013)
- Цель 5: stealth_find_pda_have5: completion_condition (configs/gameplay/tasks_kostya.xml:3017)
- Цель 6: stealth_find_pda_done: completion_condition; tm_brother_2chaes: target_story_id (configs/gameplay/tasks_kostya.xml:3021)

## Последний тайник Стрелка — strelok_taynik_pda7
- Источник: configs/gameplay/tasks_kostya.xml:1742.
- Локации: l11_pripyat.
- Запуск через info: strelok_taynik_pda7_start.
- Цель 0: strelok_taynik_pda7_done: completion_condition (configs/gameplay/tasks_kostya.xml:1744)
- Цель 1: kostya_dialog.strelok_taynik_pda7_have: completion_condition; strelok_taynik_pda7_done: completion_condition (configs/gameplay/tasks_kostya.xml:1750)
- Явные предметы: strelok_taynik_pda7 count=default_or_computed (scripts/kostya_dialog.script:1328)

## Разговор с Костей — kostya_meet
- Источник: configs/gameplay/tasks_kostya.xml:2917.
- Локации: l01_escape, l05_bar.
- Запуск через info: kostya_meet_start.
- Цель 0: kostya_meet_done: completion_condition (configs/gameplay/tasks_kostya.xml:2919)
- Цель 1: esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2925)

## Собрать части дoкументoв в Баре — zonedocs_bar
- Источник: configs/gameplay/tasks_kostya.xml:1.
- Локации: l05_bar.
- Запуск через info: voronin_docs1_start_bar.
- Цель 0: voronin_docs1_done_bar: completion_condition; voronin_docs1_fail_bar: fail_condition (configs/gameplay/tasks_kostya.xml:3)
- Цель 1: zonedocs_have1: completion_condition (configs/gameplay/tasks_kostya.xml:10)
- Цель 10: zonedocs_have10: completion_condition (configs/gameplay/tasks_kostya.xml:46)
- Цель 11: zonedocs_have11: completion_condition (configs/gameplay/tasks_kostya.xml:50)
- Цель 12: zonedocs_have12: completion_condition (configs/gameplay/tasks_kostya.xml:54)
- Цель 13: zonedocs_have13: completion_condition (configs/gameplay/tasks_kostya.xml:58)
- Цель 14: zonedocs_have14: completion_condition (configs/gameplay/tasks_kostya.xml:62)
- Цель 15: zonedocs_have15: completion_condition (configs/gameplay/tasks_kostya.xml:66)
- Цель 16: zonedocs_have16: completion_condition (configs/gameplay/tasks_kostya.xml:70)
- Цель 17: zonedocs_have17: completion_condition (configs/gameplay/tasks_kostya.xml:74)
- Цель 18: zonedocs_have18: completion_condition (configs/gameplay/tasks_kostya.xml:78)
- Цель 19: zonedocs_have19: completion_condition (configs/gameplay/tasks_kostya.xml:82)
- Цель 2: zonedocs_have2: completion_condition (configs/gameplay/tasks_kostya.xml:14)
- Цель 20: zonedocs_have20: completion_condition (configs/gameplay/tasks_kostya.xml:86)
- Цель 21: zonedocs_have21: completion_condition (configs/gameplay/tasks_kostya.xml:90)
- Цель 22: zonedocs_have22: completion_condition (configs/gameplay/tasks_kostya.xml:94)
- Цель 23: zonedocs_have23: completion_condition (configs/gameplay/tasks_kostya.xml:98)
- Цель 24: zonedocs_have24: completion_condition (configs/gameplay/tasks_kostya.xml:102)
- Цель 25: zonedocs_have25: completion_condition (configs/gameplay/tasks_kostya.xml:106)
- Цель 26: zonedocs_have26: completion_condition (configs/gameplay/tasks_kostya.xml:110)
- Цель 27: zonedocs_have27: completion_condition (configs/gameplay/tasks_kostya.xml:114)
- Цель 28: zonedocs_have28: completion_condition (configs/gameplay/tasks_kostya.xml:118)
- Цель 29: zonedocs_have29: completion_condition (configs/gameplay/tasks_kostya.xml:122)
- Цель 3: zonedocs_have3: completion_condition (configs/gameplay/tasks_kostya.xml:18)
- Цель 30: zonedocs_have30: completion_condition (configs/gameplay/tasks_kostya.xml:126)
- Цель 31: zonedocs_have31: completion_condition (configs/gameplay/tasks_kostya.xml:130)
- Цель 32: zonedocs_have32: completion_condition (configs/gameplay/tasks_kostya.xml:134)
- Цель 33: zonedocs_have33: completion_condition (configs/gameplay/tasks_kostya.xml:138)
- Цель 34: zonedocs_have34: completion_condition (configs/gameplay/tasks_kostya.xml:142)
- Цель 35: zonedocs_have35: completion_condition (configs/gameplay/tasks_kostya.xml:146)
- Цель 36: zonedocs_have36: completion_condition (configs/gameplay/tasks_kostya.xml:150)
- Цель 37: zonedocs_have37: completion_condition (configs/gameplay/tasks_kostya.xml:154)
- Цель 38: zonedocs_have38: completion_condition (configs/gameplay/tasks_kostya.xml:158)
- Цель 39: zonedocs_have39: completion_condition (configs/gameplay/tasks_kostya.xml:162)
- Цель 4: zonedocs_have4: completion_condition (configs/gameplay/tasks_kostya.xml:22)
- Цель 40: zonedocs_have40: completion_condition (configs/gameplay/tasks_kostya.xml:166)
- Цель 41: zonedocs_have41: completion_condition (configs/gameplay/tasks_kostya.xml:170)
- Цель 42: zonedocs_have42: completion_condition (configs/gameplay/tasks_kostya.xml:174)
- Цель 43: zonedocs_have43: completion_condition (configs/gameplay/tasks_kostya.xml:178)
- Цель 44: zonedocs_have44: completion_condition (configs/gameplay/tasks_kostya.xml:182)
- Цель 45: zonedocs_have45: completion_condition (configs/gameplay/tasks_kostya.xml:186)
- Цель 46: zonedocs_have46: completion_condition (configs/gameplay/tasks_kostya.xml:190)
- Цель 47: zonedocs_have47: completion_condition (configs/gameplay/tasks_kostya.xml:194)
- Цель 48: zonedocs_have48: completion_condition (configs/gameplay/tasks_kostya.xml:198)
- Цель 49: zonedocs_have49: completion_condition (configs/gameplay/tasks_kostya.xml:202)
- Цель 5: zonedocs_have5: completion_condition (configs/gameplay/tasks_kostya.xml:26)
- Цель 50: zonedocs_have50: completion_condition (configs/gameplay/tasks_kostya.xml:206)
- Цель 51: zonedocs_have51: completion_condition (configs/gameplay/tasks_kostya.xml:210)
- Цель 52: zonedocs_have52: completion_condition (configs/gameplay/tasks_kostya.xml:214)
- Цель 53: zonedocs_have53: completion_condition (configs/gameplay/tasks_kostya.xml:218)
- Цель 54: zonedocs_have54: completion_condition (configs/gameplay/tasks_kostya.xml:222)
- Цель 55: zonedocs_have55: completion_condition (configs/gameplay/tasks_kostya.xml:226)
- Цель 56: zonedocs_have56: completion_condition (configs/gameplay/tasks_kostya.xml:230)
- Цель 57: zonedocs_have57: completion_condition (configs/gameplay/tasks_kostya.xml:234)
- Цель 58: zonedocs_have58: completion_condition (configs/gameplay/tasks_kostya.xml:238)
- Цель 59: zonedocs_have59: completion_condition (configs/gameplay/tasks_kostya.xml:242)
- Цель 6: zonedocs_have6: completion_condition (configs/gameplay/tasks_kostya.xml:30)
- Цель 60: zonedocs_have60: completion_condition (configs/gameplay/tasks_kostya.xml:246)
- Цель 7: zonedocs_have7: completion_condition (configs/gameplay/tasks_kostya.xml:34)
- Цель 8: zonedocs_have8: completion_condition (configs/gameplay/tasks_kostya.xml:38)
- Цель 9: zonedocs_have9: completion_condition (configs/gameplay/tasks_kostya.xml:42)

## Собрать части дoкументoв в Забытом Лесу — zonedocs_puzir
- Источник: configs/gameplay/tasks_kostya.xml:995.
- Локации: l05_bar.
- Запуск через info: voronin_docs1_start_puzir.
- Цель 0: voronin_docs1_done_puzir: completion_condition; voronin_docs1_fail_puzir: fail_condition (configs/gameplay/tasks_kostya.xml:997)
- Цель 1: zonedocs_have1: completion_condition (configs/gameplay/tasks_kostya.xml:1004)
- Цель 2: zonedocs_have2: completion_condition (configs/gameplay/tasks_kostya.xml:1008)
- Цель 3: zonedocs_have3: completion_condition (configs/gameplay/tasks_kostya.xml:1012)
- Цель 4: zonedocs_have4: completion_condition (configs/gameplay/tasks_kostya.xml:1016)
- Цель 5: zonedocs_have5: completion_condition (configs/gameplay/tasks_kostya.xml:1020)
- Цель 6: zonedocs_have6: completion_condition (configs/gameplay/tasks_kostya.xml:1024)

## Собрать части дoкументoв в Тёмной Долине — zonedocs_td
- Источник: configs/gameplay/tasks_kostya.xml:1029.
- Локации: l05_bar.
- Запуск через info: voronin_docs1_start_td.
- Цель 0: voronin_docs1_done_td: completion_condition; voronin_docs1_fail_td: fail_condition (configs/gameplay/tasks_kostya.xml:1031)
- Цель 1: zonedocs_have1: completion_condition (configs/gameplay/tasks_kostya.xml:1038)
- Цель 10: zonedocs_have10: completion_condition (configs/gameplay/tasks_kostya.xml:1074)
- Цель 11: zonedocs_have11: completion_condition (configs/gameplay/tasks_kostya.xml:1078)
- Цель 12: zonedocs_have12: completion_condition (configs/gameplay/tasks_kostya.xml:1082)
- Цель 13: zonedocs_have13: completion_condition (configs/gameplay/tasks_kostya.xml:1086)
- Цель 14: zonedocs_have14: completion_condition (configs/gameplay/tasks_kostya.xml:1090)
- Цель 15: zonedocs_have15: completion_condition (configs/gameplay/tasks_kostya.xml:1094)
- Цель 16: zonedocs_have16: completion_condition (configs/gameplay/tasks_kostya.xml:1098)
- Цель 17: zonedocs_have17: completion_condition (configs/gameplay/tasks_kostya.xml:1102)
- Цель 18: zonedocs_have18: completion_condition (configs/gameplay/tasks_kostya.xml:1106)
- Цель 19: zonedocs_have19: completion_condition (configs/gameplay/tasks_kostya.xml:1110)
- Цель 2: zonedocs_have2: completion_condition (configs/gameplay/tasks_kostya.xml:1042)
- Цель 20: zonedocs_have20: completion_condition (configs/gameplay/tasks_kostya.xml:1114)
- Цель 21: zonedocs_have21: completion_condition (configs/gameplay/tasks_kostya.xml:1118)
- Цель 22: zonedocs_have22: completion_condition (configs/gameplay/tasks_kostya.xml:1122)
- Цель 23: zonedocs_have23: completion_condition (configs/gameplay/tasks_kostya.xml:1126)
- Цель 24: zonedocs_have24: completion_condition (configs/gameplay/tasks_kostya.xml:1130)
- Цель 25: zonedocs_have25: completion_condition (configs/gameplay/tasks_kostya.xml:1134)
- Цель 26: zonedocs_have26: completion_condition (configs/gameplay/tasks_kostya.xml:1138)
- Цель 27: zonedocs_have27: completion_condition (configs/gameplay/tasks_kostya.xml:1142)
- Цель 28: zonedocs_have28: completion_condition (configs/gameplay/tasks_kostya.xml:1146)
- Цель 29: zonedocs_have29: completion_condition (configs/gameplay/tasks_kostya.xml:1150)
- Цель 3: zonedocs_have3: completion_condition (configs/gameplay/tasks_kostya.xml:1046)
- Цель 30: zonedocs_have30: completion_condition (configs/gameplay/tasks_kostya.xml:1154)
- Цель 4: zonedocs_have4: completion_condition (configs/gameplay/tasks_kostya.xml:1050)
- Цель 5: zonedocs_have5: completion_condition (configs/gameplay/tasks_kostya.xml:1054)
- Цель 6: zonedocs_have6: completion_condition (configs/gameplay/tasks_kostya.xml:1058)
- Цель 7: zonedocs_have7: completion_condition (configs/gameplay/tasks_kostya.xml:1062)
- Цель 8: zonedocs_have8: completion_condition (configs/gameplay/tasks_kostya.xml:1066)
- Цель 9: zonedocs_have9: completion_condition (configs/gameplay/tasks_kostya.xml:1070)

## Собрать части дoкументoв на Агропроме — zonedocs_agro
- Источник: configs/gameplay/tasks_kostya.xml:881.
- Локации: l05_bar.
- Запуск через info: voronin_docs1_start_agro.
- Цель 0: voronin_docs1_done_agro: completion_condition; voronin_docs1_fail_agro: fail_condition (configs/gameplay/tasks_kostya.xml:883)
- Цель 1: zonedocs_have1: completion_condition (configs/gameplay/tasks_kostya.xml:890)
- Цель 10: zonedocs_have10: completion_condition (configs/gameplay/tasks_kostya.xml:926)
- Цель 11: zonedocs_have11: completion_condition (configs/gameplay/tasks_kostya.xml:930)
- Цель 12: zonedocs_have12: completion_condition (configs/gameplay/tasks_kostya.xml:934)
- Цель 13: zonedocs_have13: completion_condition (configs/gameplay/tasks_kostya.xml:938)
- Цель 14: zonedocs_have14: completion_condition (configs/gameplay/tasks_kostya.xml:942)
- Цель 15: zonedocs_have15: completion_condition (configs/gameplay/tasks_kostya.xml:946)
- Цель 16: zonedocs_have16: completion_condition (configs/gameplay/tasks_kostya.xml:950)
- Цель 17: zonedocs_have17: completion_condition (configs/gameplay/tasks_kostya.xml:954)
- Цель 18: zonedocs_have18: completion_condition (configs/gameplay/tasks_kostya.xml:958)
- Цель 19: zonedocs_have19: completion_condition (configs/gameplay/tasks_kostya.xml:962)
- Цель 2: zonedocs_have2: completion_condition (configs/gameplay/tasks_kostya.xml:894)
- Цель 20: zonedocs_have20: completion_condition (configs/gameplay/tasks_kostya.xml:966)
- Цель 21: zonedocs_have21: completion_condition (configs/gameplay/tasks_kostya.xml:970)
- Цель 22: zonedocs_have22: completion_condition (configs/gameplay/tasks_kostya.xml:974)
- Цель 23: zonedocs_have23: completion_condition (configs/gameplay/tasks_kostya.xml:978)
- Цель 24: zonedocs_have24: completion_condition (configs/gameplay/tasks_kostya.xml:982)
- Цель 25: zonedocs_have25: completion_condition (configs/gameplay/tasks_kostya.xml:986)
- Цель 26: zonedocs_have26: completion_condition (configs/gameplay/tasks_kostya.xml:990)
- Цель 3: zonedocs_have3: completion_condition (configs/gameplay/tasks_kostya.xml:898)
- Цель 4: zonedocs_have4: completion_condition (configs/gameplay/tasks_kostya.xml:902)
- Цель 5: zonedocs_have5: completion_condition (configs/gameplay/tasks_kostya.xml:906)
- Цель 6: zonedocs_have6: completion_condition (configs/gameplay/tasks_kostya.xml:910)
- Цель 7: zonedocs_have7: completion_condition (configs/gameplay/tasks_kostya.xml:914)
- Цель 8: zonedocs_have8: completion_condition (configs/gameplay/tasks_kostya.xml:918)
- Цель 9: zonedocs_have9: completion_condition (configs/gameplay/tasks_kostya.xml:922)

## Собрать части дoкументoв на Армейских Складах — zonedocs_as
- Источник: configs/gameplay/tasks_kostya.xml:1429.
- Локации: l05_bar.
- Запуск через info: voronin_docs1_start_as.
- Цель 0: voronin_docs1_done_as: completion_condition; voronin_docs1_fail_as: fail_condition (configs/gameplay/tasks_kostya.xml:1431)
- Цель 1: zonedocs_have1: completion_condition (configs/gameplay/tasks_kostya.xml:1438)
- Цель 10: zonedocs_have10: completion_condition (configs/gameplay/tasks_kostya.xml:1474)
- Цель 11: zonedocs_have11: completion_condition (configs/gameplay/tasks_kostya.xml:1478)
- Цель 12: zonedocs_have12: completion_condition (configs/gameplay/tasks_kostya.xml:1482)
- Цель 13: zonedocs_have13: completion_condition (configs/gameplay/tasks_kostya.xml:1486)
- Цель 14: zonedocs_have14: completion_condition (configs/gameplay/tasks_kostya.xml:1490)
- Цель 15: zonedocs_have15: completion_condition (configs/gameplay/tasks_kostya.xml:1494)
- Цель 16: zonedocs_have16: completion_condition (configs/gameplay/tasks_kostya.xml:1498)
- Цель 17: zonedocs_have17: completion_condition (configs/gameplay/tasks_kostya.xml:1502)
- Цель 18: zonedocs_have18: completion_condition (configs/gameplay/tasks_kostya.xml:1506)
- Цель 19: zonedocs_have19: completion_condition (configs/gameplay/tasks_kostya.xml:1510)
- Цель 2: zonedocs_have2: completion_condition (configs/gameplay/tasks_kostya.xml:1442)
- Цель 20: zonedocs_have20: completion_condition (configs/gameplay/tasks_kostya.xml:1514)
- Цель 21: zonedocs_have21: completion_condition (configs/gameplay/tasks_kostya.xml:1518)
- Цель 22: zonedocs_have22: completion_condition (configs/gameplay/tasks_kostya.xml:1522)
- Цель 23: zonedocs_have23: completion_condition (configs/gameplay/tasks_kostya.xml:1526)
- Цель 24: zonedocs_have24: completion_condition (configs/gameplay/tasks_kostya.xml:1530)
- Цель 3: zonedocs_have3: completion_condition (configs/gameplay/tasks_kostya.xml:1446)
- Цель 4: zonedocs_have4: completion_condition (configs/gameplay/tasks_kostya.xml:1450)
- Цель 5: zonedocs_have5: completion_condition (configs/gameplay/tasks_kostya.xml:1454)
- Цель 6: zonedocs_have6: completion_condition (configs/gameplay/tasks_kostya.xml:1458)
- Цель 7: zonedocs_have7: completion_condition (configs/gameplay/tasks_kostya.xml:1462)
- Цель 8: zonedocs_have8: completion_condition (configs/gameplay/tasks_kostya.xml:1466)
- Цель 9: zonedocs_have9: completion_condition (configs/gameplay/tasks_kostya.xml:1470)

## Собрать части дoкументoв на АТП — zonedocs_atp
- Источник: configs/gameplay/tasks_kostya.xml:1159.
- Локации: l05_bar.
- Запуск через info: voronin_docs1_start_atp.
- Цель 0: voronin_docs1_done_atp: completion_condition; voronin_docs1_fail_atp: fail_condition (configs/gameplay/tasks_kostya.xml:1161)
- Цель 1: zonedocs_have1: completion_condition (configs/gameplay/tasks_kostya.xml:1168)
- Цель 10: zonedocs_have10: completion_condition (configs/gameplay/tasks_kostya.xml:1204)
- Цель 11: zonedocs_have11: completion_condition (configs/gameplay/tasks_kostya.xml:1208)
- Цель 12: zonedocs_have12: completion_condition (configs/gameplay/tasks_kostya.xml:1212)
- Цель 13: zonedocs_have13: completion_condition (configs/gameplay/tasks_kostya.xml:1216)
- Цель 14: zonedocs_have14: completion_condition (configs/gameplay/tasks_kostya.xml:1220)
- Цель 15: zonedocs_have15: completion_condition (configs/gameplay/tasks_kostya.xml:1224)
- Цель 2: zonedocs_have2: completion_condition (configs/gameplay/tasks_kostya.xml:1172)
- Цель 3: zonedocs_have3: completion_condition (configs/gameplay/tasks_kostya.xml:1176)
- Цель 4: zonedocs_have4: completion_condition (configs/gameplay/tasks_kostya.xml:1180)
- Цель 5: zonedocs_have5: completion_condition (configs/gameplay/tasks_kostya.xml:1184)
- Цель 6: zonedocs_have6: completion_condition (configs/gameplay/tasks_kostya.xml:1188)
- Цель 7: zonedocs_have7: completion_condition (configs/gameplay/tasks_kostya.xml:1192)
- Цель 8: zonedocs_have8: completion_condition (configs/gameplay/tasks_kostya.xml:1196)
- Цель 9: zonedocs_have9: completion_condition (configs/gameplay/tasks_kostya.xml:1200)

## Собрать части дoкументoв на Болотах — zonedocs_marsh
- Источник: configs/gameplay/tasks_kostya.xml:751.
- Локации: l05_bar.
- Запуск через info: voronin_docs1_start_marsh.
- Цель 0: voronin_docs1_done_marsh: completion_condition; voronin_docs1_fail_marsh: fail_condition (configs/gameplay/tasks_kostya.xml:753)
- Цель 1: zonedocs_have1: completion_condition (configs/gameplay/tasks_kostya.xml:760)
- Цель 10: zonedocs_have10: completion_condition (configs/gameplay/tasks_kostya.xml:796)
- Цель 11: zonedocs_have11: completion_condition (configs/gameplay/tasks_kostya.xml:800)
- Цель 12: zonedocs_have12: completion_condition (configs/gameplay/tasks_kostya.xml:804)
- Цель 13: zonedocs_have13: completion_condition (configs/gameplay/tasks_kostya.xml:808)
- Цель 14: zonedocs_have14: completion_condition (configs/gameplay/tasks_kostya.xml:812)
- Цель 15: zonedocs_have15: completion_condition (configs/gameplay/tasks_kostya.xml:816)
- Цель 16: zonedocs_have16: completion_condition (configs/gameplay/tasks_kostya.xml:820)
- Цель 17: zonedocs_have17: completion_condition (configs/gameplay/tasks_kostya.xml:824)
- Цель 18: zonedocs_have18: completion_condition (configs/gameplay/tasks_kostya.xml:828)
- Цель 19: zonedocs_have19: completion_condition (configs/gameplay/tasks_kostya.xml:832)
- Цель 2: zonedocs_have2: completion_condition (configs/gameplay/tasks_kostya.xml:764)
- Цель 20: zonedocs_have20: completion_condition (configs/gameplay/tasks_kostya.xml:836)
- Цель 21: zonedocs_have21: completion_condition (configs/gameplay/tasks_kostya.xml:840)
- Цель 22: zonedocs_have22: completion_condition (configs/gameplay/tasks_kostya.xml:844)
- Цель 23: zonedocs_have23: completion_condition (configs/gameplay/tasks_kostya.xml:848)
- Цель 24: zonedocs_have24: completion_condition (configs/gameplay/tasks_kostya.xml:852)
- Цель 25: zonedocs_have25: completion_condition (configs/gameplay/tasks_kostya.xml:856)
- Цель 26: zonedocs_have26: completion_condition (configs/gameplay/tasks_kostya.xml:860)
- Цель 27: zonedocs_have27: completion_condition (configs/gameplay/tasks_kostya.xml:864)
- Цель 28: zonedocs_have28: completion_condition (configs/gameplay/tasks_kostya.xml:868)
- Цель 29: zonedocs_have29: completion_condition (configs/gameplay/tasks_kostya.xml:872)
- Цель 3: zonedocs_have3: completion_condition (configs/gameplay/tasks_kostya.xml:768)
- Цель 30: zonedocs_have30: completion_condition (configs/gameplay/tasks_kostya.xml:876)
- Цель 4: zonedocs_have4: completion_condition (configs/gameplay/tasks_kostya.xml:772)
- Цель 5: zonedocs_have5: completion_condition (configs/gameplay/tasks_kostya.xml:776)
- Цель 6: zonedocs_have6: completion_condition (configs/gameplay/tasks_kostya.xml:780)
- Цель 7: zonedocs_have7: completion_condition (configs/gameplay/tasks_kostya.xml:784)
- Цель 8: zonedocs_have8: completion_condition (configs/gameplay/tasks_kostya.xml:788)
- Цель 9: zonedocs_have9: completion_condition (configs/gameplay/tasks_kostya.xml:792)

## Собрать части дoкументoв на Дикой Территории — zonedocs_dt
- Источник: configs/gameplay/tasks_kostya.xml:1229.
- Локации: l05_bar.
- Запуск через info: voronin_docs1_start_dt.
- Цель 0: voronin_docs1_done_dt: completion_condition; voronin_docs1_fail_dt: fail_condition (configs/gameplay/tasks_kostya.xml:1231)
- Цель 1: zonedocs_have1: completion_condition (configs/gameplay/tasks_kostya.xml:1238)
- Цель 10: zonedocs_have10: completion_condition (configs/gameplay/tasks_kostya.xml:1274)
- Цель 11: zonedocs_have11: completion_condition (configs/gameplay/tasks_kostya.xml:1278)
- Цель 12: zonedocs_have12: completion_condition (configs/gameplay/tasks_kostya.xml:1282)
- Цель 13: zonedocs_have13: completion_condition (configs/gameplay/tasks_kostya.xml:1286)
- Цель 14: zonedocs_have14: completion_condition (configs/gameplay/tasks_kostya.xml:1290)
- Цель 15: zonedocs_have15: completion_condition (configs/gameplay/tasks_kostya.xml:1294)
- Цель 16: zonedocs_have16: completion_condition (configs/gameplay/tasks_kostya.xml:1298)
- Цель 17: zonedocs_have17: completion_condition (configs/gameplay/tasks_kostya.xml:1302)
- Цель 18: zonedocs_have18: completion_condition (configs/gameplay/tasks_kostya.xml:1306)
- Цель 19: zonedocs_have19: completion_condition (configs/gameplay/tasks_kostya.xml:1310)
- Цель 2: zonedocs_have2: completion_condition (configs/gameplay/tasks_kostya.xml:1242)
- Цель 20: zonedocs_have20: completion_condition (configs/gameplay/tasks_kostya.xml:1314)
- Цель 21: zonedocs_have21: completion_condition (configs/gameplay/tasks_kostya.xml:1318)
- Цель 22: zonedocs_have22: completion_condition (configs/gameplay/tasks_kostya.xml:1322)
- Цель 3: zonedocs_have3: completion_condition (configs/gameplay/tasks_kostya.xml:1246)
- Цель 4: zonedocs_have4: completion_condition (configs/gameplay/tasks_kostya.xml:1250)
- Цель 5: zonedocs_have5: completion_condition (configs/gameplay/tasks_kostya.xml:1254)
- Цель 6: zonedocs_have6: completion_condition (configs/gameplay/tasks_kostya.xml:1258)
- Цель 7: zonedocs_have7: completion_condition (configs/gameplay/tasks_kostya.xml:1262)
- Цель 8: zonedocs_have8: completion_condition (configs/gameplay/tasks_kostya.xml:1266)
- Цель 9: zonedocs_have9: completion_condition (configs/gameplay/tasks_kostya.xml:1270)

## Собрать части дoкументoв на Кордоне — zonedocs_esc
- Источник: configs/gameplay/tasks_kostya.xml:501.
- Локации: l05_bar.
- Запуск через info: voronin_docs1_start_esc.
- Цель 0: voronin_docs1_done_esc: completion_condition; voronin_docs1_fail_esc: fail_condition (configs/gameplay/tasks_kostya.xml:503)
- Цель 1: zonedocs_have1: completion_condition (configs/gameplay/tasks_kostya.xml:510)
- Цель 10: zonedocs_have10: completion_condition (configs/gameplay/tasks_kostya.xml:546)
- Цель 11: zonedocs_have11: completion_condition (configs/gameplay/tasks_kostya.xml:550)
- Цель 12: zonedocs_have12: completion_condition (configs/gameplay/tasks_kostya.xml:554)
- Цель 13: zonedocs_have13: completion_condition (configs/gameplay/tasks_kostya.xml:558)
- Цель 14: zonedocs_have14: completion_condition (configs/gameplay/tasks_kostya.xml:562)
- Цель 15: zonedocs_have15: completion_condition (configs/gameplay/tasks_kostya.xml:566)
- Цель 16: zonedocs_have16: completion_condition (configs/gameplay/tasks_kostya.xml:570)
- Цель 17: zonedocs_have17: completion_condition (configs/gameplay/tasks_kostya.xml:574)
- Цель 18: zonedocs_have18: completion_condition (configs/gameplay/tasks_kostya.xml:578)
- Цель 19: zonedocs_have19: completion_condition (configs/gameplay/tasks_kostya.xml:582)
- Цель 2: zonedocs_have2: completion_condition (configs/gameplay/tasks_kostya.xml:514)
- Цель 20: zonedocs_have20: completion_condition (configs/gameplay/tasks_kostya.xml:586)
- Цель 21: zonedocs_have21: completion_condition (configs/gameplay/tasks_kostya.xml:590)
- Цель 22: zonedocs_have22: completion_condition (configs/gameplay/tasks_kostya.xml:594)
- Цель 23: zonedocs_have23: completion_condition (configs/gameplay/tasks_kostya.xml:598)
- Цель 24: zonedocs_have24: completion_condition (configs/gameplay/tasks_kostya.xml:602)
- Цель 25: zonedocs_have25: completion_condition (configs/gameplay/tasks_kostya.xml:606)
- Цель 26: zonedocs_have26: completion_condition (configs/gameplay/tasks_kostya.xml:610)
- Цель 27: zonedocs_have27: completion_condition (configs/gameplay/tasks_kostya.xml:614)
- Цель 28: zonedocs_have28: completion_condition (configs/gameplay/tasks_kostya.xml:618)
- Цель 29: zonedocs_have29: completion_condition (configs/gameplay/tasks_kostya.xml:622)
- Цель 3: zonedocs_have3: completion_condition (configs/gameplay/tasks_kostya.xml:518)
- Цель 30: zonedocs_have30: completion_condition (configs/gameplay/tasks_kostya.xml:626)
- Цель 31: zonedocs_have31: completion_condition (configs/gameplay/tasks_kostya.xml:630)
- Цель 32: zonedocs_have32: completion_condition (configs/gameplay/tasks_kostya.xml:634)
- Цель 33: zonedocs_have33: completion_condition (configs/gameplay/tasks_kostya.xml:638)
- Цель 34: zonedocs_have34: completion_condition (configs/gameplay/tasks_kostya.xml:642)
- Цель 35: zonedocs_have35: completion_condition (configs/gameplay/tasks_kostya.xml:646)
- Цель 36: zonedocs_have36: completion_condition (configs/gameplay/tasks_kostya.xml:650)
- Цель 37: zonedocs_have37: completion_condition (configs/gameplay/tasks_kostya.xml:654)
- Цель 38: zonedocs_have38: completion_condition (configs/gameplay/tasks_kostya.xml:658)
- Цель 39: zonedocs_have39: completion_condition (configs/gameplay/tasks_kostya.xml:662)
- Цель 4: zonedocs_have4: completion_condition (configs/gameplay/tasks_kostya.xml:522)
- Цель 40: zonedocs_have40: completion_condition (configs/gameplay/tasks_kostya.xml:666)
- Цель 41: zonedocs_have41: completion_condition (configs/gameplay/tasks_kostya.xml:670)
- Цель 42: zonedocs_have42: completion_condition (configs/gameplay/tasks_kostya.xml:674)
- Цель 43: zonedocs_have43: completion_condition (configs/gameplay/tasks_kostya.xml:678)
- Цель 44: zonedocs_have44: completion_condition (configs/gameplay/tasks_kostya.xml:682)
- Цель 45: zonedocs_have45: completion_condition (configs/gameplay/tasks_kostya.xml:686)
- Цель 46: zonedocs_have46: completion_condition (configs/gameplay/tasks_kostya.xml:690)
- Цель 47: zonedocs_have47: completion_condition (configs/gameplay/tasks_kostya.xml:694)
- Цель 48: zonedocs_have48: completion_condition (configs/gameplay/tasks_kostya.xml:698)
- Цель 49: zonedocs_have49: completion_condition (configs/gameplay/tasks_kostya.xml:702)
- Цель 5: zonedocs_have5: completion_condition (configs/gameplay/tasks_kostya.xml:526)
- Цель 50: zonedocs_have50: completion_condition (configs/gameplay/tasks_kostya.xml:706)
- Цель 51: zonedocs_have51: completion_condition (configs/gameplay/tasks_kostya.xml:710)
- Цель 52: zonedocs_have52: completion_condition (configs/gameplay/tasks_kostya.xml:714)
- Цель 53: zonedocs_have53: completion_condition (configs/gameplay/tasks_kostya.xml:718)
- Цель 54: zonedocs_have54: completion_condition (configs/gameplay/tasks_kostya.xml:722)
- Цель 55: zonedocs_have55: completion_condition (configs/gameplay/tasks_kostya.xml:726)
- Цель 56: zonedocs_have56: completion_condition (configs/gameplay/tasks_kostya.xml:730)
- Цель 57: zonedocs_have57: completion_condition (configs/gameplay/tasks_kostya.xml:734)
- Цель 58: zonedocs_have58: completion_condition (configs/gameplay/tasks_kostya.xml:738)
- Цель 59: zonedocs_have59: completion_condition (configs/gameplay/tasks_kostya.xml:742)
- Цель 6: zonedocs_have6: completion_condition (configs/gameplay/tasks_kostya.xml:530)
- Цель 60: zonedocs_have60: completion_condition (configs/gameplay/tasks_kostya.xml:746)
- Цель 7: zonedocs_have7: completion_condition (configs/gameplay/tasks_kostya.xml:534)
- Цель 8: zonedocs_have8: completion_condition (configs/gameplay/tasks_kostya.xml:538)
- Цель 9: zonedocs_have9: completion_condition (configs/gameplay/tasks_kostya.xml:542)

## Собрать части дoкументoв на Свалке — zonedocs_garbage
- Источник: configs/gameplay/tasks_kostya.xml:251.
- Локации: l05_bar.
- Запуск через info: voronin_docs1_start_garbage.
- Цель 0: voronin_docs1_done_garbage: completion_condition; voronin_docs1_fail_garbage: fail_condition (configs/gameplay/tasks_kostya.xml:253)
- Цель 1: zonedocs_have1: completion_condition (configs/gameplay/tasks_kostya.xml:260)
- Цель 10: zonedocs_have10: completion_condition (configs/gameplay/tasks_kostya.xml:296)
- Цель 11: zonedocs_have11: completion_condition (configs/gameplay/tasks_kostya.xml:300)
- Цель 12: zonedocs_have12: completion_condition (configs/gameplay/tasks_kostya.xml:304)
- Цель 13: zonedocs_have13: completion_condition (configs/gameplay/tasks_kostya.xml:308)
- Цель 14: zonedocs_have14: completion_condition (configs/gameplay/tasks_kostya.xml:312)
- Цель 15: zonedocs_have15: completion_condition (configs/gameplay/tasks_kostya.xml:316)
- Цель 16: zonedocs_have16: completion_condition (configs/gameplay/tasks_kostya.xml:320)
- Цель 17: zonedocs_have17: completion_condition (configs/gameplay/tasks_kostya.xml:324)
- Цель 18: zonedocs_have18: completion_condition (configs/gameplay/tasks_kostya.xml:328)
- Цель 19: zonedocs_have19: completion_condition (configs/gameplay/tasks_kostya.xml:332)
- Цель 2: zonedocs_have2: completion_condition (configs/gameplay/tasks_kostya.xml:264)
- Цель 20: zonedocs_have20: completion_condition (configs/gameplay/tasks_kostya.xml:336)
- Цель 21: zonedocs_have21: completion_condition (configs/gameplay/tasks_kostya.xml:340)
- Цель 22: zonedocs_have22: completion_condition (configs/gameplay/tasks_kostya.xml:344)
- Цель 23: zonedocs_have23: completion_condition (configs/gameplay/tasks_kostya.xml:348)
- Цель 24: zonedocs_have24: completion_condition (configs/gameplay/tasks_kostya.xml:352)
- Цель 25: zonedocs_have25: completion_condition (configs/gameplay/tasks_kostya.xml:356)
- Цель 26: zonedocs_have26: completion_condition (configs/gameplay/tasks_kostya.xml:360)
- Цель 27: zonedocs_have27: completion_condition (configs/gameplay/tasks_kostya.xml:364)
- Цель 28: zonedocs_have28: completion_condition (configs/gameplay/tasks_kostya.xml:368)
- Цель 29: zonedocs_have29: completion_condition (configs/gameplay/tasks_kostya.xml:372)
- Цель 3: zonedocs_have3: completion_condition (configs/gameplay/tasks_kostya.xml:268)
- Цель 30: zonedocs_have30: completion_condition (configs/gameplay/tasks_kostya.xml:376)
- Цель 31: zonedocs_have31: completion_condition (configs/gameplay/tasks_kostya.xml:380)
- Цель 32: zonedocs_have32: completion_condition (configs/gameplay/tasks_kostya.xml:384)
- Цель 33: zonedocs_have33: completion_condition (configs/gameplay/tasks_kostya.xml:388)
- Цель 34: zonedocs_have34: completion_condition (configs/gameplay/tasks_kostya.xml:392)
- Цель 35: zonedocs_have35: completion_condition (configs/gameplay/tasks_kostya.xml:396)
- Цель 36: zonedocs_have36: completion_condition (configs/gameplay/tasks_kostya.xml:400)
- Цель 37: zonedocs_have37: completion_condition (configs/gameplay/tasks_kostya.xml:404)
- Цель 38: zonedocs_have38: completion_condition (configs/gameplay/tasks_kostya.xml:408)
- Цель 39: zonedocs_have39: completion_condition (configs/gameplay/tasks_kostya.xml:412)
- Цель 4: zonedocs_have4: completion_condition (configs/gameplay/tasks_kostya.xml:272)
- Цель 40: zonedocs_have40: completion_condition (configs/gameplay/tasks_kostya.xml:416)
- Цель 41: zonedocs_have41: completion_condition (configs/gameplay/tasks_kostya.xml:420)
- Цель 42: zonedocs_have42: completion_condition (configs/gameplay/tasks_kostya.xml:424)
- Цель 43: zonedocs_have43: completion_condition (configs/gameplay/tasks_kostya.xml:428)
- Цель 44: zonedocs_have44: completion_condition (configs/gameplay/tasks_kostya.xml:432)
- Цель 45: zonedocs_have45: completion_condition (configs/gameplay/tasks_kostya.xml:436)
- Цель 46: zonedocs_have46: completion_condition (configs/gameplay/tasks_kostya.xml:440)
- Цель 47: zonedocs_have47: completion_condition (configs/gameplay/tasks_kostya.xml:444)
- Цель 48: zonedocs_have48: completion_condition (configs/gameplay/tasks_kostya.xml:448)
- Цель 49: zonedocs_have49: completion_condition (configs/gameplay/tasks_kostya.xml:452)
- Цель 5: zonedocs_have5: completion_condition (configs/gameplay/tasks_kostya.xml:276)
- Цель 50: zonedocs_have50: completion_condition (configs/gameplay/tasks_kostya.xml:456)
- Цель 51: zonedocs_have51: completion_condition (configs/gameplay/tasks_kostya.xml:460)
- Цель 52: zonedocs_have52: completion_condition (configs/gameplay/tasks_kostya.xml:464)
- Цель 53: zonedocs_have53: completion_condition (configs/gameplay/tasks_kostya.xml:468)
- Цель 54: zonedocs_have54: completion_condition (configs/gameplay/tasks_kostya.xml:472)
- Цель 55: zonedocs_have55: completion_condition (configs/gameplay/tasks_kostya.xml:476)
- Цель 56: zonedocs_have56: completion_condition (configs/gameplay/tasks_kostya.xml:480)
- Цель 57: zonedocs_have57: completion_condition (configs/gameplay/tasks_kostya.xml:484)
- Цель 58: zonedocs_have58: completion_condition (configs/gameplay/tasks_kostya.xml:488)
- Цель 59: zonedocs_have59: completion_condition (configs/gameplay/tasks_kostya.xml:492)
- Цель 6: zonedocs_have6: completion_condition (configs/gameplay/tasks_kostya.xml:280)
- Цель 60: zonedocs_have60: completion_condition (configs/gameplay/tasks_kostya.xml:496)
- Цель 7: zonedocs_have7: completion_condition (configs/gameplay/tasks_kostya.xml:284)
- Цель 8: zonedocs_have8: completion_condition (configs/gameplay/tasks_kostya.xml:288)
- Цель 9: zonedocs_have9: completion_condition (configs/gameplay/tasks_kostya.xml:292)

## Собрать части дoкументoв на Янтаре — zonedocs_yan
- Источник: configs/gameplay/tasks_kostya.xml:1327.
- Локации: l05_bar.
- Запуск через info: voronin_docs1_start_yan.
- Цель 0: voronin_docs1_done_yan: completion_condition; voronin_docs1_fail_yan: fail_condition (configs/gameplay/tasks_kostya.xml:1329)
- Цель 1: zonedocs_have1: completion_condition (configs/gameplay/tasks_kostya.xml:1336)
- Цель 10: zonedocs_have10: completion_condition (configs/gameplay/tasks_kostya.xml:1372)
- Цель 11: zonedocs_have11: completion_condition (configs/gameplay/tasks_kostya.xml:1376)
- Цель 12: zonedocs_have12: completion_condition (configs/gameplay/tasks_kostya.xml:1380)
- Цель 13: zonedocs_have13: completion_condition (configs/gameplay/tasks_kostya.xml:1384)
- Цель 14: zonedocs_have14: completion_condition (configs/gameplay/tasks_kostya.xml:1388)
- Цель 15: zonedocs_have15: completion_condition (configs/gameplay/tasks_kostya.xml:1392)
- Цель 16: zonedocs_have16: completion_condition (configs/gameplay/tasks_kostya.xml:1396)
- Цель 17: zonedocs_have17: completion_condition (configs/gameplay/tasks_kostya.xml:1400)
- Цель 18: zonedocs_have18: completion_condition (configs/gameplay/tasks_kostya.xml:1404)
- Цель 19: zonedocs_have19: completion_condition (configs/gameplay/tasks_kostya.xml:1408)
- Цель 2: zonedocs_have2: completion_condition (configs/gameplay/tasks_kostya.xml:1340)
- Цель 20: zonedocs_have20: completion_condition (configs/gameplay/tasks_kostya.xml:1412)
- Цель 21: zonedocs_have21: completion_condition (configs/gameplay/tasks_kostya.xml:1416)
- Цель 22: zonedocs_have22: completion_condition (configs/gameplay/tasks_kostya.xml:1420)
- Цель 23: zonedocs_have23: completion_condition (configs/gameplay/tasks_kostya.xml:1424)
- Цель 3: zonedocs_have3: completion_condition (configs/gameplay/tasks_kostya.xml:1344)
- Цель 4: zonedocs_have4: completion_condition (configs/gameplay/tasks_kostya.xml:1348)
- Цель 5: zonedocs_have5: completion_condition (configs/gameplay/tasks_kostya.xml:1352)
- Цель 6: zonedocs_have6: completion_condition (configs/gameplay/tasks_kostya.xml:1356)
- Цель 7: zonedocs_have7: completion_condition (configs/gameplay/tasks_kostya.xml:1360)
- Цель 8: zonedocs_have8: completion_condition (configs/gameplay/tasks_kostya.xml:1364)
- Цель 9: zonedocs_have9: completion_condition (configs/gameplay/tasks_kostya.xml:1368)

## Спасение — doktor_lekar1
- Источник: configs/gameplay/tasks_kostya.xml:1570.
- Локации: l01_escape, l11_pripyat.
- Запуск через info: doktor_lekar1_start.
- Цель 0: doktor_lekar1_done: completion_condition (configs/gameplay/tasks_kostya.xml:1572)
- Цель 1: doktor_lekar1_have: completion_condition (configs/gameplay/tasks_kostya.xml:1578)
- Цель 2: doktor_lekar1_done: completion_condition (configs/gameplay/tasks_kostya.xml:1582)

## Тайник "Монолита" — tm_find
- Источник: configs/gameplay/tasks_kostya.xml:2953.
- Локации: не подтверждено.
- Запуск через info: tm_find_info_done.
- Цель 0: dragunov_ohota_new: completion_condition (configs/gameplay/tasks_kostya.xml:2955)
- Цель 1: tm_find_all: completion_condition (configs/gameplay/tasks_kostya.xml:2961)
- Цель 2: tm_find_done: completion_condition (configs/gameplay/tasks_kostya.xml:2965)
- Цель 3: dragunov_ohota_new: completion_condition; dragunof_npc: target_story_id (configs/gameplay/tasks_kostya.xml:2969)
- Явные предметы: af_fallen_angel count=1 (scripts/akill/dragunov_ohota.script:20); af_fontan count=1 (scripts/akill/dragunov_ohota.script:19); af_glass count=1 (scripts/akill/dragunov_ohota.script:18); af_kletka count=1 (scripts/akill/dragunov_ohota.script:26); af_kokon count=1 (scripts/akill/dragunov_ohota.script:14); af_kvazar count=1 (scripts/akill/dragunov_ohota.script:24); af_mayak count=1 (scripts/akill/dragunov_ohota.script:25); af_parazit count=1 (scripts/akill/dragunov_ohota.script:22); af_prisoska count=1 (scripts/akill/dragunov_ohota.script:15); af_propeller count=1 (scripts/akill/dragunov_ohota.script:23); af_pylesos count=1 (scripts/akill/dragunov_ohota.script:17); af_sandstown count=1 (scripts/akill/dragunov_ohota.script:16); af_vinograd count=1 (scripts/akill/dragunov_ohota.script:21); treasure_item count=1 (scripts/akill/dragunov_ohota.script:13)
- Эффекты callback (не гарантированная награда): gives_item ammo_gauss count=3 (scripts/akill/dragunov_ohota.script:45); gives_item cube_chip count=1 (scripts/akill/dragunov_ohota.script:43); gives_item wpn_gauss_ves count=1 (scripts/akill/dragunov_ohota.script:44); removes_item af_fallen_angel count=1 (scripts/akill/dragunov_ohota.script:36); removes_item af_fontan count=1 (scripts/akill/dragunov_ohota.script:35); removes_item af_glass count=1 (scripts/akill/dragunov_ohota.script:34); removes_item af_kletka count=1 (scripts/akill/dragunov_ohota.script:42); removes_item af_kokon count=1 (scripts/akill/dragunov_ohota.script:30); removes_item af_kvazar count=1 (scripts/akill/dragunov_ohota.script:40); removes_item af_mayak count=1 (scripts/akill/dragunov_ohota.script:41); removes_item af_parazit count=1 (scripts/akill/dragunov_ohota.script:38); removes_item af_prisoska count=1 (scripts/akill/dragunov_ohota.script:31); removes_item af_propeller count=1 (scripts/akill/dragunov_ohota.script:39); removes_item af_pylesos count=1 (scripts/akill/dragunov_ohota.script:33); removes_item af_sandstown count=1 (scripts/akill/dragunov_ohota.script:32)

## Тайник Кости: Агропром — agroprom_taynik1
- Источник: configs/gameplay/tasks_kostya.xml:2371.
- Локации: l01_escape.
- Запуск через info: kostya_agroprom_taynik_start1.
- Цель 0: kostya_agroprom_taynik_done: completion_condition (configs/gameplay/tasks_kostya.xml:2373)
- Цель 1: kostya_dialog.esc_pda5_have: completion_condition; kostya_agroprom_taynik_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2379)
- Цель 2: kostya_agroprom_taynik_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2384)
- Явные предметы: kostya_pda5 count=default_or_computed (scripts/kostya_dialog.script:1701)

## Тайник Кости: Агропром — agroprom_taynik2
- Источник: configs/gameplay/tasks_kostya.xml:2392.
- Локации: l01_escape.
- Запуск через info: kostya_agroprom_taynik_start2.
- Цель 0: kostya_agroprom_taynik_done: completion_condition (configs/gameplay/tasks_kostya.xml:2394)
- Цель 1: kostya_dialog.esc_pda5_have: completion_condition; kostya_agroprom_taynik_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2400)
- Цель 2: kostya_agroprom_taynik_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2405)
- Явные предметы: kostya_pda5 count=default_or_computed (scripts/kostya_dialog.script:1701)

## Тайник Кости: Агропром — agroprom_taynik3
- Источник: configs/gameplay/tasks_kostya.xml:2413.
- Локации: l01_escape.
- Запуск через info: kostya_agroprom_taynik_start3.
- Цель 0: kostya_agroprom_taynik_done: completion_condition (configs/gameplay/tasks_kostya.xml:2415)
- Цель 1: kostya_dialog.esc_pda5_have: completion_condition; kostya_agroprom_taynik_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2421)
- Цель 2: kostya_agroprom_taynik_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2426)
- Явные предметы: kostya_pda5 count=default_or_computed (scripts/kostya_dialog.script:1701)

## Тайник Кости: Агропром — agroprom_taynik4
- Источник: configs/gameplay/tasks_kostya.xml:2434.
- Локации: l01_escape.
- Запуск через info: kostya_agroprom_taynik_start4.
- Цель 0: kostya_agroprom_taynik_done: completion_condition (configs/gameplay/tasks_kostya.xml:2436)
- Цель 1: kostya_dialog.esc_pda5_have: completion_condition; kostya_agroprom_taynik_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2442)
- Цель 2: kostya_agroprom_taynik_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2447)
- Явные предметы: kostya_pda5 count=default_or_computed (scripts/kostya_dialog.script:1701)

## Тайник Кости: Агропром — agroprom_taynik5
- Источник: configs/gameplay/tasks_kostya.xml:2455.
- Локации: l01_escape.
- Запуск через info: kostya_agroprom_taynik_start5.
- Цель 0: kostya_agroprom_taynik_done: completion_condition (configs/gameplay/tasks_kostya.xml:2457)
- Цель 1: kostya_dialog.esc_pda5_have: completion_condition; kostya_agroprom_taynik_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2463)
- Цель 2: kostya_agroprom_taynik_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2468)
- Явные предметы: kostya_pda5 count=default_or_computed (scripts/kostya_dialog.script:1701)

## Тайник Кости: Агропром — agroprom_taynik6
- Источник: configs/gameplay/tasks_kostya.xml:2476.
- Локации: l01_escape.
- Запуск через info: kostya_agroprom_taynik_start6.
- Цель 0: kostya_agroprom_taynik_done: completion_condition (configs/gameplay/tasks_kostya.xml:2478)
- Цель 1: kostya_dialog.esc_pda5_have: completion_condition; kostya_agroprom_taynik_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2484)
- Цель 2: kostya_agroprom_taynik_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2489)
- Явные предметы: kostya_pda5 count=default_or_computed (scripts/kostya_dialog.script:1701)

## Тайник Кости: Армейские Склады — as_taynik1
- Источник: configs/gameplay/tasks_kostya.xml:2623.
- Локации: l01_escape.
- Запуск через info: kostya_as_taynik_start1.
- Цель 0: kostya_as_taynik_done: completion_condition (configs/gameplay/tasks_kostya.xml:2625)
- Цель 1: kostya_dialog.esc_pda6_have: completion_condition; kostya_as_taynik_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2631)
- Цель 2: kostya_as_taynik_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2636)
- Явные предметы: kostya_pda6 count=default_or_computed (scripts/kostya_dialog.script:1713)

## Тайник Кости: Армейские Склады — as_taynik2
- Источник: configs/gameplay/tasks_kostya.xml:2644.
- Локации: l01_escape.
- Запуск через info: kostya_as_taynik_start2.
- Цель 0: kostya_as_taynik_done: completion_condition (configs/gameplay/tasks_kostya.xml:2646)
- Цель 1: kostya_dialog.esc_pda6_have: completion_condition; kostya_as_taynik_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2652)
- Цель 2: kostya_as_taynik_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2657)
- Явные предметы: kostya_pda6 count=default_or_computed (scripts/kostya_dialog.script:1713)

## Тайник Кости: Армейские Склады — as_taynik3
- Источник: configs/gameplay/tasks_kostya.xml:2665.
- Локации: l01_escape.
- Запуск через info: kostya_as_taynik_start3.
- Цель 0: kostya_as_taynik_done: completion_condition (configs/gameplay/tasks_kostya.xml:2667)
- Цель 1: kostya_dialog.esc_pda6_have: completion_condition; kostya_as_taynik_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2673)
- Цель 2: kostya_as_taynik_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2678)
- Явные предметы: kostya_pda6 count=default_or_computed (scripts/kostya_dialog.script:1713)

## Тайник Кости: Армейские Склады — as_taynik4
- Источник: configs/gameplay/tasks_kostya.xml:2686.
- Локации: l01_escape.
- Запуск через info: kostya_as_taynik_start4.
- Цель 0: kostya_as_taynik_done: completion_condition (configs/gameplay/tasks_kostya.xml:2688)
- Цель 1: kostya_dialog.esc_pda6_have: completion_condition; kostya_as_taynik_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2694)
- Цель 2: kostya_as_taynik_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2699)
- Явные предметы: kostya_pda6 count=default_or_computed (scripts/kostya_dialog.script:1713)

## Тайник Кости: Армейские Склады — as_taynik5
- Источник: configs/gameplay/tasks_kostya.xml:2707.
- Локации: l01_escape.
- Запуск через info: kostya_as_taynik_start5.
- Цель 0: kostya_as_taynik_done: completion_condition (configs/gameplay/tasks_kostya.xml:2709)
- Цель 1: kostya_dialog.esc_pda6_have: completion_condition; kostya_as_taynik_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2715)
- Цель 2: kostya_as_taynik_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2720)
- Явные предметы: kostya_pda6 count=default_or_computed (scripts/kostya_dialog.script:1713)

## Тайник Кости: Армейские Склады — as_taynik6
- Источник: configs/gameplay/tasks_kostya.xml:2728.
- Локации: l01_escape.
- Запуск через info: kostya_as_taynik_start6.
- Цель 0: kostya_as_taynik_done: completion_condition (configs/gameplay/tasks_kostya.xml:2730)
- Цель 1: kostya_dialog.esc_pda6_have: completion_condition; kostya_as_taynik_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2736)
- Цель 2: kostya_as_taynik_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2741)
- Явные предметы: kostya_pda6 count=default_or_computed (scripts/kostya_dialog.script:1713)

## Тайник Кости: Кордон — esc_kostya_pda1
- Источник: configs/gameplay/tasks_kostya.xml:2119.
- Локации: l01_escape.
- Запуск через info: escape_kostya_taynik1_startles.
- Цель 0: kostya_pda_done: completion_condition (configs/gameplay/tasks_kostya.xml:2121)
- Цель 1: kostya_dialog.esc_pda_have: completion_condition; kostya_pda_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2127)
- Цель 2: kostya_pda_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2132)
- Явные предметы: kostya_pda count=default_or_computed (scripts/kostya_dialog.script:1640)

## Тайник Кости: Кордон — esc_kostya_pda2
- Источник: configs/gameplay/tasks_kostya.xml:2140.
- Локации: l01_escape.
- Запуск через info: escape_kostya_taynik1_startlager.
- Цель 0: kostya_pda_done: completion_condition (configs/gameplay/tasks_kostya.xml:2142)
- Цель 1: kostya_dialog.esc_pda_have: completion_condition; kostya_pda_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2148)
- Цель 2: kostya_pda_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2153)
- Явные предметы: kostya_pda count=default_or_computed (scripts/kostya_dialog.script:1640)

## Тайник Кости: Кордон — esc_kostya_pda3
- Источник: configs/gameplay/tasks_kostya.xml:2161.
- Локации: l01_escape.
- Запуск через info: escape_kostya_taynik1_startatr.
- Цель 0: kostya_pda_done: completion_condition (configs/gameplay/tasks_kostya.xml:2163)
- Цель 1: kostya_dialog.esc_pda_have: completion_condition; kostya_pda_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2169)
- Цель 2: kostya_pda_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2174)
- Явные предметы: kostya_pda count=default_or_computed (scripts/kostya_dialog.script:1640)

## Тайник Кости: Припять — pripyat_taynik1
- Источник: configs/gameplay/tasks_kostya.xml:2854.
- Локации: l01_escape.
- Запуск через info: kostya_pripyat_taynik1.
- Цель 0: kostya_pripyat_taynik_done: completion_condition (configs/gameplay/tasks_kostya.xml:2856)
- Цель 1: kostya_dialog.esc_pda8_have: completion_condition; kostya_pripyat_taynik_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2862)
- Цель 2: kostya_pripyat_taynik_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2867)
- Явные предметы: kostya_pda8 count=default_or_computed (scripts/kostya_dialog.script:1737)

## Тайник Кости: Припять — pripyat_taynik2
- Источник: configs/gameplay/tasks_kostya.xml:2875.
- Локации: l01_escape.
- Запуск через info: kostya_pripyat_taynik2.
- Цель 0: kostya_pripyat_taynik_done: completion_condition (configs/gameplay/tasks_kostya.xml:2877)
- Цель 1: kostya_dialog.esc_pda8_have: completion_condition; kostya_pripyat_taynik_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2883)
- Цель 2: kostya_pripyat_taynik_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2888)
- Явные предметы: kostya_pda8 count=default_or_computed (scripts/kostya_dialog.script:1737)

## Тайник Кости: Припять — pripyat_taynik3
- Источник: configs/gameplay/tasks_kostya.xml:2896.
- Локации: l01_escape.
- Запуск через info: kostya_pripyat_taynik3.
- Цель 0: kostya_pripyat_taynik_done: completion_condition (configs/gameplay/tasks_kostya.xml:2898)
- Цель 1: kostya_dialog.esc_pda8_have: completion_condition; kostya_pripyat_taynik_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2904)
- Цель 2: kostya_pripyat_taynik_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2909)
- Явные предметы: kostya_pda8 count=default_or_computed (scripts/kostya_dialog.script:1737)

## Тайник Кости: Радар — radar_taynik1
- Источник: configs/gameplay/tasks_kostya.xml:2749.
- Локации: l01_escape.
- Запуск через info: kostya_radar_taynik_start1.
- Цель 0: kostya_radar_taynik_done: completion_condition (configs/gameplay/tasks_kostya.xml:2751)
- Цель 1: kostya_dialog.esc_pda7_have: completion_condition; kostya_radar_taynik_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2757)
- Цель 2: kostya_radar_taynik_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2762)
- Явные предметы: kostya_pda7 count=default_or_computed (scripts/kostya_dialog.script:1725)

## Тайник Кости: Радар — radar_taynik2
- Источник: configs/gameplay/tasks_kostya.xml:2770.
- Локации: l01_escape.
- Запуск через info: kostya_radar_taynik_start2.
- Цель 0: kostya_radar_taynik_done: completion_condition (configs/gameplay/tasks_kostya.xml:2772)
- Цель 1: kostya_dialog.esc_pda7_have: completion_condition; kostya_radar_taynik_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2778)
- Цель 2: kostya_radar_taynik_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2783)
- Явные предметы: kostya_pda7 count=default_or_computed (scripts/kostya_dialog.script:1725)

## Тайник Кости: Радар — radar_taynik3
- Источник: configs/gameplay/tasks_kostya.xml:2791.
- Локации: l01_escape.
- Запуск через info: kostya_radar_taynik_start3.
- Цель 0: kostya_radar_taynik_done: completion_condition (configs/gameplay/tasks_kostya.xml:2793)
- Цель 1: kostya_dialog.esc_pda7_have: completion_condition; kostya_radar_taynik_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2799)
- Цель 2: kostya_radar_taynik_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2804)
- Явные предметы: kostya_pda7 count=default_or_computed (scripts/kostya_dialog.script:1725)

## Тайник Кости: Радар — radar_taynik4
- Источник: configs/gameplay/tasks_kostya.xml:2812.
- Локации: l01_escape.
- Запуск через info: kostya_radar_taynik_start4.
- Цель 0: kostya_radar_taynik_done: completion_condition (configs/gameplay/tasks_kostya.xml:2814)
- Цель 1: kostya_dialog.esc_pda7_have: completion_condition; kostya_radar_taynik_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2820)
- Цель 2: kostya_radar_taynik_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2825)
- Явные предметы: kostya_pda7 count=default_or_computed (scripts/kostya_dialog.script:1725)

## Тайник Кости: Свалка — svalka_taynik1
- Источник: configs/gameplay/tasks_kostya.xml:2203.
- Локации: l01_escape.
- Запуск через info: kostya_svalka_taynik_start1.
- Цель 0: kostya_svalka_taynik_done: completion_condition (configs/gameplay/tasks_kostya.xml:2205)
- Цель 1: kostya_dialog.esc_pda2_have: completion_condition; kostya_svalka_taynik_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2211)
- Цель 2: kostya_svalka_taynik_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2216)
- Явные предметы: kostya_pda2 count=default_or_computed (scripts/kostya_dialog.script:1665)

## Тайник Кости: Свалка — svalka_taynik2
- Источник: configs/gameplay/tasks_kostya.xml:2224.
- Локации: l01_escape.
- Запуск через info: kostya_svalka_taynik_start2.
- Цель 0: kostya_svalka_taynik_done: completion_condition (configs/gameplay/tasks_kostya.xml:2226)
- Цель 1: kostya_dialog.esc_pda2_have: completion_condition; kostya_svalka_taynik_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2232)
- Цель 2: kostya_svalka_taynik_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2237)
- Явные предметы: kostya_pda2 count=default_or_computed (scripts/kostya_dialog.script:1665)

## Тайник Кости: Свалка — svalka_taynik3
- Источник: configs/gameplay/tasks_kostya.xml:2245.
- Локации: l01_escape.
- Запуск через info: kostya_svalka_taynik_start3.
- Цель 0: kostya_svalka_taynik_done: completion_condition (configs/gameplay/tasks_kostya.xml:2247)
- Цель 1: kostya_dialog.esc_pda2_have: completion_condition; kostya_svalka_taynik_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2253)
- Цель 2: kostya_svalka_taynik_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2258)
- Явные предметы: kostya_pda2 count=default_or_computed (scripts/kostya_dialog.script:1665)

## Тайник Кости: Свалка — svalka_taynik4
- Источник: configs/gameplay/tasks_kostya.xml:2266.
- Локации: l01_escape.
- Запуск через info: kostya_svalka_taynik_start4.
- Цель 0: kostya_svalka_taynik_done: completion_condition (configs/gameplay/tasks_kostya.xml:2268)
- Цель 1: kostya_dialog.esc_pda2_have: completion_condition; kostya_svalka_taynik_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2274)
- Цель 2: kostya_svalka_taynik_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2279)
- Явные предметы: kostya_pda2 count=default_or_computed (scripts/kostya_dialog.script:1665)

## Тайник Кости: Свалка — svalka_taynik5
- Источник: configs/gameplay/tasks_kostya.xml:2287.
- Локации: l01_escape.
- Запуск через info: kostya_svalka_taynik_start5.
- Цель 0: kostya_svalka_taynik_done: completion_condition (configs/gameplay/tasks_kostya.xml:2289)
- Цель 1: kostya_dialog.esc_pda2_have: completion_condition; kostya_svalka_taynik_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2295)
- Цель 2: kostya_svalka_taynik_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2300)
- Явные предметы: kostya_pda2 count=default_or_computed (scripts/kostya_dialog.script:1665)

## Тайник Кости: Х-10 — x10_taynik
- Источник: configs/gameplay/tasks_kostya.xml:2833.
- Локации: l01_escape.
- Запуск через info: kostya_x10_taynik_start.
- Цель 0: kostya_x10_taynik_done: completion_condition (configs/gameplay/tasks_kostya.xml:2835)
- Цель 1: kostya_dialog.esc_pda9_have: completion_condition; kostya_x10_taynik_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2841)
- Цель 2: kostya_x10_taynik_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2846)
- Явные предметы: kostya_pda9 count=default_or_computed (scripts/kostya_dialog.script:1749)

## Тайник Кости: Х-18 — x18_taynik1
- Источник: configs/gameplay/tasks_kostya.xml:2308.
- Локации: l01_escape.
- Запуск через info: kostya_x18_taynik_start1.
- Цель 0: kostya_x18_taynik_done: completion_condition (configs/gameplay/tasks_kostya.xml:2310)
- Цель 1: kostya_dialog.esc_pda3_have: completion_condition; kostya_x18_taynik_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2316)
- Цель 2: kostya_x18_taynik_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2321)
- Явные предметы: kostya_pda3 count=default_or_computed (scripts/kostya_dialog.script:1677)

## Тайник Кости: Х-18 — x18_taynik2
- Источник: configs/gameplay/tasks_kostya.xml:2329.
- Локации: l01_escape.
- Запуск через info: kostya_x18_taynik_start2.
- Цель 0: kostya_x18_taynik_done: completion_condition (configs/gameplay/tasks_kostya.xml:2331)
- Цель 1: kostya_dialog.esc_pda3_have: completion_condition; kostya_x18_taynik_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2337)
- Цель 2: kostya_x18_taynik_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2342)
- Явные предметы: kostya_pda3 count=default_or_computed (scripts/kostya_dialog.script:1677)

## Тайник Кости: Х-18 — x18_taynik3
- Источник: configs/gameplay/tasks_kostya.xml:2350.
- Локации: l01_escape.
- Запуск через info: kostya_x18_taynik_start3.
- Цель 0: kostya_x18_taynik_done: completion_condition (configs/gameplay/tasks_kostya.xml:2352)
- Цель 1: kostya_dialog.esc_pda3_have: completion_condition; kostya_x18_taynik_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2358)
- Цель 2: kostya_x18_taynik_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2363)
- Явные предметы: kostya_pda3 count=default_or_computed (scripts/kostya_dialog.script:1677)

## Тайник Кости: Янтарь — yantar_taynik1
- Источник: configs/gameplay/tasks_kostya.xml:2497.
- Локации: l01_escape.
- Запуск через info: kostya_yantar_taynik_start1.
- Цель 0: kostya_yantar_taynik_done: completion_condition (configs/gameplay/tasks_kostya.xml:2499)
- Цель 1: kostya_dialog.esc_pda4_have: completion_condition; kostya_yantar_taynik_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2505)
- Цель 2: kostya_yantar_taynik_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2510)
- Явные предметы: kostya_pda4 count=default_or_computed (scripts/kostya_dialog.script:1689)

## Тайник Кости: Янтарь — yantar_taynik2
- Источник: configs/gameplay/tasks_kostya.xml:2518.
- Локации: l01_escape.
- Запуск через info: kostya_yantar_taynik_start2.
- Цель 0: kostya_yantar_taynik_done: completion_condition (configs/gameplay/tasks_kostya.xml:2520)
- Цель 1: kostya_dialog.esc_pda4_have: completion_condition; kostya_yantar_taynik_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2526)
- Цель 2: kostya_yantar_taynik_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2531)
- Явные предметы: kostya_pda4 count=default_or_computed (scripts/kostya_dialog.script:1689)

## Тайник Кости: Янтарь — yantar_taynik3
- Источник: configs/gameplay/tasks_kostya.xml:2539.
- Локации: l01_escape.
- Запуск через info: kostya_yantar_taynik_start3.
- Цель 0: kostya_yantar_taynik_done: completion_condition (configs/gameplay/tasks_kostya.xml:2541)
- Цель 1: kostya_dialog.esc_pda4_have: completion_condition; kostya_yantar_taynik_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2547)
- Цель 2: kostya_yantar_taynik_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2552)
- Явные предметы: kostya_pda4 count=default_or_computed (scripts/kostya_dialog.script:1689)

## Тайник Кости: Янтарь — yantar_taynik4
- Источник: configs/gameplay/tasks_kostya.xml:2560.
- Локации: l01_escape.
- Запуск через info: kostya_yantar_taynik_start4.
- Цель 0: kostya_yantar_taynik_done: completion_condition (configs/gameplay/tasks_kostya.xml:2562)
- Цель 1: kostya_dialog.esc_pda4_have: completion_condition; kostya_yantar_taynik_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2568)
- Цель 2: kostya_yantar_taynik_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2573)
- Явные предметы: kostya_pda4 count=default_or_computed (scripts/kostya_dialog.script:1689)

## Тайник Кости: Янтарь — yantar_taynik5
- Источник: configs/gameplay/tasks_kostya.xml:2581.
- Локации: l01_escape.
- Запуск через info: kostya_yantar_taynik_start5.
- Цель 0: kostya_yantar_taynik_done: completion_condition (configs/gameplay/tasks_kostya.xml:2583)
- Цель 1: kostya_dialog.esc_pda4_have: completion_condition; kostya_yantar_taynik_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2589)
- Цель 2: kostya_yantar_taynik_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2594)
- Явные предметы: kostya_pda4 count=default_or_computed (scripts/kostya_dialog.script:1689)

## Тайник Кости: Янтарь — yantar_taynik6
- Источник: configs/gameplay/tasks_kostya.xml:2602.
- Локации: l01_escape.
- Запуск через info: kostya_yantar_taynik_start6.
- Цель 0: kostya_yantar_taynik_done: completion_condition (configs/gameplay/tasks_kostya.xml:2604)
- Цель 1: kostya_dialog.esc_pda4_have: completion_condition; kostya_yantar_taynik_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2610)
- Цель 2: kostya_yantar_taynik_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2615)
- Явные предметы: kostya_pda4 count=default_or_computed (scripts/kostya_dialog.script:1689)

## Тайник Старого Жила — kostya_taynik_pda2_1
- Источник: configs/gameplay/tasks_kostya.xml:1777.
- Локации: l01_escape.
- Запуск через info: kostya_taynik_pda2_start1.
- Цель 0: kostya_taynik_pda2_done: completion_condition (configs/gameplay/tasks_kostya.xml:1779)
- Цель 1: kostya_dialog.kostya_taynik_pda2_have: completion_condition; kostya_taynik_pda2_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:1785)
- Цель 2: kostya_taynik_pda2_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:1790)
- Явные предметы: kostya_taynik_pda2 count=default_or_computed (scripts/kostya_dialog.script:1416)

## Тайник Старого Жила — kostya_taynik_pda2_2
- Источник: configs/gameplay/tasks_kostya.xml:1797.
- Локации: l01_escape.
- Запуск через info: kostya_taynik_pda2_start2.
- Цель 0: kostya_taynik_pda2_done: completion_condition (configs/gameplay/tasks_kostya.xml:1799)
- Цель 1: kostya_dialog.kostya_taynik_pda2_have: completion_condition; kostya_taynik_pda2_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:1805)
- Цель 2: kostya_taynik_pda2_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:1810)
- Явные предметы: kostya_taynik_pda2 count=default_or_computed (scripts/kostya_dialog.script:1416)

## Тайник Старого Жила — kostya_taynik_pda2_3
- Источник: configs/gameplay/tasks_kostya.xml:1817.
- Локации: l01_escape.
- Запуск через info: kostya_taynik_pda2_start3.
- Цель 0: kostya_taynik_pda2_done: completion_condition (configs/gameplay/tasks_kostya.xml:1819)
- Цель 1: kostya_dialog.kostya_taynik_pda2_have: completion_condition; kostya_taynik_pda2_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:1825)
- Цель 2: kostya_taynik_pda2_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:1830)
- Явные предметы: kostya_taynik_pda2 count=default_or_computed (scripts/kostya_dialog.script:1416)

## Тайник Старого Жила — kostya_taynik_pda4
- Источник: configs/gameplay/tasks_kostya.xml:1897.
- Локации: l01_escape.
- Запуск через info: kostya_taynik_pda4_start.
- Цель 0: kostya_taynik_pda4_done: completion_condition (configs/gameplay/tasks_kostya.xml:1899)
- Цель 1: kostya_dialog.kostya_taynik_pda4_have: completion_condition; kostya_taynik_pda4_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:1905)
- Цель 2: kostya_taynik_pda4_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:1910)
- Явные предметы: kostya_taynik_pda4 count=default_or_computed (scripts/kostya_dialog.script:1452)

## Тайник Старого Жила — kostya_taynik_pda5
- Источник: configs/gameplay/tasks_kostya.xml:1917.
- Локации: l01_escape.
- Запуск через info: kostya_taynik_pda5_start.
- Цель 0: kostya_taynik_pda5_done: completion_condition (configs/gameplay/tasks_kostya.xml:1919)
- Цель 1: kostya_dialog.kostya_taynik_pda5_have: completion_condition; kostya_taynik_pda5_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:1925)
- Цель 2: kostya_taynik_pda5_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:1930)
- Явные предметы: kostya_taynik_pda5 count=default_or_computed (scripts/kostya_dialog.script:1467)

## Тайник Старого Жила — kostya_taynik_pda7
- Источник: configs/gameplay/tasks_kostya.xml:2017.
- Локации: l01_escape.
- Запуск через info: kostya_taynik_pda7_start.
- Цель 0: kostya_taynik_pda7_done: completion_condition (configs/gameplay/tasks_kostya.xml:2019)
- Цель 1: kostya_dialog.kostya_taynik_pda7_have: completion_condition; kostya_taynik_pda7_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2025)
- Цель 2: kostya_taynik_pda7_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2030)
- Явные предметы: kostya_taynik_pda7 count=default_or_computed (scripts/kostya_dialog.script:1499)

## Тайник Старого Жила — kostya_taynik_pda8
- Источник: configs/gameplay/tasks_kostya.xml:2037.
- Локации: l01_escape.
- Запуск через info: kostya_taynik_pda8_start.
- Цель 0: kostya_taynik_pda8_done: completion_condition (configs/gameplay/tasks_kostya.xml:2039)
- Цель 1: kostya_dialog.kostya_taynik_pda8_have: completion_condition; kostya_taynik_pda8_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2045)
- Цель 2: kostya_taynik_pda8_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2050)
- Явные предметы: kostya_taynik_pda8 count=default_or_computed (scripts/kostya_dialog.script:1514)

## Тайник Стрелка — strelok_taynik_pda1
- Источник: configs/gameplay/tasks_kostya.xml:1602.
- Локации: l11_pripyat.
- Запуск через info: strelok_taynik_pda1_start.
- Цель 0: strelok_taynik_pda1_done: completion_condition (configs/gameplay/tasks_kostya.xml:1604)
- Цель 1: kostya_dialog.strelok_taynik_pda1_have: completion_condition; strelok_taynik_pda1_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:1610)
- Цель 2: strelok_taynik_pda1_done: completion_condition; Doktor: target_story_id (configs/gameplay/tasks_kostya.xml:1615)
- Явные предметы: strelok_taynik_pda1 count=default_or_computed (scripts/kostya_dialog.script:1238)

## Тайник Стрелка — strelok_taynik_pda3
- Источник: configs/gameplay/tasks_kostya.xml:1662.
- Локации: l11_pripyat.
- Запуск через info: strelok_taynik_pda3_start.
- Цель 0: strelok_taynik_pda3_done: completion_condition (configs/gameplay/tasks_kostya.xml:1664)
- Цель 1: kostya_dialog.strelok_taynik_pda3_have: completion_condition; strelok_taynik_pda3_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:1670)
- Цель 2: strelok_taynik_pda3_done: completion_condition; Doktor: target_story_id (configs/gameplay/tasks_kostya.xml:1675)
- Явные предметы: strelok_taynik_pda3 count=default_or_computed (scripts/kostya_dialog.script:1271)

## Тайник Стрелка — strelok_taynik_pda30
- Источник: configs/gameplay/tasks_kostya.xml:1642.
- Локации: l11_pripyat.
- Запуск через info: strelok_taynik_pda30_start.
- Цель 0: strelok_taynik_pda30_done: completion_condition (configs/gameplay/tasks_kostya.xml:1644)
- Цель 1: kostya_dialog.strelok_taynik_pda30_have: completion_condition; strelok_taynik_pda30_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:1650)
- Цель 2: strelok_taynik_pda30_done: completion_condition; Doktor: target_story_id (configs/gameplay/tasks_kostya.xml:1655)
- Явные предметы: strelok_taynik_pda30 count=default_or_computed (scripts/kostya_dialog.script:1261)

## Тайник Стрелка — strelok_taynik_pda4
- Источник: configs/gameplay/tasks_kostya.xml:1682.
- Локации: l11_pripyat.
- Запуск через info: strelok_taynik_pda4_start.
- Цель 0: strelok_taynik_pda4_done: completion_condition (configs/gameplay/tasks_kostya.xml:1684)
- Цель 1: kostya_dialog.strelok_taynik_pda4_have: completion_condition; strelok_taynik_pda4_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:1690)
- Цель 2: strelok_taynik_pda4_done: completion_condition; Doktor: target_story_id (configs/gameplay/tasks_kostya.xml:1695)
- Явные предметы: strelok_taynik_pda4 count=default_or_computed (scripts/kostya_dialog.script:1294)

## Тайник Стрелка — strelok_taynik_pda5
- Источник: configs/gameplay/tasks_kostya.xml:1702.
- Локации: l11_pripyat.
- Запуск через info: strelok_taynik_pda5_start.
- Цель 0: strelok_taynik_pda5_done: completion_condition (configs/gameplay/tasks_kostya.xml:1704)
- Цель 1: kostya_dialog.strelok_taynik_pda5_have: completion_condition; strelok_taynik_pda5_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:1710)
- Цель 2: strelok_taynik_pda5_done: completion_condition; Doktor: target_story_id (configs/gameplay/tasks_kostya.xml:1715)
- Явные предметы: strelok_taynik_pda5 count=default_or_computed (scripts/kostya_dialog.script:1305)

## Тайник Стрелка — strelok_taynik_pda6
- Источник: configs/gameplay/tasks_kostya.xml:1722.
- Локации: l11_pripyat.
- Запуск через info: strelok_taynik_pda6_start.
- Цель 0: strelok_taynik_pda6_done: completion_condition (configs/gameplay/tasks_kostya.xml:1724)
- Цель 1: kostya_dialog.strelok_taynik_pda6_have: completion_condition; strelok_taynik_pda6_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:1730)
- Цель 2: strelok_taynik_pda6_done: completion_condition; Doktor: target_story_id (configs/gameplay/tasks_kostya.xml:1735)
- Явные предметы: strelok_taynik_pda6 count=default_or_computed (scripts/kostya_dialog.script:1316)

## Тайники Старого Жила — kostya_taynik_pda10
- Источник: configs/gameplay/tasks_kostya.xml:2077.
- Локации: l01_escape.
- Запуск через info: kostya_taynik_pda10_start.
- Цель 0: kostya_taynik_pda10_done: completion_condition (configs/gameplay/tasks_kostya.xml:2079)
- Цель 1: kostya_dialog.kostya_taynik_pda10_have: completion_condition; kostya_taynik_pda10_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2085)
- Цель 2: kostya_taynik_pda10_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2090)
- Явные предметы: kostya_taynik_pda10_1 count=default_or_computed (scripts/kostya_dialog.script:1552); kostya_taynik_pda10_2 count=default_or_computed (scripts/kostya_dialog.script:1552); kostya_taynik_pda10_3 count=default_or_computed (scripts/kostya_dialog.script:1552); kostya_taynik_pda10_4 count=default_or_computed (scripts/kostya_dialog.script:1552)

## Тайники Старого Жила — kostya_taynik_pda11
- Источник: configs/gameplay/tasks_kostya.xml:2097.
- Локации: l01_escape.
- Запуск через info: kostya_taynik_pda11_start.
- Цель 0: kostya_taynik_pda11_done: completion_condition (configs/gameplay/tasks_kostya.xml:2099)
- Цель 1: kostya_dialog.kostya_taynik_pda11_have: completion_condition; kostya_taynik_pda11_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2105)
- Цель 2: kostya_taynik_pda11_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2110)
- Явные предметы: kostya_taynik_pda11_1 count=default_or_computed (scripts/kostya_dialog.script:1572); kostya_taynik_pda11_2 count=default_or_computed (scripts/kostya_dialog.script:1572); kostya_taynik_pda11_3 count=default_or_computed (scripts/kostya_dialog.script:1572)

## Тайники Старого Жила — kostya_taynik_pda3_1
- Источник: configs/gameplay/tasks_kostya.xml:1837.
- Локации: l01_escape.
- Запуск через info: kostya_taynik_pda3_start1.
- Цель 0: kostya_taynik_pda3_done: completion_condition (configs/gameplay/tasks_kostya.xml:1839)
- Цель 1: kostya_dialog.kostya_taynik_pda3_have: completion_condition; kostya_taynik_pda3_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:1845)
- Цель 2: kostya_taynik_pda3_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:1850)
- Явные предметы: kostya_taynik_pda3_1 count=default_or_computed (scripts/kostya_dialog.script:1434); kostya_taynik_pda3_2 count=default_or_computed (scripts/kostya_dialog.script:1434); kostya_taynik_pda3_3 count=default_or_computed (scripts/kostya_dialog.script:1434); kostya_taynik_pda3_4 count=default_or_computed (scripts/kostya_dialog.script:1434)

## Тайники Старого Жила — kostya_taynik_pda3_2
- Источник: configs/gameplay/tasks_kostya.xml:1857.
- Локации: l01_escape.
- Запуск через info: kostya_taynik_pda3_start2.
- Цель 0: kostya_taynik_pda3_done: completion_condition (configs/gameplay/tasks_kostya.xml:1859)
- Цель 1: kostya_dialog.kostya_taynik_pda3_have: completion_condition; kostya_taynik_pda3_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:1865)
- Цель 2: kostya_taynik_pda3_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:1870)
- Явные предметы: kostya_taynik_pda3_1 count=default_or_computed (scripts/kostya_dialog.script:1434); kostya_taynik_pda3_2 count=default_or_computed (scripts/kostya_dialog.script:1434); kostya_taynik_pda3_3 count=default_or_computed (scripts/kostya_dialog.script:1434); kostya_taynik_pda3_4 count=default_or_computed (scripts/kostya_dialog.script:1434)

## Тайники Старого Жила — kostya_taynik_pda3_3
- Источник: configs/gameplay/tasks_kostya.xml:1877.
- Локации: l01_escape.
- Запуск через info: kostya_taynik_pda3_start3.
- Цель 0: kostya_taynik_pda3_done: completion_condition (configs/gameplay/tasks_kostya.xml:1879)
- Цель 1: kostya_dialog.kostya_taynik_pda3_have: completion_condition; kostya_taynik_pda3_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:1885)
- Цель 2: kostya_taynik_pda3_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:1890)
- Явные предметы: kostya_taynik_pda3_1 count=default_or_computed (scripts/kostya_dialog.script:1434); kostya_taynik_pda3_2 count=default_or_computed (scripts/kostya_dialog.script:1434); kostya_taynik_pda3_3 count=default_or_computed (scripts/kostya_dialog.script:1434); kostya_taynik_pda3_4 count=default_or_computed (scripts/kostya_dialog.script:1434)

## Тайники Старого Жила — kostya_taynik_pda6_1
- Источник: configs/gameplay/tasks_kostya.xml:1937.
- Локации: l01_escape.
- Запуск через info: kostya_taynik_pda6_start1.
- Цель 0: kostya_taynik_pda6_done: completion_condition (configs/gameplay/tasks_kostya.xml:1939)
- Цель 1: kostya_dialog.kostya_taynik_pda6_have: completion_condition; kostya_taynik_pda6_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:1945)
- Цель 2: kostya_taynik_pda6_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:1950)
- Явные предметы: kostya_taynik_pda6_1 count=default_or_computed (scripts/kostya_dialog.script:1483); kostya_taynik_pda6_2 count=default_or_computed (scripts/kostya_dialog.script:1483)

## Тайники Старого Жила — kostya_taynik_pda6_2
- Источник: configs/gameplay/tasks_kostya.xml:1957.
- Локации: l01_escape.
- Запуск через info: kostya_taynik_pda6_start2.
- Цель 0: kostya_taynik_pda6_done: completion_condition (configs/gameplay/tasks_kostya.xml:1959)
- Цель 1: kostya_dialog.kostya_taynik_pda6_have: completion_condition; kostya_taynik_pda6_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:1965)
- Цель 2: kostya_taynik_pda6_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:1970)
- Явные предметы: kostya_taynik_pda6_1 count=default_or_computed (scripts/kostya_dialog.script:1483); kostya_taynik_pda6_2 count=default_or_computed (scripts/kostya_dialog.script:1483)

## Тайники Старого Жила — kostya_taynik_pda6_3
- Источник: configs/gameplay/tasks_kostya.xml:1977.
- Локации: l01_escape.
- Запуск через info: kostya_taynik_pda6_start3.
- Цель 0: kostya_taynik_pda6_done: completion_condition (configs/gameplay/tasks_kostya.xml:1979)
- Цель 1: kostya_dialog.kostya_taynik_pda6_have: completion_condition; kostya_taynik_pda6_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:1985)
- Цель 2: kostya_taynik_pda6_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:1990)
- Явные предметы: kostya_taynik_pda6_1 count=default_or_computed (scripts/kostya_dialog.script:1483); kostya_taynik_pda6_2 count=default_or_computed (scripts/kostya_dialog.script:1483)

## Тайники Старого Жила — kostya_taynik_pda6_4
- Источник: configs/gameplay/tasks_kostya.xml:1997.
- Локации: l01_escape.
- Запуск через info: kostya_taynik_pda6_start4.
- Цель 0: kostya_taynik_pda6_done: completion_condition (configs/gameplay/tasks_kostya.xml:1999)
- Цель 1: kostya_dialog.kostya_taynik_pda6_have: completion_condition; kostya_taynik_pda6_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2005)
- Цель 2: kostya_taynik_pda6_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2010)
- Явные предметы: kostya_taynik_pda6_1 count=default_or_computed (scripts/kostya_dialog.script:1483); kostya_taynik_pda6_2 count=default_or_computed (scripts/kostya_dialog.script:1483)

## Тайники Старого Жила — kostya_taynik_pda9
- Источник: configs/gameplay/tasks_kostya.xml:2057.
- Локации: l01_escape.
- Запуск через info: kostya_taynik_pda9_start.
- Цель 0: kostya_taynik_pda9_done: completion_condition (configs/gameplay/tasks_kostya.xml:2059)
- Цель 1: kostya_dialog.kostya_taynik_pda9_have: completion_condition; kostya_taynik_pda9_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:2065)
- Цель 2: kostya_taynik_pda9_done: completion_condition; esc_kostya: target_story_id (configs/gameplay/tasks_kostya.xml:2070)
- Явные предметы: kostya_taynik_pda9_1 count=default_or_computed (scripts/kostya_dialog.script:1531); kostya_taynik_pda9_2 count=default_or_computed (scripts/kostya_dialog.script:1531); kostya_taynik_pda9_3 count=default_or_computed (scripts/kostya_dialog.script:1531)

## Тайники Стрелка — strelok_taynik_pda2
- Источник: configs/gameplay/tasks_kostya.xml:1622.
- Локации: l11_pripyat.
- Запуск через info: strelok_taynik_pda2_start.
- Цель 0: strelok_taynik_pda2_done: completion_condition (configs/gameplay/tasks_kostya.xml:1624)
- Цель 1: kostya_dialog.strelok_taynik_pda2_have: completion_condition; strelok_taynik_pda2_have: gives_on_completion (configs/gameplay/tasks_kostya.xml:1630)
- Цель 2: strelok_taynik_pda2_done: completion_condition; Doktor: target_story_id (configs/gameplay/tasks_kostya.xml:1635)
- Явные предметы: strelok_taynik_pda2_1 count=default_or_computed (scripts/kostya_dialog.script:1250); strelok_taynik_pda2_2 count=default_or_computed (scripts/kostya_dialog.script:1250)

