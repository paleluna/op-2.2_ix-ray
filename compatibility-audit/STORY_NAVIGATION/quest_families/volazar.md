# Ветка tasks_volazar

Файл активной регистрации. Принадлежность ветке не означает обязательность, порядок или достижимость. Для каждого задания — исходный ID, info-start, objective и явные item/callback effects.

## "Плохие" контакты Сидоровича — sidor_delo
- Источник: configs/gameplay/tasks_volazar.xml:205.
- Локации: l01_escape.
- Запуск через info: sidor_delo_start.
- Цель 0: sidor_delo_done: completion_condition; sidor_delo_fail: fail_condition (configs/gameplay/tasks_volazar.xml:207)
- Цель 1: esc_fly.sidor_delo_have: completion_condition; sidor_delo_have: gives_on_completion (configs/gameplay/tasks_volazar.xml:214)
- Цель 2: sidor_delo_done: completion_condition (configs/gameplay/tasks_volazar.xml:219)

## Дежавю — foto_strelok
- Источник: configs/gameplay/tasks_volazar.xml:225.
- Локации: не подтверждено.
- Запуск через info: foto_strelok_start.
- Цель 0: foto_strelok_done: completion_condition (configs/gameplay/tasks_volazar.xml:227)
- Цель 1: foto_strelok_done: completion_condition (configs/gameplay/tasks_volazar.xml:233)

## Сборка модулей. Часть 1 — naiti_taynik_oz_1
- Источник: configs/gameplay/tasks_volazar.xml:34.
- Локации: не подтверждено.
- Запуск через info: naiti_taynik_oz_1_start.
- Цель 0: taynik_nayti_oz_1_done: completion_condition (configs/gameplay/tasks_volazar.xml:36)
- Цель 1: volazar_dialog.check_1: completion_condition; taynik_nayti_oz_1_have: completion_condition (configs/gameplay/tasks_volazar.xml:42)
- Цель 2: taynik_nayti_oz_1_done: completion_condition (configs/gameplay/tasks_volazar.xml:47)
- Явные предметы: nanobot_pow count=1 (scripts/volazar_dialog.script:20); psevdo_nano_speed count=1 (scripts/volazar_dialog.script:19)

## Сборка модулей. Часть 10 — naiti_taynik_oz_10
- Источник: configs/gameplay/tasks_volazar.xml:239.
- Локации: не подтверждено.
- Запуск через info: naiti_taynik_oz_10_start.
- Цель 0: taynik_nayti_oz_10_done: completion_condition; taynik_nayti_oz_10_fail: fail_condition (configs/gameplay/tasks_volazar.xml:241)
- Цель 1: taynik_nayti_oz_10_prehave: completion_condition (configs/gameplay/tasks_volazar.xml:248)
- Цель 2: taynik_nayti_oz_10_have: completion_condition (configs/gameplay/tasks_volazar.xml:252)
- Цель 3: taynik_nayti_oz_10_done: completion_condition (configs/gameplay/tasks_volazar.xml:256)
- Явные предметы: nanobot_med count=1 (scripts/volazar_dialog.script:57); psevdo_nano_med count=1 (scripts/volazar_dialog.script:56)

## Сборка модулей. Часть 2 — naiti_taynik_oz_2
- Источник: configs/gameplay/tasks_volazar.xml:53.
- Локации: не подтверждено.
- Запуск через info: naiti_taynik_oz_2_start.
- Цель 0: taynik_nayti_oz_2_done: completion_condition (configs/gameplay/tasks_volazar.xml:55)
- Цель 1: volazar_dialog.check_2: completion_condition; taynik_nayti_oz_2_have: completion_condition (configs/gameplay/tasks_volazar.xml:61)
- Цель 2: taynik_nayti_oz_2_done: completion_condition (configs/gameplay/tasks_volazar.xml:66)
- Явные предметы: nanobot_pow count=1 (scripts/volazar_dialog.script:20); psevdo_nano_speed count=1 (scripts/volazar_dialog.script:19); posobie_progr count=1 (scripts/volazar_dialog.script:24)

## Сборка модулей. Часть 3 — naiti_taynik_oz_3
- Источник: configs/gameplay/tasks_volazar.xml:72.
- Локации: не подтверждено.
- Запуск через info: naiti_taynik_oz_3_start.
- Цель 0: taynik_nayti_oz_3_done: completion_condition (configs/gameplay/tasks_volazar.xml:74)
- Цель 1: volazar_dialog.check_3: completion_condition; taynik_nayti_oz_3_have: completion_condition (configs/gameplay/tasks_volazar.xml:80)
- Цель 2: taynik_nayti_oz_3_done: completion_condition (configs/gameplay/tasks_volazar.xml:85)
- Явные предметы: posobie_progr count=1 (scripts/volazar_dialog.script:24); shema_sb_nano count=1 (scripts/volazar_dialog.script:28)

## Сборка модулей. Часть 4 — naiti_taynik_oz_4
- Источник: configs/gameplay/tasks_volazar.xml:91.
- Локации: не подтверждено.
- Запуск через info: naiti_taynik_oz_4_start.
- Цель 0: taynik_nayti_oz_4_done: completion_condition (configs/gameplay/tasks_volazar.xml:93)
- Цель 1: volazar_dialog.check_4: completion_condition; taynik_nayti_oz_4_have: completion_condition (configs/gameplay/tasks_volazar.xml:99)
- Цель 2: taynik_nayti_oz_4_done: completion_condition (configs/gameplay/tasks_volazar.xml:104)
- Явные предметы: shema_sb_nano count=1 (scripts/volazar_dialog.script:28); nanobot_psi count=1 (scripts/volazar_dialog.script:33); psevdo_nano_psi count=1 (scripts/volazar_dialog.script:32); shema_sb_nano_2 count=1 (scripts/volazar_dialog.script:34)

