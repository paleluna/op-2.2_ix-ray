# l01_escape

Статическая карта, не инструкция телепорта. Координаты — authored center; проходимость и условия проверяются обычной игрой.

## Переходы

| Переход / packet | Центр XYZ | Цель graph / заявленное имя | Story ID | Silent |
|---|---|---|---:|---|
| escape_to_marsh 0xc3eb1 | -259.970, -14.050, -183.070 | marsh (marsh) / 555.940, 1.690, -176.010 | 14002 | False |
| exit_to_darkvalley_from_esc 0xc40e0 | 370.230, 15.230, -44.400 | l41_darkscape_ogse (l41_darkscape_ogse) / -602.160, -2.290, -398.850 | 6002 | False |
| exit_to_agroprom_101 0xc41f9 | -153.196, 8.806, 231.342 | l03_agroprom (L03_Agroprom) / 187.072, 0.281, -237.873 | 9101 | False |
| exit_to_garbage_01 0xd2f52 | 29.346, 16.556, 686.242 | l02_garbage (L02_Garbage) / 36.412, 0.481, -305.825 | 91 | False |
| teleport_120 0xf1b2c | -300.000, 0.000, -40.000 | l01_escape (l06_rostok) / 0.000, 0.000, 0.000 | 9120 | False |

## Задачи с привязкой / подсказкой

