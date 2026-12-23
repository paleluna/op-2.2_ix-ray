# Аудит предупреждения CAI_Stalker set_desired_direction

**Итог:** реально наблюдаемая диагностика у шести `esc_specnaz1..6` не является отсутствующим API или доказанным поведением, ломаюшим прохождение. Оригинальный OP-2.2 принимает raw direction, IX-Ray диагностирует неединичный вектор и уже нормализует его. Обе реализации далее нормализуют 2D направление при построении пути. **Не вносить новый normalize-патч, не удалять существующую нормализацию и не заглушать warning массово.** Подтверждена разница в месте нормализации/диагностике; для обычных finite nonzero camp vectors направление эквивалентно, для почти вертикальных/очень малых векторов и path invalidation возможны edge-case различия, не доказанные текущим runtime.

## Реальный Lua источник specnaz

1. `gamedata/spawns/all.spawn`: записи `esc_specnaz1..6` (`0xcc0dc`, `0xcc226`, `0xcc370`, `0xcc4ba`, `0xcc604`, `0xcc74e`) содержат `esc_soldier_specnaz` и `[smart_terrains] esc_specnaz = true`.
2. `gamedata/scripts/gulag_works/gulag_escape.script:1886–1928` назначает шесть job `logic@esc_specnaz_kamp`, `state={0}`. :4037–4043 возвращает 0 до `esc_raid1_start`. Следовательно на новом мире эти NPC camp scheme, что совпадает с логами.
3. `gamedata/configs/misc/gulag_escape.ltx:1408–1414`: `active = kamp@esc_specnaz_kamp`, `center_point = kamp`.
4. `gamedata/scripts/xr_kamp.script:189–206`: при новом camp vertex рассчитывает `pp` рядом с центром camp, выбирает destination vertex, затем строка 202: `self.object:set_desired_direction(vector():sub(level.vertex_position(self.a.pp),level.vertex_position(self.a.pos_vertex)))`. Это разность координат направления к центру, **не обязана иметь длину 1**. Изменение camp vertex приводит к повторной подаче направления. `:1425–1426` минимальный/default camp radius 2.1, что также объясняет неединичную величину обычного displacement. Строки 176/222 отдельно очищают желаемое направление вызовом без аргументов.
5. Проверка actual dev scripts: 33 значимых вызова без аргументов, 12 с выражением, 0 literal nil. One-arg callsites: xr_attendant:207 (нормализует dir либо leader direction), xr_kamp:202 (raw displacement), xr_patrol:594 (`self.dir`, задан vector в :542), xr_punch:57/93, xr_robbers:460/477/508, xr_talker:247 (entity direction), xrs_grenade:478/484 (raw displacement), xrs_medic:244 (`self.dir` задан `npc:direction()` в :225). Остальные warning name в другом runtime могут быть теми же схемами, но не присваивать конкретный callsite без evidence.

## Оригинальный бинарный API

`dev/bin_decompiled/modules/xrGame.dll/pseudocode.c`:

| Адрес | Поведение |
|---|---|
| `180785670` | `set_desired_direction` экспортирован двукратно: функции `180777d70` и `180777c50`. |
| `180777d70` | При cast к CAI_Stalker очищает `movementManager+0x12d` (flag), без направления. |
| `180777c50` | При pointer==NULL также очищает flag. Иначе flag=1 и копирует точно 12 байт raw Fvector в `movementManager+0x10c`; не проверяет length, не нормализует, не логирует warning. При неправильном объекте печатает cannot access movement. |
| `180609330` | Сигнатура/операции совпадают с `CDetailPathManager::init_build`: XZ-проекция start/dest position/direction, start/dest vertices, validation, corrected dest position, затем для обеих 2D directions `(x*x+y*y) >= DAT_180c52ba0` вызывает `18009e030`, иначе ставит `(0,DAT_180c52cb0)`. |
| `18009e030` | `length=sqrtf(x*x+y*y)`, `x/=length`, `y/=length`. |

