# Контрольная точка 02 — предложенный патч и handoff

23.12.2026. Только локальные файлы репозитория, никаких commit/push/PR. Исходная игра и dev-копия не изменены.

- Статический аудит из контрольной точки 01 перенесён в `compatibility-audit/`. Все CSV, подробный граф и офлайн-карта сохранены. Сравнительный граф теперь 6 511 узлов / 6 534 связи, обзор 2 068 именованных узлов / 2 091 связь. Отдельные узлы помечают пропатченные предложения и оставшиеся фактические ошибки.
- `patches/op22-lua-dltx.patch`: проектный Lua-адаптер, actor keyboard events, packet matrix и 17 отсутствующих DLTX override-блоков. Четыре изменённых файла; точные SHA256 до/после и обратимость зафиксированы.
- 11 проверок прошли: 4 пары SHA256, 3 Lua 5.1 syntax, mock INI, mock клавиатура и очистка, mock матрица, проверка 17 DLTX блоков. Также `git apply --reverse --check` прошёл. В игру не переносили.
- Выявлен дополнительный ранний факт `CBreakableObject / obj_breakable_s`: отсутствует client Lua userdata при регистрации; native class существует, серверный экспорт macro существует. Не скрывать ошибку, отдельная задача Codex. Это не доказанная первопричина C++ exception.
- Сборка не выполнена: текущий снимок IX-Ray sparse, CMake >=3.26, VS2022/MSVC и отладчик не обнаружены, текущие PDB отсутствуют. Проверены source commit и хеши DLL/EXE. Подготовлены read-only preflight, сценарий сборки в `.local`, воспроизводимые проверки и точное ТЗ для Codex.
- Следующий шаг: установить/подключить полный исходный checkout и toolchain, согласовать перенос overlay только в dev, снять новый символизированный стек, затем реализовать три приоритетных native API.

См. [PREPARATION.md](../docs/PREPARATION.md), [CODEX_HANDOFF.md](../docs/CODEX_HANDOFF.md), [PATCH_TEST_RESULTS.json](../docs/PATCH_TEST_RESULTS.json), [BUILD_PREFLIGHT.json](../docs/BUILD_PREFLIGHT.json). У пользователя полный контроль над Fork и Git.


Дополнение: найден официальный отдельный архив PDB RelWithDebInfo той же CI сборки и извлечены точные GUID/age нынешних PE. Для получения ZIP требуется вход на GitHub; соответствие символов ещё не проверено. См. [PDB_ARTIFACT.md](../docs/PDB_ARTIFACT.md).