| Задача | ID | Основание | Источник |
|---|---|---|---|
| "Бейлиз" | hamster_kuznec8 | explicit authored target or giver | configs/gameplay/tasks_akill.xml:423 |
| "Варка" артефактов | kostya_biznes1 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:1550 |
| "Глаза ворона" | voron_eyes | explicit authored target or giver | configs/gameplay/tasks_akill.xml:2090 |
| "Долг" Сидоровича | esc_razvod | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1296 |
| "Золотая рыбка" | esc_kostya_art | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2182 |
| "Инферно" | sidor_new_kvest_task | explicit authored target or giver | configs/gameplay/tasks_buusty.xml:270 |
| "Ночная звезда" | esc_test_art_task | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1696 |
| "От каждой твари по части" | doc_tvar | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:2251 |
| "Плохие" контакты Сидоровича | sidor_delo | explicit authored target or giver | configs/gameplay/tasks_volazar.xml:205 |
| "Привет" от Сидоровича | privet_leshyi | explicit authored target or giver | configs/gameplay/tasks_akill.xml:1170 |
| "Чёрный ангел" | black_angel_quest_task | explicit authored target or giver | configs/gameplay/tasks_buusty.xml:1 |
| task_1 | task_1 | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1378 |
| task_3 | task_3 | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1414 |
| Аптечки для Лиса | esc_fox_medkit | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:599 |
| Бритва Волка | esc_test_britva_task | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1446 |
| В назидание потомкам | edification_descendants | explicit authored target or giver | configs/gameplay/tasks_oksana579.xml:776 |
| Взлом сейфа | hamster_kuznec3 | explicit authored target or giver | configs/gameplay/tasks_akill.xml:304 |
| Встретиться с Доктором | doctor_meet | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1604 |
| Встретиться с проводником | yan_provodnik_task | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:3085 |
| Встретиться с Серым. | garbage_meet_stalker | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1716 |
| Голубой эллипс | lonely_monolith_on | explicit authored target or giver | configs/gameplay/tasks_oksana579.xml:316 |
| Договор с военными | kuznec_dogovor | explicit authored target or giver | configs/gameplay/tasks_akill.xml:1087 |
| Домашний очаг | home_hut | explicit authored target or giver | configs/gameplay/tasks_oksana579.xml:1548 |
| Журнал полётов | akim_journal | explicit authored target or giver | configs/gameplay/tasks_akill.xml:4242 |
| Забрать информацию у разведчика | esc_flash_task | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1621 |
| Записи Альпиниста | kostya_taynik_pda1 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:1757 |
| Защитить лагерь новичков от наемников | esc_defend_lager | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1580 |
| Звуковая эпопея | oksana_chess_dictofon | explicit authored target or giver | configs/gameplay/tasks_oksana579.xml:2 |
| Кейс с блокпоста | esc_reward_case | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1306 |
| Колода Кузнецова | koloda_kuznec | explicit authored target or giver | configs/gameplay/tasks_akill.xml:172 |
| Компромат | kuzy_artmodifik | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1926 |
| Контейнер с артефактом | life_heart_sidor | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:124 |
| Красота Требует Жертв | kuzay_playboy | explicit authored target or giver | configs/gameplay/tasks_oksana579.xml:1959 |
| Криминальное чтиво | oksana_chess_notes | explicit authored target or giver | configs/gameplay/tasks_oksana579.xml:24 |
| Круговая оборона | atak_larger | explicit authored target or giver | configs/gameplay/tasks_new.xml:488 |
| Кубик Рубика | akim_kubik_rubik | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:276 |
| Лекарство для Кузькиной Матери | kuzmat_new_kvest_task | explicit authored target or giver | configs/gameplay/tasks_buusty.xml:333 |
| Любовный треугольник | thread_ariadna | explicit authored target or giver | configs/gameplay/tasks_oksana579.xml:843 |
| Мастер-класс | hamster_kuznec7 | explicit authored target or giver | configs/gameplay/tasks_akill.xml:401 |
| Найти артефакт | tutorial_find_artefact | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1483 |
| Найти документы военных | agroprom_get_military_documents | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1802 |
| Неудачное приземление | hamster_kuznec4 | explicit authored target or giver | configs/gameplay/tasks_akill.xml:334 |
| Огневая поддержка | varg_support | explicit authored target or giver | configs/gameplay/tasks_akill.xml:4992 |
| Операция "Буревестник" | kuznec_gps | explicit authored target or giver | configs/gameplay/tasks_akill.xml:5667 |
| Осиное гнездо | ammo_sidor | explicit authored target or giver | configs/gameplay/tasks_akill.xml:549 |
| Отстрел гигантов | fanat_bronik_quest_task | explicit authored target or giver | configs/gameplay/tasks_buusty.xml:21 |
| Отхожее Место | rooftop_latrine_on | identifier hint only | configs/gameplay/tasks_oksana579.xml:1911 |
| Перегон | ugon_baggi | explicit authored target or giver | configs/gameplay/tasks_akill.xml:3992 |
| Плейбой-майор | hamster_kuznec6 | explicit authored target or giver | configs/gameplay/tasks_akill.xml:380 |
| Плечом к плечу | angar_oborona | explicit authored target or giver | configs/gameplay/tasks_akill.xml:1245 |
| Подарок на юбилей | esc_bridge_vodka | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:578 |
| Поручение Шустрого | esc_shustryi_medusa | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:557 |
| Потерянный документ | escape_lager_volk_document | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:467 |
| Преступление и наказание | lekarstvo_bandita_nayti | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:220 |
| Приказано уничтожить | kuznecov_ugroza2 | explicit authored target or giver | configs/gameplay/tasks_akill.xml:4918 |
| Приманка | akim_test | explicit authored target or giver | configs/gameplay/tasks_akill.xml:5367 |
| Припятская пленница | sexual_beauty | explicit authored target or giver | configs/gameplay/tasks_oksana579.xml:1526 |
| Пробраться за железнодорожную насыпь | find_railroad_passage | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1677 |
| Пропавший сержант | hamster_kuznec1 | explicit authored target or giver | configs/gameplay/tasks_akill.xml:253 |
| Просьба Толика | esc_tolik_five_teil | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:515 |
| Проценты | za_bablom | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1314 |
| Пушка Лиса | fox_kriss | explicit authored target or giver | configs/gameplay/tasks_new.xml:21 |
| Работа на торговца | esc_trader_job | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1663 |
| Радиостанция | mil_volk_resiver | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:488 |
| Разговор с Костей | kostya_meet | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2917 |
| Разговор с Сидоровичем | dead_sms_sidor | explicit authored target or giver | configs/gameplay/tasks_new.xml:1220 |
| Ремкомплекты | petr_sidor | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:444 |
| Ремонтные ящики | sidor_amulet | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:743 |
| Рецепт "Живого сердца" | about_life_heart | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:70 |
| С небес на землю | volna_bpla | explicit authored target or giver | configs/gameplay/tasks_akill.xml:2729 |
| Сапёр | fanat_saper | explicit authored target or giver | configs/gameplay/tasks_akill.xml:5408 |
| Сбежавшие | hamster_kuznec5 | explicit authored target or giver | configs/gameplay/tasks_akill.xml:355 |
| Сейсмокарты Армейских Складов | fanat_teleport_04 | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:322 |
| Сейсмокарты Припяти | fanat_teleport_06 | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:364 |
| Сейсмокарты Янтаря | fanat_teleport_05 | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:343 |
| Сексуальный маньяк | chess_sexual_maniac | explicit authored target or giver | configs/gameplay/tasks_oksana579.xml:1504 |
| Сектор обстрела | fanat_minomet | explicit authored target or giver | configs/gameplay/tasks_akill.xml:5084 |
| Скрытая угроза | kuznecov_ugroza | explicit authored target or giver | configs/gameplay/tasks_akill.xml:4881 |
| Смертельная битва | mortal_kombat | explicit authored target or giver | configs/gameplay/tasks_akill.xml:4959 |
| Сорвать сделку | upiter_sdelka_task | explicit authored target or giver | configs/gameplay/tasks_buusty.xml:356 |
| Спасение | doktor_lekar1 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:1570 |
| Старые документы: часть 1 | doc | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:2171 |
| Старые документы: часть 2 | doc_2 | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:2191 |
| Старые документы: часть 3 | doc_3 | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:2211 |
| Старые документы: часть 4 | doc_4 | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:2231 |
| Суперконсультант | super_consultant | explicit authored target or giver | configs/gameplay/tasks_oksana579.xml:676 |
| Тайник Кости: Агропром | agroprom_taynik1 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2371 |
| Тайник Кости: Агропром | agroprom_taynik2 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2392 |
| Тайник Кости: Агропром | agroprom_taynik3 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2413 |
| Тайник Кости: Агропром | agroprom_taynik4 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2434 |
| Тайник Кости: Агропром | agroprom_taynik5 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2455 |
| Тайник Кости: Агропром | agroprom_taynik6 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2476 |
| Тайник Кости: Армейские Склады | as_taynik1 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2623 |
| Тайник Кости: Армейские Склады | as_taynik2 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2644 |
| Тайник Кости: Армейские Склады | as_taynik3 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2665 |
| Тайник Кости: Армейские Склады | as_taynik4 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2686 |
| Тайник Кости: Армейские Склады | as_taynik5 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2707 |
| Тайник Кости: Армейские Склады | as_taynik6 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2728 |
| Тайник Кости: Кордон | esc_kostya_pda1 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2119 |
| Тайник Кости: Кордон | esc_kostya_pda2 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2140 |
| Тайник Кости: Кордон | esc_kostya_pda3 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2161 |
| Тайник Кости: Припять | pripyat_taynik1 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2854 |
| Тайник Кости: Припять | pripyat_taynik2 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2875 |
| Тайник Кости: Припять | pripyat_taynik3 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2896 |
| Тайник Кости: Радар | radar_taynik1 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2749 |
| Тайник Кости: Радар | radar_taynik2 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2770 |
| Тайник Кости: Радар | radar_taynik3 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2791 |
| Тайник Кости: Радар | radar_taynik4 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2812 |
| Тайник Кости: Свалка | svalka_taynik1 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2203 |
| Тайник Кости: Свалка | svalka_taynik2 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2224 |
| Тайник Кости: Свалка | svalka_taynik3 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2245 |
| Тайник Кости: Свалка | svalka_taynik4 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2266 |
| Тайник Кости: Свалка | svalka_taynik5 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2287 |
| Тайник Кости: Х-10 | x10_taynik | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2833 |
| Тайник Кости: Х-18 | x18_taynik1 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2308 |
| Тайник Кости: Х-18 | x18_taynik2 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2329 |
| Тайник Кости: Х-18 | x18_taynik3 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2350 |
| Тайник Кости: Янтарь | yantar_taynik1 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2497 |
| Тайник Кости: Янтарь | yantar_taynik2 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2518 |
| Тайник Кости: Янтарь | yantar_taynik3 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2539 |
| Тайник Кости: Янтарь | yantar_taynik4 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2560 |
| Тайник Кости: Янтарь | yantar_taynik5 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2581 |
| Тайник Кости: Янтарь | yantar_taynik6 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2602 |
| Тайник Кузнецова | taynik_kuznec | explicit authored target or giver | configs/gameplay/tasks_akill.xml:201 |
| Тайник Старого Жила | kostya_taynik_pda2_1 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:1777 |
| Тайник Старого Жила | kostya_taynik_pda2_2 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:1797 |
| Тайник Старого Жила | kostya_taynik_pda2_3 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:1817 |
| Тайник Старого Жила | kostya_taynik_pda4 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:1897 |
| Тайник Старого Жила | kostya_taynik_pda5 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:1917 |
| Тайник Старого Жила | kostya_taynik_pda7 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2017 |
| Тайник Старого Жила | kostya_taynik_pda8 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2037 |
| Тайники Старого Жила | kostya_taynik_pda10 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2077 |
| Тайники Старого Жила | kostya_taynik_pda11 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2097 |
| Тайники Старого Жила | kostya_taynik_pda3_1 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:1837 |
| Тайники Старого Жила | kostya_taynik_pda3_2 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:1857 |
| Тайники Старого Жила | kostya_taynik_pda3_3 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:1877 |
| Тайники Старого Жила | kostya_taynik_pda6_1 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:1937 |
| Тайники Старого Жила | kostya_taynik_pda6_2 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:1957 |
| Тайники Старого Жила | kostya_taynik_pda6_3 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:1977 |
| Тайники Старого Жила | kostya_taynik_pda6_4 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:1997 |
| Тайники Старого Жила | kostya_taynik_pda9 | explicit authored target or giver | configs/gameplay/tasks_kostya.xml:2057 |
| Тепловизор | hamster_kuznec2 | explicit authored target or giver | configs/gameplay/tasks_akill.xml:274 |
| ТОЗ для Петрухи | esc_petruha_toz | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:536 |
| Тряхнуть наёмников на Юпитере | buusty_kvest_task | explicit authored target or giver | configs/gameplay/tasks_buusty.xml:225 |
| Убийца Пантеры | f_after_deaf | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:1987 |
| Убить Стрелка | storyline_eliminate_gunslinger | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1466 |
| Удачная шутка | tolik_robbed | explicit authored target or giver | configs/gameplay/tasks_akill.xml:3432 |
| Узнать у Лиса о Стрелке | esc_help_wounded_from_raid | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1504 |
| Украсть ящик с блокпоста | esc_blockpost_case_to_trader | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1529 |
| Уничтожить бандитов на АТП | esc_dinamit_to_volk | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:1550 |
| Устранение помех | snipers_kuzya | explicit authored target or giver | configs/gameplay/tasks_akill.xml:5621 |
| Фото аномалий | foto_anomaly | explicit authored target or giver | configs/gameplay/tasks_akill.xml:3902 |
| Фотоохота | foto_ohota | explicit authored target or giver | configs/gameplay/tasks_akill.xml:3453 |
| Хитрая нычка | esc_provodnik_groza | explicit authored target or giver | configs/gameplay/tasks_storyline.xml:446 |
| Ходячие мертвецы | hand_zombie | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:2151 |
| Хрупкий союз | volna_union | explicit authored target or giver | configs/gameplay/tasks_akill.xml:2396 |
| Чистильщик | volk_anomaly | explicit authored target or giver | configs/gameplay/tasks_akill.xml:5732 |
| Чужак | as_ubiysa | explicit authored target or giver | configs/gameplay/tasks_arhara.xml:2002 |
| Экскурсия в Курчатов | katana_find | explicit authored target or giver | configs/gameplay/tasks_buusty.xml:1021 |

