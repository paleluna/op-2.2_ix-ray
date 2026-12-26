# Кандидаты и исследовательские материалы

**Не использовать как скомплектованную папку готовых правок.** Здесь находятся кандидаты различных волн, промежуточные модели, тестовые сценарии и технические материалы. Слово «candidate» в имени не означает, что сборка была создана или проверена в игре. Некоторые исторические кандидаты позже приняты, другие заменены; ищите конкретный доказательный статус в [сводке](../docs/STATUS_RU.md), [патчах](../patches/README.md) и [первичных отчётах](../docs/INDEX_RU.md).

- Не объединяйте файлы разных кандидатов по совпадению имени.
- Проверяйте `manifest`, хеши исходников и ожидаемые результаты; реальные тестовые запуски нуждаются в отдельном профиле и среде.
- Статусы HOLD/PARTIAL остаются ограничениями до выполнения указанного сценария. Не выдавайте источник, модель или сборку за игровой PASS.

## Как найти текущие кандидаты

- [Wave30 A05](wave30-a05-nightly-exact-source/README.md): 10 native-групп и четыре группы конфигураций, точные переносимые patches / manifests и read-only проверяющий инструмент. A05 собран и прошёл некоторые реальные сценарии.
- [Wave30 A06](wave30-a06-cover-alpha-source-only/README.md): две дополнительные точечные Lua API-дельты поверх A05; A06 собран, проверены узкие API и отдельный новый игровой запуск. Все остальные приёмки смотрите в [состоянии проекта](../docs/STATUS_RU.md); это не канонический набор для установки.
- [Wave30 A07](wave30-a07-legacy-talk-source-only/README.md): точечное восстановление исходного события актёра в диалоге только при соответствующих объявлениях; отдельно собранный и сверенный по чистым данным кандидат, узкий нативный тест событий диалога принят. В новой игре подтверждены вступление, два сохранения, штатный HUD без отладочной панели и 300/0; строгий отчёт PARTIAL, устойчивое качество рендера отдельно HOLD. Восстановление активного предмета и торговля не приняты.
- Старые `wave*` — история исследования. При поиске первичных доказательств открывайте [индекс документации](../docs/INDEX_RU.md); не выбирайте папку только потому, что её имя выглядит новым.

## Историческая заметка (сохранена без изменения исходного смысла)

# Staged only - next session (not applied or built unless explicitly stated)

These are evidence and candidate patches, not a feature-complete release. Exo CSE, network, ownership and movement must be integrated together with genuine weight/persistence/UI support; no server-only deployment. CSE current schema actual vendor baseline + zero-gap candidate proof; disposable actor bread fixture assertion happened before write, cse02 corrected test pending. Native multilingual projection dry-run independently verified, 63,362 possible localized rows, no bulk original resources committed, no live apply. HUD and first ordinary Zvezdochet use fixtures awaiting actual proof; honor strict synchronization/target gates. Trade ultrawide extra candidate static only; exact old source backup retained in agent staging and original installation, not packaged. Do not apply any candidate blindly.
