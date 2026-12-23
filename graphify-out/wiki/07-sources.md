# Источники и проверяемые артефакты
[Назад](index.md)

## Локальные файлы
- [OP22-scan.csv](../../outputs/OP22-scan.csv), SHA256 5dcd60e1e4b8b4498ae175dbf2656fb9b9145a94653393f93cc64124e542e0d8: 164 кандидата; анализатор work/ixscan.py.
- [OP22-actor-npc.csv](../../outputs/OP22-actor-npc.csv), SHA256 efd518f2d8b20b624d3345adaaf99e5cb7183f3fe4553728ea9b8dac19f14178: 24 кандидата, 17 в общей таблице.
- [OP22-methods.csv](../../outputs/OP22-methods.csv), SHA256 8b05127796b4f30c612c4bc2ad00e604ce0e2932dcc719072072ceea100e6025: 45 экспортов из исходных бинарников.
- [OP22-test.csv](../../outputs/OP22-test.csv), SHA256 77cefc75f942b02b276350b0bdd48c9e4085177f3e468d02f8d6b3f0e0a99c5d: 8 окон FPS.
- [OP22-Spawner-Fix.zip](../../outputs/OP22-Spawner-Fix.zip), SHA256 c59300a13e63c9f33f259454574f1ef4700c35fa91e004fd46e31dd7184127af: целостность проверена, не запускался и не установлен.
- [Карточка ОП-2.2 (снимок)](../../graphify-op22/project-docs/op22.md), оригинал PROJECT_NOTES/projects/op22/op22.md.
- [Текстовый справочник Lua](../../graphify-op22/project-docs/lua_help.script.txt), из dev; исторический справочник, не документация точных текущих экспортов.
- Последние логи из OP22_DEV/_appdata_ixray_/logs. Три последних: ixray-2026.12.22-16.10.08-local-user.log, ixray-2026.12.22-16.14.57-local-user.log, ixray-2026.12.22-16.16.51-local-user.log. См. [01-status](01-status.md).

## История и источники
Исходный чат Codex [Исследуй распаковку и движок OP-2.2](local-codex-thread), прочитаны все 11 ходов от 22.12.2026. Из него взяты подтверждённые в диалоге результаты (меры, тесты, решения) с оговоркой об отсутствии независимого повторного запуска.
- [IX-Ray upstream](https://github.com/ixray-team/ixray-1.6-stcop), [pinned commit](https://github.com/ixray-team/ixray-1.6-stcop/commit/ebfe2458295a73b4e3e1c011576a5f621f629ce4), [CI build SoC из исходного чата](https://github.com/ixray-team/ixray-1.6-stcop/actions/runs/50899052576).
- [OP2.1-Engine](https://github.com/morrazzzz/OP2.1-Engine) — только сторонняя более ранняя справочная версия.
- [Graphify](https://github.com/Graphify-Labs/graphify) 0.9.132, [инструкции для Codex](https://docs.graphify.com/open-source/agents/codex).
- [Сведения о графе и исходниках](../OP22_GRAPH_README.md), [объём графа](../OP22_GRAPH_COVERAGE.json), [конфигурации](../OP22_CONFIG_COVERAGE.json), [manifest](../../graphify-op22/source_manifest.json).