## NPC: реальные места из all.spawn

| NPC / profile | XYZ | story ID | Packet |
|---|---|---:|---|
| xalyava_naem1 / xalyava_naem1 / sim_killer_master | -10.18, 2.48, 70.17 | 12002 | 0xc2bd6 |
| xalyava_naem2 / xalyava_naem2 / sim_killer_master | 5.88, 2.38, 64.61 | None | 0xc2d2f |
| xalyava_naem3 / xalyava_naem3 / sim_killer_master | 0.43, 2.48, 58.89 | None | 0xc2e88 |
| xalyava_naem4 / xalyava_naem4 / sim_killer_master | -3.98, 2.48, 65.43 | None | 0xc2fe1 |
| xalyava_naem5 / xalyava_naem5 / sim_killer_master | -4.28, 2.48, 60.91 | None | 0xc313a |
| xalyava_naem6 / xalyava_naem6 / sim_killer_master | -10.75, 2.48, 57.43 | None | 0xc3293 |
| xalyava_naem7 / xalyava_naem7 / sim_killer_master | 3.69, 2.48, 64.28 | None | 0xc33ec |
| xalyava_naem8 / xalyava_naem8 / sim_killer_master | 16.38, 2.57, 56.53 | None | 0xc3545 |
| Халява / xalyava / xalyava | -13.07, 2.48, 67.37 | 30190 | 0xc369e |
| xalyava_drug / xalyava_drug / xalyava_drug | -13.07, 2.48, 67.37 | None | 0xc3817 |
| Андрей / dead_military_esc / dead_military_esc | -41.87, -10.10, -72.00 | None | 0xc3f83 |
| mill_sniper_nick / mill_sniper_nick / mill_sniper_nick | 70.97, 3.41, 172.04 | 30186 | 0xc44e7 |
| mill_sniper_harris / mill_sniper_harris / mill_sniper_harris | 72.62, 20.16, 155.93 | 30187 | 0xc46b0 |
| mill_sniper_jonn / mill_sniper_jonn / mill_sniper_jonn | 40.09, 20.12, 155.66 | 30188 | 0xc485e |
| mill_sniper_croker / mill_sniper_croker / mill_sniper_croker | 66.28, 0.55, 148.85 | 30189 | 0xc4a06 |
| Сидорович / escape_trader / escape_trader | -244.69, -24.96, -133.96 | 3 | 0xc62a1 |
| esc_lager1 / esc_lager1 / esc_stalker_novice | -209.07, -19.75, -132.08 | None | 0xc6e03 |
| esc_lager2 / esc_lager2 / esc_stalker_novice | -207.55, -20.13, -143.42 | None | 0xc6f5a |
| esc_lager3 / esc_lager3 / esc_stalker_novice | -208.51, -20.20, -142.84 | None | 0xc70b0 |
| esc_lager4 / esc_lager4 / esc_stalker_novice | -170.03, -19.92, -147.18 | None | 0xc7204 |
| esc_lager5 / esc_lager5 / esc_stalker_novice | -209.25, -20.07, -141.02 | None | 0xc7349 |
| esc_lager6 / esc_lager6 / esc_stalker_novice | -195.82, -20.11, -147.08 | None | 0xc749f |
| esc_lager7 / esc_lager7 / esc_stalker_novice | -225.60, -20.22, -147.10 | None | 0xc75e4 |
| Волк / esc_wolf / esc_wolf | -210.63, -20.05, -142.46 | 6 | 0xc7729 |
| Толик / esc_vagon_wounded / esc_tutorial_wounded | -89.84, -4.78, -70.77 | 7 | 0xc7cec |
| Петруха / esc_novice_attacker1 / esc_ranger | 13.04, -1.84, -68.97 | 9 | 0xc8ec2 |
| esc_novice_attacker2 / esc_novice_attacker2 / esc_stalker_novice | -0.33, -4.60, -67.72 | None | 0xc9091 |
| esc_novice_attacker3 / esc_novice_attacker3 / esc_stalker_novice | 1.23, -4.53, -71.88 | None | 0xc91f6 |
| esc_factory_bandit1 / esc_factory_bandit1 / esc_bandit_novice | 117.42, -7.61, -13.37 | None | 0xc9440 |
| esc_factory_prisoner_guard / esc_factory_prisoner_guard / esc_bandit_novice | 114.12, -7.49, 7.67 | 24 | 0xc9596 |
| esc_factory_bandit3 / esc_factory_bandit3 / esc_bandit_novice | 115.60, -7.69, -14.49 | None | 0xc96f3 |
| esc_factory_bandit6 / esc_factory_bandit6 / esc_bandit_novice | 116.09, -7.68, -15.48 | None | 0xc9859 |
| esc_factory_bandit5 / esc_factory_bandit5 / esc_bandit_novice | 118.16, -7.60, -14.39 | None | 0xc99be |
| esc_factory_bandit4 / esc_factory_bandit4 / esc_bandit_novice | 117.01, -7.69, -14.64 | None | 0xc9b14 |
| esc_factory_bandit_7 / esc_factory_bandit_7 / esc_bandit_novice | 117.58, -7.68, -15.70 | None | 0xc9dec |
| esc_gar_bandit1 / esc_gar_bandit1 / gar_bandit_general | 14.42, 15.88, 663.17 | None | 0xca3cc |
| esc_gar_bandit2 / esc_gar_bandit2 / gar_bandit_general | 15.07, 15.95, 664.90 | None | 0xca517 |
| Лис / esc_fox / esc_fox | 133.72, -0.41, 314.93 | 5 | 0xca73b |
| esc_bridge_soldier1 / esc_bridge_soldier1 / esc_soldier_regular | 53.63, 1.71, 176.67 | None | 0xcb8bc |
| esc_bridge_soldier2 / esc_bridge_soldier2 / esc_soldier_regular | 53.54, 1.53, 178.03 | None | 0xcba0c |
| esc_bridge_soldier3 / esc_bridge_soldier3 / esc_soldier_regular | 54.59, 0.96, 178.90 | None | 0xcbb5c |
| esc_bridge_soldier4 / esc_bridge_soldier4 / esc_soldier_regular | 55.22, 0.99, 177.68 | None | 0xcbcac |
| Майор Кузнецов / esc_bridge_soldier5 / esc_soldier_commander | 54.94, 1.28, 176.51 | 32 | 0xcbdfc |
| esc_specnaz1 / esc_specnaz1 / esc_soldier_specnaz | -167.25, -29.68, -353.31 | None | 0xcc0d2 |
| esc_specnaz2 / esc_specnaz2 / esc_soldier_specnaz | -168.92, -29.68, -353.47 | None | 0xcc21c |
| esc_specnaz3 / esc_specnaz3 / esc_soldier_specnaz | -166.88, -29.68, -356.20 | None | 0xcc366 |
| esc_specnaz4 / esc_specnaz4 / esc_soldier_specnaz | -168.58, -29.68, -356.22 | None | 0xcc4b0 |
| esc_specnaz5 / esc_specnaz5 / esc_soldier_specnaz | -169.36, -29.68, -354.82 | None | 0xcc5fa |
| esc_specnaz6 / esc_specnaz6 / esc_soldier_specnaz | -166.30, -29.68, -354.79 | None | 0xcc744 |
| esc_blokpost_soldier1 / esc_blokpost_soldier1 / esc_soldier_blokpost | -155.96, -29.39, -383.03 | None | 0xcc88e |
| esc_blokpost_soldier2 / esc_blokpost_soldier2 / esc_soldier_blokpost | -154.53, -29.44, -382.91 | None | 0xcc9e3 |
| esc_blokpost_soldier3 / esc_blokpost_soldier3 / esc_soldier_blokpost | -152.96, -29.51, -382.76 | None | 0xccb38 |
| esc_blokpost_soldier4 / esc_blokpost_soldier4 / esc_soldier_blokpost | -155.84, -29.39, -384.15 | None | 0xccc8d |
| esc_blokpost_soldier5 / esc_blokpost_soldier5 / esc_soldier_blokpost | -154.45, -29.45, -383.90 | None | 0xccde2 |
| esc_blokpost_soldier6 / esc_blokpost_soldier6 / esc_soldier_blokpost | -152.87, -29.53, -383.75 | None | 0xccf37 |
| esc_blokpost_soldier7 / esc_blokpost_soldier7 / esc_soldier_blokpost | -155.78, -29.40, -385.06 | None | 0xcd08c |
| esc_blokpost_soldier8 / esc_blokpost_soldier8 / esc_soldier_blokpost | -154.25, -29.46, -384.89 | None | 0xcd1e1 |
| esc_blokpost_soldier9 / esc_blokpost_soldier9 / esc_soldier_blokpost | -152.66, -29.56, -384.52 | None | 0xcd336 |
| esc_blokpost_commander / esc_blokpost_commander / esc_soldier_blockpost_commander | -154.41, -29.44, -381.75 | None | 0xcd48b |
| Фанат / esc_stalker_fanat / esc_fanat | -206.24, -20.07, -142.06 | 22 | 0xcd7c7 |
| esc_killer1 / esc_killer1 / esc_killer_specnaz | -99.24, -4.79, -77.23 | None | 0xcdb89 |
| esc_killer2 / esc_killer2 / esc_killer_master | -99.24, -4.68, -76.04 | 21 | 0xcdd01 |
| esc_killer3 / esc_killer3 / esc_killer_specnaz | -99.24, -4.56, -74.64 | None | 0xcde78 |
| esc_killer4 / esc_killer4 / esc_killer_specnaz | -97.73, -4.83, -77.55 | None | 0xcdff0 |
| esc_killer6 / esc_killer6 / esc_killer_specnaz | -97.60, -4.87, -75.36 | None | 0xce168 |
| esc_killer7 / esc_killer7 / esc_killer_specnaz | -97.67, -4.74, -74.09 | None | 0xce2e0 |
| esc_killer8 / esc_killer8 / esc_killer_specnaz | -96.09, -4.89, -75.64 | None | 0xce458 |
| esc_stalker_corpse / esc_stalker_corpse / esc_bandit_novice | -26.09, 2.56, 70.39 | None | 0xce5d0 |
| esc_tutorial_dead_novice / esc_tutorial_dead_novice / esc_stalker_novice | -84.02, 0.00, 110.61 | 33 | 0xd2863 |
| Проводник / esc_provodnik / esc_provodnik | 134.17, -0.41, 310.47 | 92 | 0xd32e1 |
| esc_stalker_corps1 / esc_stalker_corps1 / esc_stalker_novice | 81.94, 1.98, 554.59 | None | 0xda82c |
| esc_stalker_corps1_0000 / esc_stalker_corps1_0000 / esc_stalker_novice | 39.21, 2.12, 375.62 | None | 0xda977 |
| esc_stalker_corps1_0001 / esc_stalker_corps1_0001 / gar_stalker_general | 138.20, 2.82, 405.84 | None | 0xdaac7 |
| Шустрый / esc_shustryi / esc_shustryi | 118.69, -7.49, 7.65 | 4 | 0xdc38e |
| esc_stalker / esc_stalker / esc_stalker_novice | -87.11, -4.86, -79.12 | None | 0xdc53d |
| esc_trup_bratka / esc_trup_bratka / esc_bandit_novice | -98.52, -20.69, -208.63 | None | 0xdd011 |
| esc_bridge_soldier1_0000 / esc_bridge_soldier1_0000 / esc_soldier_regular | 53.30, 1.46, 179.00 | None | 0xe04d3 |
| esc_stalker_0000 / esc_stalker_0000 / esc_stalker_novice | -13.20, 0.64, 296.78 | None | 0xe06d8 |
| esc_trup_scene / esc_trup_scene / esc_stalker_novice | -65.17, -9.95, -39.16 | None | 0xe0802 |
| Доктор / doktor1 / doktor1 | -211.49, -23.19, -126.02 | 9503 | 0xf1c0e |
| Крысюк / val_bandit_krisyk / val_bandit_krisyk | 120.89, -7.69, 11.85 | 9508 | 0xf1db6 |
| amk_embankment_soldat1 / amk_embankment_soldat1 / esc_soldier_regular | 118.25, 19.94, 156.56 | None | 0xf2367 |
| amk_embankment_soldat2 / amk_embankment_soldat2 / esc_soldier_regular | 240.52, 19.46, 219.61 | None | 0xf24be |
| amk_embankment_soldat3 / amk_embankment_soldat3 / esc_soldier_regular | 138.09, 20.20, 164.13 | None | 0xf2615 |
| amk_embankment_soldat4 / amk_embankment_soldat4 / esc_soldier_regular | 218.10, 20.20, 201.46 | None | 0xf276c |
| amk_embankment_soldat5 / amk_embankment_soldat5 / esc_soldier_regular | 219.03, 19.26, 197.39 | None | 0xf28c3 |
| Костя / esc_kostya / esc_kostya | -47.38, -9.02, -116.97 | 9800 | 0xf2b18 |
| Аким / esc_akim / esc_akim | 33.47, 16.55, 673.24 | 9899 | 0xf2ea5 |
| Звездочёт / esc_zvezdochet / esc_zvezdochet | 77.90, -0.31, 467.34 | None | 0xf341b |
| esc_arhara_stalker_zombied / esc_arhara_stalker_zombied / esc_arhara_stalker_zombied | 58.51, -1.01, 515.56 | None | 0xf36d4 |
| esc_arhara_stalker_zombied1 / esc_arhara_stalker_zombied1 / esc_arhara_stalker_zombied1 | 58.51, -1.01, 515.56 | None | 0xf38dd |
| esc_proval_soldier1 / esc_proval_soldier1 / esc_soldier_regular | -149.59, -30.37, -334.95 | None | 0xf3ae9 |
| esc_proval_soldier2 / esc_proval_soldier2 / esc_soldier_regular | -153.71, -30.22, -356.10 | None | 0xf3d22 |
| esc_proval_soldier3 / esc_proval_soldier3 / esc_soldier_regular | -159.08, -30.00, -361.61 | None | 0xf3f5b |
| esc_proval_soldier4 / esc_proval_soldier4 / esc_soldier_regular | -132.93, -30.14, -387.74 | None | 0xf4194 |
| Сержант Костыльнога / esc_pantera_zadan_soldier / esc_pantera_zadan_soldier | 44.71, 2.00, 181.74 | 30145 | 0xf43cd |
| Звездочёт / zvezd_after_warl / zvezd_after_warl | -213.55, -19.86, -138.30 | None | 0xf459b |
| Санёк Разбойник / esc_kidalo / esc_kidalo | 136.08, 0.22, 336.85 | 34 | 0xf4878 |
| ens_desant1_vert2 / ens_desant1_vert2 / esc_desantnik1 | -243.97, -19.79, -140.83 | None | 0xf4b1a |
| ens_desant2_vert2 / ens_desant2_vert2 / esc_desantnik2 | -243.97, -19.79, -140.83 | None | 0xf4d08 |
| ens_desant3_vert2 / ens_desant3_vert2 / esc_desantnik2 | -243.97, -19.79, -140.83 | None | 0xf4ef6 |
| ens_desant4_vert2 / ens_desant4_vert2 / esc_desantnik2 | -242.45, -19.82, -139.77 | None | 0xf50e4 |
| ens_desant5_vert2 / ens_desant5_vert2 / esc_desantnik2 | -242.45, -19.82, -139.77 | None | 0xf52d2 |
| ens_desant1_vert1 / ens_desant1_vert1 / esc_desantnik1 | -159.54, -15.50, -186.56 | None | 0xf55d2 |
| ens_desant2_vert1 / ens_desant2_vert1 / esc_desantnik2 | -159.54, -15.50, -186.56 | None | 0xf57c0 |
| ens_desant3_vert1 / ens_desant3_vert1 / esc_desantnik2 | -159.54, -15.50, -186.56 | None | 0xf59ae |
| ens_desant4_vert1 / ens_desant4_vert1 / esc_desantnik2 | -161.27, -15.33, -185.16 | None | 0xf5b9c |
| ens_desant5_vert1 / ens_desant5_vert1 / esc_desantnik2 | -161.27, -15.33, -185.16 | None | 0xf5d8a |
| Корн / esc_hunter_zaschita_1 / esc_hunter_zaschita_1 | -12.53, 2.48, 66.99 | None | 0xf670e |
| Сепатор / esc_hunter_zaschita_2 / esc_hunter_zaschita_2 | -12.53, 2.48, 66.99 | 35 | 0xf68b8 |
| Кальтер / esc_hunter_zaschita_3 / esc_hunter_zaschita_3 | -12.53, 2.48, 66.99 | None | 0xf6a6d |
| snip_esc1 / snip_esc1 / boev_sniper1 | 61.29, -0.59, 44.31 | None | 0xf6c17 |
| snip_esc2 / snip_esc2 / boev_sniper1 | 61.29, -0.59, 44.31 | None | 0xf6da9 |
| snip_esc3 / snip_esc3 / boev_sniper1 | 61.29, -0.59, 44.31 | None | 0xf6f3b |
| snip_esc4 / snip_esc4 / boev_sniper1 | 57.06, -1.86, 28.78 | None | 0xf70cd |
| snip_esc5 / snip_esc5 / boev_sniper1 | 57.06, -1.86, 28.78 | None | 0xf725f |
| snip_esc6 / snip_esc6 / boev_sniper1 | -11.98, 1.47, 16.17 | None | 0xf73f1 |
| snip_esc7 / snip_esc7 / boev_sniper2 | -11.98, 1.47, 16.17 | None | 0xf7583 |
| snip_esc8 / snip_esc8 / boev_sniper2 | -11.98, 1.47, 16.17 | None | 0xf7715 |
| snip_esc9 / snip_esc9 / boev_sniper2 | -51.53, -1.87, 50.17 | None | 0xf78a7 |
| snip_esc10 / snip_esc10 / boev_sniper2 | -51.53, -1.87, 50.17 | None | 0xf7a39 |
| snip_esc11 / snip_esc11 / boev_sniper2 | -62.58, -3.91, 74.11 | None | 0xf7bcd |
| snip_esc12 / snip_esc12 / boev_sniper2 | -62.58, -3.91, 74.11 | None | 0xf7d61 |
| Саня Бандерос / esc_banderos / esc_banderos | -187.30, -20.18, -166.12 | None | 0xf7ef5 |
| Дед / esc_dimorin / esc_dimorin | -187.30, -20.18, -166.12 | None | 0xf808a |
| Дрыка / esc_n6260 / esc_n6260 | -185.06, -20.21, -163.74 | None | 0xf821c |
| Вовка Тирекс / esc_vergas / esc_vergas | -185.06, -20.21, -163.74 | None | 0xf83a8 |
| АРФ-Мен / esc_tirex / esc_tirex | -183.89, -20.25, -161.80 | None | 0xf8537 |
| Джордж / esc_wawka / esc_wawka | -185.06, -20.21, -163.74 | None | 0xf86c3 |
| kordon_bandit_podmoga1 / kordon_bandit_podmoga1 / sim_podmoga_bandit_veteran | 114.25, -7.63, -14.51 | None | 0xf8b16 |
| kordon_bandit_podmoga2 / kordon_bandit_podmoga2 / sim_podmoga_bandit_master | 114.25, -7.63, -14.51 | None | 0xf8ca4 |
| kordon_bandit_podmoga3 / kordon_bandit_podmoga3 / sim_podmoga_bandit_master | 114.25, -7.63, -14.51 | None | 0xf8e31 |
| kordon_bandit_podmoga4 / kordon_bandit_podmoga4 / sim_podmoga_bandit_master | 114.25, -7.63, -14.51 | None | 0xf8fbe |
| Пантера / esc_pantera_bomba / gen_pantera_life | -240.54, -18.90, -202.23 | 19032 | 0xf9387 |
| Отец Пантеры / esc_father_pant / esc_father_pant | -205.22, -19.88, -131.34 | 19031 | 0xf9543 |
| Автофокус настроен. Фотоаппарат готов. Выньте оружие из автоматного слота. / esc_foto_muzhik / foto_monolitovets | -210.64, -17.12, -136.77 | 19046 | 0xf99ef |
| Автофокус настроен. Фотоаппарат готов. Выньте оружие из автоматного слота. / zapasnoy_foto_muzhik / foto_monolitovets | -210.64, -17.12, -136.77 | 19047 | 0xf9ba9 |
| Шухер / esc_stalk_shuher / esc_stalk_shuher | -208.22, -20.55, -145.99 | None | 0xf9d76 |
| Мерцающий / buusty_team_1 / buusty_team_1 | -137.51, -30.45, -326.46 | 30132 | 0xf9fd7 |
| Кузькина Мать / esc_kuzmat / kuzmat_escape | -212.70, -32.21, -345.90 | 30131 | 0xfa1f1 |
| Басти / esc_buusty / buusty_team_16 | -153.47, -29.55, -373.40 | 30130 | 0xfa63a |

