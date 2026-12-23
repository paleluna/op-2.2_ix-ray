# DLTX: отдельный перечень директив override
[Назад](index.md) • [конфигурации](03-config.md)

Найдено 2861 заголовков ![section]/!![section] в двух слоях; 15 в активном слое без найденного обычного базового определения. Это статический поиск; условные include и эффективный препроцессинг нужно проверить в движке. Отдельный отчёт [OP22_DLTX_OVERRIDES.csv](../OP22_DLTX_OVERRIDES.csv) сохраняет все пути, номера строк, операции и наличие совпадающих базовых имён.

В активном mod_system_ixray.ltx наиболее релевантные строки без базового объявления:

| Файл:строка | Директива | Совпадений в активной базе | Совпадений в IX-Ray |
|---|---|---:|---:|
| `configs/mod_system_ixray.ltx:138` | `![outfit_base]` | 0 | 1 |
| `configs/mod_system_ixray.ltx:173` | `![mutant_flesh_eye]` | 0 | 1 |
| `configs/mod_system_ixray.ltx:177` | `![mutant_boar_leg]` | 0 | 1 |
| `configs/mod_system_ixray.ltx:181` | `![mutant_flesh_eye]` | 0 | 1 |
| `configs/mod_system_ixray.ltx:185` | `![mutant_dog_tail]` | 0 | 1 |
| `configs/mod_system_ixray.ltx:189` | `![mutant_psevdodog_tail]` | 0 | 1 |
| `configs/mod_system_ixray.ltx:193` | `![mutant_krovosos_jaw]` | 0 | 1 |
| `configs/mod_system_ixray.ltx:197` | `![mutant_burer_hand]` | 0 | 1 |
| `configs/mod_system_ixray.ltx:201` | `![mutant_zombie_hand]` | 0 | 1 |
| `configs/mod_system_ixray.ltx:205` | `![mutant_snork_leg]` | 0 | 1 |
| `configs/mod_system_ixray.ltx:569` | `![af_base]` | 0 | 1 |
| `configs/mod_system_ixray.ltx:629` | `![ammo_base]` | 0 | 1 |
| `configs/mod_system_ixray.ltx:663` | `![wpn_addon_scope_susat]` | 0 | 1 |
| `configs/mod_system_ixray.ltx:1242` | `![military_commander_outfit]` | 0 | 1 |
| `configs/mod_system_ixray.ltx:1246` | `![military_stalker_outfit]` | 0 | 1 |

Это реальные директивы X-Ray; они не являются обычными `[section]` и не должны ошибочно сопоставляться с ними. Не применять замену всех конфигов автоматически. В частности, ошибку override в последнем журнале уже связываем с конкретными файлами, но C++ exception требует стека.
