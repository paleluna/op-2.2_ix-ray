#!/usr/bin/env python3
"""Read-only pre-stage alias guard for isolated OP22 Lua fixtures (no game I/O)."""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path, PureWindowsPath

KINDS = ("app", "scripts", "config")
TOKEN = re.compile(r"_(?:appdata_ixray|op22)_[a-z0-9_]+", re.I)
LONG = re.compile(r"\[(=*)\[")
SHA = re.compile(r"[0-9a-f]{64}")

def digest(raw):
    return hashlib.sha256(raw).hexdigest()

def kind_of(value):
    s = value.lower()
    if s.startswith("_appdata_ixray_"):
        return "app"
    if s.startswith("_op22_"):
        if "_scripts_" in s:
            return "scripts"
        if "_configs_" in s:
            return "config"
    return None

def contract(condition, message):
    if not condition:
        raise ValueError(message)

def payload(base, name, expected):
    contract(isinstance(name, str) and name and not PureWindowsPath(name).drive
             and not Path(name).is_absolute(), f"unsafe local payload path: {name!r}")
    path = (base / name).resolve(strict=True)
    contract(path.is_relative_to(base) and path.is_file(), f"payload outside manifest: {name}")
    contract(isinstance(expected, str) and SHA.fullmatch(expected.lower()), f"missing/invalid SHA: {name}")
    raw = path.read_bytes()
    contract(digest(raw) == expected.lower(), f"SHA mismatch: {name}")
    return raw

def strings(source):
    """Lua 5.1 literal scanner. Input latin1 to preserve exact byte offsets."""
    i, n, line = 0, len(source), 1
    while i < n:
        start, start_line = i, line
        if source.startswith("--", i):
            q = LONG.match(source, i+2)
            if q:
                end = source.find("]" + q[1] + "]", q.end())
                contract(end >= 0, f"unterminated long comment line {line}")
                i = end + len(q[1]) + 2
            else:
                end = source.find("\n", i+2)
                i = end if end >= 0 else n
        elif source[i] in ("'", '"'):
            quote, buf = source[i], []
            i += 1
            while i < n and source[i] != quote:
                c = source[i]
                if c == "\\":
                    i += 1
                    contract(i < n, f"unterminated escape line {line}")
                    if source[i].isdigit() and source[i].isascii():
                        m = re.match(r"[0-9]{1,3}", source[i:])
                        v = int(m[0])
                        contract(v <= 255, f"invalid Lua escape line {line}")
                        buf.append(chr(v))
                        i += len(m[0])
                        continue
                    buf.append(source[i])
                else:
                    buf.append(c)
                i += 1
            contract(i < n, f"unterminated quoted literal line {start_line}")
            i += 1
            yield start_line, "".join(buf)
        elif (q := LONG.match(source, i)):
            end = source.find("]" + q[1] + "]", q.end())
            contract(end >= 0, f"unterminated long literal line {line}")
            i = end + len(q[1]) + 2
            yield start_line, source[q.end():end]
        else:
            i += 1
        line += source.count("\n", start, i)

def fields(text):
    out = {}
    for ln, line in enumerate(text.splitlines(), 1):
        m = re.match(r"^\s*(\$[a-z_]+\$)\s*=\s*(.+)", line, re.I)
        if not m:
            continue
        key = m[1].lower()
        contract(key not in out, f"duplicate fsgame key {key} at {ln}")
        out[key] = (ln, [v.strip() for v in m[2].split("|")])
    return out

def clean_path(value):
    return value.replace("/", "\\").rstrip("\\")

