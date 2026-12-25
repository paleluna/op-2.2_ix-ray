#!/usr/bin/env python3
"""Read player submissions into the portable offline guide.

Inputs: one player-authored JSON in guide/user-reports/UR-<uuid>.json
and real Markdown records below ## Записи игрока in PLAYER_BUG_REPORTS.md.
Do not modify inputs. Images are validated and extracted only to generated
guide/previews/user-reports/; attachment names cannot choose output paths.
"""
from __future__ import annotations

import base64
import binascii
import hashlib
import json
import re
import struct
import sys
import urllib.parse
import uuid
import zlib
from datetime import datetime
from pathlib import Path
from typing import Any

MAX_ATTACHMENT = 5 * 1024 * 1024
MAX_ATTACHMENTS_TOTAL = 15 * 1024 * 1024
MAX_ATTACHMENTS = 5
MAX_JSON = 22 * 1024 * 1024
MAX_JOURNAL = 2 * 1024 * 1024
SCHEMA = "op22-user-report-v1"
REPORT_TYPES = {
    "idea": ("Идеи", "Идея", "Идея игрока"),
    "planned": ("Запланированные", "Запланировано", "План игрока"),
    "bug": ("Баги", "Новый", "Баг игрока"),
    "incorrect": ("Некорректная работа", "Новый", "Некорректная работа"),
}
FIELD_LIMITS = {
    "title": 180, "description": 16000, "steps": 16000,
    "actual": 16000, "expected": 16000, "build": 300,
    "location": 300, "repeat": 200, "save": 1000, "log": 2000,
}
FIELD_LABELS = {
    "title": "Название", "description": "Описание",
    "steps": "Шаги воспроизведения", "actual": "Что произошло",
    "expected": "Как должно работать", "build": "Сборка / версия",
    "location": "Локация / NPC / квест", "repeat": "Повторяется",
    "save": "Сохранение перед ошибкой", "log": "Лог / скриншот",
}
REQUIRED = {"schema", "id", "created_at", "updated_at", "type", "title"}
KNOWN = REQUIRED | set(FIELD_LIMITS) | {"attachments"}
ALLOWED_MIME = {"image/png": "png", "image/jpeg": "jpg", "image/webp": "webp"}
REF_TEST = "guide-player-bug-journal-reference"
REF_BACKLOG = "guide-player-bug-journal-backlog"
JOURNAL_REL = "compatibility-audit/PLAYER_BUG_REPORTS.md"
CONTROL = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")
UR_ID = re.compile(r"^UR-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$")
DATA_URL = re.compile(r"^data:(image/(?:png|jpeg|webp));base64,([A-Za-z0-9+/]+={0,2})$", re.ASCII)


class ReportError(ValueError):
    """Invalid report input; caller skips it with an explicit diagnostic."""


def warn(message: str) -> None:
    print("guide_user_reports: ПРЕДУПРЕЖДЕНИЕ: " + message, file=sys.stderr)


def reject(condition: bool, message: str) -> None:
    if condition:
        raise ReportError(message)


def strict_pairs(pairs):
    result = {}
    for key, value in pairs:
        reject(key in result, "повторяющееся поле JSON: " + str(key)[:80])
        result[key] = value
    return result


def invalid_constant(value):
    raise ReportError("недопустимая числовая константа: " + value)


def checked_text(value: Any, label: str, limit: int, required=False) -> str:
    reject(not isinstance(value, str), label + ": ожидается строка")
    reject(len(value) > limit, label + ": превышение лимита " + str(limit) + " символов")
    reject(bool(CONTROL.search(value)), label + ": недопустимые управляющие символы")
    # JSON accepts isolated surrogate code units, but they cannot be emitted
    # safely as UTF-8 catalog text.
    try:
        value.encode("utf-8", "strict")
    except UnicodeError as exc:
        raise ReportError(label + ": некорректный Unicode") from exc
    value = value.strip()
    reject(required and not value, label + ": обязательное непустое поле")
    return value


