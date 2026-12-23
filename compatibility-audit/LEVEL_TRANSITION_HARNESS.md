# Runtime harness: реальный Cordon level changer + visibility

Файл `level_transition_runtime_probe.py` (отдельно от двух C++ diff). **Агент не применял файл к dev, не запускал игру**. Статический dry-run и compile-only на SHA-verified чистом backup пройдены в обоих вариантах. На момент проверки в живом `bind_actor.script` был установлен другой charger GBox probe; настоящий `--dry-run` правильно отказался при изменённом anchor. После восстановления другого probe нужно повторить `--dry-run` на текущем dev.

## Реальный объект и доказательство safe veto

Первый доступный level нового теста — `l01_escape`, подтверждён последним `is-artefact-new-game.log`: `Loading HOM: .../gamedata/levels/l01_escape/level.hom`.

Используется уже существующий объект `level_changer`, `exit_to_garbage_01` (не создаётся искусственная transition entity). В `gamedata/spawns/all.spawn` две записи с тем же replacement name, поэтому имя само по себе **недостаточно**:

| Запись | Offset | Position | Reject path |
|---|---|---|---|
| Кордон | `0xd2f54` | `(29.3464146, 16.5561962, 686.2416382)` | `esc_way_if_reject` |
| Бар | `0x1ac0c5` | `(361.1300, 7.6900, -472.5400)` | `bar_way_if_reject_to_gar` |

SHA-256 `all.spawn = 6e6d87ebb7ec252f484a779dac6cbf4a953fa64fd57f3321280149a635eca5ae`. Из записи Кордона по структуре `CSE_ALifeLevelChanger::STATE_Read` (`xrServer_Objects_ALife.cpp:1020–1044`) извлечены точные destination IDs 253 (game vertex), 209876 (level vertex), pos `(36.4117432, 0.4812374, -305.8245239)`, ang `(0.0111562451, -0.0002503745, 0.0224392340)`, level/point `L02_Garbage/start_actor_01` и **silent byte=0**. Из-за одного и того же имени общее число записей не равно единице; Python требует оба известных offset, exact SHA и reject path, Lua требует ровно один *онлайн* объект на l01_escape и сверяет center с точностью 0.10. При изменении spawn/level/center или обнаружении другого level changer ближе 30m к center/reject probe отказывает до перемещения актёра.

`actor:set_actor_position` (`script_game_object2.cpp:386–399`) вызывает `ForceTransform` для локального актёра, без сетевого `M_CHANGE_LEVEL`. Помещаем актёра в verified shape CLevelChanger, touch/scheduled update вызывают штатный `CUIGameCustom::ChangeLevel`. Никаких `level.change_level`, packet send, console jump, Yes/confirmation, нового сейва, прямого вызова Lua callback вручную. Даже если veto неверно сработает и появится диалог, probe не подтверждает переход; отдельный runner остановит тест по timeout. Для безопасности запускать **только NEW GAME на dev**, не использовать существующий save (`--LoadSave`).

Проверяется реальный bound-self bool callback before → false, fail void с теми же шестью аргументами. В before преднамеренно меняются `.x` четырёх переданных векторов; fail сравнивает signature с копией до мутации. `patrol("esc_way_if_reject"):point(0)` сверяется с cancel pos. Требуется отсутствие top input receiver и `l01_escape`, перенос актёра на реальный reject position и шесть секунд без повторной пары, после чего маркируется `VETO_PASS`. На завершении актёр перемещается обратно на исходную локальную позицию, проверяется расстояние ≤5m, восстанавливаются штатные callbacks.

## Visibility

Используется исключительно реальный `actor:enemys_see_actor()` на текущем уровне. Проверяется 1-based contiguous Lua table, числовые u16 ID без дублей и `level.object_by_id(id):id()==id` для положительного доказательства. Empty table отдельно фиксируется, но **не** считается полным успехом. Stale ID отмечается и снижает итог до partial. Источник значения — настоящий HUD visibility vector, наполняемый CVisualMemoryManager (enemy relation + detection, `visual_memory_manager.cpp:726–743`). Probe не вызывает `SetActorVisibility` и не подменяет таблицу.

Если видимых врагов нет, `--fixture` разрешает создать **реального** `dog_weak` возле безопасного reject point через ALife `create` на valid level vertex (6–13m). Фикстура не создаётся, если natural visibility уже доказана, нет безопасной вершины или actor health заметно снизилось. Наблюдение ≤8 секунд, health guard, затем отпускается только созданный ID с подтверждением секции `dog_weak`, возвращаем актёра к исходной позиции. Требуется отсутствие этого ID в ALife и visibility после release; fixture-specific positivity фиксируется `VISIBILITY_FIXTURE_POSITIVE`. Если dog не попал в поле зрения и никакой natural live ID не замечен, результат **PARTIAL**. Этот случай честно означает, что для положительного теста нужна ручная игра/контролируемая встреча с врагом; пустой список не доказательство корректного содержания. Автотест проверяет native callbacks с безопасным тестовым veto, а не все боевые правила оригинального Lua binder. Для проверки оригинального `on_before_actor_change_level` с живым боем нужен отдельный обычный gameplay test.

## Команды (запускает главный агент после окончания других probe)

```powershell
$repo = 'C:\2. Git\op-2.2_ix-ray'
$dev = 'D:\2. Games\2. InstalledGames\ОП-2.2. dev'
$probe = Join-Path $repo '.local\agent-staging\level-transitions\level_transition_runtime_probe.py'
$tag = 'levelveto01'  # новый уникальный tag
python $probe --game-root $dev --tag $tag --fixture --dry-run
# Проверить DRY_RUN_OK.
python $probe --game-root $dev --tag $tag --fixture --apply
if ($LASTEXITCODE -ne 0) { throw 'Apply failed' }
try {
    & (Join-Path $repo 'tools\run_dev_newgame_test.ps1') -GameRoot $dev -Bin bin_ixray_local -Tag "op22-$tag" -TimeoutSeconds 200 -StopOnFatal -Execute
    python $probe --game-root $dev --tag $tag --report
} finally {
    python $probe --game-root $dev --tag $tag --restore
}
```

Проверять отдельно копию engine .log/.json в `.local/reports/runtime`: новый мир, нет fatal/Lua exception, вовремя загрузился Cordon, переход не инициирован. Probe report exit=0 только для `RESULT PASS_AUTOMATED_VETO_AND_REAL_VISIBILITY` с проверенной before/fail парой, VETO_PASS, restored binder, real visibility positive, нет `FAIL_EVIDENCE`; exit=2 для корректного veto + неполного visibility. Остальные ошибки/отсутствие proof считаются незавершённым тестом. Скопировать `_appdata_ixray_/op22_level_<tag>.probe` вместе с engine .log/JSON, если нужны evidence.

--apply пишет только один dev binder после syntax check и hash backup в `.local/level-transition-runtime-probe/<tag>`; --restore сравнивает текущий hash с записанным before/after, не перезаписывает несвязанные изменения. Обе операции отказываются при работающем xrEngine/xr_3da. Если runner остановится из-за неожиданного UI/timeout, restore делать после остановки процесса; тест не использует именованные save и не оставляет production-файлов. Game world disposable, локальная позиция/фикстура проверены внутри теста только если он завершился; если engine fatal, нельзя считать in-world cleanup доказанным, поэтому не сохранять этот мир.
