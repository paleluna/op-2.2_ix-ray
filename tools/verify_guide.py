#!/usr/bin/env python3
"""Read-only validation of the generated offline OP-2.2 → IX-Ray guide."""
from __future__ import annotations

import argparse
import base64
import binascii
import hashlib
import json
import re
import sys
from collections import Counter
from datetime import datetime
from html.parser import HTMLParser
from pathlib import Path, PureWindowsPath
from urllib.parse import unquote, urlsplit

SECTION_IDS = {
    "home", "launch", "structure", "interface", "mechanics", "story",
    "backlog", "testing", "adaptation", "knowledge", "graphs", "history",
}
GALLERY_IDS = {"gallery-ui-menu-ramka", "gallery-ui-menu-move", "gallery-mainmenu-atlas", "gallery-ui-workflow"}
ABSOLUTE_WINDOWS = re.compile(r"(?i)(?:^|[\"'\s=])(?:[a-z]:[/\\]|\\\\)")
PERSONAL_MACHINE_PATH = re.compile(r"(?i)\b[a-z]:[/\\](?:Users[/\\]|2\. Git[/\\])")


def read_js_assignment(path: Path, variable: str) -> dict:
    """Parse one data assignment without executing any JavaScript."""
    text = path.read_text(encoding="utf-8-sig")
    match = re.search(r"\bwindow\." + re.escape(variable) + r"\s*=\s*", text)
    if not match:
        raise ValueError(f"Нет присваивания window.{variable} в {path.name}.")
    raw = text[match.end():]
    data, end = json.JSONDecoder().raw_decode(raw)
    if raw[end:].strip().rstrip(";").strip():
        raise ValueError("Непредусмотренный JavaScript после данных каталога.")
    if not isinstance(data, dict):
        raise ValueError("Каталог должен быть объектом JSON.")
    return data


def read_catalog(path: Path) -> dict:
    return read_js_assignment(path, "OP22_GUIDE")


def _inside(path: Path, parent: Path) -> bool:
    try:
        path.resolve().relative_to(parent.resolve())
        return True
    except (ValueError, OSError):
        return False


def _portable_path(path: str) -> bool:
    if not path or path.startswith(("/", "\\", "~")):
        return False
    if PureWindowsPath(path).is_absolute() or ":" in path:
        return False
    return ".." not in path.replace("\\", "/").split("/")



REPORT_ID = re.compile(r"UR-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\Z")
REPORT_TEXT_FIELDS = (
    "title", "description", "steps", "actual", "expected", "build",
    "location", "repeat", "save", "log",
)
REPORT_REQUIRED = {"schema", "id", "created_at", "updated_at", "type", "title"}
REPORT_FIELDS = set(REPORT_TEXT_FIELDS) | {
    "schema", "id", "created_at", "updated_at", "type", "attachments",
}
REPORT_MIMES = {"image/png": "png", "image/jpeg": "jpg", "image/webp": "webp"}


