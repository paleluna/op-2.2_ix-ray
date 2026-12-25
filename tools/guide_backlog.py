"""Build user-enhancement guide cards directly from the repository Markdown.

Only reads the source; does not change it, rank requests, or infer completion.
"""
from __future__ import annotations

import re
from pathlib import Path
from urllib.parse import quote

SOURCE = "Пользовательские доработки.md"
HEADING = re.compile(r"^(#{2,6})\s+(\d{1,})[.)]\s+(.+?)\s*$")
ANY_HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
FIELD = re.compile(r"^\s*[-*]\s+\*\*(.+?)(?::\*\*|\*\*\s*:)\s*(.*)$")
DATE = re.compile(r"\b\d{1,2}\.\d{1,2}\.\d{4}(?:[,\s]+\d{1,2}:\d{2})?")
REFERENCE = re.compile(r"(?:№\s*|#\s*)(\d{1,})(?!\d)")
TEST_ID = re.compile(r"\bA\d{2,3}[a-z]?\b", re.I)


def _norm(label: str) -> str:
    return re.sub(r"\s+", " ", label.strip().rstrip(":")).casefold()


def parse_requests(text: str) -> list[dict]:
    """Parse numbered Markdown headings and labeled bullet fields, preserving facts."""
    result = []
    current = None
    active_field = None
    for line in text.splitlines():
        numbered = HEADING.match(line)
        if numbered:
            if current is not None:
                result.append(current)
            level, number, title = numbered.groups()
            current = {
                "number": f"{int(number):03d}",
                "title": title.strip(),
                "level": len(level),
                "fields": [],
                "raw": [],
            }
            active_field = None
            continue
        if current is None:
            continue
        heading = ANY_HEADING.match(line)
        if heading and len(heading.group(1)) <= current["level"]:
            result.append(current)
            current = None
            active_field = None
            continue
        current["raw"].append(line)
        field = FIELD.match(line)
        if field:
            label, value = field.groups()
            fields = current["fields"]
            fields.append([label.strip(), value.strip()])
            active_field = len(fields) - 1
        elif active_field is not None and line.strip() and not heading:
            current["fields"][active_field][1] += "\n" + line.strip()
        elif heading:
            active_field = None
    if current is not None:
        result.append(current)
    return result


def _find(fields, *labels):
    names = [_norm(label) for label in labels]
    for name in names:
        for key, value in fields:
            if _norm(key) == name and value.strip():
                return value.strip()
    return "-"


def _category(title: str, explicit: str) -> str:
    if explicit != "-":
        return explicit
    title = title.casefold()
    # Navigation labels, not estimates of severity or status.
    if "сюжет" in title or "фотоаппарат" in title or "прохождени" in title:
        return "Сюжет и тестирование"
    if "упаковк" in title or "сжат" in title:
        return "Ресурсы и упаковка"
    if "текстур" in title or "графическ" in title:
        return "Графика и текстуры"
    if "настройк" in title or "вкладк" in title or "аддон" in title:
        return "Интерфейс и настройки"
    if "оптимиз" in title or "производительност" in title or "загрузк" in title:
        return "Производительность"
    return "Пользовательские доработки"


def _status(value: str) -> tuple[str, str]:
    text = value.casefold()
    # Only use the leading classification, not a clause describing another task.
    first = text.split(";", 1)[0].split(".", 1)[0].split(",", 1)[0]
    if re.search(r"\bотлож(?:ено|ены|ен|ена|ить)\b", first):
        return "Отложено", "Отложенные"
    if first.startswith(("идея", "предложени")):
        return "Идея", "Идеи"
    if first.startswith(("заплан", "план")):
        return "Запланировано", "Запланированные"
    if first.startswith(("в разработк", "в работ", "в процессе", "начат")):
        return "В разработке", "В разработке"
    if first.startswith(("ожидает провер", "требует провер", "на провер")):
        return "Ожидает проверки", "Ожидают проверки"
    if first.startswith(("проверено", "подтверждено")):
        return "Проверено", "Проверенные"
    if first.startswith(("реализовано", "выполнено", "завершено")):
        return "Реализовано", "Реализованные"
    if first.startswith(("частично", "не полностью")):
        return "Частично", "Ожидают проверки"
    if first.startswith(("не выполнено", "не начато", "ожидает")):
        return "Ожидает", "Запланированные"
    return ("Не указан", "Без статуса") if value == "-" else (value, "Прочие статусы")