## Рестрикторы: native static

| ID/name | XYZ | story ID | cfg/logic | Packet |
|---|---|---:|---|---|
| esc_xalyava_restr | -11.84, 2.48, 54.51 | None | cfg=scripts\esc\esc_xalyava_restr.ltx | 0xc399a |
| esc_xalyava_restr2 | -42.25, -0.31, 61.47 | None | cfg=scripts\esc\esc_xalyava_restr.ltx | 0xc3a9a |
| esc_xalyava_restr3 | 15.79, 2.79, 103.85 | None | cfg=scripts\esc\esc_xalyava_restr.ltx | 0xc3b9b |
| esc_xalyava_restr4 | 43.72, 0.29, 114.41 | None | cfg=scripts\esc\esc_xalyava_restr.ltx | 0xc3c9c |
| esc_lager_guard_kill_zone | -212.61, -22.88, -122.06 | None | cfg=scripts\esc\esc_lager_guard_kill_zone.ltx | 0xc647f |
| esc_lager_guard_warn_zone1 | -231.97, -19.73, -148.61 | None | active=sr_idle; on_info={+esc_lager_destroyed} nil, {+escape_lager_help =gulag_population_le(esc_lager:0)} nil %+esc_lager_destroyed% | 0xc6622 |
| esc_suicidal_flash_restrictor | -260.76, -9.50, -50.16 | None | active=sr_idle; on_actor_inside={+tips_esc_trader_about_anomalies} nil, {+tutorial_flesh_die} sr_tip | 0xc6a33 |
| tip_esc_trader_about_anomalies | -261.10, -9.00, -46.06 | None | active=sr_idle; on_actor_inside={-tips_esc_trader_about_anomalies +tutorial_flesh_die} sr_tip | 0xc6c1e |
| esc_lager_guard_warn_zone2 | -157.51, -17.01, -146.10 | None | active=sr_idle; on_info={+escape_lager_killers_die -esc_fanat_die} nil %=esc_fanat_victory% | 0xc7ba1 |
| space_restrictor_vagonchik | -80.79, -3.95, -73.26 | None | active=sr_idle@wait; on_info={+esc_return} sr_idle@killers | 0xc7e94 |
| esc_boar_dogs_restrictor | -131.08, -3.83, -29.90 | None |  | 0xc815a |
| esc_fabrika_bandit_space_restrictor | 116.03, -7.59, -17.58 | 17 | active=sr_idle; on_info={+esc_boar_dogs_restrictor} nil , {+tutorial_wounded_start =gulag_inactive(esc_fabrika_bandit)} sr_idle@boars %+esc_kill_bandits_quest_kill% | 0xca0e8 |
| escape_bridge_zone | 54.77, 2.00, 153.72 | None |  | 0xca2c9 |
| esc_ambush_out_restrictor | 22.87, 14.19, 660.49 | None |  | 0xca662 |
| escape_blockpost_zone | -160.70, -29.50, -358.38 | None | active=sr_idle; on_info={=gulag_casualities_ge(esc_blokpost:3)} nil %+esc_raid1_start% | 0xca94d |
| esc_blockpost_patrol_restrictor | -151.63, -30.86, -266.16 | None | active=sr_idle; on_info={+esc_raid1_start} nil, {+escape_blockpost_case_have} sr_idle@timer | 0xcb580 |
| esc_dogs_fox_attack | 130.56, 0.90, 314.95 | None | active=sr_idle; on_actor_inside={-escape_stalker_dog_die +escape_fox_heal =gulag_population_le(esc_dogs_to_fox:0)} nil %+escape_stalker_dog_die% | 0xcbf59 |
| esc_selo1_sr | 16.64, 5.70, 92.87 | None |  | 0xce767 |
| esc_selo2_sr | -11.30, 0.00, 63.30 | None |  | 0xce833 |
| esc_specnaz_camp | -167.62, -29.68, -354.80 | None |  | 0xd0e87 |
| esc_soldiers_camp | -142.67, -29.57, -361.11 | None |  | 0xd0f37 |
| trader_zone_task | -251.19, -22.78, -134.45 | None | active=sr_idle; on_actor_inside={-esc_kill_gunslinger} nil %+esc_kill_gunslinger =run_postprocess(agr_u_fade)% | 0xd1192 |
| esc_heli_attack_zone | -80.87, -1.75, -73.12 | None | cfg=scripts\esc\esc_heli_attack_zone.ltx | 0xd12e6 |
| esc_return_from_dv | 304.26, 15.71, 5.41 | None | active=sr_idle; on_actor_inside={+val_raid_start -esc_return -esc_trader_speak} nil %=esc_return_dv +esc_return +esc_trader_speak =buusty_dialog.exit_to_garbage_02_spawn% | 0xd13cc |
| esc_zombie_ambush | -11.22, 3.48, 55.57 | None | active=sr_idle; on_actor_inside=sr_idle@2 %+esc_zombie_rise2% | 0xd155e |
| esc_mill_rest | -20.25, 2.48, 66.21 | 28 |  | 0xd16c4 |
| esc_dogs_sound | 130.55, -0.80, 315.94 | None | active=sr_idle; on_actor_inside=sr_sound | 0xd1771 |
| esc_anomaly_tips_zone | -251.97, -19.57, -126.92 | None | cfg=scripts\esc\esc_anomaly_tips_zone.ltx | 0xd18b1 |
| esc_bridge_kill_zone | 56.66, 1.36, 156.41 | None | cfg=scripts\esc\esc_bridge_kill_zone.ltx | 0xd2278 |
| esc_close_door_restrictor | -255.51, -20.29, -127.44 | None | active=sr_idle; on_actor_inside=%+esc_close_door% | 0xd2411 |
| esc_in_rest_5 | -48.77, -10.04, -64.35 | None |  | 0xd2531 |
| esc_mine_field_1 | -208.59, -27.93, -327.73 | None |  | 0xd2692 |
| esc_mine_field_2 | -59.78, -29.98, -346.88 | None |  | 0xd2762 |
| esc_flesh_destroy | -260.28, -8.74, -48.89 | None |  | 0xd29e5 |
| esc_return_from_gar | 22.86, 14.55, 648.78 | None | active=sr_idle; on_actor_inside={+val_raid_start -esc_return -esc_trader_speak} nil %=esc_return_dv +esc_return +esc_trader_speak% | 0xd3087 |
| esc_anomaly_field1 | -242.90, -14.41, -21.54 | 19 |  | 0xd70d9 |
| esc_trader_sound_zone | -251.97, -19.57, -126.92 | None | active=sr_idle; on_actor_inside=%-esc_trader_hello_played -esc_trader_bye_played% | 0xd7354 |
| esc_in_restrictor | -81.74, -1.30, 155.26 | None |  | 0xda69b |
| esc_tutorial_secret_place | 310.45, 15.30, 274.76 | 25 | active=sr_idle; on_actor_inside={+esc_tutorial_secret_place} nil %+esc_tutorial_secret_place_found% | 0xdbaea |
| esc_tutorial_bandits | 22.08, 10.81, 91.80 | 26 | active=sr_idle; on_actor_inside=nil %+esc_tutorial_secret_find% | 0xdbf05 |
| esc_space_restrictor | -250.03, -21.35, -130.88 | None |  | 0xdc00e |
| esc_secret_shustryi | 340.10, 18.64, 239.90 | 27 | active=sr_idle; on_actor_inside=nil %+esc_shustryi_secret_find% | 0xdc6ff |
| esc_prison | 116.22, -6.64, 9.44 | None | active=sr_idle@not_in_zone; on_npc_in_zone=024\|esc_prison\|sr_idle@in_zone %+esc_prison% | 0xdcb09 |
| esc_prison_zone | 117.25, -6.64, 9.44 | None |  | 0xdec9d |
| esc_bolt_zone | -255.59, -23.38, -134.08 | None | active=sr_idle; on_actor_inside=nil %=activate_bolt% | 0xdef93 |
| esc_tips_fox | 287.20, 16.63, 275.32 | None | cfg=scripts\esc\esc_tips_fox.ltx | 0xdf08a |
| esc_tutorial_zone | -201.37, -19.73, -137.21 | None | cfg=scripts\esc\esc_tutorial.ltx | 0xe0d47 |
| camp_fire_0001 | 115.83, -6.96, 9.31 | None |  | 0xe115e |
| camp_fire_0000 | 107.15, -2.30, -0.57 | None |  | 0xe13f7 |
| camp_fire_0002 | 62.98, -0.08, 149.34 | None |  | 0xe1690 |
| camp_fire_0003 | -235.00, -19.67, -156.73 | None |  | 0xe1929 |
| camp_fire_0004 | -206.86, -19.44, -140.03 | None |  | 0xe1bc2 |
| camp_fire_0005 | -142.70, -29.16, -360.90 | None |  | 0xe1e5b |
| camp_fire_0006 | -48.70, -9.51, -64.31 | None |  | 0xe20f4 |
| camp_fire_0007 | 111.06, -6.88, -40.91 | None |  | 0xe2b61 |
| camp_fire_0009 | 132.52, 0.13, 309.59 | None |  | 0xe2f4b |
| camp_fire_0010 | 354.86, 15.49, -30.44 | None |  | 0xe5785 |
| esc_return_from_dv_0000 | 289.73, 15.46, 18.32 | None | active=sr_idle; on_actor_inside=nil %+esc_dog_spawn% | 0xeb7b9 |
| esc_space_restrictor_0000 | -71.22, -0.25, 176.72 | None |  | 0xebf50 |
| esc_space_restrictor_0001 | -78.79, -0.25, 143.78 | None |  | 0xec029 |
| esc_tutorial_trigger | -251.97, -19.57, -126.92 | None | active=sr_idle@start; on_actor_inside=%+esc_tutorial_start% | 0xec102 |
| esc_space_restrictor_0002 | 107.24, -7.19, -7.20 | None |  | 0xec20d |
| esc_space_restrictor_0003 | 106.21, -7.16, -1.87 | None |  | 0xec2e6 |
| esc_space_restrictor_0004 | 107.03, -7.19, -5.82 | None |  | 0xec3bf |
| esc_space_restrictor_0005 | 106.67, -2.83, -2.01 | None |  | 0xec498 |
| esc_space_restrictor_0006 | 135.68, -7.68, -6.14 | None |  | 0xec571 |
| esc_space_restrictor_0007 | 90.92, -7.62, -10.89 | None |  | 0xec64a |
| esc_space_restrictor_0008 | 92.25, -7.74, -7.01 | None |  | 0xec723 |
| esc_space_restrictor_0009 | 91.06, -7.71, -25.48 | None |  | 0xec7fc |
| esc_space_restrictor_0010 | 93.10, -7.69, -28.75 | None |  | 0xec8d5 |
| esc_space_restrictor_0011 | 93.57, -7.62, -32.15 | None |  | 0xec9ae |
| esc_space_restrictor_0012 | 123.67, -7.61, -39.99 | None |  | 0xeca87 |
| esc_space_restrictor_0013 | 121.59, -7.60, -41.71 | None |  | 0xecb60 |
| esc_space_restrictor_0014 | 131.25, -7.59, 14.63 | None |  | 0xecc39 |
| esc_space_restrictor_0015 | 111.66, -7.51, 14.85 | None |  | 0xecd12 |
| esc_space_restrictor_0016 | 135.33, -7.44, 5.49 | None |  | 0xecdeb |
| esc_trader_extra_task_restr | -251.56, -19.57, -126.83 | None | active=sr_idle@start; on_actor_inside=%=trader_extra_task% | 0xefa44 |
| camp_fire_0008 | 312.82, 4.06, 118.48 | None |  | 0xf0224 |
| amk_embankment_restrictor | 181.50, 20.20, 183.40 | None |  | 0xf2162 |
| esc_pantera_spawn_restrictor | -234.47, -20.03, -164.84 | None | cfg=scripts\esc\esc_pantera_spawn_restrictor.ltx | 0xf9709 |
| esc_pantera_dead_restrictor | -228.68, -28.75, -222.30 | None | cfg=scripts\esc\esc_pantera_dead_restrictor.ltx | 0xf97ff |
| vse_pantera_umerla_restrictor | -227.99, -28.88, -222.60 | None | cfg=scripts\esc\esc_vse_pantera_umerla_restrictor.ltx | 0xf98f3 |
| restr_sidor_delo | -248.04, -24.64, -134.48 | None | cfg=scripts\volazar\vol_restr\esc\restr_sidor_delo.ltx | 0xfa854 |
| restr_sidor_delo_2 | -248.04, -24.64, -134.48 | None | cfg=scripts\volazar\vol_restr\esc\restr_sidor_delo_2.ltx | 0xfa944 |
| kordon_blokpost_koster_restr | 32.05, 16.25, 664.04 | None |  | 0xfae1a |
| rebyta_smertniki_koster_restrictor | -187.65, -20.22, -161.19 | None |  | 0xfafde |
| restrictor_art_buluz_esc | 12.10, 20.39, 157.07 | 900064 | cfg=scripts\esc\esc_bridge_kill_zone.ltx | 0xfb4ec |
| restrictor_art_buluz_esc_00 | 19.10, 20.29, 157.27 | None | cfg=scripts\esc\esc_bridge_kill_zone.ltx | 0xfb5d6 |
| restrictor_art_buluz_esc_01 | 6.18, 20.43, 156.96 | None | cfg=scripts\esc\esc_bridge_kill_zone.ltx | 0xfb6c3 |
| esc_fabrika_atp_restrictor | 112.95, -7.63, -14.49 | None | cfg=scripts\esc\esc_fabrika_atp_restrictor.ltx | 0xfb7b0 |

