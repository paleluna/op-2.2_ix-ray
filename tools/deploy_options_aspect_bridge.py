"""Guarded deployment of exact OP menu XML; defaults to dry-run."""
from pathlib import Path
import argparse,hashlib,json,zlib,xml.etree.ElementTree as ET,os,tempfile,subprocess
p=argparse.ArgumentParser(description=__doc__)
p.add_argument("--dev-root",required=True,type=Path,help="OP-2.2 dev root (parent of gamedata)")
p.add_argument("--original-root",required=True,type=Path,help="Original OP-2.2 root")
p.add_argument("--apply",action="store_true",help="Replace only known incompatible stock IX shadow")
a=p.parse_args()
here=Path(__file__).resolve().parents[1]
m=json.loads((here/"patches/GAMEDATA_OPTIONS_ASPECT_BRIDGE.json").read_text(encoding="utf-8"))
root=a.dev_root.resolve()
orig=a.original_root.resolve()
if root==orig or not root.name.casefold().endswith(" dev"): raise SystemExit("DEV and original roots must differ; DEV suffix required")
def file_at(base,rel):
    path=(base/rel).resolve()
    if not path.is_relative_to(base): raise SystemExit(f"path escapes root: {path}")
    return path
def sha(data): return hashlib.sha256(data).hexdigest()
dst=file_at(root,m["target"])
base=file_at(root,m["base"])
if file_at(root,m["unexpected_aspect_override"]).exists(): raise SystemExit("unexpected _21 override; review")
after=base.read_bytes()
if sha(after)!=m["after_sha256"]: raise SystemExit("current OP base differs from proven original")
with file_at(orig,m["original_archive"]).open("rb") as f:
    f.seek(m["original_archive_offset"])
    src=f.read(m["original_archive_size"])
if src!=after or f"{zlib.crc32(src):08x}"!=m["original_archive_crc32"]: raise SystemExit("original proof mismatch")
current=dst.read_bytes()
if sha(current) not in (m["before_sha256"],m["after_sha256"]): raise SystemExit("unexpected target; no change")
tree=ET.fromstring(after)
for entry in m["proof"].values():
    for call in entry["active_literal_calls"]:
        node=tree
        for tag in call.split(":"):
            node=node.find(tag)
            if node is None: raise SystemExit(f"missing candidate node: {call}")
    if sha(file_at(root,entry["script"]).read_bytes())!=entry["script_sha256"]:
        raise SystemExit(f"menu script changed: {entry['script']}, review references")
print(f"Verified original bytes, all 86 menu-call paths, current target {sha(current)}, candidate {sha(after)}")
if current==after: print("ALREADY APPLIED"); raise SystemExit(0)
if not a.apply: print("DRY-RUN PASS — no live files modified"); raise SystemExit(0)
if b"xrEngine.exe" in subprocess.check_output(["tasklist","/FI","IMAGENAME eq xrEngine.exe","/FO","CSV","/NH"]): raise SystemExit("stop DEV test before changing XML")
backup=here/".local/gamedata-patch-backup"/m["before_sha256"]/m["target"]
if backup.exists() and sha(backup.read_bytes())!=m["before_sha256"]: raise SystemExit("backup differs")
if not backup.exists():
    backup.parent.mkdir(parents=True,exist_ok=True)
    with backup.open("xb") as handle: handle.write(current)
fd,tmp=tempfile.mkstemp(prefix=".op22-ui_mm_opt_16-",suffix=".tmp",dir=dst.parent)
try:
    with os.fdopen(fd,"wb") as w: w.write(after)
    if dst.read_bytes()!=current: raise SystemExit("target changed between verification and apply")
    os.replace(tmp,dst)
    if dst.read_bytes()!=after: raise SystemExit("post-write verification failed")
finally:
    if os.path.exists(tmp): os.unlink(tmp)
print("APPLIED exact original XML to known stock shadow:",dst)
