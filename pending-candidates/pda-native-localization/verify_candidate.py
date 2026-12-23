"""Read-only guard for exact OP PDA localization projection."""
from pathlib import Path
import argparse,hashlib,json,re,zlib,xml.etree.ElementTree as ET
p=argparse.ArgumentParser(description=__doc__)
p.add_argument("--dev-root",required=True,type=Path)
p.add_argument("--original-root",required=True,type=Path)
a=p.parse_args()
here=Path(__file__).resolve().parent
m=json.loads((here/"manifest.json").read_text(encoding="utf-8"))
dev=a.dev_root.resolve(); orig=a.original_root.resolve()
if dev==orig:raise SystemExit("DEV and original roots must differ")
def at(root,rel):
    path=(root/rel).resolve()
    if not path.is_relative_to(root):raise SystemExit("path escapes root")
    return path
def sha(data):return hashlib.sha256(data).hexdigest()
expected={}
for e in m["sources"]:
    with at(orig,e["archive"]).open("rb") as f:f.seek(e["offset"]);b=f.read(e["size"])
    if sha(b)!=e["source_sha256"] or f"{zlib.crc32(b):08x}"!=e["crc32"]:raise SystemExit("original archive proof mismatch")
    relative="gamedata/configs/"+e["source"].removeprefix("config/")
    if at(dev,relative).read_bytes()!=b:raise SystemExit("DEV root source differs")
    matches=re.findall(rb'<string[^>]*id="'+e["id"].encode()+rb'"[^>]*>.*?</string>',b,re.S)
    if len(matches)!=1 or sha(matches[0])!=e["original_utf8_node_sha256"]:raise SystemExit("original node proof mismatch")
    node=ET.fromstring(matches[0].decode("utf8"))
    if any(node.findtext(lang)!=e["values"][lang] for lang in ("rus","eng")):raise SystemExit("source translation mismatch")
    expected[e["id"]]=e["values"]
for e in m["files"]:
    dst=at(dev,e["target_relative"])
    data=(here/e["payload"]).read_bytes()
    if sha(data)!=e["sha256"]:raise SystemExit("payload hash mismatch")
    root=ET.fromstring(data.decode("cp1251"))
    values={n.attrib["id"]:n.findtext("text") for n in root.findall("string")}
    if values!={k:v[e["language"]] for k,v in expected.items()}:raise SystemExit("projection mismatch")
    if dst.exists() and dst.read_bytes()!=data:raise SystemExit("unexpected target; no change")
    for p in dst.parent.glob("*.xml"):
        if p==dst:continue
        for key in values:
            if re.search(rb'id\s*=\s*(?:"'+key.encode()+rb'"|'+bytes((39,))+key.encode()+bytes((39,))+rb')',p.read_bytes()):raise SystemExit("duplicate native key "+key)
    print(e["target_relative"],"verified existing" if dst.exists() else "verified absent target",e["sha256"])
print("DRY-RUN PASS exact 3 source keys in both languages; no live writes")