def _href(path: Path | str) -> str:
    return "../" + quote(str(path).replace("\\", "/"), safe="/")


def _relative_repo_path(repo_root: Path, text: str) -> Path | None:
    candidate = text.strip().replace("\\", "/")
    if not candidate or ":" in candidate or candidate.startswith(("/", "~")):
        return None
    path = Path(candidate)
    if ".." in path.parts:
        return None
    try:
        if (repo_root / path).exists():
            return path
    except OSError:
        pass
    return None


def build_backlog(repo_root: Path | str) -> list[dict]:
    """Generate one card per numbered request. Missing values are '-'.

    The source is not rewritten. Category labels may be inferred for navigation;
    dates, status, priority, implementation and test results are not inferred.
    """
    repo_root = Path(repo_root)
    source = repo_root / SOURCE
    if not source.is_file():
        return []
    requests = parse_requests(source.read_text(encoding="utf-8-sig"))
    known = {request["number"] for request in requests}
    # Search only the small directory of existing official reports, read-only.
    docs = sorted((repo_root / "docs").glob("*.json")) if (repo_root / "docs").is_dir() else []
    output = []
    for request in requests:
        number = request["number"]
        title = request["title"].replace(chr(96), "")
        fields = request["fields"]
        raw = "\n".join(request["raw"]).strip()
        added = _find(fields, "Добавлено", "Дата добавления")
        updated = _find(fields, "Дата последнего изменения", "Последнее изменение", "Обновлено", "Изменено")
        if updated == "-":
            date_matches = re.findall(r"Дополнение(?:\s+пользователя)?\s+(" + DATE.pattern + ")", raw, re.I)
            if date_matches:
                updated = date_matches[-1] + " (явно указано дополнение)"
        desired = _find(fields, "Пожелание пользователя", "Что требуется изменить", "Пожелание", "Требование")
        if desired == "-":
            desired = title
        target = _find(fields, "Как должно работать", "Ожидаемый результат")
        if target == "-" and desired != "-":
            target = desired
        current = _find(fields, "Как работает сейчас", "Текущее состояние", "Отдельный текущий дефект")
        implemented = _find(fields, "Что реализовано", "Реализовано", "Выполнено", "Результат")
        remaining = _find(fields, "Что осталось сделать", "Осталось", "План", "Срок",
                          "Подход после завершения адаптации", "Критерии для проектирования", "Критерии")
        manual = _find(fields, "Инструкция по ручной проверке", "Ручная проверка", "Проверка", "Критерии",
                       "Критерии для проектирования", "Подход после завершения адаптации",
                       "Фиксация каждой ошибки")
        original_status = _find(fields, "Статус")
        status, subsection = _status(original_status)
        explicit_priority = _find(fields, "Приоритет")
        priority = explicit_priority if explicit_priority != "-" else "Не указан"
        category = _category(title, _find(fields, "Категория"))
        affected = _find(fields, "Какие файлы затрагивает", "Файлы", "Затронутые файлы")
        before_after = _find(fields, "Скриншоты до и после", "Скриншоты")
        history = _find(fields, "История изменений", "История")
        if history == "-" and updated != "-":
            history = updated
        reference_ids = list(dict.fromkeys(f"{int(value):03d}" for value in REFERENCE.findall(title + "\n" + raw)))
        related = [f"backlog-{value}" for value in reference_ids if value in known and value != number]
        paths = [{"label": "Исходный список доработок", "path": SOURCE, "scope": "repo"}]
        links = [{"label": "Исходный список пожеланий", "href": _href(SOURCE)}]
        explicit_paths = []
        seen_paths = {SOURCE.casefold()}
        for token in re.findall(r"\x60([^\x60\r\n]+)\x60", raw):
            local_path = _relative_repo_path(repo_root, token)
            if local_path is not None:
                normalized = local_path.as_posix()
                if normalized.casefold() not in seen_paths:
                    seen_paths.add(normalized.casefold())
                    explicit_paths.append(normalized)
                    paths.append({"label": normalized, "path": normalized, "scope": "repo"})
                    links.append({"label": normalized, "href": _href(normalized)})
            elif re.match(r"^gamedata(?:[/\\]|$)", token, re.I) and not re.search(r"[:.]{2}", token):
                normalized = token.replace("\\", "/")
                if normalized.casefold() not in seen_paths:
                    seen_paths.add(normalized.casefold())
                    explicit_paths.append(normalized)
                    paths.append({"label": normalized + " (упомянуто в пожелании, не список изменённых файлов)",
                                  "path": normalized, "scope": "dev"})
        # The request may explicitly name an official receipt such as A63.
        # Link matching historical reports by that ID, not arbitrary Wave matches.
        reports = []
        for test_id in dict.fromkeys(TEST_ID.findall(raw)):
            rx = re.compile(r"(?:^|_)" + re.escape(test_id) + r"(?:_|\.|$)", re.I)
            for report in docs:
                if rx.search(report.name):
                    rel = report.relative_to(repo_root).as_posix()
                    if rel not in reports:
                        reports.append(rel)
                        links.append({"label": "Упомянутый отчёт " + test_id + ": " + report.name,
                                      "href": _href(rel)})
        explicit_report = _find(fields, "Связанные ошибки и патчи", "Патчи", "Связанные ошибки")
        report_summary = explicit_report
        if reports:
            prefix = "" if explicit_report == "-" else explicit_report + "\n"
            report_summary = prefix + "Отчёты, найденные по явным идентификаторам тестов: " + ", ".join(reports)
        body_parts = [
            ("Дата добавления", added),
            ("Дата последнего изменения", updated),
            ("Что требуется изменить", desired),
            ("Как работает сейчас", current),
            ("Как должно работать", target),
            ("Файлы, которые затрагивает доработка", affected),
            ("Что реализовано", implemented),
            ("Что осталось сделать / план и критерии", remaining),
            ("Скриншоты до и после", before_after),
            ("Ручная проверка", manual),
            ("Связанные ошибки и патчи", report_summary),
            ("История изменений", history),
            ("Статус в исходном списке", original_status),
        ]
        # Preserve every labeled source field that may contain context not captured above.
        text_sections = [f"## {label}\n{value}" for label, value in body_parts]
        text_sections.append("## Полная запись из исходного списка\n" + (raw or "-"))
        text_sections.append("## Примечание о данных\n"
                             "Знак «-» означает, что соответствующее поле не заполнено в источнике. "
                             "Категория служит для навигации. Статус и приоритет не повышаются автоматически "
                             "на основании количества патчей или тестов.")
        if explicit_paths and affected == "-":
            text_sections.append("## Упомянутые пути\n" + "\n".join("- " + path for path in explicit_paths))
        summary = desired if desired != "-" else (target if target != "-" else title)
        summary = re.sub(r"\s+", " ", summary).strip()
        if len(summary) > 240:
            summary = summary[:237] + "..."
        entry = {
            "id": "backlog-" + number,
            "title": f"№{number}. {title}",
            "section": "backlog",
            "subsection": subsection,
            "category": category,
            "status": status,
            "priority": priority,
            "summary": summary,
            "body": "\n\n".join(text_sections),
            "details": {
                "Номер": number,
                "Категория": category,
                "Приоритет": priority,
                "Статус": original_status,
                "Добавлено": added,
                "Последнее изменение": updated,
                "Исходный файл": SOURCE,
            },
            "tags": ["доработки", "пожелания пользователя", category, number, title],
            "paths": paths,
            "commands": [],
            "links": links,
            "related": related,
            "images": [],
        }
        output.append(entry)
    return output
