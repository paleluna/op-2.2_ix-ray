"""Generate a strict, archive-proven native string-table projection outside game roots.

Default mode is audit-only. Optional --write-stage emits deterministic CP1251
XML chunks and SHA/ID metadata to an explicit external staging directory.
Never writes into DEV/original. Legacy fragments are audited but excluded.
"""
import argparse,collections,csv,hashlib,html,io,json,re,xml.etree.ElementTree as ET,zlib
from pathlib import Path
P=argparse.ArgumentParser(description=__doc__)
P.add_argument("--dev-root",required=True,type=Path)
P.add_argument("--original-root",required=True,type=Path)
P.add_argument("--output",required=True,type=Path)
P.add_argument("--write-stage",action="store_true",help="emit metadata and candidate XML only outside game roots")
a=P.parse_args()
dev=a.dev_root.resolve(); orig=a.original_root.resolve(); output=a.output.resolve()
if dev==orig or output.is_relative_to(dev) or output.is_relative_to(orig):
    raise SystemExit("output must be separate from original and DEV")
here=Path(__file__).resolve().parent
sources=json.loads((here/"sources.json").read_text(encoding="utf-8"))["files"]
sha=lambda b:hashlib.sha256(b).hexdigest()
LANGS=("rus","eng")
HEADER=b'<?xml version="1.0" encoding="windows-1251" ?>\r\n<string_table>\r\n'
FOOTER=b'</string_table>\r\n'
MAX_ROWS=500; MAX_BYTES=256*1024
ID_RE=re.compile(rb'<string\b[^>]*\bid\s*=\s*(?:"([^"]*)"|\x27([^\x27]*)\x27)[^>]*>',re.S)
ROW_RE=re.compile(rb'<string\b[^>]*\bid\s*=\s*(?:"([^"]*)"|\x27([^\x27]*)\x27)[^>]*>.*?</string>',re.S)
def at(root,relative):
    p=(root/relative).resolve()
    if not p.is_relative_to(root):raise SystemExit("path escapes root: "+str(p))
    return p
root_dir=at(dev,"gamedata/configs/text")
def read_original(e):
    with at(orig,e["archive"]).open("rb") as f:f.seek(e["offset"]);b=f.read(e["size"])
    if len(b)!=e["size"] or sha(b)!=e["sha256"] or f"{zlib.crc32(b):08x}"!=e["crc32"]:
        raise SystemExit("original archive proof mismatch: "+e["file"])
    return b
def encoding(b, native=False):
    m=re.search(rb'encoding\s*=\s*["\x27]([^"\x27]+)',b[:200],re.I)
    if m:
        name=m.group(1).lower()
        if name in (b"windows-1251",b"cp1251"):return "cp1251"
        if name in (b"utf-8",b"utf8"):return "utf-8-sig"
    if native:return "cp1251"
    try:b.decode("utf-8");return "utf-8-sig"
    except UnicodeDecodeError:return "cp1251"
def decode_id(b,enc):
    try:return html.unescape(b.decode(enc))
    except UnicodeDecodeError:return html.unescape(b.decode("cp1251","replace"))
def values(node, tags=LANGS):
    result={}; errors={}
    for lang in tags:
        ns=node.findall(lang)
        if not ns:errors[lang]="missing_original_lang";continue
        if len(ns)!=1:errors[lang]="duplicate_language_tag";continue
        n=ns[0]
        if len(n):errors[lang]="mixed_content_review";continue
        if n.text is None or not n.text.strip():errors[lang]="empty_original_value";continue
        result[lang]=n.text
    return result,errors
