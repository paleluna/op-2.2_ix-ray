#!/usr/bin/env python3
"""Verify the scoped loading sequence UV candidate; never write into input trees."""
import argparse
import hashlib
import json
from pathlib import Path
import struct
import subprocess
import tempfile
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
OLD = b'<texture x="0" y="0" width="1024" height="768">ui\\ui_load</texture>'
NEW = b'<texture x="0" y="0" width="1024" height="512">ui\\ui_load</texture>'

def sha(data):
    return hashlib.sha256(data).hexdigest()

def require(condition, msg):
    if not condition:
        raise RuntimeError(msg)

def file_data(path):
    require(path.is_file() and not path.is_symlink(), f"Missing/invalid: {path}")
    return path.read_bytes()

def frame_evidence(path):
    data = file_data(path)
    require(data[:4] == b"DDS " and len(data) >= 128, f"Bad DDS header: {path}")
    header, height, width = struct.unpack_from("<I4xII", data, 4)
    require(header == 124, f"Bad DDS header size: {path}")
    fourcc = data[84:88].decode("ascii")
    mip = struct.unpack_from("<I", data, 28)[0]
    return {"file": path.name, "width": width, "height": height,
            "fourcc": fourcc, "mip_count": mip, "bytes": len(data),
            "sha256": sha(data)}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--configs", required=True, type=Path,
                        help="read-only preimage config alias directory")
    parser.add_argument("--textures", required=True, type=Path,
                        help="read-only gamedata/textures directory")
    parser.add_argument("--git", default=r"C:\Program Files\Git\cmd\git.exe")
    args = parser.parse_args()
    manifest = json.loads(file_data(HERE / "GAMEDATA_LEGACY_LOADING_SEQ_RECT.json"))
    entry = manifest["files"][0]
    xml = file_data(args.configs / "ui" / "ui_mm_loading_screen_16.xml")
    patch = file_data(HERE / "op22-gamedata-legacy-loading-seq-rect.patch")
    require(sha(xml) == entry["before_sha256"], "Unexpected XML preimage")
    require(sha(patch) == manifest["patch_sha256"], "Patch digest mismatch")
    require(xml.count(OLD) == 1, "Expected exactly one central texture declaration")
    expected = xml.replace(OLD, NEW, 1)
    require(sha(expected) == entry["after_sha256"], "Expected postimage mismatch")
    root_before = ET.fromstring(xml)
    root_after = ET.fromstring(expected)
    before_tex = root_before.find("./background/auto_static/texture")
    after_tex = root_after.find("./background/auto_static/texture")
    require(before_tex is not None and after_tex is not None, "Missing central node")
    require(before_tex.text == after_tex.text == r"ui\ui_load", "Texture identity mismatch")
    before_tex.set("height", "512")
    require(ET.tostring(root_before) == ET.tostring(root_after),
            "Unexpected widget, side pane, progress, text or geometry change")
    texture_dir = args.textures / "ui"
    seq = file_data(texture_dir / "ui_load.seq")
    require(sha(seq) == manifest["sequence"]["sha256"], "Sequence digest mismatch")
    lines = [line.strip() for line in seq.decode("ascii").splitlines() if line.strip()]
    require(lines == ["cycled", "1"] + [fr"ui\ui_load{i}" for i in range(1, 16)],
            "Unexpected sequence membership/order/rate")
    evidence = [frame_evidence(texture_dir / f"ui_load{i}.dds") for i in range(1, 16)]
    require(evidence == manifest["sequence"]["frames"], "DDS frame evidence mismatch")
    for frame in evidence:
        require((frame["width"], frame["height"], frame["fourcc"], frame["bytes"]) ==
                (1024, 512, "DXT1", 128 + (1024 // 4) * (512 // 4) * 8),
                "Unexpected frame format/size")
    old_uv = 768 / evidence[0]["height"]
    new_uv = 512 / evidence[0]["height"]
    require(old_uv == 1.5 and new_uv == 1.0, "UV arithmetic mismatch")
    # Read-only inputs; git works only inside a temporary isolated tree.
    with tempfile.TemporaryDirectory(prefix="op22-loadseq-check-") as work:
        target = Path(work) / entry["file"]
        target.parent.mkdir(parents=True)
        target.write_bytes(xml)
        cmd = [args.git, "-c", "core.autocrlf=false", "apply", "--whitespace=nowarn"]
        subprocess.run(cmd + ["--check", str(HERE / "op22-gamedata-legacy-loading-seq-rect.patch")],
                       cwd=work, check=True)
        subprocess.run(cmd + [str(HERE / "op22-gamedata-legacy-loading-seq-rect.patch")],
                       cwd=work, check=True)
        actual = target.read_bytes()
        require(actual == expected and sha(actual) == entry["after_sha256"], "Git postimage differs")
        subprocess.run(cmd + ["--reverse", "--check", str(HERE / "op22-gamedata-legacy-loading-seq-rect.patch")],
                       cwd=work, check=True)
    require(file_data(args.configs / "ui" / "ui_mm_loading_screen_16.xml") == xml,
            "Input XML changed during check")
    print(json.dumps({"status": "verified_offline", "frames": len(evidence),
                      "old_vmax": old_uv, "new_vmax": new_uv,
                      "before_sha256": entry["before_sha256"],
                      "after_sha256": entry["after_sha256"],
                      "patch_sha256": manifest["patch_sha256"],
                      "runtime_test": "pending", "live_data_changed": False}, indent=2))

if __name__ == "__main__":
    main()