Прямое чтение PE `.rdata` оригинального `dev/bin/xrGame.dll` (imagebase `0x180000000`): VA `0x180c52ba0`, file offset `0xc511a0`, bytes `6f12833a`, float **0.0010000000474974513**; VA `0x180c52cb0`, offset `0xc512b0`, bytes `0000803f`, float **1.0**. Значит OP не требовал normalized direction у Lua, нормализуя его позднее в траектории, если 2D квадрат длины достаточный.

## IX-Ray

- `.local/ixray-source/src/xrGame/script_game_object3.cpp:877–907`: zero-arg очищает; one-arg при magnitude~0 выводит zero warning, при `!fsimilar(magnitude,1.0f)` выводит указанное non-normalized warning. Независимо от warning копирует вектор, вызывает **существующий** `direction.normalize_safe()` и затем `stalker->movement().set_desired_direction(&direction)`. Это не отказ/THROW для обычной неединичной величины.
- `stalker_movement_manager_base_inline.h:22–24` передаёт в target movement params; `stalker_movement_params_inline.h:38–50` сохраняет значение и `VERIFY(fsimilar(m_desired_direction_impl.magnitude(),1.f))`. Нельзя просто заменить IX код сырым копированием originals — нарушение инварианта.
- `stalker_movement_manager_base.cpp:302–307` переносит desired direction в detail path и включает use_dest_orientation; `detail_path_manager_inline.h:95–98` сравнивает вектор для path actuality.
- `detail_path_manager_smooth.cpp:476–516` `init_build` аналог original: `v2d` XZ, threshold `EPS_L` (xrCore/vector.h:26 = 0.001) и `(0,1)` fallback, нормализует start/dest 2D. Для обычного ненулевого displacement направления одинаково масштабированы: normalized XZ(raw) = normalized XZ(normalized3D(raw)). Разница: very small horizontal components relative to vertical, tiny-length threshold и изменение сравнения magnitude могут дать edge-case различие; текущие specnaz предупреждения не доказывают их.
- Потенциальная отдельная latent несовместимость: оригинал pointer-nil очищает, IX pointer overload обращается к `desired_direction->magnitude()` без nullptr check. В проверенных active OP callsites нет literal nil; `self.dir` источники и заданы. Не смешивать с данными предупреждениями и не исправлять без повода/отдельного теста. Zero direction также отдельно: в просмотренных логах zero предупреждений нет.

## Проверка по существующим runtime logs

`gbox-charger-save.log` строки 863–868,889: 7 предупреждений у esc_specnaz, **нет zero**, затем `32714 objects are successfully saved`, `Game op22_gboxcharger01.scop is successfully saved`, штатный disconnect/Destroying level/Direct3D. `gbox-charger-save.json`: newgame, timeout controlled stop, exit_code=0. Это прямое доказательство, что warning не прерывает выполнение. Ряд других probe logs содержит аналогичные 6–22 warning и отдельный `FATAL ERROR`, но это не доказывает причинность; фатальные ошибки отслеживаются по своим стеку/Description. У `gbox-dirty-load.log` 6, `gbox-ini-load.log` 6, `packet-init-gbox-new-game.log` 6, т.е. повторяется на старте jobs.

## Рекомендация

Отметить `set_desired_direction non-normalized direction` для `esc_specnaz` как **benign compatibility diagnostic**, не как runtime blocker. Не менять глобальный C++ алгоритм и не додумывать изменение camp AI. Если позднее наблюдается реальное неправильное движение/застревание или требуется дословная совместимость для tiny vectors/nil/zero, отдельный dev-only trace должен записать raw vector magnitude/XZ, chosen vertex, movement state и destination heading, сравнить OP и IX. Для текущей задачи больше пользы в настоящих отсутствующих API, нестабильных callsites и фатальных стэках.

Изменений live/dev, сборки, игры, Git write нет. Отдельный diff не создан намеренно: подтверждённое ordinary поведение уже реализовано IX-Ray, а добавление очередной normalization заглушки или глобальное снятие warning не обоснованы.