def check(manifest_path, require_guard=True):
    path = manifest_path.resolve(strict=True)
    base = path.parent
    raw = path.read_bytes()
    j = json.loads(raw.decode("utf-8-sig"))
    aliases = j.get("target_aliases") or j.get("aliases")
    contract(isinstance(aliases, dict), "target_aliases/aliases missing")
    expected = {k: aliases.get(k) for k in KINDS}
    if expected["config"] is None: expected["config"] = aliases.get("configs")
    contract(not (aliases.get("config") and aliases.get("configs") and aliases["config"] != aliases["configs"]), "conflicting config/configs aliases")
    for k, v in expected.items():
        contract(isinstance(v, str) and TOKEN.fullmatch(v) and kind_of(v) == k,
                 f"invalid exact target {k}: {v!r}")
    contract(len(set(expected.values())) == 3, "target aliases not distinct")
    f = j.get("fsgame")
    if isinstance(f, dict):
        fname, fhash = f.get("file") or f.get("target"), f.get("sha256") or f.get("after")
    else:
        fname, fhash = aliases.get("fsgame"), aliases.get("fsgame_sha256")
    contract(isinstance(fname, str) and re.fullmatch(r"fsgame_[a-z0-9_]+\.ltx", fname, re.I),
             "invalid/missing exact fsgame filename")
    fraw = payload(base, fname, fhash)
    fs = fields(fraw.decode("latin1"))
    errors, warnings, occurrences, considered, triple = [], [], [], [], []

    def mismatch(file, line, k, v, want):
        errors.append(dict(file=file, line=line, kind=k, actual=v, expected=want))
    def exact_fields(key, pairs):
        contract(key in fs, f"missing fsgame key {key}")
        ln, vals = fs[key]
        for index, value in pairs:
            actual = clean_path(vals[index]) if len(vals) > index else "<missing>"
            if actual != value:
                mismatch(fname, ln, key, actual, value)
    exact_fields("$app_data_root$", [(2, expected["app"])])
    exact_fields("$game_scripts$", [(2, "$fs_root$"), (3, expected["scripts"])])
    exact_fields("$game_config$", [(2, "$fs_root$"), (3, expected["config"])])
    for key, sub in (("$logs$", "logs"), ("$screenshots$", "screenshots"),
                     ("$game_saves$", "savedgames"), ("$game_settings$", "settings")):
        exact_fields(key, [(2, "$app_data_root$"), (3, sub)])
    for key, (ln, vals) in fs.items():
        for v in vals[2:4]:
            for m in TOKEN.finditer(v):
                k = kind_of(m[0])
                if k and m[0] != expected[k]:
                    mismatch(fname, ln, k, m[0], expected[k])
    entries = j.get("files")
    patch_checks = []
    if not entries and isinstance(j.get("module"), dict):
        mod = j["module"]
        entries = [{"target":mod.get("path"),"postimage":mod.get("path"),"after":mod.get("sha256")}]
        # Legacy manifests store only a new module and patch instead of full modified scripts.
        # A patch can be accepted here only if no added line has any alias-shaped token.
        patch = j.get("script_patch")
        contract(isinstance(patch,dict), "legacy module manifest missing script_patch")
        pb = payload(base,patch.get("path"),patch.get("sha256"))
        additions = [l[1:] for l in pb.decode("latin1").splitlines() if l.startswith("+") and not l.startswith("+++")]
        contract(not any(kind_of(m[0]) for l in additions for m in TOKEN.finditer(l)), "legacy patch has alias-shaped added text; provide exact full reconstructed Lua postimages")
        patch_checks.append({"file":patch["path"],"sha256":digest(pb),"added_lines":len(additions),"alias_tokens":0})
    contract(isinstance(entries, list) and entries, "manifest files[] missing or empty")
    seen_targets = set()
    for entry in entries:
        target = entry.get("target")
        contract(isinstance(target, str) and target, "malformed target in files[]")
        if not target.lower().endswith((".script", ".lua")):
            continue
        compound = target.replace("\\", "/").lower()
        contract(compound not in seen_targets, f"duplicate Lua target {target}")
        seen_targets.add(compound)
        src = payload(base, entry.get("postimage"), entry.get("after") or entry.get("after_sha256"))
        names = set()
        for ln, literal in strings(src.decode("latin1")):
            for match in TOKEN.finditer(literal):
                v = match[0]
                k = kind_of(v)
                if not k:
                    continue
                names.add(k)
                occurrences.append(dict(file=target, line=ln, kind=k, actual=v))
                if v != expected[k]:
                    mismatch(target, ln, k, v, expected[k])
        if names == set(KINDS):
            triple.append(target)
        elif names and names != {"app"}:
            warnings.append(f"{target}: literal alias kinds {sorted(names)}; inspect cross-module guards")
        considered.append(dict(file=target, sha256=digest(src), literal_kinds=sorted(names)))
    contract(considered, "no Lua postimages in supported files[]")
    if require_guard and not triple:
        mismatch("<manifest>", None, "guard", "no script containing all three literal kinds",
                 "one or more APP/SCRIPTS/CONFIG triple-guard scripts")
    return dict(status="FAIL" if errors else "PASS", manifest=path.name, manifest_sha256=digest(raw),
                aliases=expected, fsgame_sha256=digest(fraw), lua_postimages=len(considered), legacy_patch_checks=patch_checks,
                triple_guard_modules=triple, checked=considered, literals=occurrences,
                errors=errors, warnings=warnings,
                scope="listed exact Lua postimages and fsgame only, legacy patch additions if declared; static literals, not dynamically assembled aliases or runtime behavior")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--allow-no-guard", action="store_true", help="explicit only for a non-fixture profile")
    args = parser.parse_args()
    try:
        result = check(args.manifest, require_guard=not args.allow_no_guard)
    except (OSError, ValueError, TypeError, KeyError) as e:
        print(json.dumps({"status":"INVALID", "error":str(e)}, ensure_ascii=False))
        return 2
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 1 if result["errors"] else 0

if __name__ == "__main__":
    sys.exit(main())