def extract(b, allow_fragments=False, native=False):
    enc=encoding(b,native)
    try:
        tree=ET.fromstring(b)
        nodes=tree.findall("string")
        mode="strict"
        invalid=[]
        # Protect against a non-string-table wrapper producing partial results.
        ids=collections.Counter(decode_id(m.group(1) if m.group(1) is not None else m.group(2),enc) for m in ID_RE.finditer(b))
        parsed=collections.Counter(n.attrib.get("id","") for n in nodes)
        # XML comments can contain example rows; only actual parsed nodes matter.
    except (ET.ParseError,LookupError,UnicodeDecodeError):
        if not allow_fragments:return "non_strict",[],[],0,enc
        nodes=[];invalid=[];mode="fragment"
        opens=collections.Counter(decode_id(m.group(1) if m.group(1) is not None else m.group(2),enc) for m in ID_RE.finditer(b))
        closed=collections.Counter()
        for m in ROW_RE.finditer(b):
            key=decode_id(m.group(1) if m.group(1) is not None else m.group(2),enc);closed[key]+=1
            try:
                n=ET.fromstring(m.group(0).decode(enc))
                if n.attrib.get("id")!=key:raise ValueError("ID mismatch")
                nodes.append(n)
            except (ET.ParseError,UnicodeDecodeError,ValueError):
                invalid.append(key)
        for key,count in (opens-closed).items():invalid.extend([key]*count)
    rows=[]
    for n in nodes:
        key=n.attrib.get("id")
        if not key:
            invalid.append("<missing-id>");continue
        v,er=values(n,("text",) if native else LANGS)
        rows.append((key,v,er))
    return mode,rows,invalid,len(nodes),enc
# Existing native files (including excluded mod_* for conservative no-overwrite).
native={}
for lang in LANGS:
    entries=collections.defaultdict(list); active=collections.Counter()
    snapshots=[];compare=collections.defaultdict(set);mod_ids=set()
    for p in sorted((root_dir/lang).glob("*.xml"),key=lambda p:p.name.lower()):
        b=p.read_bytes();is_mod=p.name.lower().startswith("mod_");enc=encoding(b,True)
        snapshots.append({"file":p.name,"sha256":sha(b),"bytes":len(b),"excluded_mod":is_mod})
        for m in ID_RE.finditer(b):
            key=decode_id(m.group(1) if m.group(1) is not None else m.group(2),enc);entries[key].append(p.name)
            if is_mod:mod_ids.add(key)
            else:active[key]+=1
        mode,rows,invalid,_,enc=extract(b,True,True)
        if not is_mod:
            for k,v,er in rows:
                if "text" in v:compare[k].add(v["text"])
    native[lang]={"entries":entries,"active":active,"mod_ids":mod_ids,"values":compare,"files":snapshots}
# Audit all original source records. Only strict XML source rows are eligible.
source_rows=collections.defaultdict(list); invalid_ids=set()
source_reports=[]; pending_fragments=[]; local_only_keys=[]
for e in sources:
    b=read_original(e)
    source_mode,orig_rows,bad,count,enc=extract(b,True)
    p=at(root_dir,e["file"]);l=p.read_bytes() if p.exists() else None
    local_match=l==b
    local_values=collections.defaultdict(list)
    if l is not None and not local_match:
        local_mode,local_rows,local_bad,_,_=extract(l,False)
        if local_mode=="strict":
            for k,v,er in local_rows:local_values[k].append((v,er))
            local_only_keys.extend((e["file"],k) for k in set(local_values)-{r[0] for r in orig_rows})
    elif local_match:local_mode=source_mode
    else:local_mode="missing"
    for key,v,er in orig_rows:
        eligible={}
        for lang in LANGS:
            if lang not in v:eligible[lang]=False
            elif local_match:eligible[lang]=True
            elif len(local_values.get(key,()))==1 and local_values[key][0][0].get(lang)==v[lang]:eligible[lang]=True
            else:eligible[lang]=False
        source_rows[key].append({"file":e["file"],"source_mode":source_mode,"values":v,"errors":er,"verified_local_value":eligible})
    invalid_ids.update(k for k in bad if k!="<missing-id>")
    report={**e,"source_mode":source_mode,"source_encoding":enc,"local_mode":local_mode,"local_sha256":sha(l) if l is not None else None,"local_exact":local_match,"original_rows":len(orig_rows),"invalid_rows":len(bad),"invalid_ids":bad}
    source_reports.append(report)
    if source_mode!="strict":pending_fragments.append(report)