def _image_payload(data_url: str, mime: str, size: int) -> bytes:
    """Check original report screenshot bytes without logging or displaying them."""
    if mime not in REPORT_MIMES or type(size) is not int or not 0 < size <= 5 * 1024**2:
        raise ValueError("Недопустимый формат или размер изображения.")
    prefix = "data:" + mime + ";base64,"
    if not isinstance(data_url, str) or not data_url.startswith(prefix):
        raise ValueError("Изображение не является ожидаемым локальным data URL.")
    if len(data_url) > len(prefix) + ((size + 2) // 3) * 4:
        raise ValueError("Длина data URL превышает заявленную.")
    try:
        payload = base64.b64decode(data_url[len(prefix):], validate=True)
    except (ValueError, binascii.Error):
        raise ValueError("Некорректное Base64-изображение.") from None
    if len(payload) != size:
        raise ValueError("Размер скриншота не совпадает с заявленным.")
    header_valid = (
        mime == "image/png" and payload.startswith(b"\x89PNG\r\n\x1a\n")
        or mime == "image/jpeg" and payload.startswith(b"\xff\xd8\xff")
        or mime == "image/webp" and len(payload) >= 12 and payload[:4] == b"RIFF" and payload[8:12] == b"WEBP"
    )
    if not header_valid:
        raise ValueError("Заголовок изображения не соответствует MIME.")
    return payload


def _report_timestamp(value):
    if not isinstance(value, str) or "T" not in value:
        raise ValueError("Некорректная дата ISO в исходной записи.")
    date = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if date.tzinfo is None:
        raise ValueError("В исходной дате отсутствует часовой пояс.")
    return date


def read_report_record(path: Path) -> tuple[dict, list[dict]]:
    """Read, independently validate and hash source metadata and attachments."""
    if path.is_symlink() or path.stat().st_size > 22 * 1024**2:
        raise ValueError("JSON слишком велик.")
    record = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(record, dict) or not REPORT_REQUIRED.issubset(record) or not set(record).issubset(REPORT_FIELDS):
        raise ValueError("Набор полей записи не соответствует схеме op22-user-report-v1.")
    rid = record.get("id")
    if record.get("schema") != "op22-user-report-v1" or not isinstance(rid, str) or not REPORT_ID.fullmatch(rid):
        raise ValueError("Некорректная схема или идентификатор записи.")
    if path.name != rid + ".json":
        raise ValueError("Имя файла не соответствует ID записи.")
    if record["type"] not in {"idea", "planned", "bug", "incorrect"}:
        raise ValueError("Неизвестный тип записи.")
    if any(not isinstance(record.get(field, ""), str) for field in REPORT_TEXT_FIELDS) or not record["title"].strip():
        raise ValueError("Некорректные текстовые поля записи.")
    if _report_timestamp(record["updated_at"]) < _report_timestamp(record["created_at"]):
        raise ValueError("Дата изменения предшествует созданию.")
    attachments = record.get("attachments", [])
    if not isinstance(attachments, list) or len(attachments) > 5:
        raise ValueError("Недопустимый список изображений (максимум 5).")
    expected = []
    total = 0
    for attachment in attachments:
        if not isinstance(attachment, dict) or set(attachment) != {"name", "mime", "size", "dataUrl"}:
            raise ValueError("Некорректные метаданные вложения.")
        name, mime, size = (attachment[key] for key in ("name", "mime", "size"))
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Имя изображения должно быть строкой.")
        payload = _image_payload(attachment["dataUrl"], mime, size)
        total += len(payload)
        if total > 15 * 1024**2:
            raise ValueError("Суммарный размер скриншотов больше 15 МиБ.")
        expected.append({"sha256": hashlib.sha256(payload).hexdigest(),
                         "mime": mime, "size": size, "ext": REPORT_MIMES[mime]})
    # The canonical importer additionally validates exact image chunk structure,
    # strict JSON keys/control characters and field length bounds, without writing.
    from guide_user_reports import read_report as importer_read_report
    importer_read_report(path)
    return record, expected


def _source_relative(link: str) -> str:
    """Normalize a guide-relative source reference without following a URL."""
    try:
        parts = urlsplit(link.replace("\\", "/"))
    except (ValueError, AttributeError):
        return ""
    if parts.scheme or parts.netloc:
        return ""
    path = unquote(parts.path)
    if path.startswith("../guide/"):
        path = path[len("../guide/"):]
    if path.startswith("guide/"):
        path = path[len("guide/"):]
    if path.startswith("./"):
        path = path[2:]
    return path


def verify_user_reports(repo_root, guide_root, entries_by_id, error, warn, counts, meta):
    """Check that existing source reports are imported once and screenshots match."""
    expected = {}
    seen = set()
    # The source repository is primary; staging may contain a verified copy or
    # a separate generated guide. Identical bytes in both are not two reports.
    for directory, anchor in ((repo_root / "guide" / "user-reports", repo_root),
                              (guide_root / "user-reports", guide_root)):
        directory_id = directory.resolve()
        if directory.exists() and (directory.is_symlink() or not _inside(directory_id, anchor)):
            error("Небезопасный путь к пользовательским отчётам.")
            continue
        if directory_id in seen:
            continue
        seen.add(directory_id)
        if not directory.is_dir():
            continue
        for path in sorted(directory.glob("*.json")):
            try:
                if not _inside(path, directory_id):
                    raise ValueError("Исходный JSON вне папки user-reports.")
                record, attachments = read_report_record(path)
                rid = record["id"]
                source_sha = hashlib.sha256(path.read_bytes()).hexdigest()
                if rid in expected:
                    if source_sha != expected[rid]["source_sha"]:
                        error(f"{path.name}: разные исходные файлы имеют один ID.")
                    continue
                expected[rid] = {"filename": path.name, "source_sha": source_sha,
                                 "record": record, "attachments": attachments}
            except (OSError, ValueError, TypeError, ImportError, json.JSONDecodeError):
                # Do not echo the original text, paths from the report or screenshots.
                error(f"{path.name}: некорректный исходный JSON пользовательского отчёта. См. правила схемы.")
    actual = {entry_id for entry_id in entries_by_id if entry_id.startswith("user-report-")}
    expected_ids = {"user-report-" + rid for rid in expected}
    missing = expected_ids - actual
    extra = actual - expected_ids
    if missing:
        error("Нет карточек для исходных сообщений: " + ", ".join(sorted(missing)))
    if extra:
        error("Карточки без действительного исходного JSON: " + ", ".join(sorted(extra)))

    image_count = 0
    for rid, wanted in expected.items():
        entry_id = "user-report-" + rid
        entry = entries_by_id.get(entry_id)
        if not entry:
            continue
        if entry.get("title") != wanted["record"]["title"].strip() or entry.get("section") != "backlog":
            error(f"{entry_id}: заголовок или раздел не соответствует исходному сообщению.")
        if (entry.get("details") or {}).get("Проверка разработчиком") != "Не проводилась":
            error(f"{entry_id}: импортированный отчёт ошибочно представлен как результат технической проверки.")
        source_reference = "user-reports/" + wanted["filename"]
        found_source = any(_source_relative(link.get("href", "")) == source_reference
                           for link in entry.get("links") or [] if isinstance(link, dict))
        if not found_source:
            error(f"{entry_id}: нет ссылки на собственный исходный JSON.")
        imgs = entry.get("images") or []
        if not isinstance(imgs, list) or len(imgs) != len(wanted["attachments"]):
            error(f"{entry_id}: количество превью не совпадает с вложениями исходного сообщения.")
            continue
        for image, attachment in zip(imgs, wanted["attachments"]):
            if not isinstance(image, dict):
                error(f"{entry_id}: некорректное описание превью.")
                continue
            src = image.get("src", "")
            try:
                if not isinstance(src, str):
                    raise ValueError
                if src.startswith("data:"):
                    payload = _image_payload(src, attachment["mime"], attachment["size"])
                else:
                    parts = urlsplit(src.replace("\\", "/"))
                    if parts.scheme or parts.netloc:
                        raise ValueError
                    rel = unquote(parts.path)
                    filename = PureWindowsPath(rel).name
                    expected_name = re.escape(rid) + r"-\d{2}-" + attachment["sha256"][:16] + r"\." + attachment["ext"]
                    if not rel.startswith("previews/user-reports/") or not re.fullmatch(expected_name, filename):
                        raise ValueError
                    path = (guide_root / rel).resolve()
                    if not _inside(path, guide_root / "previews" / "user-reports") or not path.is_file():
                        raise ValueError
                    if path.stat().st_size != attachment["size"]:
                        raise ValueError
                    payload = path.read_bytes()
                if hashlib.sha256(payload).hexdigest() != attachment["sha256"]:
                    raise ValueError
                # Metadata is part of the current generated preview contract.
                for field in ("sha256", "mime", "size"):
                    if image.get(field) != attachment[field]:
                        raise ValueError
                image_count += 1
            except (OSError, ValueError, TypeError):
                error(f"{entry_id}: превью не соответствует исходному снимку.")

    counts["user_report_sources"] = len(expected)
    counts["user_report_cards"] = len(actual)
    counts["user_report_previews"] = image_count

    # The canonical manual parser excludes the template and copied empty blocks.
    manual_file = repo_root / "compatibility-audit" / "PLAYER_BUG_REPORTS.md"
    wanted_manual = set()
    if manual_file.is_file():
        try:
            from guide_user_reports import manual_entries
            manual_rows, manual_warnings = manual_entries(repo_root)
            wanted_manual = {entry["id"] for entry in manual_rows}
            if manual_warnings:
                error("Ручной журнал содержит предупреждения импорта; требуется проверить исходные записи.")
        except (OSError, ValueError, ImportError):
            error("Не удалось прочитать ручной журнал игровых ошибок.")
        for journal_id in ("guide-player-bug-journal-reference", "guide-player-bug-journal-backlog"):
            if journal_id not in entries_by_id:
                error("Нет обязательной карточки исходного журнала: " + journal_id)
    actual_manual = {entry_id for entry_id in entries_by_id if re.fullmatch(r"player-bug-BUG-\d+", entry_id)}
    if wanted_manual != actual_manual:
        error("Карточки ручных сообщений не совпадают с фактическими записями игрока.")
    counts["manual_bug_reports"] = len(actual_manual)
    report_meta = meta.get("userReports") if isinstance(meta, dict) else None
    if not isinstance(report_meta, dict):
        error("В каталоге отсутствует сводка импорта пользовательских отчётов.")
    else:
        ids = report_meta.get("ids")
        combined = actual | actual_manual
        if (report_meta.get("imported") != len(actual)
                or report_meta.get("manual") != len(actual_manual)
                or report_meta.get("count") != len(combined)
                or not isinstance(ids, list)
                or len(ids) != len(combined)
                or set(ids) != combined):
            error("Сводка импорта пользовательских отчётов не соответствует карточкам.")
        if report_meta.get("warningCount") != 0:
            error("Генератор сообщил о пропущенных пользовательских отчётах; проверить журнал импорта.")


class HTMLAssets(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.refs = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in {"script", "img", "iframe", "source", "video", "audio", "embed"}:
            if "src" in attrs:
                self.refs.append((tag, attrs["src"]))
        if tag == "link" and attrs.get("href") and any(
            x in attrs.get("rel", "").lower() for x in ("stylesheet", "icon", "preload", "prefetch", "modulepreload")
        ):
            self.refs.append((tag, attrs["href"]))


def verify(repo_root: Path, guide_root: Path, require_menu_previews: bool = False) -> dict:
    errors, warnings = [], []
    counts = Counter()

    def error(msg):
        errors.append(str(msg))

    def warn(msg):
        warnings.append(str(msg))

    def local_href(url, context, *, asset=False):
        if not isinstance(url, str) or not url.strip():
            error(f"{context}: пустая или некорректная ссылка.")
            return None
        url = url.strip()
        if url.startswith("#"):
            if asset:
                error(f"{context}: ресурс не может быть ссылкой на якорь.")
            return None
        if url.startswith("data:") and asset and url.startswith("data:image/"):
            return None
        # Treat backslashes as Windows separators for validation; file:// paths are never generated.
        parts = urlsplit(url.replace("\\", "/"))
        if parts.scheme or parts.netloc:
            if asset:
                error(f"{context}: внешний ресурс недопустим для offline-режима ({url}).")
            elif parts.scheme not in {"https", "http"} or not parts.netloc:
                error(f"{context}: запрещённая или непереносимая ссылка ({url}).")
            else:
                counts["external_links"] += 1
            return None
        path = unquote(parts.path)
        if not path:
            error(f"{context}: ссылка на пустой путь.")
            return None
        if path.startswith(("/", "\\")) or PureWindowsPath(path).is_absolute() or ":" in path:
            error(f"{context}: абсолютный путь недопустим ({url}).")
            return None
        physical = (guide_root / path).resolve()
        if _inside(physical, guide_root):
            # Real staged generated asset, not the copy in the current repository.
            target = physical
        else:
            # Resolve ../docs etc using the *logical* guide directory in repo,
            # even if we validate an isolated staging output.
            logical = (repo_root / "guide" / path).resolve()
            if not _inside(logical, repo_root):
                error(f"{context}: выход за пределы проекта ({url}).")
                return None
            if _inside(logical, repo_root / "guide"):
                target = guide_root / logical.relative_to(repo_root / "guide")
            else:
                target = logical
        if not asset and not target.exists():
            # A staged guide may reference the original report kept in the repo.
            original = (repo_root / "guide" / path).resolve()
            if _inside(original, repo_root / "guide" / "user-reports") and original.is_file():
                target = original
        if asset and not _inside(target, guide_root):
            error(f"{context}: ресурс должен находиться внутри guide/ ({url}).")
            return None
        counts["local_links"] += 1
        if not target.exists():
            error(f"{context}: отсутствует локальная цель {url}.")
        return target

    catalog_path = guide_root / "data" / "catalog.js"
    try:
        catalog = read_catalog(catalog_path)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        return {"ok": False, "errors": [str(exc)], "warnings": [], "counts": {}}

    meta = catalog.get("meta")
    if not isinstance(meta, dict) or not meta.get("build") or not meta.get("commit"):
        error("Нет метаданных актуальной сборки и коммита.")
    stats = meta.get("stats") if isinstance(meta, dict) else None
    if not isinstance(stats, list) or not stats:
        error("Нет фактических показателей главной страницы.")
    sections = catalog.get("sections", [])
    entries = catalog.get("entries", [])
    if not isinstance(sections, list) or not isinstance(entries, list):
        return {"ok": False, "errors": ["sections и entries должны быть массивами."], "warnings": [], "counts": {}}
    sections_by_id = {}
    for item in sections:
        if not isinstance(item, dict) or not item.get("id") or not item.get("title"):
            error("Некорректный раздел каталога.")
            continue
        sid = item["id"]
        if sid in sections_by_id:
            error(f"Дублирован раздел {sid}.")
        sections_by_id[sid] = item
    missing_sections = sorted(SECTION_IDS - set(sections_by_id))
    if missing_sections:
        error("Отсутствуют обязательные разделы: " + ", ".join(missing_sections))
    entries_by_id = {}
    section_counts = Counter()
    for entry in entries:
        if not isinstance(entry, dict) or not isinstance(entry.get("id"), str) or not entry.get("title"):
            error("Некорректная карточка: нет id или заголовка.")
            continue
        entry_id = entry["id"]
        if entry_id in entries_by_id:
            error(f"Дублирован id: {entry_id}")
        entries_by_id[entry_id] = entry
        sid = entry.get("section")
        if sid not in sections_by_id:
            error(f"{entry_id}: неизвестный раздел {sid!r}")
            continue
        section_counts[sid] += 1
        subsection = entry.get("subsection")
        if subsection:
            subdefs = sections_by_id[sid].get("subsections", [])
            valid = {value for sub in subdefs if isinstance(sub, dict) for value in (sub.get("title"), sub.get("id")) if value}
            if valid and subsection not in valid:
                warn(f"{entry_id}: подраздел {subsection!r} не объявлен в навигации.")
        if not any((entry.get("body"), entry.get("summary"), entry.get("searchText"), entry.get("details"), entry.get("paths"), entry.get("links"))):
            error(f"{entry_id}: пустая карточка.")
        for path in entry.get("paths") or []:
            if not isinstance(path, dict):
                error(f"{entry_id}: путь не является объектом.")
                continue
            value, scope = path.get("path"), path.get("scope")
            if not isinstance(value, str) or not _portable_path(value):
                error(f"{entry_id}: путь не переносим: {value!r}.")
                continue
            if scope not in {"repo", "dev", "original"}:
                error(f"{entry_id}: неизвестная область пути {scope!r}.")
            if scope == "repo":
                if value.replace("\\", "/").startswith("guide/"):
                    target = guide_root / value.replace("\\", "/")[len("guide/"):]
                else:
                    target = repo_root / value.replace("\\", "/")
                if not target.exists():
                    # Copy-only paths can describe a deliberate pending/local artifact.
                    warn(f"{entry_id}: путь для копирования (repo) пока отсутствует: {value}.")
        for command in entry.get("commands") or []:
            if not isinstance(command, dict) or not isinstance(command.get("text"), str):
                error(f"{entry_id}: команда некорректна.")
            elif PERSONAL_MACHINE_PATH.search(command["text"]):
                error(f"{entry_id}: команда содержит жёсткий путь к конкретному ПК.")
        for link in entry.get("links") or []:
            if not isinstance(link, dict):
                error(f"{entry_id}: ссылка должна быть объектом.")
                continue
            href = link.get("href")
            target = local_href(href, f"{entry_id} / {link.get('label', '')}")
            if isinstance(href, str) and href.startswith("#"):
                counts["anchor_links"] += 1
        for image in entry.get("images") or []:
            if not isinstance(image, dict):
                error(f"{entry_id}: изображение должно быть объектом.")
                continue
            counts["images"] += 1
            target = local_href(image.get("src"), f"{entry_id} / изображение", asset=True)
            if target is not None and target.is_file() and target.suffix.lower() == ".png":
                with target.open("rb") as source:
                    if source.read(8) != b"\x89PNG\r\n\x1a\n":
                        error(f"{entry_id}: неверная сигнатура PNG ({target.name}).")
            rect = image.get("rect")
            if rect is not None:
                try:
                    x, y, w, h, aw, ah = (rect[k] for k in ("x", "y", "width", "height", "atlasWidth", "atlasHeight"))
                    if not all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in (x, y, w, h, aw, ah)):
                        raise ValueError
                    if min(x, y) < 0 or min(w, h, aw, ah) <= 0 or x + w > aw or y + h > ah:
                        raise ValueError
                except (KeyError, TypeError, ValueError):
                    error(f"{entry_id}: область атласа выходит за границы или не задана.")

    for sid in sorted(SECTION_IDS):
        if not section_counts[sid]:
            error(f"Пустой обязательный раздел {sid}.")
    for entry in entries_by_id.values():
        for related in entry.get("related") or []:
            if related not in entries_by_id:
                error(f"{entry['id']}: связанная карточка не найдена: {related}.")

        # Internal hashes should resolve to known cards or section routes.
        for link in entry.get("links") or []:
            href = link.get("href") if isinstance(link, dict) else ""
            if not isinstance(href, str) or not href.startswith("#") or href in {"#", "#home"}:
                continue
            route = unquote(href[1:]).strip("/")
            target = route.split("/")[-1]
            if target not in entries_by_id and target not in sections_by_id:
                warn(f"{entry['id']}: проверить маршрут в браузере: {href}.")

    # Additional full-text search data is lazy-loaded from a second local script.
    if isinstance(meta, dict) and meta.get("searchExtra"):
        extra = local_href(meta["searchExtra"], "Полнотекстовый поисковый индекс", asset=True)
        if extra is not None and extra.is_file():
            try:
                payload = extra.read_bytes()
                if meta.get("searchExtraBytes") != len(payload):
                    error("Размер дополнительного индекса поиска не совпадает с метаданными каталога.")
                if str(meta.get("searchExtraSHA256", "")).lower() != hashlib.sha256(payload).hexdigest():
                    error("SHA256 дополнительного индекса поиска не совпадает с метаданными каталога.")
                extra_data = read_js_assignment(extra, "OP22_GUIDE_SEARCH")
                unknown = set(extra_data) - set(entries_by_id)
                if unknown:
                    error("В дополнительном индексе есть неизвестные карточки: " + ", ".join(sorted(unknown)[:20]))
                if any(not isinstance(value, str) for value in extra_data.values()):
                    error("Дополнительный индекс поиска должен содержать строки текста.")
                counts["search_extra_entries"] = len(extra_data)
                counts["search_extra_bytes"] = len(payload)
            except (OSError, ValueError, json.JSONDecodeError) as exc:
                error("Не удалось прочитать дополнительный поисковый индекс: " + str(exc))
    else:
        error("Нет метаданных дополнительного полнотекстового поискового индекса.")

    # Ensure automatic backlog generation did not silently drop any requests.
    try:
        from guide_backlog import build_backlog
        expected = {entry["id"] for entry in build_backlog(repo_root)}
        actual = {entry["id"] for entry in entries_by_id.values()
                  if entry.get("section") == "backlog" and entry["id"].startswith("backlog-")}
        if not expected:
            warn("В исходнике не найдено номерных пользовательских пожеланий.")
        if not expected.issubset(actual):
            error("Не сформированы карточки пожеланий: " + ", ".join(sorted(expected - actual)))
        counts["backlog_cards"] = len(expected & actual)
    except (OSError, ImportError) as exc:
        error("Не удалось перепроверить исходный список пожеланий: " + str(exc))

    verify_user_reports(repo_root, guide_root, entries_by_id, error, warn, counts, meta)

    for entry_id in sorted(GALLERY_IDS):
        if entry_id not in entries_by_id:
            error(f"Не сформирована обязательная карточка галереи {entry_id}.")
        elif entry_id != "gallery-ui-workflow" and not entries_by_id[entry_id].get("images"):
            msg = f"{entry_id}: реальное PNG-превью отсутствует; галерея не подтверждена."
            if require_menu_previews:
                error(msg)
            else:
                warn(msg)

    # Validate that the double-click document references only local assets.
    index = guide_root / "index.html"
    try:
        index_text = index.read_text(encoding="utf-8-sig")
        parser = HTMLAssets()
        parser.feed(index_text)
        for tag, ref in parser.refs:
            local_href(ref, "index.html / " + tag, asset=True)
        if not any("data/catalog.js" in ref.replace("\\", "/") for tag, ref in parser.refs if tag == "script"):
            error("index.html не подключает локальный data/catalog.js.")
        if PERSONAL_MACHINE_PATH.search(index_text):
            error("index.html жёстко привязан к пути конкретного компьютера.")
    except OSError as exc:
        error("Не удалось открыть index.html: " + str(exc))
    assets_dir = guide_root / "assets"
    if not assets_dir.is_dir():
        error("Отсутствует каталог guide/assets.")
    else:
        for path in assets_dir.rglob("*"):
            if not path.is_file() or path.suffix.casefold() not in {".css", ".js", ".html"}:
                continue
            text = path.read_text(encoding="utf-8-sig")
            if PERSONAL_MACHINE_PATH.search(text):
                error(f"{path.name}: жёстко задан путь конкретного ПК.")
            if path.suffix == ".css":
                css_urls = re.findall(r"url\(\s*['\"]?([^'\"\)\s]+)", text, re.I)
                css_urls += re.findall(r"@import\s+['\"]([^'\"]+)['\"]", text, re.I)
                for url in css_urls:
                    if re.match(r"^(?:https?:)?//", url, re.I):
                        error(f"{path.name}: внешний CSS/шрифт/изображение {url}.")
            if path.suffix == ".js" and re.search(r"\b(?:fetch|XMLHttpRequest|WebSocket)\s*\(", text):
                # The local report helper is a deliberate loopback-only exception.
                # The executable Node test separately proves no requests in file://.
                local_report_api = (path.name == "user-reports.js"
                    and text.count("root.fetch(path,") == 1
                    and len(re.findall(r"\bfetch\s*\(", text)) == 1
                    and not re.search(r"\b(?:XMLHttpRequest|WebSocket)\s*\(", text)
                    and "root?.location?.protocol==='http:'&&root.location.hostname==='127.0.0.1'" in text
                    and "if(!projectMode()||!/^\\/api\\/(?:session|user-reports)" in text
                    and "redirect:'error',cache:'no-store',credentials:'same-origin'" in text)
                if not local_report_api:
                    warn(f"{path.name}: проверить, что нет сетевой загрузки данных при открытии file://.")

    counts["sections"] = len(sections_by_id)
    counts["entries"] = len(entries_by_id)
    counts["catalog_bytes"] = catalog_path.stat().st_size
    return {
        "ok": not errors,
        "counts": dict(counts),
        "section_counts": dict(sorted(section_counts.items())),
        "errors": errors,
        "warnings": warnings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--guide-root", "--output-dir", type=Path, help="Путь к отдельному сгенерированному guide/ (например, staging).")
    parser.add_argument("--require-menu-previews", action="store_true", help="Отсутствие реальных PNG рамок и атласа считать ошибкой.")
    parser.add_argument("--json", action="store_true", help="Напечатать полную машиночитаемую сводку.")
    args = parser.parse_args()
    repo_root = args.repo_root.resolve()
    guide_root = (args.guide_root or repo_root / "guide").resolve()
    result = verify(repo_root, guide_root, args.require_menu_previews)
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print("PASS: каталог и локальные ссылки проверены." if result["ok"] else "FAIL: путеводитель требует исправлений.")
        for key, value in result.get("counts", {}).items():
            print(f"{key}: {value}")
        for msg in result["errors"][:40]:
            print("ERROR:", msg)
        for msg in result["warnings"][:20]:
            print("WARN:", msg)
        if len(result["errors"]) > 40 or len(result["warnings"]) > 20:
            print("Полная сводка доступна с --json.")
        print("Ошибок:", len(result["errors"]), "Предупреждений:", len(result["warnings"]))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="backslashreplace")
    raise SystemExit(main())
