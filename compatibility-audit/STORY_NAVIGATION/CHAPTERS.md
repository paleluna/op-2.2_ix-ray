# Маршрут сюжетного прохождения и отладки ОП-2.2

Смысл — понимать настоящий механизм каждой развилки, не искусственно проскочить историю. Ранний маршрут до первого Cave/Miner handoff проверялся исходниками и отдельными реальными тестами. Полное прохождение всей истории ещё нет. Поздние цепочки представлены только ориентиром по активным заданиям; их порядок подтвердить реальным условием/диалогом.

## 0. Пролог и первый запуск: Кордон
- Старт рядом со Звездочётом, а не у Сидоровича. Native actor (79.3192, −0.0741, 462.9201), esc_zvezdochet (77.9031, −0.3102, 467.3354), all.spawn offsets 0xf32b3 / 0xf341b. [Кордон](locations/l01_escape.md).
- Дождаться обычной заставки/паузы, нажать назначенную клавишу оригинального продолжения. Нормальный HUD, actor alive, никаких force state/test-only hooks в production.
- Пройти zvezdochet_talk фразы 0→1→2→3→4→5→6. Ожидаемые реальные выдачи: wpn_pm, medkit по одному; zvezdochet_talk_start и задача storyline_eliminate_gunslinger. Источники dialogs_arhara.xml:3589–3628, arhara_dialog.script:901–904, info_arhara.xml:4553–4555, tasks_storyline.xml:1466.
- Динамические 6 рестрикторов + Sidor delayed timer. Сохранить только нормальным способом и перезагрузить. A42/A43 — точное scoped evidence сохранения тех же ID, не всей сюжетной кампании. До A42 две зоны терялись. Не подделывать флаг/состояние.
- Следующая цель: Доктор.

## 1. Доктор и снотворное
- NPC doktor1, позиция (−211.4926,−23.1851,−126.0225), native packet 0xf1c0e. Ветка kordon_doctor_dialog 0→1→2→3 в dialogs_arhara.xml:1141–1165; допустима альтернативная authored doctor_dialog_start из dialogs_new.xml:7018 (не проходить обе ради дюпа).
- Условие основной ветки: −kordon_doctor_dialog_start. Фразы дают helping_fox, kordon_doctor_dialog_start. Действия sak.add_medkit, arhara_dialog.new_inventory16, arhara_dialog.af_part_monolit_spawn.
- Ожидаемо: снотворное snotvornoe_tele + аптечка; box m_inventory_box16 и artifact af_part_monolit созданы в Cave на graph2880; не требуют online, пока игрок на Кордоне. Источники sak.script:831–834, arhara_dialog.script:267–277.
- Нормальный сейв перед использованием. Нельзя сохраняться в момент Timer:no_save / save_prohibited.
- Далее настоящий предмет из инвентаря в допустимом безопасном месте. [CAVE_TRANSITION_PERSISTENCE_AUDIT.md](../CAVE_TRANSITION_PERSISTENCE_AUDIT.md).

## 2. Пещера: первый Шахтёр и возврат
- [Пещера](locations/peshera.md). Вход — authored сценарий снотворного, не произвольное перемещение; при входе наблюдать реальную выдачу/снятие предметов, уникальные объекты, флаг peshera_go и сохранность таблиц.
- peshera_shaxter (profile, native карта). arhara_shaxter dialogues_arhara:1954–1994, отрицание arhara_shaxter_start и precondition arhara_dialog.peshera_veshabar_have. Реальные необходимые предметы согласно arhara_dialog.script:280–289: af_dik_1 ×5; af_part_monolit ×1; af_power_3 ×1; wpn_usas20 ×1; exo_military_outfit ×1; wpn_eagle_mark ×1; af_vyvert_green ×1; karta_peschera ×1.
- Фраза 6: +arhara_shaxter_start, +encyclopedy, выдача shaxter_tele, штатное изъятие хабара с whitelist device_torch, device_pda, bolt, snp_pda1, hand_radio; создание трёх сюжетных порталов 17000/17001/17002 + original breakup restr. Не «восстанавливать» выданный предмет искусственно, если его удалил штатный порядок: отдельная проверка.
- Использовать shaxter_tele штатно, проверить native Cordon graph59/node42632, очистку соответствующих объектов и peshera_go. Настоящий возврат и сохранение — отдельная цель теста.
- Это ПЕРВЫЙ authored разговор с Шахтёром, не описание всей поздней цепочки с ним. В профиле Шахтёра есть более поздние темы history_miner, narration_oldman, emb_shaxter1, find_chip_start, pda_shaxt_strelok_naity и другие. Ветка с квестом Пленник shax_plennik и другими поздними заданиями — [arhara](quest_families/arhara.md). Не назначать раннему разговору условие от позднего диалога.

