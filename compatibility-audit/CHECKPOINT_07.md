# Контрольная точка 07 — diffMSec и генерация аномалий

23.12.2026, 11:43. Только подтверждённые runtime ошибки.

- `CTime:diffMSec` восстановлен по оригинальному `18099d660`: signed float разница сырых u64 миллисекунд, не `diffSec()*1000`. Новый метод не меняет формат сохранений. C++ diff [patch](../patches/op22-native-time-diffmsec.patch), [метаданные](../patches/NATIVE_TIME_DIFFMSEC.json).
- Сборка прошла за 176 сек, PDB сверены. Отдельная `dev/bin_ixray_diffmsec`. В живом Lua тесте верно +1,-1,0,+1234,-1234; реальный интервал 142141552. Missing diffMSec больше не воспроизводится. Probe восстановлен. [Runtime test 06](../docs/RUNTIME_TEST_06_DIFFMSEC.json). Actor ID 0 зарегистрирован; следующий реальный вызов — создание аномалий `amk_anoms:499 add_shape`.
- `add_shape`: оригинальный OP getter добавляет сферу типа 0 в локальном центре (0,0,0) с float радиусом, сохраняет предыдущие формы. В IX-Ray обе нужные server class наследуют CSE_Shape, добавлен общий метод с push_back и ограничением счётчика packet u8 (255). [Patch](../patches/op22-native-add-shape.patch), [метаданные](../patches/NATIVE_ADD_SHAPE.json). Сборка прошла и реальный state packet подтвердил 0→1 сферу, радиус 4, тип 0, локальный центр 0,0,0. Ошибка отсутствующего add_shape устранена; полные save/load и несколько старых форм ещё проверить. [Runtime test 07](../docs/RUNTIME_TEST_07_ADD_SHAPE.json).

Основная игра не тронута. Полноценная игровая сессия и save/load пока не подтверждены.

Следующий подтверждённый разрыв: `safe_ArtefactInformer` nil в actor net_spawn. Фактический файл `safe_artefactinformer.script`, IX-Ray C++ `auto_load` строго сравнивает имя namespace. Пять mixed-case имён объединены точечной lazy alias совместимостью (6 mock проверок), чтобы сохранить исходные 52 обращения и сохранённые строки таймеров. [Lua patch](../patches/op22-nsafe-aliases.patch). Тест идёт.
