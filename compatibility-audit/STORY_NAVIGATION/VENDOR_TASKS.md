# Динамический каталог циклических заданий ОП-2.2

Это отдельный уровень: runtime CCycleTask по числовым секциям vendor+task использует один из XML-шаблонов; не складывать с XML count как число уникальных обязательных сюжетных заданий.

Всего: 2557 непрерывно перечисляемых numeric ID, 98 vendor order. Отдельно 150 legacy определения, 148 в legacy list. Реальная доступность зависит от condlist, prior, статуса, таймеров, NPC. Названия и цели могут создаваться в runtime.

- Source contracts: cycle_task.script:49–123,233,762–807,1086–1088. Reward_random — пул и количество, не фиксированный предмет. Reward_script запускает authored callback; не вызывать напрямую для прохождения.
- В STORY_MAP.html фильтр cycle_task_numeric / legacy_vendor_task. Поиск по шестизначному ID или vendor story number; поля и источник показываются в деталях.
- Машиночитаемые все поля/строки: vendor_task_metadata.json.

## Вендор 000: story 3

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 000000 | eliminate_lager | esc2_dogs_lair ×– | {+esc_serious_talk} | reward_random=8,2; reward_info=info_amk_recipt_pra_grandmother_glassbeards; reward_dialog=trader_beads_1, trader_beads_2, trader_beads_3 | tm_0000 | configs/misc/cycle_task.ltx:157 |
| 000001 | eliminate_lager | val_smart_bloodsucker_lair_2 ×– | {+bar_darklab_document_done} | reward_item=grenade_m61, ammo_7.62x39_k; reward_info=info_amk_recipt_pra_grandmother_glassbeards; reward_dialog=trader_beads_1, trader_beads_2, trader_beads_3 | tm_0000 | configs/misc/cycle_task.ltx:166 |
| 000002 | eliminate_lager | gar_smart_monster_lair6 ×– | {+garbage_meetstalker_done} | reward_random=1,2 | tm_0000 | configs/misc/cycle_task.ltx:175 |
| 000003 | eliminate_lager | gar_bandit_stroyka ×– | {+esc_serious_talk} | reward_item=grenade_m61; reward_random=1,1,8,1 | tm_0000 | configs/misc/cycle_task.ltx:182 |
| 000004 | eliminate_lager | esc2_st_fabric ×– | {+esc_serious_talk} | reward_random=1,1,2,1 | tm_0000 | configs/misc/cycle_task.ltx:190 |
| 000005 | eliminate_lager | agr_u_bandits ×– | {+bar_darklab_document_done} | reward_item=vodka; reward_random=2,2 | tm_0000 | configs/misc/cycle_task.ltx:197 |
| 000006 | eliminate_lager | darkscape_bandit_doroga ×– | {+bar_darklab_document_done} | reward_random=1,1,2,1; reward_info=info_amk_recipt_pra_grandmother_glassbeards; reward_dialog=trader_beads_1, trader_beads_2, trader_beads_3 | tm_0000 | configs/misc/cycle_task.ltx:205 |
| 000007 | eliminate_lager | rosf_monstr16 ×– | {+atp_propusk_shurup_done} | reward_item=scientific_outfit; reward_random=2,1 | tm_0000 | configs/misc/cycle_task.ltx:214 |
| 000008 | eliminate_lager | bloodsuker_mar3 ×– | {+dar_door3_free} | reward_item=stalker_outfit_v3; reward_random=1,2 | tm_0000 | configs/misc/cycle_task.ltx:223 |
| 000009 | defend_lager | val_smart_bandit_3 ×– | {+dar_door3_free} | reward_item=af_fireball; reward_random=0,1 | tm_1000 | configs/misc/cycle_task.ltx:232 |
| 000010 | kill_stalker | stalker_bandit_17 ×– | {+esc_serious_talk} | reward_item=ammo_5.45x39_ap, antirad; reward_random=5,1 | tm_2000 | configs/misc/cycle_task.ltx:240 |
| 000011 | kill_stalker | sim_stalker_general ×– | {+esc_serious_talk} | reward_item=ammo_7.62x51box; reward_random=5,1 | tm_2000 | configs/misc/cycle_task.ltx:247 |
| 000012 | kill_stalker | sim_stalker_novice ×– | {+esc_serious_talk} | reward_item=af_blood, wpn_oc27; reward_random=5,1 | tm_2000 | configs/misc/cycle_task.ltx:254 |
| 000013 | kill_stalker | bar_dolg_respawn_3 ×– | {+esc_serious_talk} | reward_item=ammo_12x70_buck, 2; reward_random=8,1 | tm_2000 | configs/misc/cycle_task.ltx:261 |
| 000014 | kill_stalker | sim_stalker_veteran_gusarov ×– | {+esc_serious_talk} | reward_item=af_ameba_mica | tm_2000 | configs/misc/cycle_task.ltx:269 |
| 000015 | kill_stalker | atp_brigada_respawn_3 ×– | {+esc_serious_talk} | reward_item=repair_item_outfit, repair_item_weapon; reward_random=2,1,8,1 | tm_2000 | configs/misc/cycle_task.ltx:276 |
| 000016 | kill_stalker | rad_soldier_master ×– | {+esc_serious_talk} | reward_item=af_pudd_2; reward_random=1,1 | tm_2000 | configs/misc/cycle_task.ltx:284 |
| 000017 | kill_stalker | ros_bandit_respawn_4 ×– | {+esc_serious_talk} | reward_item=wpn_ak74, ammo_5.45x39_ap, 2 | tm_2000 | configs/misc/cycle_task.ltx:292 |
| 000018 | kill_stalker | ros_killer_respawn_4 ×– | {+esc_serious_talk} | reward_item=wpn_ppsh41_sk2; reward_random=6,1 | tm_2000 | configs/misc/cycle_task.ltx:299 |
| 000019 | kill_stalker | rad_monolith_respawn_1 ×– | {+esc_serious_talk} | reward_item=wpn_ak74m; reward_random=3,1 | tm_2000 | configs/misc/cycle_task.ltx:307 |
| 000020 | monster_part | part_krovosos_jaw ×– | {+esc_serious_talk} | reward_item=ammo_7.62x39_ap; reward_script=bad_day | tm_3000 | configs/misc/cycle_task.ltx:315 |
| 000021 | monster_part | part_psevdodog_tail ×– | {+esc_serious_talk} | reward_item=ammo_12x70_buck | tm_3000 | configs/misc/cycle_task.ltx:322 |
| 000022 | monster_part | part_psevdogigant_hand ×– | {+esc_serious_talk} | reward_item=bomba; reward_random=1,1,5,1 | tm_3000 | configs/misc/cycle_task.ltx:328 |
| 000023 | monster_part | part_burer_hand ×– | {+esc_serious_talk} | reward_random=2,1 | tm_3000 | configs/misc/cycle_task.ltx:336 |
| 000024 | monster_part | part_carlic_hand ×– | {+esc_serious_talk} | reward_random=1,2 | tm_3000 | configs/misc/cycle_task.ltx:343 |
| 000025 | monster_part | part_stinger_sting ×3 | {+esc_serious_talk} | reward_item=bomba_small, 2 | tm_3000 | configs/misc/cycle_task.ltx:350 |
| 000026 | monster_part | part_spleen_rat ×10 | {+esc_serious_talk} | reward_item=wpn_addon_sil_9_p; reward_random=1,1,4,1 | tm_3000 | configs/misc/cycle_task.ltx:358 |
| 000027 | artefact | af_medusa ×– | {+esc_serious_talk} | reward_item=ammo_9x19_fmj, 2, bandage, 5 | tm_4000 | configs/misc/cycle_task.ltx:367 |
| 000028 | artefact | af_cristall_flower ×– | {+esc_serious_talk} | reward_item=wpn_mp40, vodka; reward_random=5,1 | tm_4000 | configs/misc/cycle_task.ltx:373 |
| 000029 | artefact | af_night_star ×– | {+esc_serious_talk} | reward_item=ammo_7.62x39_k, 2 | tm_4000 | configs/misc/cycle_task.ltx:380 |
| 000030 | artefact | af_mincer_meat ×– | {+esc_serious_talk} | reward_item=medkit_army, 2 | tm_4000 | configs/misc/cycle_task.ltx:386 |
| 000031 | artefact | af_electra_flash ×– | {+esc_serious_talk} | reward_item=wpn_addon_sil_apb; reward_random=1,1,8,1 | tm_4000 | configs/misc/cycle_task.ltx:392 |
| 000032 | artefact | af_rusty_thorn ×– | {+esc_serious_talk} | reward_item=bomba_big; reward_random=8,1 | tm_4000 | configs/misc/cycle_task.ltx:400 |
| 000033 | artefact | af_spirit_2 ×– | {+esc_serious_talk} | reward_item=suvorotka; reward_random=4,1,6,1 | tm_4000 | configs/misc/cycle_task.ltx:408 |
| 000034 | artefact | mutant_tarakan2_cocoon ×– | {+esc_serious_talk} | reward_item=ammo_7.92x57_ap | tm_4000 | configs/misc/cycle_task.ltx:416 |
| 000035 | artefact | af_dik_2 ×– | {+esc_serious_talk} | reward_item=antirad, drug_booster; reward_random=4,2 | tm_4000 | configs/misc/cycle_task.ltx:423 |
| 000036 | artefact | af_ameba_slug ×– | {+esc_serious_talk} | reward_random=1,2 | tm_4000 | configs/misc/cycle_task.ltx:431 |
| 000037 | artefact | af_kol_2 ×– | {+esc_serious_talk} | reward_item=ammo_20x76_buck; reward_random=2,1 | tm_4000 | configs/misc/cycle_task.ltx:438 |
| 000038 | artefact | af_babka_4 ×– | {+esc_serious_talk} | reward_item=wpn_aa12, ammo_12x70_kart, 2; reward_treasure=true | tm_4000 | configs/misc/cycle_task.ltx:446 |
| 000039 | artefact | af_pudd_4 ×– | {+esc_serious_talk} | reward_item=wpn_mg42; reward_treasure=true | tm_4000 | configs/misc/cycle_task.ltx:454 |
| 000040 | artefact | af_cry_2 ×– | {+esc_serious_talk} | reward_item=ammo_7.62x54_izomorf; reward_random=8,2 | tm_4000 | configs/misc/cycle_task.ltx:462 |
| 000041 | artefact | af_electro_crystal_thorn ×– | {+esc_serious_talk} | reward_item=wpn_rg-6; reward_random=6,1,7,1 | tm_4000 | configs/misc/cycle_task.ltx:470 |
| 000042 | find_item | wpn_abakan ×– | {+esc_serious_talk} | reward_random=2,2 | tm_5000 | configs/misc/cycle_task.ltx:478 |
| 000043 | find_item | volkodav_pda ×– | {+info_artmod_fireball_buzz} | reward_item=wpn_kiparis, ammo_9x18_pmm, 2 | tm_5000 | configs/misc/cycle_task.ltx:484 |
| 000044 | find_item | military_outfit ×– | {+esc_serious_talk} | reward_item=ammo_20x76_buck; reward_random=5,1,8,1 | tm_5000 | configs/misc/cycle_task.ltx:491 |
| 000045 | find_item | bread_a ×10 | {+esc_serious_talk} | reward_item=ammo_12x70_buck; reward_random=8,2 | tm_5000 | configs/misc/cycle_task.ltx:499 |
| 000046 | find_item | wpn_addon_grenade_launcher_m203 ×5 | {+esc_serious_talk} | reward_item=grenade_flash, ammo_12x70_kart | tm_5000 | configs/misc/cycle_task.ltx:508 |
| 000047 | find_item | monolit_exoskeleton ×– | {+esc_serious_talk} | reward_item=ammo_12x70_kart; reward_random=2,1,5,1 | tm_5000 | configs/misc/cycle_task.ltx:516 |
| 000048 | chain | part_frog_leg ×50 | {+sidor_chip} | reward_random=1,2,8,3; reward_money=10000 | tm_6000 | configs/misc/cycle_task.ltx:525 |
| 000049 | chain | part_psevdodog_tail ×40 | {+sidor_chip} | reward_random=1,2,8,3; reward_money=10000 | tm_6000 | configs/misc/cycle_task.ltx:535 |
| 000050 | chain | part_chimera_kogot ×40 | {+sidor_chip} | reward_random=1,3,4,2; reward_money=10000 | tm_6000 | configs/misc/cycle_task.ltx:545 |
| 000051 | chain | part_zombie_hand ×40 | {+sidor_chip} | reward_random=1,3,4,2; reward_money=10000 | tm_6000 | configs/misc/cycle_task.ltx:555 |
| 000052 | chain | part_tail_cat ×40 | {+sidor_chip} | reward_random=1,3,8,3; reward_money=10000 | tm_6000 | configs/misc/cycle_task.ltx:565 |
| 000053 | chain | part_fracture_hand ×40 | {+sidor_chip} | reward_random=1,3,2,2; reward_money=10000 | tm_6000 | configs/misc/cycle_task.ltx:575 |
| 000054 | chain | part_spider_gland ×40 | {+sidor_chip} | reward_random=1,3,4,2; reward_money=10000 | tm_6000 | configs/misc/cycle_task.ltx:585 |
| 000055 | chain | part_carlic_hand ×40 | {+sidor_chip} | reward_random=1,3,4,2; reward_money=10000 | tm_6000 | configs/misc/cycle_task.ltx:595 |
| 000056 | chain | part_burer_hand ×30 | {+sidor_chip} | reward_random=2,3,3,1; reward_money=10000 | tm_6000 | configs/misc/cycle_task.ltx:605 |
| 000057 | chain | part_hand_kontroler ×30 | {+sidor_chip} | reward_random=2,3,3,1; reward_money=10000 | tm_6000 | configs/misc/cycle_task.ltx:615 |
| 000058 | chain | part_snork_leg ×30 | {+sidor_chip} | reward_random=2,3,3,1; reward_money=10000 | tm_6000 | configs/misc/cycle_task.ltx:625 |
| 000059 | chain | part_krovosos_jaw ×30 | {+sidor_chip} | reward_random=2,3,3,1; reward_money=10000 | tm_6000 | configs/misc/cycle_task.ltx:635 |
| 000060 | chain | part_winger_liver ×30 | {+sidor_chip} | reward_random=2,3,3,1; reward_money=10000 | tm_6000 | configs/misc/cycle_task.ltx:645 |
| 000061 | chain | part_fang_wolf ×30 | {+sidor_chip} | reward_random=2,3,3,1; reward_money=10000 | tm_6000 | configs/misc/cycle_task.ltx:655 |
| 000062 | chain | part_rotan_heart ×30 | {+sidor_chip} | reward_random=2,3,3,1; reward_money=10000 | tm_6000 | configs/misc/cycle_task.ltx:665 |
| 000063 | chain | part_stinger_sting ×30 | {+sidor_chip} | reward_random=2,3,3,1; reward_money=10000 | tm_6000 | configs/misc/cycle_task.ltx:675 |
| 000064 | chain | part_tarakan ×30 | {+sidor_chip} | reward_random=2,3,4,1; reward_money=9000 | tm_6000 | configs/misc/cycle_task.ltx:685 |
| 000065 | chain | part_tarakan_strong ×30 | {+sidor_chip} | reward_random=2,3,4,1; reward_money=9000 | tm_6000 | configs/misc/cycle_task.ltx:695 |
| 000066 | chain | part_poltergeist_glas ×25 | {+sidor_chip} | reward_random=3,1,4,2; reward_money=9000 | tm_6000 | configs/misc/cycle_task.ltx:705 |
| 000067 | chain | mutant_crow ×25 | {+sidor_chip} | reward_random=1,5; reward_money=9000 | tm_6000 | configs/misc/cycle_task.ltx:715 |
| 000068 | chain | part_zombie_teeth ×20 | {+sidor_chip} | reward_random=4,3,6,1; reward_money=8000 | tm_6000 | configs/misc/cycle_task.ltx:725 |
| 000069 | chain | part_nosales_tongue ×20 | {+sidor_chip} | reward_random=4,3,6,1; reward_money=8000 | tm_6000 | configs/misc/cycle_task.ltx:735 |
| 000070 | chain | part_vypolzen_hrebet ×20 | {+sidor_chip} | reward_random=4,3,6,1; reward_money=8000 | tm_6000 | configs/misc/cycle_task.ltx:745 |
| 000071 | chain | part_psevdogigant_hand ×20 | {+sidor_chip} | reward_random=4,2,6,3; reward_money=8000 | tm_6000 | configs/misc/cycle_task.ltx:755 |
| 000072 | chain | part_digitis_biblio ×15 | {+sidor_chip} | reward_random=3,3,4,2; reward_money=10000 | tm_6000 | configs/misc/cycle_task.ltx:765 |
| 000073 | chain | part_bear_paw ×15 | {+sidor_chip} | reward_random=3,2,4,2; reward_money=8000 | tm_6000 | configs/misc/cycle_task.ltx:775 |
| 000074 | chain | part_zanoza_leg ×10 | {+sidor_chip} | reward_random=3,2,6,2; reward_money=9000 | tm_6000 | configs/misc/cycle_task.ltx:785 |
| 000075 | chain | part_raptor_kogot ×10 | {+sidor_chip} | reward_random=3,2,4,1; reward_money=10000 | tm_6000 | configs/misc/cycle_task.ltx:795 |
| 000076 | chain | part_deathclaw_antler ×10 | {+sidor_chip} | reward_random=3,2,4,1; reward_money=10000 | tm_6000 | configs/misc/cycle_task.ltx:805 |
| 000077 | chain | part_parazit ×10 | {+sidor_chip} | reward_random=3,3; reward_money=10000 | tm_6000 | configs/misc/cycle_task.ltx:815 |
| 000078 | chain | part_biomassa_growth ×10 | {+sidor_chip} | reward_random=3,3; reward_money=10000 | tm_6000 | configs/misc/cycle_task.ltx:825 |
| 000079 | chain | part_gnomius ×8 | {+sidor_chip} | reward_random=4,3; reward_money=6000 | tm_6000 | configs/misc/cycle_task.ltx:835 |
| 000080 | chain | bezoar ×5 | {+sidor_chip} | reward_random=4,3; reward_money=5000 | tm_6000 | configs/misc/cycle_task.ltx:845 |
| 000081 | chain | part_krovosos_red_jaw ×5 | {+sidor_chip} | reward_random=3,2; reward_money=5000 | tm_6000 | configs/misc/cycle_task.ltx:855 |
| 000082 | chain | part_burer_red_hand ×5 | {+sidor_chip} | reward_random=4,3; reward_money=5000 | tm_6000 | configs/misc/cycle_task.ltx:865 |
| 000083 | chain | mozg ×5 | {+sidor_chip} | reward_random=3,3; reward_money=10000 | tm_6000 | configs/misc/cycle_task.ltx:875 |
| 000084 | chain | spleen_rat_plague ×5 | {+sidor_chip} | reward_random=3,4; reward_money=15000 | tm_6000 | configs/misc/cycle_task.ltx:885 |
| 000085 | chain | part_plague_hand ×5 | {+sidor_chip} | reward_random=3,4; reward_money=20000 | tm_6000 | configs/misc/cycle_task.ltx:895 |
| 000086 | chain | mushroom ×30 | {+sidor_chip} | reward_random=6,3; reward_money=5000 | tm_6000 | configs/misc/cycle_task.ltx:905 |
| 000087 | chain | bread_a ×30 | {+sidor_chip} | reward_item=cube_chip, arhara_obman9, wpn_binoc_m1, nv_bast, wpn_hand_bat, af_klever; reward_info=acv_forwarder | tm_6000 | configs/misc/cycle_task.ltx:915 |

## Вендор 001: story 500

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 001000 | eliminate_lager | gar_smart_bandit ×– | – | reward_item=wpn_k98, ammo_7.92x57_fmj, 2 | tm_0001 | configs/misc/cycle_task.ltx:929 |
| 001001 | eliminate_lager | ros_smart_killers1 ×– | {+bar_darklab_document_done} | reward_random=1,2 | tm_0001 | configs/misc/cycle_task.ltx:934 |
| 001002 | eliminate_lager | ros_smart_stalker2 ×– | {+bar_darklab_document_done} | reward_random=1,1,2,1 | tm_0001 | configs/misc/cycle_task.ltx:940 |
| 001003 | eliminate_lager | ros_smart_monster1 ×– | {+bar_darklab_document_done} | reward_random=5,1,8,2 | tm_0001 | configs/misc/cycle_task.ltx:946 |
| 001004 | eliminate_lager | agr2_bandit_st ×– | {+bar_darklab_document_done} | reward_random=2,1,4,1 | tm_0001 | configs/misc/cycle_task.ltx:954 |
| 001005 | eliminate_lager | val_snork_lair_1 ×– | {+bar_darklab_document_done} | reward_item=ammo_7.62x51_ap; reward_random=1,1 | tm_0001 | configs/misc/cycle_task.ltx:961 |
| 001006 | eliminate_lager | forg_boar ×– | {+lukash_ugroza_done} | reward_random=4,1,6,1; reward_money=3000 | tm_0001 | configs/misc/cycle_task.ltx:970 |
| 001007 | eliminate_lager | pri_mono_dk ×– | {+bar_deactivate_radar_done} | reward_item=wpn_ak107; reward_random=2,1,7,1 | tm_0001 | configs/misc/cycle_task.ltx:979 |
| 001008 | defend_lager | gar_smart_garage ×– | – | reward_item=wpn_addon_sil_762_ar; reward_random=1,1,5,1 | tm_1001 | configs/misc/cycle_task.ltx:987 |
| 001009 | defend_lager | agr2_st_factory ×– | – | reward_random=0,1,6,1 | tm_1001 | configs/misc/cycle_task.ltx:994 |
| 001010 | kill_stalker | sim_stalker_veteran ×– | – | reward_item=wpn_l85; reward_money=3000 | tm_2001 | configs/misc/cycle_task.ltx:1001 |
| 001011 | kill_stalker | rad_monolit_master ×– | – | reward_item=medkit_army; reward_random=3,1 | tm_2001 | configs/misc/cycle_task.ltx:1007 |
| 001012 | kill_stalker | sim_stalker_general_upir ×– | – | reward_item=ammo_20x76_buck, antirad | tm_2001 | configs/misc/cycle_task.ltx:1013 |
| 001013 | kill_stalker | sim_stalker_veteran_vorobey ×– | – | reward_item=wpn_binoc, conserva, 10; reward_random=5,1 | tm_2001 | configs/misc/cycle_task.ltx:1018 |
| 001014 | kill_stalker | pri_respawn_military ×– | {+bar_deactivate_radar_done} | reward_random=2,1,6,1 | tm_2001 | configs/misc/cycle_task.ltx:1025 |
| 001015 | kill_stalker | yan_zombied_respawn_3 ×– | – | reward_random=1,1,8,2 | tm_2001 | configs/misc/cycle_task.ltx:1032 |
| 001016 | kill_stalker | gar_bandit_leader ×– | – | reward_item=ammo_40sw_ap, 2; reward_random=4,1 | tm_2001 | configs/misc/cycle_task.ltx:1038 |
| 001017 | kill_stalker | stalker_bandit_16 ×– | – | reward_item=ammo_410_buck, 2; reward_random=5,1 | tm_2001 | configs/misc/cycle_task.ltx:1045 |
| 001018 | monster_part | part_flesh_eye ×– | – | reward_random=5,1 | tm_3001 | configs/misc/cycle_task.ltx:1052 |
| 001019 | monster_part | part_boar_leg ×– | – | reward_random=1,1 | tm_3001 | configs/misc/cycle_task.ltx:1057 |
| 001020 | monster_part | part_tail_cat ×2 | – | reward_item=antirad; reward_random=1,1 | tm_3001 | configs/misc/cycle_task.ltx:1062 |
| 001021 | monster_part | part_face_tushkano ×2 | – | reward_random=1,1 | tm_3001 | configs/misc/cycle_task.ltx:1069 |
| 001022 | monster_part | mutant_crow ×3 | – | reward_item=bomba_big; reward_random=1,1 | tm_3001 | configs/misc/cycle_task.ltx:1076 |
| 001023 | monster_part | part_psevdogigant_hand ×2 | – | reward_item=bomba_mina_n; reward_random=1,2 | tm_3001 | configs/misc/cycle_task.ltx:1084 |
| 001024 | monster_part | mozg ×– | – | reward_money=15000 | tm_3001 | configs/misc/cycle_task.ltx:1092 |
| 001025 | monster_part | part_fracture_hand ×2 | – | reward_item=drug_booster; reward_random=8,2 | tm_3001 | configs/misc/cycle_task.ltx:1098 |
| 001026 | monster_part | part_raptor_kogot ×– | – | reward_random=3,1 | tm_3001 | configs/misc/cycle_task.ltx:1106 |
| 001027 | artefact | af_mincer_meat ×– | – | reward_item=ammo_20x76_buck | tm_4001 | configs/misc/cycle_task.ltx:1112 |
| 001028 | artefact | af_rusty_kristall ×– | – | reward_item=wpn_addon_scope; reward_random=8,2 | tm_4001 | configs/misc/cycle_task.ltx:1117 |
| 001029 | artefact | af_night_star ×– | – | reward_item=ammo_7.62x51_ap, 2 | tm_4001 | configs/misc/cycle_task.ltx:1123 |
| 001030 | artefact | af_electra_flash ×– | – | reward_random=1,1,8,1 | tm_4001 | configs/misc/cycle_task.ltx:1128 |
| 001031 | artefact | af_gold_fish ×– | – | reward_item=wpn_addon_sil_556_ar; reward_random=2,1 | tm_4001 | configs/misc/cycle_task.ltx:1134 |
| 001032 | artefact | af_dummy_spring ×– | – | reward_item=wpn_p38; reward_random=1,2 | tm_4001 | configs/misc/cycle_task.ltx:1141 |
| 001033 | artefact | af_ameba_mica ×– | – | reward_item=bomba, 2; reward_random=1,1 | tm_4001 | configs/misc/cycle_task.ltx:1148 |
| 001034 | artefact | mutant_psydog_cocoon ×– | – | reward_item=ammo_20x85, 2; reward_random=2,1,4,1 | tm_4001 | configs/misc/cycle_task.ltx:1155 |
| 001035 | artefact | af_dummy_battery_red ×– | – | reward_item=ammo_12x70_buck, 2; reward_random=6,1 | tm_4001 | configs/misc/cycle_task.ltx:1162 |
| 001036 | artefact | af_armor_2 ×– | – | reward_item=wpn_addon_scope_ar15; reward_random=4,2 | tm_4001 | configs/misc/cycle_task.ltx:1169 |
| 001037 | artefact | af_dik_4 ×– | – | reward_item=nv_good | tm_4001 | configs/misc/cycle_task.ltx:1176 |
| 001038 | find_item | amk_ballon ×– | – | reward_item=repair_item_weapon, 2, repair_item_outfit, 2 | tm_5001 | configs/misc/cycle_task.ltx:1182 |
| 001039 | find_item | garbage_pda ×– | – | reward_item=wpn_luger_kurtz, wpn_stg44 | tm_5001 | configs/misc/cycle_task.ltx:1187 |
| 001040 | find_item | wpn_l85_m1 ×– | – | reward_item=drug_booster; reward_random=2,2,4,1 | tm_5001 | configs/misc/cycle_task.ltx:1193 |
| 001041 | find_item | wpn_ak103 ×– | – | reward_item=ammo_12x70_kart, 2; reward_random=5,1 | tm_5001 | configs/misc/cycle_task.ltx:1200 |
| 001042 | find_item | bandit_master_outfit_m1 ×– | – | reward_item=science_teleport | tm_5001 | configs/misc/cycle_task.ltx:1207 |
| 001043 | find_item | exo_outfit ×– | – | reward_item=ammo_20x76_buck; reward_random=5,1 | tm_5001 | configs/misc/cycle_task.ltx:1213 |
| 001044 | find_item | outfit_soldier_m1 ×2 | – | reward_item=antirad; reward_random=8,2 | tm_5001 | configs/misc/cycle_task.ltx:1221 |
| 001045 | find_item | wpn_ak74_m2 ×– | – | reward_random=3,2 | tm_5001 | configs/misc/cycle_task.ltx:1230 |
| 001046 | chain | flaska ×200 | {+sidor_chip} | reward_random=1,3,8,3; reward_money=10000 | tm_6001 | configs/misc/cycle_task.ltx:1237 |
| 001047 | chain | beer_a ×200 | {+sidor_chip} | reward_random=1,3,8,3; reward_money=11000 | tm_6001 | configs/misc/cycle_task.ltx:1247 |
| 001048 | chain | sweetness ×200 | {+sidor_chip} | reward_random=1,5,6,1; reward_money=12000 | tm_6001 | configs/misc/cycle_task.ltx:1257 |
| 001049 | chain | cigara ×200 | {+sidor_chip} | reward_random=5,5,6,1; reward_money=13000 | tm_6001 | configs/misc/cycle_task.ltx:1267 |
| 001050 | chain | bread ×200 | {+sidor_chip} | reward_random=2,4; reward_money=14000 | tm_6001 | configs/misc/cycle_task.ltx:1277 |
| 001051 | chain | kolbasa ×200 | {+sidor_chip} | reward_random=2,4; reward_money=15000 | tm_6001 | configs/misc/cycle_task.ltx:1287 |
| 001052 | chain | energy_drink ×200 | {+sidor_chip} | reward_random=2,4; reward_money=16000 | tm_6001 | configs/misc/cycle_task.ltx:1297 |
| 001053 | chain | sigaret ×200 | {+sidor_chip} | reward_random=4,5; reward_money=18000 | tm_6001 | configs/misc/cycle_task.ltx:1307 |
| 001054 | chain | vodka ×200 | {+sidor_chip} | reward_item=cube_chip, arhara_obman7, wpn_crowbar, wpn_mp153pract, ammo_zhekan_izomorf, 5; reward_info=acv_supplier | tm_6001 | configs/misc/cycle_task.ltx:1317 |

## Вендор 002: story 902

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 002000 | eliminate_lager | yantar2_snork_small4 ×– | {+yan_kill_brain_done} | reward_item=medkit_scientic; reward_random=2,1 | tm_0002 | configs/misc/cycle_task.ltx:1331 |
| 002001 | eliminate_lager | ros_smart_monster2 ×– | {+yan_kill_brain_done} | reward_item=medkit_scientic, suvorotka; reward_random=1,2 | tm_0002 | configs/misc/cycle_task.ltx:1339 |
| 002002 | eliminate_lager | yan_st_zombie2 ×– | {+yan_kill_brain_done} | reward_item=medkit, antirad; reward_random=8,2 | tm_0002 | configs/misc/cycle_task.ltx:1347 |
| 002003 | eliminate_lager | ros_smart_monster6 ×– | {+yan_kill_brain_done} | reward_item=medkit_scientic; reward_random=1,1,8,1 | tm_0002 | configs/misc/cycle_task.ltx:1355 |
| 002004 | eliminate_lager | darkscape_tushkano ×– | {+yan_kill_brain_done} | reward_item=antizombie; reward_random=5,1,6,1 | tm_0002 | configs/misc/cycle_task.ltx:1364 |
| 002005 | eliminate_lager | yantar2_snork_small3 ×– | {+yan_kill_brain_done} | reward_item=antirad; reward_random=1,2,5,1 | tm_0002 | configs/misc/cycle_task.ltx:1373 |
| 002006 | eliminate_lager | x162_st_snork ×– | {+yan_kill_brain_done} | reward_item=ammo_m209, 5; reward_random=2,1 | tm_0002 | configs/misc/cycle_task.ltx:1382 |
| 002007 | eliminate_lager | yan_izlom_exkavator ×– | {+yan_kill_brain_done} | reward_item=ammo_12x70_kart; reward_random=2,1,5,1 | tm_0002 | configs/misc/cycle_task.ltx:1391 |
| 002008 | eliminate_lager | labi_grizuny_niz ×– | {+yan_kill_brain_done} | reward_item=drug_booster, wpn_peceneg; reward_money=10000; reward_treasure=true | tm_0002 | configs/misc/cycle_task.ltx:1400 |
| 002009 | eliminate_lager | agr2_pseudodog_nest3 ×– | {+yan_kill_brain_done} | reward_item=suvorotka; reward_random=1,1,5,1 | tm_0002 | configs/misc/cycle_task.ltx:1410 |
| 002010 | eliminate_lager | rosf_swamp_zombied ×– | {+atp_propusk_shurup_done} | reward_item=drug_booster, ammo_12x70_kart, 2; reward_random=2,1 | tm_0002 | configs/misc/cycle_task.ltx:1419 |
| 002011 | eliminate_lager | forg_zombied_lager ×– | {+lukash_ugroza_done} | reward_item=scientific_lastday_outfit; reward_treasure=true | tm_0002 | configs/misc/cycle_task.ltx:1428 |
| 002012 | eliminate_lager | aes2_fenir_chimera ×– | {+sar_monolith_destroy} | reward_item=af_teleport, protection_outfit; reward_random=2,1,3,1 | tm_0002 | configs/misc/cycle_task.ltx:1437 |
| 002013 | eliminate_lager | sar_lestnica_tushkano ×– | – | reward_item=af_life_heart; reward_random=3,1 | tm_0002 | configs/misc/cycle_task.ltx:1446 |
| 002014 | eliminate_lager | aes1_fire_machine_bloodsucker1 ×– | {+sar_monolith_destroy} | reward_item=wpn_knife_m, antizombie; reward_random=3,1 | tm_0002 | configs/misc/cycle_task.ltx:1455 |
| 002015 | eliminate_lager | dam_perekrestok_tushkano ×– | {+adr_shkatulka_dost_start} | reward_item=science_teleport3, 2; reward_random=2,1,3,1 | tm_0002 | configs/misc/cycle_task.ltx:1464 |
| 002016 | eliminate_lager | bum_tushkano ×– | {+sar_monolith_destroy} | reward_item=af_teleport, ammo_8.6x70_ap; reward_random=2,1,6,1 | tm_0002 | configs/misc/cycle_task.ltx:1473 |
| 002017 | monster_part | part_snork_leg ×– | {+yan_kill_brain_done} | reward_random=1,1; reward_info=info_amk_recipt_tears_electra | tm_3002 | configs/misc/cycle_task.ltx:1482 |
| 002018 | monster_part | part_flesh_eye ×– | {+yan_kill_brain_done} | reward_random=5,1 | tm_3002 | configs/misc/cycle_task.ltx:1489 |
| 002019 | monster_part | part_boar_leg ×2 | {+yan_kill_brain_done} | reward_item=ammo_kumul_82, 3 | tm_3002 | configs/misc/cycle_task.ltx:1495 |
| 002020 | monster_part | part_psevdodog_tail ×– | {+yan_kill_brain_done} | reward_random=1,1 | tm_3002 | configs/misc/cycle_task.ltx:1502 |
| 002021 | monster_part | part_krovosos_jaw ×– | {+yan_kill_brain_done} | reward_item=ammo_12x70_buck | tm_3002 | configs/misc/cycle_task.ltx:1509 |
| 002022 | monster_part | part_hand_kontroler ×– | {+yan_kill_brain_done} | reward_item=ammo_12x70_kart | tm_3002 | configs/misc/cycle_task.ltx:1516 |
| 002023 | monster_part | part_carlic_hand ×2 | {+yan_kill_brain_done} | reward_item=drug_booster; reward_random=5,1,8,1 | tm_3002 | configs/misc/cycle_task.ltx:1523 |
| 002024 | monster_part | part_vypolzen_hrebet ×2 | {+yan_kill_brain_done} | reward_item=arc_art_box_8basic | tm_3002 | configs/misc/cycle_task.ltx:1532 |
| 002025 | monster_part | part_bear_paw ×– | {+yan_kill_brain_done} | reward_item=art_acumm, 2; reward_random=2,1 | tm_3002 | configs/misc/cycle_task.ltx:1540 |
| 002026 | monster_part | part_rotan_heart ×2 | {+yan_kill_brain_done} | reward_item=amk_metka, antirad; reward_random=6,1 | tm_3002 | configs/misc/cycle_task.ltx:1548 |
| 002027 | monster_part | part_zombie_teeth ×– | {+yan_kill_brain_done} | reward_item=suvorotka | tm_3002 | configs/misc/cycle_task.ltx:1557 |
| 002028 | monster_part | part_spider_gland ×3 | {+yan_kill_brain_done} | reward_item=art_acumm, 2; reward_random=2,1 | tm_3002 | configs/misc/cycle_task.ltx:1564 |
| 002029 | monster_part | part_raptor_kogot ×– | {+yan_kill_brain_done} | reward_item=suvorotka, detonator; reward_random=4,1 | tm_3002 | configs/misc/cycle_task.ltx:1573 |
| 002030 | monster_part | part_zanoza_leg ×– | {+yan_kill_brain_done} | reward_random=3,1 | tm_3002 | configs/misc/cycle_task.ltx:1581 |
| 002031 | monster_part | part_fang_wolf ×2 | {+yan_kill_brain_done} | reward_random=2,1 | tm_3002 | configs/misc/cycle_task.ltx:1588 |
| 002032 | monster_part | part_rudiment_big ×– | {+yan_kill_brain_done} | reward_item=suvorotka, 5 | tm_3002 | configs/misc/cycle_task.ltx:1596 |
| 002033 | monster_part | part_burer_red_hand ×– | {+yan_kill_brain_done} | reward_item=arc_art_box_1basic | tm_3002 | configs/misc/cycle_task.ltx:1603 |
| 002034 | monster_part | part_digitis_biblio ×– | {+yan_kill_brain_done} | reward_item=akkumulytor | tm_3002 | configs/misc/cycle_task.ltx:1610 |
| 002035 | monster_part | part_deathclaw_antler ×– | {+yan_kill_brain_done} | reward_item=arc_art_box_basic; reward_random=6,1 | tm_3002 | configs/misc/cycle_task.ltx:1617 |
| 002036 | monster_part | part_krovosos_red_jaw ×– | {+yan_kill_brain_done} | reward_item=wpn_knife_m | tm_3002 | configs/misc/cycle_task.ltx:1625 |
| 002037 | monster_part | part_plague_hand ×– | {+yan_kill_brain_done} | reward_item=antizombie; reward_treasure=true | tm_3002 | configs/misc/cycle_task.ltx:1632 |
| 002038 | monster_part | bezoar ×– | {+yan_kill_brain_done} | reward_item=art_acumm, 10 | tm_3002 | configs/misc/cycle_task.ltx:1640 |
| 002039 | monster_part | mozg ×– | {+yan_kill_brain_done} | reward_item=science_teleport3; reward_treasure=true | tm_3002 | configs/misc/cycle_task.ltx:1647 |
| 002040 | monster_part | part_parazit ×2 | {+yan_kill_brain_done} | reward_item=suvorotka; reward_treasure=true | tm_3002 | configs/misc/cycle_task.ltx:1655 |
| 002041 | artefact | af_fireball ×– | {+yan_kill_brain_done} | reward_random=8,2 | tm_4002 | configs/misc/cycle_task.ltx:1664 |
| 002042 | artefact | af_gravi ×– | {+yan_kill_brain_done} | reward_item=ammo_410_buck, antirad | tm_4002 | configs/misc/cycle_task.ltx:1670 |
| 002043 | artefact | af_medusa ×– | {+yan_kill_brain_done} | reward_item=antirad; reward_random=8,1 | tm_4002 | configs/misc/cycle_task.ltx:1676 |
| 002044 | artefact | af_electra_moonlight ×– | {+yan_kill_brain_done} | reward_item=suvorotka; reward_random=2,1 | tm_4002 | configs/misc/cycle_task.ltx:1683 |
| 002045 | artefact | af_rusty_sea-urchin ×– | {+yan_kill_brain_done} | reward_item=art_acumm, 2; reward_random=2,1 | tm_4002 | configs/misc/cycle_task.ltx:1691 |
| 002046 | artefact | af_caterpillar ×– | {+yan_kill_brain_done} | reward_treasure=true | tm_4002 | configs/misc/cycle_task.ltx:1699 |
| 002047 | artefact | af_power ×– | {+yan_kill_brain_done} | reward_item=detector_advances, wpn_mossberg590; reward_treasure=true | tm_4002 | configs/misc/cycle_task.ltx:1706 |
| 002048 | artefact | af_cry_1 ×– | {+yan_kill_brain_done} | reward_item=suvorotka; reward_random=1,2 | tm_4002 | configs/misc/cycle_task.ltx:1714 |
| 002049 | artefact | af_arhara_globus ×– | {+yan_kill_brain_done} | reward_item=arc_art_box_basic; reward_random=2,1 | tm_4002 | configs/misc/cycle_task.ltx:1722 |
| 002050 | artefact | af_gold_mincer_meat ×– | {+yan_kill_brain_done} | reward_item=det_artefact_indy; reward_random=3,1 | tm_4002 | configs/misc/cycle_task.ltx:1730 |
| 002051 | artefact | af_power_1 ×– | {+yan_kill_brain_done} | reward_item=seva_scient_outfit, detector_elite; reward_treasure=true | tm_4002 | configs/misc/cycle_task.ltx:1738 |
| 002052 | artefact | mutant_rat_cocoon ×– | {+yan_kill_brain_done} | reward_treasure=true | tm_4002 | configs/misc/cycle_task.ltx:1746 |
| 002053 | artefact | af_kol_4 ×– | {+yan_kill_brain_done} | reward_item=ammo_12.7x108r; reward_treasure=true | tm_4002 | configs/misc/cycle_task.ltx:1753 |
| 002054 | artefact | af_electro_crystal_thorn ×– | {+yan_kill_brain_done} | reward_item=ammo_23x76_shrap, akkumulytor | tm_4002 | configs/misc/cycle_task.ltx:1761 |
| 002055 | artefact | af_armor_4 ×– | {+yan_kill_brain_done} | reward_item=monolit_black_outfit_plus, suvorotka, 2; reward_random=3,1,6,1 | tm_4002 | configs/misc/cycle_task.ltx:1768 |
| 002056 | find_item | outfit_stalker_m1 ×– | {+yan_kill_brain_done} | reward_item=protection_outfit, wpn_walther_m1, medkit_scientic, art_acumm, 2; reward_info=info_amk_recipt_tears_chimaera, emb4; reward_dialog=ecolog_prizrak_outfit_reward_1 | tm_5002 | configs/misc/cycle_task.ltx:1776 |
| 002057 | chain | caps_ameba ×3 | {+sidor_chip} | reward_item=akkumulytor, art_acumm, antirad | tm_6002 | configs/misc/cycle_task.ltx:1785 |
| 002058 | chain | caps_gravi ×3 | {+sidor_chip +yan_kill_brain_done} | reward_item=akkumulytor, art_acumm, medkit_scientic | tm_6002 | configs/misc/cycle_task.ltx:1794 |
| 002059 | chain | caps_mincer ×3 | {+sidor_chip +yan_kill_brain_done} | reward_item=akkumulytor, art_acumm, suvorotka | tm_6002 | configs/misc/cycle_task.ltx:1803 |
| 002060 | chain | caps_mosquito_bald ×3 | {+sidor_chip +yan_kill_brain_done} | reward_item=akkumulytor, medkit_scientic, suvorotka | tm_6002 | configs/misc/cycle_task.ltx:1812 |
| 002061 | chain | caps_zharka ×3 | {+sidor_chip +yan_kill_brain_done} | reward_item=akkumulytor, suvorotka, art_acumm | tm_6002 | configs/misc/cycle_task.ltx:1821 |
| 002062 | chain | caps_ice ×3 | {+sidor_chip +yan_kill_brain_done} | reward_item=akkumulytor, antizombie, art_acumm | tm_6002 | configs/misc/cycle_task.ltx:1830 |
| 002063 | chain | caps_electra ×3 | {+sidor_chip +yan_kill_brain_done} | reward_item=akkumulytor, antizombie, art_acumm | tm_6002 | configs/misc/cycle_task.ltx:1839 |
| 002064 | chain | mutant_tarakan_cocoon ×3 | {+sidor_chip +yan_kill_brain_done} | reward_item=art_acumm, ammo_410_dart, 2; reward_money=5000 | tm_6002 | configs/misc/cycle_task.ltx:1848 |
| 002065 | chain | mutant_tarakan2_cocoon ×3 | {+sidor_chip +yan_kill_brain_done} | reward_item=art_acumm, ammo_410_buck, 2; reward_money=5000 | tm_6002 | configs/misc/cycle_task.ltx:1858 |
| 002066 | chain | mutant_cat_cocoon ×3 | {+sidor_chip +yan_kill_brain_done} | reward_item=art_acumm, ammo_12x70_buck, 2; reward_money=6000 | tm_6002 | configs/misc/cycle_task.ltx:1868 |
| 002067 | chain | mutant_rat_cocoon ×3 | {+sidor_chip +yan_kill_brain_done} | reward_item=art_acumm, ammo_12x76_zhekan, 2; reward_money=6000 | tm_6002 | configs/misc/cycle_task.ltx:1878 |
| 002068 | chain | mutant_fracture_cocoon ×3 | {+sidor_chip +yan_kill_brain_done} | reward_item=art_acumm, ammo_12x76_dart, 2; reward_money=7000 | tm_6002 | configs/misc/cycle_task.ltx:1888 |
| 002069 | chain | mutant_tushkano_cocoon ×3 | {+sidor_chip +yan_kill_brain_done} | reward_item=art_acumm, ammo_zhekan_izomorf, 2; reward_money=7000 | tm_6002 | configs/misc/cycle_task.ltx:1898 |
| 002070 | chain | mutant_snork_cocoon ×3 | {+sidor_chip +yan_kill_brain_done} | reward_item=art_acumm, ammo_12x70_buck, 2; reward_money=8000 | tm_6002 | configs/misc/cycle_task.ltx:1908 |
| 002071 | chain | mutant_boar_cocoon ×3 | {+sidor_chip +yan_kill_brain_done} | reward_item=art_acumm, ammo_12x70_buck, 2; reward_money=8000 | tm_6002 | configs/misc/cycle_task.ltx:1918 |
| 002072 | chain | mutant_zombie_cocoon ×3 | {+sidor_chip +yan_kill_brain_done} | reward_item=art_acumm, ammo_12x70_buck, ammo_12x70_kart; reward_money=8000 | tm_6002 | configs/misc/cycle_task.ltx:1928 |
| 002073 | chain | mutant_dog_cocoon ×3 | {+sidor_chip +yan_kill_brain_done} | reward_item=art_acumm, ammo_12x70_buck, ammo_12x70_kart; reward_money=8000 | tm_6002 | configs/misc/cycle_task.ltx:1938 |
| 002074 | chain | mutant_psevdodog_cocoon ×3 | {+sidor_chip +yan_kill_brain_done} | reward_item=art_acumm, ammo_12x70_kart, 2; reward_money=9000 | tm_6002 | configs/misc/cycle_task.ltx:1948 |
| 002075 | chain | mutant_flesh_cocoon ×3 | {+sidor_chip +yan_kill_brain_done} | reward_item=art_acumm, ammo_12x70_kart, 2; reward_money=9000 | tm_6002 | configs/misc/cycle_task.ltx:1958 |
| 002076 | chain | mutant_psydog_cocoon ×3 | {+sidor_chip +yan_kill_brain_done} | reward_item=art_acumm, antizombie; reward_money=10000 | tm_6002 | configs/misc/cycle_task.ltx:1968 |
| 002077 | chain | mutant_chimera_cocoon ×3 | {+sidor_chip +yan_kill_brain_done} | reward_item=art_acumm, antizombie, antirad; reward_money=10000 | tm_6002 | configs/misc/cycle_task.ltx:1978 |
| 002078 | chain | mutant_gigant_cocoon ×3 | {+sidor_chip +yan_kill_brain_done} | reward_item=art_acumm, antizombie, medkit_scientic; reward_money=10000 | tm_6002 | configs/misc/cycle_task.ltx:1988 |
| 002079 | chain | mutant_poltergeist_cocoon ×3 | {+sidor_chip +yan_kill_brain_done} | reward_item=art_acumm, antizombie, suvorotka; reward_money=10000 | tm_6002 | configs/misc/cycle_task.ltx:1998 |
| 002080 | chain | mutant_burer_cocoon ×3 | {+sidor_chip +yan_kill_brain_done} | reward_item=art_acumm, antizombie, suvorotka; reward_money=12000 | tm_6002 | configs/misc/cycle_task.ltx:2008 |
| 002081 | chain | mutant_krovosos_cocoon ×3 | {+sidor_chip +yan_kill_brain_done} | reward_item=af_teleport; reward_money=12000 | tm_6002 | configs/misc/cycle_task.ltx:2018 |
| 002082 | chain | mutant_controller_cocoon ×3 | {+sidor_chip +yan_kill_brain_done} | reward_item=af_teleport; reward_money=12000 | tm_6002 | configs/misc/cycle_task.ltx:2028 |
| 002083 | chain | mutant_bibliotekar_cocoon ×– | {+sidor_chip +yan_kill_brain_done} | reward_item=af_teleport; reward_money=5000 | tm_6002 | configs/misc/cycle_task.ltx:2038 |
| 002084 | chain | mutant_deathclaw_cocoon ×– | {+sidor_chip +yan_kill_brain_done} | reward_item=cube_chip, kolba_pustay, wpn_ump45_col, af_life_heart, nano_outfit, morphin; reward_info=acv_anatomist | tm_6002 | configs/misc/cycle_task.ltx:2047 |

## Вендор 003: story 507

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 003000 | eliminate_lager | yan_st_stalker1 ×– | – | reward_item=ammo_9x39_pab9, ammo_vog-25, 2 | tm_0003 | configs/misc/cycle_task.ltx:2060 |
| 003001 | eliminate_lager | gar_nest_flesh ×– | – | reward_item=ammo_7.62x39_fmj, ammo_vog-25p | tm_0003 | configs/misc/cycle_task.ltx:2065 |
| 003002 | eliminate_lager | mil_lair2 ×– | – | reward_item=outfit_dolg_m1 | tm_0003 | configs/misc/cycle_task.ltx:2071 |
| 003003 | eliminate_lager | mil_mercs ×– | – | reward_item=ammo_7.62x39_k, 2 | tm_0003 | configs/misc/cycle_task.ltx:2077 |
| 003004 | eliminate_lager | gar_smart_monster_lair2 ×– | – | reward_item=ammo_9x39_sp5, ammo_vog-25 | tm_0003 | configs/misc/cycle_task.ltx:2083 |
| 003005 | eliminate_lager | ros_smart_stalker_killers1 ×– | {-sar_monolith_destroy} | reward_item=ammo_9x39_ap, 2 | tm_0003 | configs/misc/cycle_task.ltx:2090 |
| 003006 | eliminate_lager | pri_smart_pseudodog_lair1 ×– | {+pri_stadium_scene_start} | reward_item=ammo_7.62x54_7h14, 2; reward_random=5,1 | tm_0003 | configs/misc/cycle_task.ltx:2097 |
| 003007 | eliminate_lager | forg_zombie ×– | {+lukash_ugroza_done} | reward_random=2,1,6,1; reward_treasure=true | tm_0003 | configs/misc/cycle_task.ltx:2106 |
| 003008 | eliminate_lager | rad2_prip_teleport ×– | {+bar_deactivate_radar_done} | reward_item=ammo_7.62x54_ap, ammo_7.62x54r | tm_0003 | configs/misc/cycle_task.ltx:2115 |
| 003009 | eliminate_lager | rad_prip_freedom ×– | {+sar_monolith_destroy} | reward_item=dolg_black_exoskeleton | tm_0003 | configs/misc/cycle_task.ltx:2122 |
| 003010 | eliminate_lager | podzemka_karlushy ×– | {+aaz_note_done} | reward_item=af_gold_mincer_meat | tm_0003 | configs/misc/cycle_task.ltx:2129 |
| 003011 | kill_stalker | sim_bandit_master_kocherga ×– | – | reward_item=ammo_7.62x54_7h1, 2 | tm_2003 | configs/misc/cycle_task.ltx:2137 |
| 003012 | kill_stalker | atp_fabrika_bandit_respawn_4 ×– | – | reward_item=ammo_7.62x54_ap, ammo_9x39_pab9 | tm_2003 | configs/misc/cycle_task.ltx:2142 |
| 003013 | kill_stalker | agr_stalker_regular ×– | – | reward_item=ammo_7.62x54_7h1, ammo_93x64_sp | tm_2003 | configs/misc/cycle_task.ltx:2147 |
| 003014 | kill_stalker | stalker_nebo_1_4 ×– | – | reward_item=wpn_ak104, ammo_7.62x39_ap, 2 | tm_2003 | configs/misc/cycle_task.ltx:2152 |
| 003015 | kill_stalker | stalker_ki_heavy_backpack ×– | – | reward_item=ammo_12.7x108; reward_money=5000 | tm_2003 | configs/misc/cycle_task.ltx:2158 |
| 003016 | kill_stalker | freedom_limansk_respawn_2 ×– | {+pantera_zadanie2_done} | reward_item=ammo_7.62x54r, 2; reward_money=6000 | tm_2003 | configs/misc/cycle_task.ltx:2165 |
| 003017 | find_item | wpn_lr300_m1 ×– | – | reward_item=dolg_black_exoskeleton | tm_5003 | configs/misc/cycle_task.ltx:2173 |
| 003018 | find_item | science_teleport3 ×– | – | reward_item=wpn_akm_otdaca; reward_random=6,1 | tm_5003 | configs/misc/cycle_task.ltx:2179 |
| 003019 | find_item | wpn_hensoldt_scope ×– | – | reward_item=ammo_9x39_ap, ammo_og-7b | tm_5003 | configs/misc/cycle_task.ltx:2185 |
| 003020 | find_item | wpn_glock22 ×– | – | reward_item=ammo_93x64_ap, 2 | tm_5003 | configs/misc/cycle_task.ltx:2190 |
| 003021 | find_item | wpn_addon_grenade_launcher ×5 | – | reward_item=amk_metka, 2; reward_random=8,1 | tm_5003 | configs/misc/cycle_task.ltx:2196 |
| 003022 | find_item | svoboda_heavy_outfit ×– | – | reward_item=grenade_f1_double; reward_random=1,2 | tm_5003 | configs/misc/cycle_task.ltx:2203 |
| 003023 | find_item | wpn_peceneg ×– | – | reward_item=caps_zharka; reward_treasure=true | tm_5003 | configs/misc/cycle_task.ltx:2210 |
| 003024 | find_item | wpn_akms ×– | – | reward_item=wpn_addon_scope_1p78; reward_random=1,2 | tm_5003 | configs/misc/cycle_task.ltx:2218 |
| 003025 | find_item | wpn_vihlop ×3 | – | reward_item=ammo_12.7x108r | tm_5003 | configs/misc/cycle_task.ltx:2226 |
| 003026 | find_item | outfit_lethalspeed_exo_m1 ×– | – | reward_item=wpn_scope_lepoid; reward_random=3,1,7,1; reward_treasure=true | tm_5003 | configs/misc/cycle_task.ltx:2234 |
| 003027 | chain | wpn_m1891_30_scope ×2 | {+naemn_shturm_poluch_done} | reward_item=ammo_7.92x57_ap, 3 | tm_6003 | configs/misc/cycle_task.ltx:2243 |
| 003028 | chain | wpn_abakan_m1 ×2 | {+naemn_shturm_poluch_done} | reward_item=ammo_7.62x54_izomorf, 3 | tm_6003 | configs/misc/cycle_task.ltx:2253 |
| 003029 | chain | wpn_svu ×2 | {+naemn_shturm_poluch_done} | reward_item=ammo_7.62x54_ap, 3 | tm_6003 | configs/misc/cycle_task.ltx:2263 |
| 003030 | chain | wpn_svd ×2 | {+naemn_shturm_poluch_done} | reward_item=ammo_14.5x114_ap, 3 | tm_6003 | configs/misc/cycle_task.ltx:2273 |
| 003031 | chain | wpn_vihlop ×2 | {+naemn_shturm_poluch_done} | reward_item=ammo_12.7x55_ap, 3 | tm_6003 | configs/misc/cycle_task.ltx:2283 |
| 003032 | chain | wpn_svt40 ×– | {+naemn_shturm_poluch_done} | reward_item=ammo_5.45x39_izomorf, 2, ammo_vog-25, 5 | tm_6003 | configs/misc/cycle_task.ltx:2293 |
| 003033 | chain | wpn_svu_m1 ×– | {+naemn_shturm_poluch_done} | reward_item=ammo_5.45x39_izomorf, 2, ammo_vog-25p, 5 | tm_6003 | configs/misc/cycle_task.ltx:2302 |
| 003034 | chain | wpn_svd_m1 ×– | {+naemn_shturm_poluch_done} | reward_item=ammo_5.45x39_izomorf, 2, grenade_he, 3 | tm_6003 | configs/misc/cycle_task.ltx:2311 |
| 003035 | chain | wpn_sv98 ×– | {+naemn_shturm_poluch_done} | reward_item=ammo_5.45x39_izomorf, 3 | tm_6003 | configs/misc/cycle_task.ltx:2320 |
| 003036 | chain | wpn_svd_m2 ×– | {+naemn_shturm_poluch_done} | reward_item=ammo_5.45x39_izomorf, ammo_7.62x54_7h14, 2 | tm_6003 | configs/misc/cycle_task.ltx:2329 |
| 003037 | chain | wpn_ak74u_svd ×– | {+naemn_shturm_poluch_done} | reward_item=ammo_8.6x70_ap, 3 | tm_6003 | configs/misc/cycle_task.ltx:2338 |
| 003038 | chain | wpn_svd_m3 ×– | {+naemn_shturm_poluch_done} | reward_item=ammo_7.62x54_ap, 5 | tm_6003 | configs/misc/cycle_task.ltx:2347 |
| 003039 | chain | wpn_svds ×– | {+naemn_shturm_poluch_done} | reward_item=ammo_7.62x54_izomorf, 5 | tm_6003 | configs/misc/cycle_task.ltx:2356 |
| 003040 | chain | wpn_svdk ×– | {+naemn_shturm_poluch_done} | reward_item=ammo_93x64_ap, 5 | tm_6003 | configs/misc/cycle_task.ltx:2365 |
| 003041 | chain | wpn_zastava_m77 ×– | {+naemn_shturm_poluch_done} | reward_item=wpn_kolbasa, af_teleport, arhara_tele, 2; reward_money=100000; reward_info=acv_ussrsniper | tm_6003 | configs/misc/cycle_task.ltx:2374 |

## Вендор 004: story 707

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 004000 | eliminate_lager | agr2_st_nii ×– | {+mil_fblockpost_quest_complete} | reward_item=ammo_40sw_ap, ammo_7.62x51_ap, 2; reward_random=5,2 | tm_0004 | configs/misc/cycle_task.ltx:2389 |
| 004001 | eliminate_lager | mil_village_lair ×– | {+mil_fblockpost_quest_complete} | reward_item=wpn_addon_sil_556_ar; reward_random=5,2 | tm_0004 | configs/misc/cycle_task.ltx:2396 |
| 004002 | eliminate_lager | mil_lair3 ×– | {+mil_fblockpost_quest_complete} | reward_random=8,2 | tm_0004 | configs/misc/cycle_task.ltx:2404 |
| 004003 | eliminate_lager | ros_smart_monster5 ×– | {+mil_fblockpost_quest_complete} | reward_item=ammo_20x76_buck; reward_random=1,2 | tm_0004 | configs/misc/cycle_task.ltx:2411 |
| 004004 | eliminate_lager | rad2_loner_0002 ×– | {+bar_deactivate_radar_done} | reward_item=grenade_m61, ammo_10x25_hp, 2 | tm_0004 | configs/misc/cycle_task.ltx:2419 |
| 004005 | eliminate_lager | forg_mono_lager ×– | {+lukash_ugroza_done} | reward_item=ammo_408, 2 | tm_0004 | configs/misc/cycle_task.ltx:2426 |
| 004006 | eliminate_lager | aes1_opora1_chimera ×– | {+sar_monolith_destroy} | reward_item=af_spirit_3; reward_random=1,2 | tm_0004 | configs/misc/cycle_task.ltx:2433 |
| 004007 | eliminate_lager | pri_smart_monolith_stalker4 ×– | {+pri_stadium_scene_start} | reward_item=ammo_gauss, 2; reward_random=5,1 | tm_0004 | configs/misc/cycle_task.ltx:2442 |
| 004008 | eliminate_lager | yan_st_stalker3 ×– | {+bar_deactivate_radar_done} | reward_item=wpn_l85_m1; reward_treasure=true | tm_0004 | configs/misc/cycle_task.ltx:2450 |
| 004009 | eliminate_lager | darkscape_fracture ×– | {+val_actor_on_bandits_base} | reward_item=ammo_8.6x70_jsp, 2; reward_random=5,1 | tm_0004 | configs/misc/cycle_task.ltx:2458 |
| 004010 | eliminate_lager | bar_zastava_2 ×– | {+bar_deactivate_radar_done} | reward_item=wpn_addon_sil_sr25; reward_random=2,1,3,1 | tm_0004 | configs/misc/cycle_task.ltx:2467 |
| 004011 | eliminate_lager | rad_bloodsucker ×– | {+bar_deactivate_radar_done} | reward_treasure=true | tm_0004 | configs/misc/cycle_task.ltx:2475 |
| 004012 | eliminate_lager | dam_vagoncik_snork ×– | {+adr_shkatulka_dost_start} | reward_item=freedom_scientific_outfit; reward_random=3,1,6,1 | tm_0004 | configs/misc/cycle_task.ltx:2483 |
| 004013 | defend_lager | mil_lager ×– | {+mil_fblockpost_quest_complete} | reward_random=2,1,4,1 | tm_1004 | configs/misc/cycle_task.ltx:2492 |
| 004014 | defend_lager | mil_fblockpost ×– | {+mil_fblockpost_quest_complete -turret_kep_done} | reward_random=5,2,6,1 | tm_1004 | configs/misc/cycle_task.ltx:2499 |
| 004015 | kill_stalker | sim_dolg_master ×– | {+bar_deactivate_radar_done} | reward_item=wpn_ak74_kalibr | tm_2004 | configs/misc/cycle_task.ltx:2506 |
| 004016 | kill_stalker | sim_stalker_master_chuchelo ×– | {+bar_deactivate_radar_done} | reward_item=wpn_mp7a3_otdaca | tm_2004 | configs/misc/cycle_task.ltx:2512 |
| 004017 | kill_stalker | stalker_ki_antigas_3 ×– | {+bar_deactivate_radar_done} | reward_item=wpn_mp5_otdaca | tm_2004 | configs/misc/cycle_task.ltx:2518 |
| 004018 | artefact | af_dummy_pellicle ×– | {+mil_fblockpost_quest_complete} | reward_item=wpn_sig550; reward_random=6,1 | tm_4004 | configs/misc/cycle_task.ltx:2524 |
| 004019 | artefact | af_simbion ×– | {+mil_fblockpost_quest_complete} | reward_item=ammo_minigun; reward_random=1,2 | tm_4004 | configs/misc/cycle_task.ltx:2531 |
| 004020 | artefact | af_ameba_mica ×– | {+mil_fblockpost_quest_complete} | reward_random=2,2 | tm_4004 | configs/misc/cycle_task.ltx:2538 |
| 004021 | artefact | af_armor_4 ×– | {+mil_fblockpost_quest_complete} | reward_item=wpn_addon_schmidt_bender, suvorotka; reward_random=3,2 | tm_4004 | configs/misc/cycle_task.ltx:2544 |
| 004022 | artefact | mutant_krovosos_cocoon ×– | {+mil_fblockpost_quest_complete} | reward_random=6,2 | tm_4004 | configs/misc/cycle_task.ltx:2552 |
| 004023 | find_item | outfit_specnaz_m1 ×– | {+mil_fblockpost_quest_complete} | reward_item=ammo_7.62x51_ap, grenade_m61; reward_info=info_amk_recipt_soul_drops; reward_dialog=mil_lukash_healing_armor_01, mil_lukash_healing_armor_02, mil_lukash_healing_armor_03, mil_lukash_healing_armor_04 | tm_5004 | configs/misc/cycle_task.ltx:2559 |
| 004024 | find_item | bandit_veteran_outfit ×– | {+mil_fblockpost_quest_complete} | reward_random=1,2,8,1 | tm_5004 | configs/misc/cycle_task.ltx:2569 |
| 004025 | find_item | antizombie ×– | {+mil_fblockpost_quest_complete} | reward_item=svoboda_heavy_outfit; reward_random=2,1,4,1 | tm_5004 | configs/misc/cycle_task.ltx:2575 |
| 004026 | find_item | wpn_m60 ×2 | {+mil_fblockpost_quest_complete} | reward_item=svoboda_exoskeleton | tm_5004 | configs/misc/cycle_task.ltx:2582 |
| 004027 | find_item | wpn_benelli_m3 ×– | {+mil_fblockpost_quest_complete} | reward_item=monolit_black_outfit; reward_random=1,1,4,1 | tm_5004 | configs/misc/cycle_task.ltx:2590 |
| 004028 | find_item | wpn_abakan_m1 ×– | {+mil_fblockpost_quest_complete} | reward_item=af_dummy_pellicle_red | tm_5004 | configs/misc/cycle_task.ltx:2598 |
| 004029 | find_item | scientific_lastday_outfit ×– | {+mil_fblockpost_quest_complete} | reward_item=ammo_7.62x54_izomorf; reward_treasure=true | tm_5004 | configs/misc/cycle_task.ltx:2606 |
| 004030 | chain | wpn_g36e ×– | {+sidor_chip} | reward_item=wpn_addon_sil_556_ar, ammo_7.62x51_fmj | tm_6004 | configs/misc/cycle_task.ltx:2614 |
| 004031 | chain | wpn_g36 ×– | {+sidor_chip} | reward_item=wpn_addon_sil_57, ammo_7.62x51_ap | tm_6004 | configs/misc/cycle_task.ltx:2623 |
| 004032 | chain | wpn_g36c ×– | {+sidor_chip} | reward_item=wpn_addon_sil_9_p, ammo_7.62x51_ap | tm_6004 | configs/misc/cycle_task.ltx:2632 |
| 004033 | chain | wpn_g3 ×– | {+sidor_chip} | reward_item=wpn_9mm_nato_silencer, ammo_7.62x51_ap, 2 | tm_6004 | configs/misc/cycle_task.ltx:2641 |
| 004034 | chain | wpn_g3sg1 ×– | {+sidor_chip} | reward_item=wpn_addon_sil_93, ammo_408 | tm_6004 | configs/misc/cycle_task.ltx:2650 |
| 004035 | chain | wpn_g41 ×– | {+sidor_chip} | reward_item=wpn_addon_sil_1143_p, ammo_8.6x70_jsp, 2 | tm_6004 | configs/misc/cycle_task.ltx:2659 |
| 004036 | chain | wpn_sl8 ×– | {+sidor_chip} | reward_item=wpn_addon_acog, ammo_8.6x70_ap, 2 | tm_6004 | configs/misc/cycle_task.ltx:2668 |
| 004037 | chain | wpn_hk416 ×– | {+sidor_chip} | reward_item=wpn_addon_acog_r, ammo_7.62x51_box | tm_6004 | configs/misc/cycle_task.ltx:2677 |
| 004038 | chain | wpn_xm8_para_sk2 ×– | {+sidor_chip} | reward_item=wpn_addon_sil_sr25, ammo_408, 2 | tm_6004 | configs/misc/cycle_task.ltx:2686 |
| 004039 | chain | wpn_hk417_sk1 ×– | {+sidor_chip} | reward_item=cube_chip, wpn_fn2000_sniper, wpn_hand_ice; reward_info=acv_kraut | tm_6004 | configs/misc/cycle_task.ltx:2695 |

## Вендор 005: story 6

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 005000 | eliminate_lager | esc_bridge_boar ×– | {+esc_serious_talk -esc_fanat_spawn} | reward_item=af_vyvert; reward_random=8,1 | tm_0005 | configs/misc/cycle_task.ltx:2709 |
| 005001 | eliminate_lager | esc_flesh_2 ×– | {+esc_serious_talk -esc_fanat_spawn} | reward_item=af_blood; reward_random=1,1 | tm_0005 | configs/misc/cycle_task.ltx:2717 |
| 005002 | eliminate_lager | esc_boars_dogs ×– | {+esc_serious_talk -esc_fanat_spawn} | reward_item=af_ameba_slime; reward_random=1,1,8,1 | tm_0005 | configs/misc/cycle_task.ltx:2725 |
| 005003 | eliminate_lager | esc2_dogs_exit ×– | {+esc_serious_talk -esc_fanat_spawn} | reward_random=8,2 | tm_0005 | configs/misc/cycle_task.ltx:2734 |
| 005004 | eliminate_lager | esc2_dogs2_exit ×– | {+garbage_meetstalker_done -esc_fanat_spawn} | reward_item=af_rusty_thorn; reward_random=1,1 | tm_0005 | configs/misc/cycle_task.ltx:2742 |
| 005005 | eliminate_lager | esc2_dogs_exit_2 ×– | {+garbage_meetstalker_done -esc_fanat_spawn} | reward_item=bomba_big; reward_random=1,1 | tm_0005 | configs/misc/cycle_task.ltx:2751 |
| 005006 | eliminate_lager | esc2_dogs_zamost2 ×– | {+esc_serious_talk -esc_fanat_spawn} | reward_item=af_drops; reward_random=8,2 | tm_0005 | configs/misc/cycle_task.ltx:2760 |
| 005007 | eliminate_lager | forg_frac ×– | {+lukash_ugroza_done} | reward_item=af_rusty_sea-urchin; reward_random=2,1,3,1 | tm_0005 | configs/misc/cycle_task.ltx:2769 |
| 005008 | eliminate_lager | aes1_most_dog ×– | {+sar_monolith_destroy} | reward_item=af_pudd_3; reward_random=2,1,6,1 | tm_0005 | configs/misc/cycle_task.ltx:2777 |
| 005009 | eliminate_lager | darkscape_exit ×– | {+bar_darklab_document_done} | reward_item=suvorotka; reward_random=1,2 | tm_0005 | configs/misc/cycle_task.ltx:2785 |
| 005010 | eliminate_lager | val_smart_monster_lair_3 ×– | {+bar_darklab_document_done} | reward_item=wpn_9mm_nato_silencer; reward_random=5,1 | tm_0005 | configs/misc/cycle_task.ltx:2793 |
| 005011 | eliminate_lager | rosf_monstr26 ×– | {+atp_propusk_shurup_done} | reward_item=wpn_addon_9x39silencer; reward_random=1,2 | tm_0005 | configs/misc/cycle_task.ltx:2801 |
| 005012 | eliminate_lager | aes2_sarkofag_monolith ×– | {+sar_monolith_destroy} | reward_item=af_babka_4; reward_random=2,1,3,1 | tm_0005 | configs/misc/cycle_task.ltx:2810 |
| 005013 | eliminate_lager | jup_mono_jupiter_ceh ×– | {+info_angel_start} | reward_item=af_electra_moonlight; reward_random=2,1,4,1 | tm_0005 | configs/misc/cycle_task.ltx:2818 |
| 005014 | find_item | ammo_zhekan_izomorf ×– | {+esc_serious_talk} | reward_random=1,2 | tm_5005 | configs/misc/cycle_task.ltx:2826 |
| 005015 | find_item | ammo_7.62x39_fmj ×3 | {+esc_serious_talk} | reward_item=ammo_12x70_kart, ammo_410_buck | tm_5005 | configs/misc/cycle_task.ltx:2832 |
| 005016 | find_item | wpn_mp5_m2 ×– | {+esc_serious_talk} | reward_random=3,1 | tm_5005 | configs/misc/cycle_task.ltx:2839 |
| 005017 | find_item | wpn_rpg7 ×– | {+esc_serious_talk} | reward_random=3,1,4,1 | tm_5005 | configs/misc/cycle_task.ltx:2847 |
| 005018 | kill_stalker | agr_soldier_regular ×– | {+bar_darklab_document_done} | reward_item=ammo_og-7b; reward_random=2,1 | tm_2005 | configs/misc/cycle_task.ltx:2855 |
| 005019 | kill_stalker | pri_monolith_respawn_2 ×– | {+bar_deactivate_radar_done} | reward_item=ammo_8.6x70_ap, 2 | tm_2005 | configs/misc/cycle_task.ltx:2862 |
| 005020 | kill_stalker | dcity_lastday_respawn_2 ×– | {+spasty_doka_done} | reward_item=af_dummy_spring_red; reward_random=3,1,6,1; reward_treasure=true | tm_2005 | configs/misc/cycle_task.ltx:2868 |
| 005021 | kill_stalker | yan_zombied_respawn_1 ×– | {+bar_darklab_document_done} | reward_random=2,1,8,1 | tm_2005 | configs/misc/cycle_task.ltx:2877 |
| 005022 | kill_stalker | mil_killer_respawn_3 ×– | {+bar_darklab_document_done} | reward_random=1,1,4,1 | tm_2005 | configs/misc/cycle_task.ltx:2884 |
| 005023 | chain | wpn_groza ×2 | {+esc_fanat_spawn -acv_treplo} | reward_item=bomba_small, 2; reward_random=2,3 | tm_6005 | configs/misc/cycle_task.ltx:2891 |
| 005024 | chain | wpn_abakan_m2 ×2 | {+esc_fanat_spawn -acv_treplo} | reward_item=bomba_small, bomba_big; reward_random=4,3 | tm_6005 | configs/misc/cycle_task.ltx:2902 |
| 005025 | chain | wpn_fn2000 ×2 | {+esc_fanat_spawn -acv_treplo} | reward_item=bomba_big, bomba, 2; reward_random=3,1,4,1 | tm_6005 | configs/misc/cycle_task.ltx:2913 |
| 005026 | chain | wpn_akm203_pso ×– | {+esc_fanat_spawn -acv_treplo} | reward_item=bomba_mina_n, 2; reward_random=3,1 | tm_6005 | configs/misc/cycle_task.ltx:2924 |
| 005027 | chain | wpn_ak47_sh ×– | {+esc_fanat_spawn -acv_treplo} | reward_item=bomba_mina_b, 2; reward_random=3,1 | tm_6005 | configs/misc/cycle_task.ltx:2934 |
| 005028 | chain | wpn_aek971_m1 ×– | {+esc_fanat_spawn -acv_treplo} | reward_item=bomba_mina_n, bomba_mina_b; reward_random=3,1,4,1 | tm_6005 | configs/misc/cycle_task.ltx:2944 |
| 005029 | chain | wpn_hk416_m1 ×– | {+esc_fanat_spawn -acv_treplo} | reward_item=bomba_big, detonator, 2; reward_random=3,1,4,1 | tm_6005 | configs/misc/cycle_task.ltx:2954 |
| 005030 | chain | wpn_oicw ×– | {+esc_fanat_spawn -acv_treplo} | reward_item=exo_military_outfit, wpn_aks74_m2, wpn_mp5k, af_teleport; reward_money=25000; reward_info=acv_bombardier | tm_6005 | configs/misc/cycle_task.ltx:2964 |

## Вендор 006: story 4

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 006000 | eliminate_lager | cave_burer_prohod ×– | {+esc_serious_talk} | reward_item=antirad, vodka; reward_random=1,2,5,1 | tm_0006 | configs/misc/cycle_task.ltx:2979 |
| 006001 | eliminate_lager | darkscape_stalker_saray ×– | {+val_actor_on_bandits_base} | reward_item=af_fuzz_kolobok | tm_0006 | configs/misc/cycle_task.ltx:2987 |
| 006002 | eliminate_lager | rosf_exit_sold ×– | {+atp_propusk_shurup_done} | reward_item=af_armor_1, bezoar; reward_random=1,2 | tm_0006 | configs/misc/cycle_task.ltx:2993 |
| 006003 | eliminate_lager | agr_road_patrol1 ×– | {+agroprom_military_case_done -sar_monolith_destroy} | reward_item=wpn_scorpion, af_vyvert; reward_random=8,2 | tm_0006 | configs/misc/cycle_task.ltx:3002 |
| 006004 | monster_part | part_fang_wolf ×– | {+esc_serious_talk} | reward_item=art_acumm, 2 | tm_3006 | configs/misc/cycle_task.ltx:3010 |
| 006005 | monster_part | part_nosales_tongue ×– | {+esc_serious_talk} | reward_random=1,1,5,1 | tm_3006 | configs/misc/cycle_task.ltx:3016 |
| 006006 | artefact | af_mincer_meat ×– | {+esc_serious_talk} | reward_item=outfit_novice_m1 | tm_4006 | configs/misc/cycle_task.ltx:3022 |
| 006007 | find_item | outfit_bandit_m1 ×– | – | reward_item=af_cristall_flower, wpn_luger | tm_5006 | configs/misc/cycle_task.ltx:3028 |
| 006008 | find_item | killer_outfit ×– | {+garbage_meetstalker_done} | reward_random=1,1,2,1 | tm_5006 | configs/misc/cycle_task.ltx:3034 |
| 006009 | chain | conserva ×10 | {+esc_serious_talk -acv_treplo} | reward_money=3500 | tm_6006 | configs/misc/cycle_task.ltx:3040 |
| 006010 | chain | sandwich ×10 | {+esc_serious_talk -acv_treplo} | reward_money=4000 | tm_6006 | configs/misc/cycle_task.ltx:3049 |
| 006011 | chain | flaska ×10 | {+esc_serious_talk -acv_treplo} | reward_money=4500 | tm_6006 | configs/misc/cycle_task.ltx:3058 |
| 006012 | chain | bandage ×10 | {+esc_serious_talk -acv_treplo} | reward_money=5000 | tm_6006 | configs/misc/cycle_task.ltx:3067 |
| 006013 | chain | medkit ×10 | {+esc_serious_talk -acv_treplo} | reward_money=8000 | tm_6006 | configs/misc/cycle_task.ltx:3076 |
| 006014 | chain | antirad ×10 | {+esc_serious_talk -acv_treplo} | reward_money=12000 | tm_6006 | configs/misc/cycle_task.ltx:3085 |
| 006015 | chain | matras ×3 | {+esc_serious_talk -acv_treplo} | reward_item=af_katushka, outfit_stalker_m2, wpn_nagan_of, nv_bad; reward_info=acv_volonter | tm_6006 | configs/misc/cycle_task.ltx:3094 |

## Вендор 007: story 510

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 007000 | find_item | wpn_abakan_m2 ×– | – | reward_item=af_ameba_slug, wpn_aks74m_kalibr_ves; reward_info=info_amk_recipt_grandmother_glassbeards; reward_dialog=drunk_dolg_reward_phr_1 | tm_5007 | configs/misc/cycle_task.ltx:3108 |
| 007001 | chain | grenade_rgd5 ×10 | {-acv_treplo} | reward_item=wpn_pk-a_scope | tm_6007 | configs/misc/cycle_task.ltx:3116 |
| 007002 | chain | grenade_f1 ×10 | {-acv_treplo} | reward_item=wpn_addon_scope1 | tm_6007 | configs/misc/cycle_task.ltx:3125 |
| 007003 | chain | grenade_f1_double ×8 | {-acv_treplo} | reward_item=wpn_addon_scope_m2 | tm_6007 | configs/misc/cycle_task.ltx:3134 |
| 007004 | chain | grenade_m61 ×8 | {-acv_treplo} | reward_item=wpn_addon_scope_m3 | tm_6007 | configs/misc/cycle_task.ltx:3143 |
| 007005 | chain | grenade_7643b ×5 | {-acv_treplo} | reward_item=wpn_kollim; reward_random=1,1 | tm_6007 | configs/misc/cycle_task.ltx:3152 |
| 007006 | chain | grenade_napalm ×5 | {-acv_treplo} | reward_item=wpn_addon_optik; reward_random=1,1 | tm_6007 | configs/misc/cycle_task.ltx:3162 |
| 007007 | chain | grenade_he ×5 | {-acv_treplo} | reward_item=wpn_addon_scope_m1; reward_random=1,1 | tm_6007 | configs/misc/cycle_task.ltx:3172 |
| 007008 | chain | grenade_fb ×5 | {-acv_treplo} | reward_item=wpn_addon_scope_pks07; reward_random=1,1 | tm_6007 | configs/misc/cycle_task.ltx:3182 |
| 007009 | chain | grenade_sg ×5 | {-acv_treplo} | reward_item=wpn_scope_lepoid; reward_random=2,1 | tm_6007 | configs/misc/cycle_task.ltx:3192 |
| 007010 | chain | ammo_og-7b ×6 | {-acv_treplo} | reward_item=dolg_heavy_outfit, wpn_fn57_m1, af_armor_4, wpn_bat_b; reward_info=acv_vlastelin_kolez | tm_6007 | configs/misc/cycle_task.ltx:3202 |

## Вендор 008: story 504

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 008000 | eliminate_lager | mil_hunters_bloodsucker ×– | – | reward_item=af_dummy_battery; reward_random=1,1 | tm_0008 | configs/misc/cycle_task.ltx:3216 |
| 008001 | eliminate_lager | les_burery_ukamney ×– | – | reward_item=stalker_outfit_v2; reward_random=1,1,2,1 | tm_0008 | configs/misc/cycle_task.ltx:3223 |
| 008002 | eliminate_lager | darkscape_contr_1 ×– | {+val_actor_on_bandits_base} | reward_item=ammo_7.92x57_ap; reward_random=5,1,8,1 | tm_0008 | configs/misc/cycle_task.ltx:3230 |
| 008003 | eliminate_lager | forg_rat ×– | {+lukash_ugroza_done} | reward_item=part_deathclaw_antler; reward_random=1,2,6,1 | tm_0008 | configs/misc/cycle_task.ltx:3239 |
| 008004 | eliminate_lager | pri_smart_tushkano_lair1 ×– | {+pri_stadium_scene_start} | reward_item=ammo_12x70_kart; reward_random=7,1 | tm_0008 | configs/misc/cycle_task.ltx:3248 |
| 008005 | eliminate_lager | giant_forest ×– | {+shadowman_forest_done} | reward_item=ammo_12x70_buck; reward_random=7,1 | tm_0008 | configs/misc/cycle_task.ltx:3257 |
| 008006 | eliminate_lager | aes1_znak_zombie ×– | {+sar_monolith_destroy} | reward_item=af_ameba_mica; reward_random=1,1,6,1 | tm_0008 | configs/misc/cycle_task.ltx:3266 |
| 008007 | eliminate_lager | snork_zaton_katakomb ×– | {+info_krest_start} | reward_item=af_spirit_3; reward_random=7,1 | tm_0008 | configs/misc/cycle_task.ltx:3275 |
| 008008 | find_item | wpn_rem870_magnum ×– | {+ginek_vlip_done} | reward_item=kolba_orand_poln; reward_treasure=true | tm_5008 | configs/misc/cycle_task.ltx:3284 |
| 008009 | chain | wpn_addon_silencer ×2 | {+bar_bar_hunter_quest_finish -acv_treplo} | reward_item=grenade_rgd5; reward_random=1,1 | tm_6008 | configs/misc/cycle_task.ltx:3292 |
| 008010 | chain | wpn_addon_sil_apb ×2 | {+bar_bar_hunter_quest_finish -acv_treplo} | reward_item=grenade_f1; reward_random=8,2 | tm_6008 | configs/misc/cycle_task.ltx:3303 |
| 008011 | chain | wpn_addon_sil_762_p ×2 | {+bar_bar_hunter_quest_finish -acv_treplo} | reward_item=af_gravi; reward_random=8,2 | tm_6008 | configs/misc/cycle_task.ltx:3314 |
| 008012 | chain | wpn_addon_sil_545_ar ×2 | {+bar_bar_hunter_quest_finish -acv_treplo} | reward_item=af_blood; reward_random=1,1,8,1 | tm_6008 | configs/misc/cycle_task.ltx:3325 |
| 008013 | chain | wpn_addon_sil_556_ar ×2 | {+bar_bar_hunter_quest_finish -acv_treplo} | reward_item=af_cristall_flower; reward_random=1,1,8,1 | tm_6008 | configs/misc/cycle_task.ltx:3336 |
| 008014 | chain | wpn_addon_sil_762_ar ×2 | {+bar_bar_hunter_quest_finish -acv_treplo} | reward_item=af_electra_sparkler; reward_random=2,1 | tm_6008 | configs/misc/cycle_task.ltx:3347 |
| 008015 | chain | wpn_9mm_nato_silencer ×2 | {+bar_bar_hunter_quest_finish -acv_treplo} | reward_item=af_electra_flash; reward_random=1,2 | tm_6008 | configs/misc/cycle_task.ltx:3358 |
| 008016 | chain | wpn_addon_sil_9_p ×2 | {+bar_bar_hunter_quest_finish -acv_treplo} | reward_item=af_rusty_kristall; reward_random=1,1,8,1 | tm_6008 | configs/misc/cycle_task.ltx:3369 |
| 008017 | chain | wpn_addon_sil_57 ×2 | {+bar_bar_hunter_quest_finish -acv_treplo} | reward_item=af_drops; reward_random=1,1,8,1 | tm_6008 | configs/misc/cycle_task.ltx:3380 |
| 008018 | chain | wpn_addon_sil_1143_p ×2 | {+bar_bar_hunter_quest_finish -acv_treplo} | reward_item=af_rusty_thorn; reward_random=1,1,8,1 | tm_6008 | configs/misc/cycle_task.ltx:3391 |
| 008019 | chain | wpn_pbs-4_silencer ×2 | {+bar_bar_hunter_quest_finish -acv_treplo} | reward_item=af_ameba_slug; reward_random=1,2 | tm_6008 | configs/misc/cycle_task.ltx:3402 |
| 008020 | chain | wpn_addon_9x39silencer ×2 | {+bar_bar_hunter_quest_finish -acv_treplo} | reward_item=af_fireball; reward_random=1,2 | tm_6008 | configs/misc/cycle_task.ltx:3413 |
| 008021 | chain | wpn_addon_sil_93 ×– | {+bar_bar_hunter_quest_finish -acv_treplo} | reward_item=af_dummy_battery; reward_random=2,1 | tm_6008 | configs/misc/cycle_task.ltx:3424 |
| 008022 | chain | wpn_addon_sil_86 ×– | {+bar_bar_hunter_quest_finish -acv_treplo} | reward_item=af_dummy_pellicle; reward_random=2,1 | tm_6008 | configs/misc/cycle_task.ltx:3434 |
| 008023 | chain | wpn_addon_sil_sr25 ×– | {+bar_bar_hunter_quest_finish -acv_treplo} | reward_item=af_dummy_glassbeads; reward_random=2,1 | tm_6008 | configs/misc/cycle_task.ltx:3444 |
| 008024 | chain | wpn_addon_sil_127 ×– | {+bar_bar_hunter_quest_finish -acv_treplo} | reward_item=wpn_toz, repair_item_xo, wpn_bush_tactik, af_power_1, morphin; reward_info=acv_gluhar | tm_6008 | configs/misc/cycle_task.ltx:3454 |

## Вендор 009: story 518

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 009000 | eliminate_lager | bar_zastava_dogs_lair ×– | – | reward_item=af_mincer_meat, ammo_7.62x39_fmj | tm_0009 | configs/misc/cycle_task.ltx:3468 |
| 009001 | eliminate_lager | atp_burer ×– | – | reward_item=ammo_9x19_7h21, ammo_410_dart, 2 | tm_0009 | configs/misc/cycle_task.ltx:3474 |
| 009002 | eliminate_lager | dar_angar ×– | {+bar_darklab_document_done} | reward_item=ammo_5.45x39_ap, ammo_7.62x39_ap, ammo_7.62x54_7h1 | tm_0009 | configs/misc/cycle_task.ltx:3481 |
| 009003 | eliminate_lager | pri_smart_controler_lair1 ×– | {+bar_deactivate_radar_done} | reward_item=ammo_12.7x55_fmj, 2 | tm_0009 | configs/misc/cycle_task.ltx:3489 |
| 009004 | eliminate_lager | zaton_ukamney_lager ×– | {+info_krest_start} | reward_item=ammo_12.7x55_ap, ammo_7.62x39_k; reward_random=5,1,6,1 | tm_0009 | configs/misc/cycle_task.ltx:3497 |
| 009005 | find_item | treasure_item ×2 | {+agroprom_military_case_done} | reward_item=wpn_obrez_m1891 | tm_5009 | configs/misc/cycle_task.ltx:3505 |
| 009006 | find_item | treasure_item ×3 | {+agroprom_military_case_done} | reward_item=wpn_ko38 | tm_5009 | configs/misc/cycle_task.ltx:3513 |
| 009007 | find_item | treasure_item ×4 | {+agroprom_military_case_done} | reward_item=wpn_sks_s | tm_5009 | configs/misc/cycle_task.ltx:3522 |
| 009008 | find_item | treasure_item ×5 | {+agroprom_military_case_done} | reward_item=wpn_m1891_30 | tm_5009 | configs/misc/cycle_task.ltx:3531 |
| 009009 | find_item | treasure_item ×6 | {+agroprom_military_case_done} | reward_item=wpn_g43 | tm_5009 | configs/misc/cycle_task.ltx:3540 |
| 009010 | find_item | treasure_item ×7 | {+agroprom_military_case_done} | reward_item=wpn_groza_m2 | tm_5009 | configs/misc/cycle_task.ltx:3549 |
| 009011 | find_item | treasure_item ×8 | {+agroprom_military_case_done} | reward_item=wpn_svt40 | tm_5009 | configs/misc/cycle_task.ltx:3558 |
| 009012 | find_item | treasure_item ×9 | {+agroprom_military_case_done} | reward_item=wpn_crowbar | tm_5009 | configs/misc/cycle_task.ltx:3567 |
| 009013 | find_item | treasure_item ×10 | {+agroprom_military_case_done} | reward_item=wpn_bizon_m2 | tm_5009 | configs/misc/cycle_task.ltx:3576 |
| 009014 | chain | army_counter ×100 | {+bar_deactivate_radar_done -acv_treplo} | reward_item=wpn_ak74_kalibr_ves, af_teleport | tm_6009 | configs/misc/cycle_task.ltx:3585 |
| 009015 | chain | army_counter ×100 | {+bar_deactivate_radar_done -acv_treplo} | reward_item=wpn_abakan_otdaca_ves, af_teleport | tm_6009 | configs/misc/cycle_task.ltx:3594 |
| 009016 | chain | army_counter ×100 | {+bar_deactivate_radar_done -acv_treplo} | reward_item=wpn_m1891_30_scope_ves, af_teleport | tm_6009 | configs/misc/cycle_task.ltx:3603 |
| 009017 | chain | army_counter ×100 | {+bar_deactivate_radar_done -acv_treplo} | reward_item=wpn_akm_otdaca_ves, af_teleport | tm_6009 | configs/misc/cycle_task.ltx:3612 |
| 009018 | chain | army_counter ×100 | {+bar_deactivate_radar_done -acv_treplo} | reward_item=wpn_tkpd, exo_lastday_outfit, wpn_knifesurv, arhara_tele, 2; reward_info=acv_alumiking | tm_6009 | configs/misc/cycle_task.ltx:3621 |

## Вендор 010: story 506

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 010000 | eliminate_lager | agr_road_patrol2 ×– | {+agroprom_military_case_done} | reward_item=ammo_5.45x39_ap, ammo_vog-25p, 2 | tm_0010 | configs/misc/cycle_task.ltx:3635 |
| 010001 | eliminate_lager | ros_smart_poltergeist1 ×– | {+yan_kill_brain_done} | reward_random=1,1,4,1 | tm_0010 | configs/misc/cycle_task.ltx:3641 |
| 010002 | eliminate_lager | ros_smart_bloodsucker1 ×– | {+yan_kill_brain_done} | reward_item=wpn_bizon | tm_0010 | configs/misc/cycle_task.ltx:3648 |
| 010003 | eliminate_lager | pri_smart_controler_lair2 ×– | {+bar_deactivate_radar_done} | reward_random=2,2 | tm_0010 | configs/misc/cycle_task.ltx:3656 |
| 010004 | eliminate_lager | darkscape_zombie_1 ×– | {+val_actor_on_bandits_base} | reward_item=dolg_outfit; reward_random=2,1,6,1 | tm_0010 | configs/misc/cycle_task.ltx:3664 |
| 010005 | eliminate_lager | forg_killer_lager ×– | {+lukash_ugroza_done} | reward_item=wpn_rpg7 | tm_0010 | configs/misc/cycle_task.ltx:3673 |
| 010006 | eliminate_lager | aes1_lenin_snork ×– | {+sar_monolith_destroy} | reward_random=3,1,4,1,6,1 | tm_0010 | configs/misc/cycle_task.ltx:3680 |
| 010007 | eliminate_lager | aes2_bum_zombie ×– | {+sar_monolith_destroy} | reward_item=wpn_addon_scope_m1, dolg_black_exoskeleton | tm_0010 | configs/misc/cycle_task.ltx:3688 |
| 010008 | kill_stalker | rad_freedom_respawn_1 ×– | {+yan_kill_brain_done} | reward_item=medkit_army, 2; reward_random=3,1 | tm_2010 | configs/misc/cycle_task.ltx:3696 |
| 010009 | kill_stalker | mil_freedom_barier_respawn_1 ×– | {+yan_kill_brain_done} | reward_item=ammo_7.62x54_7h1, ammo_7.62x39_k | tm_2010 | configs/misc/cycle_task.ltx:3703 |
| 010010 | kill_stalker | ros_killer_respawn_3 ×– | {+yan_kill_brain_done} | reward_item=wpn_addon_9x39silencer; reward_random=1,1,8,1 | tm_2010 | configs/misc/cycle_task.ltx:3709 |
| 010011 | kill_stalker | mil_freedom_respawn_3 ×– | {+yan_kill_brain_done} | reward_item=wpn_aks47, ammo_7.62x39_fmj | tm_2010 | configs/misc/cycle_task.ltx:3716 |
| 010012 | kill_stalker | lim_monolith_respawn_1 ×– | {+yan_kill_brain_done} | reward_item=medkit_army, 2; reward_random=2,2,5,1 | tm_2010 | configs/misc/cycle_task.ltx:3723 |
| 010013 | kill_stalker | pri_monolith_respawn_3 ×– | {+yan_kill_brain_done} | reward_item=ammo_og-7b, ammo_12.7x55_ap | tm_2010 | configs/misc/cycle_task.ltx:3731 |
| 010014 | kill_stalker | atp_fabrika_bandit_respawn_1 ×– | {+yan_kill_brain_done} | reward_item=ammo_93x64_sp; reward_random=8,2 | tm_2010 | configs/misc/cycle_task.ltx:3738 |
| 010015 | find_item | matras ×– | {+yan_kill_brain_done} | reward_item=bomba_mina_b; reward_random=1,1 | tm_5010 | configs/misc/cycle_task.ltx:3746 |
| 010016 | find_item | ammo_9x39_pab9 ×4 | {+yan_kill_brain_done} | reward_item=ammo_12x70_kart, ammo_7.62x51_ap | tm_5010 | configs/misc/cycle_task.ltx:3753 |
| 010017 | find_item | dolg_black_exoskeleton ×– | {+yan_kill_brain_done} | reward_item=wpn_pbs-4_silencer; reward_random=3,1,8,2 | tm_5010 | configs/misc/cycle_task.ltx:3760 |
| 010018 | find_item | freedom_scientific_outfit ×– | {+yan_kill_brain_done} | reward_item=wpn_rpkm40 | tm_5010 | configs/misc/cycle_task.ltx:3768 |
| 010019 | find_item | ammo_40sw_hp ×5 | {+yan_kill_brain_done} | reward_item=ammo_7.92x57_ap, ammo_7.92x33_ap | tm_5010 | configs/misc/cycle_task.ltx:3776 |
| 010020 | find_item | killer_green_exoskeleton ×– | {+yan_kill_brain_done} | reward_item=wpn_aek973; reward_money=12000; reward_treasure=true | tm_5010 | configs/misc/cycle_task.ltx:3784 |
| 010021 | find_item | wpn_rpk47_m1 ×2 | {+yan_kill_brain_done} | reward_item=ammo_7.62x51box | tm_5010 | configs/misc/cycle_task.ltx:3794 |
| 010022 | chain | repair_item_weapon ×50 | {+yan_kill_brain_done +sidor_chip -acv_treplo} | reward_item=ammo_7.62x51box , ammo_17x83, ammo_7.62x39_k, 2; reward_money=15000 | tm_6010 | configs/misc/cycle_task.ltx:3803 |
| 010023 | chain | repair_item_outfit ×50 | {+yan_kill_brain_done +sidor_chip -acv_treplo} | reward_item=ammo_7.62x54r, ammo_408, ammo_9x39_ap, 2; reward_money=15000 | tm_6010 | configs/misc/cycle_task.ltx:3813 |
| 010024 | chain | akkumulytor ×10 | {+yan_kill_brain_done +sidor_chip -acv_treplo} | reward_item=ammo_12.7x108r, ammo_12.7x108, ammo_408, 2; reward_money=20000 | tm_6010 | configs/misc/cycle_task.ltx:3823 |
| 010025 | chain | acumm ×5 | {+yan_kill_brain_done +sidor_chip -acv_treplo} | reward_item=ammo_balon, 2; reward_money=15000 | tm_6010 | configs/misc/cycle_task.ltx:3833 |
| 010026 | chain | repair_item_xo ×3 | {+yan_kill_brain_done +sidor_chip -acv_treplo} | reward_item=cube_chip, wpn_abakan_tact, wpn_awm, af_teleport, wpn_shmel, 2; reward_info=acv_mechanic | tm_6010 | configs/misc/cycle_task.ltx:3843 |

## Вендор 011: story 607

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 011000 | kill_stalker | sim_stalker_veteran_umnik ×– | {+lysyi_klad_nayti_done} | reward_item=wpn_mp7a3; reward_random=5,2 | tm_2011 | configs/misc/cycle_task.ltx:3857 |
| 011001 | kill_stalker | stalker_nebo_4 ×– | {+lysyi_klad_nayti_done} | reward_item=wpn_aks74m; reward_random=5,2 | tm_2011 | configs/misc/cycle_task.ltx:3864 |
| 011002 | kill_stalker | stalker_ki_skat ×– | {+lysyi_klad_nayti_done} | reward_item=wpn_sbr; reward_random=5,2 | tm_2011 | configs/misc/cycle_task.ltx:3871 |
| 011003 | kill_stalker | esc_soldier_respawn_specnaz ×– | {+lysyi_klad_nayti_done} | reward_item=wpn_g36c; reward_random=5,2 | tm_2011 | configs/misc/cycle_task.ltx:3878 |
| 011004 | kill_stalker | mil_freedom_respawn_1 ×– | {+lysyi_klad_nayti_done} | reward_item=wpn_m16a2_sk1; reward_random=5,2 | tm_2011 | configs/misc/cycle_task.ltx:3886 |
| 011005 | kill_stalker | gar_bandit_respawn_1 ×– | {+lysyi_klad_nayti_done} | reward_item=wpn_tavor; reward_random=5,2 | tm_2011 | configs/misc/cycle_task.ltx:3894 |
| 011006 | kill_stalker | esc_stalker_respawn_2 ×– | {+lysyi_klad_nayti_done} | reward_item=wpn_sg552_sk1; reward_random=5,2 | tm_2011 | configs/misc/cycle_task.ltx:3902 |
| 011007 | kill_stalker | esc_arhara_stalker_zombied1 ×– | {+lysyi_klad_nayti_done} | reward_item=wpn_famas_p3_sk1; reward_random=5,2 | tm_2011 | configs/misc/cycle_task.ltx:3910 |
| 011008 | kill_stalker | stalker_bandit_14 ×– | {+lysyi_klad_nayti_done} | reward_item=wpn_ak74u_kalibr; reward_random=5,1 | tm_2011 | configs/misc/cycle_task.ltx:3918 |
| 011009 | kill_stalker | gar_stalker_respawn_2 ×– | {+lysyi_klad_nayti_done} | reward_item=wpn_mp5pdw; reward_random=5,2 | tm_2011 | configs/misc/cycle_task.ltx:3926 |
| 011010 | kill_stalker | forest_killer_regular ×– | {+lysyi_klad_nayti_done} | reward_item=wpn_m4_a3; reward_random=5,2 | tm_2011 | configs/misc/cycle_task.ltx:3934 |
| 011011 | kill_stalker | stalker_nebo_1_10 ×– | {+lysyi_klad_nayti_done} | reward_item=wpn_galil; reward_random=5,2 | tm_2011 | configs/misc/cycle_task.ltx:3942 |
| 011012 | find_item | stalker_outfit_v1 ×– | {+lysyi_klad_nayti_done} | reward_random=8,2; reward_money=3000 | tm_5011 | configs/misc/cycle_task.ltx:3950 |
| 011013 | find_item | stalker_outfit ×– | {+lysyi_klad_nayti_done} | reward_random=8,2; reward_money=3000 | tm_5011 | configs/misc/cycle_task.ltx:3957 |
| 011014 | find_item | dolg_outfit ×– | {+lysyi_klad_nayti_done} | reward_random=8,2; reward_money=3000 | tm_5011 | configs/misc/cycle_task.ltx:3964 |
| 011015 | find_item | killer_outfit ×– | {+lysyi_klad_nayti_done} | reward_random=8,2; reward_money=3000 | tm_5011 | configs/misc/cycle_task.ltx:3971 |
| 011016 | find_item | svoboda_light_outfit ×– | {+lysyi_klad_nayti_done} | reward_random=8,2; reward_money=3500 | tm_5011 | configs/misc/cycle_task.ltx:3978 |
| 011017 | find_item | stalker_outfit_v2 ×– | {+lysyi_klad_nayti_done} | reward_random=8,2; reward_money=3500 | tm_5011 | configs/misc/cycle_task.ltx:3986 |
| 011018 | find_item | nebo_light_outfit ×– | {+lysyi_klad_nayti_done} | reward_random=8,2; reward_money=3500 | tm_5011 | configs/misc/cycle_task.ltx:3994 |
| 011019 | find_item | stalker_guard_outfit ×– | {+lysyi_klad_nayti_done} | reward_random=5,2; reward_money=3500 | tm_5011 | configs/misc/cycle_task.ltx:4002 |
| 011020 | find_item | monolit_outfit ×– | {+lysyi_klad_nayti_done} | reward_random=1,2; reward_money=4000 | tm_5011 | configs/misc/cycle_task.ltx:4010 |
| 011021 | find_item | stalker_outfit_v3 ×– | {+lysyi_klad_nayti_done} | reward_random=1,2; reward_money=4000 | tm_5011 | configs/misc/cycle_task.ltx:4018 |
| 011022 | find_item | nebo_heavy_outfit ×– | {+lysyi_klad_nayti_done} | reward_random=2,1,8,1; reward_money=4000 | tm_5011 | configs/misc/cycle_task.ltx:4026 |
| 011023 | find_item | outfit_killer_m1 ×– | {+lysyi_klad_nayti_done} | reward_random=8,3; reward_money=4000 | tm_5011 | configs/misc/cycle_task.ltx:4034 |
| 011024 | find_item | dolg_heavy_outfit ×– | {+lysyi_klad_nayti_done} | reward_random=2,1,4,1; reward_money=5000 | tm_5011 | configs/misc/cycle_task.ltx:4042 |
| 011025 | find_item | monolit_black_outfit ×– | {+lysyi_klad_nayti_done} | reward_random=1,2; reward_money=5000 | tm_5011 | configs/misc/cycle_task.ltx:4050 |
| 011026 | find_item | svoboda_heavy_outfit ×– | {+lysyi_klad_nayti_done} | reward_random=1,1,8,2; reward_money=5000 | tm_5011 | configs/misc/cycle_task.ltx:4058 |
| 011027 | find_item | outfit_dolg_m1 ×– | {+lysyi_klad_nayti_done} | reward_random=1,2; reward_money=5500 | tm_5011 | configs/misc/cycle_task.ltx:4066 |
| 011028 | find_item | lastday_outfit ×– | {+lysyi_klad_nayti_done} | reward_random=3,1; reward_money=5500 | tm_5011 | configs/misc/cycle_task.ltx:4074 |
| 011029 | find_item | outfit_svoboda_m1 ×– | {+lysyi_klad_nayti_done} | reward_random=1,1,2,1; reward_money=5500 | tm_5011 | configs/misc/cycle_task.ltx:4082 |
| 011030 | find_item | military_outfit ×– | {+lysyi_klad_nayti_done} | reward_random=2,1,4,1; reward_money=5500 | tm_5011 | configs/misc/cycle_task.ltx:4090 |
| 011031 | find_item | militaryspec_outfit ×– | {+lysyi_klad_nayti_done} | reward_random=2,1,4,1; reward_money=6000 | tm_5011 | configs/misc/cycle_task.ltx:4098 |
| 011032 | find_item | outfit_specnaz_m1 ×– | {+lysyi_klad_nayti_done} | reward_random=3,1,4,1; reward_money=6500 | tm_5011 | configs/misc/cycle_task.ltx:4106 |
| 011033 | find_item | neytral_exo_gaz_outfit_m1 ×– | {+lysyi_klad_nayti_done} | reward_item=ammo_23x76_shrap; reward_money=7000 | tm_5011 | configs/misc/cycle_task.ltx:4114 |
| 011034 | chain | wpn_addon_scope_cmore ×– | {+lysyi_klad_nayti_done -acv_treplo} | reward_random=3,1 | tm_6011 | configs/misc/cycle_task.ltx:4122 |
| 011035 | chain | wpn_scope_ekp ×– | {+lysyi_klad_nayti_done -acv_treplo} | reward_random=3,1 | tm_6011 | configs/misc/cycle_task.ltx:4130 |
| 011036 | chain | wpn_addon_scope_ac ×– | {+lysyi_klad_nayti_done -acv_treplo} | reward_random=3,1 | tm_6011 | configs/misc/cycle_task.ltx:4138 |
| 011037 | chain | wpn_addon_docter_sight ×– | {+lysyi_klad_nayti_done -acv_treplo} | reward_item=player; reward_random=3,1 | tm_6011 | configs/misc/cycle_task.ltx:4146 |
| 011038 | chain | wpn_addon_kobra ×– | {+lysyi_klad_nayti_done -acv_treplo} | reward_item=matras; reward_random=3,1 | tm_6011 | configs/misc/cycle_task.ltx:4155 |
| 011039 | chain | wpn_kollim ×– | {+lysyi_klad_nayti_done -acv_treplo} | reward_item=zamok; reward_random=3,1 | tm_6011 | configs/misc/cycle_task.ltx:4164 |
| 011040 | chain | wpn_kollim_sig ×– | {+lysyi_klad_nayti_done -acv_treplo} | reward_item=wpn_benelli_m3_short, repair_item_xo, wpn_mg42; reward_info=acv_lupoglaz | tm_6011 | configs/misc/cycle_task.ltx:4173 |

## Вендор 012: story 515

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 012000 | kill_stalker | sim_stalker_master_master ×– | – | reward_item=money_usa; reward_random=2,1 | tm_2012 | configs/misc/cycle_task.ltx:4186 |
| 012001 | kill_stalker | bar_stalker_respawn_1 ×– | – | reward_item=money_usa; reward_random=4,1 | tm_2012 | configs/misc/cycle_task.ltx:4192 |
| 012002 | kill_stalker | rad_monolith_respawn_3 ×– | – | reward_item=grenade_m61, money_usa; reward_random=4,1 | tm_2012 | configs/misc/cycle_task.ltx:4198 |
| 012003 | kill_stalker | forest_ohotnik2 ×– | – | reward_item=wpn_usas12; reward_random=6,1 | tm_2012 | configs/misc/cycle_task.ltx:4204 |
| 012004 | kill_stalker | forest_nebo_master ×– | – | reward_item=money_usa; reward_random=1,1,6,1 | tm_2012 | configs/misc/cycle_task.ltx:4211 |
| 012005 | kill_stalker | ekolog_zombied_zheltuy ×– | – | reward_item=ammo_40sw_hp, 2; reward_random=5,1 | tm_2012 | configs/misc/cycle_task.ltx:4218 |
| 012006 | artefact | af_sunlight ×– | {+info_amk_recipt_fake +info_amk_recipt_fake_done} | reward_money=2000000; reward_info=acv_sunlight | tm_4012 | configs/misc/cycle_task.ltx:4226 |
| 012007 | find_item | ariadna_zapiska ×– | {+taynik_laba_done} | reward_item=detector_advances | tm_5012 | configs/misc/cycle_task.ltx:4235 |
| 012008 | find_item | forest_last_dead_listok ×– | {+forest_psu_perex} | reward_treasure=true | tm_5012 | configs/misc/cycle_task.ltx:4242 |
| 012009 | find_item | karta_peschera ×– | {-snp_osvedomitel1_done +kuzmat_lek_start} | reward_treasure=true | tm_5012 | configs/misc/cycle_task.ltx:4249 |
| 012010 | find_item | rad_pda ×– | {+bar_deactivate_radar_done} | reward_item=wpn_mateba | tm_5012 | configs/misc/cycle_task.ltx:4256 |
| 012011 | find_item | arhara_listok ×– | {+strelok_pda_done} | reward_item=wpn_raging_bull | tm_5012 | configs/misc/cycle_task.ltx:4263 |
| 012012 | find_item | bloknot_neizvestnogo ×– | {+odnonogiy_foto_done} | reward_item=wpn_hk416_m1 | tm_5012 | configs/misc/cycle_task.ltx:4270 |
| 012013 | find_item | stukach_book ×– | {+mil_leader_quest2_complete} | reward_item=wpn_mac10, wpn_addon_sil_1143_p | tm_5012 | configs/misc/cycle_task.ltx:4277 |
| 012014 | find_item | malyva ×– | {+voronin_stol_dostat_done} | reward_item=wpn_gyrza; reward_treasure=true | tm_5012 | configs/misc/cycle_task.ltx:4284 |
| 012015 | find_item | taynik_mg ×– | {+dcity_kontrik_done} | reward_item=wpn_knife_ghost; reward_treasure=true | tm_5012 | configs/misc/cycle_task.ltx:4292 |
| 012016 | find_item | recipi_bpb ×– | {+info_artmod_probabka_burera} | reward_item=wpn_beretta_m1 | tm_5012 | configs/misc/cycle_task.ltx:4300 |
| 012017 | find_item | nauch_recomend ×– | {+saxar_zhena_say_start} | reward_item=wpn_svdk | tm_5012 | configs/misc/cycle_task.ltx:4307 |
| 012018 | find_item | listok_spark ×– | {+tel_dcity_kanaliy} | reward_item=wpn_sw, wpn_sw_hrt | tm_5012 | configs/misc/cycle_task.ltx:4314 |
| 012019 | find_item | arhara_instruk ×– | {+doc_otdan_q} | reward_item=wpn_tt33_m2 | tm_5012 | configs/misc/cycle_task.ltx:4321 |
| 012020 | find_item | pilot_zapiska ×– | {+voronin_samopisez_done} | reward_item=wpn_awp_m1 | tm_5012 | configs/misc/cycle_task.ltx:4328 |
| 012021 | find_item | strannik_bloknot ×– | {+podval_lima_done} | reward_item=wpn_fist_c4 | tm_5012 | configs/misc/cycle_task.ltx:4335 |
| 012022 | find_item | wpn_m4a1 ×– | – | reward_item=af_dik_1 | tm_5012 | configs/misc/cycle_task.ltx:4342 |
| 012023 | find_item | ammo_357_hp_mag ×5 | – | reward_item=ammo_balon | tm_5012 | configs/misc/cycle_task.ltx:4348 |
| 012024 | find_item | beer_a ×6 | – | reward_random=1,1 | tm_5012 | configs/misc/cycle_task.ltx:4354 |
| 012025 | chain | science_teleport ×3 | {+info_way112a -acv_treplo} | reward_random=3,1; reward_money=10000; reward_treasure=true | tm_6012 | configs/misc/cycle_task.ltx:4360 |
| 012026 | chain | science_teleport2 ×3 | {+info_way112a -acv_treplo} | reward_random=3,1; reward_money=10000; reward_treasure=true | tm_6012 | configs/misc/cycle_task.ltx:4371 |
| 012027 | chain | science_teleport3 ×3 | {+info_way112a -acv_treplo} | reward_random=3,1; reward_money=10000; reward_treasure=true | tm_6012 | configs/misc/cycle_task.ltx:4382 |
| 012028 | chain | af_teleport ×3 | {+info_way112a -acv_treplo} | reward_random=3,2; reward_money=12500; reward_treasure=true | tm_6012 | configs/misc/cycle_task.ltx:4393 |
| 012029 | chain | arhara_tele ×2 | {+info_way112a -acv_treplo} | reward_random=3,1; reward_money=15000; reward_treasure=true | tm_6012 | configs/misc/cycle_task.ltx:4404 |
| 012030 | chain | amk_transmutator ×– | {+info_way112a -acv_treplo} | reward_random=3,2; reward_money=15000; reward_treasure=true | tm_6012 | configs/misc/cycle_task.ltx:4415 |
| 012031 | chain | wpn_gravigun ×– | {+info_way112a -acv_treplo} | reward_money=25000; reward_treasure=true | tm_6012 | configs/misc/cycle_task.ltx:4425 |
| 012032 | chain | det_artefact_super ×– | {+info_way112a -acv_treplo} | reward_item=arhara_obman27; reward_money=200000; reward_info=acv_ufolog | tm_6012 | configs/misc/cycle_task.ltx:4434 |

## Вендор 013: story 9613

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 013000 | eliminate_lager | les_gigant_ukamn ×– | – | reward_item=ammo_12x70_buck, 2; reward_random=2,1 | tm_0013 | configs/misc/cycle_task.ltx:4448 |
| 013001 | eliminate_lager | av_peshera_krovosos_two ×– | – | reward_item=ammo_12.7x108r; reward_random=6,1,7,1 | tm_0013 | configs/misc/cycle_task.ltx:4455 |
| 013002 | eliminate_lager | bar_monstr_sklady_road ×– | – | reward_random=2,1,6,1 | tm_0013 | configs/misc/cycle_task.ltx:4462 |
| 013003 | eliminate_lager | dar_smart_snork ×– | {+bar_darklab_document_done} | reward_item=ammo_410_buck, 2; reward_random=2,1,6,1 | tm_0013 | configs/misc/cycle_task.ltx:4468 |
| 013004 | eliminate_lager | darkscape_boars_3 ×– | {+val_actor_on_bandits_base} | reward_item=part_winger_liver, 2; reward_random=1,2 | tm_0013 | configs/misc/cycle_task.ltx:4477 |
| 013005 | eliminate_lager | ros_smart_monster4 ×– | {+bar_darklab_document_done} | reward_item=af_mincer_meat; reward_random=1,1 | tm_0013 | configs/misc/cycle_task.ltx:4486 |
| 013006 | eliminate_lager | pri_smart_snork_lair2 ×– | {+pri_stadium_scene_start} | reward_item=ammo_12x70_buck, 2; reward_random=7,1 | tm_0013 | configs/misc/cycle_task.ltx:4495 |
| 013007 | eliminate_lager | rosf_monstr28 ×– | {+atp_propusk_shurup_done} | reward_item=ammo_20x76_buck; reward_money=5000 | tm_0013 | configs/misc/cycle_task.ltx:4504 |
| 013008 | eliminate_lager | agr2_dogs_st_3 ×– | {+bar_darklab_document_done} | reward_item=part_stinger_sting, 2; reward_random=2,1 | tm_0013 | configs/misc/cycle_task.ltx:4513 |
| 013009 | eliminate_lager | zat_monstr13 ×– | {+info_krest_start} | reward_random=3,1,6,1,7,1 | tm_0013 | configs/misc/cycle_task.ltx:4522 |
| 013010 | eliminate_lager | ros_smart_snork1 ×– | {+bar_darklab_document_done} | reward_random=5,1,8,2 | tm_0013 | configs/misc/cycle_task.ltx:4530 |
| 013011 | eliminate_lager | forg_giant ×– | {+lukash_ugroza_done} | reward_item=mozg; reward_random=2,2 | tm_0013 | configs/misc/cycle_task.ltx:4538 |
| 013012 | artefact | af_buliz ×2 | {+bar_darklab_document_done} | reward_item=vodka; reward_random=1,1 | tm_4013 | configs/misc/cycle_task.ltx:4547 |
| 013013 | artefact | art_acumm ×2 | {+bar_darklab_document_done} | reward_item=vodka, 3 | tm_4013 | configs/misc/cycle_task.ltx:4555 |
| 013014 | artefact | af_pudd_1 ×– | {+bar_darklab_document_done} | reward_random=2,1,5,2 | tm_4013 | configs/misc/cycle_task.ltx:4562 |
| 013015 | artefact | af_armor_1 ×– | {+bar_darklab_document_done} | reward_treasure=true | tm_4013 | configs/misc/cycle_task.ltx:4568 |
| 013016 | artefact | af_babka_1 ×– | {+bar_darklab_document_done} | reward_item=part_stinger_sting, 2; reward_random=1,2 | tm_4013 | configs/misc/cycle_task.ltx:4575 |
| 013017 | artefact | af_dik_2 ×– | {+bar_darklab_document_done} | reward_item=part_gnomius; reward_random=2,1,6,1 | tm_4013 | configs/misc/cycle_task.ltx:4583 |
| 013018 | artefact | mutant_psevdodog_cocoon ×– | {+bar_darklab_document_done} | reward_random=2,1,4,1 | tm_4013 | configs/misc/cycle_task.ltx:4591 |
| 013019 | artefact | af_arhara_globus ×– | {+bar_darklab_document_done} | reward_item=ammo_zhekan_izomorf, 2; reward_random=3,1,6,1 | tm_4013 | configs/misc/cycle_task.ltx:4598 |
| 013020 | monster_part | part_psevdogigant_hand ×– | {+bar_darklab_document_done} | reward_random=6,1 | tm_3013 | configs/misc/cycle_task.ltx:4606 |
| 013021 | monster_part | part_krovosos_jaw ×2 | {+bar_darklab_document_done} | reward_item=ammo_40sw_hp; reward_random=2,1 | tm_3013 | configs/misc/cycle_task.ltx:4612 |
| 013022 | monster_part | part_deathclaw_antler ×– | {+bar_darklab_document_done} | reward_random=4,1,6,1 | tm_3013 | configs/misc/cycle_task.ltx:4620 |
| 013023 | monster_part | bezoar ×2 | {+bar_darklab_document_done} | reward_item=exo_outfit | tm_3013 | configs/misc/cycle_task.ltx:4626 |
| 013024 | monster_part | part_zanoza_leg ×– | {+bar_darklab_document_done} | reward_item=drug_booster, ammo_gauss; reward_random=5,1 | tm_3013 | configs/misc/cycle_task.ltx:4634 |
| 013025 | monster_part | part_digitis_biblio ×– | {+bar_darklab_document_done} | reward_random=6,2 | tm_3013 | configs/misc/cycle_task.ltx:4642 |
| 013026 | monster_part | part_hand_kontroler ×3 | {+bar_darklab_document_done} | reward_random=1,1,2,1 | tm_3013 | configs/misc/cycle_task.ltx:4649 |
| 013027 | monster_part | part_parazit ×2 | {+bar_darklab_document_done} | reward_item=ammo_23x76_shrap | tm_3013 | configs/misc/cycle_task.ltx:4657 |
| 013028 | monster_part | part_biomassa_growth ×3 | {+bar_darklab_document_done} | reward_item=wpn_m60 | tm_3013 | configs/misc/cycle_task.ltx:4665 |
| 013029 | find_item | wpn_addon_scope_hanter ×– | {+bar_darklab_document_done} | reward_item=grenade_f1_double; reward_random=2,2 | tm_5013 | configs/misc/cycle_task.ltx:4673 |
| 013030 | find_item | novice_outfit_rain_1 ×– | {+bar_darklab_document_done} | reward_item=ammo_12x70_kart, sigaret, 5; reward_random=5,1 | tm_5013 | configs/misc/cycle_task.ltx:4680 |
| 013031 | find_item | zamok ×2 | {+bar_darklab_document_done} | reward_item=wpn_ak9_m1 | tm_5013 | configs/misc/cycle_task.ltx:4688 |
| 013032 | find_item | svoboda_exoskeleton ×– | {+bar_darklab_document_done} | reward_item=ammo_23x76_shrap, 2 | tm_5013 | configs/misc/cycle_task.ltx:4696 |
| 013033 | find_item | wpn_bm16_m1 ×– | {+bar_darklab_document_done} | reward_treasure=true | tm_5013 | configs/misc/cycle_task.ltx:4703 |
| 013034 | find_item | wpn_mg42 ×– | {+bar_darklab_document_done} | reward_item=af_power | tm_5013 | configs/misc/cycle_task.ltx:4710 |
| 013035 | chain | wpn_knife ×– | {+atak_larger_done} | reward_item=wpn_ak47, ammo_7.62x39_fmj | tm_6013 | configs/misc/cycle_task.ltx:4718 |
| 013036 | chain | wpn_knifa ×– | {+atak_larger_done -acv_treplo} | reward_item=wpn_akm_sk2, ammo_7.62x39_k | tm_6013 | configs/misc/cycle_task.ltx:4727 |
| 013037 | chain | wpn_addon_shtyk_nozh_knife ×– | {+atak_larger_done -acv_treplo} | reward_item=wpn_ak103, ammo_7.92x33_fmj, 2 | tm_6013 | configs/misc/cycle_task.ltx:4736 |
| 013038 | chain | wpn_bat_a ×– | {+atak_larger_done -acv_treplo} | reward_item=wpn_ak105, wpn_pbs-4_silencer | tm_6013 | configs/misc/cycle_task.ltx:4745 |
| 013039 | chain | wpn_bat_b ×– | {+atak_larger_done -acv_treplo} | reward_item=wpn_ak47_otdaca_ves, ammo_7.62x39_k, 2 | tm_6013 | configs/misc/cycle_task.ltx:4754 |
| 013040 | chain | wpn_knif3 ×– | {+atak_larger_done -acv_treplo} | reward_item=wpn_bizon_kol, ammo_9x19_pbp, 5 | tm_6013 | configs/misc/cycle_task.ltx:4763 |
| 013041 | chain | wpn_knife_m ×– | {+atak_larger_done -acv_treplo} | reward_item=wpn_ak108, ammo_5.56x45_gd, 2 | tm_6013 | configs/misc/cycle_task.ltx:4772 |
| 013042 | chain | wpn_6x4_knife ×– | {+atak_larger_done -acv_treplo} | reward_item=wpn_rpk47_m1, ammo_7.62x39_k, 2 | tm_6013 | configs/misc/cycle_task.ltx:4781 |
| 013043 | chain | wpn_elf ×– | {+atak_larger_done -acv_treplo} | reward_item=wpn_akm203_pso, ammo_7.62x39_k | tm_6013 | configs/misc/cycle_task.ltx:4790 |
| 013044 | chain | wpn_sw_hrt ×– | {+atak_larger_done -acv_treplo} | reward_item=wpn_awm, ammo_igl, 2 | tm_6013 | configs/misc/cycle_task.ltx:4799 |
| 013045 | chain | wpn_knifesurv ×– | {+atak_larger_done -acv_treplo} | reward_item=wpn_fn2000, ammo_5.56x45_gd | tm_6013 | configs/misc/cycle_task.ltx:4808 |
| 013046 | chain | wpn_knife_new ×– | {+atak_larger_done -acv_treplo} | reward_item=wpn_val_m1, ammo_9x39_izomorf | tm_6013 | configs/misc/cycle_task.ltx:4817 |
| 013047 | chain | wpn_valor_blade ×– | {+atak_larger_done -acv_treplo} | reward_item=wpn_benelli_m3_short, ammo_12x70_kart | tm_6013 | configs/misc/cycle_task.ltx:4826 |
| 013048 | chain | wpn_bush_tactik ×– | {+atak_larger_done -acv_treplo} | reward_item=wpn_m4, ammo_5.56x45_gd, 2 | tm_6013 | configs/misc/cycle_task.ltx:4835 |
| 013049 | chain | wpn_trench ×– | {+atak_larger_done -acv_treplo} | reward_item=wpn_hk416, ammo_5.56x45_gd, 2 | tm_6013 | configs/misc/cycle_task.ltx:4844 |
| 013050 | chain | wpn_knife_ghost ×– | {+atak_larger_done -acv_treplo} | reward_item=wpn_hk417_sk1, ammo_7.62x51_ap | tm_6013 | configs/misc/cycle_task.ltx:4853 |
| 013051 | chain | wpn_oc4 ×– | {+atak_larger_done -acv_treplo} | reward_item=wpn_zastava_m76, ammo_7.92x57_ap | tm_6013 | configs/misc/cycle_task.ltx:4862 |
| 013052 | chain | wpn_knife_n ×– | {+atak_larger_done -acv_treplo} | reward_item=wpn_lr300_m1, ammo_5.56x45_gd | tm_6013 | configs/misc/cycle_task.ltx:4871 |
| 013053 | chain | wpn_kabar ×– | {+atak_larger_done -acv_treplo} | reward_item=wpn_mp5k | tm_6013 | configs/misc/cycle_task.ltx:4880 |
| 013054 | chain | wpn_sw_bayonet ×– | {+atak_larger_done -acv_treplo} | reward_item=wpn_svd_m3 | tm_6013 | configs/misc/cycle_task.ltx:4889 |
| 013055 | chain | wpn_knif2 ×– | {+atak_larger_done -acv_treplo} | reward_item=wpn_m_134 | tm_6013 | configs/misc/cycle_task.ltx:4898 |
| 013056 | chain | wpn_sword_ksifos ×– | {+atak_larger_done -acv_treplo} | reward_item=wpn_sr25_mk11_mod0_sk1_otdaca_ves | tm_6013 | configs/misc/cycle_task.ltx:4907 |
| 013057 | chain | wpn_shashka ×– | {+atak_larger_done -acv_treplo} | reward_item=wpn_m60_ves | tm_6013 | configs/misc/cycle_task.ltx:4916 |
| 013058 | chain | wpn_kolbasa ×– | {+atak_larger_done -acv_treplo} | reward_item=repair_item_xo, af_life_heart, wpn_m4_tact, af_teleport; reward_info=acv_jigit | tm_6013 | configs/misc/cycle_task.ltx:4925 |

## Вендор 014: story 19812

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 014000 | artefact | af_electra_sparkler ×– | {+aaz_note_done} | reward_item=ammo_9x21_10; reward_random=1,1 | tm_4014 | configs/misc/cycle_task.ltx:4939 |
| 014001 | artefact | af_soul ×– | {+aaz_note_done} | reward_item=ammo_10x25_hp; reward_random=1,1 | tm_4014 | configs/misc/cycle_task.ltx:4946 |
| 014002 | artefact | af_dummy_battery ×– | {+aaz_note_done} | reward_item=ammo_9x19_7h21; reward_random=1,1 | tm_4014 | configs/misc/cycle_task.ltx:4953 |
| 014003 | artefact | af_pudd_2 ×– | {+aaz_note_done} | reward_random=4,2 | tm_4014 | configs/misc/cycle_task.ltx:4960 |
| 014004 | artefact | af_babka_1 ×– | {+aaz_note_done} | reward_random=1,1,2,1 | tm_4014 | configs/misc/cycle_task.ltx:4967 |
| 014005 | find_item | wpn_vihlop ×– | {+aaz_note_done} | reward_item=ammo_12.7x108r | tm_5014 | configs/misc/cycle_task.ltx:4974 |
| 014006 | find_item | wpn_knifa ×– | {+aaz_note_done} | reward_random=1,2,2,1 | tm_5014 | configs/misc/cycle_task.ltx:4981 |
| 014007 | find_item | wpn_svd ×– | {+aaz_note_done} | reward_random=3,1,6,1 | tm_5014 | configs/misc/cycle_task.ltx:4987 |
| 014008 | find_item | wpn_gauss_krayzis ×– | {+aaz_note_done} | reward_random=3,2,5,2 | tm_5014 | configs/misc/cycle_task.ltx:4995 |
| 014009 | kill_stalker | labirint_monolit_respawn_2 ×– | {+aaz_note_done} | reward_random=3,2; reward_money=8000 | tm_2014 | configs/misc/cycle_task.ltx:5003 |
| 014010 | kill_stalker | cit_killer_respawn_1 ×– | {+aaz_note_done} | reward_item=akkumulytor; reward_random=2,1,4,2 | tm_2014 | configs/misc/cycle_task.ltx:5010 |
| 014011 | kill_stalker | bar_dolg_attackers_stop8 ×– | {+aaz_note_done} | reward_item=akkumulytor; reward_treasure=true | tm_2014 | configs/misc/cycle_task.ltx:5017 |
| 014012 | kill_stalker | rad_zombied_respawn_1 ×– | {+aaz_note_done} | reward_random=3,1 | tm_2014 | configs/misc/cycle_task.ltx:5025 |
| 014013 | eliminate_lager | upi_zanoza ×– | {+aaz_note_done} | reward_item=ammo_12.7x108r | tm_0014 | configs/misc/cycle_task.ltx:5032 |
| 014014 | eliminate_lager | upi_zombie ×– | {+aaz_note_done} | reward_random=2,1,4,1,6,1 | tm_0014 | configs/misc/cycle_task.ltx:5039 |
| 014015 | eliminate_lager | zat_stalki10 ×– | {+doki_dimak_done} | reward_item=ammo_8.6x70_ap; reward_random=1,1,6,1 | tm_0014 | configs/misc/cycle_task.ltx:5046 |
| 014016 | eliminate_lager | podzemka_polterburer ×– | {+aaz_note_done} | reward_random=4,2,6,2; reward_money=10000 | tm_0014 | configs/misc/cycle_task.ltx:5053 |
| 014017 | eliminate_lager | x_laba_karlushy ×– | {+aaz_note_done} | reward_item=ammo_408, ammo_17x83; reward_random=7,1 | tm_0014 | configs/misc/cycle_task.ltx:5062 |
| 014018 | eliminate_lager | jup_monstr1 ×– | {+aaz_note_done} | reward_random=2,1,3,1; reward_money=10000 | tm_0014 | configs/misc/cycle_task.ltx:5071 |
| 014019 | eliminate_lager | pri_blackwater_hosp_2korp_1floor ×– | {+aaz_note_done} | reward_random=3,2; reward_money=10000 | tm_0014 | configs/misc/cycle_task.ltx:5080 |
| 014020 | monster_part | part_hand_kontroler ×3 | {+aaz_note_done} | reward_item=medkit_army; reward_random=2,2 | tm_3014 | configs/misc/cycle_task.ltx:5088 |
| 014021 | monster_part | part_fracture_hand ×3 | {+aaz_note_done} | reward_random=2,1,6,1 | tm_3014 | configs/misc/cycle_task.ltx:5096 |
| 014022 | monster_part | part_vypolzen_hrebet ×3 | {+aaz_note_done} | reward_item=ammo_7.62x54r; reward_random=2,1 | tm_3014 | configs/misc/cycle_task.ltx:5103 |
| 014023 | monster_part | part_deathclaw_antler ×2 | {+aaz_note_done} | reward_random=4,3 | tm_3014 | configs/misc/cycle_task.ltx:5112 |
| 014024 | chain | wpn_gauss ×5 | {+aaz_note_done -acv_treplo} | reward_item=wpn_addon_sil_86, ammo_8.6x70_ap, 3; reward_money=15000 | tm_6014 | configs/misc/cycle_task.ltx:5120 |
| 014025 | chain | ammo_gauss ×50 | {+aaz_note_done -acv_treplo} | reward_item=mutant_bibliotekar_cocoon; reward_money=20000 | tm_6014 | configs/misc/cycle_task.ltx:5131 |
| 014026 | chain | ammo_super_gauss ×40 | {+aaz_note_done -acv_treplo} | reward_item=mutant_deathclaw_cocoon; reward_money=20000 | tm_6014 | configs/misc/cycle_task.ltx:5141 |
| 014027 | chain | wpn_dark_gauss ×– | {+aaz_note_done -acv_treplo} | reward_item=af_pylesos, af_sandstown | tm_6014 | configs/misc/cycle_task.ltx:5151 |
| 014028 | chain | wpn_gauss2a ×– | {+aaz_note_done -acv_treplo} | reward_item=nano_outfit | tm_6014 | configs/misc/cycle_task.ltx:5160 |
| 014029 | chain | wpn_gauss_ves ×– | {+aaz_note_done -acv_treplo} | reward_item=wpn_sword_ksifos | tm_6014 | configs/misc/cycle_task.ltx:5169 |
| 014030 | chain | wpn_gauss_krayzis ×– | {+aaz_note_done -acv_treplo} | reward_item=wpn_kabar, af_power_3 | tm_6014 | configs/misc/cycle_task.ltx:5178 |
| 014031 | chain | wpn_gungauss_gp ×– | {+aaz_note_done -acv_treplo} | reward_item=af_shipovnik | tm_6014 | configs/misc/cycle_task.ltx:5187 |
| 014032 | chain | wpn_hostel ×– | {+aaz_note_done -acv_treplo} | reward_item=af_oasis_heart, det_artefact_super, af_teleport; reward_money=100000; reward_info=acv_luchnik | tm_6014 | configs/misc/cycle_task.ltx:5196 |

## Вендор 015: story 9903

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 015000 | eliminate_lager | sak_esc_lager ×– | {+bar_darklab_document_done} | reward_item=detonator; reward_random=1,1,8,1 | tm_0015 | configs/misc/cycle_task.ltx:5211 |
| 015001 | eliminate_lager | darkscape_flesh_5 ×– | {+bar_darklab_document_done} | reward_item=medkit_army; reward_random=2,2,6,1 | tm_0015 | configs/misc/cycle_task.ltx:5218 |
| 015002 | eliminate_lager | agr_u_bloodsucker ×– | {+bar_darklab_document_done} | reward_item=vodka; reward_random=2,1 | tm_0015 | configs/misc/cycle_task.ltx:5226 |
| 015003 | eliminate_lager | agr_rush ×– | {+bar_darklab_document_done} | reward_item=ammo_12x70_buck, amk_metka, 2 | tm_0015 | configs/misc/cycle_task.ltx:5234 |
| 015004 | eliminate_lager | rosf_bandit_village ×– | {+atp_propusk_shurup_done} | reward_item=lastday_outfit; reward_random=1,2,6,1 | tm_0015 | configs/misc/cycle_task.ltx:5242 |
| 015005 | eliminate_lager | cave_snorki_vagonetka ×– | {+bar_darklab_document_done} | reward_item=medkit_scientic; reward_random=1,1,2,1 | tm_0015 | configs/misc/cycle_task.ltx:5250 |
| 015006 | eliminate_lager | forg_snork ×– | {+lukash_ugroza_done} | reward_treasure=true | tm_0015 | configs/misc/cycle_task.ltx:5259 |
| 015007 | eliminate_lager | rosf_monstr12 ×– | {+atp_propusk_shurup_done} | reward_item=freedom_scientific_outfit | tm_0015 | configs/misc/cycle_task.ltx:5267 |
| 015008 | kill_stalker | pri_respawn_military ×– | {+bar_deactivate_radar_done} | reward_random=4,2 | tm_2015 | configs/misc/cycle_task.ltx:5275 |
| 015009 | kill_stalker | rad_zombied_respawn_2 ×– | {+bar_darklab_document_done} | reward_item=wpn_pk-a_scope; reward_random=8,2 | tm_2015 | configs/misc/cycle_task.ltx:5281 |
| 015010 | kill_stalker | stalker_ki_antigas_2 ×– | {+bar_darklab_document_done} | reward_random=4,2 | tm_2015 | configs/misc/cycle_task.ltx:5288 |
| 015011 | kill_stalker | val_bandit_respawn_3 ×– | {+bar_darklab_document_done} | reward_item=stalker_outfit_v1; reward_random=1,1,5,1 | tm_2015 | configs/misc/cycle_task.ltx:5295 |
| 015012 | kill_stalker | stalker_bandit_12 ×– | {+bar_darklab_document_done} | reward_item=wpn_addon_scope_1p78 | tm_2015 | configs/misc/cycle_task.ltx:5303 |
| 015013 | kill_stalker | ros_killer_respawn_2 ×– | {+bar_darklab_document_done} | reward_item=antizombie | tm_2015 | configs/misc/cycle_task.ltx:5310 |
| 015014 | monster_part | part_spleen_rat ×10 | – | reward_item=bomba_mina_n; reward_random=1,1,8,1 | tm_3015 | configs/misc/cycle_task.ltx:5317 |
| 015015 | monster_part | part_poltergeist_glas ×2 | – | reward_item=wpn_addon_sil_57; reward_random=1,1 | tm_3015 | configs/misc/cycle_task.ltx:5324 |
| 015016 | monster_part | part_vypolzen_hrebet ×4 | – | reward_item=nv_bad | tm_3015 | configs/misc/cycle_task.ltx:5331 |
| 015017 | monster_part | part_krovosos_red_jaw ×– | – | reward_treasure=true | tm_3015 | configs/misc/cycle_task.ltx:5338 |
| 015018 | artefact | af_soul ×– | – | reward_random=2,1 | tm_4015 | configs/misc/cycle_task.ltx:5344 |
| 015019 | artefact | mutant_cat_cocoon ×– | – | reward_item=medkit_army, amk_metka, 2; reward_random=4,1 | tm_4015 | configs/misc/cycle_task.ltx:5349 |
| 015020 | artefact | af_pudd_3 ×– | – | reward_random=3,2 | tm_4015 | configs/misc/cycle_task.ltx:5355 |
| 015021 | artefact | af_kol_2 ×– | – | reward_random=2,2,5,1 | tm_4015 | configs/misc/cycle_task.ltx:5361 |
| 015022 | artefact | af_dummy_spring_red ×2 | – | reward_item=wpn_oc4 | tm_4015 | configs/misc/cycle_task.ltx:5367 |
| 015023 | find_item | ammo_10x25_fmj ×3 | – | reward_item=antizombie; reward_random=5,1 | tm_5015 | configs/misc/cycle_task.ltx:5374 |
| 015024 | find_item | wpn_sks_s ×– | – | reward_item=caps_electra | tm_5015 | configs/misc/cycle_task.ltx:5381 |
| 015025 | find_item | wpn_sig_m1 ×– | – | reward_random=4,2 | tm_5015 | configs/misc/cycle_task.ltx:5386 |
| 015026 | find_item | wpn_ba5short ×– | – | reward_random=4,2 | tm_5015 | configs/misc/cycle_task.ltx:5391 |
| 015027 | find_item | wpn_aek971 ×– | – | reward_item=ammo_7.62x54_izomorf; reward_random=3,1 | tm_5015 | configs/misc/cycle_task.ltx:5398 |
| 015028 | find_item | wpn_mp5pdw ×10 | – | reward_item=af_power_3 | tm_5015 | configs/misc/cycle_task.ltx:5405 |
| 015029 | chain | wpn_pkm ×6 | {+sidor_chip} | reward_item=wpn_addon_sil_127,  wpn_addon_scope_m1; reward_money=6000 | tm_6015 | configs/misc/cycle_task.ltx:5414 |
| 015030 | chain | wpn_m60 ×6 | {+sidor_chip} | reward_item=wpn_addon_sil_sr25, wpn_addon_acog_r; reward_money=8000 | tm_6015 | configs/misc/cycle_task.ltx:5425 |
| 015031 | chain | wpn_peceneg ×6 | {+sidor_chip} | reward_item=wpn_addon_sil_93, wpn_addon_scope_pks07; reward_money=10000 | tm_6015 | configs/misc/cycle_task.ltx:5436 |
| 015032 | chain | wpn_m249 ×3 | {+sidor_chip} | reward_item=wpn_addon_sil_86, wpn_scope_lepoid; reward_money=8000 | tm_6015 | configs/misc/cycle_task.ltx:5447 |
| 015033 | chain | wpn_mg42 ×3 | {+sidor_chip} | reward_item=wpn_addon_9x39silencer, wpn_addon_optik; reward_money=8000 | tm_6015 | configs/misc/cycle_task.ltx:5458 |
| 015034 | chain | wpn_mp5k ×3 | {+sidor_chip} | reward_item=wpn_9mm_nato_silencer, wpn_addon_scope_hanter; reward_money=8000 | tm_6015 | configs/misc/cycle_task.ltx:5469 |
| 015035 | chain | wpn_m_134 ×2 | {+sidor_chip} | reward_item=wpn_kollim, wpn_kollim_sig; reward_money=10000 | tm_6015 | configs/misc/cycle_task.ltx:5480 |
| 015036 | chain | wpn_m134 ×– | {+sidor_chip} | reward_item=science_teleport; reward_money=12000 | tm_6015 | configs/misc/cycle_task.ltx:5491 |
| 015037 | chain | wpn_pkm_m1 ×– | {+sidor_chip} | reward_item=science_teleport2; reward_money=12500 | tm_6015 | configs/misc/cycle_task.ltx:5501 |
| 015038 | chain | wpn_kord ×– | {+sidor_chip} | reward_item=arhara_tele; reward_money=15000 | tm_6015 | configs/misc/cycle_task.ltx:5511 |
| 015039 | chain | wpn_kord_m1 ×– | {+sidor_chip} | reward_item=cube_chip, wpn_spas23, repair_item_xo, af_teleport, ammo_vog-25sg, 5; reward_info=acv_gunner | tm_6015 | configs/misc/cycle_task.ltx:5521 |

## Вендор 016: story 21005

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 016000 | chain | wpn_vepr545 ×– | {+find_akill -acv_treplo} | reward_item=af_pudd_3 | tm_6016 | configs/misc/cycle_task.ltx:5535 |
| 016001 | chain | wpn_cz550 ×– | {+find_akill -acv_treplo} | reward_item=af_kol_4 | tm_6016 | configs/misc/cycle_task.ltx:5544 |
| 016002 | chain | wpn_svd_col ×– | {+find_akill -acv_treplo} | reward_item=af_babka_4 | tm_6016 | configs/misc/cycle_task.ltx:5553 |
| 016003 | chain | wpn_awp_m1 ×– | {+find_akill -acv_treplo} | reward_item=af_vyvert_green | tm_6016 | configs/misc/cycle_task.ltx:5562 |
| 016004 | chain | wpn_svu_m2 ×– | {+find_akill -acv_treplo} | reward_item=mutant_bibliotekar_cocoon, mutant_deathclaw_cocoon | tm_6016 | configs/misc/cycle_task.ltx:5571 |
| 016005 | chain | wpn_scar_snip ×– | {+find_akill -acv_treplo} | reward_item=ammo_7.62x54_izomorf, 5 | tm_6016 | configs/misc/cycle_task.ltx:5580 |
| 016006 | chain | wpn_hk417_792 ×– | {+find_akill -acv_treplo} | reward_item=ammo_7.92x57_ap, 5 | tm_6016 | configs/misc/cycle_task.ltx:5589 |
| 016007 | chain | wpn_trg42 ×– | {+find_akill -acv_treplo} | reward_item=ammo_93x64_ap, 2, ammo_balon, 2 | tm_6016 | configs/misc/cycle_task.ltx:5598 |
| 016008 | chain | wpn_cs5_m2 ×– | {+find_akill -acv_treplo} | reward_item=ammo_23x76_shrap, af_spirit_4 | tm_6016 | configs/misc/cycle_task.ltx:5607 |
| 016009 | chain | wpn_cs5_m1 ×– | {+find_akill -acv_treplo} | reward_item=ammo_23x76_shrap, af_pudd_4 | tm_6016 | configs/misc/cycle_task.ltx:5616 |
| 016010 | chain | wpn_scar_cry ×– | {+find_akill -acv_treplo} | reward_item=ammo_17x83, ammo_9x39_izomorf, 2 | tm_6016 | configs/misc/cycle_task.ltx:5625 |
| 016011 | chain | wpn_m98b ×– | {+find_akill -acv_treplo} | reward_item=ammo_23x76_shrap, af_life_heart | tm_6016 | configs/misc/cycle_task.ltx:5634 |
| 016012 | chain | wpn_orsis_t5000 ×– | {+find_akill -acv_treplo} | reward_item=af_black_angel | tm_6016 | configs/misc/cycle_task.ltx:5643 |
| 016013 | chain | wpn_awm_f ×– | {+find_akill -acv_treplo} | reward_item=ammo_12.7x108, af_gold_mincer_meat | tm_6016 | configs/misc/cycle_task.ltx:5652 |
| 016014 | chain | wpn_msr ×– | {+find_akill -acv_treplo} | reward_item=exo_lastday_outfit, ammo_408, 2 | tm_6016 | configs/misc/cycle_task.ltx:5661 |
| 016015 | chain | wpn_sr338 ×– | {+find_akill -acv_treplo} | reward_item=af_armor_4, ammo_8.6x70_ap, 2 | tm_6016 | configs/misc/cycle_task.ltx:5670 |
| 016016 | chain | wpn_orsis_lm ×– | {+find_akill -acv_treplo} | reward_item=af_dik_4, ammo_408, 2 | tm_6016 | configs/misc/cycle_task.ltx:5679 |
| 016017 | chain | wpn_cheytac ×– | {+find_akill -acv_treplo} | reward_item=exo_doktor_outfit; reward_money=50000; reward_info=acv_likvidator | tm_6016 | configs/misc/cycle_task.ltx:5688 |

## Вендор 017: story 9899

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 017000 | monster_part | part_zombie_hand ×5 | {+hand_otdan} | reward_item=ammo_410_buck; reward_random=5,1,8,1 | tm_3017 | configs/misc/cycle_task.ltx:5703 |
| 017001 | monster_part | part_zombie_hand ×7 | {+hand_otdan} | reward_item=ammo_12x70_buck; reward_random=1,1,8,1 | tm_3017 | configs/misc/cycle_task.ltx:5711 |
| 017002 | monster_part | part_zombie_hand ×8 | {+hand_otdan} | reward_item=ammo_12x70_kart; reward_random=1,2 | tm_3017 | configs/misc/cycle_task.ltx:5719 |
| 017003 | monster_part | part_zombie_hand ×10 | {+hand_otdan} | reward_item=ammo_zhekan_izomorf; reward_random=2,1,5,1 | tm_3017 | configs/misc/cycle_task.ltx:5727 |
| 017004 | monster_part | part_zombie_hand ×12 | {+hand_otdan} | reward_item=af_babka_2; reward_random=1,1,5,1 | tm_3017 | configs/misc/cycle_task.ltx:5735 |
| 017005 | monster_part | part_zombie_hand ×15 | {+hand_otdan} | reward_item=af_cry_3; reward_random=1,1,4,1 | tm_3017 | configs/misc/cycle_task.ltx:5743 |
| 017006 | monster_part | part_zombie_hand ×18 | {+hand_otdan} | reward_item=af_pudd_3; reward_random=1,1,4,1 | tm_3017 | configs/misc/cycle_task.ltx:5752 |
| 017007 | monster_part | part_zombie_hand ×20 | {+hand_otdan} | reward_item=af_kol_3; reward_random=2,1,4,1 | tm_3017 | configs/misc/cycle_task.ltx:5761 |
| 017008 | monster_part | part_zombie_hand ×22 | {+hand_otdan} | reward_item=af_dik_3; reward_random=2,1,4,1 | tm_3017 | configs/misc/cycle_task.ltx:5770 |
| 017009 | monster_part | part_zombie_hand ×25 | {+hand_otdan} | reward_item=af_spirit_3; reward_random=2,1,4,1 | tm_3017 | configs/misc/cycle_task.ltx:5779 |
| 017010 | monster_part | part_zombie_hand ×28 | {+hand_otdan} | reward_item=af_kol_4; reward_random=2,2 | tm_3017 | configs/misc/cycle_task.ltx:5788 |
| 017011 | monster_part | part_zombie_hand ×30 | {+hand_otdan} | reward_item=af_pudd_4; reward_random=2,2 | tm_3017 | configs/misc/cycle_task.ltx:5797 |
| 017012 | monster_part | part_zombie_hand ×32 | {+hand_otdan} | reward_item=af_armor_4; reward_random=2,1,3,1 | tm_3017 | configs/misc/cycle_task.ltx:5806 |
| 017013 | monster_part | part_zombie_hand ×35 | {+hand_otdan} | reward_item=af_dik_4; reward_random=2,1,3,1 | tm_3017 | configs/misc/cycle_task.ltx:5815 |
| 017014 | monster_part | part_zombie_hand ×38 | {+hand_otdan} | reward_item=af_babka_4; reward_random=2,1,3,1 | tm_3017 | configs/misc/cycle_task.ltx:5824 |
| 017015 | monster_part | part_zombie_hand ×40 | {+hand_otdan} | reward_item=af_spirit_4; reward_random=3,2 | tm_3017 | configs/misc/cycle_task.ltx:5833 |
| 017016 | chain | wpn_pm ×10 | {+hand_otdan -acv_treplo} | reward_item=ammo_5.7x28_ap, ammo_357_hp_mag, ammo_40sw_hp; reward_money=10000 | tm_6017 | configs/misc/cycle_task.ltx:5842 |
| 017017 | chain | wpn_ak74 ×10 | {+hand_otdan -acv_treplo} | reward_item=ammo_44mag_ap, ammo_10x25_hp, ammo_50ae_hp; reward_money=15000 | tm_6017 | configs/misc/cycle_task.ltx:5852 |
| 017018 | chain | wpn_akm_sk2 ×5 | {+hand_otdan -acv_treplo} | reward_item=ammo_357_hp_mag, ammo_500; reward_money=12000 | tm_6017 | configs/misc/cycle_task.ltx:5862 |
| 017019 | chain | wpn_aks47 ×3 | {+hand_otdan -acv_treplo} | reward_item=ammo_5.7x28_ap, ammo_40sw_ap; reward_money=5000 | tm_6017 | configs/misc/cycle_task.ltx:5872 |
| 017020 | chain | wpn_akms ×3 | {+hand_otdan -acv_treplo} | reward_item=ammo_44mag_ap, ammo_500; reward_money=6000 | tm_6017 | configs/misc/cycle_task.ltx:5882 |
| 017021 | chain | wpn_sks_s ×2 | {+hand_otdan -acv_treplo} | reward_item=ammo_357_hp_mag, ammo_9x21_11; reward_money=5000 | tm_6017 | configs/misc/cycle_task.ltx:5892 |
| 017022 | chain | wpn_rpk47_m1 ×2 | {+hand_otdan -acv_treplo} | reward_item=ammo_10x25_hp, ammo_50ae_fmj; reward_money=6000 | tm_6017 | configs/misc/cycle_task.ltx:5902 |
| 017023 | chain | wpn_rpg7 ×2 | {+hand_otdan -acv_treplo} | reward_item=ammo_44mag_ap, ammo_500; reward_money=7000 | tm_6017 | configs/misc/cycle_task.ltx:5912 |
| 017024 | chain | wpn_rpd44 ×2 | {+hand_otdan -acv_treplo} | reward_item=amk_metka, 3; reward_money=8000 | tm_6017 | configs/misc/cycle_task.ltx:5922 |
| 017025 | chain | wpn_svd ×2 | {+hand_otdan -acv_treplo} | reward_item=amk_metka, 4; reward_money=9000 | tm_6017 | configs/misc/cycle_task.ltx:5932 |
| 017026 | chain | wpn_rg-6 ×– | {+hand_otdan -acv_treplo} | reward_item=amk_metka, 5; reward_money=10000 | tm_6017 | configs/misc/cycle_task.ltx:5942 |
| 017027 | chain | wpn_akm203_pso ×– | {+hand_otdan -acv_treplo} | reward_item=af_phantom, wpn_kuvalda,  wpn_m93r, acumm; reward_info=acv_povstanec | tm_6017 | configs/misc/cycle_task.ltx:5951 |

## Вендор 018: story 19815

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 018000 | chain | ammo_9x18_fmj ×5 | {+alexandrych_box_done -acv_treplo} | reward_item=ammo_9x18_pmm, 2, grenade_rgd5 | tm_6018 | configs/misc/cycle_task.ltx:5964 |
| 018001 | chain | ammo_9x19_fmj ×5 | {+alexandrych_box_done -acv_treplo} | reward_item=ammo_9x19_pbp, 2, grenade_f1 | tm_6018 | configs/misc/cycle_task.ltx:5973 |
| 018002 | chain | ammo_7.62x25_p ×5 | {+alexandrych_box_done -acv_treplo} | reward_item=ammo_7.62x25_ps, 2, grenade_f1_double | tm_6018 | configs/misc/cycle_task.ltx:5982 |
| 018003 | chain | ammo_11.43x23_fmj ×5 | {+alexandrych_box_done -acv_treplo} | reward_item=ammo_11.43x23_hydro, 2, grenade_m61 | tm_6018 | configs/misc/cycle_task.ltx:5991 |
| 018004 | chain | ammo_5.45x39_fmj ×5 | {+alexandrych_box_done -acv_treplo} | reward_item=ammo_5.45x39_ap, 2, ammo_vog-25 | tm_6018 | configs/misc/cycle_task.ltx:6000 |
| 018005 | chain | ammo_5.56x45_ss190 ×5 | {+alexandrych_box_done -acv_treplo} | reward_item=ammo_5.56x45_ap, 2, ammo_m209 | tm_6018 | configs/misc/cycle_task.ltx:6009 |
| 018006 | chain | ammo_9x39_pab9 ×5 | {+alexandrych_box_done -acv_treplo} | reward_item=ammo_9x39_ap, 2, grenade_rgd5, 2 | tm_6018 | configs/misc/cycle_task.ltx:6018 |
| 018007 | chain | ammo_5.7x28_ap ×5 | {+alexandrych_box_done -acv_treplo} | reward_item=ammo_5.7x28_ss190, 2, grenade_f1 | tm_6018 | configs/misc/cycle_task.ltx:6027 |
| 018008 | chain | ammo_7.62x39_fmj ×5 | {+alexandrych_box_done -acv_treplo} | reward_item=ammo_7.62x39_ap, 2, ammo_vog-25p, 2 | tm_6018 | configs/misc/cycle_task.ltx:6036 |
| 018009 | chain | ammo_7.92x33_fmj ×5 | {+alexandrych_box_done -acv_treplo} | reward_item=ammo_7.92x33_ap, 2, grenade_f1_double | tm_6018 | configs/misc/cycle_task.ltx:6045 |
| 018010 | chain | ammo_357_hp_mag ×5 | {+alexandrych_box_done -acv_treplo} | reward_item=ammo_357_ap_mag, 2, grenade_f1 | tm_6018 | configs/misc/cycle_task.ltx:6054 |
| 018011 | chain | ammo_7.62x51_fmj ×5 | {+alexandrych_box_done -acv_treplo} | reward_item=ammo_7.62x51_ap, 2, grenade_m61 | tm_6018 | configs/misc/cycle_task.ltx:6063 |
| 018012 | chain | ammo_7.62x54_7h1 ×5 | {+alexandrych_box_done -acv_treplo} | reward_item=ammo_7.62x54_ap, 2, ammo_vog-25p | tm_6018 | configs/misc/cycle_task.ltx:6072 |
| 018013 | chain | ammo_7.92x57_fmj ×5 | {+alexandrych_box_done -acv_treplo} | reward_item=ammo_7.92x57_ap, 2, grenade_7643b | tm_6018 | configs/misc/cycle_task.ltx:6081 |
| 018014 | chain | ammo_40sw_hp ×5 | {+alexandrych_box_done -acv_treplo} | reward_item=ammo_40sw_ap, 2, grenade_f1_double | tm_6018 | configs/misc/cycle_task.ltx:6090 |
| 018015 | chain | ammo_9x21_11 ×5 | {+alexandrych_box_done -acv_treplo} | reward_item=ammo_9x21_10, 2, grenade_f1_double | tm_6018 | configs/misc/cycle_task.ltx:6099 |
| 018016 | chain | ammo_10x25_fmj ×5 | {+alexandrych_box_done -acv_treplo} | reward_item=ammo_10x25_hp, 2, grenade_f1_double | tm_6018 | configs/misc/cycle_task.ltx:6108 |
| 018017 | chain | ammo_44mag_hp ×5 | {+alexandrych_box_done -acv_treplo} | reward_item=ammo_44mag_ap, 2, grenade_he | tm_6018 | configs/misc/cycle_task.ltx:6117 |
| 018018 | chain | ammo_12x70_buck ×5 | {+alexandrych_box_done -acv_treplo} | reward_item=grenade_fb, ammo_20x85, 2 | tm_6018 | configs/misc/cycle_task.ltx:6126 |
| 018019 | chain | ammo_410_buck ×5 | {+alexandrych_box_done -acv_treplo} | reward_item=grenade_sg, ammo_kumul_82, 2 | tm_6018 | configs/misc/cycle_task.ltx:6135 |
| 018020 | chain | ammo_50ae_fmj ×5 | {+alexandrych_box_done -acv_treplo} | reward_item=ammo_50ae_hp, 2, bomba_big, 2 | tm_6018 | configs/misc/cycle_task.ltx:6144 |
| 018021 | chain | ammo_93x64_sp ×5 | {+alexandrych_box_done -acv_treplo} | reward_item=ammo_93x64_ap, 2, ammo_20x85 | tm_6018 | configs/misc/cycle_task.ltx:6153 |
| 018022 | chain | ammo_12.7x55_fmj ×5 | {+alexandrych_box_done -acv_treplo} | reward_item=wpn_ak74m_tact, wpn_glock40, af_power_1, arhara_obman41; reward_info=acv_zavhoz | tm_6018 | configs/misc/cycle_task.ltx:6162 |

## Вендор 019: story 19810

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 019000 | artefact | af_spirit_2 ×– | – | reward_item=ammo_7.62x51_ap, 2; reward_random=6,1 | tm_4019 | configs/misc/cycle_task.ltx:6176 |
| 019001 | artefact | af_spirit_3 ×– | – | reward_treasure=true | tm_4019 | configs/misc/cycle_task.ltx:6182 |
| 019002 | artefact | af_spirit_4 ×– | – | reward_item=wpn_fn2000_old; reward_treasure=true | tm_4019 | configs/misc/cycle_task.ltx:6188 |
| 019003 | chain | wpn_sw_mp ×– | {+bar_deactivate_radar_done -acv_treplo} | reward_money=5000; reward_treasure=true | tm_6019 | configs/misc/cycle_task.ltx:6196 |
| 019004 | chain | wpn_nagan_of ×– | {+bar_deactivate_radar_done -acv_treplo} | reward_money=5500; reward_treasure=true | tm_6019 | configs/misc/cycle_task.ltx:6206 |
| 019005 | chain | wpn_mateba ×– | {+bar_deactivate_radar_done -acv_treplo} | reward_money=6000; reward_treasure=true | tm_6019 | configs/misc/cycle_task.ltx:6216 |
| 019006 | chain | wpn_mp412 ×– | {+bar_deactivate_radar_done -acv_treplo} | reward_money=7000; reward_treasure=true | tm_6019 | configs/misc/cycle_task.ltx:6226 |
| 019007 | chain | wpn_raging_bull ×– | {+bar_deactivate_radar_done -acv_treplo} | reward_money=8000; reward_treasure=true | tm_6019 | configs/misc/cycle_task.ltx:6236 |
| 019008 | chain | wpn_colt_piton ×– | {+bar_deactivate_radar_done -acv_treplo} | reward_money=9000; reward_treasure=true | tm_6019 | configs/misc/cycle_task.ltx:6246 |
| 019009 | chain | wpn_sw ×– | {+bar_deactivate_radar_done -acv_treplo} | reward_money=10000; reward_treasure=true | tm_6019 | configs/misc/cycle_task.ltx:6256 |
| 019010 | chain | wpn_taurus_judge ×– | {+bar_deactivate_radar_done -acv_treplo} | reward_money=11000; reward_treasure=true | tm_6019 | configs/misc/cycle_task.ltx:6266 |
| 019011 | chain | wpn_anaconda ×– | {+bar_deactivate_radar_done -acv_treplo} | reward_money=12000; reward_treasure=true | tm_6019 | configs/misc/cycle_task.ltx:6276 |
| 019012 | chain | wpn_sw500 ×– | {+bar_deactivate_radar_done -acv_treplo} | reward_item=af_kletka, af_fallen_angel, af_propeller; reward_info=acv_cowboy | tm_6019 | configs/misc/cycle_task.ltx:6286 |

## Вендор 020: story 19820

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 020000 | chain | wpn_fist_c1 ×– | {+lomonosovu_na_varlabe -acv_treplo} | reward_item=art_acumm, 3, af_dik_2 | tm_6020 | configs/misc/cycle_task.ltx:6300 |
| 020001 | chain | wpn_fist_c2 ×– | {+lomonosovu_na_varlabe -acv_treplo} | reward_item=art_acumm, 5, af_vyvert_green | tm_6020 | configs/misc/cycle_task.ltx:6308 |
| 020002 | chain | wpn_fist_c3 ×– | {+lomonosovu_na_varlabe -acv_treplo} | reward_item=art_acumm, 6, af_spirit_4 | tm_6020 | configs/misc/cycle_task.ltx:6316 |
| 020003 | chain | wpn_fist_c4 ×– | {+lomonosovu_na_varlabe -acv_treplo} | reward_item=amk_transmutator; reward_info=acv_estet | tm_6020 | configs/misc/cycle_task.ltx:6324 |

## Вендор 021: story 571

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 021000 | artefact | mutant_cat_cocoon ×– | – | reward_item=medkit_scientic, antirad; reward_random=4,1 | tm_4021 | configs/misc/cycle_task.ltx:6337 |
| 021001 | artefact | mutant_zombie_cocoon ×– | – | reward_random=4,2 | tm_4021 | configs/misc/cycle_task.ltx:6343 |
| 021002 | artefact | mutant_tushkano_cocoon ×– | – | reward_random=1,1,8,2 | tm_4021 | configs/misc/cycle_task.ltx:6348 |
| 021003 | artefact | mutant_flesh_cocoon ×– | – | reward_random=1,2 | tm_4021 | configs/misc/cycle_task.ltx:6353 |
| 021004 | artefact | mutant_dog_cocoon ×– | – | reward_random=1,2 | tm_4021 | configs/misc/cycle_task.ltx:6358 |
| 021005 | artefact | mutant_boar_cocoon ×– | – | reward_random=5,2 | tm_4021 | configs/misc/cycle_task.ltx:6363 |
| 021006 | artefact | mutant_psydog_cocoon ×– | – | reward_random=2,1,4,1 | tm_4021 | configs/misc/cycle_task.ltx:6369 |
| 021007 | artefact | mutant_psevdodog_cocoon ×– | – | reward_random=1,3 | tm_4021 | configs/misc/cycle_task.ltx:6375 |
| 021008 | artefact | mutant_tarakan_cocoon ×– | – | reward_random=8,2 | tm_4021 | configs/misc/cycle_task.ltx:6381 |
| 021009 | artefact | mutant_fracture_cocoon ×– | – | reward_random=1,2 | tm_4021 | configs/misc/cycle_task.ltx:6387 |
| 021010 | artefact | mutant_rat_cocoon ×– | – | reward_random=8,2 | tm_4021 | configs/misc/cycle_task.ltx:6393 |
| 021011 | artefact | mutant_poltergeist_cocoon ×– | – | reward_item=wpn_mossberg590 | tm_4021 | configs/misc/cycle_task.ltx:6399 |
| 021012 | artefact | mutant_snork_cocoon ×– | – | reward_random=1,1,4,1 | tm_4021 | configs/misc/cycle_task.ltx:6405 |
| 021013 | artefact | mutant_controller_cocoon ×– | – | reward_random=4,2,6,1 | tm_4021 | configs/misc/cycle_task.ltx:6411 |
| 021014 | artefact | mutant_burer_cocoon ×– | – | reward_random=4,2 | tm_4021 | configs/misc/cycle_task.ltx:6417 |
| 021015 | artefact | mutant_krovosos_cocoon ×– | – | reward_random=3,2 | tm_4021 | configs/misc/cycle_task.ltx:6423 |
| 021016 | artefact | mutant_tarakan2_cocoon ×– | – | reward_random=1,1,5,2 | tm_4021 | configs/misc/cycle_task.ltx:6429 |
| 021017 | artefact | mutant_gigant_cocoon ×– | – | reward_random=1,1,6,2 | tm_4021 | configs/misc/cycle_task.ltx:6435 |
| 021018 | artefact | mutant_chimera_cocoon ×– | – | reward_random=3,1,6,1 | tm_4021 | configs/misc/cycle_task.ltx:6441 |
| 021019 | artefact | mutant_bibliotekar_cocoon ×– | – | reward_item=ammo_17x83 | tm_4021 | configs/misc/cycle_task.ltx:6447 |
| 021020 | artefact | mutant_deathclaw_cocoon ×– | – | reward_item=ammo_23x76_shrap | tm_4021 | configs/misc/cycle_task.ltx:6453 |
| 021021 | artefact | mutant_babka_cocoon ×– | – | reward_item=ammo_balon, ammo_7.62x54_izomorf | tm_4021 | configs/misc/cycle_task.ltx:6459 |
| 021022 | artefact | mutant_bloodsucker_cocoon ×– | – | reward_item=ammo_23x76_shrap, ammo_12.7x108r | tm_4021 | configs/misc/cycle_task.ltx:6465 |
| 021023 | chain | outfit_soldier_m1 ×2 | {-acv_treplo} | reward_item=ammo_5.45x39_fmj, ammo_vog-25p, 2 | tm_6021 | configs/misc/cycle_task.ltx:6471 |
| 021024 | chain | specops_outfit ×2 | {-acv_treplo} | reward_item=grenade_he, ammo_5.45x39_ap, 2 | tm_6021 | configs/misc/cycle_task.ltx:6481 |
| 021025 | chain | killer_outfit ×2 | {-acv_treplo} | reward_item=ammo_9x19_7h21, ammo_vog-25p, 3 | tm_6021 | configs/misc/cycle_task.ltx:6491 |
| 021026 | chain | bandit_master_outfit ×2 | {-acv_treplo} | reward_item=ammo_5.45x39_fmj, 3 | tm_6021 | configs/misc/cycle_task.ltx:6501 |
| 021027 | chain | bandit_veteran_outfit ×2 | {-acv_treplo} | reward_item=ammo_7.62x39_fmj, 2 | tm_6021 | configs/misc/cycle_task.ltx:6511 |
| 021028 | chain | exo_bandit_outfit ×2 | {-acv_treplo} | reward_item=grenade_7643b, ammo_7.92x33_ap, 2 | tm_6021 | configs/misc/cycle_task.ltx:6521 |
| 021029 | chain | exo_outfit ×2 | {-acv_treplo} | reward_item=ammo_7.62x54r, ammo_7.62x54_7h1, 2 | tm_6021 | configs/misc/cycle_task.ltx:6531 |
| 021030 | chain | killer_blue_exoskeleton ×2 | {-acv_treplo} | reward_item=grenade_fb, ammo_5.56x45_gd, 2 | tm_6021 | configs/misc/cycle_task.ltx:6541 |
| 021031 | chain | scientific_outfit ×2 | {-acv_treplo} | reward_item=grenade_napalm, ammo_12x76_dart, 2 | tm_6021 | configs/misc/cycle_task.ltx:6551 |
| 021032 | chain | dolg_outfit ×2 | {-acv_treplo} | reward_item=ammo_5.45x39_ap, 3 | tm_6021 | configs/misc/cycle_task.ltx:6561 |
| 021033 | chain | svoboda_light_outfit ×2 | {-acv_treplo} | reward_item=ammo_5.56x45_ap, 3 | tm_6021 | configs/misc/cycle_task.ltx:6571 |
| 021034 | chain | outfit_killer_m1 ×2 | {-acv_treplo} | reward_item=ammo_7.62x51_fmj, ammo_5.56x45_gd | tm_6021 | configs/misc/cycle_task.ltx:6581 |
| 021035 | chain | ecolog_outfit ×2 | {-acv_treplo} | reward_item=grenade_7643b, ammo_12x70_buck, 2 | tm_6021 | configs/misc/cycle_task.ltx:6591 |
| 021036 | chain | protection_outfit ×2 | {-acv_treplo} | reward_item=grenade_sg, ammo_12x70_kart, 2 | tm_6021 | configs/misc/cycle_task.ltx:6601 |
| 021037 | chain | military_outfit ×2 | {-acv_treplo} | reward_item=grenade_sg, ammo_7.62x39_ap, 2 | tm_6021 | configs/misc/cycle_task.ltx:6611 |
| 021038 | chain | militaryspec_outfit ×2 | {-acv_treplo} | reward_item=grenade_fb, ammo_7.62x39_k, 2 | tm_6021 | configs/misc/cycle_task.ltx:6621 |
| 021039 | chain | voen_exo_outfit ×2 | {-acv_treplo} | reward_item=ammo_7.62x54r, ammo_408, 2 | tm_6021 | configs/misc/cycle_task.ltx:6631 |
| 021040 | chain | monolit_outfit ×2 | {-acv_treplo} | reward_item=ammo_7.62x51_fmj, ammo_vog-25p, 2 | tm_6021 | configs/misc/cycle_task.ltx:6641 |
| 021041 | chain | monolit_scientific_outfit ×2 | {-acv_treplo} | reward_item=grenade_fb, ammo_5.56x45_ap, 2 | tm_6021 | configs/misc/cycle_task.ltx:6651 |
| 021042 | chain | monolit_exoskeleton ×2 | {-acv_treplo} | reward_item=ammo_7.62x51_box, ammo_7.62x51_fmj, 2 | tm_6021 | configs/misc/cycle_task.ltx:6661 |
| 021043 | chain | dolg_black_exoskeleton ×2 | {-acv_treplo} | reward_item=ammo_7.62x54_izomorf, ammo_7.62x54_ap, 2 | tm_6021 | configs/misc/cycle_task.ltx:6671 |
| 021044 | chain | svoboda_exoskeleton ×2 | {-acv_treplo} | reward_item=grenade_fb, ammo_12x70_kart, 2 | tm_6021 | configs/misc/cycle_task.ltx:6681 |
| 021045 | chain | outfit_novice_m1 ×2 | {-acv_treplo} | reward_item=ammo_5.45x39_izomorf, 3 | tm_6021 | configs/misc/cycle_task.ltx:6691 |
| 021046 | chain | bandit_master_outfit_m1 ×2 | {-acv_treplo} | reward_item=ammo_7.62x39_k, 3 | tm_6021 | configs/misc/cycle_task.ltx:6701 |
| 021047 | chain | nebo_heavy_outfit ×2 | {-acv_treplo} | reward_item=grenade_sg, ammo_igl, 3 | tm_6021 | configs/misc/cycle_task.ltx:6711 |
| 021048 | chain | merc_scientific_outfit ×2 | {-acv_treplo} | reward_item=grenade_fb, ammo_7.92x57_fmj, 2 | tm_6021 | configs/misc/cycle_task.ltx:6721 |
| 021049 | chain | dolg_scientific_outfit ×2 | {-acv_treplo} | reward_item=ammo_5.45x39_izomorf, ammo_7.62x54_7h14, 2 | tm_6021 | configs/misc/cycle_task.ltx:6731 |
| 021050 | chain | freedom_scientific_outfit ×2 | {-acv_treplo} | reward_item=grenade_fb, ammo_12x70_buck, 2 | tm_6021 | configs/misc/cycle_task.ltx:6741 |
| 021051 | chain | nebo_scientific_outfit ×2 | {-acv_treplo} | reward_item=grenade_7643b, ammo_7.92x33_fmj, 3 | tm_6021 | configs/misc/cycle_task.ltx:6751 |
| 021052 | chain | nebo_exo_outfit ×2 | {-acv_treplo} | reward_item=grenade_fb, ammo_93x64_ap, ammo_7.92x57_ap, 2 | tm_6021 | configs/misc/cycle_task.ltx:6761 |
| 021053 | chain | dolg_heavy_outfit ×2 | {-acv_treplo} | reward_item=ammo_9x39_izomorf, 3 | tm_6021 | configs/misc/cycle_task.ltx:6771 |
| 021054 | chain | svoboda_heavy_outfit ×2 | {-acv_treplo} | reward_item=ammo_7.62x51_ap, 3 | tm_6021 | configs/misc/cycle_task.ltx:6781 |
| 021055 | chain | outfit_svoboda_m1 ×2 | {-acv_treplo} | reward_item=ammo_410_buck, ammo_20x85, 3 | tm_6021 | configs/misc/cycle_task.ltx:6791 |
| 021056 | chain | killer_green_exoskeleton ×2 | {-acv_treplo} | reward_item=ammo_408, 3 | tm_6021 | configs/misc/cycle_task.ltx:6801 |
| 021057 | chain | monolit_black_outfit ×2 | {-acv_treplo} | reward_item=ammo_12x70_kart, 3 | tm_6021 | configs/misc/cycle_task.ltx:6811 |
| 021058 | chain | scientist_suit_white ×2 | {-acv_treplo} | reward_item=ammo_balon, 2 | tm_6021 | configs/misc/cycle_task.ltx:6821 |
| 021059 | chain | scientific_lastday_outfit ×2 | {-acv_treplo} | reward_item=ammo_8.6x70_ap, 3 | tm_6021 | configs/misc/cycle_task.ltx:6831 |
| 021060 | chain | exo_scientist_outfit ×2 | {-acv_treplo} | reward_item=af_fire, af_klever, repair_item_xo, arhara_obman30, wpn_ak74u_svd; reward_money=50000; reward_info=acv_baraholez | tm_6021 | configs/misc/cycle_task.ltx:6841 |

## Вендор 022: story 9630

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 022000 | artefact | af_dik_1 ×– | {+dan_grab_done} | reward_random=4,1,6,1 | tm_4022 | configs/misc/cycle_task.ltx:6857 |
| 022001 | artefact | af_cristall ×– | {+dan_grab_done} | reward_random=1,1,2,1 | tm_4022 | configs/misc/cycle_task.ltx:6863 |
| 022002 | artefact | af_drops ×2 | {+dan_grab_done} | reward_random=6,1 | tm_4022 | configs/misc/cycle_task.ltx:6869 |
| 022003 | artefact | af_rusty_thorn ×2 | {+dan_grab_done} | reward_item=ammo_balon | tm_4022 | configs/misc/cycle_task.ltx:6877 |
| 022004 | artefact | af_gold_mincer_meat ×– | {+dan_grab_done} | reward_item=wpn_vepr12_m1 | tm_4022 | configs/misc/cycle_task.ltx:6885 |
| 022005 | find_item | ammo_5.45x39_fmj ×5 | {+dan_grab_done} | reward_item=ammo_20x85, 2; reward_random=3,1 | tm_5022 | configs/misc/cycle_task.ltx:6892 |
| 022006 | find_item | wpn_m16a2_sk12 ×– | {+dan_grab_done} | reward_item=part_krovosos_red_jaw | tm_5022 | configs/misc/cycle_task.ltx:6900 |
| 022007 | find_item | sigaret ×10 | {+dan_grab_done} | reward_random=1,1,8,2 | tm_5022 | configs/misc/cycle_task.ltx:6906 |

## Вендор 023: story 519

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 023000 | artefact | af_pudd_1 ×– | – | reward_item=bomba_mina_n; reward_random=1,2 | tm_4023 | configs/misc/cycle_task.ltx:6916 |
| 023001 | artefact | af_pudd_2 ×– | – | reward_item=bomba_mina_b; reward_random=2,1,4,1 | tm_4023 | configs/misc/cycle_task.ltx:6922 |
| 023002 | artefact | af_pudd_3 ×– | – | reward_item=wpn_groza_m1; reward_random=2,1,6,1 | tm_4023 | configs/misc/cycle_task.ltx:6929 |
| 023003 | chain | wpn_ak74u_m1 ×– | {+voronin_termos_naity_done -acv_treplo} | reward_item=ammo_7.62x54_ap, suvorotka, 2; reward_random=7,1 | tm_6023 | configs/misc/cycle_task.ltx:6936 |
| 023004 | chain | wpn_ak47_sh ×– | {+voronin_termos_naity_done -acv_treplo} | reward_item=ammo_7.62x54r, 2; reward_random=7,1 | tm_6023 | configs/misc/cycle_task.ltx:6946 |
| 023005 | chain | wpn_ak47_md ×– | {+voronin_termos_naity_done -acv_treplo} | reward_item=wpn_shmel, 2; reward_random=7,1 | tm_6023 | configs/misc/cycle_task.ltx:6956 |
| 023006 | chain | wpn_aks74_kalibr_ves_otdaca ×– | {+voronin_termos_naity_done -acv_treplo} | reward_item=wpn_rpg7, ammo_og-7b, 2; reward_random=7,1 | tm_6023 | configs/misc/cycle_task.ltx:6966 |
| 023007 | chain | wpn_akm_m1 ×– | {+voronin_termos_naity_done -acv_treplo} | reward_item=wpn_addon_scope_m1, ammo_8.6x70_ap, 2; reward_random=7,1 | tm_6023 | configs/misc/cycle_task.ltx:6976 |
| 023008 | chain | wpn_rpkm40 ×– | {+voronin_termos_naity_done -acv_treplo} | reward_item=ammo_93x64_sp, 3; reward_random=7,1 | tm_6023 | configs/misc/cycle_task.ltx:6986 |
| 023009 | chain | wpn_rpk47_bub ×– | {+voronin_termos_naity_done -acv_treplo} | reward_item=ammo_93x64_ap, 3; reward_random=7,1 | tm_6023 | configs/misc/cycle_task.ltx:6996 |
| 023010 | chain | wpn_rpk47_sk1 ×– | {+voronin_termos_naity_done -acv_treplo} | reward_item=ammo_8.6x70_jsp, 3; reward_random=7,1 | tm_6023 | configs/misc/cycle_task.ltx:7006 |
| 023011 | chain | wpn_akm_otdaca_ves ×– | {+voronin_termos_naity_done -acv_treplo} | reward_item=dolg_black_exoskeleton, antizombie; reward_random=7,1 | tm_6023 | configs/misc/cycle_task.ltx:7016 |
| 023012 | chain | wpn_sks_cust ×– | {+voronin_termos_naity_done -acv_treplo} | reward_item=wpn_binoc_m1, ammo_12.7x55_ap, 2; reward_random=7,1 | tm_6023 | configs/misc/cycle_task.ltx:7026 |
| 023013 | chain | wpn_akms_m2 ×– | {+voronin_termos_naity_done -acv_treplo} | reward_item=ammo_12.7x55_fmj, 3; reward_random=7,1 | tm_6023 | configs/misc/cycle_task.ltx:7036 |
| 023014 | chain | wpn_akms_m1 ×– | {+voronin_termos_naity_done -acv_treplo} | reward_item=ammo_12.7x108, 3; reward_random=7,1 | tm_6023 | configs/misc/cycle_task.ltx:7046 |
| 023015 | chain | wpn_ak74_m1 ×– | {+voronin_termos_naity_done -acv_treplo} | reward_item=af_yantarnik, wpn_trg42, af_teleport; reward_money=100000; reward_info=acv_afgan | tm_6023 | configs/misc/cycle_task.ltx:7056 |

## Вендор 024: story 107

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 024000 | artefact | art_acumm ×– | {+gar_hellcar_dialog_end} | reward_item=medkit, 2 | tm_4024 | configs/misc/cycle_task.ltx:7071 |
| 024001 | artefact | af_kol_2 ×– | {+gar_hellcar_dialog_end} | reward_item=ammo_9x19_7h21; reward_random=4,1,6,1 | tm_4024 | configs/misc/cycle_task.ltx:7077 |
| 024002 | artefact | af_ameba_mica ×– | {+gar_hellcar_dialog_end} | reward_item=bomba_mina_n; reward_random=2,1,6,1 | tm_4024 | configs/misc/cycle_task.ltx:7084 |
| 024003 | artefact | af_cry_1 ×– | {+agroprom_military_case_done} | reward_treasure=true | tm_4024 | configs/misc/cycle_task.ltx:7092 |
| 024004 | monster_part | part_zombie_teeth ×– | {+gar_hellcar_dialog_end} | reward_item=ammo_12x70_buck, 2 | tm_3024 | configs/misc/cycle_task.ltx:7099 |
| 024005 | monster_part | part_bear_paw ×– | {+gar_hellcar_dialog_end} | reward_item=ammo_og-7b | tm_3024 | configs/misc/cycle_task.ltx:7105 |
| 024006 | monster_part | part_plague_hand ×– | {+yan_kill_brain_done} | reward_random=0,1; reward_treasure=true | tm_3024 | configs/misc/cycle_task.ltx:7111 |
| 024007 | monster_part | part_raptor_kogot ×– | {+gar_hellcar_dialog_end} | reward_item=grenade_fb; reward_random=1,2 | tm_3024 | configs/misc/cycle_task.ltx:7119 |
| 024008 | chain | wpn_beretta ×– | {+yan_kill_brain_done -acv_treplo} | reward_item=af_rusty_sea-urchin, af_electra_moonlight | tm_6024 | configs/misc/cycle_task.ltx:7127 |
| 024009 | chain | wpn_beretta_red ×– | {+yan_kill_brain_done -acv_treplo} | reward_item=af_armor_1, af_pudd_1 | tm_6024 | configs/misc/cycle_task.ltx:7136 |
| 024010 | chain | wpn_beretta_m1 ×– | {+yan_kill_brain_done -acv_treplo} | reward_item=af_kol_1, af_spirit_2 | tm_6024 | configs/misc/cycle_task.ltx:7145 |
| 024011 | chain | wpn_beretta_px4 ×– | {+yan_kill_brain_done -acv_treplo} | reward_item=af_babka_2, af_armor_2 | tm_6024 | configs/misc/cycle_task.ltx:7154 |
| 024012 | chain | wpn_beretta_px4b ×– | {+yan_kill_brain_done -acv_treplo} | reward_item=af_kol_3, af_cry_2 | tm_6024 | configs/misc/cycle_task.ltx:7163 |
| 024013 | chain | wpn_m93r ×– | {+yan_kill_brain_done -acv_treplo} | reward_item=wpn_protecta_col, af_teleport, 2; reward_money=25000; reward_info=acv_commandos | tm_6024 | configs/misc/cycle_task.ltx:7172 |

## Вендор 025: story 30171

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 025000 | find_item | player ×2 | {+voltmetr_winsor_done} | reward_item=microshema; reward_random=3,1 | tm_5025 | configs/misc/cycle_task.ltx:7187 |
| 025001 | find_item | sguschenka ×2 | {+voltmetr_winsor_done} | reward_treasure=true | tm_5025 | configs/misc/cycle_task.ltx:7195 |
| 025002 | find_item | detonator ×2 | {+voltmetr_winsor_done} | reward_treasure=true | tm_5025 | configs/misc/cycle_task.ltx:7202 |
| 025003 | find_item | svoboda_exoskeleton ×– | {+voltmetr_winsor_done} | reward_item=af_spirit_3 | tm_5025 | configs/misc/cycle_task.ltx:7210 |
| 025004 | find_item | suit_instr ×– | {+razg_estb_go_1} | reward_treasure=true | tm_5025 | configs/misc/cycle_task.ltx:7218 |
| 025005 | find_item | neizv_zapiska ×– | {+klenov_antena_done} | reward_treasure=true | tm_5025 | configs/misc/cycle_task.ltx:7225 |
| 025006 | find_item | klenov_opisalovo ×– | {+klenov_antena_done} | reward_treasure=true | tm_5025 | configs/misc/cycle_task.ltx:7232 |
| 025007 | chain | device_pda_npc ×100 | {+voltmetr_winsor_done} | reward_item=mutant_bibliotekar_cocoon; reward_treasure=true | tm_6025 | configs/misc/cycle_task.ltx:7239 |
| 025008 | chain | detector_simple ×5 | {+voltmetr_winsor_done} | reward_item=mutant_deathclaw_cocoon, mutant_psydog_cocoon | tm_6025 | configs/misc/cycle_task.ltx:7249 |
| 025009 | chain | detector_advances ×3 | {+voltmetr_winsor_done} | reward_item=mutant_tarakan_cocoon, mutant_tarakan2_cocoon, mutant_rat_cocoon | tm_6025 | configs/misc/cycle_task.ltx:7258 |
| 025010 | chain | det_artefact_indy ×3 | {+voltmetr_winsor_done} | reward_item=mutant_big_cocoon, mutant_kachok_cocoon | tm_6025 | configs/misc/cycle_task.ltx:7267 |
| 025011 | chain | detector_elite ×3 | {+voltmetr_winsor_done} | reward_item=mutant_jumper_cocoon, mutant_babka_cocoon | tm_6025 | configs/misc/cycle_task.ltx:7276 |
| 025012 | chain | nv_bad ×4 | {+voltmetr_winsor_done} | reward_item=mutant_bloodsucker_cocoon, mutant_bloodsucker2_cocoon | tm_6025 | configs/misc/cycle_task.ltx:7285 |
| 025013 | chain | nv_good ×3 | {+voltmetr_winsor_done} | reward_item=mutant_electro_cocoon, mutant_ghost_cocoon | tm_6025 | configs/misc/cycle_task.ltx:7294 |
| 025014 | chain | nv_bast ×2 | {+voltmetr_winsor_done} | reward_item=exo_lastday_outfit | tm_6025 | configs/misc/cycle_task.ltx:7303 |
| 025015 | chain | detector_elite_sak ×– | {+voltmetr_winsor_done} | reward_item=meceniy_outfit_new | tm_6025 | configs/misc/cycle_task.ltx:7312 |
| 025016 | chain | wpn_binoc ×5 | {+voltmetr_winsor_done} | reward_item=seva_scient_outfit | tm_6025 | configs/misc/cycle_task.ltx:7320 |
| 025017 | chain | wpn_binoc_m1 ×3 | {+voltmetr_winsor_done} | reward_item=cube_chip, arhara_obman24, wpn_oc33_sk1, repair_item_xo, acumm, 2; reward_money=25000; reward_info=acv_technician | tm_6025 | configs/misc/cycle_task.ltx:7329 |

## Вендор 026: story 425

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 026000 | eliminate_lager | val_smart_monster_lair_2 ×– | {+dar_door3_free} | reward_random=1,1,5,1 | tm_0026 | configs/misc/cycle_task.ltx:7344 |
| 026001 | eliminate_lager | dv_chimera_heli ×– | {+dar_door3_free} | reward_random=1,2,6,1 | tm_0026 | configs/misc/cycle_task.ltx:7351 |
| 026002 | eliminate_lager | les_zombi_naholme ×– | {+dar_door3_free} | reward_item=bandit_veteran_outfit; reward_random=1,2,4,1 | tm_0026 | configs/misc/cycle_task.ltx:7358 |
| 026003 | eliminate_lager | val_smart_monster_lair_7 ×– | {+dar_door3_free} | reward_random=1,1,5,1 | tm_0026 | configs/misc/cycle_task.ltx:7366 |
| 026004 | eliminate_lager | x18_izlomy_2codedoor ×– | {+bar_darklab_document_done} | reward_item=af_rusty_kristall; reward_random=1,1,2,1,6,1 | tm_0026 | configs/misc/cycle_task.ltx:7374 |
| 026005 | eliminate_lager | ros_smart_monster8 ×– | {+dar_door3_free} | reward_random=1,1,4,1,8,1 | tm_0026 | configs/misc/cycle_task.ltx:7383 |
| 026006 | eliminate_lager | esc_blokpost ×– | {+esc_reward_case_done} | reward_item=wpn_ak108, ammo_5.56x45_gd | tm_0026 | configs/misc/cycle_task.ltx:7391 |
| 026007 | eliminate_lager | darkscape_bandos_lager ×– | {+fanat_minomet_done} | reward_item=exo_bandit_outfit; reward_treasure=true | tm_0026 | configs/misc/cycle_task.ltx:7398 |
| 026008 | eliminate_lager | forg_dog ×– | {+lukash_ugroza_done} | reward_treasure=true | tm_0026 | configs/misc/cycle_task.ltx:7406 |
| 026009 | kill_stalker | marsh_hunters_respawn_1 ×– | {+bar_darklab_document_done} | reward_item=wpn_akms, ammo_7.62x39_fmj | tm_2026 | configs/misc/cycle_task.ltx:7414 |
| 026010 | kill_stalker | stalker_nebo_1_8 ×– | {+bar_darklab_document_done} | reward_item=wpn_vitjaz, ammo_9x19_pbp, 2; reward_random=5,1 | tm_2026 | configs/misc/cycle_task.ltx:7420 |
| 026011 | kill_stalker | bar_dolg_attackers_stop5 ×– | {+bar_darklab_document_done} | reward_item=wpn_m4super90; reward_random=5,1 | tm_2026 | configs/misc/cycle_task.ltx:7427 |
| 026012 | kill_stalker | stalker_ki_mask_3 ×– | {+bar_darklab_document_done} | reward_item=wpn_m1891_30_scope; reward_random=5,1 | tm_2026 | configs/misc/cycle_task.ltx:7434 |
| 026013 | kill_stalker | stalker_sv_light_exo_sv_spec ×– | {+bar_darklab_document_done} | reward_item=wpn_aks74; reward_random=5,1,6,1 | tm_2026 | configs/misc/cycle_task.ltx:7442 |
| 026014 | monster_part | part_bear_paw ×– | {+dar_door3_free} | reward_item=antizombie | tm_3026 | configs/misc/cycle_task.ltx:7450 |
| 026015 | monster_part | part_nosales_tongue ×2 | {+dar_door3_free} | reward_random=1,1,5,2 | tm_3026 | configs/misc/cycle_task.ltx:7456 |
| 026016 | monster_part | part_rotan_heart ×3 | {+dar_door3_free} | reward_item=ammo_12x70_kart; reward_random=8,2 | tm_3026 | configs/misc/cycle_task.ltx:7463 |
| 026017 | monster_part | part_burer_red_hand ×– | {+dar_door3_free} | reward_item=wpn_g43, ammo_7.92x57_ap | tm_3026 | configs/misc/cycle_task.ltx:7471 |
| 026018 | monster_part | part_digitis_biblio ×– | {+dar_door3_free} | reward_item=wpn_mkb_42, wpn_zf4, ammo_7.92x33_fmj | tm_3026 | configs/misc/cycle_task.ltx:7478 |
| 026019 | artefact | af_electra_sparkler ×– | {+dar_door3_free} | reward_random=1,1,5,1 | tm_4026 | configs/misc/cycle_task.ltx:7485 |
| 026020 | artefact | af_dummy_dummy ×– | {+dar_door3_free} | reward_random=2,1,6,1 | tm_4026 | configs/misc/cycle_task.ltx:7491 |
| 026021 | artefact | af_electra_flash ×– | {+dar_door3_free} | reward_item=ammo_7.92x57_ap | tm_4026 | configs/misc/cycle_task.ltx:7497 |
| 026022 | artefact | mutant_boar_cocoon ×– | {+dar_door3_free} | reward_random=1,1,6,1 | tm_4026 | configs/misc/cycle_task.ltx:7503 |
| 026023 | artefact | af_armor_1 ×– | {+dar_door3_free} | reward_item=wpn_addon_scope_hanter | tm_4026 | configs/misc/cycle_task.ltx:7510 |
| 026024 | artefact | af_soul ×– | {+dar_door3_free} | reward_item=stalker_outfit | tm_4026 | configs/misc/cycle_task.ltx:7517 |
| 026025 | find_item | ammo_9x19_fmj ×5 | {+dar_door3_free} | reward_item=ammo_12x70_buck, ammo_7.62x39_k | tm_5026 | configs/misc/cycle_task.ltx:7524 |
| 026026 | find_item | bandit_master_outfit ×– | {+dar_door3_free} | reward_random=1,1,8,2 | tm_5026 | configs/misc/cycle_task.ltx:7531 |
| 026027 | find_item | wpn_sbr ×– | {+dar_door3_free} | reward_item=ammo_igl, 2; reward_random=6,1 | tm_5026 | configs/misc/cycle_task.ltx:7537 |
| 026028 | find_item | dolg_scientific_outfit ×– | {+dar_door3_free} | reward_random=0,1; reward_treasure=true | tm_5026 | configs/misc/cycle_task.ltx:7546 |
| 026029 | chain | wpn_obrez_m1891 ×2 | {+borov_bottle_done -acv_treplo} | reward_item=ammo_12x70_buck, 3 | tm_6026 | configs/misc/cycle_task.ltx:7555 |
| 026030 | chain | wpn_k98_obrez ×2 | {+borov_bottle_done -acv_treplo} | reward_item=ammo_12x76_zhekan, 3 | tm_6026 | configs/misc/cycle_task.ltx:7565 |
| 026031 | chain | wpn_ba5short ×2 | {+borov_bottle_done -acv_treplo} | reward_item=ammo_12x76_dart, 3; reward_random=6,1 | tm_6026 | configs/misc/cycle_task.ltx:7575 |
| 026032 | chain | wpn_toz106_short ×2 | {+borov_bottle_done -acv_treplo} | reward_item=ammo_20x76_buck, 2 | tm_6026 | configs/misc/cycle_task.ltx:7586 |
| 026033 | chain | wpn_rem870short ×– | {+borov_bottle_done -acv_treplo} | reward_item=ammo_12x70_kart, 3 | tm_6026 | configs/misc/cycle_task.ltx:7596 |
| 026034 | chain | wpn_benelli_m3_short ×– | {+borov_bottle_done -acv_treplo} | reward_item=ammo_zhekan_izomorf, 3 | tm_6026 | configs/misc/cycle_task.ltx:7605 |
| 026035 | chain | wpn_winch1887 ×– | {+borov_bottle_done -acv_treplo} | reward_item=bandit_master_outfit_m1 | tm_6026 | configs/misc/cycle_task.ltx:7614 |
| 026036 | chain | wpn_toz_short_23 ×– | {+borov_bottle_done -acv_treplo} | reward_item=wpn_aek973_otdaca_ves, nv_good, arhara_obman17; reward_info=acv_korotishka | tm_6026 | configs/misc/cycle_task.ltx:7623 |

## Вендор 027: story 9511

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 027000 | artefact | caps_gravi ×– | {+marsh_remont_done} | reward_item=grenade_sg; reward_random=2,1,4,1 | tm_4027 | configs/misc/cycle_task.ltx:7637 |
| 027001 | artefact | caps_zharka ×– | {+marsh_remont_done} | reward_item=grenade_he; reward_random=2,1,4,1 | tm_4027 | configs/misc/cycle_task.ltx:7644 |
| 027002 | artefact | caps_ameba ×– | {+marsh_remont_done} | reward_item=money_usa; reward_random=3,1 | tm_4027 | configs/misc/cycle_task.ltx:7651 |
| 027003 | artefact | af_kol_3 ×– | {+marsh_remont_done} | reward_item=money_euro; reward_random=3,1 | tm_4027 | configs/misc/cycle_task.ltx:7659 |
| 027004 | find_item | maz ×3 | {+marsh_remont_done} | reward_random=7,1 | tm_5027 | configs/misc/cycle_task.ltx:7667 |
| 027005 | find_item | militaryspec_outfit ×– | {+marsh_remont_done} | reward_item=science_teleport2 | tm_5027 | configs/misc/cycle_task.ltx:7674 |
| 027006 | find_item | akkumulytor ×– | {+marsh_remont_done} | reward_item=af_kol_2; reward_random=5,1,6,1 | tm_5027 | configs/misc/cycle_task.ltx:7681 |
| 027007 | find_item | wpn_ak74m ×2 | {+marsh_remont_done} | reward_item=af_blood, ammo_410_buck; reward_random=5,1 | tm_5027 | configs/misc/cycle_task.ltx:7688 |
| 027008 | find_item | exo_bandit_outfit ×– | {+marsh_remont_done} | reward_item=af_vyvert, repair_item_weapon, 2; reward_random=1,1 | tm_5027 | configs/misc/cycle_task.ltx:7698 |
| 027009 | find_item | merc_scientific_outfit ×– | {+marsh_remont_done} | reward_random=1,2,4,1 | tm_5027 | configs/misc/cycle_task.ltx:7707 |
| 027010 | find_item | monolit_scientific_outfit ×– | {+marsh_remont_done} | reward_item=wpn_groza; reward_random=1,2 | tm_5027 | configs/misc/cycle_task.ltx:7714 |
| 027011 | find_item | scientific_outfit ×– | {+marsh_remont_done} | reward_item=repair_item_outfit, 2; reward_random=1,2 | tm_5027 | configs/misc/cycle_task.ltx:7722 |
| 027012 | find_item | killer_outfit ×2 | {+marsh_remont_done} | reward_item=sguschenka; reward_random=1,1,8,1 | tm_5027 | configs/misc/cycle_task.ltx:7730 |
| 027013 | find_item | killer_blue_exoskeleton ×– | {+marsh_remont_done} | reward_item=wpn_addon_sil_545_ar; reward_random=1,1,5,1 | tm_5027 | configs/misc/cycle_task.ltx:7740 |
| 027014 | find_item | wpn_fn2000 ×2 | {+marsh_remont_done} | reward_item=ammo_408; reward_random=1,1,5,1 | tm_5027 | configs/misc/cycle_task.ltx:7749 |
| 027015 | find_item | wpn_shmel ×2 | {+marsh_remont_done} | reward_item=af_dummy_glassbeads; reward_random=4,2 | tm_5027 | configs/misc/cycle_task.ltx:7759 |
| 027016 | chain | neytral_exo_gaz_outfit_m1 ×2 | {+marsh_remont_done} | reward_item=repair_item_outfit, repair_item_weapon; reward_random=1,3; reward_money=5000 | tm_6027 | configs/misc/cycle_task.ltx:7769 |
| 027017 | chain | exo_outfit ×2 | {+marsh_remont_done} | reward_item=repair_item_outfit, repair_item_weapon; reward_random=2,3; reward_money=7500 | tm_6027 | configs/misc/cycle_task.ltx:7781 |
| 027018 | chain | killer_blue_exoskeleton ×2 | {+marsh_remont_done} | reward_item=repair_item_outfit, repair_item_weapon; reward_random=2,3; reward_money=8000 | tm_6027 | configs/misc/cycle_task.ltx:7793 |
| 027019 | chain | exo_bandit_outfit ×2 | {+marsh_remont_done} | reward_item=repair_item_outfit, repair_item_weapon; reward_random=2,4; reward_money=8000 | tm_6027 | configs/misc/cycle_task.ltx:7805 |
| 027020 | chain | dolg_black_exoskeleton ×2 | {+marsh_remont_done} | reward_item=repair_item_outfit, repair_item_weapon; reward_random=2,3; reward_money=9000 | tm_6027 | configs/misc/cycle_task.ltx:7817 |
| 027021 | chain | svoboda_exoskeleton ×2 | {+marsh_remont_done} | reward_item=repair_item_outfit, repair_item_weapon; reward_random=2,3; reward_money=9000 | tm_6027 | configs/misc/cycle_task.ltx:7829 |
| 027022 | chain | voen_exo_outfit ×2 | {+marsh_remont_done} | reward_item=repair_item_outfit, repair_item_weapon; reward_random=3,1,4,1; reward_money=9000 | tm_6027 | configs/misc/cycle_task.ltx:7841 |
| 027023 | chain | nebo_exo_outfit ×2 | {+marsh_remont_done} | reward_item=repair_item_outfit, repair_item_weapon; reward_random=3,1,4,1; reward_money=9000 | tm_6027 | configs/misc/cycle_task.ltx:7853 |
| 027024 | chain | monolit_exoskeleton ×2 | {+marsh_remont_done} | reward_item=repair_item_outfit, repair_item_weapon; reward_random=3,2; reward_money=10000 | tm_6027 | configs/misc/cycle_task.ltx:7865 |
| 027025 | chain | killer_green_exoskeleton ×2 | {+marsh_remont_done} | reward_item=repair_item_outfit, repair_item_weapon; reward_random=3,3; reward_money=12000 | tm_6027 | configs/misc/cycle_task.ltx:7877 |
| 027026 | chain | exo_military_outfit ×2 | {+marsh_remont_done} | reward_item=repair_item_outfit, repair_item_weapon; reward_random=3,3; reward_money=12500 | tm_6027 | configs/misc/cycle_task.ltx:7889 |
| 027027 | chain | exo_ecolog_outfit ×2 | {+marsh_remont_done} | reward_item=repair_item_outfit, 2, repair_item_weapon, 2; reward_random=3,3; reward_money=13000 | tm_6027 | configs/misc/cycle_task.ltx:7901 |
| 027028 | chain | exo_scientist_outfit ×2 | {+marsh_remont_done} | reward_item=repair_item_outfit, 2, repair_item_weapon, 2; reward_random=4,5; reward_money=14000 | tm_6027 | configs/misc/cycle_task.ltx:7913 |
| 027029 | chain | exo_lastday_outfit ×2 | {+marsh_remont_done} | reward_item=repair_item_outfit, 2, repair_item_weapon, 2; reward_random=3,2,4,2; reward_money=15000 | tm_6027 | configs/misc/cycle_task.ltx:7925 |
| 027030 | chain | nano_outfit ×– | {+marsh_remont_done} | reward_item=cube_chip, af_baloon, wpn_kukri, wpn_ak47_md, af_teleport; reward_money=50000; reward_info=acv_bronenosec | tm_6027 | configs/misc/cycle_task.ltx:7937 |

## Вендор 028: story 9977

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 028000 | chain | scientific_outfit ×2 | {+kolmogor_say_start -acv_treplo} | reward_item=repair_item_outfit, repair_item_weapon; reward_random=1,4 | tm_6028 | configs/misc/cycle_task.ltx:7952 |
| 028001 | chain | ecolog_outfit ×2 | {+kolmogor_say_start -acv_treplo} | reward_item=repair_item_outfit, repair_item_weapon; reward_random=1,4 | tm_6028 | configs/misc/cycle_task.ltx:7963 |
| 028002 | chain | merc_scientific_outfit ×2 | {+kolmogor_say_start -acv_treplo} | reward_item=repair_item_outfit, repair_item_weapon; reward_random=2,3 | tm_6028 | configs/misc/cycle_task.ltx:7974 |
| 028003 | chain | protection_outfit ×2 | {+kolmogor_say_start -acv_treplo} | reward_item=repair_item_outfit, repair_item_weapon; reward_random=2,3 | tm_6028 | configs/misc/cycle_task.ltx:7985 |
| 028004 | chain | dolg_scientific_outfit ×2 | {+kolmogor_say_start -acv_treplo} | reward_item=repair_item_outfit, repair_item_weapon; reward_random=4,3 | tm_6028 | configs/misc/cycle_task.ltx:7996 |
| 028005 | chain | freedom_scientific_outfit ×2 | {+kolmogor_say_start -acv_treplo} | reward_item=repair_item_outfit, repair_item_weapon; reward_random=4,3 | tm_6028 | configs/misc/cycle_task.ltx:8007 |
| 028006 | chain | monolit_scientific_outfit ×2 | {+kolmogor_say_start -acv_treplo} | reward_item=repair_item_outfit, repair_item_weapon; reward_random=4,3 | tm_6028 | configs/misc/cycle_task.ltx:8018 |
| 028007 | chain | nebo_scientific_outfit ×2 | {+kolmogor_say_start -acv_treplo} | reward_item=repair_item_outfit, repair_item_weapon; reward_random=3,1,4,2 | tm_6028 | configs/misc/cycle_task.ltx:8029 |
| 028008 | chain | seva_scient_outfit ×2 | {+kolmogor_say_start -acv_treplo} | reward_item=repair_item_outfit, repair_item_weapon; reward_random=2,1,3,2 | tm_6028 | configs/misc/cycle_task.ltx:8040 |
| 028009 | chain | scientific_lastday_outfit ×2 | {+kolmogor_say_start -acv_treplo} | reward_item=repair_item_outfit, repair_item_weapon; reward_random=3,2 | tm_6028 | configs/misc/cycle_task.ltx:8051 |
| 028010 | chain | scientist_suit_white ×2 | {+kolmogor_say_start -acv_treplo} | reward_item=repair_item_outfit, repair_item_weapon; reward_random=3,3 | tm_6028 | configs/misc/cycle_task.ltx:8062 |
| 028011 | chain | exo_scientist_outfit ×– | {+kolmogor_say_start -acv_treplo} | reward_item=af_pakost, detector_elite_sak, arhara_obman19; reward_money=50000; reward_info=acv_fantomas | tm_6028 | configs/misc/cycle_task.ltx:8073 |

## Вендор 029: story 19805

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 029000 | chain | wpn_fnp45 ×2 | {+sidor_chip} | reward_random=1,3 | tm_6029 | configs/misc/cycle_task.ltx:8088 |
| 029001 | chain | wpn_fn57 ×2 | {+sidor_chip} | reward_random=2,3 | tm_6029 | configs/misc/cycle_task.ltx:8098 |
| 029002 | chain | wpn_fn_fal ×2 | {+sidor_chip} | reward_random=4,3 | tm_6029 | configs/misc/cycle_task.ltx:8108 |
| 029003 | chain | wpn_p90 ×– | {+sidor_chip} | reward_random=3,1 | tm_6029 | configs/misc/cycle_task.ltx:8118 |
| 029004 | chain | wpn_fn2000 ×– | {+sidor_chip} | reward_random=2,1,3,1 | tm_6029 | configs/misc/cycle_task.ltx:8127 |
| 029005 | chain | wpn_scar_mk16 ×– | {+sidor_chip} | reward_random=3,1,4,1 | tm_6029 | configs/misc/cycle_task.ltx:8136 |
| 029006 | chain | wpn_colt_m1 ×– | {+sidor_chip} | reward_treasure=true | tm_6029 | configs/misc/cycle_task.ltx:8145 |
| 029007 | chain | wpn_fn57_m1 ×– | {+sidor_chip} | reward_treasure=true | tm_6029 | configs/misc/cycle_task.ltx:8154 |
| 029008 | chain | wpn_scar_mk17 ×– | {+sidor_chip} | reward_treasure=true | tm_6029 | configs/misc/cycle_task.ltx:8163 |
| 029009 | chain | wpn_fn2000_old ×– | {+sidor_chip} | reward_treasure=true | tm_6029 | configs/misc/cycle_task.ltx:8172 |
| 029010 | chain | wpn_fn_fal_c1 ×– | {+sidor_chip} | reward_treasure=true | tm_6029 | configs/misc/cycle_task.ltx:8181 |
| 029011 | chain | wpn_scar_792 ×– | {+sidor_chip} | reward_item=cube_chip, af_kvazar, wpn_hand_ice, wpn_eagle_mark; reward_info=acv_belgian | tm_6029 | configs/misc/cycle_task.ltx:8190 |

## Вендор 030: story 9510

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 030000 | eliminate_lager | les_chimera_sklon ×– | {+agroprom_military_case_done} | reward_item=wpn_knife; reward_random=1,1,2,1,5,1 | tm_0030 | configs/misc/cycle_task.ltx:8203 |
| 030001 | eliminate_lager | darkscape_bandit_tonel ×– | {+val_actor_on_bandits_base} | reward_item=af_electra_sparkler; reward_random=1,1,6,1 | tm_0030 | configs/misc/cycle_task.ltx:8211 |
| 030002 | eliminate_lager | rosf_monstr7 ×– | {+atp_propusk_shurup_done} | reward_random=4,1,6,1; reward_treasure=true | tm_0030 | configs/misc/cycle_task.ltx:8218 |
| 030003 | find_item | wpn_g3 ×– | {+bar_deactivate_radar_done} | reward_random=1,2,6,1 | tm_5030 | configs/misc/cycle_task.ltx:8226 |
| 030004 | find_item | grenade_f1_double ×3 | {+bar_deactivate_radar_done} | reward_item=repair_item_outfit, 5 | tm_5030 | configs/misc/cycle_task.ltx:8232 |
| 030005 | find_item | voen_exo_outfit ×– | {+ohota_psevdodogs_done} | reward_item=wpn_rg6_m1 | tm_5030 | configs/misc/cycle_task.ltx:8239 |
| 030006 | find_item | medkit_army ×3 | {+ohota_psevdodogs_done} | reward_random=1,2 | tm_5030 | configs/misc/cycle_task.ltx:8245 |
| 030007 | find_item | ammo_410_dart ×3 | {+ohota_psevdodogs_done} | reward_item=ammo_10x25_fmj, ammo_9x21_11 | tm_5030 | configs/misc/cycle_task.ltx:8252 |
| 030008 | find_item | ammo_7.62x25_p ×3 | {+ohota_psevdodogs_done} | reward_item=ammo_93x64_sp | tm_5030 | configs/misc/cycle_task.ltx:8260 |
| 030009 | find_item | ammo_7.92x33_fmj ×3 | {+ohota_psevdodogs_done} | reward_item=ammo_8.6x70_jsp | tm_5030 | configs/misc/cycle_task.ltx:8268 |
| 030010 | chain | wpn_usas12 ×– | {+bar_deactivate_radar_done -acv_treplo} | reward_item=wpn_glock25; reward_random=2,1,4,1; reward_money=5000 | tm_6030 | configs/misc/cycle_task.ltx:8276 |
| 030011 | chain | wpn_aa12 ×– | {+bar_deactivate_radar_done -acv_treplo} | reward_item=wpn_fn57; reward_random=2,1,3,1; reward_money=6000 | tm_6030 | configs/misc/cycle_task.ltx:8287 |
| 030012 | chain | wpn_sayga12_sk1 ×– | {+bar_deactivate_radar_done -acv_treplo} | reward_item=wpn_colt_coonan; reward_random=3,1,4,1; reward_money=7000 | tm_6030 | configs/misc/cycle_task.ltx:8298 |
| 030013 | chain | wpn_vepr12_col ×– | {+bar_deactivate_radar_done -acv_treplo} | reward_item=wpn_usp_44; reward_random=3,1,4,1; reward_money=8000 | tm_6030 | configs/misc/cycle_task.ltx:8309 |
| 030014 | chain | wpn_usas12_m1 ×– | {+bar_deactivate_radar_done -acv_treplo} | reward_item=wpn_kiparis; reward_random=3,1,4,1; reward_money=9000 | tm_6030 | configs/misc/cycle_task.ltx:8320 |
| 030015 | chain | wpn_usas20 ×– | {+bar_deactivate_radar_done -acv_treplo} | reward_item=wpn_ash12; reward_random=3,2; reward_money=9500 | tm_6030 | configs/misc/cycle_task.ltx:8331 |
| 030016 | chain | wpn_sayga_al ×– | {+bar_deactivate_radar_done -acv_treplo} | reward_item=wpn_taurus_judge; reward_random=3,3; reward_money=10000 | tm_6030 | configs/misc/cycle_task.ltx:8342 |
| 030017 | chain | wpn_sayga12k ×– | {+bar_deactivate_radar_done -acv_treplo} | reward_item=af_ice, arhara_obman28, wpn_glock41; reward_money=100000; reward_info=acv_hichnik | tm_6030 | configs/misc/cycle_task.ltx:8353 |

## Вендор 031: story 9998

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 031000 | chain | harmonica_a ×15 | {-acv_treplo} | reward_item=suvorotka; reward_random=3,2 | tm_6031 | configs/misc/cycle_task.ltx:8368 |
| 031001 | chain | guitar_a ×15 | {-acv_treplo} | reward_item=suvorotka; reward_random=3,2 | tm_6031 | configs/misc/cycle_task.ltx:8378 |
| 031002 | chain | balalaika_a ×10 | {-acv_treplo} | reward_item=suvorotka; reward_random=3,2 | tm_6031 | configs/misc/cycle_task.ltx:8388 |
| 031003 | chain | player ×3 | {-acv_treplo} | reward_item=wpn_m16a2, scientific_lastday_outfit, af_dik_4; reward_info=acv_misucman | tm_6031 | configs/misc/cycle_task.ltx:8398 |

## Вендор 032: story 30161

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 032000 | chain | af_vyvert ×8 | {+detection_sensor_done} | reward_item=suvorotka; reward_random=2,3 | tm_6032 | configs/misc/cycle_task.ltx:8412 |
| 032001 | chain | af_medusa ×8 | {+detection_sensor_done} | reward_item=suvorotka; reward_random=2,3 | tm_6032 | configs/misc/cycle_task.ltx:8422 |
| 032002 | chain | af_blood ×8 | {+detection_sensor_done} | reward_item=suvorotka; reward_random=2,3 | tm_6032 | configs/misc/cycle_task.ltx:8432 |
| 032003 | chain | af_cristall_flower ×7 | {+detection_sensor_done} | reward_item=suvorotka; reward_random=4,2 | tm_6032 | configs/misc/cycle_task.ltx:8442 |
| 032004 | chain | af_gravi ×7 | {+detection_sensor_done} | reward_item=suvorotka; reward_random=4,2 | tm_6032 | configs/misc/cycle_task.ltx:8452 |
| 032005 | chain | af_ameba_slime ×7 | {+detection_sensor_done} | reward_item=suvorotka; reward_random=4,2 | tm_6032 | configs/misc/cycle_task.ltx:8462 |
| 032006 | chain | af_drops ×7 | {+detection_sensor_done} | reward_item=suvorotka; reward_random=4,2 | tm_6032 | configs/misc/cycle_task.ltx:8472 |
| 032007 | chain | af_electra_sparkler ×7 | {+detection_sensor_done} | reward_item=suvorotka; reward_random=4,2 | tm_6032 | configs/misc/cycle_task.ltx:8482 |
| 032008 | chain | af_fireball ×7 | {+detection_sensor_done} | reward_item=suvorotka; reward_random=4,2 | tm_6032 | configs/misc/cycle_task.ltx:8492 |
| 032009 | chain | af_mincer_meat ×6 | {+detection_sensor_done} | reward_item=suvorotka; reward_random=2,1,3,1 | tm_6032 | configs/misc/cycle_task.ltx:8502 |
| 032010 | chain | af_soul ×6 | {+detection_sensor_done} | reward_item=suvorotka; reward_random=2,1,3,1 | tm_6032 | configs/misc/cycle_task.ltx:8512 |
| 032011 | chain | af_electra_flash ×6 | {+detection_sensor_done} | reward_item=suvorotka; reward_random=2,1,3,1 | tm_6032 | configs/misc/cycle_task.ltx:8522 |
| 032012 | chain | af_rusty_thorn ×6 | {+detection_sensor_done} | reward_item=suvorotka; reward_random=2,1,3,1 | tm_6032 | configs/misc/cycle_task.ltx:8532 |
| 032013 | chain | af_rusty_kristall ×6 | {+detection_sensor_done} | reward_item=suvorotka; reward_random=2,1,3,1 | tm_6032 | configs/misc/cycle_task.ltx:8542 |
| 032014 | chain | af_ameba_slug ×6 | {+detection_sensor_done} | reward_item=suvorotka; reward_random=2,1,3,1 | tm_6032 | configs/misc/cycle_task.ltx:8552 |
| 032015 | chain | af_night_star ×5 | {+detection_sensor_done} | reward_item=suvorotka; reward_random=3,1,4,1 | tm_6032 | configs/misc/cycle_task.ltx:8562 |
| 032016 | chain | af_gold_fish ×5 | {+detection_sensor_done} | reward_item=suvorotka; reward_random=3,1,4,1 | tm_6032 | configs/misc/cycle_task.ltx:8572 |
| 032017 | chain | af_electra_moonlight ×5 | {+detection_sensor_done} | reward_item=suvorotka; reward_random=3,1,4,1 | tm_6032 | configs/misc/cycle_task.ltx:8582 |
| 032018 | chain | af_rusty_sea-urchin ×5 | {+detection_sensor_done} | reward_item=suvorotka; reward_random=3,1,4,1 | tm_6032 | configs/misc/cycle_task.ltx:8592 |
| 032019 | chain | af_ameba_mica ×5 | {+detection_sensor_done} | reward_item=suvorotka; reward_random=3,1,4,1 | tm_6032 | configs/misc/cycle_task.ltx:8602 |
| 032020 | chain | af_dummy_battery ×5 | {+detection_sensor_done} | reward_item=suvorotka; reward_random=3,1,4,1 | tm_6032 | configs/misc/cycle_task.ltx:8612 |
| 032021 | chain | af_cristall ×4 | {+detection_sensor_done} | reward_item=suvorotka; reward_random=2,1,4,1 | tm_6032 | configs/misc/cycle_task.ltx:8622 |
| 032022 | chain | af_dummy_glassbeads ×4 | {+detection_sensor_done} | reward_item=suvorotka; reward_random=2,1,4,1 | tm_6032 | configs/misc/cycle_task.ltx:8632 |
| 032023 | chain | af_dummy_pellicle ×4 | {+detection_sensor_done} | reward_item=suvorotka; reward_random=2,1,4,1 | tm_6032 | configs/misc/cycle_task.ltx:8642 |
| 032024 | chain | af_dummy_dummy ×4 | {+detection_sensor_done} | reward_item=suvorotka; reward_random=2,1,4,1 | tm_6032 | configs/misc/cycle_task.ltx:8652 |
| 032025 | chain | af_dummy_spring ×4 | {+detection_sensor_done} | reward_item=suvorotka; reward_random=2,1,4,1 | tm_6032 | configs/misc/cycle_task.ltx:8662 |
| 032026 | chain | af_fuzz_kolobok ×4 | {+detection_sensor_done} | reward_item=suvorotka; reward_random=2,1,4,1 | tm_6032 | configs/misc/cycle_task.ltx:8672 |
| 032027 | chain | af_dummy_battery_red ×3 | {+detection_sensor_done} | reward_item=drug_booster, suvorotka; reward_random=3,1 | tm_6032 | configs/misc/cycle_task.ltx:8682 |
| 032028 | chain | af_dummy_spring_red ×3 | {+detection_sensor_done} | reward_item=drug_booster, suvorotka; reward_random=3,1 | tm_6032 | configs/misc/cycle_task.ltx:8692 |
| 032029 | chain | af_dummy_pellicle_red ×3 | {+detection_sensor_done} | reward_item=drug_booster, suvorotka; reward_random=3,1 | tm_6032 | configs/misc/cycle_task.ltx:8702 |
| 032030 | chain | af_buliz ×20 | {+detection_sensor_done} | reward_random=7,4 | tm_6032 | configs/misc/cycle_task.ltx:8712 |
| 032031 | chain | nebo_scientific_outfit ×– | {+detection_sensor_done} | reward_item=cube_chip, wpn_taurus_judge, wpn_ump45, arc_art_box_basic, arc_art_box_1basic, arc_art_box_8basic, af_teleport, exo_scientist_outfit; reward_info=acv_debtor | tm_6032 | configs/misc/cycle_task.ltx:8721 |

## Вендор 033: story 19813

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 033000 | artefact | af_kol_4 ×– | {+pda_dimak_done} | reward_random=3,3 | tm_4033 | configs/misc/cycle_task.ltx:8735 |
| 033001 | artefact | af_babka_4 ×– | {+pda_dimak_done} | reward_random=3,3 | tm_4033 | configs/misc/cycle_task.ltx:8741 |
| 033002 | artefact | af_power_1 ×– | {+pda_dimak_done} | reward_random=4,5; reward_treasure=true | tm_4033 | configs/misc/cycle_task.ltx:8747 |
| 033003 | artefact | af_dummy_battery_red ×– | {+pda_dimak_done} | reward_random=3,1,4,1 | tm_4033 | configs/misc/cycle_task.ltx:8754 |
| 033004 | artefact | mutant_controller_cocoon ×– | {+pda_dimak_done} | reward_random=2,1,3,1 | tm_4033 | configs/misc/cycle_task.ltx:8761 |
| 033005 | find_item | arc_art_box_1basic ×– | {+pda_dimak_done} | reward_item=part_deathclaw_antler; reward_random=3,1,4,1 | tm_5033 | configs/misc/cycle_task.ltx:8768 |
| 033006 | find_item | science_teleport2 ×– | {+pda_dimak_done} | reward_item=wpn_shmel, 2; reward_money=5000 | tm_5033 | configs/misc/cycle_task.ltx:8775 |
| 033007 | find_item | wpn_groza_m1 ×– | {+pda_dimak_done} | reward_random=3,1; reward_treasure=true | tm_5033 | configs/misc/cycle_task.ltx:8782 |
| 033008 | find_item | exo_scientist_outfit ×– | {+pda_dimak_done} | reward_money=40000; reward_treasure=true | tm_5033 | configs/misc/cycle_task.ltx:8791 |
| 033009 | kill_stalker | stalker_ki_skat ×– | {+pda_dimak_done} | reward_item=part_bear_paw; reward_random=3,1,6,1 | tm_2033 | configs/misc/cycle_task.ltx:8800 |
| 033010 | kill_stalker | aver_arhara_sniper_makrogulag2_respawn_2 ×– | {+pda_dimak_done} | reward_item=bezoar; reward_random=2,1,4,1 | tm_2033 | configs/misc/cycle_task.ltx:8807 |
| 033011 | kill_stalker | stalker_ki_antigas_2 ×– | {+pda_dimak_done} | reward_item=ammo_balon; reward_random=6,1 | tm_2033 | configs/misc/cycle_task.ltx:8814 |
| 033012 | eliminate_lager | x_laba_polterburer ×– | {+pda_dimak_done} | reward_item=ammo_23x76_shrap; reward_money=10000; reward_treasure=true | tm_0033 | configs/misc/cycle_task.ltx:8821 |
| 033013 | eliminate_lager | pri_chimera ×– | {+pda_dimak_done} | reward_random=2,2,6,1 | tm_0033 | configs/misc/cycle_task.ltx:8830 |
| 033014 | eliminate_lager | pri_blackwater_hosp_dvor ×– | {+mercenary_zapadny_done} | reward_item=ammo_12.7x108r; reward_random=2,2 | tm_0033 | configs/misc/cycle_task.ltx:8837 |
| 033015 | eliminate_lager | pri_kogots ×– | {+pda_dimak_done} | reward_random=1,2,6,1 | tm_0033 | configs/misc/cycle_task.ltx:8844 |
| 033016 | eliminate_lager | pri_zanoza ×– | {+pda_dimak_done} | reward_random=2,1,5,2 | tm_0033 | configs/misc/cycle_task.ltx:8852 |
| 033017 | eliminate_lager | zat_monstr12 ×– | {+pda_dimak_done} | reward_item=ammo_17x83; reward_random=7,1 | tm_0033 | configs/misc/cycle_task.ltx:8860 |
| 033018 | eliminate_lager | jup_mono_baza ×– | {+pda_dimak_done} | reward_item=ammo_12x70_kart, 2; reward_random=3,1 | tm_0033 | configs/misc/cycle_task.ltx:8869 |
| 033019 | eliminate_lager | zat_stalki13 ×– | {+pda_dimak_done} | reward_item=ammo_balon; reward_random=4,2 | tm_0033 | configs/misc/cycle_task.ltx:8877 |
| 033020 | eliminate_lager | pri_controller_univermag ×– | {+pda_dimak_done} | reward_item=ammo_gauss; reward_random=7,1 | tm_0033 | configs/misc/cycle_task.ltx:8885 |
| 033021 | monster_part | part_flesh_eye ×5 | {+pda_dimak_done} | reward_item=grenade_m61; reward_random=2,2 | tm_3033 | configs/misc/cycle_task.ltx:8894 |
| 033022 | monster_part | part_psevdogigant_hand ×3 | {+pda_dimak_done} | reward_item=ammo_12x70_kart, ammo_7.62x54r | tm_3033 | configs/misc/cycle_task.ltx:8902 |
| 033023 | monster_part | part_snork_leg ×3 | {+pda_dimak_done} | reward_random=1,2 | tm_3033 | configs/misc/cycle_task.ltx:8909 |
| 033024 | monster_part | part_dog_tail ×5 | {+pda_dimak_done} | reward_random=1,2 | tm_3033 | configs/misc/cycle_task.ltx:8917 |
| 033025 | monster_part | part_winger_liver ×5 | {+pda_dimak_done} | reward_random=1,2,6,1 | tm_3033 | configs/misc/cycle_task.ltx:8925 |
| 033026 | monster_part | part_parazit ×– | {+pda_dimak_done} | reward_item=ammo_12.7x55_ap, ammo_12x70_kart; reward_random=6,1 | tm_3033 | configs/misc/cycle_task.ltx:8933 |
| 033027 | chain | wpn_b94 ×– | {+pda_dimak_done -acv_treplo} | reward_item=af_armor_4, money_euro, 3 | tm_6033 | configs/misc/cycle_task.ltx:8941 |
| 033028 | chain | wpn_v94 ×– | {+pda_dimak_done -acv_treplo} | reward_item=af_pudd_4, money_euro, 4 | tm_6033 | configs/misc/cycle_task.ltx:8950 |
| 033029 | chain | wpn_ksvk ×– | {+pda_dimak_done -acv_treplo} | reward_item=af_kol_4, money_euro, 5 | tm_6033 | configs/misc/cycle_task.ltx:8959 |
| 033030 | chain | wpn_vihlop_m1 ×– | {+pda_dimak_done -acv_treplo} | reward_item=af_elf, wpn_orsis_lm, arhara_obman10; reward_info=acv_antisniper | tm_6033 | configs/misc/cycle_task.ltx:8968 |

## Вендор 034: story 9502

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 034000 | artefact | af_ameba_slug ×– | – | reward_item=ammo_5.56x45_gd | tm_4034 | configs/misc/cycle_task.ltx:8982 |
| 034001 | artefact | mutant_tushkano_cocoon ×– | – | reward_item=ammo_20x76_buck | tm_4034 | configs/misc/cycle_task.ltx:8987 |
| 034002 | artefact | af_arhara_globus ×– | – | reward_item=antizombie; reward_random=2,1,4,1 | tm_4034 | configs/misc/cycle_task.ltx:8992 |
| 034003 | artefact | mutant_controller_cocoon ×– | – | reward_item=suvorotka, acumm | tm_4034 | configs/misc/cycle_task.ltx:8998 |
| 034004 | artefact | af_spirit_2 ×– | – | reward_item=medkit_scientic, 2; reward_random=4,2 | tm_4034 | configs/misc/cycle_task.ltx:9004 |
| 034005 | artefact | af_dik_3 ×– | – | reward_item=ammo_93x64_ap, 2; reward_treasure=true | tm_4034 | configs/misc/cycle_task.ltx:9011 |
| 034006 | find_item | stalker_outfit_v1 ×– | – | reward_item=treasure_item; reward_random=2,2 | tm_5034 | configs/misc/cycle_task.ltx:9018 |
| 034007 | find_item | stalker_outfit_v2 ×– | – | reward_item=treasure_item; reward_random=4,2 | tm_5034 | configs/misc/cycle_task.ltx:9025 |
| 034008 | find_item | stalker_outfit_v3 ×– | – | reward_item=treasure_item; reward_random=1,1,3,1 | tm_5034 | configs/misc/cycle_task.ltx:9032 |
| 034009 | find_item | outfit_novice_m1 ×2 | – | reward_item=ammo_14.5x114_ap; reward_random=1,2 | tm_5034 | configs/misc/cycle_task.ltx:9039 |
| 034010 | find_item | wpn_hand_shovel ×– | – | reward_item=ammo_500; reward_random=5,2 | tm_5034 | configs/misc/cycle_task.ltx:9048 |
| 034011 | find_item | exo_lastday_outfit ×– | – | reward_item=wpn_rg-6; reward_random=3,1; reward_treasure=true | tm_5034 | configs/misc/cycle_task.ltx:9056 |
| 034012 | monster_part | part_digitis_biblio ×– | – | reward_item=ammo_8.6x70_ap, 2 | tm_3034 | configs/misc/cycle_task.ltx:9064 |
| 034013 | monster_part | part_spider_gland ×4 | – | reward_item=art_acumm, 2; reward_random=3,1 | tm_3034 | configs/misc/cycle_task.ltx:9069 |
| 034014 | monster_part | part_burer_hand ×3 | – | reward_item=ammo_12x70_kart; reward_random=2,1 | tm_3034 | configs/misc/cycle_task.ltx:9076 |
| 034015 | monster_part | part_vypolzen_hrebet ×2 | – | reward_random=3,1 | tm_3034 | configs/misc/cycle_task.ltx:9083 |
| 034016 | monster_part | part_biomassa_growth ×3 | – | reward_item=wpn_vihlop | tm_3034 | configs/misc/cycle_task.ltx:9090 |
| 034017 | monster_part | part_chimera_kogot ×3 | – | reward_random=2,1,6,1 | tm_3034 | configs/misc/cycle_task.ltx:9097 |
| 034018 | monster_part | part_gnomius ×– | – | reward_item=ammo_23x76_shrap | tm_3034 | configs/misc/cycle_task.ltx:9104 |
| 034019 | monster_part | part_stinger_sting ×2 | – | reward_item=ammo_12.7x55_fmj | tm_3034 | configs/misc/cycle_task.ltx:9110 |
| 034020 | monster_part | part_boar_leg ×3 | – | reward_item=ammo_20x76_buck | tm_3034 | configs/misc/cycle_task.ltx:9117 |
| 034021 | monster_part | spleen_rat_plague ×2 | – | reward_item=af_teleport | tm_3034 | configs/misc/cycle_task.ltx:9124 |
| 034022 | monster_part | mozg ×– | – | reward_item=wpn_knife_n | tm_3034 | configs/misc/cycle_task.ltx:9131 |
| 034023 | eliminate_lager | dam_zvezda_rat ×– | {+adr_shkatulka_dost_start} | reward_item=ammo_23x76_shrap; reward_money=10000; reward_treasure=true | tm_0034 | configs/misc/cycle_task.ltx:9137 |
| 034024 | eliminate_lager | aes1_opora_dog ×– | {+sar_monolith_destroy} | reward_item=ammo_408; reward_random=3,1 | tm_0034 | configs/misc/cycle_task.ltx:9146 |
| 034025 | eliminate_lager | sar_zal_burer ×– | {+sar_monolith_destroy} | reward_item=ammo_12.7x108, ammo_17x83; reward_money=10000 | tm_0034 | configs/misc/cycle_task.ltx:9154 |
| 034026 | eliminate_lager | aes2_pripyt_controller ×– | {+sar_monolith_destroy} | reward_item=af_teleport; reward_money=10000 | tm_0034 | configs/misc/cycle_task.ltx:9162 |
| 034027 | chain | medkit ×50 | {+sidor_chip} | reward_random=1,5; reward_money=10000 | tm_6034 | configs/misc/cycle_task.ltx:9170 |
| 034028 | chain | medkit_army ×40 | {+sidor_chip} | reward_random=2,4; reward_money=12000 | tm_6034 | configs/misc/cycle_task.ltx:9180 |
| 034029 | chain | medkit_scientic ×30 | {+sidor_chip} | reward_random=3,3; reward_money=15000 | tm_6034 | configs/misc/cycle_task.ltx:9190 |
| 034030 | chain | bandage ×100 | {+sidor_chip} | reward_random=1,5; reward_money=5000 | tm_6034 | configs/misc/cycle_task.ltx:9200 |
| 034031 | chain | sandwich ×100 | {+sidor_chip} | reward_random=2,5; reward_money=8000 | tm_6034 | configs/misc/cycle_task.ltx:9210 |
| 034032 | chain | antirad ×50 | {+sidor_chip} | reward_random=4,5; reward_money=10000 | tm_6034 | configs/misc/cycle_task.ltx:9220 |
| 034033 | chain | antizombie ×10 | {+sidor_chip} | reward_random=3,3; reward_money=20000 | tm_6034 | configs/misc/cycle_task.ltx:9230 |
| 034034 | chain | suvorotka ×20 | {+sidor_chip} | reward_random=2,3; reward_money=15000 | tm_6034 | configs/misc/cycle_task.ltx:9240 |
| 034035 | chain | maz ×20 | {+sidor_chip} | reward_random=1,5; reward_money=5000 | tm_6034 | configs/misc/cycle_task.ltx:9250 |
| 034036 | chain | matras ×10 | {+sidor_chip} | reward_random=2,3; reward_money=5000 | tm_6034 | configs/misc/cycle_task.ltx:9260 |
| 034037 | chain | treasure_item ×10 | {+sidor_chip} | reward_random=2,3; reward_money=5000 | tm_6034 | configs/misc/cycle_task.ltx:9270 |
| 034038 | chain | zamok ×10 | {+sidor_chip} | reward_random=4,5; reward_money=15000 | tm_6034 | configs/misc/cycle_task.ltx:9280 |
| 034039 | chain | drug_booster ×10 | {+sidor_chip} | reward_random=3,3; reward_money=15000 | tm_6034 | configs/misc/cycle_task.ltx:9290 |
| 034040 | chain | fosfor_light ×10 | {+sidor_chip} | reward_random=6,3; reward_money=10000 | tm_6034 | configs/misc/cycle_task.ltx:9300 |
| 034041 | chain | amk_metka ×10 | {+sidor_chip} | reward_item=wpn_colt_m1; reward_money=5000 | tm_6034 | configs/misc/cycle_task.ltx:9310 |
| 034042 | chain | morphin ×3 | {+sidor_chip} | reward_item=fire_outfit; reward_money=5000 | tm_6034 | configs/misc/cycle_task.ltx:9320 |
| 034043 | chain | af_life_heart ×5 | {+sidor_chip} | reward_item=cube_chip, af_serafim, arhara_obman25, wpn_aek971_otdaca_ves; reward_info=acv_healer | tm_6034 | configs/misc/cycle_task.ltx:9330 |

## Вендор 035: story 9504

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 035000 | find_item | wpn_addon_sil_9_p ×5 | {+dolgovazyi_voen2_done} | reward_item=wpn_scorpion_kalibr_ves | tm_5035 | configs/misc/cycle_task.ltx:9344 |
| 035001 | find_item | wpn_addon_sil_762_ar ×5 | {+dolgovazyi_voen2_done} | reward_item=wpn_ak74_otdaca_ves | tm_5035 | configs/misc/cycle_task.ltx:9352 |
| 035002 | find_item | wpn_addon_sil_762_p ×5 | {+dolgovazyi_voen2_done} | reward_item=wpn_bizon_otdaca_ves | tm_5035 | configs/misc/cycle_task.ltx:9360 |
| 035003 | find_item | wpn_addon_sil_1143_p ×5 | {+dolgovazyi_voen2_done} | reward_item=wpn_uzi_otdaca_ves | tm_5035 | configs/misc/cycle_task.ltx:9368 |
| 035004 | find_item | wpn_addon_sil_57 ×5 | {+dolgovazyi_voen2_done} | reward_item=wpn_mp5_kalibr_ves | tm_5035 | configs/misc/cycle_task.ltx:9376 |
| 035005 | find_item | wpn_9mm_nato_silencer ×5 | {+dolgovazyi_voen2_done} | reward_item=wpn_sig550_kalibr_ves | tm_5035 | configs/misc/cycle_task.ltx:9385 |
| 035006 | find_item | wpn_addon_9x39silencer ×5 | {+dolgovazyi_voen2_done} | reward_item=wpn_lr300_kalibr_ves | tm_5035 | configs/misc/cycle_task.ltx:9394 |
| 035007 | find_item | wpn_addon_silencer ×5 | {+dolgovazyi_voen2_done} | reward_item=wpn_aks74m_otdaca_ves | tm_5035 | configs/misc/cycle_task.ltx:9403 |
| 035008 | find_item | wpn_addon_sil_556_ar ×5 | {+dolgovazyi_voen2_done} | reward_item=wpn_mp7a3_kalibr_ves | tm_5035 | configs/misc/cycle_task.ltx:9412 |
| 035009 | find_item | wpn_addon_sil_545_ar ×5 | {+dolgovazyi_voen2_done} | reward_item=wpn_sig550_otdaca_ves | tm_5035 | configs/misc/cycle_task.ltx:9421 |
| 035010 | find_item | wpn_addon_grenade_launcher ×10 | {+dolgovazyi_voen2_done} | reward_item=wpn_mp7a3_ves | tm_5035 | configs/misc/cycle_task.ltx:9430 |
| 035011 | find_item | wpn_addon_grenade_launcher_m203 ×10 | {+dolgovazyi_voen2_done} | reward_item=wpn_scorpion_ves | tm_5035 | configs/misc/cycle_task.ltx:9437 |
| 035012 | find_item | wpn_addon_shotgun ×3 | {+dolgovazyi_voen2_done} | reward_item=wpn_aek972 | tm_5035 | configs/misc/cycle_task.ltx:9444 |
| 035013 | find_item | wpn_addon_grenade_launcher_ag36 ×5 | {+dolgovazyi_voen2_done} | reward_item=wpn_protecta | tm_5035 | configs/misc/cycle_task.ltx:9452 |
| 035014 | find_item | wpn_addon_sil_127 ×3 | {+dolgovazyi_voen2_done} | reward_item=wpn_mp5k | tm_5035 | configs/misc/cycle_task.ltx:9460 |
| 035015 | find_item | wpn_addon_sil_86 ×3 | {+dolgovazyi_voen2_done} | reward_item=wpn_m60 | tm_5035 | configs/misc/cycle_task.ltx:9468 |
| 035016 | find_item | wpn_addon_sil_93 ×3 | {+dolgovazyi_voen2_done} | reward_item=wpn_m249 | tm_5035 | configs/misc/cycle_task.ltx:9476 |
| 035017 | chain | bandit_outfit ×2 | {-acv_treplo} | reward_random=8,3 | tm_6035 | configs/misc/cycle_task.ltx:9484 |
| 035018 | chain | novice_outfit ×2 | {-acv_treplo} | reward_random=8,3 | tm_6035 | configs/misc/cycle_task.ltx:9493 |
| 035019 | chain | novice_outfit_rain_1 ×2 | {-acv_treplo} | reward_random=1,2,8,1 | tm_6035 | configs/misc/cycle_task.ltx:9502 |
| 035020 | chain | bandit_veteran_outfit ×2 | {-acv_treplo} | reward_random=1,3 | tm_6035 | configs/misc/cycle_task.ltx:9511 |
| 035021 | chain | bandit_master_outfit ×2 | {-acv_treplo} | reward_random=1,2,2,1 | tm_6035 | configs/misc/cycle_task.ltx:9520 |
| 035022 | chain | stalker_guard_outfit ×2 | {-acv_treplo} | reward_random=5,3 | tm_6035 | configs/misc/cycle_task.ltx:9529 |
| 035023 | chain | outfit_soldier_m1 ×2 | {-acv_treplo} | reward_random=5,1,8,2 | tm_6035 | configs/misc/cycle_task.ltx:9538 |
| 035024 | chain | stalker_outfit ×2 | {-acv_treplo} | reward_random=1,3 | tm_6035 | configs/misc/cycle_task.ltx:9547 |
| 035025 | chain | killer_outfit ×2 | {-acv_treplo} | reward_random=1,3 | tm_6035 | configs/misc/cycle_task.ltx:9556 |
| 035026 | chain | nebo_light_outfit ×2 | {-acv_treplo} | reward_random=2,1,8,3 | tm_6035 | configs/misc/cycle_task.ltx:9565 |
| 035027 | chain | dolg_outfit ×2 | {-acv_treplo} | reward_random=2,2,6,1 | tm_6035 | configs/misc/cycle_task.ltx:9574 |
| 035028 | chain | svoboda_light_outfit ×2 | {-acv_treplo} | reward_random=2,2,6,1 | tm_6035 | configs/misc/cycle_task.ltx:9583 |
| 035029 | chain | outfit_killer_m1 ×2 | {-acv_treplo} | reward_random=1,2,4,1 | tm_6035 | configs/misc/cycle_task.ltx:9592 |
| 035030 | chain | nebo_heavy_outfit ×2 | {-acv_treplo} | reward_random=2,3 | tm_6035 | configs/misc/cycle_task.ltx:9601 |
| 035031 | chain | outfit_dolg_m1 ×2 | {-acv_treplo} | reward_random=1,2,4,1 | tm_6035 | configs/misc/cycle_task.ltx:9610 |
| 035032 | chain | svoboda_heavy_outfit ×2 | {-acv_treplo} | reward_random=6,3 | tm_6035 | configs/misc/cycle_task.ltx:9619 |
| 035033 | chain | outfit_svoboda_m1 ×2 | {-acv_treplo} | reward_random=4,3 | tm_6035 | configs/misc/cycle_task.ltx:9628 |
| 035034 | chain | monolit_outfit ×2 | {-acv_treplo} | reward_random=1,2,4,1 | tm_6035 | configs/misc/cycle_task.ltx:9637 |
| 035035 | chain | monolit_black_outfit ×2 | {-acv_treplo} | reward_random=2,4,6,1 | tm_6035 | configs/misc/cycle_task.ltx:9646 |
| 035036 | chain | lastday_outfit ×2 | {-acv_treplo} | reward_random=4,3 | tm_6035 | configs/misc/cycle_task.ltx:9655 |
| 035037 | chain | treasure_item ×10 | {-acv_treplo} | reward_item=wpn_topor, af_lava, repair_item_xo, wpn_m4_otdaca_ves; reward_money=50000; reward_info=acv_modeller | tm_6035 | configs/misc/cycle_task.ltx:9664 |

## Вендор 036: story 9505

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 036000 | artefact | af_vyvert ×2 | {+dolgovazyi_voen2_done} | reward_item=repair_item_weapon, 3 | tm_4036 | configs/misc/cycle_task.ltx:9679 |
| 036001 | artefact | af_medusa ×2 | {+dolgovazyi_voen2_done} | reward_item=repair_item_outfit, 3 | tm_4036 | configs/misc/cycle_task.ltx:9686 |
| 036002 | artefact | af_electra_sparkler ×2 | {+dolgovazyi_voen2_done} | reward_item=repair_item_weapon, 3; reward_random=8,1 | tm_4036 | configs/misc/cycle_task.ltx:9693 |
| 036003 | artefact | af_blood ×2 | {+dolgovazyi_voen2_done} | reward_item=repair_item_outfit, 3; reward_random=8,1 | tm_4036 | configs/misc/cycle_task.ltx:9702 |
| 036004 | find_item | microshema ×– | {+dolgovyzui_lentyi_done} | reward_item=ammo_20x76_buck | tm_5036 | configs/misc/cycle_task.ltx:9711 |
| 036005 | find_item | wpn_addon_scope_m1 ×3 | {+dolgovazyi_voen2_done} | reward_item=wpn_lr300_otdaca_ves | tm_5036 | configs/misc/cycle_task.ltx:9717 |
| 036006 | find_item | wpn_addon_scope ×3 | {+dolgovazyi_voen2_done} | reward_item=wpn_ak47_otdaca | tm_5036 | configs/misc/cycle_task.ltx:9724 |
| 036007 | find_item | wpn_addon_scope_m2 ×3 | {+dolgovazyi_voen2_done} | reward_item=wpn_g36_kalibr | tm_5036 | configs/misc/cycle_task.ltx:9731 |
| 036008 | find_item | wpn_addon_scope_hanter ×3 | {+dolgovazyi_voen2_done} | reward_item=wpn_tavor_otdaca_ves | tm_5036 | configs/misc/cycle_task.ltx:9738 |
| 036009 | find_item | wpn_scope_lepoid ×3 | {+dolgovazyi_voen2_done} | reward_item=wpn_fn2000_kalibr_ves | tm_5036 | configs/misc/cycle_task.ltx:9745 |
| 036010 | find_item | wpn_zf4 ×3 | {+dolgovazyi_voen2_done} | reward_item=wpn_ak74u_otdaca_ves | tm_5036 | configs/misc/cycle_task.ltx:9752 |
| 036011 | find_item | wpn_addon_optik ×3 | {+dolgovazyi_voen2_done} | reward_item=wpn_ak74m_otdaca_ves | tm_5036 | configs/misc/cycle_task.ltx:9760 |
| 036012 | find_item | wpn_addon_g36 ×3 | {+dolgovazyi_voen2_done} | reward_item=wpn_sig550_otdaca | tm_5036 | configs/misc/cycle_task.ltx:9768 |
| 036013 | find_item | wpn_pk-a_scope ×3 | {+dolgovazyi_voen2_done} | reward_item=wpn_abakan_kalibr | tm_5036 | configs/misc/cycle_task.ltx:9776 |
| 036014 | find_item | wpn_tulip_scope ×3 | {+dolgovazyi_voen2_done} | reward_item=wpn_abakan_otdaca | tm_5036 | configs/misc/cycle_task.ltx:9784 |
| 036015 | find_item | wpn_addon_acog ×3 | {+dolgovazyi_voen2_done} | reward_item=wpn_m16a2_sk1_otdaca_ves | tm_5036 | configs/misc/cycle_task.ltx:9792 |
| 036016 | find_item | wpn_addon_scope1 ×3 | {+dolgovazyi_voen2_done} | reward_item=wpn_rem870short | tm_5036 | configs/misc/cycle_task.ltx:9800 |
| 036017 | find_item | wpn_addon_scope_pks07 ×3 | {+dolgovazyi_voen2_done} | reward_item=wpn_rpk47_sk1 | tm_5036 | configs/misc/cycle_task.ltx:9808 |
| 036018 | find_item | wpn_addon_acog_r ×3 | {+dolgovazyi_voen2_done} | reward_item=wpn_ak47_sh | tm_5036 | configs/misc/cycle_task.ltx:9816 |
| 036019 | find_item | wpn_hensoldt_scope ×3 | {+dolgovazyi_voen2_done} | reward_item=wpn_pkm | tm_5036 | configs/misc/cycle_task.ltx:9824 |
| 036020 | find_item | wpn_addon_elcan ×3 | {+dolgovazyi_voen2_done} | reward_item=wpn_fn2000_kalibr | tm_5036 | configs/misc/cycle_task.ltx:9832 |
| 036021 | find_item | wpn_addon_pu_scope ×3 | {+dolgovazyi_voen2_done} | reward_item=wpn_abakan_kalibr_ves | tm_5036 | configs/misc/cycle_task.ltx:9840 |
| 036022 | find_item | wpn_addon_scope_m3 ×3 | {+dolgovazyi_voen2_done} | reward_item=wpn_l85_kalibr_ves | tm_5036 | configs/misc/cycle_task.ltx:9848 |
| 036023 | find_item | wpn_barska_scope ×3 | {+dolgovazyi_voen2_done} | reward_item=wpn_tavor_kalibr_ves | tm_5036 | configs/misc/cycle_task.ltx:9856 |
| 036024 | find_item | wpn_addon_scope_1p78 ×3 | {+dolgovazyi_voen2_done} | reward_item=wpn_val_m1 | tm_5036 | configs/misc/cycle_task.ltx:9864 |
| 036025 | find_item | wpn_addon_scope_ar15 ×3 | {+dolgovazyi_voen2_done} | reward_item=wpn_sig552camo | tm_5036 | configs/misc/cycle_task.ltx:9872 |
| 036026 | find_item | wpn_addon_grenade_launcher_fn40gl ×3 | {+dolgovazyi_voen2_done} | reward_item=wpn_sg552_sk1_otdaca_ves | tm_5036 | configs/misc/cycle_task.ltx:9880 |
| 036027 | find_item | wpn_kollim ×3 | {+dolgovazyi_voen2_done} | reward_item=wpn_uzi_kalibr_ves | tm_5036 | configs/misc/cycle_task.ltx:9888 |
| 036028 | chain | wpn_addon_sil_762_ar ×– | {+dolgovazyi_voen2_done -acv_treplo} | reward_random=7,1 | tm_6036 | configs/misc/cycle_task.ltx:9896 |
| 036029 | chain | wpn_addon_sil_545_ar ×– | {+dolgovazyi_voen2_done -acv_treplo} | reward_random=7,1 | tm_6036 | configs/misc/cycle_task.ltx:9905 |
| 036030 | chain | wpn_addon_sil_556_ar ×– | {+dolgovazyi_voen2_done -acv_treplo} | reward_random=7,1 | tm_6036 | configs/misc/cycle_task.ltx:9914 |
| 036031 | chain | wpn_addon_sil_9_p ×– | {+dolgovazyi_voen2_done -acv_treplo} | reward_random=7,1 | tm_6036 | configs/misc/cycle_task.ltx:9923 |
| 036032 | chain | wpn_addon_sil_1143_p ×– | {+dolgovazyi_voen2_done -acv_treplo} | reward_random=7,1 | tm_6036 | configs/misc/cycle_task.ltx:9932 |
| 036033 | chain | wpn_addon_sil_762_p ×– | {+dolgovazyi_voen2_done -acv_treplo} | reward_random=7,1 | tm_6036 | configs/misc/cycle_task.ltx:9941 |
| 036034 | chain | wpn_9mm_nato_silencer ×– | {+dolgovazyi_voen2_done -acv_treplo} | reward_random=7,1 | tm_6036 | configs/misc/cycle_task.ltx:9950 |
| 036035 | chain | wpn_addon_silencer ×– | {+dolgovazyi_voen2_done -acv_treplo} | reward_random=7,1 | tm_6036 | configs/misc/cycle_task.ltx:9959 |
| 036036 | chain | wpn_addon_9x39silencer ×– | {+dolgovazyi_voen2_done -acv_treplo} | reward_random=7,1 | tm_6036 | configs/misc/cycle_task.ltx:9968 |
| 036037 | chain | wpn_pbs-4_silencer ×– | {+dolgovazyi_voen2_done -acv_treplo} | reward_random=7,1 | tm_6036 | configs/misc/cycle_task.ltx:9977 |
| 036038 | chain | wpn_addon_sil_57 ×– | {+dolgovazyi_voen2_done -acv_treplo} | reward_random=7,1 | tm_6036 | configs/misc/cycle_task.ltx:9986 |
| 036039 | chain | wpn_addon_sil_apb ×– | {+dolgovazyi_voen2_done -acv_treplo} | reward_random=7,1 | tm_6036 | configs/misc/cycle_task.ltx:9995 |
| 036040 | chain | wpn_addon_sil_pb ×– | {+dolgovazyi_voen2_done -acv_treplo} | reward_item=wpn_sw_bayonet, wpn_colt_m2, acumm, 2; reward_money=50000; reward_info=acv_trubach | tm_6036 | configs/misc/cycle_task.ltx:10004 |

## Вендор 037: story 30124

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 037000 | chain | ammo_5.56x45_gd ×5 | {+sidor_stvol_done -acv_treplo} | reward_item=af_spirit_2 | tm_6037 | configs/misc/cycle_task.ltx:10019 |
| 037001 | chain | ammo_7.62x39_k ×5 | {+sidor_stvol_done -acv_treplo} | reward_item=af_dik_2 | tm_6037 | configs/misc/cycle_task.ltx:10028 |
| 037002 | chain | ammo_zhekan_izomorf ×5 | {+sidor_stvol_done -acv_treplo} | reward_item=af_kol_3 | tm_6037 | configs/misc/cycle_task.ltx:10037 |
| 037003 | chain | ammo_5.45x39_izomorf ×5 | {+sidor_stvol_done -acv_treplo} | reward_item=af_dik_3 | tm_6037 | configs/misc/cycle_task.ltx:10046 |
| 037004 | chain | ammo_9x39_izomorf ×5 | {+sidor_stvol_done -acv_treplo} | reward_item=af_spirit_3 | tm_6037 | configs/misc/cycle_task.ltx:10055 |
| 037005 | chain | ammo_7.62x54_izomorf ×5 | {+sidor_stvol_done -acv_treplo} | reward_item=af_spirit_4 | tm_6037 | configs/misc/cycle_task.ltx:10064 |
| 037006 | chain | ammo_8.6x70_ap ×5 | {+sidor_stvol_done -acv_treplo} | reward_item=af_armor_3 | tm_6037 | configs/misc/cycle_task.ltx:10073 |
| 037007 | chain | ammo_93x64_ap ×5 | {+sidor_stvol_done -acv_treplo} | reward_item=af_kol_4 | tm_6037 | configs/misc/cycle_task.ltx:10082 |
| 037008 | chain | ammo_12.7x55_ap ×5 | {+sidor_stvol_done -acv_treplo} | reward_item=af_babka_4 | tm_6037 | configs/misc/cycle_task.ltx:10091 |
| 037009 | chain | ammo_12.7x108 ×5 | {+sidor_stvol_done -acv_treplo} | reward_item=af_pudd_4 | tm_6037 | configs/misc/cycle_task.ltx:10100 |
| 037010 | chain | ammo_408 ×5 | {+sidor_stvol_done -acv_treplo} | reward_item=af_electro_crystal_thorn | tm_6037 | configs/misc/cycle_task.ltx:10109 |
| 037011 | chain | ammo_balon ×4 | {+sidor_stvol_done -acv_treplo} | reward_item=af_dik_4 | tm_6037 | configs/misc/cycle_task.ltx:10118 |
| 037012 | chain | ammo_14.5x114_ap ×5 | {+sidor_stvol_done -acv_treplo} | reward_item=af_pudd_3 | tm_6037 | configs/misc/cycle_task.ltx:10127 |
| 037013 | chain | ammo_17x83 ×5 | {+sidor_stvol_done -acv_treplo} | reward_item=af_spirit_3, af_simbion | tm_6037 | configs/misc/cycle_task.ltx:10136 |
| 037014 | chain | ammo_super_gauss ×5 | {+sidor_stvol_done -acv_treplo} | reward_item=af_armor_4 | tm_6037 | configs/misc/cycle_task.ltx:10145 |
| 037015 | chain | ammo_23x76_shrap ×5 | {+sidor_stvol_done -acv_treplo} | reward_item=wpn_hand_axe, outfit_lethalspeed_exo_m2, wpn_svds, arhara_obman29; reward_info=acv_brave | tm_6037 | configs/misc/cycle_task.ltx:10154 |

## Вендор 038: story 19811

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 038000 | find_item | wpn_toz34_short ×2 | {+dyak_help_done} | reward_item=ammo_12x70_buck | tm_5038 | configs/misc/cycle_task.ltx:10168 |
| 038001 | find_item | wpn_mg42 ×– | {+dyak_help_done} | reward_item=part_deathclaw_antler; reward_treasure=true | tm_5038 | configs/misc/cycle_task.ltx:10176 |
| 038002 | find_item | wpn_m1891_30_scope ×– | {+dyak_help_done} | reward_random=0,1 | tm_5038 | configs/misc/cycle_task.ltx:10183 |
| 038003 | find_item | energy_drink ×10 | {+dyak_help_done} | reward_item=sigaret, antirad; reward_random=3,1 | tm_5038 | configs/misc/cycle_task.ltx:10189 |
| 038004 | find_item | wpn_rg6_m1 ×– | {+dyak_help_done} | reward_item=outfit_specnaz_m1, nv_bad; reward_treasure=true | tm_5038 | configs/misc/cycle_task.ltx:10198 |
| 038005 | find_item | killer_blue_exoskeleton ×– | {+dyak_help_done} | reward_item=part_bear_paw; reward_random=2,1,3,1 | tm_5038 | configs/misc/cycle_task.ltx:10206 |
| 038006 | kill_stalker | pri_respawn_dolg ×– | {+bar_deactivate_radar_done} | reward_item=nebo_heavy_outfit, ammo_12x70_kart; reward_random=6,1 | tm_2038 | configs/misc/cycle_task.ltx:10214 |
| 038007 | kill_stalker | agr_soldier_regular ×– | {+dyak_help_done} | reward_item=af_babka_1; reward_random=1,2 | tm_2038 | configs/misc/cycle_task.ltx:10221 |
| 038008 | kill_stalker | killer_boevik6 ×– | {+atp_propusk_shurup_done} | reward_item=matras; reward_random=1,2 | tm_2038 | configs/misc/cycle_task.ltx:10228 |
| 038009 | eliminate_lager | bloodsucker_marsh ×– | {+dyak_help_done} | reward_item=ammo_12x70_kart, 2 | tm_0038 | configs/misc/cycle_task.ltx:10235 |
| 038010 | eliminate_lager | marsh_fracture ×– | {+dyak_help_done} | reward_item=ammo_12x70_buck, 2 | tm_0038 | configs/misc/cycle_task.ltx:10242 |
| 038011 | eliminate_lager | marsh_church_band ×– | {+dyak_help_done} | reward_treasure=true | tm_0038 | configs/misc/cycle_task.ltx:10249 |
| 038012 | eliminate_lager | rosf_monstr4 ×– | {+atp_propusk_shurup_done} | reward_random=1,2,5,1; reward_treasure=true | tm_0038 | configs/misc/cycle_task.ltx:10256 |
| 038013 | eliminate_lager | darkscape_flesh_6 ×– | {+val_actor_on_bandits_base} | reward_item=part_raptor_kogot; reward_random=2,1 | tm_0038 | configs/misc/cycle_task.ltx:10265 |
| 038014 | eliminate_lager | aes1_mechki3_monolith ×– | {+sar_monolith_destroy} | reward_item=af_caterpillar; reward_random=2,1,3,1; reward_treasure=true | tm_0038 | configs/misc/cycle_task.ltx:10274 |
| 038015 | chain | part_spleen_rat ×100 | {+sidor_chip -acv_treplo} | reward_item=wpn_aek971_otdaca; reward_random=8,5; reward_money=10000 | tm_6038 | configs/misc/cycle_task.ltx:10283 |
| 038016 | chain | part_face_tushkano ×100 | {+sidor_chip -acv_treplo} | reward_item=wpn_aek972_otdaca; reward_random=8,5; reward_money=10000 | tm_6038 | configs/misc/cycle_task.ltx:10294 |
| 038017 | chain | part_dog_tail ×100 | {+sidor_chip -acv_treplo} | reward_item=wpn_aek973_otdaca; reward_random=8,5; reward_money=10000 | tm_6038 | configs/misc/cycle_task.ltx:10305 |
| 038018 | chain | part_boar_leg ×100 | {+sidor_chip -acv_treplo} | reward_item=wpn_fn2000_otdaca_ves; reward_random=1,5; reward_money=10000 | tm_6038 | configs/misc/cycle_task.ltx:10316 |
| 038019 | chain | part_flesh_eye ×100 | {+sidor_chip -acv_treplo} | reward_item=arhara_obman16, af_pero, wpn_hk416_m1, ammo_23x76_shrap, 5; reward_money=25000; reward_info=acv_centurion | tm_6038 | configs/misc/cycle_task.ltx:10327 |

## Вендор 039: story 9622

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 039000 | find_item | suvorotka ×2 | {+koloda_den_done} | reward_random=7,1 | tm_5039 | configs/misc/cycle_task.ltx:10342 |
| 039001 | find_item | amk_metka ×3 | {+koloda_den_done} | reward_item=bomba_mina_b; reward_random=1,1,8,1 | tm_5039 | configs/misc/cycle_task.ltx:10349 |
| 039002 | find_item | dolg_black_exoskeleton ×– | {+koloda_den_done} | reward_item=wpn_pkm, grenade_f1_double, 2; reward_money=9000; reward_treasure=true | tm_5039 | configs/misc/cycle_task.ltx:10357 |
| 039003 | find_item | wpn_xm8_para_sk2 ×– | {+koloda_den_done} | reward_item=af_eye_voron | tm_5039 | configs/misc/cycle_task.ltx:10366 |
| 039004 | find_item | drug_booster ×– | {+koloda_den_done} | reward_item=bomba_mina_n, ammo_zhekan_izomorf | tm_5039 | configs/misc/cycle_task.ltx:10374 |
| 039005 | find_item | morphin ×– | {+koloda_den_done} | reward_money=10000; reward_treasure=true | tm_5039 | configs/misc/cycle_task.ltx:10381 |
| 039006 | find_item | wpn_spas12 ×– | {+koloda_den_done} | reward_treasure=true | tm_5039 | configs/misc/cycle_task.ltx:10389 |
| 039007 | find_item | ammo_vog-25 ×5 | {+koloda_den_done} | reward_item=ammo_zhekan_izomorf; reward_random=1,1 | tm_5039 | configs/misc/cycle_task.ltx:10397 |
| 039008 | kill_stalker | rad_monolith_respawn_2 ×– | {+koloda_den_done} | reward_item=monolit_outfit, part_deathclaw_antler | tm_2039 | configs/misc/cycle_task.ltx:10406 |
| 039009 | kill_stalker | bar_stalker_respawn_2 ×– | {+koloda_den_done} | reward_item=ammo_8.6x70_ap; reward_random=5,1 | tm_2039 | configs/misc/cycle_task.ltx:10412 |
| 039010 | kill_stalker | stalker_bandit_gopar ×– | {+koloda_den_done} | reward_item=medkit_army; reward_random=2,1,5,1 | tm_2039 | configs/misc/cycle_task.ltx:10419 |
| 039011 | kill_stalker | stalker_ki_resp ×– | {+koloda_den_done} | reward_item=ammo_7.92x57_fmj, vodka; reward_random=4,1 | tm_2039 | configs/misc/cycle_task.ltx:10426 |
| 039012 | kill_stalker | stalker_bandit_11 ×– | {+koloda_den_done} | reward_item=ammo_20x76_buck; reward_random=2,1,5,1 | tm_2039 | configs/misc/cycle_task.ltx:10434 |
| 039013 | kill_stalker | military_neytral_respawn_2 ×– | {+koloda_den_done} | reward_item=sigaret, 5; reward_random=4,1,7,1 | tm_2039 | configs/misc/cycle_task.ltx:10442 |
| 039014 | eliminate_lager | rosf_monstr14 ×– | {+atp_propusk_shurup_done} | reward_item=ammo_12x70_buck, 2; reward_treasure=true | tm_0039 | configs/misc/cycle_task.ltx:10450 |
| 039015 | monster_part | part_tarakan ×3 | {+koloda_den_done} | reward_random=1,2 | tm_3039 | configs/misc/cycle_task.ltx:10458 |
| 039016 | monster_part | part_winger_liver ×3 | {+koloda_den_done} | reward_random=1,2 | tm_3039 | configs/misc/cycle_task.ltx:10465 |
| 039017 | monster_part | part_fracture_hand ×3 | {+koloda_den_done} | reward_item=ammo_20x76_buck, grenade_m61; reward_random=8,1 | tm_3039 | configs/misc/cycle_task.ltx:10472 |
| 039018 | monster_part | part_chimera_kogot ×3 | {+koloda_den_done} | reward_random=1,1,4,1 | tm_3039 | configs/misc/cycle_task.ltx:10480 |
| 039019 | monster_part | part_parazit ×– | {+koloda_den_done} | reward_random=7,1 | tm_3039 | configs/misc/cycle_task.ltx:10488 |
| 039020 | monster_part | part_rudiment_big ×– | {+koloda_den_done} | reward_treasure=true | tm_3039 | configs/misc/cycle_task.ltx:10495 |
| 039021 | monster_part | part_gnomius ×3 | {+koloda_den_done} | reward_item=acumm | tm_3039 | configs/misc/cycle_task.ltx:10502 |
| 039022 | monster_part | part_zombie_hand ×10 | {+koloda_den_done} | reward_item=science_teleport | tm_3039 | configs/misc/cycle_task.ltx:10510 |
| 039023 | chain | wpn_addon_scope ×– | {+koloda_den_done -acv_treplo} | reward_item=ammo_12x70_buck, part_frog_leg, 2 | tm_6039 | configs/misc/cycle_task.ltx:10518 |
| 039024 | chain | wpn_zf4 ×– | {+koloda_den_done -acv_treplo} | reward_item=ammo_410_buck, part_fang_wolf, 2 | tm_6039 | configs/misc/cycle_task.ltx:10526 |
| 039025 | chain | wpn_addon_scope_m2 ×– | {+koloda_den_done -acv_treplo} | reward_item=ammo_12x70_buck, part_burer_hand, 2 | tm_6039 | configs/misc/cycle_task.ltx:10534 |
| 039026 | chain | wpn_pk-a_scope ×– | {+koloda_den_done -acv_treplo} | reward_item=ammo_12x76_zhekan, part_krovosos_jaw, 2 | tm_6039 | configs/misc/cycle_task.ltx:10542 |
| 039027 | chain | wpn_addon_pu_scope ×– | {+koloda_den_done -acv_treplo} | reward_item=ammo_12x70_kart, part_stinger_sting, 2 | tm_6039 | configs/misc/cycle_task.ltx:10550 |
| 039028 | chain | wpn_addon_scope_1p78 ×– | {+koloda_den_done -acv_treplo} | reward_item=ammo_zhekan_izomorf, part_zombie_teeth, 2 | tm_6039 | configs/misc/cycle_task.ltx:10558 |
| 039029 | chain | wpn_addon_acog ×– | {+koloda_den_done -acv_treplo} | reward_item=ammo_410_dart, part_zombie_hand, 2 | tm_6039 | configs/misc/cycle_task.ltx:10566 |
| 039030 | chain | wpn_hensoldt_scope ×– | {+koloda_den_done -acv_treplo} | reward_item=ammo_12x76_zhekan, part_raptor_kogot | tm_6039 | configs/misc/cycle_task.ltx:10574 |
| 039031 | chain | wpn_addon_scope_m3 ×– | {+koloda_den_done -acv_treplo} | reward_item=ammo_12x76_dart, part_nosales_tongue, 2 | tm_6039 | configs/misc/cycle_task.ltx:10582 |
| 039032 | chain | wpn_tulip_scope ×– | {+koloda_den_done -acv_treplo} | reward_item=ammo_12x76_dart, part_spider_gland, 2 | tm_6039 | configs/misc/cycle_task.ltx:10590 |
| 039033 | chain | wpn_barska_scope ×– | {+koloda_den_done -acv_treplo} | reward_item=ammo_12x70_kart, part_bear_paw, 2 | tm_6039 | configs/misc/cycle_task.ltx:10598 |
| 039034 | chain | wpn_addon_acog_r ×– | {+koloda_den_done -acv_treplo} | reward_item=ammo_12x70_kart, part_carlic_hand, 2 | tm_6039 | configs/misc/cycle_task.ltx:10606 |
| 039035 | chain | wpn_addon_scope1 ×– | {+koloda_den_done -acv_treplo} | reward_item=ammo_12x70_kart, part_rotan_heart, 2 | tm_6039 | configs/misc/cycle_task.ltx:10614 |
| 039036 | chain | wpn_addon_scope_hanter ×– | {+koloda_den_done -acv_treplo} | reward_item=ammo_zhekan_izomorf, part_psevdogigant_hand, 2 | tm_6039 | configs/misc/cycle_task.ltx:10622 |
| 039037 | chain | wpn_addon_g36 ×– | {+koloda_den_done -acv_treplo} | reward_item=ammo_12x70_buck, part_plague_hand | tm_6039 | configs/misc/cycle_task.ltx:10630 |
| 039038 | chain | wpn_addon_elcan ×– | {+koloda_den_done -acv_treplo} | reward_item=ammo_12x70_buck, part_vypolzen_hrebet, 2 | tm_6039 | configs/misc/cycle_task.ltx:10638 |
| 039039 | chain | wpn_scope_lepoid ×– | {+koloda_den_done -acv_treplo} | reward_item=ammo_zhekan_izomorf, part_zanoza_leg, 2 | tm_6039 | configs/misc/cycle_task.ltx:10646 |
| 039040 | chain | wpn_addon_optik ×– | {+koloda_den_done -acv_treplo} | reward_item=ammo_12x70_kart, part_krovosos_red_jaw | tm_6039 | configs/misc/cycle_task.ltx:10654 |
| 039041 | chain | wpn_addon_scope_m1 ×– | {+koloda_den_done -acv_treplo} | reward_item=ammo_12x70_kart, part_burer_red_hand | tm_6039 | configs/misc/cycle_task.ltx:10662 |
| 039042 | chain | wpn_addon_scope_ar15 ×– | {+koloda_den_done} | reward_item=bezoar, ammo_5.45x39_izomorf | tm_6039 | configs/misc/cycle_task.ltx:10670 |
| 039043 | chain | wpn_addon_scope_pks07 ×– | {+koloda_den_done -acv_treplo} | reward_item=part_biomassa_growth, ammo_zhekan_izomorf, 2 | tm_6039 | configs/misc/cycle_task.ltx:10678 |
| 039044 | chain | wpn_addon_scope_pgo_7v ×– | {+koloda_den_done -acv_treplo} | reward_item=part_deathclaw_antler, ammo_9x39_izomorf | tm_6039 | configs/misc/cycle_task.ltx:10686 |
| 039045 | chain | wpn_addon_schmidt_bender ×– | {+koloda_den_done -acv_treplo} | reward_item=mozg, ammo_7.62x54_izomorf | tm_6039 | configs/misc/cycle_task.ltx:10694 |
| 039046 | chain | wpn_addon_scope_nightforce ×– | {+koloda_den_done -acv_treplo} | reward_item=wpn_sayga410, af_power_3, repair_item_xo, af_armor_4; reward_info=acv_vigigatel | tm_6039 | configs/misc/cycle_task.ltx:10702 |

## Вендор 040: story 9507

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 040000 | find_item | bread ×10 | {+dar_door3_free} | reward_random=1,2 | tm_5040 | configs/misc/cycle_task.ltx:10715 |
| 040001 | find_item | conserva ×10 | {+dar_door3_free} | reward_item=wpn_addon_silencer; reward_random=4,2 | tm_5040 | configs/misc/cycle_task.ltx:10722 |
| 040002 | find_item | flaska ×10 | {+dar_door3_free} | reward_random=8,2 | tm_5040 | configs/misc/cycle_task.ltx:10730 |
| 040003 | find_item | cigara ×10 | {+dar_door3_free} | reward_random=1,1,5,1 | tm_5040 | configs/misc/cycle_task.ltx:10737 |
| 040004 | find_item | sandwich ×10 | {+dar_door3_free} | reward_random=2,1,8,1 | tm_5040 | configs/misc/cycle_task.ltx:10745 |
| 040005 | find_item | kolbasa ×10 | {+dar_door3_free} | reward_random=1,1,2,1 | tm_5040 | configs/misc/cycle_task.ltx:10753 |
| 040006 | find_item | sweetness ×10 | {+dar_door3_free} | reward_random=5,2 | tm_5040 | configs/misc/cycle_task.ltx:10761 |
| 040007 | find_item | sigaret ×10 | {+dar_door3_free} | reward_random=2,2 | tm_5040 | configs/misc/cycle_task.ltx:10769 |
| 040008 | find_item | oceanic815 ×5 | {+dar_door3_free} | reward_random=2,1,5,1 | tm_5040 | configs/misc/cycle_task.ltx:10777 |
| 040009 | find_item | detonator ×– | {+dar_door3_free} | reward_random=8,2 | tm_5040 | configs/misc/cycle_task.ltx:10785 |
| 040010 | find_item | mushroom ×5 | {+dar_door3_free} | reward_random=1,2 | tm_5040 | configs/misc/cycle_task.ltx:10793 |
| 040011 | find_item | suvorotka ×3 | {+dar_door3_free} | reward_random=0,1 | tm_5040 | configs/misc/cycle_task.ltx:10801 |
| 040012 | find_item | device_pda_npc ×5 | {+dar_door3_free} | reward_item=ammo_357_ap_mag, 2 | tm_5040 | configs/misc/cycle_task.ltx:10809 |
| 040013 | find_item | army_counter ×5 | {+dar_door3_free} | reward_item=ammo_12x76_dart, 2; reward_random=6,1 | tm_5040 | configs/misc/cycle_task.ltx:10817 |
| 040014 | find_item | beer_a ×24 | {+dar_door3_free} | reward_random=1,2; reward_treasure=true | tm_5040 | configs/misc/cycle_task.ltx:10826 |
| 040015 | find_item | energy_drink ×10 | {+dar_door3_free} | reward_item=ammo_igl, 2; reward_random=5,1 | tm_5040 | configs/misc/cycle_task.ltx:10835 |
| 040016 | find_item | detector_simple ×– | {+dar_door3_free} | reward_item=vodka, ammo_kumul_82, 3; reward_random=2,2 | tm_5040 | configs/misc/cycle_task.ltx:10844 |
| 040017 | find_item | detector_advances ×– | {+dar_door3_free} | reward_treasure=true | tm_5040 | configs/misc/cycle_task.ltx:10852 |
| 040018 | find_item | wpn_binoc ×– | {+dar_door3_free} | reward_random=4,1,8,2 | tm_5040 | configs/misc/cycle_task.ltx:10859 |
| 040019 | chain | wpn_knife ×– | {+sidor_chip} | reward_item=wpn_colt1911; reward_money=2000 | tm_6040 | configs/misc/cycle_task.ltx:10866 |
| 040020 | chain | wpn_knifa ×– | {+sidor_chip} | reward_item=wpn_beretta; reward_money=2500 | tm_6040 | configs/misc/cycle_task.ltx:10876 |
| 040021 | chain | wpn_knif3 ×– | {+sidor_chip} | reward_item=wpn_usp; reward_money=3000 | tm_6040 | configs/misc/cycle_task.ltx:10886 |
| 040022 | chain | wpn_addon_shtyk_nozh_knife ×– | {+sidor_chip} | reward_item=wpn_fn57; reward_money=3500 | tm_6040 | configs/misc/cycle_task.ltx:10896 |
| 040023 | chain | wpn_6x4_knife ×– | {+sidor_chip} | reward_item=wpn_cz75; reward_money=4000 | tm_6040 | configs/misc/cycle_task.ltx:10906 |
| 040024 | chain | wpn_bat_a ×– | {+sidor_chip} | reward_item=wpn_p18; reward_money=4500 | tm_6040 | configs/misc/cycle_task.ltx:10916 |
| 040025 | chain | wpn_bat_b ×– | {+sidor_chip} | reward_item=wpn_usp_40; reward_money=5000 | tm_6040 | configs/misc/cycle_task.ltx:10926 |
| 040026 | chain | wpn_knife_m ×– | {+sidor_chip} | reward_item=wpn_glock21; reward_money=5500 | tm_6040 | configs/misc/cycle_task.ltx:10936 |
| 040027 | chain | wpn_knife_n ×– | {+sidor_chip} | reward_item=wpn_eagle_m1; reward_money=6000 | tm_6040 | configs/misc/cycle_task.ltx:10946 |
| 040028 | chain | wpn_knife_new ×– | {+sidor_chip} | reward_item=wpn_eagle_mark; reward_money=6500 | tm_6040 | configs/misc/cycle_task.ltx:10956 |
| 040029 | chain | wpn_elf ×– | {+sidor_chip} | reward_item=wpn_colt_col; reward_money=7000 | tm_6040 | configs/misc/cycle_task.ltx:10966 |
| 040030 | chain | wpn_trench ×– | {+sidor_chip} | reward_item=wpn_mateba; reward_money=7500 | tm_6040 | configs/misc/cycle_task.ltx:10976 |
| 040031 | chain | wpn_sw_hrt ×– | {+sidor_chip} | reward_item=wpn_beretta_m1; reward_money=8000 | tm_6040 | configs/misc/cycle_task.ltx:10986 |
| 040032 | chain | wpn_valor_blade ×– | {+sidor_chip} | reward_item=wpn_beretta_red; reward_money=8500 | tm_6040 | configs/misc/cycle_task.ltx:10996 |
| 040033 | chain | wpn_knifesurv ×– | {+sidor_chip} | reward_item=wpn_fnp45tcl; reward_money=9000 | tm_6040 | configs/misc/cycle_task.ltx:11006 |
| 040034 | chain | wpn_bush_tactik ×– | {+sidor_chip} | reward_item=wpn_walther_m2; reward_money=9000 | tm_6040 | configs/misc/cycle_task.ltx:11016 |
| 040035 | chain | wpn_knife_ghost ×– | {+sidor_chip} | reward_item=wpn_grach_921; reward_money=9000 | tm_6040 | configs/misc/cycle_task.ltx:11026 |
| 040036 | chain | wpn_oc4 ×– | {+sidor_chip} | reward_item=wpn_sw1006; reward_money=9000 | tm_6040 | configs/misc/cycle_task.ltx:11036 |
| 040037 | chain | wpn_sw_bayonet ×– | {+sidor_chip} | reward_item=wpn_browning_cust; reward_money=9000 | tm_6040 | configs/misc/cycle_task.ltx:11046 |
| 040038 | chain | wpn_knif2 ×– | {+sidor_chip} | reward_item=wpn_sw4006; reward_money=9500 | tm_6040 | configs/misc/cycle_task.ltx:11056 |
| 040039 | chain | wpn_kabar ×– | {+sidor_chip} | reward_item=nv_bast, af_medium, wpn_kac_pdw, science_teleport, 2; reward_info=acv_antiquary | tm_6040 | configs/misc/cycle_task.ltx:11066 |

## Вендор 041: story 19816

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 041000 | artefact | caps_ice ×– | – | reward_item=ammo_357_ap_mag, 2; reward_random=4,1 | tm_4041 | configs/misc/cycle_task.ltx:11080 |
| 041001 | artefact | caps_zharka ×– | – | reward_item=ammo_9x21_10, 2; reward_random=4,1 | tm_4041 | configs/misc/cycle_task.ltx:11086 |
| 041002 | artefact | caps_mosquito_bald ×– | – | reward_item=ammo_50ae_hp, 2; reward_random=4,1 | tm_4041 | configs/misc/cycle_task.ltx:11092 |
| 041003 | artefact | caps_mincer ×– | – | reward_item=ammo_10x25_hp, 2; reward_random=4,1 | tm_4041 | configs/misc/cycle_task.ltx:11098 |
| 041004 | artefact | caps_gravi ×– | – | reward_item=ammo_500, 2; reward_random=4,1 | tm_4041 | configs/misc/cycle_task.ltx:11104 |
| 041005 | artefact | caps_ameba ×– | – | reward_item=ammo_5.7x28_ap, 2; reward_random=4,1 | tm_4041 | configs/misc/cycle_task.ltx:11111 |
| 041006 | artefact | caps_electra ×– | – | reward_item=ammo_9x19_7h21, 2; reward_random=4,1 | tm_4041 | configs/misc/cycle_task.ltx:11118 |

## Вендор 042: story 19806

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 042000 | artefact | af_dummy_dummy ×– | {+zemlyk_zadanie1_done} | reward_random=1,2 | tm_4042 | configs/misc/cycle_task.ltx:11128 |
| 042001 | artefact | mutant_poltergeist_cocoon ×– | {+zemlyk_zadanie1_done} | reward_random=2,2 | tm_4042 | configs/misc/cycle_task.ltx:11134 |
| 042002 | artefact | af_caterpillar ×– | {+zemlyk_zadanie1_done} | reward_random=3,1,6,1 | tm_4042 | configs/misc/cycle_task.ltx:11140 |
| 042003 | artefact | af_spirit_2 ×– | {+zemlyk_zadanie1_done} | reward_item=art_acumm, 2; reward_random=2,1,4,1 | tm_4042 | configs/misc/cycle_task.ltx:11146 |
| 042004 | artefact | af_soul ×– | {+zemlyk_zadanie1_done} | reward_item=ammo_12x70_buck, ammo_9x21_10 | tm_4042 | configs/misc/cycle_task.ltx:11154 |
| 042005 | artefact | af_armor_3 ×– | {+zemlyk_zadanie1_done} | reward_item=ammo_12.7x55_ap, 2; reward_random=6,1 | tm_4042 | configs/misc/cycle_task.ltx:11161 |
| 042006 | find_item | ammo_minigun ×– | {+zemlyk_zadanie1_done} | reward_item=part_raptor_kogot; reward_random=5,2 | tm_5042 | configs/misc/cycle_task.ltx:11169 |
| 042007 | find_item | exo_bandit_outfit ×– | {+zemlyk_zadanie1_done} | reward_item=ammo_12.7x108, 2; reward_random=7,1 | tm_5042 | configs/misc/cycle_task.ltx:11176 |
| 042008 | find_item | antizombie ×– | {+zemlyk_zadanie1_done} | reward_item=ammo_5.45x39_izomorf, 2; reward_random=5,1 | tm_5042 | configs/misc/cycle_task.ltx:11185 |
| 042009 | find_item | wpn_knife_new ×– | {+zemlyk_zadanie1_done} | reward_item=af_babka_3; reward_random=3,1 | tm_5042 | configs/misc/cycle_task.ltx:11193 |
| 042010 | eliminate_lager | generators_chimera ×– | {+zemlyk_zadanie1_done} | reward_random=1,3 | tm_0042 | configs/misc/cycle_task.ltx:11202 |
| 042011 | eliminate_lager | gener_kaban_two ×– | {+zemlyk_zadanie1_done} | reward_item=ammo_zhekan_izomorf, 2; reward_random=5,1 | tm_0042 | configs/misc/cycle_task.ltx:11209 |

## Вендор 043: story 505

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 043000 | chain | wpn_cz75 ×– | {+sidor_chip} | reward_random=1,3; reward_money=2000 | tm_6043 | configs/misc/cycle_task.ltx:11220 |
| 043001 | chain | wpn_br1935 ×– | {+sidor_chip} | reward_random=1,3; reward_money=2500 | tm_6043 | configs/misc/cycle_task.ltx:11230 |
| 043002 | chain | wpn_mp445 ×– | {+sidor_chip} | reward_random=1,3; reward_money=3000 | tm_6043 | configs/misc/cycle_task.ltx:11240 |
| 043003 | chain | wpn_walther_921 ×– | {+sidor_chip} | reward_random=1,3; reward_money=3500 | tm_6043 | configs/misc/cycle_task.ltx:11250 |
| 043004 | chain | wpn_gyrza ×– | {+sidor_chip} | reward_random=1,3; reward_money=4000 | tm_6043 | configs/misc/cycle_task.ltx:11260 |
| 043005 | chain | wpn_colt_coonan ×– | {+sidor_chip} | reward_random=1,3; reward_money=4500 | tm_6043 | configs/misc/cycle_task.ltx:11270 |
| 043006 | chain | wpn_pb_m1 ×– | {+sidor_chip} | reward_random=1,3; reward_money=5000 | tm_6043 | configs/misc/cycle_task.ltx:11280 |
| 043007 | chain | wpn_sig226 ×– | {+sidor_chip} | reward_random=1,3; reward_money=5000 | tm_6043 | configs/misc/cycle_task.ltx:11290 |
| 043008 | chain | wpn_walther_m2 ×– | {+sidor_chip} | reward_random=1,3; reward_money=5000 | tm_6043 | configs/misc/cycle_task.ltx:11300 |
| 043009 | chain | wpn_gsh18_m1 ×– | {+sidor_chip} | reward_random=1,3; reward_money=5500 | tm_6043 | configs/misc/cycle_task.ltx:11310 |
| 043010 | chain | wpn_sw1006 ×– | {+sidor_chip} | reward_random=1,3; reward_money=6000 | tm_6043 | configs/misc/cycle_task.ltx:11320 |
| 043011 | chain | wpn_walther_40sw ×– | {+sidor_chip} | reward_random=1,3; reward_money=6500 | tm_6043 | configs/misc/cycle_task.ltx:11330 |
| 043012 | chain | wpn_grach_921 ×– | {+sidor_chip} | reward_random=1,3; reward_money=7000 | tm_6043 | configs/misc/cycle_task.ltx:11340 |
| 043013 | chain | wpn_browning_cust ×– | {+sidor_chip} | reward_random=1,3; reward_money=7500 | tm_6043 | configs/misc/cycle_task.ltx:11350 |
| 043014 | chain | wpn_delta_elite ×– | {+sidor_chip} | reward_random=1,3; reward_money=8000 | tm_6043 | configs/misc/cycle_task.ltx:11360 |
| 043015 | chain | wpn_bren_ten ×– | {+sidor_chip} | reward_random=1,3; reward_money=8500 | tm_6043 | configs/misc/cycle_task.ltx:11370 |
| 043016 | chain | wpn_s3000 ×– | {+sidor_chip} | reward_random=1,3; reward_money=9000 | tm_6043 | configs/misc/cycle_task.ltx:11380 |
| 043017 | chain | wpn_sw4006 ×– | {+sidor_chip} | reward_random=1,3; reward_money=9000 | tm_6043 | configs/misc/cycle_task.ltx:11390 |
| 043018 | chain | wpn_tt33_m1 ×– | {+sidor_chip} | reward_random=1,3; reward_money=9500 | tm_6043 | configs/misc/cycle_task.ltx:11400 |
| 043019 | chain | wpn_sw40p ×– | {+sidor_chip} | reward_random=1,3; reward_money=9500 | tm_6043 | configs/misc/cycle_task.ltx:11410 |
| 043020 | chain | wpn_mauser ×– | {+sidor_chip} | reward_item=cube_chip, af_kristal_blue, wpn_m_134, af_teleport; reward_info=acv_expert | tm_6043 | configs/misc/cycle_task.ltx:11420 |

## Вендор 044: story 9971

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 044000 | artefact | af_rusty_kristall ×– | {+kalinin_zadan_done} | reward_random=2,1 | tm_4044 | configs/misc/cycle_task.ltx:11434 |
| 044001 | artefact | af_dummy_glassbeads ×– | {+kalinin_zadan_done} | reward_item=fosfor_light; reward_random=2,1,5,1 | tm_4044 | configs/misc/cycle_task.ltx:11440 |
| 044002 | artefact | af_soul ×– | {+kalinin_zadan_done} | reward_item=ammo_12x70_kart; reward_random=5,1 | tm_4044 | configs/misc/cycle_task.ltx:11447 |
| 044003 | artefact | mutant_gigant_cocoon ×– | {+kalinin_zadan_done} | reward_random=6,2 | tm_4044 | configs/misc/cycle_task.ltx:11455 |
| 044004 | monster_part | part_stinger_sting ×3 | – | reward_random=1,1,4,1 | tm_3044 | configs/misc/cycle_task.ltx:11462 |
| 044005 | monster_part | part_spider_gland ×3 | – | reward_item=bomba_small; reward_random=1,2 | tm_3044 | configs/misc/cycle_task.ltx:11468 |
| 044006 | find_item | kolbasa ×10 | {+kalinin_zadan_done} | reward_random=2,1,8,1 | tm_5044 | configs/misc/cycle_task.ltx:11475 |
| 044007 | find_item | sigaret ×10 | {+kalinin_zadan_done} | reward_random=1,1,8,2 | tm_5044 | configs/misc/cycle_task.ltx:11482 |
| 044008 | find_item | grenade_rgd5 ×10 | {+kalinin_zadan_done} | reward_item=part_zanoza_leg; reward_random=7,1 | tm_5044 | configs/misc/cycle_task.ltx:11489 |
| 044009 | find_item | exo_outfit ×– | {+kalinin_zadan_done} | reward_item=part_deathclaw_antler; reward_random=4,2; reward_treasure=true | tm_5044 | configs/misc/cycle_task.ltx:11497 |
| 044010 | find_item | militaryspec_outfit ×– | {+kalinin_zadan_done} | reward_item=ammo_12.7x108; reward_random=1,1 | tm_5044 | configs/misc/cycle_task.ltx:11506 |
| 044011 | find_item | grenade_flash ×10 | {+kalinin_zadan_done} | reward_item=ammo_7.62x51box, drug_booster | tm_5044 | configs/misc/cycle_task.ltx:11515 |
| 044012 | kill_stalker | lim_monolith_respawn_2 ×– | {+kalinin_zadan_done} | reward_item=wpn_scorpion_evo; reward_money=10000 | tm_2044 | configs/misc/cycle_task.ltx:11523 |
| 044013 | kill_stalker | val_bandit_respawn_4 ×– | {+kalinin_zadan_done} | reward_item=ammo_20x76_buck; reward_random=5,1,8,1 | tm_2044 | configs/misc/cycle_task.ltx:11530 |
| 044014 | kill_stalker | mil_arhara_naemnik2 ×– | {+kalinin_zadan_done} | reward_item=wpn_m4a1, grenade_m61 | tm_2044 | configs/misc/cycle_task.ltx:11537 |
| 044015 | eliminate_lager | atp_dog1 ×– | {+kalinin_zadan_done} | reward_item=ammo_vog-25p, 2; reward_random=1,1 | tm_0044 | configs/misc/cycle_task.ltx:11543 |
| 044016 | eliminate_lager | atp_gigant_udereva ×– | {+kalinin_zadan_done} | reward_random=2,2,6,1 | tm_0044 | configs/misc/cycle_task.ltx:11551 |
| 044017 | eliminate_lager | atp_flesh1 ×– | {+kalinin_zadan_done} | reward_random=8,2 | tm_0044 | configs/misc/cycle_task.ltx:11558 |
| 044018 | eliminate_lager | atp_fabrika_bandit ×– | {+kalinin_zadan_done} | reward_item=wpn_abakan_m2 | tm_0044 | configs/misc/cycle_task.ltx:11565 |
| 044019 | eliminate_lager | aes1_emkost_controller ×– | {+sar_monolith_destroy} | reward_item=af_arhara_globus, wpn_ak74_m2; reward_random=3,2 | tm_0044 | configs/misc/cycle_task.ltx:11572 |
| 044020 | chain | wpn_l85_m2 ×3 | {+kalinin_dog_done -acv_treplo} | reward_item=af_night_star, af_electra_moonlight, af_dummy_spring | tm_6044 | configs/misc/cycle_task.ltx:11581 |
| 044021 | chain | wpn_g3 ×2 | {+kalinin_dog_done -acv_treplo} | reward_item=af_gold_fish, af_dummy_battery, af_cristall | tm_6044 | configs/misc/cycle_task.ltx:11591 |
| 044022 | chain | wpn_hk417_sk1 ×2 | {+kalinin_dog_done -acv_treplo} | reward_item=af_caterpillar, af_dummy_pellicle, af_ameba_mica | tm_6044 | configs/misc/cycle_task.ltx:11601 |
| 044023 | chain | wpn_g3sg1 ×2 | {+kalinin_dog_done -acv_treplo} | reward_item=af_rusty_sea-urchin, af_simbion, af_fuzz_kolobok | tm_6044 | configs/misc/cycle_task.ltx:11611 |
| 044024 | chain | wpn_galil ×2 | {+kalinin_dog_done -acv_treplo} | reward_item=af_dummy_glassbeads, af_ameba_slug, af_gravi | tm_6044 | configs/misc/cycle_task.ltx:11621 |
| 044025 | chain | wpn_sl8 ×2 | {+kalinin_dog_done -acv_treplo} | reward_item=af_dummy_dummy, af_dik_1 | tm_6044 | configs/misc/cycle_task.ltx:11631 |
| 044026 | chain | wpn_hk417_camo ×– | {+kalinin_dog_done -acv_treplo} | reward_item=af_cry_2, af_kol_2 | tm_6044 | configs/misc/cycle_task.ltx:11641 |
| 044027 | chain | wpn_vint14 ×– | {+kalinin_dog_done -acv_treplo} | reward_item=af_kol_1, af_armor_2 | tm_6044 | configs/misc/cycle_task.ltx:11650 |
| 044028 | chain | wpn_lr300_m1 ×– | {+kalinin_dog_done -acv_treplo} | reward_item=af_dik_3, af_armor_4 | tm_6044 | configs/misc/cycle_task.ltx:11659 |
| 044029 | chain | wpn_zastava_m76 ×– | {+kalinin_dog_done -acv_treplo} | reward_item=af_cry_3, af_babka_3 | tm_6044 | configs/misc/cycle_task.ltx:11668 |
| 044030 | chain | wpn_mk14 ×– | {+kalinin_dog_done -acv_treplo} | reward_item=af_kol_3, af_pudd_2 | tm_6044 | configs/misc/cycle_task.ltx:11677 |
| 044031 | chain | wpn_rem700 ×– | {+kalinin_dog_done -acv_treplo} | reward_item=af_dik_3, af_pudd_4 | tm_6044 | configs/misc/cycle_task.ltx:11686 |
| 044032 | chain | wpn_sr25_mk11_mod0_sk1 ×– | {+kalinin_dog_done -acv_treplo} | reward_item=af_babka_2, af_pudd_3 | tm_6044 | configs/misc/cycle_task.ltx:11695 |
| 044033 | chain | ammo_5.56x45_ss190 ×40 | {+kalinin_dog_done -acv_treplo} | reward_item=af_dik_4, af_armor_4 | tm_6044 | configs/misc/cycle_task.ltx:11704 |
| 044034 | chain | ammo_7.62x51_fmj ×40 | {+kalinin_dog_done -acv_treplo} | reward_item=af_kol_4, af_babka_4 | tm_6044 | configs/misc/cycle_task.ltx:11713 |
| 044035 | chain | wpn_addon_sil_556_ar ×5 | {+kalinin_dog_done -acv_treplo} | reward_item=af_dummy_pellicle_red | tm_6044 | configs/misc/cycle_task.ltx:11722 |
| 044036 | chain | wpn_addon_sil_762_ar ×5 | {+kalinin_dog_done -acv_treplo} | reward_item=af_dummy_spring_red | tm_6044 | configs/misc/cycle_task.ltx:11731 |
| 044037 | chain | ammo_7.92x57_fmj ×15 | {+kalinin_dog_done -acv_treplo} | reward_item=af_power | tm_6044 | configs/misc/cycle_task.ltx:11740 |
| 044038 | chain | wpn_awp ×– | {+kalinin_dog_done -acv_treplo} | reward_item=af_spirit_4, af_electro_crystal_thorn | tm_6044 | configs/misc/cycle_task.ltx:11749 |
| 044039 | chain | wpn_fn2000_sniper ×– | {+kalinin_dog_done -acv_treplo} | reward_item=af_sunlight, wpn_cs5, af_teleport; reward_money=100000; reward_info=acv_monosniper | tm_6044 | configs/misc/cycle_task.ltx:11758 |

## Вендор 045: story 14003

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 045000 | artefact | af_fuzz_kolobok ×– | {+kalmyak_need_done} | reward_item=wpn_tulip_scope; reward_random=4,1 | tm_4045 | configs/misc/cycle_task.ltx:11773 |
| 045001 | artefact | af_night_star ×– | {+kalmyak_need_done} | reward_item=part_zanoza_leg; reward_random=2,1 | tm_4045 | configs/misc/cycle_task.ltx:11780 |
| 045002 | artefact | mutant_flesh_cocoon ×– | {+kalmyak_need_done} | reward_random=2,1,6,1 | tm_4045 | configs/misc/cycle_task.ltx:11787 |
| 045003 | artefact | af_kol_3 ×– | {+kalmyak_need_done} | reward_random=3,1; reward_treasure=true | tm_4045 | configs/misc/cycle_task.ltx:11793 |
| 045004 | artefact | af_kol_4 ×– | {+kalmyak_need_done} | reward_item=nebo_exo_outfit | tm_4045 | configs/misc/cycle_task.ltx:11801 |
| 045005 | find_item | ammo_7.62x51box ×– | {+kalmyak_need_done} | reward_item=part_digitis_biblio | tm_5045 | configs/misc/cycle_task.ltx:11808 |
| 045006 | find_item | ammo_minigun ×2 | {+kalmyak_need_done} | reward_item=af_spirit_1; reward_random=6,1 | tm_5045 | configs/misc/cycle_task.ltx:11814 |
| 045007 | find_item | detector_simple ×– | {+kalmyak_need_done} | reward_item=wpn_ak105, wpn_pbs-4_silencer | tm_5045 | configs/misc/cycle_task.ltx:11822 |
| 045008 | find_item | wpn_ppsh41_sk2 ×– | {+kalmyak_need_done} | reward_random=3,1,4,1 | tm_5045 | configs/misc/cycle_task.ltx:11828 |
| 045009 | find_item | ecolog_outfit ×– | {+kalmyak_need_done} | reward_item=part_carlic_hand, 2; reward_random=1,1,6,1 | tm_5045 | configs/misc/cycle_task.ltx:11836 |
| 045010 | find_item | detector_elite ×– | {+kalmyak_need_done} | reward_item=acumm; reward_treasure=true | tm_5045 | configs/misc/cycle_task.ltx:11845 |
| 045011 | kill_stalker | ros_bandit_respawn_3 ×– | {+kalmyak_need_done} | reward_item=wpn_mp5_m2 | tm_2045 | configs/misc/cycle_task.ltx:11853 |
| 045012 | kill_stalker | mil_freedom_respawn_2 ×– | {+kalmyak_need_done} | reward_item=part_nosales_tongue, 2; reward_random=2,1,6,1 | tm_2045 | configs/misc/cycle_task.ltx:11859 |
| 045013 | kill_stalker | labirint_monolit_respawn_2 ×– | {+kalmyak_need_done} | reward_item=ammo_12.7x55_fmj, 2; reward_treasure=true | tm_2045 | configs/misc/cycle_task.ltx:11866 |
| 045014 | eliminate_lager | boar_marsh ×– | {+kalmyak_need_done} | reward_item=ammo_410_buck, nebo_light_outfit; reward_random=5,1 | tm_0045 | configs/misc/cycle_task.ltx:11873 |
| 045015 | eliminate_lager | marsh_bloodsucker_effector ×– | {+kalmyak_need_done} | reward_item=ammo_9x39_sp5, 2 | tm_0045 | configs/misc/cycle_task.ltx:11881 |
| 045016 | eliminate_lager | rosf_monstr8 ×– | {+atp_propusk_shurup_done} | reward_item=nebo_heavy_outfit; reward_random=1,2 | tm_0045 | configs/misc/cycle_task.ltx:11888 |
| 045017 | monster_part | bezoar ×– | {+kalmyak_need_done} | reward_item=ammo_20x76_buck; reward_random=6,1 | tm_3045 | configs/misc/cycle_task.ltx:11897 |
| 045018 | monster_part | part_vypolzen_hrebet ×– | {+kalmyak_need_done} | reward_item=ammo_12x70_kart; reward_random=5,1 | tm_3045 | configs/misc/cycle_task.ltx:11904 |
| 045019 | monster_part | part_hand_kontroler ×2 | {+kalmyak_need_done} | reward_item=ammo_7.62x39_k; reward_random=5,2 | tm_3045 | configs/misc/cycle_task.ltx:11911 |
| 045020 | monster_part | part_spider_gland ×3 | {+kalmyak_need_done} | reward_item=ammo_5.45x39_izomorf; reward_random=8,2 | tm_3045 | configs/misc/cycle_task.ltx:11919 |
| 045021 | monster_part | part_plague_hand ×– | {+kalmyak_need_done} | reward_item=af_dummy_spring_red; reward_random=0,1,6,1 | tm_3045 | configs/misc/cycle_task.ltx:11928 |
| 045022 | monster_part | part_winger_liver ×3 | {+kalmyak_need_done} | reward_item=art_acumm, 2; reward_random=1,1 | tm_3045 | configs/misc/cycle_task.ltx:11936 |
| 045023 | monster_part | part_poltergeist_glas ×2 | {+kalmyak_need_done} | reward_item=suvorotka | tm_3045 | configs/misc/cycle_task.ltx:11945 |
| 045024 | monster_part | part_zombie_teeth ×3 | {+kalmyak_need_done} | reward_item=maz; reward_random=4,2 | tm_3045 | configs/misc/cycle_task.ltx:11953 |
| 045025 | monster_part | part_boar_leg ×3 | {+kalmyak_need_done} | reward_item=ammo_410_buck, 2 | tm_3045 | configs/misc/cycle_task.ltx:11962 |
| 045026 | monster_part | part_parazit ×– | {+kalmyak_need_done} | reward_item=maz, ammo_500, 2; reward_random=6,1 | tm_3045 | configs/misc/cycle_task.ltx:11970 |
| 045027 | monster_part | part_deathclaw_antler ×– | {+kalmyak_need_done} | reward_item=af_cry_1, maz, 2; reward_random=2,1 | tm_3045 | configs/misc/cycle_task.ltx:11978 |
| 045028 | monster_part | part_fang_wolf ×3 | {+kalmyak_need_done} | reward_item=vodka, af_electra_moonlight | tm_3045 | configs/misc/cycle_task.ltx:11986 |
| 045029 | chain | ammo_12x76_zhekan ×50 | {+kalmyak_need_done +sidor_chip} | reward_item=maz, 5; reward_random=3,3,4,1 | tm_6045 | configs/misc/cycle_task.ltx:11994 |
| 045030 | chain | ammo_12x76_dart ×50 | {+kalmyak_need_done +sidor_chip} | reward_item=maz, 5; reward_random=3,3,4,1 | tm_6045 | configs/misc/cycle_task.ltx:12004 |
| 045031 | chain | ammo_12x70_buck ×40 | {+kalmyak_need_done +sidor_chip} | reward_item=nebo_scientific_outfit; reward_random=3,3 | tm_6045 | configs/misc/cycle_task.ltx:12014 |
| 045032 | chain | ammo_12x70_kart ×40 | {+kalmyak_need_done +sidor_chip} | reward_item=nebo_exo_outfit; reward_random=3,3 | tm_6045 | configs/misc/cycle_task.ltx:12024 |
| 045033 | chain | ammo_zhekan_izomorf ×30 | {+kalmyak_need_done +sidor_chip} | reward_item=exo_military_outfit; reward_random=3,2,6,2 | tm_6045 | configs/misc/cycle_task.ltx:12034 |
| 045034 | chain | ammo_410_buck ×35 | {+kalmyak_need_done +sidor_chip} | reward_item=exo_outfit; reward_random=4,3 | tm_6045 | configs/misc/cycle_task.ltx:12044 |
| 045035 | chain | ammo_410_dart ×35 | {+kalmyak_need_done +sidor_chip} | reward_item=seva_scient_outfit; reward_random=4,3 | tm_6045 | configs/misc/cycle_task.ltx:12054 |
| 045036 | chain | wpn_izh43 ×5 | {+kalmyak_need_done +sidor_chip} | reward_item=antizombie; reward_random=4,2 | tm_6045 | configs/misc/cycle_task.ltx:12064 |
| 045037 | chain | wpn_mp27 ×5 | {+kalmyak_need_done +sidor_chip} | reward_item=antizombie; reward_random=4,2 | tm_6045 | configs/misc/cycle_task.ltx:12075 |
| 045038 | chain | wpn_win101_obrez ×5 | {+kalmyak_need_done +sidor_chip} | reward_item=maz, 3; reward_random=2,2 | tm_6045 | configs/misc/cycle_task.ltx:12086 |
| 045039 | chain | wpn_wincheaster1300 ×3 | {+kalmyak_need_done +sidor_chip} | reward_item=suvorotka, 2; reward_random=2,2,4,1 | tm_6045 | configs/misc/cycle_task.ltx:12097 |
| 045040 | chain | wpn_fort500 ×3 | {+kalmyak_need_done +sidor_chip} | reward_item=antizombie; reward_random=2,2,4,1 | tm_6045 | configs/misc/cycle_task.ltx:12108 |
| 045041 | chain | wpn_sayga12_sk1 ×– | {+kalmyak_need_done +sidor_chip} | reward_item=mutant_bibliotekar_cocoon, maz, 5; reward_random=4,2 | tm_6045 | configs/misc/cycle_task.ltx:12119 |
| 045042 | chain | wpn_mp153murk ×– | {+kalmyak_need_done +sidor_chip} | reward_item=af_life_heart, mutant_deathclaw_cocoon; reward_random=3,2 | tm_6045 | configs/misc/cycle_task.ltx:12129 |
| 045043 | chain | wpn_sayga410 ×– | {+kalmyak_need_done +sidor_chip} | reward_item=cube_chip, af_baloon, wpn_fn_fal_c1, af_teleport; reward_info=acv_tutsan | tm_6045 | configs/misc/cycle_task.ltx:12139 |

## Вендор 046: story 19817

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 046000 | monster_part | part_rudiment_big ×– | – | reward_item=ammo_93x64_ap; reward_random=6,1 | tm_3046 | configs/misc/cycle_task.ltx:12153 |
| 046001 | monster_part | part_carlic_hand ×3 | – | reward_item=ammo_7.62x51_ap | tm_3046 | configs/misc/cycle_task.ltx:12159 |
| 046002 | monster_part | mozg ×– | – | reward_item=ammo_408, 2 | tm_3046 | configs/misc/cycle_task.ltx:12165 |
| 046003 | monster_part | part_deathclaw_antler ×– | – | reward_item=ammo_7.62x54_izomorf; reward_random=6,1 | tm_3046 | configs/misc/cycle_task.ltx:12170 |
| 046004 | monster_part | part_digitis_biblio ×– | – | reward_item=ammo_9x39_izomorf, 2 | tm_3046 | configs/misc/cycle_task.ltx:12177 |
| 046005 | monster_part | part_biomassa_growth ×– | – | reward_item=ammo_5.45x39_izomorf, 2 | tm_3046 | configs/misc/cycle_task.ltx:12183 |
| 046006 | find_item | kolba_pustay ×– | {+ginek_vlip_done} | reward_random=3,2; reward_treasure=true | tm_5046 | configs/misc/cycle_task.ltx:12189 |
| 046007 | find_item | kolba_siniy_poln ×– | {+ginek_vlip_done} | reward_item=exo_scientist_outfit; reward_treasure=true | tm_5046 | configs/misc/cycle_task.ltx:12196 |
| 046008 | find_item | kolba_orand_poln ×– | {+ginek_vlip_done} | reward_item=af_caterpillar, af_electro_crystal_thorn; reward_treasure=true | tm_5046 | configs/misc/cycle_task.ltx:12203 |
| 046009 | find_item | kolba_krasn_poln ×– | {+snp_make_four_kolba_done} | reward_item=red_mozg; reward_treasure=true | tm_5046 | configs/misc/cycle_task.ltx:12210 |
| 046010 | chain | af_vyvert_green ×2 | {-acv_treplo} | reward_random=7,5 | tm_6046 | configs/misc/cycle_task.ltx:12217 |
| 046011 | chain | af_medusa_green ×2 | {-acv_treplo} | reward_random=7,5 | tm_6046 | configs/misc/cycle_task.ltx:12226 |
| 046012 | chain | af_blood_green ×2 | {-acv_treplo} | reward_item=wpn_mp5k_otdaca_ves, drug_booster, 5; reward_money=50000; reward_info=acv_gudvin | tm_6046 | configs/misc/cycle_task.ltx:12235 |

## Вендор 047: story 9981

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 047000 | artefact | af_fireball ×– | {+derevny_zashita_done} | reward_random=2,1 | tm_4047 | configs/misc/cycle_task.ltx:12250 |
| 047001 | artefact | af_cry_1 ×– | {+derevny_zashita_done} | reward_random=1,2 | tm_4047 | configs/misc/cycle_task.ltx:12256 |
| 047002 | artefact | af_rusty_sea-urchin ×– | {+derevny_zashita_done} | reward_item=medkit_army, 2; reward_random=2,1 | tm_4047 | configs/misc/cycle_task.ltx:12262 |
| 047003 | artefact | af_power_3 ×– | {+derevny_zashita_done} | reward_item=exo_lastday_outfit | tm_4047 | configs/misc/cycle_task.ltx:12270 |
| 047004 | find_item | ammo_7.62x54_izomorf ×2 | {+derevny_zashita_done} | reward_item=bezoar | tm_5047 | configs/misc/cycle_task.ltx:12277 |
| 047005 | find_item | foto_chaes_truba ×– | {+voronin_samopisez_done} | reward_item=wpn_fist_c4 | tm_5047 | configs/misc/cycle_task.ltx:12284 |
| 047006 | find_item | bomba_mina_n ×3 | {+derevny_zashita_done} | reward_random=3,1,6,1 | tm_5047 | configs/misc/cycle_task.ltx:12291 |
| 047007 | find_item | outfit_lethalspeed_exo_m2 ×– | {+derevny_zashita_done} | reward_item=af_teleport, 2; reward_treasure=true | tm_5047 | configs/misc/cycle_task.ltx:12298 |
| 047008 | find_item | det_artefact_indy ×– | {+derevny_zashita_done} | reward_item=wpn_fist_c3; reward_treasure=true | tm_5047 | configs/misc/cycle_task.ltx:12306 |
| 047009 | kill_stalker | rad_specnaz_respawn_specnaz ×– | {+derevny_zashita_done} | reward_item=af_pudd_1; reward_random=4,1 | tm_2047 | configs/misc/cycle_task.ltx:12314 |
| 047010 | kill_stalker | dcity_lastday_respawn_1 ×– | {+spasty_doka_done} | reward_item=ammo_7.62x51_box; reward_random=6,1,7,1; reward_treasure=true | tm_2047 | configs/misc/cycle_task.ltx:12321 |
| 047011 | eliminate_lager | lost_village_bandit ×– | {+polt_art_done} | reward_item=ammo_5.45x39_ap, 2; reward_random=5,1 | tm_0047 | configs/misc/cycle_task.ltx:12329 |
| 047012 | eliminate_lager | snork_forest ×– | {+derevny_zashita_done} | reward_item=af_electra_moonlight; reward_random=1,2 | tm_0047 | configs/misc/cycle_task.ltx:12336 |

## Вендор 048: story 9970

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 048000 | artefact | af_gravi ×– | {+krest_boar_done} | reward_random=5,1,8,1 | tm_4048 | configs/misc/cycle_task.ltx:12347 |
| 048001 | artefact | af_rusty_thorn ×– | {+krest_boar_done} | reward_item=ammo_410_buck; reward_random=8,1 | tm_4048 | configs/misc/cycle_task.ltx:12353 |
| 048002 | artefact | af_vyvert ×2 | {+krest_boar_done} | reward_item=suvorotka | tm_4048 | configs/misc/cycle_task.ltx:12360 |
| 048003 | artefact | af_cry_2 ×– | {+krest_boar_done} | reward_random=2,1,3,1 | tm_4048 | configs/misc/cycle_task.ltx:12367 |
| 048004 | artefact | af_dummy_spring_red ×– | {+krest_boar_done} | reward_item=ammo_7.92x57_ap; reward_treasure=true | tm_4048 | configs/misc/cycle_task.ltx:12374 |
| 048005 | artefact | af_life_heart ×– | {+life_heart_final} | reward_item=wpn_m249; reward_treasure=true | tm_4048 | configs/misc/cycle_task.ltx:12382 |
| 048006 | find_item | flaska ×10 | {+krest_boar_done} | reward_item=part_nosales_tongue; reward_random=2,1 | tm_5048 | configs/misc/cycle_task.ltx:12390 |
| 048007 | find_item | exo_ecolog_outfit ×– | {+krest_boar_done} | reward_item=wpn_gauss; reward_random=3,1,7,1; reward_treasure=true | tm_5048 | configs/misc/cycle_task.ltx:12398 |
| 048008 | find_item | detector_advances ×– | {+krest_boar_done} | reward_item=wpn_ak9; reward_random=7,1; reward_treasure=true | tm_5048 | configs/misc/cycle_task.ltx:12407 |
| 048009 | find_item | wpn_toz34 ×2 | {+krest_boar_done} | reward_item=ammo_kumul_82, 3 | tm_5048 | configs/misc/cycle_task.ltx:12415 |
| 048010 | find_item | bread ×10 | {+krest_boar_done} | reward_item=wpn_addon_silencer; reward_random=8,1,5,1 | tm_5048 | configs/misc/cycle_task.ltx:12424 |
| 048011 | find_item | grenade_he ×2 | {+krest_boar_done} | reward_item=part_parazit | tm_5048 | configs/misc/cycle_task.ltx:12433 |
| 048012 | kill_stalker | atp_fabrika_bandit_respawn_2 ×– | {+krest_boar_done} | reward_item=wpn_9mm_nato_silencer; reward_random=2,2 | tm_2048 | configs/misc/cycle_task.ltx:12441 |
| 048013 | kill_stalker | mil_stalker_respawn_1 ×– | {+krest_boar_done} | reward_item=af_armor_2 | tm_2048 | configs/misc/cycle_task.ltx:12448 |
| 048014 | eliminate_lager | les_chimera_uperehoda ×– | {+krest_boar_done} | reward_item=ammo_12.7x55_ap, grenade_sg, ammo_410_buck, 2 | tm_0048 | configs/misc/cycle_task.ltx:12454 |
| 048015 | eliminate_lager | les_pseudodog_polyna ×– | {+krest_boar_done} | reward_item=ammo_12x70_buck, 2 | tm_0048 | configs/misc/cycle_task.ltx:12461 |
| 048016 | chain | ammo_minigun ×20 | {+krest_boar_done +sidor_chip} | reward_item=af_vyvert_green; reward_random=7,1; reward_treasure=true | tm_6048 | configs/misc/cycle_task.ltx:12468 |
| 048017 | chain | ammo_7.62x54r ×20 | {+krest_boar_done +sidor_chip} | reward_item=af_medusa_green; reward_random=7,1; reward_treasure=true | tm_6048 | configs/misc/cycle_task.ltx:12479 |
| 048018 | chain | ammo_7.62x51_box ×15 | {+krest_boar_done +sidor_chip} | reward_item=af_blood_green; reward_random=7,1; reward_treasure=true | tm_6048 | configs/misc/cycle_task.ltx:12490 |
| 048019 | chain | ammo_7.62x51box ×10 | {+krest_boar_done +sidor_chip} | reward_item=af_babka_4; reward_random=7,1; reward_treasure=true | tm_6048 | configs/misc/cycle_task.ltx:12501 |
| 048020 | chain | ammo_12.7x108r ×10 | {+krest_boar_done +sidor_chip} | reward_item=cube_chip, af_mayak, wpn_hand_bat, wpn_scorpion_evo, af_teleport; reward_info=acv_trangira | tm_6048 | configs/misc/cycle_task.ltx:12512 |

## Вендор 049: story 302

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 049000 | artefact | af_armor_2 ×– | {+agr_krot_PDA_done} | reward_item=wpn_addon_sil_93; reward_random=1,2 | tm_4049 | configs/misc/cycle_task.ltx:12526 |
| 049001 | artefact | af_dik_1 ×– | {+agr_krot_PDA_done} | reward_item=wpn_addon_scope_1p78, grenade_fb; reward_random=1,1 | tm_4049 | configs/misc/cycle_task.ltx:12533 |
| 049002 | artefact | af_armor_3 ×– | {+agr_krot_PDA_done} | reward_item=wpn_addon_scope_m1; reward_random=4,1; reward_treasure=true | tm_4049 | configs/misc/cycle_task.ltx:12540 |
| 049003 | artefact | af_dik_2 ×– | {+agr_krot_PDA_done} | reward_random=1,1,2,1; reward_treasure=true | tm_4049 | configs/misc/cycle_task.ltx:12548 |
| 049004 | artefact | af_babka_1 ×– | {+agr_krot_PDA_done} | reward_item=ammo_9x39_pab9, ammo_12x70_buck; reward_random=5,1 | tm_4049 | configs/misc/cycle_task.ltx:12556 |
| 049005 | artefact | af_spirit_2 ×– | {+agr_krot_PDA_done} | reward_item=ammo_12.7x55_ap, 2; reward_random=6,1 | tm_4049 | configs/misc/cycle_task.ltx:12564 |
| 049006 | find_item | outfit_soldier_m1 ×– | {+agr_krot_PDA_done} | reward_item=ammo_7.62x39_fmj, 2 | tm_5049 | configs/misc/cycle_task.ltx:12572 |
| 049007 | find_item | maz ×3 | {+agr_krot_PDA_done} | reward_item=af_dummy_spring | tm_5049 | configs/misc/cycle_task.ltx:12578 |
| 049008 | find_item | wpn_fn_fal ×– | {+agr_krot_PDA_done} | reward_item=bomba_small, 2; reward_treasure=true | tm_5049 | configs/misc/cycle_task.ltx:12585 |
| 049009 | find_item | outfit_novice_m1 ×– | {+agr_krot_PDA_done} | reward_treasure=true | tm_5049 | configs/misc/cycle_task.ltx:12593 |
| 049010 | find_item | wpn_pkm ×2 | {+agr_krot_PDA_done} | reward_item=merc_scientific_outfit | tm_5049 | configs/misc/cycle_task.ltx:12601 |
| 049011 | find_item | bandit_outfit ×2 | {+agr_krot_PDA_done} | reward_random=8,3 | tm_5049 | configs/misc/cycle_task.ltx:12610 |
| 049012 | find_item | wpn_gyrza ×2 | {+agr_krot_PDA_done} | reward_random=8,3 | tm_5049 | configs/misc/cycle_task.ltx:12619 |
| 049013 | find_item | wpn_oc27 ×– | {+agr_krot_PDA_done} | reward_item=grenade_m61, bomba, 2 | tm_5049 | configs/misc/cycle_task.ltx:12628 |
| 049014 | find_item | novice_outfit ×2 | {+agr_krot_PDA_done} | reward_random=8,3 | tm_5049 | configs/misc/cycle_task.ltx:12636 |
| 049015 | chain | wpn_rpg7 ×5 | {+agr_krot_PDA_done +sidor_chip} | reward_item=caps_gravi; reward_random=3,3 | tm_6049 | configs/misc/cycle_task.ltx:12645 |
| 049016 | chain | wpn_crossbow ×5 | {+agr_krot_PDA_done +sidor_chip} | reward_item=caps_electra; reward_random=2,5 | tm_6049 | configs/misc/cycle_task.ltx:12656 |
| 049017 | chain | wpn_awm ×5 | {+agr_krot_PDA_done +sidor_chip} | reward_item=caps_mincer; reward_random=4,5 | tm_6049 | configs/misc/cycle_task.ltx:12667 |
| 049018 | chain | ammo_og-7b ×30 | {+agr_krot_PDA_done +sidor_chip} | reward_item=caps_ice; reward_random=3,3 | tm_6049 | configs/misc/cycle_task.ltx:12678 |
| 049019 | chain | ammo_arbolt ×15 | {+agr_krot_PDA_done +sidor_chip} | reward_item=caps_ameba; reward_random=2,3 | tm_6049 | configs/misc/cycle_task.ltx:12688 |
| 049020 | chain | ammo_igl ×15 | {+agr_krot_PDA_done +sidor_chip} | reward_item=caps_zharka; reward_random=4,3 | tm_6049 | configs/misc/cycle_task.ltx:12698 |
| 049021 | chain | wpn_shmel ×5 | {+agr_krot_PDA_done +sidor_chip} | reward_item=caps_mosquito_bald; reward_random=2,3 | tm_6049 | configs/misc/cycle_task.ltx:12708 |
| 049022 | chain | wpn_hand_shovel ×3 | {+agr_krot_PDA_done +sidor_chip} | reward_item=arc_art_box_1basic; reward_random=3,1 | tm_6049 | configs/misc/cycle_task.ltx:12719 |
| 049023 | chain | wpn_crowbar ×2 | {+agr_krot_PDA_done +sidor_chip} | reward_item=arc_art_box_basic; reward_random=3,3 | tm_6049 | configs/misc/cycle_task.ltx:12730 |
| 049024 | chain | wpn_m79_m1 ×– | {+agr_krot_PDA_done +sidor_chip} | reward_item=antizombie; reward_random=3,2 | tm_6049 | configs/misc/cycle_task.ltx:12740 |
| 049025 | chain | wpn_ptrd_ves ×– | {+agr_krot_PDA_done +sidor_chip} | reward_item=cube_chip, af_pakost, wpn_kabar, wpn_vepr12_m1, exo_lastday_outfit; reward_money=50000; reward_info=acv_extreme | tm_6049 | configs/misc/cycle_task.ltx:12750 |

## Вендор 050: story 900

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 050000 | artefact | af_electra_sparkler ×– | {+yan_kill_brain_done} | reward_item=antirad; reward_random=1,1 | tm_4050 | configs/misc/cycle_task.ltx:12765 |
| 050001 | artefact | af_dummy_pellicle ×– | {+yan_kill_brain_done} | reward_item=suvorotka; reward_random=1,2 | tm_4050 | configs/misc/cycle_task.ltx:12772 |
| 050002 | artefact | af_drops ×– | {+yan_kill_brain_done} | reward_item=medkit_scientic | tm_4050 | configs/misc/cycle_task.ltx:12779 |
| 050003 | artefact | af_dummy_dummy ×– | {+yan_kill_brain_done} | reward_item=medkit_scientic; reward_random=4,1 | tm_4050 | configs/misc/cycle_task.ltx:12785 |
| 050004 | artefact | af_buliz ×– | {+yan_kill_brain_done} | reward_item=antirad, 2 | tm_4050 | configs/misc/cycle_task.ltx:12792 |
| 050005 | artefact | af_dummy_battery ×– | {+yan_kill_brain_done} | reward_item=ammo_12x70_kart; reward_random=1,1 | tm_4050 | configs/misc/cycle_task.ltx:12799 |
| 050006 | artefact | af_dummy_spring ×– | {+yan_kill_brain_done} | reward_item=medkit_scientic, ammo_12x70_kart | tm_4050 | configs/misc/cycle_task.ltx:12807 |
| 050007 | artefact | af_cristall ×– | {+yan_kill_brain_done} | reward_item=suvorotka; reward_random=1,1,2,1 | tm_4050 | configs/misc/cycle_task.ltx:12814 |
| 050008 | artefact | af_dummy_glassbeads ×– | {+yan_kill_brain_done} | reward_item=medkit_scientic, antirad; reward_random=1,2 | tm_4050 | configs/misc/cycle_task.ltx:12822 |
| 050009 | artefact | af_spirit_3 ×– | {+yan_kill_brain_done} | reward_item=ecolog_outfit; reward_random=7,1; reward_treasure=true | tm_4050 | configs/misc/cycle_task.ltx:12830 |
| 050010 | artefact | af_eye_voron ×– | {+yan_kill_brain_done} | reward_item=killer_blue_exoskeleton | tm_4050 | configs/misc/cycle_task.ltx:12839 |
| 050011 | artefact | af_dummy_battery_red ×– | {+yan_kill_brain_done} | reward_item=detector_advances | tm_4050 | configs/misc/cycle_task.ltx:12846 |
| 050012 | artefact | af_dummy_spring_red ×– | {+yan_kill_brain_done} | reward_item=detector_elite | tm_4050 | configs/misc/cycle_task.ltx:12853 |
| 050013 | chain | af_dummy_mushroom ×– | {+yan_kruglov_art_done -acv_treplo} | reward_item=caps_ameba, caps_ice | tm_6050 | configs/misc/cycle_task.ltx:12860 |
| 050014 | chain | af_dummy_djoker ×– | {+yan_kruglov_art_done -acv_treplo} | reward_item=caps_zharka, caps_mincer | tm_6050 | configs/misc/cycle_task.ltx:12868 |
| 050015 | chain | af_bol_prizrak ×– | {+yan_kruglov_art_done -acv_treplo} | reward_item=caps_mosquito_bald, caps_ice | tm_6050 | configs/misc/cycle_task.ltx:12876 |
| 050016 | chain | af_kristal_zp ×– | {+yan_kruglov_art_done -acv_treplo} | reward_item=caps_gravi, caps_mosquito_bald | tm_6050 | configs/misc/cycle_task.ltx:12884 |
| 050017 | chain | af_giperbola ×– | {+yan_kruglov_art_done -acv_treplo} | reward_item=caps_electra, caps_mincer | tm_6050 | configs/misc/cycle_task.ltx:12892 |
| 050018 | chain | af_protomedusa ×– | {+yan_kruglov_art_done -acv_treplo} | reward_item=af_kamen, wpn_pp2000, arc_art_box_basic, arc_art_box_1basic, arc_art_box_8basic; reward_money=25000; reward_info=acv_chistula | tm_6050 | configs/misc/cycle_task.ltx:12900 |

## Вендор 051: story 32

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 051000 | artefact | af_buliz ×– | {+esc_bridge_vodka_done} | reward_random=1,1 | tm_4051 | configs/misc/cycle_task.ltx:12914 |
| 051001 | artefact | af_electra_moonlight ×– | {+esc_bridge_vodka_done} | reward_random=1,2 | tm_4051 | configs/misc/cycle_task.ltx:12920 |
| 051002 | artefact | mutant_burer_cocoon ×– | {+esc_bridge_vodka_done} | reward_random=2,2 | tm_4051 | configs/misc/cycle_task.ltx:12926 |
| 051003 | artefact | af_armor_1 ×– | {+esc_bridge_vodka_done} | reward_item=ammo_12.7x55_fmj; reward_random=2,1 | tm_4051 | configs/misc/cycle_task.ltx:12933 |
| 051004 | artefact | af_cry_3 ×– | {+esc_bridge_vodka_done} | reward_item=ammo_7.62x54r, 2 | tm_4051 | configs/misc/cycle_task.ltx:12941 |
| 051005 | find_item | amk_metka ×5 | {+esc_bridge_vodka_done} | reward_random=1,2,5,1 | tm_5051 | configs/misc/cycle_task.ltx:12948 |
| 051006 | find_item | razved_karta ×– | {+ari_lek_done} | reward_treasure=true | tm_5051 | configs/misc/cycle_task.ltx:12955 |
| 051007 | find_item | wpn_scorpion_evo ×– | {+esc_bridge_vodka_done} | reward_treasure=true | tm_5051 | configs/misc/cycle_task.ltx:12962 |
| 051008 | find_item | vodka ×10 | {+dar_door3_free} | reward_random=0,1 | tm_5051 | configs/misc/cycle_task.ltx:12969 |
| 051009 | find_item | monolit_exoskeleton ×– | {+esc_bridge_vodka_done} | reward_item=wpn_g3sg1, grenade_napalm, 2; reward_money=7000; reward_treasure=true | tm_5051 | configs/misc/cycle_task.ltx:12976 |
| 051010 | find_item | ammo_balon ×– | {+esc_bridge_vodka_done} | reward_random=2,2,6,1 | tm_5051 | configs/misc/cycle_task.ltx:12985 |
| 051011 | kill_stalker | forest_ohotnik ×– | {+esc_bridge_vodka_done} | reward_item=wpn_ak74u_otdaca_ves; reward_random=2,1 | tm_2051 | configs/misc/cycle_task.ltx:12992 |
| 051012 | kill_stalker | ros_bandit_respawn_4 ×– | {+esc_bridge_vodka_done} | reward_item=wpn_addon_sil_545_ar, medkit_army; reward_random=1,1 | tm_2051 | configs/misc/cycle_task.ltx:12999 |
| 051013 | kill_stalker | sim_stalker_veteran ×– | {+esc_bridge_vodka_done} | reward_item=specops_outfit; reward_random=1,1 | tm_2051 | configs/misc/cycle_task.ltx:13006 |
| 051014 | kill_stalker | pri_monolith_respawn_3 ×– | {+bar_deactivate_radar_done} | reward_item=ammo_9x39_izomorf, 2 | tm_2051 | configs/misc/cycle_task.ltx:13013 |
| 051015 | kill_stalker | forest_nebo_veteran ×– | {+bar_deactivate_radar_done} | reward_item=military_outfit; reward_treasure=true | tm_2051 | configs/misc/cycle_task.ltx:13020 |
| 051016 | kill_stalker | esc_sniper2 ×– | {+esc_bridge_vodka_done} | reward_item=wpn_bizon1; reward_treasure=true | tm_2051 | configs/misc/cycle_task.ltx:13028 |
| 051017 | kill_stalker | mil_killer_respawn_4 ×– | {+esc_bridge_vodka_done} | reward_item=ammo_7.62x54r | tm_2051 | configs/misc/cycle_task.ltx:13036 |
| 051018 | kill_stalker | dcity_lastday_respawn_1 ×– | {+spasty_doka_done} | reward_item=wpn_svd_m1, ammo_7.62x54_ap; reward_treasure=true | tm_2051 | configs/misc/cycle_task.ltx:13043 |
| 051019 | eliminate_lager | esc2_tunnel3 ×– | {+esc_bridge_vodka_done} | reward_item=medkit_army, 2 | tm_0051 | configs/misc/cycle_task.ltx:13051 |
| 051020 | eliminate_lager | esc_farm_lager ×– | {+agroprom_military_case_done} | reward_item=ammo_7.62x54r, ammo_9x39_pab9, 2 | tm_0051 | configs/misc/cycle_task.ltx:13058 |
| 051021 | eliminate_lager | stalker_green2 ×– | {+dar_door3_free} | reward_item=ammo_7.62x54_7h14, ammo_5.45x39_ap, 2; reward_money=4000 | tm_0051 | configs/misc/cycle_task.ltx:13064 |
| 051022 | eliminate_lager | dar_poltergeist_tele ×– | {+bar_darklab_document_done -poisk_partizan_start} | reward_item=wpn_pkm | tm_0051 | configs/misc/cycle_task.ltx:13071 |
| 051023 | eliminate_lager | darkscape_tonel_burer ×– | {+val_actor_on_bandits_base} | reward_item=medkit_army, ammo_vog-25, 2; reward_money=5000 | tm_0051 | configs/misc/cycle_task.ltx:13078 |
| 051024 | eliminate_lager | x10_lestnica_bloodsucker ×– | {+bar_deactivate_radar_done} | reward_item=wpn_rpd44, ammo_7.62x39_k, 2 | tm_0051 | configs/misc/cycle_task.ltx:13087 |
| 051025 | eliminate_lager | chaes1_chimera ×– | {+aes_found_sarcofag} | reward_item=acumm, ammo_12.7x108, 2 | tm_0051 | configs/misc/cycle_task.ltx:13095 |
| 051026 | eliminate_lager | pri_smart_monolith_stalker5 ×– | {+bar_deactivate_radar_done} | reward_item=militaryspec_outfit; reward_treasure=true | tm_0051 | configs/misc/cycle_task.ltx:13103 |
| 051027 | eliminate_lager | rosf_monstr20 ×– | {+atp_propusk_shurup_done} | reward_item=medkit_army, drug_booster; reward_random=1,2 | tm_0051 | configs/misc/cycle_task.ltx:13111 |
| 051028 | eliminate_lager | aes2_truba_monolith ×– | {+sar_monolith_destroy} | reward_item=voen_exo_outfit | tm_0051 | configs/misc/cycle_task.ltx:13120 |
| 051029 | eliminate_lager | pri_mono_rechport ×– | {+info_angel_start} | reward_item=wpn_ak12; reward_random=2,2,3,1 | tm_0051 | configs/misc/cycle_task.ltx:13127 |
| 051030 | eliminate_lager | jup_stalk_cemzavod_angar ×– | {+info_angel_start} | reward_item=wpn_mp5k_kalibr; reward_random=1,2,3,1 | tm_0051 | configs/misc/cycle_task.ltx:13135 |
| 051031 | chain | wpn_ak47 ×2 | {+sidor_chip} | reward_item=ammo_7.62x54_7h1, medkit_army; reward_money=1000 | tm_6051 | configs/misc/cycle_task.ltx:13143 |
| 051032 | chain | wpn_aks47 ×2 | {+sidor_chip} | reward_item=ammo_7.62x54_7h14, medkit_army; reward_money=1500 | tm_6051 | configs/misc/cycle_task.ltx:13154 |
| 051033 | chain | wpn_akm_sk2 ×2 | {+sidor_chip} | reward_item=ammo_7.62x54_ap, medkit_army; reward_money=2000 | tm_6051 | configs/misc/cycle_task.ltx:13165 |
| 051034 | chain | wpn_akms ×2 | {+sidor_chip} | reward_item=ammo_9x39_ap, medkit_army; reward_money=2500 | tm_6051 | configs/misc/cycle_task.ltx:13176 |
| 051035 | chain | wpn_ak74u ×2 | {+sidor_chip} | reward_item=ammo_9x39_pab9, medkit_army; reward_money=1000 | tm_6051 | configs/misc/cycle_task.ltx:13187 |
| 051036 | chain | wpn_ak74 ×2 | {+sidor_chip} | reward_item=ammo_9x39_sp5, medkit_army; reward_money=1500 | tm_6051 | configs/misc/cycle_task.ltx:13198 |
| 051037 | chain | wpn_ak74m ×2 | {+sidor_chip} | reward_item=suvorotka, ammo_vog-25p , 5; reward_money=2000 | tm_6051 | configs/misc/cycle_task.ltx:13209 |
| 051038 | chain | wpn_aks74 ×2 | {+sidor_chip} | reward_item=suvorotka, ammo_vog-25, 5; reward_money=2000 | tm_6051 | configs/misc/cycle_task.ltx:13220 |
| 051039 | chain | wpn_aks74m ×2 | {+sidor_chip} | reward_item=suvorotka, ammo_og-7b; reward_money=2500 | tm_6051 | configs/misc/cycle_task.ltx:13231 |
| 051040 | chain | wpn_ak103 ×2 | {+sidor_chip} | reward_item=ammo_93x64_sp, suvorotka; reward_money=3000 | tm_6051 | configs/misc/cycle_task.ltx:13242 |
| 051041 | chain | wpn_ak104 ×2 | {+sidor_chip} | reward_item=ammo_93x64_ap, suvorotka; reward_money=3000 | tm_6051 | configs/misc/cycle_task.ltx:13253 |
| 051042 | chain | wpn_ak105 ×2 | {+sidor_chip} | reward_item=ammo_8.6x70_jsp, suvorotka; reward_money=3000 | tm_6051 | configs/misc/cycle_task.ltx:13264 |
| 051043 | chain | wpn_ak107 ×2 | {+sidor_chip} | reward_item=ammo_8.6x70_ap, suvorotka; reward_money=3500 | tm_6051 | configs/misc/cycle_task.ltx:13275 |
| 051044 | chain | wpn_ak108 ×2 | {+sidor_chip} | reward_item=ammo_12.7x108, suvorotka; reward_money=3500 | tm_6051 | configs/misc/cycle_task.ltx:13286 |
| 051045 | chain | wpn_ak74_m2 ×2 | {+sidor_chip} | reward_item=ammo_12.7x55_fmj, medkit_army, 2; reward_money=4000 | tm_6051 | configs/misc/cycle_task.ltx:13297 |
| 051046 | chain | wpn_ak9 ×2 | {+sidor_chip} | reward_item=ammo_12.7x55_ap, medkit_army, 2; reward_money=4500 | tm_6051 | configs/misc/cycle_task.ltx:13308 |
| 051047 | chain | wpn_ak12 ×2 | {+sidor_chip} | reward_item=ammo_7.62x54r, antizombie; reward_money=5000 | tm_6051 | configs/misc/cycle_task.ltx:13319 |
| 051048 | chain | wpn_addon_grenade_launcher ×30 | {+sidor_chip} | reward_item=grenade_f1_double, 3; reward_money=5000 | tm_6051 | configs/misc/cycle_task.ltx:13330 |
| 051049 | chain | ammo_5.45x39_fmj ×50 | {+sidor_chip} | reward_item=ammo_7.62x54_izomorf, ammo_7.62x54r, ammo_vog-25, 5; reward_money=8000 | tm_6051 | configs/misc/cycle_task.ltx:13340 |
| 051050 | chain | ammo_5.45x39_ap ×40 | {+sidor_chip} | reward_item=ammo_7.62x54_izomorf, ammo_7.62x54r, ammo_vog-25p, 10; reward_money=9000 | tm_6051 | configs/misc/cycle_task.ltx:13350 |
| 051051 | chain | ammo_7.62x39_fmj ×50 | {+sidor_chip} | reward_item=ammo_7.62x54_izomorf, ammo_7.62x54r, 2; reward_money=10000 | tm_6051 | configs/misc/cycle_task.ltx:13360 |
| 051052 | chain | ammo_7.62x39_ap ×40 | {+sidor_chip} | reward_item=cube_chip, exo_military_outfit, wpn_peceneg, af_teleport; reward_money=25000; reward_info=acv_kalashnikov | tm_6051 | configs/misc/cycle_task.ltx:13370 |

## Вендор 052: story 9509

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 052000 | artefact | af_spirit_1 ×– | – | reward_random=1,1,2,1 | tm_4052 | configs/misc/cycle_task.ltx:13385 |
| 052001 | artefact | af_dummy_pellicle ×– | – | reward_random=1,1,2,1 | tm_4052 | configs/misc/cycle_task.ltx:13390 |
| 052002 | artefact | af_gold_fish ×– | – | reward_random=3,1 | tm_4052 | configs/misc/cycle_task.ltx:13395 |
| 052003 | artefact | af_armor_3 ×– | – | reward_random=0,1,3,1 | tm_4052 | configs/misc/cycle_task.ltx:13401 |
| 052004 | find_item | wpn_mossberg590 ×– | – | reward_item=af_kol_1; reward_random=2,1 | tm_5052 | configs/misc/cycle_task.ltx:13407 |
| 052005 | find_item | novice_outfit ×– | – | reward_item=ammo_vog-25, vodka; reward_random=8,1 | tm_5052 | configs/misc/cycle_task.ltx:13413 |
| 052006 | find_item | wpn_sl8 ×– | – | reward_item=af_ameba_slime, vodka; reward_random=2,1,6,1 | tm_5052 | configs/misc/cycle_task.ltx:13420 |
| 052007 | find_item | ammo_5.45x39_izomorf ×3 | – | reward_random=7,1 | tm_5052 | configs/misc/cycle_task.ltx:13427 |
| 052008 | find_item | wpn_aa12 ×– | – | reward_item=wpn_elf; reward_treasure=true | tm_5052 | configs/misc/cycle_task.ltx:13434 |
| 052009 | kill_stalker | agr_bandit_respawn_2 ×– | – | reward_item=wpn_wincheaster1300, ammo_12x70_buck | tm_2052 | configs/misc/cycle_task.ltx:13442 |
| 052010 | kill_stalker | mil_killer_respawn_2 ×– | – | reward_item=bomba_small, 2; reward_random=2,1 | tm_2052 | configs/misc/cycle_task.ltx:13447 |
| 052011 | kill_stalker | mil_arhara_naemnik1 ×– | – | reward_item=ammo_9x21_11, 2; reward_random=4,1 | tm_2052 | configs/misc/cycle_task.ltx:13453 |
| 052012 | kill_stalker | atp_brigada_respawn_4 ×– | – | reward_item=wpn_addon_pu_scope; reward_random=5,1,8,1 | tm_2052 | configs/misc/cycle_task.ltx:13460 |
| 052013 | eliminate_lager | gar_smart_monster_lair4 ×– | – | reward_random=1,1 | tm_0052 | configs/misc/cycle_task.ltx:13467 |
| 052014 | eliminate_lager | gar_smart_monster_lair5 ×– | – | reward_item=vodka, grenade_rgd5; reward_random=1,1,8,1 | tm_0052 | configs/misc/cycle_task.ltx:13473 |
| 052015 | eliminate_lager | gar_smart_monster_lair3 ×– | – | reward_random=1,1 | tm_0052 | configs/misc/cycle_task.ltx:13480 |
| 052016 | eliminate_lager | les_gigant_uholma ×– | – | reward_item=killer_outfit; reward_random=1,2 | tm_0052 | configs/misc/cycle_task.ltx:13486 |
| 052017 | eliminate_lager | darkscape_dogs_1 ×– | {+val_actor_on_bandits_base} | reward_random=1,1,6,1,8,1 | tm_0052 | configs/misc/cycle_task.ltx:13494 |
| 052018 | eliminate_lager | rosf_monstr13 ×– | {+atp_propusk_shurup_done} | reward_random=1,2,6,1 | tm_0052 | configs/misc/cycle_task.ltx:13502 |
| 052019 | chain | wpn_hpsa ×– | {+plov_kulinar_done -acv_treplo} | reward_item=ammo_9x21_11, 2, grenade_rgd5 | tm_6052 | configs/misc/cycle_task.ltx:13510 |
| 052020 | chain | wpn_walther ×– | {+plov_kulinar_done -acv_treplo} | reward_item=ammo_9x21_10, 2, grenade_f1 | tm_6052 | configs/misc/cycle_task.ltx:13519 |
| 052021 | chain | wpn_fort_m1 ×– | {+plov_kulinar_done -acv_treplo} | reward_item=ammo_40sw_hp, 2, grenade_f1 | tm_6052 | configs/misc/cycle_task.ltx:13528 |
| 052022 | chain | wpn_glock17 ×– | {+plov_kulinar_done -acv_treplo} | reward_item=ammo_40sw_ap, 2, grenade_rgd5, 2 | tm_6052 | configs/misc/cycle_task.ltx:13537 |
| 052023 | chain | wpn_beretta ×– | {+plov_kulinar_done -acv_treplo} | reward_item=ammo_357_hp_mag, 2, grenade_f1 | tm_6052 | configs/misc/cycle_task.ltx:13546 |
| 052024 | chain | wpn_oc27_m1 ×– | {+plov_kulinar_done -acv_treplo} | reward_item=ammo_357_ap_mag, 2, grenade_f1 | tm_6052 | configs/misc/cycle_task.ltx:13555 |
| 052025 | chain | wpn_gsh18 ×– | {+plov_kulinar_done -acv_treplo} | reward_item=ammo_5.7x28_ss190, grenade_f1_double, 2 | tm_6052 | configs/misc/cycle_task.ltx:13564 |
| 052026 | chain | wpn_grach ×– | {+plov_kulinar_done -acv_treplo} | reward_item=ammo_5.7x28_ap, grenade_f1_double | tm_6052 | configs/misc/cycle_task.ltx:13573 |
| 052027 | chain | wpn_p18 ×– | {+plov_kulinar_done -acv_treplo} | reward_item=ammo_9x21_10, 3 | tm_6052 | configs/misc/cycle_task.ltx:13582 |
| 052028 | chain | wpn_sd40 ×– | {+plov_kulinar_done -acv_treplo} | reward_item=ammo_9x19_7h21, 2; reward_random=6,1 | tm_6052 | configs/misc/cycle_task.ltx:13591 |
| 052029 | chain | wpn_usp_9 ×– | {+plov_kulinar_done -acv_treplo} | reward_item=ammo_500, 3; reward_random=6,1 | tm_6052 | configs/misc/cycle_task.ltx:13601 |
| 052030 | chain | wpn_cz75_fa ×– | {+plov_kulinar_done -acv_treplo} | reward_item=af_protomedusa, wpn_colt_m1, exo_lastday_outfit; reward_money=25000; reward_info=acv_bond | tm_6052 | configs/misc/cycle_task.ltx:13611 |

## Вендор 053: story 724

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 053000 | eliminate_lager | pri_smart_monolith_stalker6 ×– | {+pri_stadium_scene_start} | reward_item=wpn_xm8_para_sk2; reward_random=6,1 | tm_0053 | configs/misc/cycle_task.ltx:13626 |
| 053001 | eliminate_lager | forg_band_lager ×– | {+lukash_ugroza_done} | reward_item=ammo_7.62x51_ap, ammo_10x25_hp, 2; reward_random=5,1 | tm_0053 | configs/misc/cycle_task.ltx:13633 |
| 053002 | eliminate_lager | x10_wizigatel_monolit ×– | {+bar_deactivate_radar_done} | reward_item=wpn_g3; reward_random=4,2,6,1 | tm_0053 | configs/misc/cycle_task.ltx:13640 |
| 053003 | eliminate_lager | liman_zombie3 ×– | {+pantera_zadanie2_done} | reward_random=4,2,6,1 | tm_0053 | configs/misc/cycle_task.ltx:13647 |
| 053004 | eliminate_lager | bunker_forest ×– | {+shadowman_forest_done} | reward_random=2,1,3,1 | tm_0053 | configs/misc/cycle_task.ltx:13654 |
| 053005 | eliminate_lager | labi_karlushy_two ×– | {+adr_shkatulka_dost_start} | reward_item=wpn_lr300; reward_random=7,1 | tm_0053 | configs/misc/cycle_task.ltx:13661 |
| 053006 | eliminate_lager | rad_prip_road ×– | {+bar_deactivate_radar_done -sar_monolith_destroy} | reward_item=wpn_binoc, ammo_40sw_ap, 2; reward_random=5,1,6,1 | tm_0053 | configs/misc/cycle_task.ltx:13670 |
| 053007 | eliminate_lager | pri_stalk_kbo_roof ×– | {+info_angel_start} | reward_item=af_spirit_4; reward_random=2,1 | tm_0053 | configs/misc/cycle_task.ltx:13678 |
| 053008 | eliminate_lager | liman_zombie_atak ×– | {+pantera_zadanie2_done} | reward_item=wpn_addon_sil_86; reward_random=1,2 | tm_0053 | configs/misc/cycle_task.ltx:13686 |
| 053009 | eliminate_lager | zat_monstr_iron_les ×– | {+info_angel_start} | reward_item=af_cry_3; reward_random=3,1 | tm_0053 | configs/misc/cycle_task.ltx:13695 |
| 053010 | eliminate_lager | jup_mono_jupiter_ceh ×– | {+info_angel_start} | reward_item=af_babka_4; reward_random=3,1 | tm_0053 | configs/misc/cycle_task.ltx:13704 |
| 053011 | find_item | protection_outfit ×– | {+mil_fblockpost_quest_reward} | reward_treasure=true | tm_5053 | configs/misc/cycle_task.ltx:13712 |
| 053012 | find_item | freedom_scientific_outfit ×– | {+mil_fblockpost_quest_reward} | reward_item=wpn_l85_m2; reward_treasure=true | tm_5053 | configs/misc/cycle_task.ltx:13718 |
| 053013 | find_item | monolit_scientific_outfit ×– | {+mil_fblockpost_quest_reward} | reward_random=1,1,4,1 | tm_5053 | configs/misc/cycle_task.ltx:13726 |
| 053014 | find_item | ammo_super_gauss ×2 | {+mil_fblockpost_quest_reward} | reward_random=3,1 | tm_5053 | configs/misc/cycle_task.ltx:13733 |
| 053015 | find_item | wpn_stg44 ×– | {+mil_fblockpost_quest_reward} | reward_item=ammo_7.62x51_box | tm_5053 | configs/misc/cycle_task.ltx:13741 |
| 053016 | find_item | grenade_napalm ×3 | {+mil_fblockpost_quest_reward} | reward_item=af_electra_moonlight; reward_random=4,1 | tm_5053 | configs/misc/cycle_task.ltx:13749 |
| 053017 | kill_stalker | esc_soldier_respawn_1 ×– | {+mil_fblockpost_quest_reward} | reward_item=outfit_svoboda_m1; reward_random=5,1 | tm_2053 | configs/misc/cycle_task.ltx:13758 |
| 053018 | kill_stalker | pri_monolith_respawn_3 ×– | {+mil_fblockpost_quest_reward} | reward_item=wpn_addon_sil_sr25; reward_random=5,1,6,1 | tm_2053 | configs/misc/cycle_task.ltx:13765 |
| 053019 | kill_stalker | stalker_ki_mask_2 ×– | {+mil_fblockpost_quest_reward} | reward_item=wpn_g41; reward_random=5,1 | tm_2053 | configs/misc/cycle_task.ltx:13772 |
| 053020 | kill_stalker | bar_dolg_respawn_1 ×– | {+mil_fblockpost_quest_reward} | reward_item=svoboda_light_outfit; reward_random=1,2 | tm_2053 | configs/misc/cycle_task.ltx:13779 |
| 053021 | kill_stalker | stalker_nebo_1 ×– | {+mil_fblockpost_quest_reward} | reward_item=bomba_mina_b, vodka; reward_random=2,1 | tm_2053 | configs/misc/cycle_task.ltx:13787 |
| 053022 | kill_stalker | labirint_monolit_respawn_2 ×– | {+mil_fblockpost_quest_reward} | reward_item=ammo_minigun, 2; reward_random=5,2 | tm_2053 | configs/misc/cycle_task.ltx:13795 |
| 053023 | chain | bandage ×10 | {+binocle_kep_done -acv_treplo} | reward_item=ammo_11.43x23_fmj, 2 | tm_6053 | configs/misc/cycle_task.ltx:13803 |
| 053024 | chain | medkit ×10 | {+binocle_kep_done -acv_treplo} | reward_item=ammo_12x70_buck, ammo_12x76_zhekan | tm_6053 | configs/misc/cycle_task.ltx:13812 |
| 053025 | chain | medkit_army ×10 | {+binocle_kep_done -acv_treplo} | reward_item=ammo_12x70_buck, 2, ammo_12x70_kart | tm_6053 | configs/misc/cycle_task.ltx:13821 |
| 053026 | chain | medkit_scientic ×10 | {+binocle_kep_done -acv_treplo} | reward_item=ammo_12x70_kart, ammo_zhekan_izomorf, 2 | tm_6053 | configs/misc/cycle_task.ltx:13830 |
| 053027 | chain | suvorotka ×5 | {+binocle_kep_done -acv_treplo} | reward_item=ammo_zhekan_izomorf, 3 | tm_6053 | configs/misc/cycle_task.ltx:13839 |
| 053028 | chain | maz ×5 | {+binocle_kep_done -acv_treplo} | reward_item=ammo_12x76_dart, 3 | tm_6053 | configs/misc/cycle_task.ltx:13848 |
| 053029 | chain | antizombie ×3 | {+binocle_kep_done -acv_treplo} | reward_item=wpn_hk417_sk1, wpn_knifesurv, wpn_mp5_m1, morphin; reward_info=acv_aptekar | tm_6053 | configs/misc/cycle_task.ltx:13857 |

## Вендор 054: story 19814

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 054000 | artefact | af_rusty_thorn ×3 | – | reward_item=grenade_f1, ammo_9x19_7h21, 2 | tm_4054 | configs/misc/cycle_task.ltx:13871 |
| 054001 | artefact | af_medusa ×3 | – | reward_item=grenade_f1_double, ammo_40sw_ap, 2 | tm_4054 | configs/misc/cycle_task.ltx:13877 |
| 054002 | artefact | af_ameba_slime ×3 | – | reward_item=grenade_m61, ammo_5.7x28_ss190, 2 | tm_4054 | configs/misc/cycle_task.ltx:13883 |
| 054003 | artefact | af_soul ×3 | – | reward_item=grenade_m61, ammo_44mag_ap, 2 | tm_4054 | configs/misc/cycle_task.ltx:13889 |
| 054004 | artefact | af_ameba_slug ×3 | – | reward_item=ammo_vog-25p, ammo_7.62x39_k, 2 | tm_4054 | configs/misc/cycle_task.ltx:13896 |
| 054005 | artefact | af_drops ×3 | – | reward_item=ammo_m209, ammo_357_ap_mag, 2 | tm_4054 | configs/misc/cycle_task.ltx:13903 |
| 054006 | artefact | af_gold_fish ×2 | – | reward_item=ammo_12x70_kart, 3 | tm_4054 | configs/misc/cycle_task.ltx:13910 |
| 054007 | artefact | af_night_star ×2 | – | reward_item=ammo_7.62x54_ap, 3 | tm_4054 | configs/misc/cycle_task.ltx:13917 |
| 054008 | artefact | af_electra_moonlight ×2 | – | reward_item=ammo_12x70_buck, 3 | tm_4054 | configs/misc/cycle_task.ltx:13924 |
| 054009 | artefact | af_dummy_glassbeads ×2 | – | reward_item=ammo_8.6x70_jsp, 3 | tm_4054 | configs/misc/cycle_task.ltx:13931 |
| 054010 | artefact | af_spirit_1 ×2 | – | reward_item=ammo_93x64_ap, 3 | tm_4054 | configs/misc/cycle_task.ltx:13938 |
| 054011 | artefact | af_kol_1 ×2 | – | reward_item=ammo_14.5x114_ap, 3 | tm_4054 | configs/misc/cycle_task.ltx:13945 |
| 054012 | artefact | af_dummy_dummy ×2 | – | reward_item=ammo_12.7x55_ap, 3 | tm_4054 | configs/misc/cycle_task.ltx:13952 |
| 054013 | artefact | af_dummy_pellicle_red ×– | – | reward_item=ammo_gauss, 2 | tm_4054 | configs/misc/cycle_task.ltx:13959 |
| 054014 | artefact | af_spirit_4 ×– | – | reward_item=ammo_23x76_shrap, 2 | tm_4054 | configs/misc/cycle_task.ltx:13965 |
| 054015 | chain | money_loot ×50 | {-acv_treplo} | reward_item=science_teleport3, wpn_binoc_m1 | tm_6054 | configs/misc/cycle_task.ltx:13971 |
| 054016 | chain | money_usa ×25 | {-acv_treplo} | reward_item=science_teleport2, nv_bast | tm_6054 | configs/misc/cycle_task.ltx:13980 |
| 054017 | chain | money_euro ×10 | {-acv_treplo} | reward_item=wpn_winchester_m1, af_black_angel, af_teleport, 2; reward_info=acv_converter | tm_6054 | configs/misc/cycle_task.ltx:13989 |

## Вендор 055: story 5

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 055000 | artefact | af_dummy_glassbeads ×– | {+esc_fox_medkit_done} | reward_item=player, matras | tm_4055 | configs/misc/cycle_task.ltx:14003 |
| 055001 | artefact | caps_ice ×– | {+esc_fox_medkit_done} | reward_item=grenade_napalm; reward_random=1,2,5,1 | tm_4055 | configs/misc/cycle_task.ltx:14009 |
| 055002 | find_item | monolit_black_outfit ×– | {+esc_fox_medkit_done} | reward_item=wpn_addon_scope_cmore; reward_random=1,1,3,1 | tm_5055 | configs/misc/cycle_task.ltx:14016 |
| 055003 | find_item | exo_outfit ×– | {+esc_fox_medkit_done} | reward_item=af_pudd_3; reward_random=0,1,3,1; reward_money=7500 | tm_5055 | configs/misc/cycle_task.ltx:14023 |
| 055004 | chain | bandit_master_outfit_m1 ×2 | {+esc_fox_medkit_done -acv_treplo} | reward_random=2,3; reward_money=5000 | tm_6055 | configs/misc/cycle_task.ltx:14032 |
| 055005 | chain | outfit_specnaz_m1 ×2 | {+esc_fox_medkit_done -acv_treplo} | reward_random=3,1,4,1; reward_money=7500 | tm_6055 | configs/misc/cycle_task.ltx:14043 |
| 055006 | chain | monolit_black_outfit_plus ×2 | {+esc_fox_medkit_done -acv_treplo} | reward_random=2,3,3,1; reward_money=10000 | tm_6055 | configs/misc/cycle_task.ltx:14054 |
| 055007 | chain | outfit_stalker_m2 ×– | {+esc_fox_medkit_done -acv_treplo} | reward_random=3,1; reward_money=12500 | tm_6055 | configs/misc/cycle_task.ltx:14065 |
| 055008 | chain | strelok_outfit ×– | {+esc_fox_medkit_done -acv_treplo} | reward_random=3,1; reward_money=15000 | tm_6055 | configs/misc/cycle_task.ltx:14075 |
| 055009 | chain | psih_outfit ×– | {+esc_fox_medkit_done -acv_treplo} | reward_random=3,2; reward_money=15000 | tm_6055 | configs/misc/cycle_task.ltx:14085 |
| 055010 | chain | fire_outfit ×– | {+esc_fox_medkit_done -acv_treplo} | reward_item=af_kaply, wpn_sword_ksifos, wpn_v94; reward_info=acv_costumer | tm_6055 | configs/misc/cycle_task.ltx:14095 |

## Вендор 056: story 702

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 056000 | defend_lager | freed_nebo ×– | {+shadowman_zver_done} | reward_item=wpn_cz805; reward_random=2,1,6,2 | tm_1056 | configs/misc/cycle_task.ltx:14109 |
| 056001 | kill_stalker | bar_dolg_respawn_2 ×– | {+mil_lukash_dolg_task_complete} | reward_item=ammo_7.62x51_ap, ammo_500 | tm_2056 | configs/misc/cycle_task.ltx:14117 |
| 056002 | kill_stalker | pri_monolith_respawn_2 ×– | {+mil_lukash_dolg_task_complete} | reward_random=2,1,4,1 | tm_2056 | configs/misc/cycle_task.ltx:14123 |
| 056003 | kill_stalker | atp_fabrika_bandit_respawn_3 ×– | {+mil_lukash_dolg_task_complete} | reward_item=ammo_7.62x51_ap; reward_random=8,2 | tm_2056 | configs/misc/cycle_task.ltx:14129 |
| 056004 | kill_stalker | aver_arhara_sniper_mikrogulag1_respawn_1 ×– | {+dan_grab_done} | reward_item=ammo_gauss, ammo_12.7x108 | tm_2056 | configs/misc/cycle_task.ltx:14136 |
| 056005 | kill_stalker | dcity_lastday_respawn_2 ×– | {+spasty_doka_done} | reward_item=ammo_23x76_shrap; reward_random=6,1,7,1 | tm_2056 | configs/misc/cycle_task.ltx:14143 |
| 056006 | kill_stalker | stalker_nebo_2 ×– | {+mil_lukash_dolg_task_complete} | reward_item=ammo_5.56x45_ap, 2; reward_random=6,1 | tm_2056 | configs/misc/cycle_task.ltx:14151 |
| 056007 | eliminate_lager | mil_mercs ×– | {+mil_lukash_dolg_task_complete} | reward_random=1,2 | tm_0056 | configs/misc/cycle_task.ltx:14159 |
| 056008 | eliminate_lager | rad_pseudodogs ×– | {+bar_deactivate_radar_done} | reward_item=ammo_5.7x28_ss190, 2; reward_random=6,1 | tm_0056 | configs/misc/cycle_task.ltx:14165 |
| 056009 | eliminate_lager | yan_st_zombie3 ×– | {+mil_lukash_dolg_task_complete} | reward_item=wpn_hensoldt_scope; reward_random=7,1 | tm_0056 | configs/misc/cycle_task.ltx:14173 |
| 056010 | eliminate_lager | val_smart_bandit_3 ×– | {+mil_lukash_dolg_task_complete} | reward_random=0,1 | tm_0056 | configs/misc/cycle_task.ltx:14181 |
| 056011 | eliminate_lager | darkscape_flesh_4 ×– | {+mil_lukash_dolg_task_complete} | reward_item=wpn_addon_optik; reward_random=2,1,6,1 | tm_0056 | configs/misc/cycle_task.ltx:14188 |
| 056012 | eliminate_lager | rad_antenna_monolith ×– | {+bar_deactivate_radar_done} | reward_item=wpn_p90, ammo_5.7x28_ap, grenade_m61 | tm_0056 | configs/misc/cycle_task.ltx:14197 |
| 056013 | eliminate_lager | zaton_raton_lair_3 ×– | {+shadowman_zver_done} | reward_item=af_dik_4 | tm_0056 | configs/misc/cycle_task.ltx:14204 |
| 056014 | eliminate_lager | lim_zombied_two ×– | {+borman_sniper_done} | reward_item=wpn_ak74_m2; reward_random=1,2 | tm_0056 | configs/misc/cycle_task.ltx:14212 |
| 056015 | eliminate_lager | bun_patrol4 ×– | {+bar_deactivate_radar_done} | reward_item=af_dik_3 | tm_0056 | configs/misc/cycle_task.ltx:14221 |
| 056016 | monster_part | part_tail_cat ×5 | {+mil_lukash_dolg_task_complete} | reward_item=ammo_12x70_buck; reward_random=2,1 | tm_3056 | configs/misc/cycle_task.ltx:14228 |
| 056017 | monster_part | part_biomassa_growth ×– | {+mil_lukash_dolg_task_complete} | reward_item=wpn_addon_acog | tm_3056 | configs/misc/cycle_task.ltx:14236 |
| 056018 | monster_part | part_zanoza_leg ×– | {+mil_lukash_dolg_task_complete} | reward_item=wpn_addon_elcan | tm_3056 | configs/misc/cycle_task.ltx:14242 |
| 056019 | monster_part | part_krovosos_jaw ×3 | {+mil_lukash_dolg_task_complete} | reward_item=suvorotka; reward_random=1,2 | tm_3056 | configs/misc/cycle_task.ltx:14249 |
| 056020 | find_item | outfit_killer_m1 ×– | {+mil_lukash_dolg_task_complete} | reward_item=grenade_f1_double; reward_random=4,1 | tm_5056 | configs/misc/cycle_task.ltx:14258 |
| 056021 | find_item | arc_art_box_8basic ×– | {+mil_lukash_dolg_task_complete} | reward_item=ammo_8.6x70_ap; reward_random=8,2 | tm_5056 | configs/misc/cycle_task.ltx:14265 |
| 056022 | find_item | camouflage ×3 | {+max_camouflage_done} | reward_item=ammo_408, 2 | tm_5056 | configs/misc/cycle_task.ltx:14272 |
| 056023 | find_item | specops_outfit ×2 | {+mil_lukash_dolg_task_complete} | reward_item=ammo_7.62x51_fmj, ammo_kumul_82, 3; reward_random=6,1 | tm_5056 | configs/misc/cycle_task.ltx:14279 |
| 056024 | find_item | wpn_ak108 ×– | {+mil_lukash_dolg_task_complete} | reward_random=3,1,4,1 | tm_5056 | configs/misc/cycle_task.ltx:14289 |
| 056025 | chain | bomba ×15 | {+mil_fblockpost_quest_complete -acv_treplo} | reward_item=repair_item_weapon, 5, ammo_zhekan_izomorf, 2; reward_random=3,1 | tm_6056 | configs/misc/cycle_task.ltx:14297 |
| 056026 | chain | bomba_small ×15 | {+mil_fblockpost_quest_complete -acv_treplo} | reward_item=repair_item_outfit, 5, ammo_zhekan_izomorf, 2; reward_random=3,1 | tm_6056 | configs/misc/cycle_task.ltx:14307 |
| 056027 | chain | bomba_big ×12 | {+mil_fblockpost_quest_complete -acv_treplo} | reward_item=ammo_zhekan_izomorf, 3; reward_random=3,1 | tm_6056 | configs/misc/cycle_task.ltx:14317 |
| 056028 | chain | bomba_mina_n ×12 | {+mil_fblockpost_quest_complete -acv_treplo} | reward_item=repair_item_weapon, 5; reward_random=4,2 | tm_6056 | configs/misc/cycle_task.ltx:14327 |
| 056029 | chain | bomba_mina_b ×12 | {+mil_fblockpost_quest_complete -acv_treplo} | reward_item=repair_item_outfit, 5; reward_random=4,2 | tm_6056 | configs/misc/cycle_task.ltx:14337 |
| 056030 | chain | detonator ×20 | {+mil_fblockpost_quest_complete -acv_treplo} | reward_item=wpn_m_134, af_teleport, wpn_knif2, acumm, 2; reward_info=acv_podrivnik | tm_6056 | configs/misc/cycle_task.ltx:14347 |

## Вендор 057: story 400

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 057000 | chain | player ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=ammo_5.45x39_ap, ammo_7.62x54_7h1,2 | tm_6057 | configs/misc/cycle_task.ltx:14362 |
| 057001 | chain | ogg_flash_1 ×– | {+bar_darklab_document_done -acv_treplo} | reward_random=1,1,8,1 | tm_6057 | configs/misc/cycle_task.ltx:14370 |
| 057002 | chain | ogg_flash_2 ×– | {+bar_darklab_document_done -acv_treplo} | reward_random=1,1,8,1 | tm_6057 | configs/misc/cycle_task.ltx:14378 |
| 057003 | chain | ogg_flash_3 ×– | {+bar_darklab_document_done -acv_treplo} | reward_random=1,1,8,1 | tm_6057 | configs/misc/cycle_task.ltx:14386 |
| 057004 | chain | ogg_flash_4 ×– | {+bar_darklab_document_done -acv_treplo} | reward_random=1,1,8,1 | tm_6057 | configs/misc/cycle_task.ltx:14394 |
| 057005 | chain | ogg_flash_5 ×– | {+bar_darklab_document_done -acv_treplo} | reward_random=1,1,8,1 | tm_6057 | configs/misc/cycle_task.ltx:14402 |
| 057006 | chain | ogg_flash_7 ×– | {+bar_darklab_document_done -acv_treplo} | reward_random=1,1,8,1 | tm_6057 | configs/misc/cycle_task.ltx:14410 |
| 057007 | chain | ogg_flash_8 ×– | {+bar_darklab_document_done -acv_treplo} | reward_random=1,1,8,1 | tm_6057 | configs/misc/cycle_task.ltx:14418 |
| 057008 | chain | ogg_flash_9 ×– | {+bar_darklab_document_done -acv_treplo} | reward_random=1,1,8,1 | tm_6057 | configs/misc/cycle_task.ltx:14426 |
| 057009 | chain | ogg_flash_10 ×– | {+bar_darklab_document_done -acv_treplo} | reward_random=1,1,8,1 | tm_6057 | configs/misc/cycle_task.ltx:14434 |
| 057010 | chain | ogg_flash_11 ×– | {+bar_darklab_document_done -acv_treplo} | reward_random=1,1,8,1 | tm_6057 | configs/misc/cycle_task.ltx:14442 |
| 057011 | chain | ogg_flash_12 ×– | {+bar_darklab_document_done -acv_treplo} | reward_random=1,1,8,1 | tm_6057 | configs/misc/cycle_task.ltx:14450 |
| 057012 | chain | ogg_flash_13 ×– | {+bar_darklab_document_done -acv_treplo} | reward_random=1,1,8,1 | tm_6057 | configs/misc/cycle_task.ltx:14458 |
| 057013 | chain | ogg_flash_14 ×– | {+bar_darklab_document_done -acv_treplo} | reward_random=1,1,8,1 | tm_6057 | configs/misc/cycle_task.ltx:14466 |
| 057014 | chain | ogg_flash_15 ×– | {+bar_darklab_document_done -acv_treplo} | reward_random=1,1,8,1 | tm_6057 | configs/misc/cycle_task.ltx:14474 |
| 057015 | chain | ogg_flash_6 ×– | {+bar_darklab_document_done -acv_treplo} | reward_random=1,1,8,1 | tm_6057 | configs/misc/cycle_task.ltx:14482 |
| 057016 | chain | ogg_flash_16 ×– | {+bar_darklab_document_done -acv_treplo} | reward_random=1,1,8,1 | tm_6057 | configs/misc/cycle_task.ltx:14490 |
| 057017 | chain | guitar_a ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=wpn_glock19, wpn_awp, repair_item_xo, wpn_trench; reward_info=acv_meloman | tm_6057 | configs/misc/cycle_task.ltx:14498 |

## Вендор 058: story 30117

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 058000 | chain | ammo_5.45x39_ap ×40 | {+sidor_chip +sidor_stvol_done} | reward_item=bezoar, part_digitis_biblio; reward_random=0,1,7,1 | tm_6058 | configs/misc/cycle_task.ltx:14511 |
| 058001 | chain | ammo_5.56x45_ap ×40 | {+sidor_chip +sidor_stvol_done} | reward_item=part_parazit, part_zanoza_leg; reward_random=0,1,7,1 | tm_6058 | configs/misc/cycle_task.ltx:14521 |
| 058002 | chain | ammo_7.62x39_ap ×30 | {+sidor_chip +sidor_stvol_done} | reward_item=part_biomassa_growth, part_raptor_kogot; reward_random=0,1,7,1 | tm_6058 | configs/misc/cycle_task.ltx:14531 |
| 058003 | chain | ammo_7.92x33_ap ×30 | {+sidor_chip +sidor_stvol_done} | reward_item=part_plague_hand, part_bear_paw; reward_random=0,1,7,1 | tm_6058 | configs/misc/cycle_task.ltx:14541 |
| 058004 | chain | ammo_9x39_ap ×30 | {+sidor_chip +sidor_stvol_done} | reward_item=part_deathclaw_antler, part_burer_red_hand; reward_random=0,1,7,1 | tm_6058 | configs/misc/cycle_task.ltx:14551 |
| 058005 | chain | ammo_7.62x51_ap ×25 | {+sidor_chip +sidor_stvol_done} | reward_item=part_krovosos_red_jaw, mozg; reward_random=0,1,7,1 | tm_6058 | configs/misc/cycle_task.ltx:14561 |
| 058006 | chain | ammo_7.92x57_ap ×20 | {+sidor_chip +sidor_stvol_done} | reward_item=part_burer_red_hand, mozg; reward_random=0,1,7,1 | tm_6058 | configs/misc/cycle_task.ltx:14571 |
| 058007 | chain | ammo_7.62x54_ap ×30 | {+sidor_chip +sidor_stvol_done} | reward_item=part_deathclaw_antler, part_parazit; reward_random=0,1,7,1 | tm_6058 | configs/misc/cycle_task.ltx:14581 |
| 058008 | chain | ammo_93x64_ap ×20 | {+sidor_chip +sidor_stvol_done} | reward_item=bezoar, spleen_rat_plague; reward_random=0,1,7,1 | tm_6058 | configs/misc/cycle_task.ltx:14591 |
| 058009 | chain | ammo_8.6x70_ap ×15 | {+sidor_chip +sidor_stvol_done} | reward_item=mozg, bezoar, 2; reward_random=0,1,7,1 | tm_6058 | configs/misc/cycle_task.ltx:14601 |
| 058010 | chain | ammo_12.7x55_ap ×10 | {+sidor_chip +sidor_stvol_done} | reward_item=cube_chip, arhara_obman12, wpn_lr300_m1, repair_item_xo, ammo_vog-25sn, ammo_vog-25he, ammo_vog-25fb, ammo_vog-25sg; reward_info=acv_coreman | tm_6058 | configs/misc/cycle_task.ltx:14611 |

## Вендор 059: story 422

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 059000 | artefact | af_gold_fish ×– | {+messer_kaban_done} | reward_random=1,1,4,1 | tm_4059 | configs/misc/cycle_task.ltx:14625 |
| 059001 | artefact | af_spirit_4 ×– | {+messer_kaban_done} | reward_item=acumm; reward_random=7,1; reward_treasure=true | tm_4059 | configs/misc/cycle_task.ltx:14631 |
| 059002 | find_item | wpn_ak104 ×– | {+messer_kaban_done} | reward_item=part_zanoza_leg, part_bear_paw | tm_5059 | configs/misc/cycle_task.ltx:14640 |
| 059003 | find_item | wpn_m4_a3 ×– | {+messer_kaban_done} | reward_random=2,1,3,1 | tm_5059 | configs/misc/cycle_task.ltx:14647 |
| 059004 | eliminate_lager | darkscape_holm_dog ×– | {+val_actor_on_bandits_base} | reward_item=ammo_m209, 5 | tm_0059 | configs/misc/cycle_task.ltx:14655 |
| 059005 | eliminate_lager | atp_chimera1 ×– | {+kalinin_zadan_done} | reward_item=grenade_m61, ammo_410_buck, 2 | tm_0059 | configs/misc/cycle_task.ltx:14662 |
| 059006 | eliminate_lager | marsh_cat ×– | {+messer_kaban_done} | reward_item=ammo_5.7x28_ap, ammo_12x70_buck; reward_random=6,1 | tm_0059 | configs/misc/cycle_task.ltx:14669 |
| 059007 | eliminate_lager | dar_control_poltergeist ×– | {+bar_darklab_document_done -poisk_partizan_start} | reward_treasure=true | tm_0059 | configs/misc/cycle_task.ltx:14677 |
| 059008 | eliminate_lager | les_gigant_derev ×– | {+val_sos_give_info} | reward_treasure=true | tm_0059 | configs/misc/cycle_task.ltx:14685 |
| 059009 | eliminate_lager | x10_wizigatel_poltergeist ×– | {+bar_deactivate_radar_done} | reward_item=part_gnomius; reward_treasure=true | tm_0059 | configs/misc/cycle_task.ltx:14693 |
| 059010 | eliminate_lager | aes1_mechki2_monolith ×– | {+sar_monolith_destroy} | reward_item=af_kol_3; reward_random=3,1 | tm_0059 | configs/misc/cycle_task.ltx:14702 |
| 059011 | eliminate_lager | bun_patrol1 ×– | {+bar_deactivate_radar_done} | reward_item=af_dik_2; reward_random=1,2 | tm_0059 | configs/misc/cycle_task.ltx:14711 |
| 059012 | eliminate_lager | dam_vagoncik_zombie ×– | {+adr_shkatulka_dost_start} | reward_item=af_babka_3; reward_random=2,1,3,1 | tm_0059 | configs/misc/cycle_task.ltx:14720 |
| 059013 | monster_part | part_frog_leg ×3 | {+messer_kaban_done} | reward_item=ammo_7.62x25_p, 2; reward_random=5,1 | tm_3059 | configs/misc/cycle_task.ltx:14729 |
| 059014 | monster_part | part_winger_liver ×3 | {+messer_kaban_done} | reward_item=art_acumm, 2; reward_random=1,1 | tm_3059 | configs/misc/cycle_task.ltx:14737 |
| 059015 | monster_part | spleen_rat_plague ×2 | {+messer_kaban_done} | reward_treasure=true | tm_3059 | configs/misc/cycle_task.ltx:14745 |
| 059016 | monster_part | part_spider_gland ×2 | {+messer_kaban_done} | reward_item=ammo_7.62x39_ap; reward_random=5,1 | tm_3059 | configs/misc/cycle_task.ltx:14753 |
| 059017 | chain | wpn_desert_eagle ×– | {+krest_stvol_done -acv_treplo} | reward_item=wpn_addon_scope_nightforce, wpn_addon_kriss | tm_6059 | configs/misc/cycle_task.ltx:14762 |
| 059018 | chain | wpn_eagle_m1 ×– | {+krest_stvol_done -acv_treplo} | reward_item=wpn_addon_scope_leo, wpn_addon_sil_sr25 | tm_6059 | configs/misc/cycle_task.ltx:14771 |
| 059019 | chain | wpn_eagle_mark ×– | {+krest_stvol_done -acv_treplo} | reward_item=wpn_addon_scope_hanter, wpn_addon_sil_127 | tm_6059 | configs/misc/cycle_task.ltx:14780 |
| 059020 | chain | wpn_automag ×– | {+krest_stvol_done -acv_treplo} | reward_item=wpn_addon_scope_revo, wpn_addon_sil_93 | tm_6059 | configs/misc/cycle_task.ltx:14789 |
| 059021 | chain | wpn_usp_44 ×– | {+krest_stvol_done -acv_treplo} | reward_item=wpn_addon_sil_86, wpn_addon_sil_1077 | tm_6059 | configs/misc/cycle_task.ltx:14798 |
| 059022 | chain | wpn_deagle_long ×– | {+krest_stvol_done -acv_treplo} | reward_item=wpn_m98b; reward_info=acv_hvastun | tm_6059 | configs/misc/cycle_task.ltx:14807 |

## Вендор 060: story 19801

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 060000 | chain | af_eye_voron ×– | {+sidor_chip -acv_treplo} | reward_item=money_loot, money_usa; reward_random=2,1 | tm_6060 | configs/misc/cycle_task.ltx:14821 |
| 060001 | chain | af_electro_crystal_thorn ×– | {+sidor_chip -acv_treplo} | reward_item=money_usa, money_loot, 2; reward_random=2,1 | tm_6060 | configs/misc/cycle_task.ltx:14831 |
| 060002 | chain | af_katushka ×– | {+sidor_chip -acv_treplo} | reward_item=money_usa, 2; reward_random=2,1 | tm_6060 | configs/misc/cycle_task.ltx:14841 |
| 060003 | chain | af_arhara_globus ×– | {+sidor_chip -acv_treplo} | reward_item=money_euro; reward_random=2,1 | tm_6060 | configs/misc/cycle_task.ltx:14851 |
| 060004 | chain | af_gold_mincer_meat ×– | {+sidor_chip -acv_treplo} | reward_item=money_euro, money_loot, 2; reward_random=3,1 | tm_6060 | configs/misc/cycle_task.ltx:14861 |
| 060005 | chain | af_phantom ×– | {+sidor_chip -acv_treplo} | reward_item=money_usa, money_euro; reward_random=3,1 | tm_6060 | configs/misc/cycle_task.ltx:14871 |
| 060006 | chain | af_life_heart ×– | {+sidor_chip -acv_treplo} | reward_item=money_usa, money_euro; reward_random=3,2 | tm_6060 | configs/misc/cycle_task.ltx:14881 |
| 060007 | chain | af_klever ×– | {+sidor_chip -acv_treplo} | reward_item=money_usa, money_euro; reward_random=3,1 | tm_6060 | configs/misc/cycle_task.ltx:14891 |
| 060008 | chain | af_prisoska ×– | {+sidor_chip -acv_treplo} | reward_item=money_usa, money_euro, money_loot; reward_random=3,1 | tm_6060 | configs/misc/cycle_task.ltx:14901 |
| 060009 | chain | af_siyanie ×– | {+sidor_chip -acv_treplo} | reward_item=money_euro, money_usa, 2; reward_random=3,1 | tm_6060 | configs/misc/cycle_task.ltx:14911 |
| 060010 | chain | af_kokon ×– | {+sidor_chip -acv_treplo} | reward_item=money_euro, money_usa, 2; reward_random=3,1 | tm_6060 | configs/misc/cycle_task.ltx:14921 |
| 060011 | chain | af_kletka ×– | {+sidor_chip -acv_treplo} | reward_item=money_euro, money_usa, 2; reward_random=3,1 | tm_6060 | configs/misc/cycle_task.ltx:14931 |
| 060012 | chain | af_mayak ×– | {+sidor_chip -acv_treplo} | reward_item=money_euro, 2; reward_random=3,1 | tm_6060 | configs/misc/cycle_task.ltx:14941 |
| 060013 | chain | af_lava ×– | {+sidor_chip -acv_treplo} | reward_item=money_euro, 2; reward_random=3,1 | tm_6060 | configs/misc/cycle_task.ltx:14951 |
| 060014 | chain | af_dummy_star_monolith ×– | {+sidor_chip -acv_treplo} | reward_item=money_euro, 2; reward_random=3,1 | tm_6060 | configs/misc/cycle_task.ltx:14961 |
| 060015 | chain | af_shipovnik ×– | {+sidor_chip -acv_treplo} | reward_item=money_usa, money_euro, 2; reward_random=3,1 | tm_6060 | configs/misc/cycle_task.ltx:14971 |
| 060016 | chain | af_kaply ×– | {+sidor_chip -acv_treplo} | reward_item=money_usa, 3; reward_random=3,1 | tm_6060 | configs/misc/cycle_task.ltx:14981 |
| 060017 | chain | af_compas ×– | {+sidor_chip -acv_treplo} | reward_item=money_euro, 2; reward_random=3,1 | tm_6060 | configs/misc/cycle_task.ltx:14991 |
| 060018 | chain | af_serafim ×– | {+sidor_chip -acv_treplo} | reward_item=money_euro, 3; reward_random=3,2 | tm_6060 | configs/misc/cycle_task.ltx:15001 |
| 060019 | chain | af_black_angel ×– | {+sidor_chip -acv_treplo} | reward_item=money_euro, 2, money_usa, 3; reward_random=3, 2 | tm_6060 | configs/misc/cycle_task.ltx:15011 |
| 060020 | chain | af_baloon ×– | {+sidor_chip -acv_treplo} | reward_item=wpn_kord_m1, arhara_obman13; reward_info=acv_idealist | tm_6060 | configs/misc/cycle_task.ltx:15021 |

## Вендор 061: story 30190

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 061000 | chain | af_spirit_1 ×4 | {+xalyava_nebo_done} | reward_item=ammo_7.62x51_ap, ammo_12.7x55_fmj; reward_money=5000 | tm_6061 | configs/misc/cycle_task.ltx:15035 |
| 061001 | chain | af_cry_1 ×4 | {+xalyava_nebo_done} | reward_item=ammo_14.5x114_ap, ammo_7.92x57_ap; reward_money=5000 | tm_6061 | configs/misc/cycle_task.ltx:15045 |
| 061002 | chain | af_babka_1 ×4 | {+xalyava_nebo_done} | reward_item=ammo_7.62x51_ap, ammo_7.62x54_ap; reward_money=5000 | tm_6061 | configs/misc/cycle_task.ltx:15055 |
| 061003 | chain | af_pudd_1 ×4 | {+xalyava_nebo_done} | reward_item=ammo_12.7x55_fmj, ammo_7.62x54_7h14; reward_money=5000 | tm_6061 | configs/misc/cycle_task.ltx:15065 |
| 061004 | chain | af_dik_1 ×4 | {+xalyava_nebo_done} | reward_item=ammo_7.62x54_izomorf, ammo_5.45x39_izomorf; reward_money=5000 | tm_6061 | configs/misc/cycle_task.ltx:15075 |
| 061005 | chain | af_kol_1 ×4 | {+xalyava_nebo_done} | reward_item=ammo_7.62x54_7h14, ammo_9x39_izomorf; reward_money=5000 | tm_6061 | configs/misc/cycle_task.ltx:15085 |
| 061006 | chain | af_armor_1 ×4 | {+xalyava_nebo_done} | reward_item=ammo_9x39_izomorf, ammo_5.45x39_izomorf; reward_money=5000 | tm_6061 | configs/misc/cycle_task.ltx:15095 |
| 061007 | chain | af_spirit_2 ×3 | {+xalyava_nebo_done} | reward_item=ammo_12.7x108, ammo_93x64_ap, 2; reward_money=5500 | tm_6061 | configs/misc/cycle_task.ltx:15105 |
| 061008 | chain | af_cry_2 ×3 | {+xalyava_nebo_done} | reward_item=ammo_12.7x108, ammo_14.5x114_ap, 2; reward_money=5500 | tm_6061 | configs/misc/cycle_task.ltx:15115 |
| 061009 | chain | af_babka_2 ×3 | {+xalyava_nebo_done} | reward_item=ammo_12.7x108, ammo_7.62x54_ap, 2; reward_money=5500 | tm_6061 | configs/misc/cycle_task.ltx:15125 |
| 061010 | chain | af_pudd_2 ×3 | {+xalyava_nebo_done} | reward_item=ammo_12.7x108, ammo_7.92x57_ap, 2; reward_money=5500 | tm_6061 | configs/misc/cycle_task.ltx:15135 |
| 061011 | chain | af_dik_2 ×3 | {+xalyava_nebo_done} | reward_item=ammo_12.7x108, ammo_12x70_kart, 2; reward_money=5500 | tm_6061 | configs/misc/cycle_task.ltx:15145 |
| 061012 | chain | af_kol_2 ×3 | {+xalyava_nebo_done} | reward_item=ammo_12.7x108, ammo_9x39_izomorf, 2; reward_money=5500 | tm_6061 | configs/misc/cycle_task.ltx:15155 |
| 061013 | chain | af_armor_2 ×3 | {+xalyava_nebo_done} | reward_item=ammo_12.7x108, ammo_7.62x54_izomorf, 2; reward_money=5500 | tm_6061 | configs/misc/cycle_task.ltx:15165 |
| 061014 | chain | af_spirit_3 ×2 | {+xalyava_nebo_done} | reward_item=ammo_12.7x55_ap, ammo_17x83; reward_money=6000 | tm_6061 | configs/misc/cycle_task.ltx:15175 |
| 061015 | chain | af_cry_3 ×2 | {+xalyava_nebo_done} | reward_item=ammo_12.7x55_ap, ammo_408; reward_money=6000 | tm_6061 | configs/misc/cycle_task.ltx:15185 |
| 061016 | chain | af_babka_3 ×2 | {+xalyava_nebo_done} | reward_item=ammo_12.7x55_ap, ammo_7.62x51_box; reward_money=6000 | tm_6061 | configs/misc/cycle_task.ltx:15195 |
| 061017 | chain | af_pudd_3 ×2 | {+xalyava_nebo_done} | reward_item=ammo_12.7x55_ap, ammo_7.62x51box, 2; reward_money=6000 | tm_6061 | configs/misc/cycle_task.ltx:15205 |
| 061018 | chain | af_dik_3 ×2 | {+xalyava_nebo_done} | reward_item=ammo_12.7x55_ap, ammo_7.62x54r, 2; reward_money=6000 | tm_6061 | configs/misc/cycle_task.ltx:15215 |
| 061019 | chain | af_kol_3 ×2 | {+xalyava_nebo_done} | reward_item=ammo_12.7x55_ap, ammo_7.62x51_ap; reward_money=6000 | tm_6061 | configs/misc/cycle_task.ltx:15225 |
| 061020 | chain | af_armor_3 ×2 | {+xalyava_nebo_done} | reward_item=ammo_12.7x55_ap, ammo_12.7x108; reward_money=6000 | tm_6061 | configs/misc/cycle_task.ltx:15235 |
| 061021 | chain | af_spirit_4 ×– | {+xalyava_nebo_done} | reward_item=ammo_8.6x70_ap; reward_money=7500 | tm_6061 | configs/misc/cycle_task.ltx:15245 |
| 061022 | chain | af_babka_4 ×– | {+xalyava_nebo_done} | reward_item=ammo_408; reward_money=7500 | tm_6061 | configs/misc/cycle_task.ltx:15254 |
| 061023 | chain | af_pudd_4 ×– | {+xalyava_nebo_done} | reward_item=ammo_17x83, 2; reward_money=7500 | tm_6061 | configs/misc/cycle_task.ltx:15263 |
| 061024 | chain | af_dik_4 ×– | {+xalyava_nebo_done} | reward_item=ammo_12.7x108; reward_money=7500 | tm_6061 | configs/misc/cycle_task.ltx:15272 |
| 061025 | chain | af_kol_4 ×– | {+xalyava_nebo_done} | reward_item=ammo_8.6x70_ap, 2; reward_money=7500 | tm_6061 | configs/misc/cycle_task.ltx:15281 |
| 061026 | chain | af_armor_4 ×– | {+xalyava_nebo_done} | reward_item=ammo_12.7x55_fmj, 2; reward_money=7500 | tm_6061 | configs/misc/cycle_task.ltx:15290 |
| 061027 | chain | af_simbion ×5 | {+xalyava_nebo_done} | reward_item=ammo_23x76_shrap, ammo_flame, 2; reward_money=12500 | tm_6061 | configs/misc/cycle_task.ltx:15299 |
| 061028 | chain | af_caterpillar ×5 | {+xalyava_nebo_done} | reward_item=ammo_23x76_shrap, ammo_408, 2; reward_money=12500 | tm_6061 | configs/misc/cycle_task.ltx:15309 |
| 061029 | chain | af_arhara_globus ×5 | {+xalyava_nebo_done} | reward_item=ammo_23x76_shrap, 2; reward_money=12500 | tm_6061 | configs/misc/cycle_task.ltx:15319 |
| 061030 | chain | arc_art_box_1basic ×5 | {+xalyava_nebo_done} | reward_item=ammo_12.7x108r; reward_random=3,3 | tm_6061 | configs/misc/cycle_task.ltx:15329 |
| 061031 | chain | arc_art_box_basic ×5 | {+xalyava_nebo_done} | reward_item=ammo_12.7x108r; reward_random=4,3 | tm_6061 | configs/misc/cycle_task.ltx:15339 |
| 061032 | chain | arc_art_box_8basic ×5 | {+xalyava_nebo_done} | reward_item=ammo_12.7x108r; reward_random=2,3 | tm_6061 | configs/misc/cycle_task.ltx:15349 |
| 061033 | chain | af_oasis_heart ×– | {+xalyava_nebo_done} | reward_item=cube_chip, nv_bast, arhara_obman20, wpn_ptrd, ammo_flame; reward_info=acv_perfectionist | tm_6061 | configs/misc/cycle_task.ltx:15359 |

## Вендор 062: story 19903

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 062000 | chain | af_life_heart ×3 | {+spawn_bunker_jupiter -acv_treplo} | reward_money=40000 | tm_6062 | configs/misc/cycle_task.ltx:15372 |
| 062001 | chain | af_oasis_heart ×2 | {+spawn_bunker_jupiter -acv_treplo} | reward_money=100000 | tm_6062 | configs/misc/cycle_task.ltx:15381 |
| 062002 | chain | af_dummy_star_monolith ×2 | {+spawn_bunker_jupiter -acv_treplo} | reward_money=150000 | tm_6062 | configs/misc/cycle_task.ltx:15390 |
| 062003 | chain | af_black_angel ×– | {+spawn_bunker_jupiter -acv_treplo} | reward_money=75000 | tm_6062 | configs/misc/cycle_task.ltx:15399 |
| 062004 | chain | af_part_monolit ×– | {+spawn_bunker_jupiter -acv_treplo} | reward_money=150000 | tm_6062 | configs/misc/cycle_task.ltx:15407 |
| 062005 | chain | af_sunlight ×– | {+spawn_bunker_jupiter -acv_treplo} | reward_money=200000 | tm_6062 | configs/misc/cycle_task.ltx:15415 |
| 062006 | chain | af_zvezda_proroka ×– | {+snp_proper7012_done -acv_treplo} | reward_money=300000 | tm_6062 | configs/misc/cycle_task.ltx:15423 |
| 062007 | chain | af_art_fenrira ×– | {+spawn_bunker_jupiter -acv_treplo} | reward_item=af_teleport, 10; reward_money=500000; reward_info=acv_volshednik | tm_6062 | configs/misc/cycle_task.ltx:15431 |

## Вендор 063: story 9974

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 063000 | find_item | repair_item_outfit ×3 | {+otshelnik_yzik_nayti_done} | reward_item=ammo_12x70_kart; reward_random=5,1 | tm_5063 | configs/misc/cycle_task.ltx:15445 |
| 063001 | find_item | bandit_outfit ×– | {+otshelnik_yzik_nayti_done} | reward_random=1,2 | tm_5063 | configs/misc/cycle_task.ltx:15453 |
| 063002 | find_item | bread_a ×10 | {+otshelnik_yzik_nayti_done} | reward_random=3,1 | tm_5063 | configs/misc/cycle_task.ltx:15460 |
| 063003 | find_item | wpn_k98 ×– | {+otshelnik_yzik_nayti_done} | reward_treasure=true | tm_5063 | configs/misc/cycle_task.ltx:15467 |
| 063004 | find_item | wpn_bizon ×2 | {+otshelnik_yzik_nayti_done} | reward_item=grenade_sg; reward_random=2,1,7,1 | tm_5063 | configs/misc/cycle_task.ltx:15475 |
| 063005 | find_item | wpn_m60 ×– | {+otshelnik_yzik_nayti_done} | reward_item=af_pudd_2; reward_random=4,2 | tm_5063 | configs/misc/cycle_task.ltx:15484 |
| 063006 | find_item | wpn_fist_c3 ×– | {+otshelnik_yzik_nayti_done} | reward_item=wpn_m16a2_sk1_ves; reward_treasure=true | tm_5063 | configs/misc/cycle_task.ltx:15492 |
| 063007 | find_item | ammo_12.7x108 ×10 | {+ginek_vlip_done} | reward_item=kolba_siniy_poln | tm_5063 | configs/misc/cycle_task.ltx:15500 |
| 063008 | find_item | ecolog_outfit ×– | {+otshelnik_yzik_nayti_done} | reward_item=af_cry_2 | tm_5063 | configs/misc/cycle_task.ltx:15508 |
| 063009 | monster_part | part_stinger_sting ×3 | {+otshelnik_yzik_nayti_done} | reward_random=1,1,4,1 | tm_3063 | configs/misc/cycle_task.ltx:15516 |
| 063010 | monster_part | part_boar_leg ×3 | {+otshelnik_yzik_nayti_done} | reward_random=1,2 | tm_3063 | configs/misc/cycle_task.ltx:15523 |
| 063011 | monster_part | part_spider_gland ×3 | {+otshelnik_yzik_nayti_done} | reward_random=3,1 | tm_3063 | configs/misc/cycle_task.ltx:15530 |
| 063012 | monster_part | part_gnomius ×3 | {+otshelnik_yzik_nayti_done} | reward_item=af_spirit_4 | tm_3063 | configs/misc/cycle_task.ltx:15538 |
| 063013 | kill_stalker | esc_sniper5 ×– | {+otshelnik_yzik_nayti_done} | reward_random=4,1,7,1 | tm_2063 | configs/misc/cycle_task.ltx:15546 |
| 063014 | kill_stalker | yan_zombied_respawn_2 ×– | {+otshelnik_yzik_nayti_done} | reward_random=2,1,7,1 | tm_2063 | configs/misc/cycle_task.ltx:15552 |
| 063015 | eliminate_lager | nz_dog_uzimovia ×– | {+otshelnik_yzik_nayti_done} | reward_random=1,2 | tm_0063 | configs/misc/cycle_task.ltx:15558 |
| 063016 | eliminate_lager | aver_kaban_gulag ×– | {+otshelnik_yzik_nayti_done} | reward_random=1,2 | tm_0063 | configs/misc/cycle_task.ltx:15565 |
| 063017 | eliminate_lager | nz_pseudo_val_road ×– | {+otshelnik_yzik_nayti_done} | reward_random=1,2 | tm_0063 | configs/misc/cycle_task.ltx:15572 |
| 063018 | eliminate_lager | aver_arhara_sniper_mikrogulag1 ×– | {+otshelnik_yzik_nayti_done} | reward_item=ammo_93x64_sp; reward_random=2,1 | tm_0063 | configs/misc/cycle_task.ltx:15579 |
| 063019 | eliminate_lager | nz_dog_krater ×– | {+otshelnik_yzik_nayti_done} | reward_random=1,2,7,1 | tm_0063 | configs/misc/cycle_task.ltx:15587 |
| 063020 | chain | wpn_bizon1 ×5 | {+otshelnik_yzik_nayti_done} | reward_item=ammo_zhekan_izomorf, 2; reward_random=7,2 | tm_6063 | configs/misc/cycle_task.ltx:15595 |
| 063021 | chain | wpn_m16a2_sk12 ×4 | {+otshelnik_yzik_nayti_done} | reward_item=ammo_9x39_izomorf, 2; reward_random=7,1 | tm_6063 | configs/misc/cycle_task.ltx:15606 |
| 063022 | chain | wpn_ak9_m1 ×3 | {+otshelnik_yzik_nayti_done} | reward_item=ammo_7.62x54_izomorf, 2; reward_random=7,1 | tm_6063 | configs/misc/cycle_task.ltx:15617 |
| 063023 | chain | wpn_walther_wa2000 ×– | {+otshelnik_yzik_nayti_done} | reward_item=wpn_benelli_m3_tactik, af_siyanie, wpn_glock19_col; reward_info=acv_nevidimka | tm_6063 | configs/misc/cycle_task.ltx:15628 |

## Вендор 064: story 9

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 064000 | chain | wpn_ak74u ×4 | {+esc_petruha_toz_done -acv_treplo} | reward_item=mushroom, 2, vodka, 2; reward_money=1500 | tm_6064 | configs/misc/cycle_task.ltx:15642 |
| 064001 | chain | wpn_aks74 ×4 | {+esc_petruha_toz_done -acv_treplo} | reward_item=vodka, grenade_rgd5, 2; reward_money=2000 | tm_6064 | configs/misc/cycle_task.ltx:15653 |
| 064002 | chain | wpn_ak74 ×4 | {+esc_petruha_toz_done -acv_treplo} | reward_item=mushroom, 2, vodka, 2; reward_money=2500 | tm_6064 | configs/misc/cycle_task.ltx:15664 |
| 064003 | chain | wpn_ak104 ×3 | {+esc_petruha_toz_done -acv_treplo} | reward_item=vodka, grenade_rgd5, 2; reward_money=3500 | tm_6064 | configs/misc/cycle_task.ltx:15675 |
| 064004 | chain | wpn_ak105 ×3 | {+esc_petruha_toz_done -acv_treplo} | reward_item=grenade_f1, ammo_9x21_10, 2; reward_money=3000 | tm_6064 | configs/misc/cycle_task.ltx:15686 |
| 064005 | chain | wpn_abakan ×3 | {+esc_petruha_toz_done -acv_treplo} | reward_item=ammo_og-7b, grenade_rgd5; reward_money=3000 | tm_6064 | configs/misc/cycle_task.ltx:15697 |
| 064006 | chain | wpn_aks74m ×3 | {+esc_petruha_toz_done -acv_treplo} | reward_item=grenade_rgd5, vodka, 2; reward_money=3000 | tm_6064 | configs/misc/cycle_task.ltx:15708 |
| 064007 | chain | wpn_ak47 ×3 | {+esc_petruha_toz_done -acv_treplo} | reward_item=grenade_f1_double, vodka, ammo_9x21_10; reward_money=3000 | tm_6064 | configs/misc/cycle_task.ltx:15719 |
| 064008 | chain | wpn_akm_sk2 ×3 | {+esc_petruha_toz_done -acv_treplo} | reward_item=grenade_f1_double, 2, ammo_9x21_10; reward_money=3500 | tm_6064 | configs/misc/cycle_task.ltx:15730 |
| 064009 | chain | wpn_rpk47_m1 ×3 | {+esc_petruha_toz_done -acv_treplo} | reward_item=ammo_vog-25, 2, vodka, ammo_9x21_10; reward_money=3500 | tm_6064 | configs/misc/cycle_task.ltx:15741 |
| 064010 | chain | wpn_groza ×3 | {+esc_petruha_toz_done -acv_treplo} | reward_item=ammo_vog-25p, 3, ammo_9x21_10; reward_money=3500 | tm_6064 | configs/misc/cycle_task.ltx:15752 |
| 064011 | chain | wpn_rpk74_sk1 ×3 | {+esc_petruha_toz_done -acv_treplo} | reward_item=grenade_f1_double, vodka, 2; reward_money=3500 | tm_6064 | configs/misc/cycle_task.ltx:15763 |
| 064012 | chain | wpn_ak103 ×3 | {+esc_petruha_toz_done -acv_treplo} | reward_item=ammo_vog-25p, 3, vodka, 2; reward_money=3500 | tm_6064 | configs/misc/cycle_task.ltx:15774 |
| 064013 | chain | wpn_ak74m ×3 | {+esc_petruha_toz_done -acv_treplo} | reward_item=vodka, ammo_9x21_11, 2; reward_money=2500 | tm_6064 | configs/misc/cycle_task.ltx:15785 |
| 064014 | chain | wpn_vitjaz ×3 | {+esc_petruha_toz_done -acv_treplo} | reward_item=ammo_vog-25p, 5; reward_money=2000 | tm_6064 | configs/misc/cycle_task.ltx:15796 |
| 064015 | chain | wpn_bizon ×3 | {+esc_petruha_toz_done -acv_treplo} | reward_item=ammo_7.62x54r; reward_money=2500 | tm_6064 | configs/misc/cycle_task.ltx:15807 |
| 064016 | chain | wpn_m16a2_sk1 ×3 | {+esc_petruha_toz_done -acv_treplo} | reward_item=ammo_9x21_10, 4; reward_money=4000 | tm_6064 | configs/misc/cycle_task.ltx:15818 |
| 064017 | chain | wpn_aek971 ×2 | {+esc_petruha_toz_done -acv_treplo} | reward_item=grenade_f1_double, ammo_9x21_10, 2; reward_money=3000 | tm_6064 | configs/misc/cycle_task.ltx:15829 |
| 064018 | chain | wpn_ak9 ×2 | {+esc_petruha_toz_done -acv_treplo} | reward_item=vodka, grenade_f1_double, 2; reward_money=3500 | tm_6064 | configs/misc/cycle_task.ltx:15840 |
| 064019 | chain | wpn_svd ×2 | {+esc_petruha_toz_done -acv_treplo} | reward_item=vodka, ammo_vog-25, 5; reward_money=4000 | tm_6064 | configs/misc/cycle_task.ltx:15851 |
| 064020 | chain | wpn_rpg7 ×2 | {+esc_petruha_toz_done -acv_treplo} | reward_item=bomba_mina_n, 3; reward_money=4000 | tm_6064 | configs/misc/cycle_task.ltx:15862 |
| 064021 | chain | wpn_vintorez ×– | {+esc_petruha_toz_done -acv_treplo} | reward_item=ammo_7.62x54r, detonator, 2; reward_money=3000 | tm_6064 | configs/misc/cycle_task.ltx:15873 |
| 064022 | chain | wpn_peceneg ×– | {+esc_petruha_toz_done -acv_treplo} | reward_item=wpn_knife_ghost, wpn_rpk47_bub, wpn_usp_9, wpn_shmel, 5; reward_money=25000; reward_info=acv_voenruk | tm_6064 | configs/misc/cycle_task.ltx:15883 |

## Вендор 065: story 516

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 065000 | artefact | af_medusa_green ×– | {+bar_dolg_base_guard_art_done} | reward_item=medkit_army, 2, ammo_12x70_kart, 3; reward_treasure=true | tm_4065 | configs/misc/cycle_task.ltx:15898 |
| 065001 | artefact | af_vyvert_green ×– | {+bar_dolg_base_guard_art_done} | reward_item=dolg_black_exoskeleton | tm_4065 | configs/misc/cycle_task.ltx:15905 |
| 065002 | artefact | af_blood_green ×– | {+bar_dolg_base_guard_art_done} | reward_item=wpn_rpg7, wpn_addon_scope_pgo_7v, ammo_og-7b, 2; reward_treasure=true | tm_4065 | configs/misc/cycle_task.ltx:15911 |
| 065003 | chain | wpn_abakan ×2 | {+bar_dolg_base_guard_art_done -acv_treplo} | reward_random=2,2,4,1 | tm_6065 | configs/misc/cycle_task.ltx:15918 |
| 065004 | chain | wpn_aek971 ×2 | {+bar_dolg_base_guard_art_done -acv_treplo} | reward_random=2,2,4,1 | tm_6065 | configs/misc/cycle_task.ltx:15928 |
| 065005 | chain | wpn_rpk74_sk1 ×2 | {+bar_dolg_base_guard_art_done -acv_treplo} | reward_random=3,1,4,2 | tm_6065 | configs/misc/cycle_task.ltx:15938 |
| 065006 | chain | wpn_aek973 ×– | {+bar_dolg_base_guard_art_done -acv_treplo} | reward_random=3,1,4,1,6,1 | tm_6065 | configs/misc/cycle_task.ltx:15948 |
| 065007 | chain | wpn_groza_m1 ×– | {+bar_dolg_base_guard_art_done -acv_treplo} | reward_random=2,2,3,1 | tm_6065 | configs/misc/cycle_task.ltx:15957 |
| 065008 | chain | wpn_abakan_m1_otdaca_ves ×– | {+bar_dolg_base_guard_art_done -acv_treplo} | reward_random=3,2,4,1 | tm_6065 | configs/misc/cycle_task.ltx:15966 |
| 065009 | chain | wpn_ak74m_tact ×– | {+bar_dolg_base_guard_art_done -acv_treplo} | reward_item=ammo_93x64_ap, ammo_408, 2 | tm_6065 | configs/misc/cycle_task.ltx:15975 |
| 065010 | chain | wpn_abakan_tact ×– | {+bar_dolg_base_guard_art_done -acv_treplo} | reward_item=ammo_8.6x70_ap, ammo_12.7x108, 2 | tm_6065 | configs/misc/cycle_task.ltx:15984 |
| 065011 | chain | wpn_ak107_m1 ×– | {+bar_dolg_base_guard_art_done -acv_treplo} | reward_item=ammo_12.7x55_ap, ammo_7.62x54r, 2 | tm_6065 | configs/misc/cycle_task.ltx:15993 |
| 065012 | chain | wpn_aek973_otdaca_ves ×– | {+bar_dolg_base_guard_art_done -acv_treplo} | reward_item=ammo_12.7x108r, ammo_balon | tm_6065 | configs/misc/cycle_task.ltx:16002 |
| 065013 | chain | wpn_ak12_545 ×– | {+bar_dolg_base_guard_art_done -acv_treplo} | reward_random=3,2,4,1 | tm_6065 | configs/misc/cycle_task.ltx:16011 |
| 065014 | chain | wpn_ak74_m3 ×– | {+bar_dolg_base_guard_art_done -acv_treplo} | reward_item=af_teleport, wpn_kord, ammo_12.7x108r, 4; reward_money=50000; reward_info=acv_patriot | tm_6065 | configs/misc/cycle_task.ltx:16020 |

## Вендор 066: story 728

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 066000 | find_item | termos_big ×– | {+voronin_termos_naity_done} | reward_item=wpn_scar_mk17 | tm_5066 | configs/misc/cycle_task.ltx:16035 |
| 066001 | find_item | termos_small ×– | {+voronin_termos_naity_done} | reward_item=wpn_scar_mk16 | tm_5066 | configs/misc/cycle_task.ltx:16042 |
| 066002 | monster_part | part_tarakan ×5 | {+mil_fblockpost_quest_complete} | reward_random=1,1,8,1 | tm_3066 | configs/misc/cycle_task.ltx:16049 |
| 066003 | monster_part | part_dog_tail ×5 | {+mil_fblockpost_quest_complete} | reward_item=wpn_addon_sil_1143_p; reward_random=1,1 | tm_3066 | configs/misc/cycle_task.ltx:16056 |
| 066004 | monster_part | part_vypolzen_hrebet ×2 | {+mil_fblockpost_quest_complete} | reward_item=ammo_20x85, 5 | tm_3066 | configs/misc/cycle_task.ltx:16064 |
| 066005 | monster_part | part_fracture_hand ×3 | {+mil_fblockpost_quest_complete} | reward_item=ammo_12x70_buck; reward_random=1,1 | tm_3066 | configs/misc/cycle_task.ltx:16071 |
| 066006 | monster_part | part_spleen_rat ×10 | {+mil_fblockpost_quest_complete} | reward_random=2,1,8,1 | tm_3066 | configs/misc/cycle_task.ltx:16080 |
| 066007 | monster_part | part_flesh_eye ×3 | {+mil_fblockpost_quest_complete} | reward_item=ammo_7.62x51_fmj; reward_random=8,1 | tm_3066 | configs/misc/cycle_task.ltx:16088 |
| 066008 | monster_part | part_nosales_tongue ×2 | {+mil_fblockpost_quest_complete} | reward_item=conserva, 3; reward_random=1,1,5,1 | tm_3066 | configs/misc/cycle_task.ltx:16097 |
| 066009 | monster_part | part_parazit ×2 | {+mil_fblockpost_quest_complete} | reward_item=ammo_gauss; reward_random=6,1 | tm_3066 | configs/misc/cycle_task.ltx:16106 |
| 066010 | monster_part | part_frog_leg ×10 | {+mil_fblockpost_quest_complete} | reward_item=art_acumm, 2; reward_random=1,2 | tm_3066 | configs/misc/cycle_task.ltx:16115 |
| 066011 | chain | wpn_protecta ×2 | {+povar_crows_done -acv_treplo} | reward_item=money_usa, af_pudd_2 | tm_6066 | configs/misc/cycle_task.ltx:16124 |
| 066012 | chain | wpn_spas12 ×2 | {+povar_crows_done -acv_treplo} | reward_item=money_usa, af_spirit_2 | tm_6066 | configs/misc/cycle_task.ltx:16134 |
| 066013 | chain | wpn_saiga12 ×2 | {+povar_crows_done -acv_treplo} | reward_item=money_usa, af_kol_2 | tm_6066 | configs/misc/cycle_task.ltx:16144 |
| 066014 | chain | wpn_saiga12c ×2 | {+povar_crows_done -acv_treplo} | reward_item=money_usa, af_armor_2 | tm_6066 | configs/misc/cycle_task.ltx:16154 |
| 066015 | chain | wpn_vepr ×2 | {+povar_crows_done -acv_treplo} | reward_item=money_usa, af_cry_2 | tm_6066 | configs/misc/cycle_task.ltx:16164 |
| 066016 | chain | wpn_mp153 ×– | {+povar_crows_done -acv_treplo} | reward_item=money_usa, af_cry_3 | tm_6066 | configs/misc/cycle_task.ltx:16174 |
| 066017 | chain | wpn_winchester_m1 ×– | {+povar_crows_done -acv_treplo} | reward_item=money_usa, af_babka_3; reward_random=3,1 | tm_6066 | configs/misc/cycle_task.ltx:16183 |
| 066018 | chain | wpn_spas12_m1 ×– | {+povar_crows_done -acv_treplo} | reward_item=money_usa, af_kol_3; reward_random=3,1 | tm_6066 | configs/misc/cycle_task.ltx:16193 |
| 066019 | chain | wpn_benelli_m3_tactik ×– | {+povar_crows_done -acv_treplo} | reward_item=money_usa, af_pudd_3; reward_random=3,1 | tm_6066 | configs/misc/cycle_task.ltx:16203 |
| 066020 | chain | wpn_browningauto5 ×– | {+povar_crows_done -acv_treplo} | reward_item=money_usa, af_armor_3; reward_random=6,1 | tm_6066 | configs/misc/cycle_task.ltx:16213 |
| 066021 | chain | wpn_vepr12_m1 ×– | {+povar_crows_done -acv_treplo} | reward_item=af_pudd_4, money_usa, 2; reward_random=3,1 | tm_6066 | configs/misc/cycle_task.ltx:16223 |
| 066022 | chain | wpn_mp153pract ×– | {+povar_crows_done -acv_treplo} | reward_item=af_spirit_4, money_usa, 2; reward_random=3,2 | tm_6066 | configs/misc/cycle_task.ltx:16233 |
| 066023 | chain | wpn_sayga_un ×– | {+povar_crows_done -acv_treplo} | reward_item=wpn_hand_axe, wpn_sw4006, af_vata, af_dummy_djoker, af_teleport, 2; reward_money=50000; reward_info=acv_authority | tm_6066 | configs/misc/cycle_task.ltx:16243 |

## Вендор 067: story 19926

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 067000 | artefact | af_medusa ×3 | – | reward_random=3,1 | tm_4067 | configs/misc/cycle_task.ltx:16258 |
| 067001 | artefact | af_vyvert ×3 | – | reward_random=3,1 | tm_4067 | configs/misc/cycle_task.ltx:16264 |
| 067002 | artefact | af_spirit_1 ×– | – | reward_item=ammo_7.62x54_7h1, 2 | tm_4067 | configs/misc/cycle_task.ltx:16270 |
| 067003 | artefact | af_babka_2 ×– | – | reward_random=2,1; reward_treasure=true | tm_4067 | configs/misc/cycle_task.ltx:16276 |
| 067004 | artefact | af_caterpillar ×– | – | reward_random=3,1,6,2 | tm_4067 | configs/misc/cycle_task.ltx:16283 |
| 067005 | artefact | mutant_rat_cocoon ×– | – | reward_item=ammo_8.6x70_ap | tm_4067 | configs/misc/cycle_task.ltx:16289 |
| 067006 | find_item | amk_kanistra ×2 | – | reward_random=3,1 | tm_5067 | configs/misc/cycle_task.ltx:16295 |
| 067007 | find_item | wpn_hk417_sk1 ×– | – | reward_random=3,1,7,1 | tm_5067 | configs/misc/cycle_task.ltx:16301 |
| 067008 | find_item | wpn_fist_c4 ×– | – | reward_item=mozg; reward_random=3,1; reward_treasure=true | tm_5067 | configs/misc/cycle_task.ltx:16306 |
| 067009 | find_item | wpn_awm ×– | – | reward_random=3,2; reward_treasure=true | tm_5067 | configs/misc/cycle_task.ltx:16314 |
| 067010 | find_item | wpn_m249 ×– | – | reward_item=killer_green_exoskeleton | tm_5067 | configs/misc/cycle_task.ltx:16321 |
| 067011 | find_item | wpn_kord_m1 ×– | {+snp_make_four_kolba_done} | reward_item=kolba_krasn_poln; reward_treasure=true | tm_5067 | configs/misc/cycle_task.ltx:16328 |
| 067012 | eliminate_lager | zaton_zombied_lesopi ×– | – | reward_random=2,2 | tm_0067 | configs/misc/cycle_task.ltx:16336 |
| 067013 | eliminate_lager | zaton_raton_lair_2 ×– | – | reward_item=ammo_12x70_kart,2 | tm_0067 | configs/misc/cycle_task.ltx:16342 |
| 067014 | monster_part | part_flesh_eye ×3 | – | reward_random=1,1,2,1 | tm_3067 | configs/misc/cycle_task.ltx:16349 |
| 067015 | monster_part | part_tarakan_strong ×5 | – | reward_item=antizombie | tm_3067 | configs/misc/cycle_task.ltx:16355 |
| 067016 | monster_part | part_krovosos_red_jaw ×– | – | reward_item=ammo_flame | tm_3067 | configs/misc/cycle_task.ltx:16361 |
| 067017 | monster_part | part_rudiment_big ×2 | – | reward_item=ammo_12.7x55_ap, 2; reward_random=6,1 | tm_3067 | configs/misc/cycle_task.ltx:16367 |
| 067018 | monster_part | part_winger_liver ×5 | – | reward_random=2,1,6,2 | tm_3067 | configs/misc/cycle_task.ltx:16375 |

## Вендор 068: story 115

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 068000 | eliminate_lager | gar_dogs_lair_1 ×– | {+agroprom_military_case_done} | reward_item=af_vyvert, ammo_9x19_pbp, 2 | tm_0068 | configs/misc/cycle_task.ltx:16385 |
| 068001 | eliminate_lager | les_controller_centr ×– | {+agroprom_military_case_done} | reward_item=ammo_7.62x54r, medkit_army, 2; reward_random=5,1 | tm_0068 | configs/misc/cycle_task.ltx:16392 |
| 068002 | eliminate_lager | cave_sosun_ugol ×– | {+agroprom_military_case_done} | reward_item=medkit_army, ammo_7.62x39_ap, 2; reward_random=6,1 | tm_0068 | configs/misc/cycle_task.ltx:16400 |
| 068003 | eliminate_lager | darkscape_boars_2 ×– | {+val_actor_on_bandits_base} | reward_item=ammo_7.62x54r | tm_0068 | configs/misc/cycle_task.ltx:16408 |
| 068004 | eliminate_lager | rosf_factory_killer ×– | {+atp_propusk_shurup_done} | reward_item=dolg_heavy_outfit; reward_random=3,1,6,1; reward_treasure=true | tm_0068 | configs/misc/cycle_task.ltx:16416 |
| 068005 | find_item | wpn_addon_scope1 ×– | {+agroprom_military_case_done} | reward_random=1,1,3,1 | tm_5068 | configs/misc/cycle_task.ltx:16425 |
| 068006 | find_item | outfit_dolg_m1 ×– | {+agroprom_military_case_done} | reward_random=1,2,2,1 | tm_5068 | configs/misc/cycle_task.ltx:16431 |
| 068007 | find_item | wpn_ak105 ×– | {+agroprom_military_case_done} | reward_random=1,3 | tm_5068 | configs/misc/cycle_task.ltx:16437 |
| 068008 | find_item | wpn_svu ×– | {+agroprom_military_case_done} | reward_random=3,1,6,1; reward_treasure=true | tm_5068 | configs/misc/cycle_task.ltx:16444 |
| 068009 | find_item | wpn_val ×– | {+agroprom_military_case_done} | reward_item=wpn_vepr, ammo_12x70_kart; reward_money=3000 | tm_5068 | configs/misc/cycle_task.ltx:16453 |
| 068010 | chain | ammo_vog-25 ×10 | {+gar_dolg_krovosos_jaw_done -acv_treplo} | reward_random=1,1,8,2 | tm_6068 | configs/misc/cycle_task.ltx:16462 |
| 068011 | chain | ammo_vog-25p ×10 | {+gar_dolg_krovosos_jaw_done -acv_treplo} | reward_random=1,1,8,2 | tm_6068 | configs/misc/cycle_task.ltx:16471 |
| 068012 | chain | ammo_m209 ×10 | {+gar_dolg_krovosos_jaw_done -acv_treplo} | reward_random=1,1,2,1 | tm_6068 | configs/misc/cycle_task.ltx:16480 |
| 068013 | chain | ammo_kumul_82 ×10 | {+gar_dolg_krovosos_jaw_done -acv_treplo} | reward_random=2,1,8,2 | tm_6068 | configs/misc/cycle_task.ltx:16489 |
| 068014 | chain | ammo_20x85 ×10 | {+gar_dolg_krovosos_jaw_done -acv_treplo} | reward_random=2,1,8,2 | tm_6068 | configs/misc/cycle_task.ltx:16498 |
| 068015 | chain | wpn_rg-6 ×– | {+gar_dolg_krovosos_jaw_done -acv_treplo} | reward_item=ammo_7.62x54r; reward_random=6,2 | tm_6068 | configs/misc/cycle_task.ltx:16507 |
| 068016 | chain | wpn_rg6_m1 ×– | {+gar_dolg_krovosos_jaw_done -acv_treplo} | reward_item=wpn_ak74u_m1, wpn_rem870_express, wpn_valor_blade; reward_info=acv_podkidish | tm_6068 | configs/misc/cycle_task.ltx:16516 |

## Вендор 069: story 92

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 069000 | artefact | af_dik_1 ×– | {+esc_find_groza_done} | reward_item=wpn_addon_scope_m3; reward_random=1,1,8,2 | tm_4069 | configs/misc/cycle_task.ltx:16529 |
| 069001 | artefact | af_dik_2 ×– | {+esc_find_groza_done} | reward_item=wpn_addon_acog_r; reward_random=1,2 | tm_4069 | configs/misc/cycle_task.ltx:16536 |
| 069002 | artefact | af_dik_3 ×– | {+esc_find_groza_done} | reward_item=wpn_addon_optik; reward_random=3,1; reward_treasure=true | tm_4069 | configs/misc/cycle_task.ltx:16544 |
| 069003 | artefact | af_dik_4 ×– | {+esc_find_groza_done} | reward_item=wpn_vintorez; reward_random=3,1,4,1; reward_treasure=true | tm_4069 | configs/misc/cycle_task.ltx:16553 |
| 069004 | artefact | af_dummy_spring_red ×– | {+esc_find_groza_done} | reward_item=wpn_addon_scope_pks07; reward_treasure=true | tm_4069 | configs/misc/cycle_task.ltx:16562 |
| 069005 | find_item | grenade_gd-05 ×10 | {+esc_find_groza_done} | reward_random=1,2 | tm_5069 | configs/misc/cycle_task.ltx:16570 |
| 069006 | find_item | zamok ×– | {+esc_find_groza_done} | reward_item=af_pudd_1; reward_random=2,1 | tm_5069 | configs/misc/cycle_task.ltx:16577 |
| 069007 | find_item | grenade_flash ×10 | {+esc_find_groza_done} | reward_item=wpn_addon_scope1; reward_random=1,1 | tm_5069 | configs/misc/cycle_task.ltx:16584 |
| 069008 | find_item | wpn_colt1911 ×– | {+esc_find_groza_done} | reward_item=ammo_12x70_kart, ammo_7.62x39_k | tm_5069 | configs/misc/cycle_task.ltx:16593 |
| 069009 | chain | af_power ×– | {+esc_find_groza_done -acv_treplo} | reward_item=wpn_benelli_m3; reward_random=1,2 | tm_6069 | configs/misc/cycle_task.ltx:16601 |
| 069010 | chain | af_power_1 ×– | {+esc_find_groza_done -acv_treplo} | reward_item=wpn_vepr; reward_random=2,2 | tm_6069 | configs/misc/cycle_task.ltx:16610 |
| 069011 | chain | af_power_2 ×– | {+esc_find_groza_done -acv_treplo} | reward_item=wpn_sayga12_sk1; reward_random=3,2 | tm_6069 | configs/misc/cycle_task.ltx:16619 |
| 069012 | chain | af_power_3 ×– | {+esc_find_groza_done -acv_treplo} | reward_item=af_prisoska, wpn_rpk47_sk1, repair_item_xo; reward_money=25000; reward_info=acv_avianosec | tm_6069 | configs/misc/cycle_task.ltx:16628 |

## Вендор 070: story 19907

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 070000 | chain | voshod_outfit ×– | {+spawn_bunker_jupiter -acv_treplo} | reward_money=75000 | tm_6070 | configs/misc/cycle_task.ltx:16642 |
| 070001 | chain | gagarin_outfit ×– | {+spawn_bunker_jupiter -acv_treplo} | reward_money=100000 | tm_6070 | configs/misc/cycle_task.ltx:16651 |
| 070002 | chain | exo_mil_exoskeleton_addrs ×– | {+spawn_bunker_jupiter -acv_treplo} | reward_money=150000 | tm_6070 | configs/misc/cycle_task.ltx:16660 |
| 070003 | chain | exo_doktor_outfit ×– | {+spawn_bunker_jupiter -acv_treplo} | reward_money=200000 | tm_6070 | configs/misc/cycle_task.ltx:16669 |
| 070004 | chain | exo_knight_outfit ×– | {+spawn_bunker_jupiter -acv_treplo} | reward_money=250000 | tm_6070 | configs/misc/cycle_task.ltx:16678 |
| 070005 | chain | wpn_fn2000_paratrooper ×– | {+spawn_bunker_jupiter -acv_treplo} | reward_money=100000 | tm_6070 | configs/misc/cycle_task.ltx:16687 |
| 070006 | chain | wpn_vihlop_m1 ×– | {+spawn_bunker_jupiter -acv_treplo} | reward_money=125000 | tm_6070 | configs/misc/cycle_task.ltx:16696 |
| 070007 | chain | wpn_protecta_col ×– | {+spawn_bunker_jupiter -acv_treplo} | reward_money=150000 | tm_6070 | configs/misc/cycle_task.ltx:16705 |
| 070008 | chain | wpn_aug_a2 ×– | {+spawn_bunker_jupiter -acv_treplo} | reward_money=175000 | tm_6070 | configs/misc/cycle_task.ltx:16714 |
| 070009 | chain | wpn_flame ×– | {+spawn_bunker_jupiter -acv_treplo} | reward_money=200000 | tm_6070 | configs/misc/cycle_task.ltx:16723 |
| 070010 | chain | wpn_ognemet_m1 ×– | {+spawn_bunker_jupiter -acv_treplo} | reward_money=250000 | tm_6070 | configs/misc/cycle_task.ltx:16732 |
| 070011 | chain | ammo_balon ×20 | {+spawn_bunker_jupiter -acv_treplo} | reward_money=50000 | tm_6070 | configs/misc/cycle_task.ltx:16741 |
| 070012 | chain | ammo_flame ×10 | {+spawn_bunker_jupiter -acv_treplo} | reward_money=50000 | tm_6070 | configs/misc/cycle_task.ltx:16750 |
| 070013 | chain | meceniy_outfit_new ×– | {+spawn_bunker_jupiter -acv_treplo} | reward_item=af_zvezda_proroka; reward_info=acv_glavkom | tm_6070 | configs/misc/cycle_task.ltx:16759 |

## Вендор 071: story 406

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 071000 | chain | wpn_fort ×4 | {+val_escort_scene_end -val_escort_captive_dead -acv_treplo} | reward_item=part_burer_hand, 5 | tm_6071 | configs/misc/cycle_task.ltx:16773 |
| 071001 | chain | wpn_pmm ×3 | {+val_escort_scene_end -val_escort_captive_dead -acv_treplo} | reward_item=part_krovosos_jaw, 5 | tm_6071 | configs/misc/cycle_task.ltx:16782 |
| 071002 | chain | wpn_bizon ×3 | {+val_escort_scene_end -val_escort_captive_dead -acv_treplo} | reward_item=part_fang_wolf, 5 | tm_6071 | configs/misc/cycle_task.ltx:16791 |
| 071003 | chain | wpn_pb ×2 | {+val_escort_scene_end -val_escort_captive_dead -acv_treplo} | reward_item=part_boar_leg, 5 | tm_6071 | configs/misc/cycle_task.ltx:16800 |
| 071004 | chain | wpn_mp444 ×2 | {+val_escort_scene_end -val_escort_captive_dead -acv_treplo} | reward_item=part_spider_gland, 5 | tm_6071 | configs/misc/cycle_task.ltx:16809 |
| 071005 | chain | wpn_oc27 ×2 | {+val_escort_scene_end -val_escort_captive_dead -acv_treplo} | reward_item=part_vypolzen_hrebet, 5 | tm_6071 | configs/misc/cycle_task.ltx:16818 |
| 071006 | chain | wpn_scorpion ×2 | {+val_escort_scene_end -val_escort_captive_dead -acv_treplo} | reward_item=part_nosales_tongue, 5 | tm_6071 | configs/misc/cycle_task.ltx:16827 |
| 071007 | chain | wpn_fort17 ×– | {+val_escort_scene_end -val_escort_captive_dead -acv_treplo} | reward_item=part_zanoza_leg, 2 | tm_6071 | configs/misc/cycle_task.ltx:16836 |
| 071008 | chain | wpn_apb ×– | {+val_escort_scene_end -val_escort_captive_dead -acv_treplo} | reward_item=part_raptor_kogot, 2 | tm_6071 | configs/misc/cycle_task.ltx:16844 |
| 071009 | chain | wpn_aps_sk1 ×– | {+val_escort_scene_end -val_escort_captive_dead -acv_treplo} | reward_item=part_bear_paw, 2 | tm_6071 | configs/misc/cycle_task.ltx:16852 |
| 071010 | chain | wpn_walther_pp ×– | {+val_escort_scene_end -val_escort_captive_dead -acv_treplo} | reward_item=part_krovosos_red_jaw | tm_6071 | configs/misc/cycle_task.ltx:16860 |
| 071011 | chain | wpn_mp5_kalibr ×– | {+val_escort_scene_end -val_escort_captive_dead -acv_treplo} | reward_item=part_gnomius, 2 | tm_6071 | configs/misc/cycle_task.ltx:16868 |
| 071012 | chain | wpn_mp7a3_kalibr ×– | {+val_escort_scene_end -val_escort_captive_dead -acv_treplo} | reward_item=part_parazit, 2 | tm_6071 | configs/misc/cycle_task.ltx:16876 |
| 071013 | chain | wpn_kiparis ×– | {+val_escort_scene_end -val_escort_captive_dead -acv_treplo} | reward_item=part_biomassa_growth, 2 | tm_6071 | configs/misc/cycle_task.ltx:16884 |
| 071014 | chain | wpn_kedr ×– | {+val_escort_scene_end -val_escort_captive_dead -acv_treplo} | reward_item=part_deathclaw_antler, 2 | tm_6071 | configs/misc/cycle_task.ltx:16892 |
| 071015 | chain | wpn_glock25 ×– | {+val_escort_scene_end -val_escort_captive_dead -acv_treplo} | reward_item=mozg | tm_6071 | configs/misc/cycle_task.ltx:16900 |
| 071016 | chain | wpn_walther_m1 ×– | {+val_escort_scene_end -val_escort_captive_dead -acv_treplo} | reward_item=wpn_cz75_fa, af_gold_mincer_meat, wpn_sw_hrt; reward_money=75000; reward_info=acv_shekunchik | tm_6071 | configs/misc/cycle_task.ltx:16908 |

## Вендор 072: story 14000

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 072000 | artefact | af_rusty_kristall ×– | {+controller_hutor_done} | reward_random=1,2 | tm_4072 | configs/misc/cycle_task.ltx:16922 |
| 072001 | artefact | mutant_tarakan_cocoon ×– | {+controller_hutor_done} | reward_item=ammo_5.56x45_ap, ammo_11.43x23_hydro, vodka | tm_4072 | configs/misc/cycle_task.ltx:16928 |
| 072002 | artefact | af_dummy_spring ×– | {+controller_hutor_done} | reward_item=medkit_scientic, grenade_f1_double; reward_random=2,1 | tm_4072 | configs/misc/cycle_task.ltx:16934 |
| 072003 | artefact | af_armor_2 ×– | {+controller_hutor_done} | reward_item=ammo_20x76_buck, suvorotka; reward_random=4,1 | tm_4072 | configs/misc/cycle_task.ltx:16941 |
| 072004 | artefact | af_babka_3 ×– | {+controller_hutor_done} | reward_item=ammo_7.92x57_ap, 2; reward_treasure=true | tm_4072 | configs/misc/cycle_task.ltx:16948 |
| 072005 | artefact | af_spirit_2 ×– | {+controller_hutor_done} | reward_treasure=true | tm_4072 | configs/misc/cycle_task.ltx:16956 |
| 072006 | artefact | af_life_heart ×– | {+controller_hutor_done} | reward_item=wpn_knife_new; reward_treasure=true | tm_4072 | configs/misc/cycle_task.ltx:16963 |
| 072007 | artefact | af_power_2 ×– | {+controller_hutor_done} | reward_item=exo_military_outfit; reward_random=3,2; reward_treasure=true | tm_4072 | configs/misc/cycle_task.ltx:16971 |
| 072008 | artefact | af_gold_mincer_meat ×– | {+fli_done} | reward_item=wpn_toz_short_23; reward_treasure=true | tm_4072 | configs/misc/cycle_task.ltx:16980 |
| 072009 | find_item | ammo_44mag_hp ×3 | {+controller_hutor_done} | reward_item=ammo_20x76_buck | tm_5072 | configs/misc/cycle_task.ltx:16988 |
| 072010 | find_item | antirad ×3 | {+controller_hutor_done} | reward_random=1,1,8,1 | tm_5072 | configs/misc/cycle_task.ltx:16995 |
| 072011 | find_item | ara_pda ×– | {+mil_leader_quest2_complete} | reward_item=wpn_mp445, morphin | tm_5072 | configs/misc/cycle_task.ltx:17002 |
| 072012 | find_item | repair_item_weapon ×3 | {+controller_hutor_done} | reward_item=wpn_barska_scope | tm_5072 | configs/misc/cycle_task.ltx:17009 |
| 072013 | find_item | cigara ×10 | {+controller_hutor_done} | reward_item=ammo_12x70_kart | tm_5072 | configs/misc/cycle_task.ltx:17016 |
| 072014 | find_item | grenade_m61 ×3 | {+controller_hutor_done} | reward_random=3,1 | tm_5072 | configs/misc/cycle_task.ltx:17024 |
| 072015 | find_item | wpn_ak9_m1 ×– | {+controller_hutor_done} | reward_random=3,2 | tm_5072 | configs/misc/cycle_task.ltx:17032 |
| 072016 | find_item | wpn_val_m1 ×– | {+controller_hutor_done} | reward_item=nebo_scientific_outfit; reward_treasure=true | tm_5072 | configs/misc/cycle_task.ltx:17040 |
| 072017 | kill_stalker | agr_soldier_veteran ×– | {+controller_hutor_done} | reward_random=1,1,2,1 | tm_2072 | configs/misc/cycle_task.ltx:17049 |
| 072018 | kill_stalker | esc_sniper3 ×– | {+controller_hutor_done} | reward_random=7,1 | tm_2072 | configs/misc/cycle_task.ltx:17055 |
| 072019 | kill_stalker | mil_arhara_naemnik3 ×– | {+controller_hutor_done} | reward_random=1,1,3,1 | tm_2072 | configs/misc/cycle_task.ltx:17061 |
| 072020 | kill_stalker | gar_stalker_respawn_1 ×– | {+controller_hutor_done} | reward_item=wpn_mp27; reward_random=5,2 | tm_2072 | configs/misc/cycle_task.ltx:17067 |
| 072021 | kill_stalker | yan_ecolog_respawn_1 ×– | {+controller_hutor_done} | reward_item=wpn_saiga12; reward_random=5,2 | tm_2072 | configs/misc/cycle_task.ltx:17075 |
| 072022 | eliminate_lager | snork_marsh ×– | {+controller_hutor_done} | reward_random=1,1,4,2 | tm_0072 | configs/misc/cycle_task.ltx:17083 |
| 072023 | eliminate_lager | dog_marsh ×– | {+controller_hutor_done} | reward_item=af_rusty_thorn; reward_random=1,2 | tm_0072 | configs/misc/cycle_task.ltx:17090 |
| 072024 | eliminate_lager | marsh_controller_hutor ×– | {+controller_hutor_done} | reward_item=af_dik_2 | tm_0072 | configs/misc/cycle_task.ltx:17098 |
| 072025 | eliminate_lager | poltergeist_marsh ×– | {+controller_hutor_done} | reward_random=1,1,2,1 | tm_0072 | configs/misc/cycle_task.ltx:17106 |
| 072026 | eliminate_lager | marsh_sniper ×– | {+controller_hutor_done} | reward_random=1,1,3,1 | tm_0072 | configs/misc/cycle_task.ltx:17114 |
| 072027 | eliminate_lager | rosf_monstr17 ×– | {+atp_propusk_shurup_done} | reward_item=nebo_heavy_outfit; reward_random=1,2 | tm_0072 | configs/misc/cycle_task.ltx:17121 |
| 072028 | chain | part_fang_wolf ×5 | {+xalyava_nebo_done -acv_treplo} | reward_item=ammo_7.62x25_ps, 2; reward_random=5,1 | tm_6072 | configs/misc/cycle_task.ltx:17130 |
| 072029 | chain | part_vypolzen_hrebet ×5 | {+xalyava_nebo_done -acv_treplo} | reward_item=ammo_7.92x57_fmj, 2; reward_random=6,1 | tm_6072 | configs/misc/cycle_task.ltx:17140 |
| 072030 | chain | part_winger_liver ×5 | {+xalyava_nebo_done -acv_treplo} | reward_item=ammo_7.92x57_ap, 2; reward_random=5,1 | tm_6072 | configs/misc/cycle_task.ltx:17150 |
| 072031 | chain | part_carlic_hand ×5 | {+xalyava_nebo_done -acv_treplo} | reward_item=ammo_7.92x33_fmj, 2; reward_random=6,1 | tm_6072 | configs/misc/cycle_task.ltx:17160 |
| 072032 | chain | part_stinger_sting ×5 | {+xalyava_nebo_done -acv_treplo} | reward_item=ammo_7.92x33_ap, 2; reward_random=5,1 | tm_6072 | configs/misc/cycle_task.ltx:17170 |
| 072033 | chain | part_nosales_tongue ×5 | {+xalyava_nebo_done -acv_treplo} | reward_item=ammo_410_buck, 2, grenade_m61; reward_random=6,1 | tm_6072 | configs/misc/cycle_task.ltx:17180 |
| 072034 | chain | part_rotan_heart ×5 | {+xalyava_nebo_done -acv_treplo} | reward_item=ammo_12x70_buck, grenade_m61; reward_random=8,1 | tm_6072 | configs/misc/cycle_task.ltx:17190 |
| 072035 | chain | part_spider_gland ×5 | {+xalyava_nebo_done -acv_treplo} | reward_item=ammo_12x70_kart, grenade_f1_double; reward_random=8,1 | tm_6072 | configs/misc/cycle_task.ltx:17200 |
| 072036 | chain | part_zanoza_leg ×2 | {+xalyava_nebo_done -acv_treplo} | reward_item=ammo_zhekan_izomorf, grenade_napalm | tm_6072 | configs/misc/cycle_task.ltx:17210 |
| 072037 | chain | part_plague_hand ×2 | {+xalyava_nebo_done -acv_treplo} | reward_item=ammo_408, ammo_8.6x70_ap, grenade_sg | tm_6072 | configs/misc/cycle_task.ltx:17219 |
| 072038 | chain | part_bear_paw ×2 | {+xalyava_nebo_done -acv_treplo} | reward_item=grenade_7643b, ammo_410_dart, 2 | tm_6072 | configs/misc/cycle_task.ltx:17228 |
| 072039 | chain | part_raptor_kogot ×2 | {+xalyava_nebo_done -acv_treplo} | reward_item=ammo_17x83, ammo_12.7x108 | tm_6072 | configs/misc/cycle_task.ltx:17237 |
| 072040 | chain | part_digitis_biblio ×2 | {+xalyava_nebo_done -acv_treplo} | reward_item=ammo_balon | tm_6072 | configs/misc/cycle_task.ltx:17246 |
| 072041 | chain | part_biomassa_growth ×2 | {+xalyava_nebo_done -acv_treplo} | reward_item=ammo_410_buck, 3 | tm_6072 | configs/misc/cycle_task.ltx:17255 |
| 072042 | chain | bezoar ×2 | {+xalyava_nebo_done -acv_treplo} | reward_item=ammo_12.7x55_ap, grenade_napalm, 2 | tm_6072 | configs/misc/cycle_task.ltx:17264 |
| 072043 | chain | part_deathclaw_antler ×2 | {+xalyava_nebo_done -acv_treplo} | reward_item=nebo_exo_outfit, wpn_oc4, wpn_benelli_m3_tactik, ammo_zhekan_izomorf, 5; reward_money=25000; reward_info=acv_zoolog | tm_6072 | configs/misc/cycle_task.ltx:17273 |

## Вендор 073: story 734

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 073000 | artefact | af_babka_2 ×– | {+mil_fblockpost_quest_complete} | reward_item=ammo_8.6x70_jsp, 2 | tm_4073 | configs/misc/cycle_task.ltx:17288 |
| 073001 | artefact | af_kol_1 ×– | {+mil_fblockpost_quest_complete} | reward_item=wpn_addon_sil_57; reward_random=2,1,4,1 | tm_4073 | configs/misc/cycle_task.ltx:17294 |
| 073002 | artefact | af_babka_3 ×– | {+mil_fblockpost_quest_complete} | reward_item=ammo_12x70_buck, 2; reward_treasure=true | tm_4073 | configs/misc/cycle_task.ltx:17301 |
| 073003 | artefact | af_kol_3 ×– | {+mil_fblockpost_quest_complete} | reward_item=ammo_12.7x108, arc_art_box_basic; reward_treasure=true | tm_4073 | configs/misc/cycle_task.ltx:17309 |
| 073004 | artefact | af_kol_4 ×– | {+mil_fblockpost_quest_complete} | reward_item=drug_booster, ammo_408, 2; reward_treasure=true | tm_4073 | configs/misc/cycle_task.ltx:17317 |
| 073005 | artefact | af_babka_4 ×– | {+mil_fblockpost_quest_complete} | reward_item=acumm; reward_treasure=true | tm_4073 | configs/misc/cycle_task.ltx:17325 |
| 073006 | find_item | nebo_scientific_outfit ×– | {+ginek_vlip_done} | reward_item=wpn_hk417_sk1, kolba_pustay | tm_5073 | configs/misc/cycle_task.ltx:17333 |
| 073007 | find_item | wpn_addon_scope_m3 ×– | {+mil_fblockpost_quest_complete} | reward_random=2,2 | tm_5073 | configs/misc/cycle_task.ltx:17340 |
| 073008 | find_item | ammo_12x76_zhekan ×4 | {+mil_fblockpost_quest_complete} | reward_item=ammo_7.62x51_box | tm_5073 | configs/misc/cycle_task.ltx:17346 |
| 073009 | find_item | wpn_gauss ×– | {+mil_fblockpost_quest_complete} | reward_item=wpn_shmel, ammo_12x70_kart, 2 | tm_5073 | configs/misc/cycle_task.ltx:17353 |
| 073010 | find_item | wpn_usas12 ×– | {+mil_fblockpost_quest_complete} | reward_item=part_krovosos_red_jaw; reward_random=2,1,4,1 | tm_5073 | configs/misc/cycle_task.ltx:17360 |
| 073011 | monster_part | part_carlic_hand ×3 | {+mil_fblockpost_quest_complete} | reward_random=2,2 | tm_3073 | configs/misc/cycle_task.ltx:17368 |
| 073012 | monster_part | part_face_tushkano ×5 | {+mil_fblockpost_quest_complete} | reward_random=1,2 | tm_3073 | configs/misc/cycle_task.ltx:17375 |
| 073013 | monster_part | part_rotan_heart ×3 | {+mil_fblockpost_quest_complete} | reward_random=1,1,6,1 | tm_3073 | configs/misc/cycle_task.ltx:17382 |
| 073014 | monster_part | part_tarakan_strong ×5 | {+mil_fblockpost_quest_complete} | reward_random=1,2 | tm_3073 | configs/misc/cycle_task.ltx:17390 |
| 073015 | monster_part | part_raptor_kogot ×– | {+mil_fblockpost_quest_complete} | reward_item=ammo_12x70_buck, ammo_8.6x70_ap | tm_3073 | configs/misc/cycle_task.ltx:17398 |
| 073016 | monster_part | part_snork_leg ×5 | {+mil_fblockpost_quest_complete} | reward_treasure=true | tm_3073 | configs/misc/cycle_task.ltx:17405 |
| 073017 | monster_part | bezoar ×5 | {+sar_monolith_destroy} | reward_item=arhara_tele | tm_3073 | configs/misc/cycle_task.ltx:17413 |
| 073018 | chain | wpn_l85 ×2 | {+sidor_chip} | reward_item=ammo_9x19_7h21, ammo_5.45x39_ap, 2; reward_money=5000 | tm_6073 | configs/misc/cycle_task.ltx:17421 |
| 073019 | chain | wpn_sig550 ×2 | {+sidor_chip} | reward_item=ammo_9x21_10, ammo_5.45x39_ap, 2; reward_money=5000 | tm_6073 | configs/misc/cycle_task.ltx:17432 |
| 073020 | chain | wpn_m4a1 ×2 | {+sidor_chip} | reward_item=ammo_7.62x54_7h1, ammo_9x21_10, 2; reward_money=5000 | tm_6073 | configs/misc/cycle_task.ltx:17443 |
| 073021 | chain | wpn_m16a2_sk1 ×2 | {+sidor_chip} | reward_item=ammo_7.62x54_7h1, ammo_9x21_10, 3; reward_money=5000 | tm_6073 | configs/misc/cycle_task.ltx:17454 |
| 073022 | chain | wpn_sbr ×2 | {+sidor_chip} | reward_item=ammo_7.62x39_k, ammo_9x21_11, 3; reward_money=5000 | tm_6073 | configs/misc/cycle_task.ltx:17465 |
| 073023 | chain | wpn_tavor ×2 | {+sidor_chip} | reward_item=ammo_7.62x54_7h14, ammo_7.62x39_ap, 2; reward_money=5000 | tm_6073 | configs/misc/cycle_task.ltx:17476 |
| 073024 | chain | wpn_famas_p3_sk1 ×2 | {+sidor_chip} | reward_item=ammo_5.45x39_izomorf, ammo_7.62x39_k; reward_money=5000 | tm_6073 | configs/misc/cycle_task.ltx:17487 |
| 073025 | chain | wpn_m4_a3 ×2 | {+sidor_chip} | reward_item=ammo_9x39_sp5, ammo_7.62x39_k, 2; reward_money=6000 | tm_6073 | configs/misc/cycle_task.ltx:17498 |
| 073026 | chain | wpn_sg552_sk1 ×2 | {+sidor_chip} | reward_item=ammo_9x39_ap, 3; reward_money=6000 | tm_6073 | configs/misc/cycle_task.ltx:17509 |
| 073027 | chain | wpn_aug ×2 | {+sidor_chip} | reward_item=ammo_7.62x54_ap, ammo_7.62x39_k, 3; reward_money=6000 | tm_6073 | configs/misc/cycle_task.ltx:17520 |
| 073028 | chain | wpn_lr300 ×2 | {+sidor_chip} | reward_item=ammo_7.62x54_ap, 3; reward_money=8000 | tm_6073 | configs/misc/cycle_task.ltx:17531 |
| 073029 | chain | wpn_sig_m1 ×2 | {+sidor_chip} | reward_item=ammo_7.62x51_box; reward_money=5000 | tm_6073 | configs/misc/cycle_task.ltx:17542 |
| 073030 | chain | wpn_acr ×– | {+sidor_chip} | reward_item=ammo_7.62x51_box; reward_money=5000 | tm_6073 | configs/misc/cycle_task.ltx:17553 |
| 073031 | chain | wpn_sig552camo ×– | {+sidor_chip} | reward_item=ammo_balon; reward_money=5000 | tm_6073 | configs/misc/cycle_task.ltx:17563 |
| 073032 | chain | wpn_m4 ×– | {+sidor_chip} | reward_item=ammo_og-7b, 3; reward_money=8500 | tm_6073 | configs/misc/cycle_task.ltx:17573 |
| 073033 | chain | wpn_cz805 ×– | {+sidor_chip} | reward_item=ammo_5.45x39_izomorf, 2; reward_money=8500 | tm_6073 | configs/misc/cycle_task.ltx:17583 |
| 073034 | chain | wpn_aek972 ×– | {+sidor_chip} | reward_item=ammo_9x39_izomorf, 2; reward_money=9000 | tm_6073 | configs/misc/cycle_task.ltx:17593 |
| 073035 | chain | wpn_lr300_m1 ×– | {+sidor_chip} | reward_item=ammo_7.62x54_izomorf, 2; reward_money=10000 | tm_6073 | configs/misc/cycle_task.ltx:17603 |
| 073036 | chain | wpn_addon_grenade_launcher_m203 ×20 | {+sidor_chip} | reward_item=ammo_og-7b, ammo_vog-25, 5; reward_money=3000 | tm_6073 | configs/misc/cycle_task.ltx:17613 |
| 073037 | chain | wpn_addon_grenade_launcher_ag36 ×10 | {+sidor_chip} | reward_item=ammo_og-7b, ammo_vog-25p, 3; reward_money=3000 | tm_6073 | configs/misc/cycle_task.ltx:17623 |
| 073038 | chain | ammo_5.56x45_gd ×30 | {+sidor_chip} | reward_item=ammo_7.62x54r, 3; reward_money=10000 | tm_6073 | configs/misc/cycle_task.ltx:17633 |
| 073039 | chain | ammo_m209 ×50 | {+sidor_chip} | reward_item=ammo_12.7x108r; reward_money=10000 | tm_6073 | configs/misc/cycle_task.ltx:17643 |
| 073040 | chain | wpn_m16a2 ×– | {+sidor_chip} | reward_item=cube_chip, arhara_obman57, af_shipovnik, wpn_kac_pdw; reward_info=acv_hireling | tm_6073 | configs/misc/cycle_task.ltx:17653 |

## Вендор 074: story 19802

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 074000 | artefact | caps_mosquito_bald ×– | {+agroprom_military_case_done} | reward_item=ammo_7.92x57_ap, ammo_gauss, 2 | tm_4074 | configs/misc/cycle_task.ltx:17667 |
| 074001 | artefact | af_caterpillar ×– | {+agroprom_military_case_done} | reward_item=part_deathclaw_antler; reward_treasure=true | tm_4074 | configs/misc/cycle_task.ltx:17674 |
| 074002 | monster_part | part_tail_cat ×5 | {+agroprom_military_case_done} | reward_item=ammo_kumul_82, 2; reward_random=3,1 | tm_3074 | configs/misc/cycle_task.ltx:17682 |
| 074003 | monster_part | part_psevdodog_tail ×5 | {+agroprom_military_case_done} | reward_item=vodka, art_acumm; reward_random=8,2 | tm_3074 | configs/misc/cycle_task.ltx:17691 |
| 074004 | monster_part | part_bear_paw ×2 | {+agroprom_military_case_done} | reward_item=wpn_knif3 | tm_3074 | configs/misc/cycle_task.ltx:17700 |
| 074005 | monster_part | part_zanoza_leg ×3 | {+agroprom_military_case_done} | reward_item=wpn_mg42 | tm_3074 | configs/misc/cycle_task.ltx:17709 |
| 074006 | find_item | flaska ×10 | {+agroprom_military_case_done} | reward_random=8,2 | tm_5074 | configs/misc/cycle_task.ltx:17718 |
| 074007 | find_item | sandwich ×10 | {+agroprom_military_case_done} | reward_random=1,2 | tm_5074 | configs/misc/cycle_task.ltx:17726 |
| 074008 | find_item | wpn_wincheaster1300 ×– | {+agroprom_military_case_done} | reward_item=bomba_big, ammo_12x70_kart, 2 | tm_5074 | configs/misc/cycle_task.ltx:17734 |
| 074009 | find_item | wpn_vepr ×– | {+agroprom_military_case_done} | reward_item=ammo_zhekan_izomorf, 2, grenade_fb, 2 | tm_5074 | configs/misc/cycle_task.ltx:17743 |
| 074010 | chain | wpn_bm16 ×– | {+agroprom_military_case_done -acv_treplo} | reward_item=grenade_napalm | tm_6074 | configs/misc/cycle_task.ltx:17751 |
| 074011 | chain | wpn_toz34_short ×– | {+agroprom_military_case_done -acv_treplo} | reward_item=grenade_7643b | tm_6074 | configs/misc/cycle_task.ltx:17761 |
| 074012 | chain | wpn_win101_obrez ×– | {+agroprom_military_case_done -acv_treplo} | reward_item=grenade_he | tm_6074 | configs/misc/cycle_task.ltx:17771 |
| 074013 | chain | wpn_toz66 ×– | {+agroprom_military_case_done -acv_treplo} | reward_item=grenade_sg | tm_6074 | configs/misc/cycle_task.ltx:17781 |
| 074014 | chain | wpn_toz34 ×– | {+agroprom_military_case_done -acv_treplo} | reward_item=grenade_fb | tm_6074 | configs/misc/cycle_task.ltx:17791 |
| 074015 | chain | wpn_bm16_full ×– | {+agroprom_military_case_done -acv_treplo} | reward_item=grenade_fb, grenade_napalm | tm_6074 | configs/misc/cycle_task.ltx:17801 |
| 074016 | chain | wpn_win101 ×– | {+agroprom_military_case_done -acv_treplo} | reward_item=grenade_fb, grenade_sg | tm_6074 | configs/misc/cycle_task.ltx:17811 |
| 074017 | chain | wpn_bm16_m1 ×– | {+agroprom_military_case_done -acv_treplo} | reward_item=wpn_elf, af_electro_crystal_thorn, morphin, wpn_kedr; reward_info=acv_doublet | tm_6074 | configs/misc/cycle_task.ltx:17821 |

## Вендор 075: story 9501

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 075000 | artefact | af_rusty_thorn ×– | {+sak_repair_box_done} | reward_item=medkit_army, ammo_410_buck | tm_4075 | configs/misc/cycle_task.ltx:17836 |
| 075001 | artefact | af_cristall_flower ×– | {+sak_repair_box_done} | reward_item=treasure_item | tm_4075 | configs/misc/cycle_task.ltx:17842 |
| 075002 | artefact | af_blood ×– | {+sak_repair_box_done} | reward_item=detonator, 2 | tm_4075 | configs/misc/cycle_task.ltx:17848 |
| 075003 | artefact | af_pudd_2 ×– | {+sak_repair_box_done} | reward_item=ammo_8.6x70_jsp; reward_random=7,1 | tm_4075 | configs/misc/cycle_task.ltx:17854 |
| 075004 | artefact | af_dummy_pellicle_red ×– | {+sak_repair_box_done} | reward_item=ammo_12x70_kart, 2; reward_random=6,1 | tm_4075 | configs/misc/cycle_task.ltx:17862 |
| 075005 | artefact | af_fuzz_kolobok ×– | {+sak_repair_box_done} | reward_treasure=true | tm_4075 | configs/misc/cycle_task.ltx:17870 |
| 075006 | artefact | af_electro_crystal_thorn ×– | {+sak_repair_box_done} | reward_item=killer_green_exoskeleton | tm_4075 | configs/misc/cycle_task.ltx:17877 |
| 075007 | artefact | af_arhara_globus ×– | {+gold_art_done} | reward_item=matras; reward_random=4,1,7,1 | tm_4075 | configs/misc/cycle_task.ltx:17884 |
| 075008 | find_item | wpn_vitjaz ×– | {+sak_repair_box_done} | reward_item=af_night_star | tm_5075 | configs/misc/cycle_task.ltx:17892 |
| 075009 | find_item | dolg_heavy_outfit ×– | {+sak_repair_box_done} | reward_item=wpn_benelli_m3; reward_random=7,1 | tm_5075 | configs/misc/cycle_task.ltx:17899 |
| 075010 | find_item | bomba ×2 | {+sak_repair_box_done} | reward_random=3,1 | tm_5075 | configs/misc/cycle_task.ltx:17906 |
| 075011 | find_item | ammo_5.56x45_ss190 ×3 | {+sak_repair_box_done} | reward_item=ammo_12x70_kart, 3 | tm_5075 | configs/misc/cycle_task.ltx:17913 |
| 075012 | find_item | ammo_5.45x39_fmj ×3 | {+sak_repair_box_done} | reward_item=ammo_12x70_buck, 3 | tm_5075 | configs/misc/cycle_task.ltx:17921 |
| 075013 | find_item | sweetness ×10 | {+sak_repair_box_done} | reward_item=ammo_7.62x54_7h14 | tm_5075 | configs/misc/cycle_task.ltx:17929 |
| 075014 | kill_stalker | stalker_bandit_15 ×– | {+sak_repair_box_done} | reward_item=ammo_igl; reward_random=1,2 | tm_2075 | configs/misc/cycle_task.ltx:17937 |
| 075015 | kill_stalker | labirint_monolit_respawn_3 ×– | {+sak_repair_box_done} | reward_random=2,1,3,1 | tm_2075 | configs/misc/cycle_task.ltx:17944 |
| 075016 | kill_stalker | pri_monolith_respawn_1 ×– | {+sak_repair_box_done} | reward_random=2,1,4,1 | tm_2075 | configs/misc/cycle_task.ltx:17950 |
| 075017 | kill_stalker | lost_village_bandit_respawn_3 ×– | {+sak_repair_box_done} | reward_item=ammo_23x76_shrap | tm_2075 | configs/misc/cycle_task.ltx:17956 |
| 075018 | kill_stalker | esc_sniper4 ×– | {+sak_repair_box_done} | reward_item=ammo_5.45x39_izomorf; reward_random=5,1,6,1 | tm_2075 | configs/misc/cycle_task.ltx:17963 |
| 075019 | kill_stalker | land_arhara_sniper_respawn_1 ×– | {+sak_repair_box_done} | reward_item=ammo_12.7x108r | tm_2075 | configs/misc/cycle_task.ltx:17971 |
| 075020 | eliminate_lager | rad_snork2 ×– | {+sak_repair_box_done} | reward_random=1,2 | tm_0075 | configs/misc/cycle_task.ltx:17978 |
| 075021 | eliminate_lager | bun2_tushkano_lair ×– | {+sak_repair_box_done} | reward_item=fosfor_light, ammo_12x70_buck, 2 | tm_0075 | configs/misc/cycle_task.ltx:17985 |
| 075022 | eliminate_lager | rad_zombied1 ×– | {+sak_repair_box_done} | reward_random=1,2 | tm_0075 | configs/misc/cycle_task.ltx:17992 |
| 075023 | eliminate_lager | bun_krovosos_nest ×– | {+sak_repair_box_done} | reward_random=2,2,6,1 | tm_0075 | configs/misc/cycle_task.ltx:18000 |
| 075024 | eliminate_lager | rad_zombied2 ×– | {+sak_repair_box_done} | reward_random=4,1,8,1 | tm_0075 | configs/misc/cycle_task.ltx:18008 |
| 075025 | eliminate_lager | forg_cat ×– | {+lukash_ugroza_done} | reward_item=military_outfit; reward_random=1,2,5,1 | tm_0075 | configs/misc/cycle_task.ltx:18016 |
| 075026 | monster_part | part_tarakan ×5 | {+sak_repair_box_done} | reward_item=ammo_12x70_buck, 2 | tm_3075 | configs/misc/cycle_task.ltx:18025 |
| 075027 | monster_part | part_psevdodog_tail ×3 | {+sak_repair_box_done} | reward_random=2,1,8,1 | tm_3075 | configs/misc/cycle_task.ltx:18032 |
| 075028 | monster_part | part_poltergeist_glas ×3 | {+sak_repair_box_done} | reward_item=medkit_army, 2; reward_random=2,1 | tm_3075 | configs/misc/cycle_task.ltx:18039 |
| 075029 | monster_part | part_fracture_hand ×3 | {+sak_repair_box_done} | reward_random=2,2 | tm_3075 | configs/misc/cycle_task.ltx:18048 |
| 075030 | monster_part | part_hand_kontroler ×3 | {+sak_repair_box_done} | reward_item=caps_ice; reward_random=1,2 | tm_3075 | configs/misc/cycle_task.ltx:18056 |
| 075031 | monster_part | part_burer_red_hand ×– | {+sak_repair_box_done} | reward_item=monolit_scientific_outfit; reward_random=7,1 | tm_3075 | configs/misc/cycle_task.ltx:18065 |
| 075032 | chain | wpn_win101_obrez ×5 | {+sak_repair_box_done -acv_treplo} | reward_item=af_vyvert, 2; reward_money=3000 | tm_6075 | configs/misc/cycle_task.ltx:18073 |
| 075033 | chain | wpn_usp ×5 | {+sak_repair_box_done -acv_treplo} | reward_item=af_blood, 2; reward_money=4000 | tm_6075 | configs/misc/cycle_task.ltx:18084 |
| 075034 | chain | wpn_mp7a3 ×4 | {+sak_repair_box_done -acv_treplo} | reward_item=af_mincer_meat; reward_money=4500 | tm_6075 | configs/misc/cycle_task.ltx:18095 |
| 075035 | chain | wpn_aks47 ×3 | {+sak_repair_box_done -acv_treplo} | reward_item=af_electra_sparkler; reward_money=5000 | tm_6075 | configs/misc/cycle_task.ltx:18106 |
| 075036 | chain | wpn_tavor ×3 | {+sak_repair_box_done -acv_treplo} | reward_item=af_electra_flash; reward_money=5000 | tm_6075 | configs/misc/cycle_task.ltx:18117 |
| 075037 | chain | wpn_xm8_para_sk2 ×3 | {+sak_repair_box_done -acv_treplo} | reward_item=af_ameba_mica; reward_money=5000 | tm_6075 | configs/misc/cycle_task.ltx:18128 |
| 075038 | chain | wpn_pkm ×3 | {+sak_repair_box_done -acv_treplo} | reward_item=af_night_star; reward_money=5000 | tm_6075 | configs/misc/cycle_task.ltx:18139 |
| 075039 | chain | wpn_aek971 ×3 | {+sak_repair_box_done -acv_treplo} | reward_item=af_cristall; reward_money=5000 | tm_6075 | configs/misc/cycle_task.ltx:18150 |
| 075040 | chain | wpn_p90 ×3 | {+sak_repair_box_done -acv_treplo} | reward_item=af_electra_moonlight; reward_money=5000 | tm_6075 | configs/misc/cycle_task.ltx:18161 |
| 075041 | chain | wpn_m16a2_sk12 ×3 | {+sak_repair_box_done -acv_treplo} | reward_item=af_gold_fish; reward_money=5000 | tm_6075 | configs/misc/cycle_task.ltx:18172 |
| 075042 | chain | wpn_galil ×3 | {+sak_repair_box_done -acv_treplo} | reward_item=af_dummy_glassbeads; reward_money=5000 | tm_6075 | configs/misc/cycle_task.ltx:18183 |
| 075043 | chain | wpn_sg552_sk1 ×3 | {+sak_repair_box_done -acv_treplo} | reward_item=af_rusty_kristall; reward_money=5000 | tm_6075 | configs/misc/cycle_task.ltx:18194 |
| 075044 | chain | wpn_saiga12c ×3 | {+sak_repair_box_done -acv_treplo} | reward_item=af_dummy_dummy; reward_money=5000 | tm_6075 | configs/misc/cycle_task.ltx:18205 |
| 075045 | chain | wpn_protecta ×3 | {+sak_repair_box_done -acv_treplo} | reward_item=af_rusty_sea-urchin; reward_money=5000 | tm_6075 | configs/misc/cycle_task.ltx:18216 |
| 075046 | chain | wpn_mp27 ×3 | {+sak_repair_box_done -acv_treplo} | reward_item=af_gravi, 2; reward_money=5000 | tm_6075 | configs/misc/cycle_task.ltx:18227 |
| 075047 | chain | wpn_ak108 ×3 | {+sak_repair_box_done -acv_treplo} | reward_item=af_dummy_spring; reward_money=5000 | tm_6075 | configs/misc/cycle_task.ltx:18238 |
| 075048 | chain | wpn_rpd44 ×3 | {+sak_repair_box_done -acv_treplo} | reward_item=af_soul; reward_money=5000 | tm_6075 | configs/misc/cycle_task.ltx:18249 |
| 075049 | chain | wpn_m60 ×2 | {+sak_repair_box_done -acv_treplo} | reward_item=af_armor_1; reward_money=5000 | tm_6075 | configs/misc/cycle_task.ltx:18260 |
| 075050 | chain | wpn_sl8 ×2 | {+sak_repair_box_done -acv_treplo} | reward_item=af_kol_1; reward_money=4000 | tm_6075 | configs/misc/cycle_task.ltx:18271 |
| 075051 | chain | wpn_sig_m1 ×2 | {+sak_repair_box_done -acv_treplo} | reward_item=af_pudd_1; reward_money=4000 | tm_6075 | configs/misc/cycle_task.ltx:18282 |
| 075052 | chain | wpn_svu ×2 | {+sak_repair_box_done -acv_treplo} | reward_item=af_babka_1; reward_money=4000 | tm_6075 | configs/misc/cycle_task.ltx:18293 |
| 075053 | chain | wpn_ump45 ×2 | {+sak_repair_box_done -acv_treplo} | reward_item=af_cry_1; reward_money=4000 | tm_6075 | configs/misc/cycle_task.ltx:18304 |
| 075054 | chain | wpn_vint14 ×– | {+sak_repair_box_done -acv_treplo} | reward_item=af_spirit_1; reward_money=3000 | tm_6075 | configs/misc/cycle_task.ltx:18315 |
| 075055 | chain | wpn_hk417_sk1 ×– | {+sak_repair_box_done -acv_treplo} | reward_item=af_dik_1; reward_money=4000 | tm_6075 | configs/misc/cycle_task.ltx:18325 |
| 075056 | chain | wpn_vihlop ×– | {+sak_repair_box_done -acv_treplo} | reward_item=wpn_awm_f; reward_info=acv_stalevar | tm_6075 | configs/misc/cycle_task.ltx:18335 |

## Вендор 076: story 30180

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 076000 | monster_part | part_biomassa_growth ×5 | – | reward_item=wpn_valor_blade | tm_3076 | configs/misc/cycle_task.ltx:18349 |
| 076001 | monster_part | part_burer_red_hand ×5 | – | reward_item=wpn_knifesurv | tm_3076 | configs/misc/cycle_task.ltx:18356 |
| 076002 | monster_part | part_krovosos_red_jaw ×5 | – | reward_item=wpn_bush_tactik | tm_3076 | configs/misc/cycle_task.ltx:18363 |
| 076003 | monster_part | part_parazit ×5 | – | reward_item=wpn_sw_hrt | tm_3076 | configs/misc/cycle_task.ltx:18370 |
| 076004 | monster_part | spleen_rat_plague ×5 | – | reward_item=wpn_sw_bayonet | tm_3076 | configs/misc/cycle_task.ltx:18377 |
| 076005 | monster_part | part_zanoza_leg ×5 | – | reward_item=wpn_kabar | tm_3076 | configs/misc/cycle_task.ltx:18384 |
| 076006 | monster_part | mozg ×5 | – | reward_item=wpn_shashka | tm_3076 | configs/misc/cycle_task.ltx:18391 |
| 076007 | monster_part | part_digitis_biblio ×5 | – | reward_item=wpn_knife_n | tm_3076 | configs/misc/cycle_task.ltx:18398 |
| 076008 | monster_part | part_gnomius ×5 | – | reward_item=wpn_bat_b | tm_3076 | configs/misc/cycle_task.ltx:18405 |
| 076009 | monster_part | part_bear_paw ×5 | – | reward_item=wpn_bat_a | tm_3076 | configs/misc/cycle_task.ltx:18412 |
| 076010 | monster_part | bezoar ×5 | – | reward_item=wpn_knif2 | tm_3076 | configs/misc/cycle_task.ltx:18419 |
| 076011 | artefact | af_electro_crystal_thorn ×2 | – | reward_item=wpn_knife_ghost | tm_4076 | configs/misc/cycle_task.ltx:18426 |
| 076012 | artefact | af_arhara_globus ×3 | – | reward_item=wpn_trench | tm_4076 | configs/misc/cycle_task.ltx:18433 |

## Вендор 077: story 7

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 077000 | artefact | af_drops ×– | {+tolik_robbed_done} | reward_item=ammo_7.62x25_ps | tm_4077 | configs/misc/cycle_task.ltx:18444 |
| 077001 | artefact | caps_electra ×– | {+tolik_robbed_done} | reward_item=ammo_og-7b; reward_random=1,1,6,1 | tm_4077 | configs/misc/cycle_task.ltx:18450 |
| 077002 | find_item | flaska ×10 | {+tolik_robbed_done} | reward_random=8,2 | tm_5077 | configs/misc/cycle_task.ltx:18458 |
| 077003 | find_item | army_counter ×– | {+tolik_robbed_done} | reward_random=1,1 | tm_5077 | configs/misc/cycle_task.ltx:18465 |
| 077004 | find_item | repair_item_weapon ×2 | {+tolik_robbed_done} | reward_item=af_medusa | tm_5077 | configs/misc/cycle_task.ltx:18471 |
| 077005 | find_item | medkit_scientic ×2 | {+tolik_robbed_done} | reward_random=3,1 | tm_5077 | configs/misc/cycle_task.ltx:18479 |
| 077006 | find_item | amk_metka ×3 | {+tolik_robbed_done} | reward_random=1,1,8,1 | tm_5077 | configs/misc/cycle_task.ltx:18487 |
| 077007 | find_item | wpn_m16a2_sk1 ×– | {+tolik_robbed_done} | reward_random=1,2; reward_money=5000 | tm_5077 | configs/misc/cycle_task.ltx:18495 |
| 077008 | find_item | wpn_bizon1 ×– | {+tolik_robbed_done} | reward_treasure=true | tm_5077 | configs/misc/cycle_task.ltx:18503 |
| 077009 | find_item | wpn_shmel ×– | {+tolik_robbed_done} | reward_item=af_simbion | tm_5077 | configs/misc/cycle_task.ltx:18511 |
| 077010 | eliminate_lager | esc_boar_most1 ×– | {+tolik_robbed_done} | reward_random=8,2 | tm_0077 | configs/misc/cycle_task.ltx:18519 |
| 077011 | eliminate_lager | burer_marsh ×– | {+dar_door3_free} | reward_item=vodka, drug_booster; reward_random=8,2 | tm_0077 | configs/misc/cycle_task.ltx:18526 |
| 077012 | eliminate_lager | cave_giganty_vnizu ×– | {+tolik_robbed_done} | reward_item=ammo_12x70_buck, 2; reward_random=2,1 | tm_0077 | configs/misc/cycle_task.ltx:18534 |
| 077013 | eliminate_lager | les_grizuny_sklon ×– | {+tolik_robbed_done} | reward_random=2,1,8,2 | tm_0077 | configs/misc/cycle_task.ltx:18542 |
| 077014 | eliminate_lager | darkscape_boars_4 ×– | {+val_actor_on_bandits_base} | reward_item=af_electra_moonlight | tm_0077 | configs/misc/cycle_task.ltx:18550 |
| 077015 | eliminate_lager | rosf_monstr11 ×– | {+atp_propusk_shurup_done} | reward_item=af_dummy_spring; reward_random=1,1,2,1 | tm_0077 | configs/misc/cycle_task.ltx:18558 |
| 077016 | eliminate_lager | pri_smart_monster_lair1 ×– | {+pri_stadium_scene_start} | reward_item=ammo_93x64_ap, ammo_8.6x70_jsp | tm_0077 | configs/misc/cycle_task.ltx:18567 |
| 077017 | monster_part | part_chimera_kogot ×2 | {+tolik_robbed_done} | reward_item=af_gravi | tm_3077 | configs/misc/cycle_task.ltx:18575 |
| 077018 | monster_part | part_dog_tail ×5 | {+tolik_robbed_done} | reward_item=wpn_addon_sil_762_p; reward_random=8,2 | tm_3077 | configs/misc/cycle_task.ltx:18582 |
| 077019 | chain | ammo_7.62x25_ps ×40 | {+bar_darklab_document_done -acv_treplo} | reward_item=af_armor_3; reward_random=3,2 | tm_6077 | configs/misc/cycle_task.ltx:18590 |
| 077020 | chain | ammo_9x18_pmm ×50 | {+bar_darklab_document_done -acv_treplo} | reward_item=af_babka_3; reward_random=4,3 | tm_6077 | configs/misc/cycle_task.ltx:18600 |
| 077021 | chain | ammo_9x19_pbp ×50 | {+bar_darklab_document_done -acv_treplo} | reward_item=af_cry_3; reward_random=4,3 | tm_6077 | configs/misc/cycle_task.ltx:18610 |
| 077022 | chain | ammo_11.43x23_hydro ×40 | {+bar_darklab_document_done -acv_treplo} | reward_item=af_spirit_3; reward_random=3,2 | tm_6077 | configs/misc/cycle_task.ltx:18620 |
| 077023 | chain | ammo_5.7x28_ss190 ×20 | {+bar_darklab_document_done -acv_treplo} | reward_item=af_kol_3; reward_random=3,2 | tm_6077 | configs/misc/cycle_task.ltx:18630 |
| 077024 | chain | ammo_40sw_ap ×25 | {+bar_darklab_document_done -acv_treplo} | reward_item=af_pudd_3; reward_random=4,3 | tm_6077 | configs/misc/cycle_task.ltx:18640 |
| 077025 | chain | ammo_9x21_10 ×25 | {+bar_darklab_document_done -acv_treplo} | reward_item=af_dik_3; reward_random=4,3 | tm_6077 | configs/misc/cycle_task.ltx:18650 |
| 077026 | chain | ammo_357_ap_mag ×20 | {+bar_darklab_document_done -acv_treplo} | reward_item=af_simbion; reward_random=4,3 | tm_6077 | configs/misc/cycle_task.ltx:18660 |
| 077027 | chain | ammo_44mag_ap ×20 | {+bar_darklab_document_done -acv_treplo} | reward_item=af_babka_4; reward_random=3,2,4,1 | tm_6077 | configs/misc/cycle_task.ltx:18670 |
| 077028 | chain | ammo_10x25_hp ×20 | {+bar_darklab_document_done -acv_treplo} | reward_item=af_pudd_4; reward_random=3,2,4,1 | tm_6077 | configs/misc/cycle_task.ltx:18680 |
| 077029 | chain | ammo_9x19_7h21 ×10 | {+bar_darklab_document_done -acv_treplo} | reward_item=af_caterpillar; reward_random=3,2 | tm_6077 | configs/misc/cycle_task.ltx:18690 |
| 077030 | chain | ammo_50ae_hp ×15 | {+bar_darklab_document_done -acv_treplo} | reward_item=af_dik_4; reward_random=3,2 | tm_6077 | configs/misc/cycle_task.ltx:18700 |
| 077031 | chain | ammo_500 ×10 | {+bar_darklab_document_done -acv_treplo} | reward_item=wpn_usas12_m1, af_goldgravi, mutant_bibliotekar_cocoon, mutant_deathclaw_cocoon, det_artefact_indy; reward_info=acv_piston | tm_6077 | configs/misc/cycle_task.ltx:18710 |

## Вендор 078: story 22

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 078000 | eliminate_lager | esc_boars_dogs ×– | {+escape_lager_complete} | reward_random=1,1,8,1 | tm_0078 | configs/misc/cycle_task.ltx:18724 |
| 078001 | eliminate_lager | gar_smart_bandit_large_lager ×– | {+escape_lager_complete} | reward_item=af_electra_flash, suvorotka; reward_random=1,2 | tm_0078 | configs/misc/cycle_task.ltx:18731 |
| 078002 | eliminate_lager | esc2_dogs_zamost2 ×– | {+escape_lager_complete} | reward_item=af_drops; reward_random=1,1 | tm_0078 | configs/misc/cycle_task.ltx:18738 |
| 078003 | eliminate_lager | darkscape_flesh_1 ×– | {+val_actor_on_bandits_base} | reward_item=grenade_napalm; reward_random=1,2 | tm_0078 | configs/misc/cycle_task.ltx:18746 |
| 078004 | eliminate_lager | rosf_venthouse_killer ×– | {+atp_propusk_shurup_done} | reward_item=af_gold_fish; reward_random=2,1,6,1 | tm_0078 | configs/misc/cycle_task.ltx:18755 |
| 078005 | eliminate_lager | aes2_kran_bloodsucker ×– | {+sar_monolith_destroy} | reward_item=money_euro, af_dik_4; reward_random=3,1 | tm_0078 | configs/misc/cycle_task.ltx:18763 |
| 078006 | defend_lager | esc_stalker_camp ×– | {+escape_fox_heal} | reward_item=af_rusty_sea-urchin | tm_1078 | configs/misc/cycle_task.ltx:18772 |
| 078007 | kill_stalker | ros_bandit_respawn_4 ×– | {+yan_kill_brain_done} | reward_item=af_rusty_kristall; reward_random=2,1 | tm_2078 | configs/misc/cycle_task.ltx:18779 |
| 078008 | kill_stalker | val_bandit_respawn_1 ×– | {+yan_kill_brain_done} | reward_item=af_buliz; reward_random=5,1,8,2 | tm_2078 | configs/misc/cycle_task.ltx:18786 |
| 078009 | kill_stalker | esc_sniper1 ×– | {+yan_kill_brain_done} | reward_item=af_cry_1 | tm_2078 | configs/misc/cycle_task.ltx:18793 |
| 078010 | kill_stalker | mil_killer_respawn_1 ×– | {+yan_kill_brain_done} | reward_item=ammo_12x70_kart; reward_random=6,1 | tm_2078 | configs/misc/cycle_task.ltx:18799 |
| 078011 | kill_stalker | yan_zombied_respawn_1 ×– | {+yan_kill_brain_done} | reward_random=5,1,8,2 | tm_2078 | configs/misc/cycle_task.ltx:18807 |
| 078012 | kill_stalker | ros_killer_respawn_1 ×– | {+yan_kill_brain_done} | reward_item=af_dummy_glassbeads | tm_2078 | configs/misc/cycle_task.ltx:18814 |
| 078013 | kill_stalker | bar_stalker_respawn_4 ×– | {+yan_kill_brain_done} | reward_item=money_euro; reward_random=2,1 | tm_2078 | configs/misc/cycle_task.ltx:18821 |
| 078014 | kill_stalker | esc_bandit_respawn_2 ×– | {+yan_kill_brain_done} | reward_item=vodka, repair_item_weapon; reward_random=1,1 | tm_2078 | configs/misc/cycle_task.ltx:18829 |
| 078015 | kill_stalker | girl_zombied ×– | {+val_actor_on_bandits_base} | reward_item=ammo_11.43x23_hydro, 2; reward_random=5,1 | tm_2078 | configs/misc/cycle_task.ltx:18837 |
| 078016 | find_item | stalker_outfit_v1 ×– | {+escape_lager_complete} | reward_random=1,2,5,1 | tm_5078 | configs/misc/cycle_task.ltx:18845 |
| 078017 | find_item | wpn_ak9 ×– | {+escape_lager_complete} | reward_random=2,2,7,1 | tm_5078 | configs/misc/cycle_task.ltx:18852 |
| 078018 | find_item | wpn_akms ×3 | {+escape_lager_complete} | reward_item=vodka, repair_item_outfit; reward_random=5,1 | tm_5078 | configs/misc/cycle_task.ltx:18859 |
| 078019 | find_item | wpn_mp5sd ×– | {+escape_lager_complete} | reward_random=2,2,6,1 | tm_5078 | configs/misc/cycle_task.ltx:18868 |
| 078020 | find_item | vorona_egg ×– | {+arhara_omlet_done} | reward_item=wpn_bm16_m1 | tm_5078 | configs/misc/cycle_task.ltx:18875 |
| 078021 | chain | outfit_soldier_m1 ×5 | {+fanat_minomet_done -acv_treplo} | reward_item=ammo_7.92x57_ap, 2; reward_random=4,2 | tm_6078 | configs/misc/cycle_task.ltx:18882 |
| 078022 | chain | specops_outfit ×4 | {+fanat_minomet_done -acv_treplo} | reward_item=ammo_7.62x54_7h14, 2; reward_random=4,2 | tm_6078 | configs/misc/cycle_task.ltx:18893 |
| 078023 | chain | military_outfit ×3 | {+fanat_minomet_done -acv_treplo} | reward_item=ammo_7.62x54_ap, 2; reward_random=3,1 | tm_6078 | configs/misc/cycle_task.ltx:18904 |
| 078024 | chain | militaryspec_outfit ×3 | {+fanat_minomet_done -acv_treplo} | reward_item=ammo_7.62x54r; reward_random=3,1 | tm_6078 | configs/misc/cycle_task.ltx:18915 |
| 078025 | chain | voen_exo_outfit ×2 | {+fanat_minomet_done -acv_treplo} | reward_item=ammo_7.62x54r, ammo_23x76_shrap, 2 | tm_6078 | configs/misc/cycle_task.ltx:18926 |
| 078026 | chain | exo_military_outfit ×2 | {+fanat_minomet_done -acv_treplo} | reward_item=ammo_12.7x108r, ammo_7.62x51box, 2; reward_random=3,1 | tm_6078 | configs/misc/cycle_task.ltx:18936 |
| 078027 | chain | outfit_lethalspeed_exo_m1 ×– | {+fanat_minomet_done -acv_treplo} | reward_item=ammo_12.7x108r, 2 | tm_6078 | configs/misc/cycle_task.ltx:18947 |
| 078028 | chain | outfit_lethalspeed_exo_m2 ×– | {+fanat_minomet_done -acv_treplo} | reward_item=wpn_hk416, af_kosi, repair_item_xo, wpn_gsh18_m1, arhara_obman55; reward_info=acv_soldafon | tm_6078 | configs/misc/cycle_task.ltx:18956 |

## Вендор 079: story 19803

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 079000 | chain | wpn_crowbar ×– | {+fima_mulo_nayti_done -acv_treplo} | reward_item=af_babka_4; reward_treasure=true | tm_6079 | configs/misc/cycle_task.ltx:18970 |
| 079001 | chain | wpn_kuvalda ×– | {+fima_mulo_nayti_done -acv_treplo} | reward_item=af_spirit_4, af_power_2; reward_treasure=true | tm_6079 | configs/misc/cycle_task.ltx:18980 |
| 079002 | chain | wpn_topor ×– | {+fima_mulo_nayti_done -acv_treplo} | reward_item=af_kol_4, af_power_1; reward_treasure=true | tm_6079 | configs/misc/cycle_task.ltx:18990 |
| 079003 | chain | wpn_hand_bat ×– | {+fima_mulo_nayti_done -acv_treplo} | reward_item=af_vyvert_green, af_dik_4; reward_treasure=true | tm_6079 | configs/misc/cycle_task.ltx:19000 |
| 079004 | chain | wpn_hand_ice ×– | {+fima_mulo_nayti_done -acv_treplo} | reward_item=af_medusa_green, af_pudd_4; reward_treasure=true | tm_6079 | configs/misc/cycle_task.ltx:19010 |
| 079005 | chain | wpn_hand_axe ×– | {+fima_mulo_nayti_done -acv_treplo} | reward_item=af_blood_green, af_babka_4; reward_treasure=true | tm_6079 | configs/misc/cycle_task.ltx:19020 |
| 079006 | chain | wpn_crowbar_m1 ×– | {+fima_mulo_nayti_done -acv_treplo} | reward_item=af_dummy_indilian, mozg, af_power; reward_treasure=true | tm_6079 | configs/misc/cycle_task.ltx:19030 |
| 079007 | chain | wpn_machete ×– | {+fima_mulo_nayti_done -acv_treplo} | reward_item=af_kaply, af_power_3; reward_treasure=true | tm_6079 | configs/misc/cycle_task.ltx:19040 |
| 079008 | chain | wpn_kukri ×– | {+fima_mulo_nayti_done -acv_treplo} | reward_item=af_oasis_heart, wpn_ognemet; reward_info=acv_annigilator | tm_6079 | configs/misc/cycle_task.ltx:19050 |

## Вендор 080: story 9619

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 080000 | monster_part | part_fang_wolf ×4 | {+freeman_eagle_done} | reward_item=caps_mincer | tm_3080 | configs/misc/cycle_task.ltx:19064 |
| 080001 | monster_part | part_poltergeist_glas ×4 | {+freeman_eagle_done} | reward_item=caps_gravi | tm_3080 | configs/misc/cycle_task.ltx:19071 |
| 080002 | find_item | snp_suriken2 ×– | {+snp_almaz_done} | reward_treasure=true | tm_5080 | configs/misc/cycle_task.ltx:19078 |
| 080003 | find_item | snp_suriken ×– | {+snp_almaz_done} | reward_treasure=true | tm_5080 | configs/misc/cycle_task.ltx:19086 |
| 080004 | find_item | wpn_sword ×– | {+snp_almaz_done} | reward_treasure=true | tm_5080 | configs/misc/cycle_task.ltx:19094 |
| 080005 | find_item | snp_shield ×– | {+snp_almaz_done} | reward_item=af_teleport; reward_treasure=true | tm_5080 | configs/misc/cycle_task.ltx:19102 |
| 080006 | artefact | af_dummy_battery ×– | {+freeman_eagle_done} | reward_item=grenade_sg, vodka, 2 | tm_4080 | configs/misc/cycle_task.ltx:19111 |
| 080007 | artefact | af_life_heart ×– | {+freeman_eagle_done} | reward_item=wpn_eagle_m1; reward_random=0,1; reward_treasure=true | tm_4080 | configs/misc/cycle_task.ltx:19117 |
| 080008 | artefact | af_caterpillar ×2 | {+freeman_eagle_done} | reward_item=wpn_sr_2 | tm_4080 | configs/misc/cycle_task.ltx:19125 |
| 080009 | artefact | af_armor_4 ×– | {+freeman_eagle_done} | reward_item=wpn_awm; reward_treasure=true | tm_4080 | configs/misc/cycle_task.ltx:19133 |
| 080010 | chain | wpn_colt_kc ×– | {+freeman_case_done -acv_treplo} | reward_random=2,1,4,1 | tm_6080 | configs/misc/cycle_task.ltx:19141 |
| 080011 | chain | wpn_colt_arm ×– | {+freeman_case_done -acv_treplo} | reward_random=2,1,4,1 | tm_6080 | configs/misc/cycle_task.ltx:19150 |
| 080012 | chain | wpn_usp ×– | {+freeman_case_done -acv_treplo} | reward_random=2,1,4,1 | tm_6080 | configs/misc/cycle_task.ltx:19159 |
| 080013 | chain | wpn_ump45 ×– | {+freeman_case_done -acv_treplo} | reward_random=2,1,4,1 | tm_6080 | configs/misc/cycle_task.ltx:19168 |
| 080014 | chain | wpn_kriss_super_v ×– | {+freeman_case_done -acv_treplo} | reward_random=2,1,4,1 | tm_6080 | configs/misc/cycle_task.ltx:19177 |
| 080015 | chain | wpn_glock21 ×– | {+freeman_case_done -acv_treplo} | reward_random=2,1,4,1 | tm_6080 | configs/misc/cycle_task.ltx:19186 |
| 080016 | chain | wpn_colt_col ×– | {+freeman_case_done -acv_treplo} | reward_random=3,1 | tm_6080 | configs/misc/cycle_task.ltx:19195 |
| 080017 | chain | wpn_fnp45tcl ×– | {+freeman_case_done -acv_treplo} | reward_random=3,1 | tm_6080 | configs/misc/cycle_task.ltx:19204 |
| 080018 | chain | wpn_sw1911ta ×– | {+freeman_case_done -acv_treplo} | reward_random=3,1 | tm_6080 | configs/misc/cycle_task.ltx:19213 |
| 080019 | chain | wpn_tt33_m2 ×– | {+freeman_case_done -acv_treplo} | reward_random=3,1 | tm_6080 | configs/misc/cycle_task.ltx:19222 |
| 080020 | chain | wpn_colt_m2 ×– | {+freeman_case_done -acv_treplo} | reward_item=wpn_crowbar_m1, af_teleport, ammo_500, 5; reward_info=acv_american | tm_6080 | configs/misc/cycle_task.ltx:19231 |

## Вендор 081: story 9512

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 081000 | artefact | af_rusty_sea-urchin ×– | {+gigant_red_done} | reward_random=1,1,2,1 | tm_4081 | configs/misc/cycle_task.ltx:19245 |
| 081001 | artefact | af_buliz ×3 | {+gigant_red_done} | reward_item=suvorotka; reward_random=8,1 | tm_4081 | configs/misc/cycle_task.ltx:19251 |
| 081002 | artefact | af_cristall ×– | {+gigant_red_done} | reward_random=0,1 | tm_4081 | configs/misc/cycle_task.ltx:19259 |
| 081003 | artefact | af_eye_voron ×– | {+gigant_red_done} | reward_treasure=true | tm_4081 | configs/misc/cycle_task.ltx:19266 |
| 081004 | find_item | ammo_12x76_dart ×3 | {+gigant_red_done} | reward_item=ammo_7.62x51_ap | tm_5081 | configs/misc/cycle_task.ltx:19273 |
| 081005 | find_item | wpn_protecta ×– | {+gigant_red_done} | reward_item=af_soul; reward_random=1,2 | tm_5081 | configs/misc/cycle_task.ltx:19280 |
| 081006 | find_item | wpn_rpk74_sk1 ×– | {+gigant_red_done} | reward_item=ammo_7.62x54_7h1; reward_random=7,1 | tm_5081 | configs/misc/cycle_task.ltx:19287 |
| 081007 | find_item | wpn_mossberg590 ×2 | {+gigant_red_done} | reward_item=ammo_12.7x55_fmj, part_tail_cat, 2; reward_random=5,1 | tm_5081 | configs/misc/cycle_task.ltx:19295 |
| 081008 | chain | wpn_mp40 ×– | {+gigant_red_done -acv_treplo} | reward_random=5,1,6,1 | tm_6081 | configs/misc/cycle_task.ltx:19305 |
| 081009 | chain | wpn_stg44 ×– | {+gigant_red_done -acv_treplo} | reward_random=1,1,6,1 | tm_6081 | configs/misc/cycle_task.ltx:19314 |
| 081010 | chain | wpn_mauser10 ×– | {+gigant_red_done -acv_treplo} | reward_random=3,1,6,1 | tm_6081 | configs/misc/cycle_task.ltx:19323 |
| 081011 | chain | wpn_k98 ×– | {+gigant_red_done -acv_treplo} | reward_random=2,1,3,1 | tm_6081 | configs/misc/cycle_task.ltx:19332 |
| 081012 | chain | wpn_ppsh41_sk2 ×– | {+gigant_red_done -acv_treplo} | reward_random=1,1,4,1 | tm_6081 | configs/misc/cycle_task.ltx:19341 |
| 081013 | chain | wpn_g43 ×– | {+gigant_red_done -acv_treplo} | reward_random=4,2,6,1 | tm_6081 | configs/misc/cycle_task.ltx:19350 |
| 081014 | chain | wpn_luger ×– | {+gigant_red_done -acv_treplo} | reward_random=2,1,3,1 | tm_6081 | configs/misc/cycle_task.ltx:19359 |
| 081015 | chain | wpn_p38 ×– | {+gigant_red_done -acv_treplo} | reward_random=4,2 | tm_6081 | configs/misc/cycle_task.ltx:19368 |
| 081016 | chain | wpn_mkb_42 ×– | {+gigant_red_done -acv_treplo} | reward_random=3,1,6,1 | tm_6081 | configs/misc/cycle_task.ltx:19377 |
| 081017 | chain | wpn_ko38 ×– | {+gigant_red_done -acv_treplo} | reward_random=2,1,5,2 | tm_6081 | configs/misc/cycle_task.ltx:19386 |
| 081018 | chain | wpn_m1891_30 ×– | {+gigant_red_done -acv_treplo} | reward_random=3,1,6,1 | tm_6081 | configs/misc/cycle_task.ltx:19395 |
| 081019 | chain | wpn_m1891_30_scope ×– | {+gigant_red_done -acv_treplo} | reward_random=4,2,6,1 | tm_6081 | configs/misc/cycle_task.ltx:19404 |
| 081020 | chain | wpn_svt40 ×– | {+gigant_red_done -acv_treplo} | reward_random=2,1,5,3 | tm_6081 | configs/misc/cycle_task.ltx:19413 |
| 081021 | chain | wpn_luger_kurtz ×– | {+gigant_red_done -acv_treplo} | reward_item=af_dummy_pellicle; reward_random=8,3 | tm_6081 | configs/misc/cycle_task.ltx:19422 |
| 081022 | chain | wpn_mg42 ×– | {+gigant_red_done -acv_treplo} | reward_item=exo_ecolog_outfit, wpn_kabar, wpn_hawk, af_kokon; reward_info=acv_archeolog | tm_6081 | configs/misc/cycle_task.ltx:19432 |

## Вендор 082: story 14090

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 082000 | artefact | af_mincer_meat ×– | {+shadowman_zver_done} | reward_random=2,1 | tm_4082 | configs/misc/cycle_task.ltx:19446 |
| 082001 | artefact | af_ameba_slime ×– | {+shadowman_zver_done} | reward_item=repair_item_outfit, repair_item_weapon | tm_4082 | configs/misc/cycle_task.ltx:19452 |
| 082002 | artefact | caps_zharka ×– | {+shadowman_zver_done} | reward_item=medkit_army, 2; reward_random=3,1 | tm_4082 | configs/misc/cycle_task.ltx:19458 |
| 082003 | artefact | af_babka_2 ×– | {+shadowman_zver_done} | reward_random=2,3 | tm_4082 | configs/misc/cycle_task.ltx:19465 |
| 082004 | artefact | af_dik_4 ×– | {+shadowman_zver_done} | reward_item=scientist_suit_white; reward_random=3,2 | tm_4082 | configs/misc/cycle_task.ltx:19472 |
| 082005 | artefact | af_power_3 ×– | {+shadowman_zver_done} | reward_item=exo_lastday_outfit | tm_4082 | configs/misc/cycle_task.ltx:19480 |
| 082006 | find_item | nv_bad ×– | {+shadowman_zver_done} | reward_item=ammo_12.7x108r, 2; reward_random=6,1 | tm_5082 | configs/misc/cycle_task.ltx:19487 |
| 082007 | find_item | bandage ×10 | {+shadowman_zver_done} | reward_random=1,1 | tm_5082 | configs/misc/cycle_task.ltx:19494 |
| 082008 | find_item | wpn_svd ×– | {+shadowman_zver_done} | reward_item=caps_mosquito_bald, ammo_408 | tm_5082 | configs/misc/cycle_task.ltx:19501 |
| 082009 | kill_stalker | mil_freedom_respawn_2 ×– | {+shadowman_zver_done} | reward_item=af_spirit_2 | tm_2082 | configs/misc/cycle_task.ltx:19508 |
| 082010 | kill_stalker | pri_arhara_naemnik3 ×– | {+shadowman_zver_done} | reward_item=af_pudd_2 | tm_2082 | configs/misc/cycle_task.ltx:19514 |
| 082011 | kill_stalker | rad_monolith_respawn_3 ×– | {+shadowman_zver_done} | reward_item=af_pudd_3 | tm_2082 | configs/misc/cycle_task.ltx:19520 |
| 082012 | eliminate_lager | bloodsucker_forest ×– | {+shadowman_zver_done} | reward_random=2,2 | tm_0082 | configs/misc/cycle_task.ltx:19526 |
| 082013 | eliminate_lager | pseudodog_forest ×– | {+shadowman_zver_done} | reward_random=2,1,5,2 | tm_0082 | configs/misc/cycle_task.ltx:19533 |
| 082014 | eliminate_lager | burer_forest ×– | {+shadowman_zver_done} | reward_random=4,1,6,1 | tm_0082 | configs/misc/cycle_task.ltx:19540 |
| 082015 | eliminate_lager | dead_city_naymitu ×– | {+spasty_doka_done} | reward_item=ammo_408, 2; reward_random=6,2 | tm_0082 | configs/misc/cycle_task.ltx:19547 |

## Вендор 083: story 9999

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 083000 | eliminate_lager | cave_scelety_zastenoi ×– | {+agroprom_military_case_done} | reward_item=wpn_addon_scope_hanter; reward_random=1,2 | tm_0083 | configs/misc/cycle_task.ltx:19558 |
| 083001 | eliminate_lager | av_electro_chimera ×– | {+agroprom_military_case_done} | reward_item=ammo_23x76_shrap; reward_random=6,1 | tm_0083 | configs/misc/cycle_task.ltx:19567 |
| 083002 | eliminate_lager | labi_karlushy ×– | {+agroprom_military_case_done} | reward_item=part_gnomius, ammo_zhekan_izomorf, 2; reward_random=7,1; reward_treasure=true | tm_0083 | configs/misc/cycle_task.ltx:19576 |
| 083003 | eliminate_lager | av_chimera_x_ray ×– | {+agroprom_military_case_done} | reward_item=part_biomassa_growth, spleen_rat_plague; reward_treasure=true | tm_0083 | configs/misc/cycle_task.ltx:19587 |
| 083004 | monster_part | part_psevdogigant_hand ×3 | {+agroprom_military_case_done} | reward_item=af_cristall; reward_random=1,2 | tm_3083 | configs/misc/cycle_task.ltx:19597 |
| 083005 | monster_part | part_flesh_eye ×3 | {+agroprom_military_case_done} | reward_random=1,2 | tm_3083 | configs/misc/cycle_task.ltx:19606 |
| 083006 | monster_part | part_fang_wolf ×3 | {+agroprom_military_case_done} | reward_item=af_buliz, 2; reward_random=2,1 | tm_3083 | configs/misc/cycle_task.ltx:19614 |
| 083007 | monster_part | part_rotan_heart ×2 | {+agroprom_military_case_done} | reward_item=ammo_7.62x51_fmj | tm_3083 | configs/misc/cycle_task.ltx:19623 |
| 083008 | monster_part | part_frog_leg ×5 | {+agroprom_military_case_done} | reward_item=ammo_12x70_buck; reward_random=2,1 | tm_3083 | configs/misc/cycle_task.ltx:19632 |
| 083009 | monster_part | part_nosales_tongue ×2 | {+agroprom_military_case_done} | reward_item=ammo_20x76_buck; reward_random=5,1 | tm_3083 | configs/misc/cycle_task.ltx:19642 |
| 083010 | monster_part | mutant_crow ×5 | {+agroprom_military_case_done} | reward_item=af_cry_2 | tm_3083 | configs/misc/cycle_task.ltx:19652 |
| 083011 | monster_part | part_rudiment_big ×– | {+agroprom_military_case_done} | reward_item=part_deathclaw_antler; reward_random=2,1 | tm_3083 | configs/misc/cycle_task.ltx:19661 |
| 083012 | artefact | af_dummy_battery ×– | {+agroprom_military_case_done} | reward_item=part_raptor_kogot | tm_4083 | configs/misc/cycle_task.ltx:19670 |
| 083013 | artefact | af_ameba_slime ×– | {+agroprom_military_case_done} | reward_item=ammo_zhekan_izomorf | tm_4083 | configs/misc/cycle_task.ltx:19677 |
| 083014 | artefact | af_babka_3 ×– | {+agroprom_military_case_done} | reward_item=bezoar, ammo_12x70_buck, 2; reward_treasure=true | tm_4083 | configs/misc/cycle_task.ltx:19684 |
| 083015 | artefact | af_dik_3 ×– | {+agroprom_military_case_done} | reward_item=part_deathclaw_antler, ammo_12x70_kart; reward_treasure=true | tm_4083 | configs/misc/cycle_task.ltx:19693 |
| 083016 | find_item | amk_kanistra ×– | {+agroprom_military_case_done} | reward_item=ammo_410_buck, 2; reward_random=5,1 | tm_5083 | configs/misc/cycle_task.ltx:19702 |
| 083017 | find_item | treasure_item ×2 | {+agroprom_military_case_done} | reward_item=af_dummy_dummy | tm_5083 | configs/misc/cycle_task.ltx:19710 |
| 083018 | find_item | army_counter ×5 | {+agroprom_military_case_done} | reward_item=af_buliz, 2; reward_random=3,1 | tm_5083 | configs/misc/cycle_task.ltx:19718 |
| 083019 | find_item | wpn_knife ×– | {+agroprom_military_case_done} | reward_item=art_acumm, 2 | tm_5083 | configs/misc/cycle_task.ltx:19727 |
| 083020 | find_item | outfit_svoboda_m1 ×– | {+agroprom_military_case_done} | reward_item=af_arhara_globus | tm_5083 | configs/misc/cycle_task.ltx:19736 |
| 083021 | find_item | nv_bad ×– | {+agroprom_military_case_done} | reward_item=science_teleport2; reward_treasure=true | tm_5083 | configs/misc/cycle_task.ltx:19744 |
| 083022 | find_item | stalker_outfit ×2 | {+agroprom_military_case_done} | reward_item=ammo_12x70_buck; reward_random=8,2 | tm_5083 | configs/misc/cycle_task.ltx:19753 |
| 083023 | chain | fosfor_light ×10 | {+agroprom_military_case_done -acv_treplo} | reward_item=wpn_mp133, af_arhara_globus, wpn_gyrza, wpn_addon_kobra; reward_money=5000; reward_info=acv_firefly | tm_6083 | configs/misc/cycle_task.ltx:19764 |

## Вендор 084: story 9506

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 084000 | eliminate_lager | agr_boar_nest ×– | {+agroprom_military_case_done} | reward_item=bomba, 2 | tm_0084 | configs/misc/cycle_task.ltx:19779 |
| 084001 | eliminate_lager | agru_monstr_zal ×– | {+yakut_help_done} | reward_item=ammo_7.62x39_ap, ammo_5.45x39_ap; reward_random=5,1 | tm_0084 | configs/misc/cycle_task.ltx:19786 |
| 084002 | eliminate_lager | cave_pseudodog_centr ×– | {+agroprom_military_case_done} | reward_item=af_dik_1 | tm_0084 | configs/misc/cycle_task.ltx:19794 |
| 084003 | eliminate_lager | rosf_monstr10 ×– | {+atp_propusk_shurup_done} | reward_item=wpn_val, ammo_9x39_ap; reward_random=6,1 | tm_0084 | configs/misc/cycle_task.ltx:19802 |
| 084004 | eliminate_lager | dar_angar ×– | {+bar_darklab_document_done} | reward_item=wpn_ak103, ammo_7.62x39_ap; reward_random=5,2 | tm_0084 | configs/misc/cycle_task.ltx:19811 |
| 084005 | eliminate_lager | pri_smart_bloodsucker_lair1 ×– | {+pri_stadium_scene_start} | reward_item=ammo_14.5x114_ap, 2 | tm_0084 | configs/misc/cycle_task.ltx:19820 |
| 084006 | artefact | af_gravi ×– | {+agroprom_military_case_done} | reward_item=ammo_7.62x39_k | tm_4084 | configs/misc/cycle_task.ltx:19828 |
| 084007 | artefact | af_ameba_slime ×– | {+agroprom_military_case_done} | reward_random=1,1 | tm_4084 | configs/misc/cycle_task.ltx:19834 |
| 084008 | artefact | af_simbion ×– | {+agroprom_military_case_done} | reward_treasure=true | tm_4084 | configs/misc/cycle_task.ltx:19840 |
| 084009 | artefact | af_babka_4 ×– | {+agroprom_military_case_done} | reward_item=voen_exo_outfit | tm_4084 | configs/misc/cycle_task.ltx:19847 |
| 084010 | find_item | wpn_ak107 ×– | {+agroprom_military_case_done} | reward_item=ammo_7.62x54r, ammo_7.62x54_7h14 | tm_5084 | configs/misc/cycle_task.ltx:19854 |
| 084011 | find_item | wpn_tt33 ×3 | {+agroprom_military_case_done} | reward_item=wpn_abakan | tm_5084 | configs/misc/cycle_task.ltx:19861 |
| 084012 | find_item | wpn_p38 ×– | {+agroprom_military_case_done} | reward_item=outfit_soldier_m1; reward_random=5,1 | tm_5084 | configs/misc/cycle_task.ltx:19869 |
| 084013 | find_item | nebo_exo_outfit ×– | {+agroprom_military_case_done} | reward_item=wpn_svd; reward_treasure=true | tm_5084 | configs/misc/cycle_task.ltx:19876 |
| 084014 | find_item | ammo_gauss ×5 | {+agroprom_military_case_done} | reward_item=wpn_abakan_m1 | tm_5084 | configs/misc/cycle_task.ltx:19883 |
| 084015 | find_item | wpn_m60 ×– | {+agroprom_military_case_done} | reward_item=ammo_7.62x54_ap, ammo_9x18_pmm, 2 | tm_5084 | configs/misc/cycle_task.ltx:19891 |
| 084016 | find_item | ammo_50ae_fmj ×2 | {+agroprom_military_case_done} | reward_item=ammo_12.7x55_ap, ammo_vog-25p, 2 | tm_5084 | configs/misc/cycle_task.ltx:19899 |
| 084017 | find_item | ammo_9x18_fmj ×5 | {+agroprom_military_case_done} | reward_item=wpn_addon_sil_545_ar | tm_5084 | configs/misc/cycle_task.ltx:19907 |
| 084018 | chain | wpn_mossberg590 ×– | {+ohota_biblik_done -acv_treplo} | reward_item=ammo_7.62x54_7h1, 3 | tm_6084 | configs/misc/cycle_task.ltx:19915 |
| 084019 | chain | wpn_fort500 ×– | {+ohota_biblik_done -acv_treplo} | reward_item=ammo_7.62x39_ap, 2; reward_random=5,1 | tm_6084 | configs/misc/cycle_task.ltx:19924 |
| 084020 | chain | wpn_wincheaster1300 ×– | {+ohota_biblik_done -acv_treplo} | reward_item=ammo_7.62x39_k, 2; reward_random=5,1 | tm_6084 | configs/misc/cycle_task.ltx:19934 |
| 084021 | chain | wpn_spas12 ×– | {+ohota_biblik_done -acv_treplo} | reward_item=ammo_7.62x54_7h1, 2; reward_random=5,1 | tm_6084 | configs/misc/cycle_task.ltx:19944 |
| 084022 | chain | wpn_rem870_express ×– | {+ohota_biblik_done -acv_treplo} | reward_item=ammo_7.62x54_7h14, 2; reward_random=6,1 | tm_6084 | configs/misc/cycle_task.ltx:19954 |
| 084023 | chain | wpn_mp133 ×– | {+ohota_biblik_done -acv_treplo} | reward_item=specops_outfit; reward_random=6,1 | tm_6084 | configs/misc/cycle_task.ltx:19964 |
| 084024 | chain | wpn_toz194 ×– | {+ohota_biblik_done -acv_treplo} | reward_item=military_outfit; reward_random=6,1 | tm_6084 | configs/misc/cycle_task.ltx:19974 |
| 084025 | chain | wpn_m4super90 ×– | {+ohota_biblik_done -acv_treplo} | reward_item=militaryspec_outfit; reward_random=6,1 | tm_6084 | configs/misc/cycle_task.ltx:19984 |
| 084026 | chain | wpn_rem870_magnum ×– | {+ohota_biblik_done -acv_treplo} | reward_item=ammo_12.7x55_ap, 3; reward_random=6,1 | tm_6084 | configs/misc/cycle_task.ltx:19994 |
| 084027 | chain | wpn_hawk ×– | {+ohota_biblik_done -acv_treplo} | reward_item=outfit_specnaz_m1, ammo_12.7x108r; reward_random=6,1 | tm_6084 | configs/misc/cycle_task.ltx:20004 |
| 084028 | chain | wpn_benelli_m3_tactik ×– | {+ohota_biblik_done -acv_treplo} | reward_item=voen_exo_outfit; reward_random=6,1 | tm_6084 | configs/misc/cycle_task.ltx:20014 |
| 084029 | chain | wpn_super_shorty_m1 ×– | {+ohota_biblik_done -acv_treplo} | reward_item=wpn_aek919k, wpn_knife_ghost, exo_military_outfit; reward_money=25000; reward_info=acv_dergach | tm_6084 | configs/misc/cycle_task.ltx:20024 |

## Вендор 085: story 775

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 085000 | artefact | af_fireball ×2 | {+mil_fblockpost_quest_complete} | reward_item=amk_kanistra | tm_4085 | configs/misc/cycle_task.ltx:20039 |
| 085001 | artefact | af_gravi ×2 | {+mil_fblockpost_quest_complete} | reward_item=amk_ballon | tm_4085 | configs/misc/cycle_task.ltx:20046 |
| 085002 | find_item | wpn_aug ×– | {+mil_fblockpost_quest_complete} | reward_item=repair_item_outfit, repair_item_weapon; reward_money=5000 | tm_5085 | configs/misc/cycle_task.ltx:20053 |
| 085003 | find_item | scientist_suit_white ×– | {+mil_fblockpost_quest_complete} | reward_item=ammo_7.62x51_fmj, ammo_357_ap_mag, 2; reward_random=7,1 | tm_5085 | configs/misc/cycle_task.ltx:20060 |
| 085004 | find_item | svoboda_exoskeleton ×– | {+mil_fblockpost_quest_complete} | reward_item=ammo_5.56x45_gd, ammo_10x25_hp, 2; reward_random=6,1 | tm_5085 | configs/misc/cycle_task.ltx:20068 |
| 085005 | find_item | wpn_gauss ×2 | {+mil_fblockpost_quest_complete} | reward_item=ammo_8.6x70_ap, ammo_5.56x45_gd; reward_random=6,1 | tm_5085 | configs/misc/cycle_task.ltx:20077 |
| 085006 | chain | wpn_val_ves ×– | {+mil_fblockpost_quest_complete -acv_treplo} | reward_item=ammo_5.56x45_ap, 3 | tm_6085 | configs/misc/cycle_task.ltx:20087 |
| 085007 | chain | wpn_saiga12c_ves ×– | {+mil_fblockpost_quest_complete -acv_treplo} | reward_item=ammo_5.56x45_gd, 3 | tm_6085 | configs/misc/cycle_task.ltx:20096 |
| 085008 | chain | wpn_svd_ves ×– | {+mil_fblockpost_quest_complete -acv_treplo} | reward_item=ammo_5.56x45_gd, ammo_12x70_buck, 2 | tm_6085 | configs/misc/cycle_task.ltx:20105 |
| 085009 | chain | wpn_pkm_ves ×– | {+mil_fblockpost_quest_complete -acv_treplo} | reward_item=ammo_7.62x51_fmj, ammo_410_buck, 2 | tm_6085 | configs/misc/cycle_task.ltx:20114 |
| 085010 | chain | wpn_p90_ves ×– | {+mil_fblockpost_quest_complete -acv_treplo} | reward_item=ammo_7.62x51_fmj, ammo_12x70_buck, 2 | tm_6085 | configs/misc/cycle_task.ltx:20123 |
| 085011 | chain | wpn_aks74m_kalibr ×– | {+mil_fblockpost_quest_complete -acv_treplo} | reward_item=ammo_12x70_buck, ammo_7.62x51_ap | tm_6085 | configs/misc/cycle_task.ltx:20132 |
| 085012 | chain | wpn_bizon_kalibr ×– | {+mil_fblockpost_quest_complete -acv_treplo} | reward_item=ammo_410_buck, ammo_357_ap_mag, 3 | tm_6085 | configs/misc/cycle_task.ltx:20141 |
| 085013 | chain | wpn_ak74_kalibr ×– | {+mil_fblockpost_quest_complete -acv_treplo} | reward_item=ammo_7.62x51_ap, ammo_410_buck | tm_6085 | configs/misc/cycle_task.ltx:20150 |
| 085014 | chain | wpn_g36_kalibr ×– | {+mil_fblockpost_quest_complete -acv_treplo} | reward_item=ammo_7.62x51_fmj, 2 | tm_6085 | configs/misc/cycle_task.ltx:20159 |
| 085015 | chain | wpn_sig550_kalibr ×– | {+mil_fblockpost_quest_complete -acv_treplo} | reward_item=ammo_7.62x51_ap, 2 | tm_6085 | configs/misc/cycle_task.ltx:20168 |
| 085016 | chain | wpn_famas_p3_sk1_otdaca ×– | {+mil_fblockpost_quest_complete -acv_treplo} | reward_item=ammo_12x70_kart, ammo_410_buck, 2 | tm_6085 | configs/misc/cycle_task.ltx:20177 |
| 085017 | chain | wpn_sg552_sk1_otdaca ×– | {+mil_fblockpost_quest_complete -acv_treplo} | reward_item=ammo_12x70_kart, ammo_5.56x45_gd, 2 | tm_6085 | configs/misc/cycle_task.ltx:20186 |
| 085018 | chain | wpn_ak74m_otdaca ×– | {+mil_fblockpost_quest_complete -acv_treplo} | reward_item=ammo_12x70_kart, ammo_7.62x51_fmj | tm_6085 | configs/misc/cycle_task.ltx:20195 |
| 085019 | chain | wpn_l85_otdaca ×– | {+mil_fblockpost_quest_complete -acv_treplo} | reward_item=ammo_12x70_kart, ammo_7.62x51_ap | tm_6085 | configs/misc/cycle_task.ltx:20204 |
| 085020 | chain | wpn_uzi_otdaca ×– | {+mil_fblockpost_quest_complete -acv_treplo} | reward_item=ammo_12x70_kart, 2 | tm_6085 | configs/misc/cycle_task.ltx:20213 |
| 085021 | chain | wpn_scorpion_kalibr_ves ×– | {+mil_fblockpost_quest_complete -acv_treplo} | reward_item=af_cry_2, ammo_410_buck, 2 | tm_6085 | configs/misc/cycle_task.ltx:20222 |
| 085022 | chain | wpn_tavor_kalibr_ves ×– | {+mil_fblockpost_quest_complete -acv_treplo} | reward_item=af_pudd_2, ammo_12x70_buck, 2 | tm_6085 | configs/misc/cycle_task.ltx:20231 |
| 085023 | chain | wpn_m16a2_sk1_kalibr_ves ×– | {+mil_fblockpost_quest_complete -acv_treplo} | reward_item=af_dik_2, ammo_12x70_kart, 2 | tm_6085 | configs/misc/cycle_task.ltx:20240 |
| 085024 | chain | wpn_abakan_kalibr_ves ×– | {+mil_fblockpost_quest_complete -acv_treplo} | reward_item=af_kol_2, ammo_7.62x51_fmj, 2 | tm_6085 | configs/misc/cycle_task.ltx:20249 |
| 085025 | chain | wpn_fn2000_kalibr_ves ×– | {+mil_fblockpost_quest_complete -acv_treplo} | reward_item=af_armor_2, ammo_7.62x51_ap, 2 | tm_6085 | configs/misc/cycle_task.ltx:20258 |
| 085026 | chain | wpn_lr300_otdaca_ves ×– | {+mil_fblockpost_quest_complete -acv_treplo} | reward_item=af_babka_2, ammo_7.62x51_box, ammo_8.6x70_jsp | tm_6085 | configs/misc/cycle_task.ltx:20267 |
| 085027 | chain | wpn_m4_otdaca_ves ×– | {+mil_fblockpost_quest_complete -acv_treplo} | reward_item=af_dik_3, ammo_7.62x51_box, ammo_8.6x70_ap | tm_6085 | configs/misc/cycle_task.ltx:20276 |
| 085028 | chain | wpn_aek972_otdaca_ves ×– | {+mil_fblockpost_quest_complete -acv_treplo} | reward_item=af_pudd_3, ammo_gauss, ammo_8.6x70_jsp, 2 | tm_6085 | configs/misc/cycle_task.ltx:20285 |
| 085029 | chain | wpn_mp5k_otdaca_ves ×– | {+mil_fblockpost_quest_complete -acv_treplo} | reward_item=af_kol_3, ammo_gauss, ammo_8.6x70_ap, 2 | tm_6085 | configs/misc/cycle_task.ltx:20294 |
| 085030 | chain | wpn_sr25_mk11_mod0_sk1_otdaca_ves ×– | {+mil_fblockpost_quest_complete -acv_treplo} | reward_item=wpn_machete, af_compas, repair_item_xo, chertez_sayga, wpn_mk14; reward_info=acv_peredelkin | tm_6085 | configs/misc/cycle_task.ltx:20303 |

## Вендор 086: story 9650

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 086000 | artefact | af_cry_1 ×– | – | reward_random=1,1,2,1 | tm_4086 | configs/misc/cycle_task.ltx:20317 |
| 086001 | artefact | af_cry_2 ×– | – | reward_item=suvorotka; reward_random=1,1,4,1 | tm_4086 | configs/misc/cycle_task.ltx:20322 |
| 086002 | artefact | af_cry_3 ×– | – | reward_random=6,1; reward_treasure=true | tm_4086 | configs/misc/cycle_task.ltx:20329 |
| 086003 | chain | wpn_val ×4 | {+yakut_true_done -acv_treplo} | reward_item=wpn_m16a2_sk1_kalibr_ves; reward_money=10000 | tm_6086 | configs/misc/cycle_task.ltx:20336 |
| 086004 | chain | wpn_val_m1 ×2 | {+yakut_true_done -acv_treplo} | reward_item=wpn_sg552_sk1_kalibr_ves; reward_money=7500 | tm_6086 | configs/misc/cycle_task.ltx:20347 |
| 086005 | chain | wpn_vintorez ×2 | {+yakut_true_done -acv_treplo} | reward_item=wpn_m4_otdaca_ves; reward_money=7500 | tm_6086 | configs/misc/cycle_task.ltx:20358 |
| 086006 | chain | wpn_sr3t ×– | {+yakut_true_done -acv_treplo} | reward_item=wpn_m4_kalibr_ves; reward_money=5000 | tm_6086 | configs/misc/cycle_task.ltx:20369 |
| 086007 | chain | wpn_vintorez_m1 ×– | {+yakut_true_done -acv_treplo} | reward_item=wpn_aek972_otdaca_ves; reward_money=5000 | tm_6086 | configs/misc/cycle_task.ltx:20379 |
| 086008 | chain | wpn_vsk94 ×– | {+yakut_true_done -acv_treplo} | reward_item=wpn_mp5k_kalibr_ves; reward_money=10000 | tm_6086 | configs/misc/cycle_task.ltx:20389 |
| 086009 | chain | wpn_20w_vintorez ×– | {+yakut_true_done -acv_treplo} | reward_item=wpn_hk417_sk1_otdaca_ves; reward_money=15000 | tm_6086 | configs/misc/cycle_task.ltx:20399 |
| 086010 | chain | wpn_9a91 ×– | {+yakut_true_done -acv_treplo} | reward_item=wpn_oicw; reward_money=17500 | tm_6086 | configs/misc/cycle_task.ltx:20409 |
| 086011 | chain | wpn_val_m2 ×– | {+yakut_true_done -acv_treplo} | reward_item=wpn_mp5k_otdaca_ves; reward_money=20000 | tm_6086 | configs/misc/cycle_task.ltx:20419 |
| 086012 | chain | wpn_val_voron ×– | {+yakut_true_done -acv_treplo} | reward_item=wpn_abakan_tact; reward_money=25000 | tm_6086 | configs/misc/cycle_task.ltx:20429 |
| 086013 | chain | ammo_9x39_sp5 ×20 | {+yakut_true_done -acv_treplo} | reward_money=15000 | tm_6086 | configs/misc/cycle_task.ltx:20439 |
| 086014 | chain | ammo_9x39_ap ×25 | {+yakut_true_done -acv_treplo} | reward_money=20000 | tm_6086 | configs/misc/cycle_task.ltx:20448 |
| 086015 | chain | ammo_9x39_izomorf ×30 | {+yakut_true_done -acv_treplo} | reward_item=af_shipovnik, af_teleport, 5; reward_money=100000; reward_info=acv_specialist | tm_6086 | configs/misc/cycle_task.ltx:20457 |

## Вендор 087: story 104

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 087000 | chain | wpn_glock17 ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=ammo_7.92x57_ap, ammo_zhekan_izomorf, af_cristall_flower | tm_6087 | configs/misc/cycle_task.ltx:20472 |
| 087001 | chain | wpn_glock23 ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=ammo_40sw_hp, ammo_zhekan_izomorf, af_rusty_sea-urchin | tm_6087 | configs/misc/cycle_task.ltx:20481 |
| 087002 | chain | wpn_glock21 ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=ammo_40sw_ap, ammo_5.45x39_izomorf, af_gold_fish | tm_6087 | configs/misc/cycle_task.ltx:20490 |
| 087003 | chain | wpn_glock22 ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=ammo_357_ap_mag, ammo_7.62x54_izomorf, af_electra_flash | tm_6087 | configs/misc/cycle_task.ltx:20499 |
| 087004 | chain | wpn_glock35 ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=ammo_44mag_ap, 2, af_dik_1 | tm_6087 | configs/misc/cycle_task.ltx:20508 |
| 087005 | chain | wpn_glock20 ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=ammo_10x25_hp, 2, af_electra_moonlight | tm_6087 | configs/misc/cycle_task.ltx:20517 |
| 087006 | chain | wpn_glock40 ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=ammo_10x25_hp, 2, af_dummy_glassbeads, grenade_7643b | tm_6087 | configs/misc/cycle_task.ltx:20526 |
| 087007 | chain | wpn_glock25 ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=ammo_12.7x55_fmj, af_dummy_pellicle | tm_6087 | configs/misc/cycle_task.ltx:20535 |
| 087008 | chain | wpn_glock31 ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=ammo_93x64_ap, 2, ammo_9x39_izomorf, af_cristall | tm_6087 | configs/misc/cycle_task.ltx:20544 |
| 087009 | chain | wpn_glock19 ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=ammo_357_hp_mag, 2, af_night_star | tm_6087 | configs/misc/cycle_task.ltx:20553 |
| 087010 | chain | wpn_glock19_col ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=ammo_357_ap_mag, 2, af_rusty_kristall | tm_6087 | configs/misc/cycle_task.ltx:20562 |
| 087011 | chain | wpn_glock18 ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=ammo_12.7x55_ap, af_soul, grenade_7643b | tm_6087 | configs/misc/cycle_task.ltx:20571 |
| 087012 | chain | wpn_glock_18col ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=ammo_93x64_sp, 2, af_dik_2 | tm_6087 | configs/misc/cycle_task.ltx:20580 |
| 087013 | chain | wpn_glock18_m1 ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=ammo_23x76_shrap, ammo_93x64_sp, 2, af_simbion | tm_6087 | configs/misc/cycle_task.ltx:20589 |
| 087014 | chain | wpn_glock41 ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=ammo_17x83, 2, af_armor_4, grenade_fb | tm_6087 | configs/misc/cycle_task.ltx:20598 |
| 087015 | chain | wpn_glock41dl ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=wpn_stutzer_m1, af_teleport, 2; reward_info=acv_avstriez | tm_6087 | configs/misc/cycle_task.ltx:20607 |

## Вендор 088: story 100

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 088000 | chain | wpn_mp7a3 ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=wpn_addon_sil_762_p; reward_random=4,1 | tm_6088 | configs/misc/cycle_task.ltx:20621 |
| 088001 | chain | wpn_vitjaz ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=wpn_addon_silencer; reward_random=4,1 | tm_6088 | configs/misc/cycle_task.ltx:20631 |
| 088002 | chain | wpn_mp5_m2 ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=wpn_addon_sil_apb; reward_random=4,1 | tm_6088 | configs/misc/cycle_task.ltx:20641 |
| 088003 | chain | wpn_mp5k_pdw ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=wpn_addon_sil_9_p; reward_random=4,1 | tm_6088 | configs/misc/cycle_task.ltx:20651 |
| 088004 | chain | wpn_mp5sd ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=wpn_addon_sil_545_ar; reward_random=4,1 | tm_6088 | configs/misc/cycle_task.ltx:20661 |
| 088005 | chain | wpn_mp5_m1 ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=wpn_pbs-4_silencer; reward_random=3,1 | tm_6088 | configs/misc/cycle_task.ltx:20671 |
| 088006 | chain | wpn_uzi ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=wpn_9mm_nato_silencer; reward_random=3,1 | tm_6088 | configs/misc/cycle_task.ltx:20681 |
| 088007 | chain | wpn_bizon_kol ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=wpn_addon_sil_556_ar; reward_random=3,1 | tm_6088 | configs/misc/cycle_task.ltx:20691 |
| 088008 | chain | wpn_mac10 ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=wpn_addon_sil_762_ar; reward_random=3,1 | tm_6088 | configs/misc/cycle_task.ltx:20701 |
| 088009 | chain | wpn_p90 ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=wpn_addon_silencer, repair_item_weapon; reward_random=3,1 | tm_6088 | configs/misc/cycle_task.ltx:20711 |
| 088010 | chain | wpn_mac40 ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=wpn_addon_sil_1143_p; reward_random=3,1 | tm_6088 | configs/misc/cycle_task.ltx:20721 |
| 088011 | chain | wpn_kriss_m1 ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=wpn_addon_sil_57; reward_random=3,1 | tm_6088 | configs/misc/cycle_task.ltx:20731 |
| 088012 | chain | wpn_scorpion_evo ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=wpn_addon_9x39silencer; reward_random=3,1 | tm_6088 | configs/misc/cycle_task.ltx:20741 |
| 088013 | chain | wpn_ump45_col ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=wpn_addon_sil_93; reward_random=3,1 | tm_6088 | configs/misc/cycle_task.ltx:20751 |
| 088014 | chain | wpn_pp2000 ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=wpn_addon_sil_86; reward_random=3,1 | tm_6088 | configs/misc/cycle_task.ltx:20761 |
| 088015 | chain | wpn_tmp ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=wpn_addon_sil_sr25; reward_random=3,1 | tm_6088 | configs/misc/cycle_task.ltx:20771 |
| 088016 | chain | wpn_aek919k ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=wpn_addon_sil_127; reward_random=3,1 | tm_6088 | configs/misc/cycle_task.ltx:20781 |
| 088017 | chain | wpn_sr_2 ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=wpn_addon_silencer_44; reward_random=3,1 | tm_6088 | configs/misc/cycle_task.ltx:20791 |
| 088018 | chain | wpn_vitjaz_sn ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=wpn_addon_scope_leo; reward_random=3,1 | tm_6088 | configs/misc/cycle_task.ltx:20801 |
| 088019 | chain | wpn_bizon_m2 ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=wpn_awm; reward_random=3,1 | tm_6088 | configs/misc/cycle_task.ltx:20811 |
| 088020 | chain | wpn_bizon_m1 ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=wpn_kollim, wpn_addon_docter_sight, wpn_kollim_sig | tm_6088 | configs/misc/cycle_task.ltx:20821 |
| 088021 | chain | wpn_kac_pdw ×– | {+bar_darklab_document_done -acv_treplo} | reward_item=wpn_shashka, wpn_tt33_m1, af_dummy_bonanza; reward_money=75000; reward_info=acv_bodyguard | tm_6088 | configs/misc/cycle_task.ltx:20830 |

## Вендор 089: story 9973

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 089000 | monster_part | part_carlic_hand ×3 | – | reward_item=ammo_12x70_kart, ammo_5.45x39_ap | tm_3089 | configs/misc/cycle_task.ltx:20845 |
| 089001 | monster_part | part_rotan_heart ×3 | – | reward_random=1,2 | tm_3089 | configs/misc/cycle_task.ltx:20851 |
| 089002 | monster_part | part_plague_hand ×– | – | reward_item=ammo_23x76_shrap | tm_3089 | configs/misc/cycle_task.ltx:20857 |
| 089003 | monster_part | part_chimera_kogot ×5 | – | reward_random=2,2 | tm_3089 | configs/misc/cycle_task.ltx:20863 |
| 089004 | find_item | nv_bad ×– | – | reward_item=af_spirit_3; reward_random=4,1,6,1 | tm_5089 | configs/misc/cycle_task.ltx:20870 |
| 089005 | find_item | wpn_binoc ×– | – | reward_item=wpn_9mm_nato_silencer; reward_random=1,1,5,1 | tm_5089 | configs/misc/cycle_task.ltx:20876 |
| 089006 | find_item | wpn_addon_scope_m2 ×3 | – | reward_item=ammo_12x70_kart; reward_random=5,1 | tm_5089 | configs/misc/cycle_task.ltx:20882 |
| 089007 | find_item | nv_good ×– | – | reward_item=af_spirit_4; reward_random=3,2 | tm_5089 | configs/misc/cycle_task.ltx:20889 |
| 089008 | find_item | wpn_binoc_m1 ×– | – | reward_item=af_electro_crystal_thorn; reward_random=3,2 | tm_5089 | configs/misc/cycle_task.ltx:20896 |
| 089009 | find_item | ammo_minigun ×– | – | reward_item=ammo_9x39_sp5, 2; reward_random=6,1 | tm_5089 | configs/misc/cycle_task.ltx:20903 |
| 089010 | chain | af_dummy_quill ×– | {-acv_treplo} | reward_item=wpn_fort_m1 | tm_6089 | configs/misc/cycle_task.ltx:20910 |
| 089011 | chain | af_dummy_node ×– | {-acv_treplo} | reward_item=wpn_grach_921 | tm_6089 | configs/misc/cycle_task.ltx:20918 |
| 089012 | chain | af_repei ×– | {-acv_treplo} | reward_item=wpn_ump45 | tm_6089 | configs/misc/cycle_task.ltx:20926 |
| 089013 | chain | af_dummy_wool ×– | {-acv_treplo} | reward_item=wpn_fnp45tcl | tm_6089 | configs/misc/cycle_task.ltx:20934 |
| 089014 | chain | af_dummy_dumbbell ×– | {-acv_treplo} | reward_item=wpn_beretta_red | tm_6089 | configs/misc/cycle_task.ltx:20942 |
| 089015 | chain | af_dummy_coal ×– | {-acv_treplo} | reward_item=wpn_colt_col | tm_6089 | configs/misc/cycle_task.ltx:20950 |
| 089016 | chain | af_dummy_vertyshka ×– | {-acv_treplo} | reward_item=wpn_mp412 | tm_6089 | configs/misc/cycle_task.ltx:20958 |
| 089017 | chain | af_dummy_glow ×– | {-acv_treplo} | reward_item=wpn_glock35 | tm_6089 | configs/misc/cycle_task.ltx:20966 |
| 089018 | chain | af_dummy_bonanza ×– | {-acv_treplo} | reward_item=wpn_beretta_m1 | tm_6089 | configs/misc/cycle_task.ltx:20974 |
| 089019 | chain | af_dummy_mercury_ball ×– | {-acv_treplo} | reward_item=wpn_beretta_px4 | tm_6089 | configs/misc/cycle_task.ltx:20982 |
| 089020 | chain | af_braslet ×– | {-acv_treplo} | reward_item=wpn_beretta_px4b | tm_6089 | configs/misc/cycle_task.ltx:20990 |
| 089021 | chain | af_kosi ×– | {-acv_treplo} | reward_item=wpn_glock_18col | tm_6089 | configs/misc/cycle_task.ltx:20998 |
| 089022 | chain | af_shkatulka ×– | {-acv_treplo} | reward_item=wpn_browning_cust | tm_6089 | configs/misc/cycle_task.ltx:21006 |
| 089023 | chain | af_dummy_indilian ×– | {-acv_treplo} | reward_item=wpn_usp_44 | tm_6089 | configs/misc/cycle_task.ltx:21014 |
| 089024 | chain | af_dummy_seashell ×– | {-acv_treplo} | reward_item=wpn_walther_m2 | tm_6089 | configs/misc/cycle_task.ltx:21022 |
| 089025 | chain | af_pakost ×– | {-acv_treplo} | reward_item=wpn_awm | tm_6089 | configs/misc/cycle_task.ltx:21030 |
| 089026 | chain | af_klever ×– | {-acv_treplo} | reward_item=wpn_glock31 | tm_6089 | configs/misc/cycle_task.ltx:21038 |
| 089027 | chain | af_dummy_bezi ×– | {-acv_treplo} | reward_item=wpn_oc33_sk1 | tm_6089 | configs/misc/cycle_task.ltx:21046 |
| 089028 | chain | af_siyanie ×– | {-acv_treplo} | reward_item=wpn_glock18_m1 | tm_6089 | configs/misc/cycle_task.ltx:21054 |
| 089029 | chain | af_kristal_blue ×– | {-acv_treplo} | reward_item=wpn_sr25_mk11_mod0_sk1, arhara_obman23; reward_info=acv_anticollector | tm_6089 | configs/misc/cycle_task.ltx:21062 |

## Вендор 090: story 401

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 090000 | find_item | exo_outfit ×– | {+bar_darklab_document_done} | reward_money=15000 | tm_5090 | configs/misc/cycle_task.ltx:21075 |
| 090001 | find_item | killer_blue_exoskeleton ×– | {+bar_darklab_document_done} | reward_money=17000 | tm_5090 | configs/misc/cycle_task.ltx:21082 |
| 090002 | find_item | exo_bandit_outfit ×– | {+bar_darklab_document_done} | reward_money=18000 | tm_5090 | configs/misc/cycle_task.ltx:21089 |
| 090003 | find_item | svoboda_exoskeleton ×– | {+bar_darklab_document_done} | reward_money=20000 | tm_5090 | configs/misc/cycle_task.ltx:21096 |
| 090004 | find_item | dolg_black_exoskeleton ×– | {+bar_darklab_document_done} | reward_money=22000 | tm_5090 | configs/misc/cycle_task.ltx:21104 |
| 090005 | find_item | voen_exo_outfit ×– | {+bar_darklab_document_done} | reward_money=24000 | tm_5090 | configs/misc/cycle_task.ltx:21112 |
| 090006 | find_item | nebo_exo_outfit ×– | {+bar_darklab_document_done} | reward_money=25000 | tm_5090 | configs/misc/cycle_task.ltx:21120 |
| 090007 | find_item | monolit_exoskeleton ×– | {+bar_darklab_document_done} | reward_money=28000 | tm_5090 | configs/misc/cycle_task.ltx:21128 |
| 090008 | find_item | exo_ecolog_outfit ×– | {+bar_darklab_document_done} | reward_money=30000 | tm_5090 | configs/misc/cycle_task.ltx:21136 |
| 090009 | find_item | exo_scientist_outfit ×– | {+bar_darklab_document_done} | reward_money=32000 | tm_5090 | configs/misc/cycle_task.ltx:21144 |
| 090010 | find_item | killer_green_exoskeleton ×– | {+bar_darklab_document_done} | reward_money=34000 | tm_5090 | configs/misc/cycle_task.ltx:21152 |
| 090011 | find_item | exo_military_outfit ×– | {+bar_darklab_document_done} | reward_money=35000 | tm_5090 | configs/misc/cycle_task.ltx:21160 |
| 090012 | find_item | outfit_lethalspeed_exo_m1 ×– | {+bar_darklab_document_done} | reward_money=36000 | tm_5090 | configs/misc/cycle_task.ltx:21168 |
| 090013 | find_item | outfit_lethalspeed_exo_m2 ×– | {+bar_darklab_document_done} | reward_money=38000 | tm_5090 | configs/misc/cycle_task.ltx:21176 |
| 090014 | find_item | exo_lastday_outfit ×– | {+bar_darklab_document_done} | reward_money=40000 | tm_5090 | configs/misc/cycle_task.ltx:21184 |
| 090015 | eliminate_lager | mil_tushkano_lair_1 ×– | {+bar_darklab_document_done} | reward_item=ammo_vog-25p, 5 | tm_0090 | configs/misc/cycle_task.ltx:21192 |
| 090016 | eliminate_lager | agr_dog_nest1 ×– | {+bar_darklab_document_done} | reward_item=ammo_vog-25, 2; reward_random=2,1 | tm_0090 | configs/misc/cycle_task.ltx:21199 |
| 090017 | eliminate_lager | aes1_vhod_monolith ×– | {+sar_monolith_destroy} | reward_item=ammo_12.7x108r; reward_random=6,1 | tm_0090 | configs/misc/cycle_task.ltx:21207 |
| 090018 | eliminate_lager | darkscape_bloodsucker_1 ×– | {+bar_darklab_document_done} | reward_item=af_cristall_flower; reward_random=1,2 | tm_0090 | configs/misc/cycle_task.ltx:21214 |
| 090019 | eliminate_lager | sar_diwany_monolit ×– | {+sar_monolith_destroy} | reward_item=af_teleport; reward_random=3,1 | tm_0090 | configs/misc/cycle_task.ltx:21222 |
| 090020 | eliminate_lager | dar_poltergeist_tele_round ×– | {+bar_darklab_document_done -poisk_partizan_start} | reward_item=af_dummy_pellicle; reward_random=1,2,5,1 | tm_0090 | configs/misc/cycle_task.ltx:21230 |
| 090021 | eliminate_lager | x10_monolit ×– | {+bar_deactivate_radar_done} | reward_item=af_dummy_battery, ammo_12.7x55_fmj; reward_random=4,1 | tm_0090 | configs/misc/cycle_task.ltx:21239 |
| 090022 | eliminate_lager | marsh_psevdo ×– | {+bar_darklab_document_done} | reward_item=af_mincer_meat; reward_random=1,2 | tm_0090 | configs/misc/cycle_task.ltx:21247 |
| 090023 | eliminate_lager | pri_mono_prometei_zal ×– | {+info_angel_start} | reward_item=af_dik_4 | tm_0090 | configs/misc/cycle_task.ltx:21256 |
| 090024 | eliminate_lager | zat_stalki4_2 ×– | {+zat_jup_info} | reward_item=af_spirit_2; reward_random=2,2,3,1 | tm_0090 | configs/misc/cycle_task.ltx:21263 |
| 090025 | eliminate_lager | jup_stalk_cemzavod_dvor ×– | {+info_angel_start -barmen_noi} | reward_item=af_pudd_3; reward_random=1,2,6,1 | tm_0090 | configs/misc/cycle_task.ltx:21271 |
| 090026 | eliminate_lager | zat_und_snork ×– | {+info_krest_start} | reward_item=af_babka_3; reward_random=4,1,6,1 | tm_0090 | configs/misc/cycle_task.ltx:21279 |
| 090027 | eliminate_lager | lim_snip_one ×– | {+pantera_zadanie2_done} | reward_item=af_babka_2; reward_random=4,2 | tm_0090 | configs/misc/cycle_task.ltx:21288 |
| 090028 | kill_stalker | agr_bandit_respawn_1 ×– | {+bar_darklab_document_done} | reward_item=af_medusa; reward_money=2000 | tm_2090 | configs/misc/cycle_task.ltx:21296 |
| 090029 | kill_stalker | stalker_nebo_1_5 ×– | {+bar_darklab_document_done} | reward_item=af_rusty_thorn; reward_money=2500 | tm_2090 | configs/misc/cycle_task.ltx:21303 |
| 090030 | kill_stalker | voen_zombied1 ×– | {+bar_darklab_document_done} | reward_item=af_fireball; reward_money=2000 | tm_2090 | configs/misc/cycle_task.ltx:21310 |
| 090031 | kill_stalker | esc_bandit_respawn_1 ×– | {+bar_darklab_document_done} | reward_item=ammo_7.62x54_7h14; reward_money=2500 | tm_2090 | configs/misc/cycle_task.ltx:21317 |
| 090032 | kill_stalker | val_bandit_respawn_2 ×– | {+bar_darklab_document_done} | reward_item=ammo_7.62x54_ap; reward_money=2500 | tm_2090 | configs/misc/cycle_task.ltx:21325 |
| 090033 | kill_stalker | stalker_nebo_exoskeleton_2 ×– | {+bar_darklab_document_done} | reward_item=af_armor_1; reward_random=4,1 | tm_2090 | configs/misc/cycle_task.ltx:21333 |
| 090034 | kill_stalker | forest_killer_master ×– | {+bar_darklab_document_done} | reward_item=ammo_5.45x39_izomorf; reward_money=5000 | tm_2090 | configs/misc/cycle_task.ltx:21341 |
| 090035 | kill_stalker | freedom_limansk_respawn_1 ×– | {+pantera_zadanie2_done} | reward_item=ammo_9x39_izomorf; reward_money=5000 | tm_2090 | configs/misc/cycle_task.ltx:21349 |
| 090036 | kill_stalker | military_neytral_respawn_1 ×– | {+yan_kill_brain_done} | reward_item=ammo_500, ammo_5.7x28_ap; reward_money=5000 | tm_2090 | configs/misc/cycle_task.ltx:21357 |
| 090037 | kill_stalker | stalker_bandit_gopc ×– | {+yan_kill_brain_done} | reward_item=ammo_40sw_ap, 2; reward_money=5000 | tm_2090 | configs/misc/cycle_task.ltx:21365 |
| 090038 | kill_stalker | stalker_bandit_10 ×– | {+yan_kill_brain_done} | reward_item=ammo_357_ap_mag, 2; reward_money=5000 | tm_2090 | configs/misc/cycle_task.ltx:21373 |

## Вендор 091: story 30173

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 091000 | eliminate_lager | kur_pseudo_anom ×– | {+kur_zashita_done} | reward_item=ammo_7.62x51box, grenade_f1_double | tm_0091 | configs/misc/cycle_task.ltx:21384 |
| 091001 | eliminate_lager | kur_fracture_kust ×– | {+kur_zashita_done} | reward_item=ammo_12.7x108, ammo_12x70_buck | tm_0091 | configs/misc/cycle_task.ltx:21391 |
| 091002 | eliminate_lager | kur_burer_podzem ×– | {+kur_zashita_done} | reward_item=ammo_12.7x55_ap, 2 | tm_0091 | configs/misc/cycle_task.ltx:21398 |
| 091003 | eliminate_lager | killer_lager_upiter ×– | {+kur_zashita_done} | reward_item=ammo_23x76_shrap; reward_money=10000 | tm_0091 | configs/misc/cycle_task.ltx:21405 |
| 091004 | eliminate_lager | jup_stalk_skladkont_vhod ×– | {+kur_zashita_done  -barmen_noi} | reward_item=ammo_7.62x51_box; reward_money=10000 | tm_0091 | configs/misc/cycle_task.ltx:21413 |
| 091005 | eliminate_lager | zat_stalki3 ×– | {+kur_zashita_done} | reward_item=ammo_7.62x54r; reward_random=5,2; reward_money=10000 | tm_0091 | configs/misc/cycle_task.ltx:21421 |
| 091006 | eliminate_lager | pri_mono_rechport_term ×– | {+kur_zashita_done} | reward_item=ammo_12.7x108r; reward_money=10000 | tm_0091 | configs/misc/cycle_task.ltx:21430 |
| 091007 | eliminate_lager | bandit_zaton1 ×– | {+kur_zashita_done} | reward_item=ammo_7.62x51box; reward_random=5,2; reward_money=10000 | tm_0091 | configs/misc/cycle_task.ltx:21438 |
| 091008 | eliminate_lager | zat_stalki4 ×– | {+kur_zashita_done} | reward_item=ammo_8.6x70_ap, 2; reward_random=5,2; reward_money=10000 | tm_0091 | configs/misc/cycle_task.ltx:21447 |
| 091009 | kill_stalker | lim_monolith_respawn_3 ×– | {+kur_zashita_done} | reward_item=ammo_gauss; reward_random=3,1; reward_money=8000 | tm_2091 | configs/misc/cycle_task.ltx:21456 |
| 091010 | kill_stalker | green_stalker_29 ×– | {+kur_zashita_done} | reward_item=grenade_fb, 2; reward_random=3,1; reward_money=8000 | tm_2091 | configs/misc/cycle_task.ltx:21464 |
| 091011 | kill_stalker | gar_dolg_respawn_2 ×– | {+kur_zashita_done} | reward_item=grenade_sg, 2; reward_random=3,1; reward_money=8000 | tm_2091 | configs/misc/cycle_task.ltx:21472 |
| 091012 | kill_stalker | yan_ecolog_respawn_2 ×– | {+kur_zashita_done} | reward_item=grenade_7643b, 2; reward_random=3,1; reward_money=9000 | tm_2091 | configs/misc/cycle_task.ltx:21480 |
| 091013 | kill_stalker | bar_dolg_attackers_stop5 ×– | {+kur_zashita_done} | reward_item=ammo_12.7x108r; reward_random=6,1; reward_money=9000 | tm_2091 | configs/misc/cycle_task.ltx:21489 |
| 091014 | kill_stalker | rad_soldier_master ×– | {+kur_zashita_done} | reward_item=ammo_7.62x51_box; reward_random=6,1; reward_money=9000 | tm_2091 | configs/misc/cycle_task.ltx:21498 |

## Вендор 092: story 481516

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 092000 | find_item | bread_a ×10 | {+find_815} | reward_item=antizombie | tm_5092 | configs/misc/cycle_task.ltx:21510 |
| 092001 | find_item | wpn_pm ×5 | {+find_815} | reward_item=grenade_rgd5; reward_random=8,1 | tm_5092 | configs/misc/cycle_task.ltx:21517 |
| 092002 | find_item | wpn_tt33 ×5 | {+find_815} | reward_item=grenade_f1; reward_random=8,1 | tm_5092 | configs/misc/cycle_task.ltx:21526 |
| 092003 | find_item | guitar_a ×– | {+find_815} | reward_item=vodka; reward_random=8,1 | tm_5092 | configs/misc/cycle_task.ltx:21535 |
| 092004 | find_item | wpn_walther ×5 | {+find_815} | reward_item=ammo_410_dart; reward_random=8,1 | tm_5092 | configs/misc/cycle_task.ltx:21543 |
| 092005 | find_item | wpn_fort ×5 | {+find_815} | reward_item=ammo_410_buck; reward_random=8,1 | tm_5092 | configs/misc/cycle_task.ltx:21553 |
| 092006 | find_item | harmonica_a ×– | {+find_815} | reward_item=conserva, 2; reward_random=8,1 | tm_5092 | configs/misc/cycle_task.ltx:21563 |
| 092007 | find_item | wpn_sig220 ×5 | {+find_815} | reward_item=ammo_12x70_buck; reward_random=8,1 | tm_5092 | configs/misc/cycle_task.ltx:21571 |
| 092008 | find_item | wpn_glock22 ×5 | {+find_815} | reward_item=ammo_12x70_kart; reward_random=8,1 | tm_5092 | configs/misc/cycle_task.ltx:21581 |
| 092009 | find_item | balalaika_a ×– | {+find_815} | reward_item=energy_drink, 2; reward_random=1,1 | tm_5092 | configs/misc/cycle_task.ltx:21591 |
| 092010 | find_item | wpn_gsh18 ×5 | {+find_815} | reward_item=ammo_vog-25p, 2; reward_random=1,1 | tm_5092 | configs/misc/cycle_task.ltx:21599 |
| 092011 | find_item | wpn_usp ×5 | {+find_815} | reward_item=ammo_kumul_82, 2; reward_random=2,1 | tm_5092 | configs/misc/cycle_task.ltx:21609 |
| 092012 | find_item | wpn_pb ×5 | {+find_815} | reward_item=ammo_20x85, 2; reward_random=4,1 | tm_5092 | configs/misc/cycle_task.ltx:21619 |
| 092013 | find_item | wpn_mp444 ×5 | {+find_815} | reward_item=grenade_f1_double; reward_random=2,1 | tm_5092 | configs/misc/cycle_task.ltx:21629 |
| 092014 | find_item | wpn_colt1911 ×5 | {+find_815} | reward_item=grenade_m61; reward_random=1,1 | tm_5092 | configs/misc/cycle_task.ltx:21639 |
| 092015 | find_item | wpn_usp_40 ×5 | {+find_815} | reward_item=ammo_m209, 2; reward_random=1,1 | tm_5092 | configs/misc/cycle_task.ltx:21649 |
| 092016 | find_item | wpn_pmm ×5 | {+find_815} | reward_item=grenade_sg; reward_random=1,1 | tm_5092 | configs/misc/cycle_task.ltx:21659 |
| 092017 | find_item | wpn_grach ×5 | {+find_815} | reward_item=ammo_vog-25; reward_random=2,1 | tm_5092 | configs/misc/cycle_task.ltx:21669 |
| 092018 | chain | wpn_addon_grenade_launcher ×50 | {+find_815 -acv_treplo} | reward_item=ammo_7.62x39_ap, 3; reward_money=10000 | tm_6092 | configs/misc/cycle_task.ltx:21679 |
| 092019 | chain | wpn_addon_grenade_launcher_m203 ×50 | {+find_815 -acv_treplo} | reward_item=ammo_5.56x45_ap, 3; reward_money=10000 | tm_6092 | configs/misc/cycle_task.ltx:21689 |
| 092020 | chain | wpn_addon_grenade_launcher_ag36 ×30 | {+find_815 -acv_treplo} | reward_item=ammo_7.62x51_fmj, 2; reward_money=10000 | tm_6092 | configs/misc/cycle_task.ltx:21699 |
| 092021 | chain | wpn_addon_grenade_launcher_fn40gl ×3 | {+find_815 -acv_treplo} | reward_item=ammo_7.62x51_ap, 2; reward_money=10000 | tm_6092 | configs/misc/cycle_task.ltx:21709 |
| 092022 | chain | wpn_addon_shotgun ×2 | {+find_815 -acv_treplo} | reward_item=wpn_sw_mp, wpn_mp5_m3, wpn_knif3, acumm; reward_info=acv_artillerist | tm_6092 | configs/misc/cycle_task.ltx:21719 |

## Вендор 093: story 35

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 093000 | chain | wpn_groza ×2 | {+atak_larger_done +sepator_ziv_start -acv_treplo} | reward_random=3,1; reward_money=5000 | tm_6093 | configs/misc/cycle_task.ltx:21733 |
| 093001 | chain | wpn_groza_ves ×– | {+atak_larger_done +sepator_ziv_start -acv_treplo} | reward_random=3,1; reward_money=6000 | tm_6093 | configs/misc/cycle_task.ltx:21744 |
| 093002 | chain | wpn_groza_m3 ×– | {+atak_larger_done +sepator_ziv_start -acv_treplo} | reward_random=3,1; reward_money=7000 | tm_6093 | configs/misc/cycle_task.ltx:21754 |
| 093003 | chain | wpn_groza_m1 ×– | {+atak_larger_done +sepator_ziv_start -acv_treplo} | reward_random=3,1; reward_money=8000 | tm_6093 | configs/misc/cycle_task.ltx:21764 |
| 093004 | chain | wpn_groza_m2 ×– | {+atak_larger_done +sepator_ziv_start -acv_treplo} | reward_random=3,1; reward_money=9000 | tm_6093 | configs/misc/cycle_task.ltx:21774 |
| 093005 | chain | wpn_kiparis ×– | {+atak_larger_done +sepator_ziv_start -acv_treplo} | reward_random=3,1; reward_money=5000 | tm_6093 | configs/misc/cycle_task.ltx:21784 |
| 093006 | chain | wpn_svu ×– | {+atak_larger_done +sepator_ziv_start -acv_treplo} | reward_random=3,1; reward_money=7500 | tm_6093 | configs/misc/cycle_task.ltx:21794 |
| 093007 | chain | wpn_tiss ×– | {+atak_larger_done +sepator_ziv_start -acv_treplo} | reward_random=3,1; reward_money=8000 | tm_6093 | configs/misc/cycle_task.ltx:21804 |
| 093008 | chain | wpn_oc33_sk1 ×– | {+atak_larger_done +sepator_ziv_start -acv_treplo} | reward_random=3,1; reward_money=9000 | tm_6093 | configs/misc/cycle_task.ltx:21814 |
| 093009 | chain | wpn_groza_sn ×– | {+atak_larger_done +sepator_ziv_start -acv_treplo} | reward_item=wpn_m134, af_dummy_indilian, arhara_obman26; reward_info=acv_staffer | tm_6093 | configs/misc/cycle_task.ltx:21824 |

## Вендор 094: story 30177

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 094000 | eliminate_lager | pri_stadium_lair ×– | – | reward_item=ammo_8.6x70_jsp; reward_random=4,1,5,1 | tm_0094 | configs/misc/cycle_task.ltx:21838 |
| 094001 | eliminate_lager | chaes1_kogots ×– | – | reward_item=monolit_exoskeleton; reward_random=2,1,6,1 | tm_0094 | configs/misc/cycle_task.ltx:21845 |
| 094002 | eliminate_lager | labirint_monolit ×– | – | reward_item=wpn_ak12, detector_advances; reward_treasure=true | tm_0094 | configs/misc/cycle_task.ltx:21852 |
| 094003 | eliminate_lager | sar_koridor_monolit ×– | – | reward_item=wpn_peceneg, ammo_7.62x54r; reward_random=5,1,6,1 | tm_0094 | configs/misc/cycle_task.ltx:21858 |
| 094004 | eliminate_lager | bun_patrol2 ×– | – | reward_item=wpn_m60, ammo_7.62x51_box; reward_random=5,1,6,1 | tm_0094 | configs/misc/cycle_task.ltx:21865 |
| 094005 | eliminate_lager | dam_jama_bloodsucker ×– | {+adr_shkatulka_dost_start} | reward_item=wpn_mg42, ammo_7.62x51box; reward_random=5,1,6,1 | tm_0094 | configs/misc/cycle_task.ltx:21872 |
| 094006 | eliminate_lager | upiter_kogots ×– | {+info_angel_start} | reward_item=ammo_23x76_shrap; reward_random=2,1,4,1 | tm_0094 | configs/misc/cycle_task.ltx:21881 |
| 094007 | eliminate_lager | pri_monstr_school_dvor ×– | {+info_angel_start} | reward_item=ammo_17x83; reward_random=2,1,3,1 | tm_0094 | configs/misc/cycle_task.ltx:21890 |
| 094008 | eliminate_lager | zat_monstr6 ×– | {+info_krest_start} | reward_item=ammo_408; reward_random=3,1,6,1 | tm_0094 | configs/misc/cycle_task.ltx:21899 |
| 094009 | kill_stalker | ekolog_zombi_zelen ×– | – | reward_item=ammo_12.7x55_fmj; reward_random=0,1 | tm_2094 | configs/misc/cycle_task.ltx:21908 |
| 094010 | kill_stalker | gar_bandit_respawn_2 ×– | – | reward_item=ammo_12.7x55_ap; reward_random=0,1 | tm_2094 | configs/misc/cycle_task.ltx:21914 |
| 094011 | kill_stalker | stalker_ki_antigas_agent ×– | – | reward_item=ammo_8.6x70_ap, 2; reward_random=6,1 | tm_2094 | configs/misc/cycle_task.ltx:21920 |
| 094012 | kill_stalker | atp_brigada_respawn_2 ×– | – | reward_item=ammo_5.45x39_izomorf; reward_random=7,1 | tm_2094 | configs/misc/cycle_task.ltx:21926 |
| 094013 | kill_stalker | yan_ecolog_respawn_2 ×– | – | reward_item=ammo_7.62x54_izomorf; reward_random=7,1 | tm_2094 | configs/misc/cycle_task.ltx:21933 |
| 094014 | kill_stalker | stalker_bandit_13 ×– | – | reward_item=ammo_9x39_izomorf; reward_random=7,1 | tm_2094 | configs/misc/cycle_task.ltx:21940 |
| 094015 | find_item | money_usa ×3 | – | reward_item=medkit_army, drug_booster; reward_random=2,1 | tm_5094 | configs/misc/cycle_task.ltx:21947 |
| 094016 | find_item | money_euro ×3 | – | reward_item=medkit_scientic, suvorotka; reward_random=3,1 | tm_5094 | configs/misc/cycle_task.ltx:21954 |
| 094017 | find_item | money_usa ×4 | – | reward_item=akkumulytor; reward_random=2,1,4,1 | tm_5094 | configs/misc/cycle_task.ltx:21961 |
| 094018 | find_item | money_euro ×4 | – | reward_item=acumm; reward_random=3,2 | tm_5094 | configs/misc/cycle_task.ltx:21969 |
| 094019 | find_item | bandit_outfit ×– | – | reward_item=part_biomassa_growth; reward_random=1,1 | tm_5094 | configs/misc/cycle_task.ltx:21977 |
| 094020 | find_item | wpn_addon_shtyk_nozh_knife ×– | – | reward_item=part_gnomius; reward_random=2,1,6,1 | tm_5094 | configs/misc/cycle_task.ltx:21985 |
| 094021 | find_item | nebo_exo_outfit ×– | – | reward_item=spleen_rat_plague; reward_random=3,1,4,1 | tm_5094 | configs/misc/cycle_task.ltx:21993 |
| 094022 | find_item | seva_scient_outfit ×– | – | reward_item=mozg; reward_random=3,1 | tm_5094 | configs/misc/cycle_task.ltx:22001 |
| 094023 | find_item | nebo_scientific_outfit ×– | – | reward_item=ammo_23x76_shrap; reward_random=6,1 | tm_5094 | configs/misc/cycle_task.ltx:22009 |

## Вендор 095: story 30175

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 095000 | chain | kolba_pustay ×– | {+lucenko_hd_done +snp_proper70_start_done -acv_treplo} | reward_item=money_euro, 3 | tm_6095 | configs/misc/cycle_task.ltx:22020 |
| 095001 | chain | kolba_orand_poln ×– | {+lucenko_hd_done +snp_proper70_start_done -acv_treplo} | reward_item=money_euro, 4 | tm_6095 | configs/misc/cycle_task.ltx:22028 |
| 095002 | chain | kolba_siniy_poln ×– | {+lucenko_hd_done +snp_proper70_start_done -acv_treplo} | reward_item=money_euro, 5 | tm_6095 | configs/misc/cycle_task.ltx:22036 |
| 095003 | chain | kolba_krasn_poln ×– | {+lucenko_hd_done +snp_proper70_start_done -acv_treplo} | reward_item=money_euro, 6 | tm_6095 | configs/misc/cycle_task.ltx:22044 |
| 095004 | chain | kolba_fiol_poln ×– | {+lucenko_hd_done +snp_proper70_start_done -acv_treplo} | reward_item=scientist_suit_white, wpn_hk417_sk1_otdaca_ves, af_teleport; reward_money=100000; reward_info=acv_laborant | tm_6095 | configs/misc/cycle_task.ltx:22052 |

## Вендор 096: story 30195

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 096000 | find_item | wpn_abakan ×3 | – | reward_item=ammo_7.62x54_7h14, ammo_9x19_7h21 | tm_5096 | configs/misc/cycle_task.ltx:22066 |
| 096001 | find_item | wpn_aek971 ×3 | – | reward_item=ammo_14.5x114_ap, ammo_40sw_ap | tm_5096 | configs/misc/cycle_task.ltx:22073 |
| 096002 | find_item | wpn_ak9 ×3 | – | reward_item=ammo_7.62x54_ap, ammo_12.7x55_fmj | tm_5096 | configs/misc/cycle_task.ltx:22080 |
| 096003 | find_item | wpn_xm8_para_sk2 ×3 | – | reward_item=ammo_8.6x70_jsp, ammo_5.7x28_ap | tm_5096 | configs/misc/cycle_task.ltx:22087 |
| 096004 | find_item | wpn_scar_mk16 ×3 | – | reward_item=ammo_8.6x70_ap, ammo_357_ap_mag | tm_5096 | configs/misc/cycle_task.ltx:22095 |
| 096005 | find_item | wpn_fn_fal ×3 | – | reward_item=ammo_7.62x51_fmj, ammo_10x25_hp | tm_5096 | configs/misc/cycle_task.ltx:22103 |
| 096006 | find_item | wpn_g3sg1 ×3 | – | reward_item=ammo_7.62x51_ap, ammo_5.56x45_gd | tm_5096 | configs/misc/cycle_task.ltx:22111 |
| 096007 | find_item | wpn_vihlop ×3 | – | reward_item=ammo_12.7x108, ammo_500 | tm_5096 | configs/misc/cycle_task.ltx:22119 |
| 096008 | find_item | wpn_mk14 ×3 | – | reward_item=ammo_12.7x55_ap, ammo_gauss | tm_5096 | configs/misc/cycle_task.ltx:22127 |

## Вендор 097: story 402

| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |
|---|---|---|---|---|---|---|
| 097000 | eliminate_lager | yantar2_snork_small2 ×– | {+yan_kill_brain_done} | reward_item=part_zanoza_leg | tm_0097 | configs/misc/cycle_task.ltx:22138 |
| 097001 | eliminate_lager | ros_smart_poltergeist2 ×– | {+bar_deactivate_radar_done} | reward_item=part_biomassa_growth, part_winger_liver | tm_0097 | configs/misc/cycle_task.ltx:22145 |
| 097002 | eliminate_lager | darkscape_dogs_2 ×– | {+yan_kill_brain_done} | reward_item=part_bear_paw, part_vypolzen_hrebet | tm_0097 | configs/misc/cycle_task.ltx:22152 |
| 097003 | eliminate_lager | cave_poltergeist_zentrzal ×– | {+yan_kill_brain_done} | reward_item=part_poltergeist_glas, part_zombie_teeth | tm_0097 | configs/misc/cycle_task.ltx:22159 |
| 097004 | eliminate_lager | x10_door_bloodsucker ×– | {+bar_deactivate_radar_done} | reward_item=part_deathclaw_antler, part_raptor_kogot | tm_0097 | configs/misc/cycle_task.ltx:22166 |
| 097005 | eliminate_lager | agr_u_bloodsucker_2 ×– | {+yan_kill_brain_done} | reward_item=part_carlic_hand, part_zombie_hand, 2 | tm_0097 | configs/misc/cycle_task.ltx:22174 |
| 097006 | eliminate_lager | rad_zombied1 ×– | {+yan_kill_brain_done} | reward_item=part_burer_red_hand | tm_0097 | configs/misc/cycle_task.ltx:22182 |
| 097007 | eliminate_lager | dam_zal_fracture ×– | {+adr_shkatulka_dost_start} | reward_item=spleen_rat_plague, part_plague_hand | tm_0097 | configs/misc/cycle_task.ltx:22190 |
| 097008 | eliminate_lager | bloodsuker_mar2 ×– | {+yan_kill_brain_done} | reward_item=part_nosales_tongue, part_stinger_sting | tm_0097 | configs/misc/cycle_task.ltx:22198 |
| 097009 | eliminate_lager | rosf_monstr9 ×– | {+atp_propusk_shurup_done} | reward_item=part_krovosos_red_jaw, af_buliz, 2 | tm_0097 | configs/misc/cycle_task.ltx:22206 |
| 097010 | eliminate_lager | av_peshera_krovosos_one ×– | {+yan_kill_brain_done} | reward_item=mozg, bezoar | tm_0097 | configs/misc/cycle_task.ltx:22214 |
| 097011 | eliminate_lager | sar_monolith_guard ×– | {+sar_monolith_destroy} | reward_item=af_teleport; reward_random=3,1 | tm_0097 | configs/misc/cycle_task.ltx:22222 |
| 097012 | eliminate_lager | x10_zawal_burer ×– | {+bar_deactivate_radar_done} | reward_item=science_teleport3; reward_random=3,1,6,1 | tm_0097 | configs/misc/cycle_task.ltx:22230 |
| 097013 | eliminate_lager | aes1_fire_machine_bloodsucker2 ×– | {+sar_monolith_destroy} | reward_item=nv_good; reward_random=3,1 | tm_0097 | configs/misc/cycle_task.ltx:22239 |
| 097014 | eliminate_lager | pri_monstr_krayloki ×– | {+info_angel_start} | reward_item=science_teleport, part_burer_red_hand | tm_0097 | configs/misc/cycle_task.ltx:22248 |
| 097015 | eliminate_lager | jup_stalk_depo ×– | {+info_angel_start} | reward_item=science_teleport2, part_parazit, bezoar | tm_0097 | configs/misc/cycle_task.ltx:22256 |
| 097016 | eliminate_lager | lim_mono_one ×– | {+pantera_zadanie2_done} | reward_item=af_teleport, part_plague_hand; reward_random=3,1 | tm_0097 | configs/misc/cycle_task.ltx:22264 |
| 097017 | chain | sguschenka ×10 | {+yan_kill_brain_done -acv_treplo} | reward_item=wpn_browningauto5, science_teleport, science_teleport2, science_teleport3; reward_money=5000; reward_info=acv_sweet | tm_6097 | configs/misc/cycle_task.ltx:22272 |

## Legacy task_manager.ltx

Отдельный исходный список; наличие секции не означает её доступность.

| ID | listed | type | target | parent | source |
|---|---|---|---|---|---|
| tm_eliminate_camp_1 | True | eliminate_lager | gar_bandit_stroyka | trader | configs/misc/task_manager.ltx:212 |
| tm_eliminate_camp_2 | True | eliminate_lager | esc2_st_fabric | trader | configs/misc/task_manager.ltx:228 |
| tm_eliminate_camp_3 | True | eliminate_lager | agr_u_bandits | trader | configs/misc/task_manager.ltx:245 |
| tm_eliminate_camp_4 | True | eliminate_lager | esc2_dogs_lair | trader | configs/misc/task_manager.ltx:260 |
| tm_eliminate_camp_5 | True | eliminate_lager | gar_smart_bandit2 | trader | configs/misc/task_manager.ltx:276 |
| tm_eliminate_camp_6 | True | eliminate_lager | val_smart_bloodsucker_lair_2 | trader | configs/misc/task_manager.ltx:293 |
| tm_find_artefact_1 | True | artefact | af_medusa | trader | configs/misc/task_manager.ltx:308 |
| tm_find_artefact_2 | True | artefact | af_cristall_flower | trader | configs/misc/task_manager.ltx:323 |
| tm_find_artefact_3 | True | artefact | af_night_star | trader | configs/misc/task_manager.ltx:337 |
| tm_find_artefact_4 | True | artefact | af_mincer_meat | trader | configs/misc/task_manager.ltx:352 |
| tm_kill_stalker_1 | True | kill_stalker | gar_bandit_leader | trader | configs/misc/task_manager.ltx:367 |
| tm_kill_stalker_2 | True | kill_stalker | sim_stalker_general | trader | configs/misc/task_manager.ltx:382 |
| tm_kill_stalker_3 | True | kill_stalker | sim_stalker_novice | trader | configs/misc/task_manager.ltx:397 |
| tm_kill_stalker_4 | True | kill_stalker | sim_stalker_veteran_gusarov | trader | configs/misc/task_manager.ltx:411 |
| tm_kill_stalker_5 | True | kill_stalker | sim_stalker_master_diador | trader | configs/misc/task_manager.ltx:425 |
| tm_kill_stalker_6 | True | kill_stalker | sim_stalker_novice | trader | configs/misc/task_manager.ltx:439 |
| tm_find_item_1 | False | find_item | wpn_fort_m1 | trader | configs/misc/task_manager.ltx:453 |
| tm_defend_camp_1 | True | defend_lager | val_smart_bandit_3 | trader | configs/misc/task_manager.ltx:466 |
| tm_monster_part_1 | True | monster_part | mutant_krovosos_jaw | trader | configs/misc/task_manager.ltx:481 |
| tm_monster_part_2 | True | monster_part | mutant_psevdodog_tail | trader | configs/misc/task_manager.ltx:496 |
| barmen_eliminate_camp_1 | True | eliminate_lager | gar_smart_bandit | barman | configs/misc/task_manager.ltx:512 |
| barmen_eliminate_camp_2 | True | eliminate_lager | ros_smart_killers1 | barman | configs/misc/task_manager.ltx:527 |
| barmen_eliminate_camp_4 | True | eliminate_lager | ros_smart_stalker2 | barman | configs/misc/task_manager.ltx:553 |
| barmen_eliminate_camp_5 | True | eliminate_lager | ros_smart_monster1 | barman | configs/misc/task_manager.ltx:568 |
| barmen_eliminate_camp_6 | True | eliminate_lager | agr2_bandit_st | barman | configs/misc/task_manager.ltx:584 |
| barmen_eliminate_camp_7 | True | eliminate_lager | val_snork_lair_1 | barman | configs/misc/task_manager.ltx:599 |
| barmen_find_artefact_1 | True | artefact | af_mincer_meat | barman | configs/misc/task_manager.ltx:615 |
| barmen_find_artefact_2 | True | artefact | af_rusty_kristall | barman | configs/misc/task_manager.ltx:630 |
| barmen_find_artefact_3 | True | artefact | af_night_star | barman | configs/misc/task_manager.ltx:646 |
| barmen_find_artefact_4 | True | artefact | af_electra_flash | barman | configs/misc/task_manager.ltx:660 |
| barmen_find_artefact_5 | True | artefact | af_gold_fish | barman | configs/misc/task_manager.ltx:674 |
| barmen_kill_stalker_1 | True | kill_stalker | agr_ratcatcher | barman | configs/misc/task_manager.ltx:688 |
| barmen_kill_stalker_2 | True | kill_stalker | sim_stalker_veteran | barman | configs/misc/task_manager.ltx:702 |
| barmen_kill_stalker_3 | True | kill_stalker | rad_monolith_master | barman | configs/misc/task_manager.ltx:716 |
| barmen_kill_stalker_4 | True | kill_stalker | sim_stalker_general_upir | barman | configs/misc/task_manager.ltx:730 |
| barmen_kill_stalker_5 | True | kill_stalker | sim_stalker_veteran_vorobey | barman | configs/misc/task_manager.ltx:743 |
| barmen_monster_part_1 | True | monster_part | mutant_flesh_eye | barman | configs/misc/task_manager.ltx:790 |
| barmen_monster_part_2 | True | monster_part | mutant_boar_leg | barman | configs/misc/task_manager.ltx:804 |
| barmen_defend_camp_1 | True | defend_lager | gar_smart_garage | barman | configs/misc/task_manager.ltx:817 |
| barmen_defend_camp_2 | True | defend_lager | agr2_st_factory | barman | configs/misc/task_manager.ltx:831 |
| ecolog_eliminate_lager_1 | True | eliminate_lager | yantar2_snork_small4 | ecolog | configs/misc/task_manager.ltx:848 |
| ecolog_eliminate_lager_2 | True | eliminate_lager | ros_smart_monster2 | ecolog | configs/misc/task_manager.ltx:864 |
| ecolog_find_item_1 | True | find_item | outfit_stalker_m1 | ecolog | configs/misc/task_manager.ltx:879 |
| ecolog_monster_part_1 | True | monster_part | mutant_snork_leg | ecolog | configs/misc/task_manager.ltx:893 |
| ecolog_monster_part_2 | True | monster_part | mutant_flesh_eye | ecolog | configs/misc/task_manager.ltx:908 |
| ecolog_monster_part_3 | True | monster_part | mutant_boar_leg | ecolog | configs/misc/task_manager.ltx:923 |
| ecolog_monster_part_4 | True | monster_part | mutant_psevdodog_tail | ecolog | configs/misc/task_manager.ltx:938 |
| ecolog_monster_part_5 | True | monster_part | mutant_krovosos_jaw | ecolog | configs/misc/task_manager.ltx:953 |
| ecolog_find_artefact_1 | True | artefact | af_fireball | ecolog | configs/misc/task_manager.ltx:969 |
| ecolog_find_artefact_2 | True | artefact | af_gravi | ecolog | configs/misc/task_manager.ltx:983 |
| ecolog_find_artefact_3 | True | artefact | af_medusa | ecolog | configs/misc/task_manager.ltx:998 |
| ecolog_find_artefact_4 | True | artefact | af_electra_moonlight | ecolog | configs/misc/task_manager.ltx:1013 |
| ecolog_find_artefact_5 | True | artefact | af_rusty_sea-urchin | ecolog | configs/misc/task_manager.ltx:1028 |
| dolg_defend_lager_1 | True | defend_lager | gar_dolg_blockpost | dolg | configs/misc/task_manager.ltx:1049 |
| dolg_eliminate_lager_1 | True | eliminate_lager | yan_st_stalker1 | dolg | configs/misc/task_manager.ltx:1065 |
| dolg_eliminate_lager_2 | True | eliminate_lager | gar_nest_flesh | dolg | configs/misc/task_manager.ltx:1081 |
| dolg_eliminate_lager_3 | True | eliminate_lager | mil_lair2 | dolg | configs/misc/task_manager.ltx:1097 |
| dolg_eliminate_lager_4 | True | eliminate_lager | mil_mercs | dolg | configs/misc/task_manager.ltx:1112 |
| dolg_eliminate_lager_5 | True | eliminate_lager | ros_smart_stalker_killers1 | dolg | configs/misc/task_manager.ltx:1128 |
| dolg_eliminate_lager_6 | True | eliminate_lager | ros_smart_stalker2 | dolg | configs/misc/task_manager.ltx:1143 |
| dolg_eliminate_lager_7 | True | eliminate_lager | yan_smart_controler1 | dolg | configs/misc/task_manager.ltx:1158 |
| dolg_eliminate_lager_8 | True | eliminate_lager | mil_village | dolg | configs/misc/task_manager.ltx:1174 |
| dolg_eliminate_lager_9 | True | eliminate_lager | gar_smart_bandit_large_lager | dolg | configs/misc/task_manager.ltx:1188 |
| dolg_eliminate_lager_10 | True | eliminate_lager | gar_smart_monster_lair2 | dolg | configs/misc/task_manager.ltx:1203 |
| dolg_eliminate_lager_11 | True | eliminate_lager | agr2_st_factory | dolg | configs/misc/task_manager.ltx:1218 |
| dolg_eliminate_lager_12 | True | eliminate_lager | ros_smart_stalker_killers1 | dolg | configs/misc/task_manager.ltx:1233 |
| dolg_eliminate_lager_13 | False | eliminate_lager | val_lager_bandits | dolg | configs/misc/task_manager.ltx:1248 |
| dolg_eliminate_lager_14 | True | eliminate_lager | yan_tonnel_snorks | dolg | configs/misc/task_manager.ltx:1262 |
| dolg_kill_stalker_1 | True | kill_stalker | sim_bandit_master_kocherga | dolg | configs/misc/task_manager.ltx:1277 |
| dolg_find_item_1 | True | find_item | wpn_lr300_m1 | dolg | configs/misc/task_manager.ltx:1291 |
| freedom_eliminate_camp_1 | True | eliminate_lager | agr2_st_nii | freedom | configs/misc/task_manager.ltx:1309 |
| freedom_eliminate_camp_2 | True | eliminate_lager | mil_mercs | freedom | configs/misc/task_manager.ltx:1324 |
| freedom_eliminate_camp_3 | True | eliminate_lager | ros_smart_stalker1 | freedom | configs/misc/task_manager.ltx:1339 |
| freedom_eliminate_camp_4 | True | eliminate_lager | gar_dolg_blokpost | freedom | configs/misc/task_manager.ltx:1354 |
| freedom_eliminate_camp_5 | True | eliminate_lager | mil_village_lair | freedom | configs/misc/task_manager.ltx:1369 |
| freedom_eliminate_camp_6 | True | eliminate_lager | mil_lair3 | freedom | configs/misc/task_manager.ltx:1383 |
| freedom_eliminate_camp_7 | True | eliminate_lager | ros_smart_monster5 | freedom | configs/misc/task_manager.ltx:1397 |
| freedom_kill_stalker_4 | True | kill_stalker | sim_stalker_veteran | freedom | configs/misc/task_manager.ltx:1411 |
| freedom_kill_stalker_5 | True | kill_stalker | sim_dolg_master | freedom | configs/misc/task_manager.ltx:1425 |
| freedom_kill_stalker_6 | True | kill_stalker | sim_stalker_master_chuchelo | freedom | configs/misc/task_manager.ltx:1439 |
| freedom_find_item_3 | True | find_item | outfit_specnaz_m1 | freedom | configs/misc/task_manager.ltx:1453 |
| freedom_monster_part_1 | True | monster_part | mutant_boar_leg | freedom | configs/misc/task_manager.ltx:1467 |
| freedom_defend_lager_1 | True | defend_lager | mil_lager | freedom | configs/misc/task_manager.ltx:1482 |
| freedom_defend_lager_2 | True | defend_lager | mil_fblockpost | freedom | configs/misc/task_manager.ltx:1497 |
| tutorial_find_artefact | True | storyline | – | – | configs/misc/task_manager.ltx:1518 |
| tutorial_help_wounded | True | storyline | – | – | configs/misc/task_manager.ltx:1522 |
| esc_help_wounded_from_raid | True | storyline | – | – | configs/misc/task_manager.ltx:1526 |
| esc_blockpost_case_to_trader | True | storyline | – | – | configs/misc/task_manager.ltx:1531 |
| esc_dinamit_to_volk | True | storyline | – | – | configs/misc/task_manager.ltx:1536 |
| esc_defend_lager | True | storyline | – | – | configs/misc/task_manager.ltx:1541 |
| doctor_meet | True | storyline | – | – | configs/misc/task_manager.ltx:1546 |
| garbage_meet_stalker | True | storyline | – | – | configs/misc/task_manager.ltx:1550 |
| gar_kill_boars | True | storyline | – | – | configs/misc/task_manager.ltx:1554 |
| gar_help_dymon | True | storyline | – | – | configs/misc/task_manager.ltx:1560 |
| gar_car_graveyard_quest | True | storyline | – | – | configs/misc/task_manager.ltx:1565 |
| agroprom_get_military_documents | True | storyline | – | – | configs/misc/task_manager.ltx:1570 |
| agr_meet_krot_band | True | storyline | – | – | configs/misc/task_manager.ltx:1575 |
| agroprom_find_gunslinger_cache | True | storyline | – | – | configs/misc/task_manager.ltx:1579 |
| agroprom_find_stalker_phantom | True | storyline | – | – | configs/misc/task_manager.ltx:1583 |
| agr_help_stalkers | True | storyline | – | – | configs/misc/task_manager.ltx:1587 |
| agr_help_krot | True | storyline | – | – | configs/misc/task_manager.ltx:1592 |
| val_come_to_trader | True | storyline | – | – | configs/misc/task_manager.ltx:1597 |
| agr_find_ghost | True | storyline | – | – | configs/misc/task_manager.ltx:1601 |
| val_sos_help | True | storyline | – | – | configs/misc/task_manager.ltx:1605 |
| val_prisoner_help | True | storyline | – | – | configs/misc/task_manager.ltx:1610 |
| val_captive_help | True | storyline | – | – | configs/misc/task_manager.ltx:1615 |
| dar_codedoor_1 | True | storyline | – | – | configs/misc/task_manager.ltx:1620 |
| dar_codedoor_2 | True | storyline | – | – | configs/misc/task_manager.ltx:1624 |
| bar_darklab_documents | True | storyline | – | – | configs/misc/task_manager.ltx:1629 |
| bar_resque_information | True | storyline | – | – | configs/misc/task_manager.ltx:1634 |
| bar_hunter_rifle | True | storyline | – | – | configs/misc/task_manager.ltx:1639 |
| bar_crazy_veterans_quest | True | storyline | – | – | configs/misc/task_manager.ltx:1644 |
| bar_dolg_svoboda_ambush_quest | True | storyline | – | – | configs/misc/task_manager.ltx:1649 |
| bar_x16_documents | True | storyline | – | – | configs/misc/task_manager.ltx:1654 |
| bar_radar_deactivate | True | storyline | – | – | configs/misc/task_manager.ltx:1659 |
| bar_resque_information_2 | True | storyline | – | – | configs/misc/task_manager.ltx:1664 |
| bar_dolg_community_quest | True | storyline | – | – | configs/misc/task_manager.ltx:1668 |
| bar_dolg_base_rules | True | storyline | – | – | configs/misc/task_manager.ltx:1672 |
| bar_darklab_documents2 | True | storyline | – | – | configs/misc/task_manager.ltx:1676 |
| yan_kill_brain_task | True | storyline | – | – | configs/misc/task_manager.ltx:1681 |
| yan_find_scientist | True | storyline | – | – | configs/misc/task_manager.ltx:1686 |
| yan_find_scientist_semenov | True | storyline | – | – | configs/misc/task_manager.ltx:1690 |
| yan_find_vasilyev_task | True | storyline | – | – | configs/misc/task_manager.ltx:1694 |
| yan_find_ghost_task | True | storyline | – | – | configs/misc/task_manager.ltx:1698 |
| yan_provodnik_task | True | storyline | – | – | configs/misc/task_manager.ltx:1702 |
| yan_scientist_return_task | True | storyline | – | – | configs/misc/task_manager.ltx:1707 |
| yan_kill_brain_task_2 | True | storyline | – | – | configs/misc/task_manager.ltx:1711 |
| mil_kill_sniper | True | storyline | – | – | configs/misc/task_manager.ltx:1717 |
| mil_kill_lukash | True | storyline | – | – | configs/misc/task_manager.ltx:1722 |
| mil_blockpost_job | True | storyline | – | – | configs/misc/task_manager.ltx:1727 |
| mil_blockpost_job2 | True | storyline | – | – | configs/misc/task_manager.ltx:1732 |
| mil_mad_job | True | storyline | – | – | configs/misc/task_manager.ltx:1737 |
| mil_lukash_job | True | storyline | – | – | configs/misc/task_manager.ltx:1742 |
| mil_freedom_rg6_task | True | storyline | – | – | configs/misc/task_manager.ltx:1747 |
| mil_courier_job | True | storyline | – | – | configs/misc/task_manager.ltx:1752 |
| mil_hunters_task | True | storyline | – | – | configs/misc/task_manager.ltx:1756 |
| mil_kill_controller | True | storyline | – | – | configs/misc/task_manager.ltx:1760 |
| sar_secret_lab | True | storyline | – | – | configs/misc/task_manager.ltx:1764 |
| sar_monolith | True | storyline | – | – | configs/misc/task_manager.ltx:1768 |
| sar_monolith_destroy | True | storyline | – | – | configs/misc/task_manager.ltx:1772 |
| sar_warlab | True | storyline | – | – | configs/misc/task_manager.ltx:1776 |
| zastava_commander_eliminate_lager | True | eliminate_lager | bar_zastava_dogs_lair | zastava_commander | configs/misc/task_manager.ltx:1783 |
| wolf_eliminate_lager_1 | True | eliminate_lager | esc_bridge_boar | wolf | configs/misc/task_manager.ltx:1798 |
| wolf_eliminate_lager_2 | True | eliminate_lager | esc_flesh_2 | wolf | configs/misc/task_manager.ltx:1813 |
| petrenko_kill_stalker | True | kill_stalker | sim_svoboda_specnaz_prut | petrenko | configs/misc/task_manager.ltx:1829 |
| hunter_eliminate_lager | True | eliminate_lager | mil_hunters_bloodsucker | hunter | configs/misc/task_manager.ltx:1844 |
| lisiy_kill_stalker | True | kill_stalker | sim_stalker_veteran_umnik | lisiy | configs/misc/task_manager.ltx:1859 |
| drunk_dolg_find_item | True | find_item | wpn_abakan_m2 | drunk_dolg | configs/misc/task_manager.ltx:1874 |
| shustriy_find_item | True | find_item | outfit_bandit_m1 | shustriy | configs/misc/task_manager.ltx:1890 |
| mercenary_kill_stalker | True | kill_stalker | sim_stalker_master_master | mercenary | configs/misc/task_manager.ltx:1905 |