## 3. Сидорович после Пещеры
- arhara_shaxter_start → info_arhara.xml:4458–4462 → restr_spawn.esc_restrictor_sidor_sms_sr → естественный вход актёра → arhara_dialog.sidor_piyn_sms → 20 с timer → otkryvaem_door_sidora (arhara_dialog.script:2471–2479) → open_door_sidor.
- Реальная дверь scripts/esc/esc_trader_door.ltx:1–21. Сидор escape_trader, native story3; отдельно trader-self story1.
- Первое delayed Sidor сообщение sidor_piyn_sms1 не является поздней unlock-функцией sidor_piyn_sms. Они раздельные события.
- После открытия пройти реальный escape_trader_start_dialog (dialogs_escape.xml:1824–2130), ветка выдачи esc_trader_direct, tutorial_wounded_start и нужных предметов.
- Далее Волк и разведчик. Не повторять reward/hand-in, если флаг уже true.

## 4. Волк, Шустрый, разрешение на переход
- Волк escape_lager_volk_talk (dialogs_escape.xml:2358–2518), gate +tutorial_wounded_start / −esc_kill_bandits_quest_have / −tutorial_wounded_give_info; фраза 111111111 grants esc_kill_bandits_quest_have, следующая 1111111111 запускает реальные динамические объекты, порталы story9881/9882, info_restriction и выдачу.
- Шустрый escape_shustryi_start (dialogs_escape.xml:1369–1429); обычный исход factory quest +esc_kill_bandits_quest_kill, без tutorial_wounded_give_info. Подтвердить esc_wounded_flash, его передачу Сидору и выплату 1 500 (escape_dialog:316–319), +esc_serious_talk.
- Sidor escape_trader_jobs, dialogs_escape.xml:1658–1746: условие esc_serious_talk и !agroprom_military_case, phrase6111111 grants agroprom_military_case, esc_find_railroad_passage_start, вызывает buusty_dialog.exit_to_garbage_01_spawn:5903–5909. Ожидается actual story91 один раз + map spot. Native авторский переход story91 Cordon→Garbage присутствует в all.spawn, но удалён при fresh game и появляется только штатно.
- Optional: кейс блокпоста — отдельная ветка, не hard gate фразы6111111. Фокс / garbage_meetstalker_start — отдельный маршрут при положенной встрече. Не давать вручную флаги.
- Задачи esc_flash_task, agroprom_get_military_documents, find_railroad_passage, garbage_meet_stalker. Далее [Свалка](locations/l02_garbage.md).

## 5. Серый → Агропром → Крот
- Серый gar_seriy_start (dialogs_storyline.xml:1929–2034), xr_conditions.gar_bandits_seryi_die:819–831, альтернативные ветки с/без garbage_meetstalker_start. Ожидаются 2 500 за payout, +seryi_payment, +agr_can_ask_krot_about_gunslinger, +agr_krot_band_start; альтернативный fail при смерти NPC отдельно.
- Native переходы Garbage→Agroprom story191/192, не путать с удаляемыми story9100–9111. В [Агропроме](locations/l03_agroprom.md) проверять native population и реальный agr_krot_sos_1_2, agr_krot_combat_trigger:1–9, agr_help_krot_start, обычный разговор с Кротом, предмет/тайник группировки.
- Задачи agr_meet_krot_band (tasks_storyline.xml:1825), agroprom_find_gunslinger_cache (:1852), agroprom_get_military_documents (:1802); цель — [подземка Агропрома](locations/l03u_agr_underground.md) и настоящий quest case/flash, затем Бар. Не выдавать себе документы/флешку.
- [POST_CAVE_CORDON_AGROPROM_AUDIT.md](../POST_CAVE_CORDON_AGROPROM_AUDIT.md).
- Граница подробно подтверждённого раннего статического маршрута. Далее — ориентиры из активных сюжетных task IDs, точный OP-порядок и альтернативы пока не подтверждены полной кампанией.

## 6. Бар / Тёмная долина / X-18 — ориентир
- [Бар](locations/l05_bar.md), [Тёмная долина](locations/l04_darkvalley.md), [X18](locations/l04u_labx18.md). Задачи bar_darklab_documents (tasks_storyline.xml:2661, start bar_darklab_document_start), bar_darklab_documents2 (:2695, start dar_run_quest), val_captive_help (:2637, start val_escort_task_start), val_come_to_trader (:2606).
- Условия: val_actor_on_bandits_base, val_actor_has_borov_key, val_actor_leave_bandits_base, val_x18_door_open; поиск документов через darkvalley_tasks.has_darklab_documents, bar_darklab_document_gain, bar_darklab_document_done. NPC и story targets в карточках. Награду не выводить из имени задачи: фактический callback.
- Не утверждать, что побочные квесты Бармена/Долга/Свободы обязательны для любого из сюжетных вариантов. Далее X16, научные/личные цепочки.

## 7. Янтарь / X16 / Радар — ориентир
- [Янтарь](locations/l08_yantar.md), [X16](locations/l08u_brainlab.md), [Радар](locations/l10_radar.md), [бункер X10](locations/l10u_bunker.md).
- yan_find_ghost_task (start yantar_find_ghost_task_start, tasks_storyline.xml:3064; labx16_find, callback yantar_tasks.has_labx16_documents), yan_kill_brain_task (start yantar_vasilyev_info, :2907; 4 выключателя), bar_x16_documents (:2189, start bar_x16_documents_start, yan_x16_documents_gain / bar_x16_documents_done).
- bar_radar_deactivate (:2211, start bar_deactivate_radar_start; rad_antennas_reached, rad_bun_found, bar_deactivate_radar_done).
- Отдельные задания Доктора, Проводника, Сахарова, Живого сердца; не соединять их в обязательную дугу только из-за совпадения мест. Далее Припять → ЧАЭС; условия отдельно.

