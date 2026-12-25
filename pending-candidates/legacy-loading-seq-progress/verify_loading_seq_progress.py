#!/usr/bin/env python3
"""Verify the separate original-loading background/progress alias fix offline."""
import argparse
import hashlib
import json
from pathlib import Path
import struct
import subprocess
import tempfile
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
OLD_ALIAS = (b'        <texture id="ui_mm_loading_screen" x="0" y="0" width="1024" height="768" />',
             b'        <texture id="ui_mm_loading_progress_bar" x="0" y="768" width="268" height="37" />')
NEW_ALIAS = (b'        <texture id="ui_mm_loading_screen" x="0" y="0" width="1024" height="512" />',
             b'    </file>', b'    <file name="ui\\ui_load_progress_bar">',
             b'        <texture id="ui_mm_loading_progress_bar" x="0" y="0" width="268" height="37" />')
OLD_43 = b'<auto_static width="1024" height="768">'
NEW_43 = b'<auto_static width="1024" height="768" stretch="1">'

def require(cond, msg):
    if not cond:
        raise RuntimeError(msg)

def sha(b):
    return hashlib.sha256(b).hexdigest()

def read(p):
    require(p.is_file() and not p.is_symlink(), f"Missing/invalid {p}")
    return p.read_bytes()

def rects(tree):
    result = {}
    for file in tree.findall("file"):
        for tex in file.findall("texture"):
            tid = tex.get("id")
            require(tid not in result, f"Duplicate alias {tid}")
            result[tid] = (file.get("name"), dict(tex.attrib))
    return result

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--configs", required=True, type=Path)
    parser.add_argument("--textures", required=True, type=Path)
    parser.add_argument("--git", default=r"C:\Program Files\Git\cmd\git.exe")
    args = parser.parse_args()
    manifest = json.loads(read(HERE / "GAMEDATA_LEGACY_LOADING_SEQ_PROGRESS.json"))
    patch_path = HERE / "op22-gamedata-legacy-loading-seq-progress.patch"
    require(sha(read(patch_path)) == manifest["patch_sha256"], "Patch digest mismatch")
    prior = HERE.parent / "legacy-loading-seq-rect"
    require(sha(read(prior / "op22-gamedata-legacy-loading-seq-rect.patch"))
            == manifest["related_candidate_patch_sha256"], "First candidate changed")
    prev = json.loads(read(prior / "GAMEDATA_LEGACY_LOADING_SEQ_RECT.json"))
    require(prev["patch_sha256"] == manifest["related_candidate_patch_sha256"], "Prior manifest mismatch")
    sequence = prev["sequence"]
    textures = args.textures / "ui"
    seq = read(textures / "ui_load.seq")
    require(sha(seq) == sequence["sha256"], "Unexpected loading sequence")
    require([l.strip() for l in seq.decode("ascii").splitlines() if l.strip()] ==
            ["cycled", "1"] + [fr"ui\ui_load{i}" for i in range(1, 16)], "Sequence membership changed")
    for frame in sequence["frames"]:
        b = read(textures / frame["file"])
        require(sha(b) == frame["sha256"] and len(b) == frame["bytes"], "Frame hash/size changed")
        require(b[:4] == b"DDS " and struct.unpack_from("<I4xII", b, 4) == (124, 512, 1024)
                and b[84:88] == b"DXT1", "Unexpected frame format")
    bar = read(textures / "ui_load_progress_bar.dds")
    info = manifest["standalone_bar"]
    require(sha(bar) == info["sha256"] and len(bar) == info["bytes"], "Bar digest mismatch")
    require(bar[:4] == b"DDS " and struct.unpack_from("<7I", bar, 4) ==
            (124, 4111, 37, 268, 1072, 0, 1), "Bar header differs")
    require(struct.unpack_from("<8I", bar, 76) ==
            (32, 65, 0, 32, 0x00ff0000, 0x0000ff00, 0x000000ff, 0xff000000),
            "Bar pixel masks differ")
    require(len(bar[128:]) == 268 * 37 * 4 == info["payload_bytes"] and
            sha(bar[128:]) == info["payload_sha256"], "Bar payload differs")
    require(len(set(bar[131::4])) == info["alpha_values"] and
            min(bar[131::4]) == 0 and max(bar[131::4]) == 255, "Bar alpha proof differs")
    file_map = {}
    for entry in manifest["files"]:
        path = args.configs / Path(entry["file"]).relative_to("gamedata/configs")
        b = read(path)
        require(sha(b) == entry["before_sha256"], f"Wrong preimage {path}")
        if path.parent.name == "textures_descr":
            newline = b"\r\n" if b"\r\n" in b else b"\n"
            old, new = newline.join(OLD_ALIAS), newline.join(NEW_ALIAS)
            require(b.count(old) == 1, "Wrong alias preimage")
            post = b.replace(old, new, 1)
            before_rects, after_rects = rects(ET.fromstring(b)), rects(ET.fromstring(post))
            want_rects = before_rects.copy()
            want_rects["ui_mm_loading_screen"] = (
                r"ui\ui_load", {**want_rects["ui_mm_loading_screen"][1], "height": "512"})
            want_rects["ui_mm_loading_progress_bar"] = (
                r"ui\ui_load_progress_bar", {**want_rects["ui_mm_loading_progress_bar"][1], "y": "0"})
            require(after_rects == want_rects, "Unexpected alias change")
        else:
            require(b.count(OLD_43) == 1, "Wrong 4:3 preimage")
            post = b.replace(OLD_43, NEW_43, 1)
            t0, t1 = ET.fromstring(b), ET.fromstring(post)
            bg = t0.find("./background/auto_static")
            require(bg is not None and bg.attrib == {"width": "1024", "height": "768"},
                    "Background geometry changed")
            bg.set("stretch", "1")
            require(ET.tostring(t0) == ET.tostring(t1), "Unexpected 4:3 layout change")
        require(sha(post) == entry["after_sha256"], f"Wrong expected postimage {path}")
        file_map[entry["file"]] = (b, post, path)
    wide = read(args.configs / "ui" / "ui_mm_loading_screen_16.xml")
    require(sha(wide) in (prev["files"][0]["before_sha256"], prev["files"][0]["after_sha256"]),
            "Unexpected 16:9 layout (only known pre/post of first candidate allowed)")
    for p in (args.configs / "ui" / "ui_mm_loading_screen.xml",
              args.configs / "ui" / "ui_mm_loading_screen_16.xml"):
        node = ET.fromstring(read(p)).find("./loading_progress")
        require(node is not None and node.findtext("texture") == "ui_mm_loading_progress_bar",
                "Progress alias not used")
        require(node.attrib["double_progress"] == "1", "Progress mode changed")
    # Verify both exact patches' active XML identities; do not write to either game tree.
    with tempfile.TemporaryDirectory(prefix="op22-loadseq-progress-") as work:
        for name, (pre, post, path) in file_map.items():
            f = Path(work) / name
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_bytes(pre)
        cmd = [args.git, "-c", "core.autocrlf=false", "apply", "--whitespace=nowarn"]
        subprocess.run(cmd + ["--check", str(patch_path)], cwd=work, check=True)
        subprocess.run(cmd + [str(patch_path)], cwd=work, check=True)
        for name, (pre, post, path) in file_map.items():
            require((Path(work) / name).read_bytes() == post, f"Git postimage differs {name}")
        subprocess.run(cmd + ["--reverse", "--check", str(patch_path)], cwd=work, check=True)
    for name, (pre, post, path) in file_map.items():
        require(read(path) == pre, "Input changed during verification")
    print(json.dumps({"status": "verified_offline", "frames": len(sequence["frames"]),
                      "background_vmax_old": 768/512, "background_vmax_new": 512/512,
                      "progress_vrange_old": [768/512, (768+37)/512],
                      "progress_vrange_new": [0, 1],
                      "standalone_bar_bytes": len(bar), "standalone_alpha_values": info["alpha_values"],
                      "files": manifest["files"], "patch_sha256": manifest["patch_sha256"],
                      "runtime_4_3": "pending", "runtime_16_9": "pending",
                      "live_data_changed": False}, indent=2))

if __name__ == "__main__":
    main()