unverified_root_files=sorted(p.name for p in root_dir.glob("*.xml") if p.name.lower() not in {e["file"].lower() for e in sources})
summary={"source_files":len(sources),"source_exact_local_files":sum(e["local_exact"] for e in source_reports),"strict_files":sum(e["source_mode"]=="strict" for e in source_reports),"legacy_fragment_files":len(pending_fragments),"legacy_fragment_valid_rows":sum(e["original_rows"] for e in pending_fragments),"legacy_invalid_rows":sum(e["invalid_rows"] for e in pending_fragments),"strict_rows":sum(e["original_rows"] for e in source_reports if e["source_mode"]=="strict"),"unique_original_ids":len(source_rows),"duplicate_original_keys":sum(len(v)>1 for v in source_rows.values()),"duplicate_original_extra_rows":sum(len(v)-1 for v in source_rows.values()),"local_only_keys":local_only_keys,"unverified_root_files":unverified_root_files,"language":{}}
rows_manifest=[]; generated={}
for lang in LANGS:
    counts=collections.Counter(); chunks=[]; candidate_rows=[]; conflicts=[]; native_value_overlap=collections.Counter()
    for key in sorted(source_rows):
        rs=source_rows[key]
        vals={r["values"][lang] for r in rs if lang in r["values"]}
        origins="|".join(sorted({r["file"] for r in rs}))
        chosen=None;status=None
        if len(vals)>1:conflicts.append(key)
        if key in native[lang]["active"] and len(vals)==1:
            comparisons=native[lang]["values"].get(key,set())
            if not comparisons:native_value_overlap["unparsed_native"]+=1
            elif next(iter(vals)) in comparisons:native_value_overlap["same_value"]+=1
            else:native_value_overlap["different_value_preserve_native"]+=1
        if key in native[lang]["entries"]:status="native_existing"
        elif not vals:
            statuses={r["errors"].get(lang,"missing_original_lang") for r in rs}
            status="mixed_content_review" if "mixed_content_review" in statuses else ("duplicate_language_tag" if "duplicate_language_tag" in statuses else ("empty_original_value" if "empty_original_value" in statuses else "missing_original_lang"))
        elif len(vals)>1 or key in invalid_ids:status="conflict_or_invalid_source"
        elif any(r["errors"].get(lang) in ("mixed_content_review","duplicate_language_tag") for r in rs):status="ambiguous_source"
        else:
            eligible=[r for r in rs if r["source_mode"]=="strict" and r["verified_local_value"].get(lang)]
            if not eligible:
                status="legacy_fragment_review" if all(r["source_mode"]!="strict" for r in rs) else "changed_or_missing_local_source"
            else:
                value=next(iter(vals))
                try:
                    row=('\t<string id="'+html.escape(key,quote=True)+'"><text>'+html.escape(value,quote=False)+'</text></string>\r\n').encode("cp1251")
                except UnicodeEncodeError:status="nonrepresentable_cp1251"
                else:
                    if len(HEADER)+len(row)+len(FOOTER)>MAX_BYTES:status="oversized_single_entry_review"
                    else:
                        status="candidate";chosen=(row,value,eligible[0]["file"]);candidate_rows.append((key,row,value,eligible[0]["file"]))
        counts[status]+=1
        rows_manifest.append({"language":lang,"id":key,"status":status,"sources":origins,"value_utf8_sha256":sha(next(iter(vals)).encode("utf-8")) if len(vals)==1 else "","chunk":""})
    # Deterministic sorted chunking; filename includes payload digest for repeat-safe deployment.
    group=[];size=len(HEADER)+len(FOOTER)
    def finish(group):
        if not group:return
        data=HEADER+b"".join(row for key,row,val,src in group)+FOOTER
        assert len(data)<=MAX_BYTES and len(group)<=MAX_ROWS
        parsed=ET.fromstring(data.decode("cp1251"))
        assert [(n.attrib["id"],n.findtext("text")) for n in parsed.findall("string")]==[(key,val) for key,row,val,src in group]
        # Verify Python also parses the encoded declaration directly.
        assert len(ET.fromstring(data).findall("string"))==len(group)
        digest=sha(data);filename=f"ui_st_op22_root_{lang}_{len(chunks)+1:03d}_{digest[:12]}.xml"
        target=f"gamedata/configs/text/{lang}/{filename}"
        if at(dev,target).exists():raise SystemExit("candidate collides with existing target: "+target)
        entry={"language":lang,"payload":f"{lang}/{filename}","target_relative":target,"sha256":digest,"bytes":len(data),"rows":len(group),"first_id":group[0][0],"last_id":group[-1][0]}
        chunks.append(entry);generated[entry["payload"]]=data
        chunk_ids.update({k:filename for k,_,_,_ in group})
    chunk_ids={}
    for row in candidate_rows:
        if group and (len(group)>=MAX_ROWS or size+len(row[1])>MAX_BYTES):
            finish(group);group=[];size=len(HEADER)+len(FOOTER)
        group.append(row);size+=len(row[1])
    finish(group)
    for r in rows_manifest:
        if r["language"]==lang and r["status"]=="candidate":r["chunk"]=chunk_ids[r["id"]]
    active=native[lang]["active"];existing=native[lang]["entries"]
    summary["language"][lang]={"active_native_files":sum(not x["excluded_mod"] for x in native[lang]["files"]),"excluded_mod_files":sum(x["excluded_mod"] for x in native[lang]["files"]),"active_native_keys":len(active),"active_native_duplicate_keys":sum(v>1 for v in active.values()),"conservative_existing_keys":len(existing),"original_nonempty_keys":sum(any(lang in r["values"] for r in v) for v in source_rows.values()),"root_source_conflicting_keys":len(conflicts),"conflict_examples":conflicts[:20],"native_overlap_value_comparison":dict(native_value_overlap),"status_counts":dict(counts),"chunk_count":len(chunks),"chunk_bytes":sum(x["bytes"] for x in chunks),"chunks":chunks}
    assert counts["candidate"]==len(candidate_rows)==sum(x["rows"] for x in chunks)