## 8. Припять, ЧАЭС, Саркофаг, Монолит — ориентир
- [Старая Припять](locations/l11_pripyat.md), [ЧАЭС-1](locations/l12_stancia.md), [Саркофаг](locations/l12u_sarcofag.md), [Центр управления](locations/l12u_control_monolith.md), [ЧАЭС-2](locations/l12_stancia_2.md), [Военная лаборатория](locations/warlab.md).
- rad_get_to_aes (start rad_task_aes, tasks_storyline.xml:2763). Старт встречи группы pri_followers_leader_phrase1_end, pri_aes_mapspot, pri_stadium_reached, aes_found_sarcofag, альтернативный fail pri_followers_all_dead. pripyat_task_1 (:2799, не найден literal info-start) отдельная группа.
- sar_monolith (:3117, start sar_monolith_call), sar_secret_lab (:3139, start pri_monolith_decoder_got; sar_secret_door_find, sar_finish_decoding, sar_enter_command_center), sar_monolith_destroy (:3162, start sar_enter_command_center), sar_warlab (:3176, start sar_monolith_recharged). Это реальные задачи/флаги, но точный OP-финал зависит от поздних развилок и дополнительных цепочек, не считать окончанием всей кампании.

## 9. Дополнительные авторские сюжетные семейства — ВСЕ зарегистрированные задания в карте
Семейства перекрываются по времени с базовым маршрутом и между собой. Не проходить список сверху вниз вслепую. Поиском найти имеющийся info или текущий PDA task, посмотреть реальные prerequisite и открытые отношения.

- [arhara (115)](quest_families/arhara.md): Старые документы doc/doc_2/doc_3/doc_4; Медальон Доктора arhara_doctor; shax_plennik Пленник; kluk_vstrecha; Ручной телепорт teleporter, Пузырь; Невидимки qeast_b; АТП, Авер, Генераторы, Клёнов, Гинеколог. Для позднего Шахтёра начать с реального profile/нового диалога, а не создать ранний флаг ещё раз.
- [kostya (84)](quest_families/kostya.md): kostya_meet, esc_kostya_art, цепочки Кости/тайников Старого Жила, x10_taynik, tm_find, stealth_find_tm_brother, strelok_taynik_pda*; документы зоны.
- [new (62)](quest_families/new.md): bandranen_pda «КПК военного», ara_flash «Пропавшая экспедиция», informator_pda, freeman_case, klyak_forest_doc, prizrak_tainiy, doc_need, кот/Дьяк/рабинович, Гавр/Бленд.
- [buusty (48)](quest_families/buusty.md): Изделие Фотон izdelie_foton, Архивные документы dimak_doki_naity_task, Димака блокнот/КПК, крестовские тайники, Хома, Дана, Ариадна, Юпитер/zaton, hiko_support и hiko_targeting.
- [snp (74)](quest_families/snp.md): Невидимые тайники emb/embt_*, Фенрир snpt_* в Припяти, Восточной Припяти, на Свалке, Лиманске, Юпитере и ЧАЭС; части рецептов snp_receipt_parts*, snp_zvezda_parts*, информация о «Звезде Пророка», Людмила, Ариадна, Тень Монолита.
- [volazar (14)](quest_families/volazar.md): razgovor_volazar в warlab; naiti_taynik; naiti_taynik_oz_1…10, сборка модулей; foto_strelok; sidor_delo. Последовательность — по карточке и инфопоршню, не только номеру названия.
- [oksana579 (89)](quest_families/oksana579.md): Кровавый эндшпиль, Домашний очаг, Ностальгия, Белая Ворона, Слёзы Янтаря, Цветочный роман и прочие связанные ветки.
- [cycle (311 XML)](quest_families/cycle.md), [полный отдельный каталог 2 557 numeric vendor tasks](VENDOR_TASKS.md) и [akill (205)](quest_families/akill.md): повторяемые задания/достижения и прочие авторские цели. Не считать каждый элемент обязательной частью сюжета; numeric секции используют 305 XML шаблонов и зависят от runtime выбора NPC/condlist/prior.
- [storyline (141)](quest_families/storyline.md): базовые ветки, среди них отдельные extended задачи (телепорты, рецепты, sidequests и т.д.). Глобальный статус обязательности остаётся unresolved.

## 10. Как отлаживать маршрут
См. [NAVIGATION_CHECKLIST.md](NAVIGATION_CHECKLIST.md). Найти актуальное задание, прочитать исходный objective, установить реальные предикаты. При проблеме сначала записать факт и последнее рабочее сохранение, потом source trace, а не изменять игру для получения PASS.
