"""Independent read-only verification of staged projection against source, baseline and chunks."""
from pathlib import Path
import argparse,collections,csv,hashlib,html,json,re,xml.etree.ElementTree as ET,zlib
p=argparse.ArgumentParser(description=__doc__)
p.add_argument("--dev-root",required=True,type=Path)
p.add_argument("--original-root",required=True,type=Path)
p.add_argument("--stage",required=True,type=Path)
a=p.parse_args()
dev=a.dev_root.resolve();orig=a.original_root.resolve();stage=a.stage.resolve()
if dev==orig or stage.is_relative_to(dev) or stage.is_relative_to(orig):raise SystemExit("stage must be outside game roots")
m=json.loads((stage/"manifest.json").read_text(encoding="utf-8"))
sha=lambda b:hashlib.sha256(b).hexdigest()
LANGS=("rus","eng")
root=dev/"gamedata/configs/text"
def at(parent,rel):
    path=(parent/rel).resolve()
    if not path.is_relative_to(parent):raise SystemExit("path escapes root")
    return path
def strings(b,lang):
    t=ET.fromstring(b)
    result=collections.defaultdict(list)
    for n in t.findall("string"):
        v=n.findall(lang)
        if len(v)==1 and not len(v[0]) and v[0].text is not None:
            result[n.attrib.get("id","")].append(v[0].text)
    return result
source_values={lang:{} for lang in LANGS}
for e in m["source_records"]:
    with at(orig,e["archive"]).open("rb") as f:f.seek(e["offset"]);b=f.read(e["size"])
    if sha(b)!=e["sha256"] or f"{zlib.crc32(b):08x}"!=e["crc32"]:raise SystemExit("original provenance changed "+e["file"])
    live=at(root,e["file"]).read_bytes()
    if sha(live)!=e["local_sha256"]:raise SystemExit("root local source changed; regenerate "+e["file"])
    if e["source_mode"]!="strict":continue
    for lang in LANGS:
        ov=strings(b,lang);lv=ov if live==b else strings(live,lang)
        for key,vals in ov.items():
            if len(vals)==1 and lv.get(key)==vals:
                source_values[lang].setdefault(key,set()).add(vals[0])
# Parse quoted native IDs with matched delimiters; apostrophes inside double quotes
# are real ID characters, including the original-priority Bandit's flash.
id_re=re.compile(rb'<string\b[^>]*\bid\s*=\s*(?:"([^"]*)"|\x27([^\x27]*)\x27)[^>]*>',re.S)
native_ids={lang:set() for lang in LANGS}
for lang in LANGS:
    current={x.name:sha(x.read_bytes()) for x in (root/lang).glob("*.xml")}
    for x in (root/lang).glob("*.xml"):
        raw=x.read_bytes();enc="utf-8-sig" if b"utf-8" in raw[:200].lower() else "cp1251"
        native_ids[lang].update(html.unescape((first or second).decode(enc)) for first,second in id_re.findall(raw))
    baseline={x["file"]:x["sha256"] for x in m["native_baseline"][lang]}
    if current!=baseline:raise SystemExit("native language baseline changed; regenerate before deployment: "+lang+", changed="+str(sorted(k for k in current.keys()|baseline.keys() if current.get(k)!=baseline.get(k))[:12]))
expected={}
with (stage/"rows.csv").open("r",encoding="utf-8",newline="") as f:
    for row in csv.DictReader(f):
        if row["status"]=="candidate":
            k=(row["language"],row["id"])
            if k in expected:raise SystemExit("duplicate manifest ID")
            expected[k]=(row["value_utf8_sha256"],row["chunk"])
observed=set()
for lang in LANGS:
    for e in m["summary"]["language"][lang]["chunks"]:
        data=at(stage,e["payload"]).read_bytes()
        if sha(data)!=e["sha256"] or len(data)!=e["bytes"] or len(data)>262144:raise SystemExit("candidate hash/size mismatch")
        if at(dev,e["target_relative"]).exists():raise SystemExit("target exists; regenerate")
        node=ET.fromstring(data.decode("cp1251"))
        texts=node.findall("string")
        if len(texts)!=e["rows"] or len(texts)>500:raise SystemExit("chunk row count")
        for n in texts:
            k=(lang,n.attrib["id"]);v=n.findtext("text")
            if k[1] in native_ids[lang] or k in observed or expected.get(k)!=(sha(v.encode("utf-8")),Path(e["payload"]).name):raise SystemExit("candidate id/hash/chunk mismatch "+str(k))
            if source_values[lang].get(k[1])!={v}:raise SystemExit("independent original/current Unicode mismatch "+str(k))
            observed.add(k)
if observed!=set(expected):raise SystemExit("candidate rows missing")
print("INDEPENDENT PASS",len(observed),"rows /",sum(x["chunk_count"] for x in m["summary"]["language"].values()),"chunks; native baseline, all archive proofs, exact Unicode, no live writes")