## Сборка модулей. Часть 5 — naiti_taynik_oz_5
- Источник: configs/gameplay/tasks_volazar.xml:110.
- Локации: не подтверждено.
- Запуск через info: naiti_taynik_oz_5_start.
- Цель 0: taynik_nayti_oz_5_done: completion_condition (configs/gameplay/tasks_volazar.xml:112)
- Цель 1: volazar_dialog.check_5: completion_condition; taynik_nayti_oz_5_have: completion_condition (configs/gameplay/tasks_volazar.xml:118)
- Цель 2: taynik_nayti_oz_5_done: completion_condition (configs/gameplay/tasks_volazar.xml:123)
- Явные предметы: nanobot_psi count=1 (scripts/volazar_dialog.script:33); psevdo_nano_psi count=1 (scripts/volazar_dialog.script:32); shema_sb_nano_2 count=1 (scripts/volazar_dialog.script:34); nano_karta count=1 (scripts/volazar_dialog.script:38); shema_sb_nano_3 count=1 (scripts/volazar_dialog.script:39)

## Сборка модулей. Часть 6 — naiti_taynik_oz_6
- Источник: configs/gameplay/tasks_volazar.xml:129.
- Локации: не подтверждено.
- Запуск через info: naiti_taynik_oz_6_start.
- Цель 0: taynik_nayti_oz_6_done: completion_condition (configs/gameplay/tasks_volazar.xml:131)
- Цель 1: volazar_dialog.check_6: completion_condition; taynik_nayti_oz_6_have: completion_condition (configs/gameplay/tasks_volazar.xml:137)
- Цель 2: taynik_nayti_oz_6_done: completion_condition (configs/gameplay/tasks_volazar.xml:142)
- Явные предметы: nano_karta count=1 (scripts/volazar_dialog.script:38); shema_sb_nano_3 count=1 (scripts/volazar_dialog.script:39); sist_hd count=1 (scripts/volazar_dialog.script:43)

## Сборка модулей. Часть 7 — naiti_taynik_oz_7
- Источник: configs/gameplay/tasks_volazar.xml:148.
- Локации: не подтверждено.
- Запуск через info: naiti_taynik_oz_7_start.
- Цель 0: taynik_nayti_oz_7_done: completion_condition (configs/gameplay/tasks_volazar.xml:150)
- Цель 1: volazar_dialog.check_7: completion_condition; taynik_nayti_oz_7_have: completion_condition (configs/gameplay/tasks_volazar.xml:156)
- Цель 2: taynik_nayti_oz_7_done: completion_condition (configs/gameplay/tasks_volazar.xml:161)
- Явные предметы: nanobot_rad count=1 (scripts/volazar_dialog.script:48); psevdo_nano_rad count=1 (scripts/volazar_dialog.script:47)

## Сборка модулей. Часть 8 — naiti_taynik_oz_8
- Источник: configs/gameplay/tasks_volazar.xml:167.
- Локации: не подтверждено.
- Запуск через info: naiti_taynik_oz_8_start.
- Цель 0: taynik_nayti_oz_8_done: completion_condition (configs/gameplay/tasks_volazar.xml:169)
- Цель 1: volazar_dialog.check_8: completion_condition; taynik_nayti_oz_8_have: completion_condition (configs/gameplay/tasks_volazar.xml:175)
- Цель 2: taynik_nayti_oz_8_done: completion_condition (configs/gameplay/tasks_volazar.xml:180)
- Явные предметы: nanobot_rad count=1 (scripts/volazar_dialog.script:48); psevdo_nano_rad count=1 (scripts/volazar_dialog.script:47); nano_plata count=3 (scripts/volazar_dialog.script:52)

## Сборка модулей. Часть 9 — naiti_taynik_oz_9
- Источник: configs/gameplay/tasks_volazar.xml:186.
- Локации: не подтверждено.
- Запуск через info: naiti_taynik_oz_9_start.
- Цель 0: taynik_nayti_oz_9_done: completion_condition (configs/gameplay/tasks_volazar.xml:188)
- Цель 1: volazar_dialog.check_9: completion_condition; taynik_nayti_oz_9_have: completion_condition (configs/gameplay/tasks_volazar.xml:194)
- Цель 2: taynik_nayti_oz_9_done: completion_condition (configs/gameplay/tasks_volazar.xml:199)
- Явные предметы: nano_plata count=3 (scripts/volazar_dialog.script:52); nanobot_med count=1 (scripts/volazar_dialog.script:57); psevdo_nano_med count=1 (scripts/volazar_dialog.script:56)

## Тайник в Военной Лаборатории — naiti_taynik
- Источник: configs/gameplay/tasks_volazar.xml:15.
- Локации: не подтверждено.
- Запуск через info: taynik_nayti_start.
- Цель 0: taynik_nayti_done: completion_condition (configs/gameplay/tasks_volazar.xml:17)
- Цель 1: volazar_dialog.check: completion_condition; taynik_nayti_have: completion_condition (configs/gameplay/tasks_volazar.xml:23)
- Цель 2: taynik_nayti_done: completion_condition (configs/gameplay/tasks_volazar.xml:28)
- Явные предметы: nano_suit count=1 (scripts/volazar_dialog.script:14); suit_doc count=1 (scripts/volazar_dialog.script:15)

## Цели неизвестного сталкера — razgovor_volazar
- Источник: configs/gameplay/tasks_volazar.xml:1.
- Локации: warlab.
- Запуск через info: razg_start.
- Цель 0: razg_done: completion_condition (configs/gameplay/tasks_volazar.xml:3)
- Цель 1: razg_done: completion_condition (configs/gameplay/tasks_volazar.xml:9)