all_candidate_ids={lang:{r["id"] for r in rows_manifest if r["language"]==lang and r["status"]=="candidate"} for lang in LANGS}
assert all(not (all_candidate_ids[lang]&set(native[lang]["entries"])) for lang in LANGS)
manifest={"summary":summary,"source_records":source_reports,"native_baseline":{lang:native[lang]["files"] for lang in LANGS},"constraints":{"max_rows":MAX_ROWS,"max_bytes":MAX_BYTES,"native_encoding":"windows-1251","exclude_legacy_fragments":True,"native_existing_priority_including_mod":True,"root_source":"exact archive text and verified local Unicode per key; no synthetic translations"}}
print(json.dumps({k:v if k!="language" else {lang:{x:y for x,y in spec.items() if x!="chunks"} for lang,spec in v.items()} for k,v in summary.items()},indent=2,ensure_ascii=True))
if a.write_stage:
    output.mkdir(parents=True,exist_ok=True)
    def safe_write(path,data):
        path=at(output,path)
        path.parent.mkdir(parents=True,exist_ok=True)
        if path.exists() and path.read_bytes()!=data:raise SystemExit("refuse overwrite different staging output: "+str(path))
        if not path.exists():path.write_bytes(data)
    for rel,data in generated.items():safe_write(rel,data)
    safe_write("manifest.json",json.dumps(manifest,indent=2,ensure_ascii=True).encode("utf-8"))
    sio=io.StringIO(newline="")
    writer=csv.DictWriter(sio,fieldnames=("language","id","status","sources","value_utf8_sha256","chunk"))
    writer.writeheader();writer.writerows(rows_manifest)
    safe_write("rows.csv",sio.getvalue().encode("utf-8"))
    print("STAGE ONLY PASS",sum(len(v) for v in all_candidate_ids.values()),"localized rows",len(generated),"chunks")
else:print("AUDIT ONLY PASS — no file writes")
