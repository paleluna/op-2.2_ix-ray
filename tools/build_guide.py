#!/usr/bin/env python3
"""Build a portable, offline catalog from the OP-2.2 -> IX-Ray repository.

No game installation is accessed unless --dev-root/--original-root is passed
explicitly. Generated JS is intentionally file:// compatible. Only the guide
output directory is written; source files, Git and game data are not changed.
"""
from __future__ import annotations

import argparse
import collections
import hashlib
import json
import re
import subprocess
import sys
import urllib.parse
from pathlib import Path, PurePosixPath
from typing import Any

# Do not leave Python bytecode artifacts in repository tools/ on a guide rebuild.
sys.dont_write_bytecode = True

SCHEMA = 1
SECTIONS = [
    ("home", "Главная", "⌂", "Актуальное состояние, последние этапы и ближайшие задачи."),
    ("launch", "Запуск и установка", "▶", "Запуск, сборка, перенос между компьютерами и инструменты."),
    ("structure", "Устройство проекта", "▤", "Каталоги, файлы и назначение компонентов."),
    ("interface", "Интерфейс и дизайн", "◐", "Главное меню, HUD, инвентарь, КПК, диалоги и текстурные атласы."),
    ("mechanics", "Игровые механики", "✦", "Предметы, экипировка, состояние персонажа, NPC, А-Life и сохранения."),
    ("story", "Сюжет и прохождение", "◇", "Квесты, локации, персонажи, условия и зависимости."),
    ("backlog", "Пользовательские доработки", "⚒", "Идеи, задачи, статусы и история пожеланий."),
    ("testing", "Ошибки и тестирование", "!", "Известные ограничения, реальные проверки, отчёты и регрессии."),
    ("adaptation", "Адаптация IX-Ray", "⚙", "Совместимость Lua/C++, патчи, этапы Wave, производительность."),
    ("knowledge", "База знаний", "▣", "Форматы, инструменты и практические инструкции."),
    ("graphs", "Графы и зависимости", "⊞", "Graphify, связи скриптов, движка и сюжетных зависимостей."),
    ("history", "История проекта", "◷", "Git, контрольные точки, передача проекта и хронология."),
]
SECTION_IDS = {row[0] for row in SECTIONS}
TOP_DIRS = {
    "docs": "Документация и отчёты",
    "compatibility-audit": "Аудит совместимости",
    "pending-candidates": "Кандидаты, исследовательские артефакты и испытания",
    "patches": "Версионированные патчи и манифесты",
    "tests": "Тесты",
    "tools": "Инструменты",
    "graphify-out": "Графы Graphify",
    "bin_decompiled": "Исследование бинарных файлов",
    "packed": "Упакованные части больших графов",
}
STATUS_MAP = {
    "verified": "Проверено", "pass": "Проверено", "passed": "Проверено",
    "partial": "Частично проверено", "pending": "Требует проверки",
    "planned": "Запланировано", "historical": "История", "reference": "Справка",
    "implemented": "Реализовано", "prepared": "Подготовлено", "deferred": "Отложено",
    "blocked": "Заблокировано", "failed": "Не пройдено", "fail": "Не пройдено", "error": "Не пройдено", "unknown": "Не подтверждено",
    "in_progress": "В работе", "idea": "Идея",
    "проверено": "Проверено", "частично проверено": "Частично проверено",
    "отложено": "Отложено", "идея": "Идея", "запланировано": "Запланировано",
    "в работе": "В работе", "ожидает проверки": "Требует проверки",
    "реализовано": "Реализовано", "подготовлено": "Подготовлено",
    "не подтверждено": "Не подтверждено", "сведения": "Справка",
}
TEXT_EXT = {".md", ".txt", ".json", ".jsonl", ".csv", ".py", ".ps1", ".cpp",
            ".h", ".hpp", ".lua", ".script", ".ltx", ".xml", ".patch",
            ".diff", ".inc", ".js", ".css", ".postimage", ".seed", ".expect"}
DOC_EXT = {".md", ".txt"}
CODE_EXT = TEXT_EXT - DOC_EXT - {".json", ".jsonl", ".csv"}
FILE_BODY_CAP = 36_000
DOC_INDEX_CAP = 256 * 1024
REPORT_INDEX_CAP = 64 * 1024
CODE_INDEX_CAP = 3 * 1024
TOTAL_TEXT_BUDGET = 18 * 1024 * 1024
T = dict[str, Any]


def posix(value: str | Path) -> str:
    return str(value).replace("\\", "/")


def url(rel: str) -> str:
    return "../" + urllib.parse.quote(posix(rel), safe="/-._~")


def link(rel: str, label: str | None = None) -> T:
    return {"label": label or PurePosixPath(posix(rel)).name, "href": url(rel)}


def path_item(rel: str, label: str | None = None, scope="repo") -> T:
    return {"label": label or PurePosixPath(posix(rel)).name, "path": posix(rel), "scope": scope}


def run_git(root: Path, *args: str) -> bytes:
    p = subprocess.run(["git", "-C", str(root), *args], stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE, check=False)
    if p.returncode:
        raise RuntimeError("git " + " ".join(args) + ": " + p.stderr.decode("utf-8", "replace"))
    return p.stdout


def repo_files(root: Path) -> list[str]:
    parts = run_git(root, "ls-files", "-z", "--cached").split(b"\0")
    rels = {p.decode("utf-8", "strict") for p in parts if p}
    out = []
    for rel in rels:
        pp = PurePosixPath(rel)
        if pp.is_absolute() or ".." in pp.parts or not pp.parts:
            continue
        if pp.parts[0] in {"guide", ".local", ".git"}:
            continue
        candidate = root.joinpath(*pp.parts)
        # Tracked repository paths only; do not follow a junction/symlink outside it.
        try:
            if candidate.is_file() and candidate.resolve().is_relative_to(root):
                out.append(rel)
        except OSError:
            continue
    return sorted(out, key=lambda x: (x.casefold(), x))