def checked_datetime(value: Any, label: str) -> tuple[str, datetime]:
    text = checked_text(value, label, 64, required=True)
    reject(not re.match(r"^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d", text),
           label + ": ожидается ISO 8601 дата и время (с часовым поясом)")
    try:
        dt = datetime.fromisoformat(text.replace("Z", "+00:00"))
        reject(dt.tzinfo is None or dt.utcoffset() is None, label + ": отсутствует часовой пояс")
    except ValueError as exc:
        raise ReportError(label + ": некорректная дата ISO 8601") from exc
    return text, dt


def checked_id(value: Any) -> str:
    ident = checked_text(value, "id", 39, required=True)
    reject(not UR_ID.fullmatch(ident), "id: ожидается канонический UR-<uuid> в нижнем регистре")
    try:
        canonical = str(uuid.UUID(ident[3:]))
    except ValueError as exc:
        raise ReportError("id: некорректный UUID") from exc
    reject(value != ident or ident != "UR-" + canonical, "id: неканонический UUID")
    return ident


def png_header(data: bytes) -> None:
    reject(len(data) < 45 or not data.startswith(b"\x89PNG\r\n\x1a\n"),
           "PNG: неверная сигнатура")
    pos = 8
    first = True
    seen_data = False
    seen_end = False
    while pos < len(data):
        reject(len(data) - pos < 12, "PNG: оборванный chunk")
        length = struct.unpack_from(">I", data, pos)[0]
        end = pos + 12 + length
        reject(end > len(data), "PNG: длина chunk вне файла")
        kind = data[pos+4:pos+8]
        payload = data[pos+8:pos+8+length]
        crc = struct.unpack_from(">I", data, end-4)[0]
        reject(zlib.crc32(kind + payload) & 0xFFFFFFFF != crc, "PNG: CRC chunk не совпадает")
        if first:
            reject(kind != b"IHDR" or length != 13, "PNG: нет корректного IHDR")
            w, h = struct.unpack_from(">II", payload)
            reject(not w or not h or w*h > 100_000_000, "PNG: недопустимый размер изображения")
            first = False
        elif kind == b"IDAT":
            seen_data = True
        elif kind == b"IEND":
            reject(length != 0 or end != len(data), "PNG: неверный IEND или лишние байты")
            seen_end = True
            pos = end
            break
        pos = end
    reject(not seen_data or not seen_end or pos != len(data), "PNG: отсутствуют IDAT или IEND")


def jpeg_header(data: bytes) -> None:
    reject(len(data) < 8 or not data.startswith(b"\xff\xd8\xff") or not data.endswith(b"\xff\xd9"),
           "JPEG: неверные SOI/EOI маркеры")
    # Check the segment structure at least up to the start of image scan.
    i = 2
    seen_sof = False
    seen_scan = False
    sof = {0xC0,0xC1,0xC2,0xC3,0xC5,0xC6,0xC7,0xC9,0xCA,0xCB,0xCD,0xCE,0xCF}
    while i < len(data)-2:
        reject(data[i] != 0xFF, "JPEG: ожидался маркер заголовка")
        while i < len(data) and data[i] == 0xFF:
            i += 1
        reject(i >= len(data), "JPEG: оборванный маркер")
        m = data[i]
        i += 1
        if m in {0x01,0xD0,0xD1,0xD2,0xD3,0xD4,0xD5,0xD6,0xD7}:
            continue
        reject(m in {0,0xD8,0xD9} or i+2 > len(data), "JPEG: неверный маркер заголовка")
        n = struct.unpack_from(">H", data, i)[0]
        reject(n < 2 or i+n > len(data), "JPEG: неверная длина сегмента")
        if m in sof:
            reject(n < 8, "JPEG: оборванный SOF")
            h, w = struct.unpack_from(">HH", data, i+3)
            reject(not w or not h or w*h > 100_000_000, "JPEG: недопустимый размер изображения")
            seen_sof = True
        if m == 0xDA:
            seen_scan = True
            break
        i += n
    reject(not seen_sof or not seen_scan, "JPEG: отсутствуют SOF или SOS")


