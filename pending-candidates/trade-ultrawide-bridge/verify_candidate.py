"""Read-only deployment guard: verifies original source bytes, exact current targets and staged pair."""
import argparse,hashlib,json,re,struct,zlib,xml.etree.ElementTree as ET
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__)
p.add_argument("--dev-root",required=True,type=Path)
p.add_argument("--original-root",required=True,type=Path)
a=p.parse_args()
here=Path(__file__).resolve().parent
m=json.loads((here/"manifest.json").read_text(encoding="utf-8"))
dev=a.dev_root.resolve(); orig=a.original_root.resolve()
if dev==orig:raise SystemExit("DEV and original roots must differ")
def at(root,relative):
    p=(root/relative).resolve()
    if not p.is_relative_to(root):raise SystemExit("path escapes root")
    return p
def sha(data):return hashlib.sha256(data).hexdigest()
def raw(entry):
    with at(orig,entry["archive"]).open("rb") as f:
        f.seek(entry["offset"]);b=f.read(entry["size"])
    if len(b)!=entry["size"] or f"{zlib.crc32(b):08x}"!=entry["crc32"]:raise SystemExit("source mismatch "+entry["record"])
    return b
for e in m["targets"]:
    before=(here/(e["candidate"]+".before")).read_bytes()
    after=(here/e["candidate"]).read_bytes()
    current=at(dev,e["path"]).read_bytes()
    if sha(before)!=e["before_sha256"] or sha(after)!=e["after_sha256"]:raise SystemExit("staging hash mismatch")
    if current not in (before,after):raise SystemExit("unexpected live target; no change "+e["path"])
    print(e["path"],"already applied" if current==after else "verified original target",sha(current))
trade_src=raw(m["trade_source"])
if trade_src!=(here/"trade_21.xml.before").read_bytes():raise SystemExit("trade original mismatch")
atlas_src=raw(m["atlas_source"])
dds_src=raw(m["dds_source"])
if dds_src!=at(dev,"gamedata/textures/ui/ui_inventory2.dds").read_bytes() or sha(dds_src)!=m["dds_source"]["sha256"]:raise SystemExit("original DDS mismatch")
old_atlas=(here/"ui_inventory2.xml.before").read_bytes()
new_atlas=(here/"ui_inventory2.xml").read_bytes()
root=ET.fromstring(new_atlas)
for ident in m["original_atlas_ids"]:
    old_match=re.findall(rb'<texture[^>]*id="'+ident.encode()+rb'"[^>]*/>',atlas_src)
    if len(old_match)!=1 or new_atlas.count(old_match[0])!=1 or old_match[0] in old_atlas:raise SystemExit("missing, changed or duplicate original alias "+ident)
    item=[n for n in root.findall("texture") if n.attrib.get("id")==ident]
    if len(item)!=1:raise SystemExit("duplicate alias "+ident)
    x,y,w,h=(int(item[0].attrib[k]) for k in ("x","y","width","height"))
    if not (0<=x<x+w<=2048 and 0<=y<y+h<=1024):raise SystemExit("atlas out of bounds "+ident)
print("DRY-RUN PASS exact current pair, 7 original aliases and DDS; no live writes")