def read_json(path: Path, cap=2 * 1024 * 1024) -> Any:
    try:
        if path.stat().st_size <= cap:
            return json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, UnicodeError, json.JSONDecodeError):
        return None
    return None


def decoded(blob: bytes) -> str:
    for enc in ("utf-8-sig", "cp1251"):
        try:
            return blob.decode(enc)
        except UnicodeError:
            pass
    return blob.decode("utf-8", "replace")


def read_slice(path: Path, cap: int, tail=False) -> tuple[str, bool]:
    """Bound reads; source remains untouched, truncation always explicit."""
    size = path.stat().st_size
    with path.open("rb") as f:
        if size <= cap:
            return decoded(f.read()), True
        if tail:
            f.seek(max(0, size - cap))
            return decoded(f.read(cap)), False
        head = max(0, cap * 2 // 3)
        a = f.read(head)
        f.seek(max(head, size - (cap - head)))
        b = f.read(cap - head)
    return decoded(a) + "\n\n[… середина исходного файла не индексирована …]\n\n" + decoded(b), False


def historical(text: str) -> str:
    """Replace machine-specific well-known roots. Other archival paths remain
    only in explicitly marked archival source excerpts/status receipts."""
    variants = [
        (r"(?i)[A-Z]:(?:\\\\|\\|/)2\.\s*Git(?:\\\\|\\|/)op-2\.2_ix-ray", "<РЕПОЗИТОРИЙ>"),
        (r"(?i)[A-Z]:(?:\\\\|\\|/)git(?:\\\\|\\|/)op-2\.2_ix-ray", "<РЕПОЗИТОРИЙ>"),
        (r"(?i)[A-Z]:(?:\\\\|\\|/)project(?:\\\\|\\|/)(?:ОП|OP)-2\.2\.?\s*dev", "<DEV>"),
        (r"(?i)[A-Z]:(?:\\\\|\\|/)2\.\s*Games(?:\\\\|\\|/)2\.\s*InstalledGames(?:\\\\|\\|/)(?:ОП|OP)-2\.2\.?\s*dev", "<DEV>"),
        (r"(?i)[A-Z]:(?:\\\\|\\|/)2\.\s*Games(?:\\\\|\\|/)2\.\s*InstalledGames(?:\\\\|\\|/)(?:ОП|OP)-2\.2", "<ОРИГИНАЛ>"),
        (r"(?i)[A-Z]:(?:\\\\|\\|/)Users(?:\\\\|\\|/)paleluna", "<ПАПКА_ПОЛЬЗОВАТЕЛЯ>"),
    ]
    for pattern, replacement in variants:
        text = re.sub(pattern, replacement, text)
    return text


def has_machine_path(text: str) -> bool:
    return bool(re.search(r"(?<![\w])[A-Za-z]:(?:\\|/)[^\s]", text))


def excerpt(text: str, lim: int, tail=False) -> str:
    if len(text) <= lim:
        return text
    if tail:
        return "[… старые записи пропущены …]\n\n" + text[-lim:]
    return text[:lim] + "\n\n[… продолжение в исходном файле …]"


def fallback_title(rel: str) -> str:
    # Preserve exact searchable filenames; title derived from name not status.
    return PurePosixPath(rel).name


def md_title(text: str, rel: str, tail=False) -> str:
    for line in text.splitlines()[:80]:
        if line.startswith("# ") and not tail:
            return line[2:].strip()[:180]
    return fallback_title(rel)


def stable_id(rel: str, prefix="file") -> str:
    return prefix + "-" + hashlib.sha256(rel.encode("utf-8")).hexdigest()[:16]


def explicit_status(obj: Any) -> str:
    """Read the recorded evidence first; avoid optimistic guesses from names.

    A PASS with a stated partial/pending gate remains partial. Build/stage and
    static/model-only proofs are prepared, not proof of actual gameplay.
    """
    if not isinstance(obj, dict):
        return "Не подтверждено"
    value = obj.get("status", obj.get("result", obj.get("verdict")))
    if not isinstance(value, str) or not value.strip():
        return "Не подтверждено"
    low = value.casefold()
    if low in STATUS_MAP:
        return STATUS_MAP[low]
    key = re.sub(r"[^a-zа-яё0-9]+", " ", low)
    if any(v in key for v in ("deferred", "отложен")):
        return "Отложено"
    if any(v in key for v in ("inconclusive", "partial", "частич", "cold pending", "cold unverified")):
        return "Частично проверено"
    if any(v in key for v in ("no runtime", "not runtime", "no game launch", "unbuilt",
                               "source only", "source preimage", "static", "model",
                               "stage", "build")):
        # Distinguish proven artifact/build from runtime.
        if any(v in key for v in ("failed", "error", "rejected", "abort")):
            return "Не пройдено"
        return "Подготовлено"
    if any(v in key for v in ("failed", "fatal", "rejected", "abort", "fail ")):
        return "Не пройдено"
    if any(v in key for v in ("not verified", "unverified", "pending", "await",
                               "not infer", "не подтвержден", "not proven")):
        return "Требует проверки"
    if any(v in key.split() for v in ("pass", "verified", "проверено", "confirmed")):
        return "Проверено"
    if "sealed" in key or "prepared" in key:
        return "Подготовлено"
    return "Не подтверждено"


def classify(rel: str) -> tuple[str, str, str]:
    p = PurePosixPath(rel)
    top = p.parts[0]
    low = rel.casefold()
    if top == "graphify-out" or top == "bin_decompiled" or top == "packed" or low.startswith("compatibility-audit/graphify-out/"):
        return "graphs", TOP_DIRS.get(top, "Граф аудита"), TOP_DIRS.get(top, "Граф аудита")
    if low.startswith("compatibility-audit/story_navigation/"):
        sub = ("Локации" if "/locations/" in low else
               "Сюжетные ветки" if "/quest_families/" in low else
               "Квестовые зависимости" if "dependenc" in low else
               "Интерактивная карта и документы")
        return "story", sub, "Сюжетные материалы"
    if top == "patches":
        return "adaptation", "Патчи движка" if "native" in low else "Патчи игровых данных", "Патч"
    if top in {"tests", "pending-candidates"}:
        return "testing", "Проверочные инструменты" if top == "tests" else "Кандидаты и доказательства", TOP_DIRS[top]
    if top == "tools":
        return "knowledge", "Инструменты разработчика", "Инструмент"
    if top == "docs":
        if "handoff" in low or "launch" in low or "build" in low and not "runtime" in low:
            return "launch", "Сборка и передача проекта", "Документация"
        if re.search(r"runtime|verified|pass|test|report|probe", low):
            return "testing", "Результаты тестов", "Отчёт"
        return "adaptation", "Документация адаптации", "Документация"
    if top == "compatibility-audit":
        if "current_work" in low or "latest_verification_matrix" in low or "checkpoint" in low:
            return "adaptation", "Матрица и контрольные точки", "Аудит"
        if "graph" in low or "dependenc" in low:
            return "graphs", "Связи движка и Lua", "Аудит"
        if "ui" in low or "hud" in low or "interface" in low:
            return "interface", "Доказательства интерфейса", "Аудит"
        if "mechanics" in low or "actor" in low or "exo" in low or "terrain" in low:
            return "mechanics", "Исследования механик", "Аудит"
        return "adaptation", "Аудит API и ресурсов", "Аудит"
    if p.name == "Пользовательские доработки.md":
        return "backlog", "Исходный журнал", "Доработки"
    return "structure", "Файлы репозитория", "Файл"


def scalar_details(obj: Any) -> T:
    if not isinstance(obj, dict):
        return {}
    labels = {"status": "Статус в источнике", "result": "Результат в источнике",
              "scope": "Границы проверки", "schema": "Схема",
              "timestamp": "Дата отчёта", "test": "Тест",
              "source_commit": "Базовый коммит", "patch_sha256": "SHA256 патча",
              "game_launched": "Игра запускалась", "gamedata_groups": "Группы игровых данных",
              "patch_files": "Файлы патчей"}
    out = {}
    for key, label in labels.items():
        v = obj.get(key)
        if isinstance(v, (str, bool, int, float)):
            value = "Да" if v is True else "Нет" if v is False else historical(str(v))
            out[label] = value[:1400]
    return out


class TextBudget:
    def __init__(self) -> None:
        self.left = TOTAL_TEXT_BUDGET
        self.full = self.partial = self.metadata = 0

    def allowance(self, cap: int) -> int:
        return min(self.left, cap)

    def spend(self, text: str, full: bool) -> None:
        self.left = max(0, self.left - len(text.encode("utf-8")))
        if full:
            self.full += 1
        else:
            self.partial += 1


def file_entry(root: Path, rel: str, budget: TextBudget) -> T:
    p = root.joinpath(*PurePosixPath(rel).parts)
    size = p.stat().st_size
    ext = p.suffix.lower()
    section, subsection, category = classify(rel)
    entry = {
        "id": stable_id(rel), "title": fallback_title(rel), "section": section,
        "subsection": subsection, "category": category, "priority": "Не задан",
        "status": "Справка", "summary": rel, "paths": [path_item(rel)],
        "links": [link(rel, "Открыть исходный файл")],
        "tags": [PurePosixPath(rel).parts[0], ext.lstrip(".") or "файл"],
        "details": {"Относительный путь": rel, "Размер файла, байт": str(size)},
    }
    text = ""
    is_full = False
    tail = p.name in {"CURRENT_WORK.md", "LATEST_VERIFICATION_MATRIX.md"}
    if ext in DOC_EXT:
        cap = budget.allowance(DOC_INDEX_CAP)
    elif ext in {".json", ".jsonl", ".csv"}:
        # Do not embed graph structures or large CSV indexes: their own viewers
        # and source links are preserved. Small structured evidence remains searchable.
        cap = budget.allowance(REPORT_INDEX_CAP if size <= 512 * 1024 else 0)
    elif ext in CODE_EXT:
        cap = budget.allowance(CODE_INDEX_CAP)
    else:
        cap = 0
    if cap >= 256:
        try:
            text, is_full = read_slice(p, cap, tail)
            text = historical(text)
            budget.spend(text, is_full)
        except OSError:
            text = ""
    if not text:
        budget.metadata += 1
    entry["details"]["Поисковый индекс"] = (
        "Полный текст" if is_full and text else "Фрагменты и метаданные" if text else "Имя и путь; содержимое по ссылке")
    hist_prefix = (
        "Архивный документ: машинные пути в оригинале могут относиться к другой "
        "установке. Используйте относительный путь или настройку корня проекта.\n\n"
        if has_machine_path(text) or "<РЕПОЗИТОРИЙ>" in text or "<DEV>" in text or "<ПАПКА_ПОЛЬЗОВАТЕЛЯ>" in text else "")
    if ext in DOC_EXT and text:
        entry["title"] = md_title(text, rel, tail)
        body = excerpt(text, FILE_BODY_CAP, tail)
        entry["body"] = hist_prefix + ("Показаны самые свежие записи; предыдущие этапы — в исходном журнале.\n\n" if tail else "") + body
        entry["summary"] = (rel + (" · последние записи" if tail else ""))
        if len(text) > FILE_BODY_CAP:
            entry["searchText"] = text  # index includes source omitted from preview
    elif ext in {".json", ".jsonl", ".csv"} and text:
        obj = read_json(p, REPORT_INDEX_CAP) if ext == ".json" else None
        entry["status"] = explicit_status(obj)
        if isinstance(obj,dict):
            value = str(obj.get("priority",""))
            priority = re.match(r"^P([0-3])(?:\b|_)", value, re.I)
            if priority:
                entry["priority"] = "P"+priority[1]
                entry["details"]["Приоритет из источника"] = value
        entry["details"].update(scalar_details(obj))
        entry["body"] = hist_prefix + (
            "Это исходный машинный отчёт или индекс. Статус взят из содержимого, "
            "а не из имени файла. Подготовка/сборка не заменяет проверку в игре.\n\n"
        )
        if isinstance(obj, dict):
            scope = obj.get("scope")
            if isinstance(scope, str):
                entry["body"] += "### Границы доказательства\n\n" + historical(scope)
            # Source key labels help a user identify actual evidence.
            entry["body"] += "\n\n### Поля отчёта\n\n" + ", ".join(str(x) for x in list(obj)[:25]) + "."
        entry["searchText"] = text
    elif ext in CODE_EXT and text:
        entry["body"] = hist_prefix + "Имя, путь и фрагменты кода доступны в поиске; исходник — по ссылке."
        entry["searchText"] = text
    else:
        entry["body"] = "Имя и путь доступны в поиске; содержимое — по ссылке."
    return entry


def entry_priority(rel: str) -> tuple:
    p = PurePosixPath(rel)
    top = p.parts[0]
    ext = p.suffix.lower()
    # Read full docs and useful receipts first; thousands of research/patch source
    # artifacts should not crowd out user-facing documentation.
    if ext in DOC_EXT:
        rank = 0 if top in {"docs", "compatibility-audit"} or len(p.parts) == 1 else 1
    elif ext == ".json" and top in {"docs", "patches", "compatibility-audit"}:
        rank = 2
    elif ext in {".json", ".jsonl", ".csv"}:
        rank = 3
    else:
        rank = 4
    return rank, rel.casefold(), rel


def current_stage(root: Path, rels: list[str]) -> tuple[str | None, T]:
    possibilities = []
    for rel in rels:
        name = PurePosixPath(rel).name
        if not (rel.startswith("docs/") and "NORMAL" in name and "QUALIFIED_STAGE_VERIFIED" in name and name.endswith(".json")):
            continue
        obj = read_json(root / rel, 256 * 1024)
        if not isinstance(obj, dict) or not isinstance(obj.get("native_chain"), dict):
            continue
        wave = re.search(r"WAVE(\d+)", name)
        wave_n = int(wave.group(1)) if wave else -1
        stamp = str(obj.get("timestamp", ""))
        possibilities.append(((wave_n, stamp, 1 if "FULL33_V4" in name else 0, name), rel, obj))
    if not possibilities:
        return None, {}
    _, rel, obj = max(possibilities, key=lambda row: row[0])
    return rel, obj


def stage_label(rel: str | None, obj: T) -> str:
    if not rel:
        return "Контрольная точка не определена"
    bin_info = obj.get("bin", {})
    name = posix(str(bin_info.get("path", ""))).split("/")[-1] if isinstance(bin_info, dict) else ""
    if name:
        label=name.replace("bin_ixray_", "").replace("_", " ")
        label=re.sub(r"\bwave(\d+)\b", lambda m:"Wave"+m[1],label,flags=re.I)
        label=re.sub(r"\bfull(\d+)\b", lambda m:"Full"+m[1],label,flags=re.I)
        label=re.sub(r"\bv(\d+)\b",lambda m:"V"+m[1],label,flags=re.I)
        label=re.sub(r"\bui\b","UI",label,flags=re.I)
        return label
    return PurePosixPath(rel).stem.replace("_", " ")


def pretty_num(x: Any) -> str:
    return f"{x:,}".replace(",", " ") if isinstance(x, int) else str(x)


def home_card(root: Path, rels: list[str], stage_rel: str | None, stage: T, meta: T) -> T:
    links = []
    for rel, label in [(stage_rel, "Последний подтверждённый этап"),
                       ("compatibility-audit/CURRENT_WORK.md", "Журнал работ (последние записи)"),
                       ("compatibility-audit/LATEST_VERIFICATION_MATRIX.md", "Матрица проверок"),
                       ("docs/HANDOFF_WAVE29_RU.md", "Передача проекта"),
                       ("Пользовательские доработки.md", "Пожелания пользователя")]:
        if rel and rel in rels:
            links.append(link(rel, label))
    details = scalar_details(stage)
    native = stage.get("native_chain", {})
    if isinstance(native, dict):
        for k, label in [("groups", "Групп нативных патчей"),
                         ("paths", "Путей исходников"), ("operations", "Последовательных изменений")]:
            if k in native:
                details[label] = pretty_num(native[k])
    body = (
        "Эта энциклопедия собрана из фактических файлов репозитория. "
        "Она различает проверенные в игре механики, подготовленные исходники, "
        "частичные сценарии и отложенные задачи.\n\n"
        "### Текущая контрольная точка\n\n"
        f"**{meta['build']}**\n\n"
        "Последняя квалификация сборки не означает, что вся кампания пройдена. "
        "Смотрите точный статус и границы доказательства в исходном отчёте. "
        "Новых процентов готовности здесь нет.\n\n"
        "### Как пользоваться\n\n"
        "- Откройте раздел слева или введите точное имя файла, API, механики или квеста в поиск.\n"
        "- Для путей DEV и оригинала укажите свои папки в настройках путеводителя.\n"
        "- Большие графы и отчёты открываются отдельно, а не загружаются автоматически.\n"
        "- Избранное и история сохраняются локально, в вашем браузере."
    )
    if isinstance(stage.get("scope"), str):
        body += "\n\n### Границы последнего этапа\n\n" + historical(stage["scope"])
    return {"id": "guide-catalog-home", "title": "Состояние репозитория",
            "section": "home", "subsection": "Текущее состояние проекта",
            "category": "Сводка", "status": explicit_status(stage), "priority": "Не задан",
            "summary": "Автоматическая сводка из контрольной точки, Git и исходных документов.",
            "body": body, "details": details, "links": links,
            "related": [stable_id(rel) for rel in ["compatibility-audit/CURRENT_WORK.md", "compatibility-audit/LATEST_VERIFICATION_MATRIX.md"] if rel in rels]}


def folder_cards(root: Path, rels: list[str]) -> list[T]:
    grouped: dict[str, list[str]] = collections.defaultdict(list)
    for rel in rels:
        pp = PurePosixPath(rel)
        if len(pp.parts) > 1:
            grouped[pp.parts[0]].append(rel)
    rows=[]
    for name in sorted(grouped):
        files=grouped[name]
        children = collections.Counter()
        for rel in files:
            parts=PurePosixPath(rel).parts
            if len(parts)>2:
                children[parts[1]]+=1
        # User sees an actual expandable path inventory through the category and its filter.
        details={"Назначение": TOP_DIRS.get(name, "Папка репозитория"),
                 "Файлов в каталоге (Git)": pretty_num(len(files)),
                 "Подкаталогов первого уровня": pretty_num(len(children))}
        body = TOP_DIRS.get(name, "Папка репозитория") + ".\n\n"
        body += "### Подкаталоги и число файлов\n\n"
        body += "\n".join(f"- {k}: {v}" for k,v in sorted(children.items())[:120]) or "В этом каталоге файлы лежат непосредственно в корне."
        if len(children)>120:
            body += "\n\nПолный перечень файлов доступен через поиск по имени папки."
        rows.append({"id":stable_id(name,"folder"),"title":name+"/","section":"structure",
                     "subsection":"Дерево каталогов","category":"Каталог","status":"Справка",
                     "summary":TOP_DIRS.get(name,"Папка репозитория"),"body":body,
                     "details":details,"paths":[path_item(name,name+"/")],
                     "tags":[name,"каталог","дерево"],"links":[link(name,"Открыть каталог")]})
    return rows


def git_cards(root: Path) -> list[T]:
    # Record real Git history, no invented dates, authors or links. Relative
    # source repo and copied command can work without a network.
    rows=[]
    raw=run_git(root,"log","-n","160","--format=%H%x1f%cI%x1f%s%x1e").decode("utf-8","replace")
    for record in raw.split("\x1e"):
        parts=record.strip("\r\n").split("\x1f",2)
        if len(parts)!=3:
            continue
        commit,date,subject=parts
        if not re.fullmatch(r"[a-f0-9]{40,64}",commit):
            continue
        rows.append({"id":"git-"+commit[:16],"title":subject,"section":"history",
                     "subsection":"Git и Pull Requests","category":"Коммит","status":"История",
                     "summary":commit[:12]+" · "+date,"body":"Запись истории Git. Коммит отражает исходные изменения, а не сам по себе факт прохождения игры.",
                     "details":{"Коммит":commit,"Дата записи":date},
                     "commands":[{"label":"Посмотреть коммит","text":"git show "+commit}],
                     "tags":["git","commit",commit,date]})
    return rows


def task_cards(root: Path, rels: list[str], giver_dataset: T | None = None) -> list[T]:
    rel="compatibility-audit/STORY_NAVIGATION/task_cards.json"
    if rel not in rels:
        return []
    obj=read_json(root/rel, 3*1024*1024)
    if not isinstance(obj,dict) or not isinstance(obj.get("tasks"),dict):
        return []
    giver_dataset=giver_dataset or {}
    lookup=giver_dataset.get("tasks",{})
    rows=[]
    kind_labels={"direct":"Явная привязка NPC к диалогу",
                 "callback":"Косвенная связь через функцию диалога",
                 "logic":"Условная связь через файл логики NPC",
                 "vendor":"Числовой реестр циклических заданий (шаблон)",
                 "legacy":"Старый реестр заданий (доступность не проверена)"}
    for key, t in sorted(obj["tasks"].items()):
        if not isinstance(t,dict):continue
        ident=str(t.get("id",key));label=str(t.get("label",ident))
        family=str(t.get("family","Не определена"));src=t.get("source",[])
        g=lookup.get(ident,{})
        giver=g.get("giver","Квестодатель не установлен по проверенным источникам")
        where=g.get("location","Не подтверждена")
        candidates=g.get("candidates",[])
        raw_profiles=g.get("rawProfiles",[])
        raw_levels=g.get("rawLevels",[])
        verified_starts=[c["condition"] for c in g.get("startFlags",[]) if c.get("evidence",{}).get("verified")]
        target_locations=g.get("targetLocations",[])
        details={"Квестодатель (статические источники)":giver,
                 "Где искать квестодателя":where,
                 "Профили квестодателей (ID)":", ".join(raw_profiles) or "Не установлены",
                 "Локации квестодателей (ID)":", ".join(raw_levels) or "Не установлены",
                 "Локации целей (не квестодатель)":", ".join(l["name"] for l in target_locations) or "Не установлены",
                 "Идентификаторы локаций целей":", ".join(l["id"] for l in target_locations) or "Не установлены",
                 "Идентификатор задания":ident,"Семейство":family,
                 "Стартовые поршни (сверенные)":", ".join(verified_starts) or "Не извлечены из сверенных источников",
                 "Выполнение в игре":"Эта статическая карточка не доказывает runtime-прохождение"}
        paths=[path_item(rel,"Источник карточек")]
        added_paths=set()
        def add_proof(proof,label_override=None):
            if not isinstance(proof,dict) or not proof.get("verified"):return
            path=proof.get("path","")
            if not path or path in added_paths or len(added_paths)>=12:return
            if re.match(r"^[A-Za-z]:|^[/\\]",path) or ".." in PurePosixPath(path).parts:return
            added_paths.add(path)
            line=proof.get("line")
            title=label_override or proof.get("relation","Источник")
            if line is not None:title+=" · строка/смещение "+str(line)
            paths.append(path_item(path,title,"dev"))
        if g.get("taskSource",{}).get("verified"):
            add_proof(g["taskSource"],"Активный XML задания")
            details["Исходная строка"]=str(g["taskSource"]["line"])
        elif isinstance(src,list) and len(src)>=2:
            game_rel=posix(str(src[0]))
            if not game_rel.startswith("gamedata/"):game_rel="gamedata/"+game_rel
            paths.append(path_item(game_rel,"Исторический XML (строка "+str(src[1])+")","original"))
        body=["### Квестодатель\n\n**"+giver+"**",
              "**Где искать:** "+where+".",
              "Квестодатель отделён от NPC, к которому нужно прийти по заданию. "
              "Там, где связь найдена, речь об авторской привязке исходников; NPC может появляться условно, перемещаться или быть недоступен. "
              "Полное прохождение и доступность сейчас проверяются в игре."]
        if giver_dataset and not giver_dataset.get("stageMatches",True):
            body.append("**Внимание:** это проверенный кэш предыдущей сборки. Текущие DEV-файлы пока не сверены.")
        if giver_dataset.get("stageSource"):
            details["Сборка, по которой сверено"]=giver_dataset["stageSource"]
        if candidates:
            body.append("### Варианты и основания")
            for c in candidates[:12]:
                proof_status="сверено" if c.get("verified") else "текущие исходники не совпали/не подтверждены"
                human=c.get("name") or "Русское имя не установлено"
                locs=c.get("locations",[])
                locations=", ".join(l.get("name") if l.get("nameEvidence") else "название не найдено" for l in locs) or "не установлена"
                title="- **"+human+"** · профиль "+c.get("profile","?")+" · "+kind_labels.get(c.get("kind"),"Источник")+" ("+proof_status+")"
                if c.get("dialog"):title+=" · диалог "+c["dialog"]
                if c.get("vendorStoryNumber") is not None:title+=" · Story ID "+str(c["vendorStoryNumber"])+" · вариантов: "+str(c.get("variantCount",0))
                body.append(title+". Авторская локация: "+locations+".")
                for q in c.get("nameEvidence",[]):add_proof(q,"Источник русского имени")
                for q in c.get("evidence",[]):add_proof(q)
                for l in locs:
                    for q in l.get("nameEvidence",[]):add_proof(q,"Русское название локации")
                    for sp in l.get("spawnRecords",[])[:4]:
                        if sp.get("conditions"):
                            body.append("  - Условие появления NPC: "+", ".join(sp["conditions"]))
                        for q in sp.get("evidence",[]):add_proof(q)
            if len(candidates)>12:body.append("Остальные варианты доступны в полном отчёте квестодателей.")
        unresolved=g.get("unresolved",[])
        if unresolved:
            body.append("### Неоднозначные источники")
            body.extend("- "+str(x.get("source","Не установлен"))+": "+str(x.get("reason","Нет доказательства выдачи NPC")) for x in unresolved[:10])
        conditions=g.get("conditions",[])
        if conditions:
            body.append("### Явные условия выдачи (не полный порядок прохождения)")
            for c in conditions[:20]:
                body.append("- "+str(c["condition"]));add_proof(c.get("evidence",{}),"Источник условия")
            if len(conditions)>20:body.append("Остальные условия конкретных вариантов — в полном отчёте.")
        else:
            body.append("### Условия выдачи\n\nНепосредственные условия не извлечены из сверенных источников; это не значит, что квест не имеет условий.")
        if target_locations:
            body.append("### Локации целей — не место выдачи\n\n"+", ".join(l["name"] for l in target_locations)+".")
        producers=t.get("producers",[]) or []
        if producers:
            body.append("### Технические источники запуска (сырой ID)")
            for x in producers:
                if isinstance(x,dict):
                    body.append("- "+str(x.get("source",""))+" · "+str(x.get("trigger_flag","")))
        if t.get("objectives"):
            body.append("### Цели и условия выполнения")
            for objv in t["objectives"]:
                if isinstance(objv,dict):
                    body.append("- "+str(objv.get("id","")))
                    for reln in objv.get("relations",[]):
                        if isinstance(reln,list) and len(reln)>=4:
                            body.append("  - "+str(reln[1])+": "+str(reln[0])+" ("+str(reln[2])+":"+str(reln[3])+")")
        if t.get("callback_item_conditions"):
            body.append("### Предметы и условия")
            body.extend("- "+" · ".join(map(str,x)) for x in t["callback_item_conditions"] if isinstance(x,list))
        if t.get("callback_item_or_money_effects"):
            body.append("### Обнаруженные эффекты")
            body.extend("- "+" · ".join(map(str,x)) for x in t["callback_item_or_money_effects"] if isinstance(x,list))
        links=[link(rel,"Исходная таблица заданий"),link("compatibility-audit/STORY_NAVIGATION/STORY_MAP.html","Интерактивная карта сюжета")]
        if lookup:links.append({"label":"Полный отчёт о квестодателях и доказательствах","href":"data/quest-givers.json"})
        family_file="compatibility-audit/STORY_NAVIGATION/quest_families/"+family+".md"
        if family_file in rels: links.append(link(family_file,"Сюжетная ветка"))
        rows.append({"id":stable_id(ident,"quest"),"title":label,
                     "section":"story","subsection":"Карточки квестов","category":"Квест",
                     "status":"Не подтверждено","priority":"Не задан","summary":giver+" · "+where,
                     "body":"\n\n".join(body),"details":details,"links":links,
                     "paths":paths,"tags":["сюжет","квест",ident,family]+raw_profiles+raw_levels+verified_starts})
    return rows


def load_content(path: Path) -> list[T]:
    out=[]
    for p in sorted(path.glob("*.json"), key=lambda p:p.name.casefold()):
        if p.stat().st_size > 16*1024*1024:
            raise RuntimeError(f"Слишком большой файл содержания: {p.name}")
        obj=json.loads(p.read_text(encoding="utf-8-sig"))
        rows=obj.get("entries") if isinstance(obj,dict) else obj
        if not isinstance(rows,list):
            raise RuntimeError(f"{p.name}: ожидается список или {{entries: [...]}}")
        for row in rows:
            if not isinstance(row,dict):
                raise RuntimeError(f"{p.name}: элемент должен быть объектом")
            out.append(row)
    return out


def normalize(row: T) -> T:
    # Preserve authored fields but require structural data, portable paths and
    # unique IDs (checked independently below). No generated HTML from data.
    row = dict(row)
    for key in ("id","title","section"):
        if not isinstance(row.get(key),str) or not row[key].strip():
            raise RuntimeError(f"Карточка без обязательного поля {key}: {row.get('id')!r}")
    if row["section"] not in SECTION_IDS:
        raise RuntimeError(f"Unknown section {row['section']} in {row['id']}")
    row.setdefault("subsection","Обзор")
    row.setdefault("category","Справка")
    row.setdefault("status","Не подтверждено")
    row["status"]=STATUS_MAP.get(str(row["status"]).strip().casefold(),str(row["status"]).strip())
    row.setdefault("priority","Не задан")
    if not row["priority"]: row["priority"]="Не задан"
    row.setdefault("summary","")
    row.setdefault("body","")
    for key in ("tags","paths","links","commands","related","images"):
        row.setdefault(key,[])
        if not isinstance(row[key],list):
            raise RuntimeError(f"{row['id']}: {key} must be a list")
    return row


def optional_modules(root: Path, output: Path, dev: Path | None, orig: Path | None) -> list[T]:
    result=[]
    # These are sibling, project-owned modules; import only their expected API.
    for module_name, callback in [("guide_backlog","build_backlog"),("guide_gallery","build_gallery"),("guide_user_reports","build_user_reports")]:
        if not Path(__file__).with_name(module_name+".py").is_file():
            continue
        mod=__import__(module_name)
        fn=getattr(mod,callback)
        if module_name=="guide_backlog":
            result.extend(fn(root))
        elif module_name=="guide_user_reports":
            result.extend(fn(root,output))
        else:
            result.extend(fn(root,output,dev_root=dev,original_root=orig))
    return result


def build(root: Path, output: Path, content: Path, dev: Path | None, orig: Path | None) -> T:
    rels=repo_files(root)
    commit=run_git(root,"rev-parse","HEAD").decode("ascii").strip()
    commit_date=run_git(root,"show","-s","--format=%cI","HEAD").decode("utf-8").strip()
    stage_rel,stage=current_stage(root,rels)
    native=stage.get("native_chain",{})
    stats=[{"label":"Файлы репозитория","value":pretty_num(len(rels))}]
    if isinstance(native,dict):
        for key,label in (("groups","Нативные группы"),("paths","Исходные файлы"),("operations","Изменения")):
            if key in native: stats.append({"label":label,"value":pretty_num(native[key])})
    if "gamedata_groups" in stage: stats.append({"label":"Группы gamedata","value":pretty_num(stage["gamedata_groups"])})
    story_rel="compatibility-audit/STORY_NAVIGATION/VERIFICATION_V2.json"
    story=read_json(root/story_rel,256*1024) or {}
    view=story.get("view",{}) if isinstance(story,dict) else {}
    if isinstance(view,dict):
        for key,label in (("view_nodes","Узлы сюжетной карты"),("view_edges","Связи сюжетной карты"),("registered_task_cards","Карточки квестов")):
            if key in view: stats.append({"label":label,"value":pretty_num(view[key])})
    meta={"title":"ОП-2.2 | IX-Ray — КПК проекта","build":stage_label(stage_rel,stage),
          "updated":str(stage.get("timestamp") or commit_date),"commit":commit,
          "stats":stats,"schema":SCHEMA,"stageSource":stage_rel,
          "notice":"Данные из Git и исходных документов; статус не является процентом готовности. Статическая, модельная и игровая проверка различаются. Старые машинные пути помечены как исторические."}
    # Most recent references come from the end of the actual work log. Do not
    # use the historical header as a current status source.
    current_rel="compatibility-audit/CURRENT_WORK.md"
    if current_rel in rels:
        log_text,_ = read_slice(root/current_rel,160*1024,tail=True)
        recent=[]
        for match in reversed(re.findall(r"docs[/\\\\][A-Za-z0-9_.-]+[.]json",log_text)):
            candidate=match.replace("\\","/")
            if candidate in rels and candidate not in recent:
                recent.append(candidate)
            if len(recent)>=6:
                break
        if stage_rel:
            recent=[stage_rel]+[x for x in recent if x!=stage_rel]
        meta["latest"]=[stable_id(x) for x in recent]
        meta["updated"]=commit_date
        meta["stageUpdated"]=str(stage.get("timestamp",""))
    handoffs=[x for x in rels if re.fullmatch(r"docs/HANDOFF_WAVE[0-9]+_RU[.]md",x)]
    if handoffs:
        current_handoff=max(handoffs,key=lambda x:int(re.search(r"WAVE(\d+)",x)[1]))
        text,_=read_slice(root/current_handoff,48*1024)
        match=re.search(r"^##\s+Следующий (?:шаг|тест)[^\n]*\n+(.*?)(?:\n\s*\n|\n##|\Z)",text,flags=re.I|re.M|re.S)
        if match:
            first=historical(match[1]).strip().replace("**","").replace("`","")
            if first:
                meta["next"]=[first[:500],"Сверить точные условия с "+current_handoff]
    curated=load_content(content)
    optional=optional_modules(root,output,dev,orig)
    # User reports and attachments have their own bounded, validated importer.
    # repo_files already excludes guide/, so no JSON/base64 or PNG duplication.
    # The player journal is deliberately not generically indexed: its template
    # above «Записи игрока» is an example, not a bug or searchable actual record.
    json_report_ids=[e["id"] for e in optional if e["id"].startswith("user-report-UR-")]
    manual_report_ids=[e["id"] for e in optional if e["id"].startswith("player-bug-BUG-")]
    journal_card=next((e for e in optional if e["id"]=="guide-player-bug-journal-reference"),{})
    warning_count=int(journal_card.get("details",{}).get("Предупреждения","0"))
    meta["userReports"]={"imported":len(json_report_ids),"manual":len(manual_report_ids),
                         "count":len(json_report_ids)+len(manual_report_ids),
                         "warningCount":warning_count,"ids":json_report_ids+manual_report_ids}
    stats.append({"label":"Записи игрока","value":pretty_num(meta["userReports"]["count"])})
    budget=TextBudget()
    indexable_rels=[rel for rel in rels if rel!="compatibility-audit/PLAYER_BUG_REPORTS.md"]
    file_rows=[file_entry(root,rel,budget) for rel in sorted(indexable_rels,key=entry_priority)]
    giver_dataset={}
    if Path(__file__).with_name("guide_quest_givers.py").is_file():
        from guide_quest_givers import load_or_build_quest_givers
        giver_dataset=load_or_build_quest_givers(root,output,dev,stage_rel,stage)
        giver_counts=giver_dataset.get("counts",{})
        meta["questGivers"]={"status":giver_dataset.get("status"),"stageSource":giver_dataset.get("stageSource"),
                              "stageMatches":giver_dataset.get("stageMatches",False),"counts":giver_counts}
        if giver_counts:
            stats.append({"label":"Квесты с проверенным именем выдающего NPC","value":pretty_num(giver_counts["with_verified_name"])})
    extras=[home_card(root,rels,stage_rel,stage,meta),*folder_cards(root,rels),*git_cards(root),*task_cards(root,rels,giver_dataset)]
    entries=[normalize(row) for row in [*curated,*optional,*extras,*file_rows]]
    ids=set()
    for row in entries:
        if row["id"] in ids:
            raise RuntimeError("Повторяющийся ID: "+row["id"])
        ids.add(row["id"])
    by_sec=collections.defaultdict(list)
    for row in entries: by_sec[row["section"]].append(str(row["subsection"]))
    sections=[]
    for sid,title,icon,desc in SECTIONS:
        labels=list(dict.fromkeys(by_sec[sid]))
        sections.append({"id":sid,"title":title,"icon":icon,"description":desc,
                         "subsections":[{"id":s,"title":s} for s in labels]})
    meta["stats"].extend([{"label":"Карточки путеводителя","value":pretty_num(len(entries))},
                          {"label":"Файлов с полным текстом","value":pretty_num(budget.full)}])
    meta["searchScope"]={"files":len(indexable_rels),"fullTextFiles":budget.full,"excerptFiles":budget.partial,
                         "metadataOnlyFiles":budget.metadata,"indexBudgetBytes":TOTAL_TEXT_BUDGET,
                         "readBytesApprox":TOTAL_TEXT_BUDGET-budget.left,
                         "note":"Полный текст для небольших документов и отчётов; очень большие файлы и исходники индексированы фрагментами или по имени/пути. Все карточки доступны по поиску. Большие графы открываются отдельно."}
    return {"meta":meta,"sections":sections,"entries":entries}


def serialize(data:T, global_name="OP22_GUIDE") -> str:
    js=json.dumps(data,ensure_ascii=False,separators=(",",":"),allow_nan=False)
    # file:// external JS, not inline HTML; additionally escape separators and
    # less-than to protect future inline embedding.
    js=js.replace("<",r"\u003c").replace("\u2028",r"\u2028").replace("\u2029",r"\u2029")
    return "/* Generated by tools/build_guide.py. Edit source data instead. */\nwindow."+global_name+"="+js+";\n"


def main() -> int:
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--repo-root",type=Path,default=Path(__file__).resolve().parents[1])
    ap.add_argument("--output-dir",type=Path)
    ap.add_argument("--content-dir",type=Path)
    ap.add_argument("--dev-root",type=Path,help="Explicit read-only DEV source for gallery")
    ap.add_argument("--original-root",type=Path,help="Explicit read-only original source for gallery")
    args=ap.parse_args()
    root=args.repo_root.resolve()
    output=(args.output_dir or root/"guide").resolve()
    content=(args.content_dir or output/"content").resolve()
    if not (root/".git").exists(): ap.error("repo-root must be a Git checkout")
    if output==root: ap.error("output-dir must be a separate guide folder")
    for path in (args.dev_root,args.original_root):
        if path is not None and not path.is_dir(): ap.error("Explicit game root does not exist: "+str(path))
    # Refuse accidental write into the game installation if explicit source roots were supplied.
    for path in (args.dev_root,args.original_root):
        if path is not None and (output==path.resolve() or output.is_relative_to(path.resolve())):
            ap.error("output-dir cannot be inside game data")
    output.mkdir(parents=True,exist_ok=True)
    (output/"data").mkdir(parents=True,exist_ok=True)
    catalog=build(root,output,content,args.dev_root,args.original_root)
    # The initial catalog does not load source-text fragments. The front-end
    # injects the supplemental script only when the user enters a query.
    supplemental={}
    for entry in catalog["entries"]:
        value=entry.pop("searchText",None)
        if isinstance(value,str) and value:
            supplemental[entry["id"]]=value
    extra_bytes=serialize(supplemental,"OP22_GUIDE_SEARCH").encode("utf-8")
    catalog["meta"]["searchExtra"]="data/search-extra.js"
    catalog["meta"]["searchExtraBytes"]=len(extra_bytes)
    catalog["meta"]["searchExtraSHA256"]=hashlib.sha256(extra_bytes).hexdigest()
    encoded=serialize(catalog).encode("utf-8")
    # Atomic replacement of each generated script; publish the catalog last.
    for filename, payload in (("search-extra.js",extra_bytes),("catalog.js",encoded)):
        target=output/"data"/filename
        tmp=target.with_name(target.name+".tmp")
        tmp.write_bytes(payload)
        tmp.replace(target)
    result={"entries":len(catalog["entries"]),"sections":len(catalog["sections"]),
            "bySection":dict(collections.Counter(e["section"] for e in catalog["entries"])),
            "searchScope":catalog["meta"]["searchScope"],"build":catalog["meta"]["build"],
            "stageSource":catalog["meta"]["stageSource"],
            "sha256":hashlib.sha256(encoded).hexdigest(),"bytes":len(encoded),
            "searchExtraBytes":len(extra_bytes),
            "searchExtraEntries":len(supplemental),
            "searchExtraSHA256":catalog["meta"]["searchExtraSHA256"]}
    print(json.dumps(result,ensure_ascii=False))
    return 0


if __name__=="__main__":
    raise SystemExit(main())