def webp_header(data: bytes) -> None:
    reject(len(data) < 20 or data[:4] != b"RIFF" or data[8:12] != b"WEBP",
           "WEBP: неверный RIFF/WEBP заголовок")
    reject(struct.unpack_from("<I", data, 4)[0] + 8 != len(data), "WEBP: длина RIFF не совпадает")
    i = 12
    first = True
    found_image = False
    while i < len(data):
        reject(len(data)-i < 8, "WEBP: оборванный chunk")
        kind = data[i:i+4]
        n = struct.unpack_from("<I", data, i+4)[0]
        end = i+8+n+(n&1)
        reject(end > len(data), "WEBP: длина chunk вне файла")
        if first:
            reject(kind not in {b"VP8 ",b"VP8L",b"VP8X"}, "WEBP: неподдерживаемый начальный chunk")
            start=i+8
            if kind==b"VP8X":
                reject(n!=10, "WEBP: неверный расширенный заголовок")
                w=1+int.from_bytes(data[start+4:start+7],"little")
                h=1+int.from_bytes(data[start+7:start+10],"little")
            elif kind==b"VP8L":
                reject(n<5 or data[start]!=0x2f, "WEBP: неверный VP8L заголовок")
                bits=struct.unpack_from("<I",data,start+1)[0]
                reject(bits>>29!=0,"WEBP: неизвестная версия VP8L")
                w=1+(bits&0x3fff)
                h=1+((bits>>14)&0x3fff)
            else:
                reject(n<10 or data[start+3:start+6]!=b"\x9d\x01\x2a",
                       "WEBP: неверный VP8 keyframe")
                w,h=struct.unpack_from("<HH",data,start+6)
                w,h=w&0x3fff,h&0x3fff
            reject(not w or not h or w*h>100_000_000,"WEBP: недопустимый размер изображения")
            first = False
        if kind in {b"VP8 ",b"VP8L",b"ANMF"}:
            reject(n == 0, "WEBP: пустые данные изображения")
            found_image = True
        i = end
    reject(i != len(data) or not found_image, "WEBP: нет данных изображения")