## Lua динамические спавны (точная принадлежность game vertex)

| Авторский callback / объект | XYZ | graph/node | Источник |
|---|---|---|---|
| restr_spawn.esc_gg_razvod_sr@648 space_restrictor | 91.01, -0.31, 337.15 | 195/388574 | scripts/restr_spawn.script:648 |
| restr_spawn.esc_klenov_posulka_sr@615 space_restrictor | -160.83, -30.11, -359.22 | 31/88416 | scripts/restr_spawn.script:615 |
| restr_spawn.esc_novisy_moroz_sr@570 space_restrictor | -225.41, -20.24, -147.42 | 47/29122 | scripts/restr_spawn.script:570 |
| restr_spawn.esc_pantera_stop_sms_sr@621 space_restrictor | -133.22, -26.60, -440.72 | 11/117986 | scripts/restr_spawn.script:621 |
| restr_spawn.esc_psi_space2_sr@627 space_restrictor | 109.70, 4.62, 459.68 | 223/411976 | scripts/restr_spawn.script:627 |
| restr_spawn.esc_psi_space_sr@633 space_restrictor | 108.39, 1.69, 457.52 | 223/410296 | scripts/restr_spawn.script:633 |
| restr_spawn.esc_restrictor_arhara_sms_sr@657 space_restrictor | 88.98, -7.54, 305.20 | 190/385782 | scripts/restr_spawn.script:657 |
| restr_spawn.esc_restrictor_pantera_zadan_sr@675 space_restrictor | 60.42, 29.20, 164.26 | 97/358872 | scripts/restr_spawn.script:675 |
| restr_spawn.esc_restrictor_sidor_sms_sr@666 space_restrictor | -249.15, -24.80, -134.54 | 7/10444 | scripts/restr_spawn.script:666 |
| restr_spawn.klenov_posulku_poluchil_sr@609 space_restrictor | -113.72, -7.72, -138.53 | 44/142403 | scripts/restr_spawn.script:609 |
| restr_spawn.kluk_pripyt_derevny_sms_sr@639 space_restrictor | -238.56, -19.90, -141.17 | 47/16819 | scripts/restr_spawn.script:639 |
| restr_spawn.kontrol_fotogr_sr@579 space_restrictor | 230.78, 1.60, 342.02 | 247/519240 | scripts/restr_spawn.script:579 |
| restr_spawn.mesto2_fotografir2_sr@585 space_restrictor | -204.79, -16.96, -156.56 | 53/47823 | scripts/restr_spawn.script:585 |
| restr_spawn.mesto_fotografirovaniy_sr@597 space_restrictor | -204.95, -16.96, -156.82 | 53/47823 | scripts/restr_spawn.script:597 |
| restr_spawn.poslednie_sms_pantera_sr@591 space_restrictor | 82.66, 0.07, 466.70 | 199/377771 | scripts/restr_spawn.script:591 |
| restr_spawn.udalim_esc_fotomuzhik_sr@603 space_restrictor | -212.41, -23.18, -123.40 | 59/41288 | scripts/restr_spawn.script:603 |
| spawn_restrictor.breakup_after_peshera@465 space_restrictor | -210.80, -22.88, -122.18 | 59/42632 | scripts/spawn_restrictor.script:465 |
| spawn_restrictor.dshor_boss_delete_sr@1088 space_restrictor | 144.66, -7.31, 16.88 | 136/449566 | scripts/spawn_restrictor.script:1088 |
| spawn_restrictor.fanat_saper_sr@2068 space_restrictor | -129.37, -25.91, -282.17 | 102/122152 | scripts/spawn_restrictor.script:2068 |
| spawn_restrictor.nychka_britva_spawn_sr1@220 space_restrictor | 350.13, 15.25, -30.44 | 140/589301 | scripts/spawn_restrictor.script:220 |
| spawn_restrictor.nychka_britva_spawn_sr2@1218 space_restrictor | 367.48, 15.05, -37.76 | 0/594078 | scripts/spawn_restrictor.script:1218 |
| spawn_restrictor.nychka_britva_spawn_sr3@1230 space_restrictor | 312.73, 3.86, 118.53 | 143/571665 | scripts/spawn_restrictor.script:1230 |
| spawn_restrictor.pantera_stop_sr@869 space_restrictor | -226.87, -28.39, -220.44 | 40/27745 | scripts/spawn_restrictor.script:869 |
| spawn_restrictor.pda_slom_restrictor@2705 space_restrictor | -71.91, -3.89, -75.41 | 76/199925 | scripts/spawn_restrictor.script:2705 |
| spawn_restrictor.sidor_podval_sr@837 space_restrictor | -249.15, -24.80, -134.54 | 7/10444 | scripts/spawn_restrictor.script:837 |
| spawn_restrictor.vzn12_restr@173 space_restrictor | -255.83, -23.38, -134.32 | 5/7894 | scripts/spawn_restrictor.script:173 |
| ugon_baggi.ugon_baggi_start@6 space_restrictor | -250.39, -19.53, -140.15 | 8/9820 | scripts/akill/ugon_baggi.script:6 |