def checked_attachment(value: Any, i: int) -> dict[str, Any]:
    label = "вложение " + str(i+1)
    reject(not isinstance(value, dict), label + ": ожидается объект")
    reject(set(value) != {"name", "mime", "size", "dataUrl"}, label + ": неправильный набор полей")
    name = checked_text(value["name"], label + " name", 240, required=True)
    reject(name in {".", ".."} or any(ch in name for ch in "/\\:"),
           label + ": имя не должно содержать путь")
    mime = checked_text(value["mime"], label + " mime", 64, required=True)
    reject(mime not in ALLOWED_MIME, label + ": разрешены только PNG/JPEG/WEBP")
    size = value["size"]
    reject(type(size) is not int or size <= 0 or size > MAX_ATTACHMENT,
           label + ": размер должен быть от 1 байта до 5 МиБ")
    data_url = value["dataUrl"]
    reject(not isinstance(data_url, str) or len(data_url) > 4*((MAX_ATTACHMENT+2)//3)+64,
           label + ": Data URL не соответствует лимиту")
    match = DATA_URL.fullmatch(data_url)
    reject(match is None, label + ": Data URL должен быть строгим base64 PNG/JPEG/WEBP")
    reject(match[1] != mime, label + ": тип Data URL не совпадает с mime")
    try:
        data = base64.b64decode(match[2], validate=True)
    except (ValueError, binascii.Error) as exc:
        raise ReportError(label + ": некорректный base64") from exc
    reject(len(data) != size or len(data) > MAX_ATTACHMENT, label + ": размер не совпадает с содержимым")
    try:
        {"image/png": png_header, "image/jpeg": jpeg_header, "image/webp": webp_header}[mime](data)
    except ReportError as exc:
        raise ReportError(label + ": " + str(exc)) from exc
    return {"name": name, "mime": mime, "size": size, "bytes": data,
            "sha256": hashlib.sha256(data).hexdigest(), "ext": ALLOWED_MIME[mime]}


def parse_report_bytes(raw: bytes, filename: str | None = None) -> dict[str, Any]:
    """Validate complete report bytes before any write (shared HTTP/import parser).

    If filename is given it must match the canonical validated record ID. The
    server derives its only permissible filename from the resulting ``id``.
    Returns validated text and decoded attachment metadata; never writes files.
    """
    reject(not isinstance(raw,bytes), "JSON: ожидаются байты UTF-8")
    reject(len(raw)>MAX_JSON, "JSON превышает максимальный размер")
    try:
        obj = json.loads(raw.decode("utf-8-sig"), object_pairs_hook=strict_pairs,
                         parse_constant=invalid_constant)
    except (ValueError, UnicodeError, RecursionError) as exc:
        raise ReportError("некорректный JSON: " + str(exc)[:180]) from exc
    reject(not isinstance(obj, dict), "корневое значение должно быть объектом JSON")
    reject(not REQUIRED.issubset(obj), "отсутствуют обязательные поля: " + ", ".join(sorted(REQUIRED-set(obj))))
    reject(not set(obj).issubset(KNOWN), "неизвестные поля: " + ", ".join(sorted(set(obj)-KNOWN))[:180])
    reject(obj["schema"] != SCHEMA, "неподдерживаемая схема")
    ident = checked_id(obj["id"])
    reject(filename is not None and filename != ident + ".json", "имя JSON должно совпадать с id")
    typ = checked_text(obj["type"], "type", 20, required=True)
    reject(typ not in REPORT_TYPES, "неизвестный тип записи")
    created, dt_created = checked_datetime(obj["created_at"], "created_at")
    updated, dt_updated = checked_datetime(obj["updated_at"], "updated_at")
    reject(dt_updated < dt_created, "updated_at раньше created_at")
    result = {"id": ident, "type": typ, "created_at": created, "updated_at": updated,
              "source_sha256":hashlib.sha256(raw).hexdigest()}
    for key, limit in FIELD_LIMITS.items():
        result[key] = checked_text(obj.get(key, ""), key, limit, required=key=="title")
    attachments = obj.get("attachments", [])
    reject(not isinstance(attachments, list) or len(attachments) > MAX_ATTACHMENTS,
           "разрешено не больше 5 вложений")
    checked = []
    total = 0
    for i, item in enumerate(attachments):
        out = checked_attachment(item, i)
        total += out["size"]
        reject(total > MAX_ATTACHMENTS_TOTAL, "общий размер вложений превышает 15 МиБ")
        checked.append(out)
    result["attachments"] = checked
    return result



def read_report(path: Path) -> dict[str, Any]:
    reject(path.is_symlink(), "символическая ссылка вместо JSON")
    reject(path.stat().st_size > MAX_JSON, "JSON превышает максимальный размер")
    with path.open("rb") as f:
        raw = f.read(MAX_JSON+1)
    return parse_report_bytes(raw, path.name)


def file_link(rel: str, label: str) -> dict[str, str]:
    return {"label": label, "href": "../" + urllib.parse.quote(rel, safe="/-._~")}


def safe_extractions(report: dict[str, Any], output: Path) -> list[dict[str, Any]]:
    attachments = report["attachments"]
    if not attachments:
        return []
    out = output.resolve()
    target_dir = out / "previews" / "user-reports"
    resolved = target_dir.resolve()
    reject(not resolved.is_relative_to(out) or resolved == out, "папка превью указывает вне guide")
    reject(target_dir.is_symlink(), "папка превью не должна быть символической ссылкой")
    planned = []
    for i, a in enumerate(attachments, start=1):
        name = f"{report['id']}-{i:02}-{a['sha256'][:16]}.{a['ext']}"
        target = target_dir / name
        reject(not target.resolve().is_relative_to(resolved) or target.is_symlink(), "небезопасный путь превью")
        # Never overwrite anything (even a mismatching generated file).
        if target.exists():
            reject(not target.is_file() or target.stat().st_size!=a["size"] or hashlib.sha256(target.read_bytes()).hexdigest() != a["sha256"],
                   "не совпадает существующее превью " + name)
        planned.append((target, a, name))
    target_dir.mkdir(parents=True, exist_ok=True)
    images = []
    for target, a, name in planned:
        if not target.exists():
            try:
                # Exclusive create avoids replacing a preexisting file.
                with target.open("xb") as f:
                    f.write(a["bytes"])
            except FileExistsError as exc:
                raise ReportError("превью уже создано: повторите сборку") from exc
        images.append({"src": "previews/user-reports/" + name,
                       "alt": a["name"], "sha256": a["sha256"],
                       "mime": a["mime"], "size": a["size"]})
    return images


def plain_md(value: str) -> str:
    """User fields are text, not instructions or executable Markdown."""
    # Do not let a report supply an inline HTML link, image or raw script.
    # Body renderer remains responsible for HTML escaping.
    return re.sub(r"([\\\[\]<>*_~\x60])", r"\\\1", value)


def report_entry(report: dict[str, Any], images: list[dict[str, Any]], source_in_repo: bool) -> dict[str, Any]:
    ident = report["id"]
    group, status, category = REPORT_TYPES[report["type"]]
    rel = "guide/user-reports/" + ident + ".json"
    href = "../" + urllib.parse.quote(rel,safe="/-._~") if source_in_repo else "user-reports/" + ident + ".json"
    details = {"ID": ident, "Создано": report["created_at"], "Обновлено": report["updated_at"],
               "Тип": category, "Проверка разработчиком": "Не проводилась", "Вложений": str(len(images))}
    for key in ("build","location","repeat","save","log"):
        if report[key]:
            details[FIELD_LABELS[key]] = report[key]
    body = ["Запись добавлена игроком. Описание и наблюдения ещё не являются подтверждённым техническим заключением."]
    for key in ("description","steps","actual","expected"):
        if report[key]:
            body.append("### " + FIELD_LABELS[key] + "\n\n" + plain_md(report[key]))
    if images:
        body.append("### Вложения\n\n"+ "\n".join("- "+plain_md(a["alt"]) for a in images))
    return {"id":"user-report-"+ident,"title":report["title"],"section":"backlog",
            "subsection":group,"category":category,"status":status,"priority":"Не задан",
            "summary":ident+" · "+category+(" · "+report["build"] if report["build"] else ""),
            "body":"\n\n".join(body),"details":details,"images":images,
            "paths":[{"label":"Исходный JSON игрока","path":rel,"scope":"repo"}],
            "links":[{"label":"Исходная запись JSON","href":href}],
            "related":[REF_BACKLOG,REF_TEST],"tags":[ident,"игрок",category]+[report[k] for k in ("build","location") if report[k]]}


def report_files(root: Path, output: Path) -> list[tuple[Path,bool]]:
    found=[]
    repo_dir=root/"guide"/"user-reports"
    out_dir=output/"user-reports"
    seen_dirs=set()
    for parent,in_repo,anchor in ((repo_dir,True,root.resolve()),(out_dir,False,output.resolve())):
        if not parent.is_dir():
            continue
        resolved=parent.resolve()
        if resolved in seen_dirs:
            continue
        seen_dirs.add(resolved)
        if not resolved.is_relative_to(anchor) or parent.is_symlink():
            warn("небезопасная папка user-reports, не читаю")
            continue
        for path in sorted(parent.glob("*.json"),key=lambda p:p.name):
            if path.is_file():
                if not path.resolve().is_relative_to(resolved):
                    warn(path.name + ": ссылка за пределы user-reports, пропущено")
                    continue
                found.append((path,in_repo))
    return found


def manual_entries(root: Path) -> tuple[list[dict[str,Any]], list[str]]:
    journal=root/JOURNAL_REL
    if not journal.is_file():
        return [], []
    try:
        reject(not journal.resolve().is_relative_to(root.resolve()) or journal.is_symlink(),
               "журнал находится вне репозитория")
        reject(journal.stat().st_size>MAX_JOURNAL,"журнал превышает размер 2 МиБ")
        text=journal.read_text(encoding="utf-8-sig")
    except (OSError,ValueError,UnicodeError) as exc:
        return [], [JOURNAL_REL+": "+str(exc)]
    found=re.search(r"^##\s+Записи игрока\s*$",text,flags=re.I|re.M)
    if not found:
        return [], [JOURNAL_REL+": нет раздела «Записи игрока»"]
    # Do not index headings in the example/template above this section, or in
    # any other later top-level section.
    tail=text[found.end():]
    later=re.search(r"^##(?!#)\s+",tail,re.M)
    if later:
        tail=tail[:later.start()]
    headings=list(re.finditer(r"^###[ \t]+(BUG-\d+)[ \t]*(?:[—–:-][ \t]*)?([^\n]*)$",tail,re.I|re.M))
    rows=[]
    warnings=[]
    seen=set()
    placeholders={"краткое название","название","имя (если есть)","путь или имя файла (если есть)",
                  "всегда / иногда / один раз","новый","—","-","нет"}
    for i, h in enumerate(headings):
        ident=h[1].upper()
        title=h[2].strip()
        block=tail[h.end():(headings[i+1].start() if i+1<len(headings) else len(tail))]
        # Parse label:value blocks, including multiline descriptions.
        matches=list(re.finditer(r"^[ \t]*[-*][ \t]+\*\*(.+?):\*\*[ \t]*([^\n]*)$",block,re.M))
        fields={}
        for j,m in enumerate(matches):
            key=m[1].strip()
            rest=block[m.end():(matches[j+1].start() if j+1<len(matches) else len(block))]
            rest=re.sub(r"(?m)^\s*---\s*$","",rest).strip()
            value=(m[2].strip()+("\n"+rest if rest else "")).strip()
            fields[key]=value
        real_title=bool(title) and title.casefold() not in placeholders
        real_fields=any(v.strip().casefold() not in placeholders and bool(v.strip()) for k,v in fields.items()
                        if k.casefold()!="статус")
        free_text=re.sub(r"(?m)^\s*---\s*$","",block).strip()
        if not real_title or not (real_fields or (not matches and free_text)):
            # An accidentally copied empty template is not an actual bug.
            continue
        if ident in seen:
            warnings.append(JOURNAL_REL+": повторяющийся "+ident+", повтор пропущен")
            continue
        seen.add(ident)
        try:
            title=checked_text(title,"название "+ident,180,required=True)
            fields={checked_text(k,"поле",200):checked_text(v,"значение",16000) for k,v in fields.items()}
            free_text=checked_text(free_text,"текст "+ident,48000)
        except ReportError as exc:
            warnings.append(JOURNAL_REL+": "+ident+": "+str(exc))
            continue
        raw_status=fields.get("Статус","новый").strip().casefold()
        state={"новый":"Новый","проверено":"Проверено","исправлено":"Исправлено",
               "в работе":"В работе","отложено":"Отложено","требует проверки":"Требует проверки",
               "ожидает проверки":"Требует проверки"}.get(raw_status,"Новый")
        details={"ID":ident,"Статус в журнале":fields.get("Статус","новый")}
        details.update({k:v for k,v in fields.items() if v and k.casefold()!="статус"})
        body="Ручная запись из журнала игрока. Статус отражает текст журнала; проверяйте ссылки на технические доказательства.\n\n"
        if matches:
            body += "\n\n".join("### "+plain_md(k)+"\n\n"+plain_md(v) for k,v in fields.items() if v)
        else:
            body += plain_md(free_text)
        rows.append({"id":"player-bug-"+ident,"title":title,"section":"backlog","subsection":"Баги",
                     "category":"Баг игрока (журнал)","status":state,"priority":"Не задан",
                     "summary":ident+" · журнал игрока","body":body,"details":details,
                     "paths":[{"label":"Журнал игрока","path":JOURNAL_REL,"scope":"repo"}],
                     "links":[file_link(JOURNAL_REL,"Исходный журнал")],"related":[REF_BACKLOG,REF_TEST],
                     "tags":[ident,"игрок","баг","журнал"]})
    return rows,warnings


def build_user_reports(repo_root: Path, output_dir: Path) -> list[dict[str,Any]]:
    root=repo_root.resolve()
    output=output_dir.resolve()
    rows=[]
    warnings=[]
    seen: dict[str,str] = {}
    accepted=0
    for path,in_repo in report_files(root, output):
        try:
            report=read_report(path)
            ident=report["id"]
            digest=report["source_sha256"]
            if ident in seen:
                if seen[ident] != digest:
                    warnings.append(path.name+": конфликт ID с другой записью; повтор пропущен")
                continue
            # Reserve the ID only after successful validation of all attachments.
            images=safe_extractions(report,output)
            seen[ident]=digest
            rows.append(report_entry(report,images,in_repo))
            accepted+=1
        except (OSError,ReportError,UnicodeError,ValueError) as exc:
            warnings.append(path.name+": "+str(exc)[:350]+"; запись пропущена")
    manual, journal_warnings=manual_entries(root)
    rows.extend(manual)
    warnings.extend(journal_warnings)
    for message in warnings:
        warn(message)
    if (root/JOURNAL_REL).is_file():
        links=[file_link(JOURNAL_REL,"Журнал игровых ошибок")]
        for rel,label in (("compatibility-audit/RUNTIME_PRIORITY_QUEUE.csv","Техническая очередь"),
                          ("Пользовательские доработки.md","Пожелания пользователя")):
            if (root/rel).is_file():
                links.append(file_link(rel,label))
        body=("Журнал содержит записи, вручную добавленные игроком ниже «Записи игрока». "
              "Шаблон не считается найденной ошибкой. JSON-форму путеводителя можно экспортировать "
              "в guide/user-reports/ и затем включить в каталог через tools/build_guide.py. "
              "Ни исходный журнал, ни JSON генератор не перезаписывает.\n\n"
              f"Принято JSON-записей: {accepted}; реальных записей в журнале: {len(manual)}.")
        details={"Импортировано JSON":str(accepted),"Записей в журнале":str(len(manual)),
                 "Предупреждения":str(len(warnings))}
        if warnings:
            body += "\n\n### Пропущенные записи и ограничения\n\n" + "\n".join("- "+plain_md(w) for w in warnings[:30])
        for ident,section,sub,other in ((REF_TEST,"testing","Журнал игрока",REF_BACKLOG),
                                      (REF_BACKLOG,"backlog","Исходный журнал",REF_TEST)):
            rows.append({"id":ident,"title":"Журнал игровых ошибок и записи игрока","section":section,
                         "subsection":sub,"category":"Журнал","status":"Справка","priority":"Не задан",
                         "summary":"Форма отчёта, импорт JSON и ручные записи (без шаблона)",
                         "body":body,"details":details.copy(),"links":list(links),
                         "paths":[{"label":"Журнал игрока","path":JOURNAL_REL,"scope":"repo"}],
                         "related":[other],"tags":["журнал","игрок","баг","отчёт","импорт"]})
    return rows
