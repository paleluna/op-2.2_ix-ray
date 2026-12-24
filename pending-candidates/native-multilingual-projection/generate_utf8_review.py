"""Review-only projection of the 39 original exact UTF-8 values excluded by CP1251.
No deployment routine. Requires exact existing strict+fragment stage metadata,
original archived SHA/CRC and matching DEV local values. Preserve all codepoints.
Actual game font/wrapping/ellipsis proof is still required before live deployment.
"""
from pathlib import Path
import argparse,collections,csv,hashlib,html,json,re,xml.etree.ElementTree as ET,zlib,unicodedata
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--dev-root',required=True,type=Path);p.add_argument('--original-root',required=True,type=Path);p.add_argument('--strict-stage',required=True,type=Path);p.add_argument('--fragment-stage',required=True,type=Path);p.add_argument('--output',required=True,type=Path);p.add_argument('--write-stage',action='store_true');a=p.parse_args()
dev=a.dev_root.resolve(strict=True);orig=a.original_root.resolve(strict=True);stages=[a.strict_stage.resolve(strict=True),a.fragment_stage.resolve(strict=True)];out=a.output.resolve();assert dev.name.lower().endswith(' dev') and dev!=orig and all(not x.is_relative_to(y) for x in [*stages,out] for y in (dev,orig)) and out not in stages
sha=lambda b:hashlib.sha256(b).hexdigest();root=dev/'gamedata/configs/text';langs=('rus','eng');meta=[];stage_hashes=[];manifests=[]
for s in stages:
    mb=(s/'manifest.json').read_bytes();stage_hashes.append(sha(mb));manifests.append(json.loads(mb))
    with (s/'rows.csv').open(encoding='utf-8',newline='') as f:
        meta.extend(x for x in csv.DictReader(f) if x['status']=='nonrepresentable_cp1251')
assert collections.Counter(r['language'] for r in meta)=={'rus':1,'eng':38} and len({(r['language'],r['id']) for r in meta})==39
assert manifests[1]['summary']['strict_stage_manifest_sha256']==stage_hashes[0]
sources={e['file']:e for e in manifests[0]['source_records']};values={};file_records={};baseline={};existing={};
# Verify installed strict and fragment XML payloads, then snapshot current native directory.
id_re=re.compile(rb'<string\b[^>]*\bid\s*=\s*(?:"([^"]*)"|\x27([^\x27]*)\x27)[^>]*>',re.S)
for lang in langs:
    baseline[lang]=[];existing[lang]=set()
    for f in sorted((root/lang).glob('*.xml'),key=lambda f:f.name.lower()):
        raw=f.read_bytes();enc='utf-8-sig' if b'utf-8' in raw[:200].lower() else 'cp1251'
        existing[lang].update(html.unescape((x or y).decode(enc)) for x,y in id_re.findall(raw));baseline[lang].append({'file':f.name,'bytes':len(raw),'sha256':sha(raw)})
    for m in manifests:
        for e in m['summary']['language'][lang]['chunks']:
            target=(dev/e['target_relative']).resolve(strict=True);assert target.is_relative_to(dev) and sha(target.read_bytes())==e['sha256']
for r in meta:
    lang,key=r['language'],r['id'];assert key not in existing[lang] and '|' not in r['sources'];e=sources[r['sources']];af=(orig/e['archive']).resolve(strict=True);assert af.is_relative_to(orig)
    with af.open('rb') as f:f.seek(e['offset']);b=f.read(e['size'])
    assert len(b)==e['size'] and sha(b)==e['sha256'] and f'{zlib.crc32(b):08x}'==e['crc32']
    local=(root/e['file']).resolve(strict=True);assert local.is_relative_to(root.resolve());live=local.read_bytes();assert sha(live)==e['local_sha256']
    def extract(raw):
        if e['source_mode']=='strict':nodes=ET.fromstring(raw).findall('string');ns=[n for n in nodes if n.get('id')==key]
        else:
            assert e['file']=='cycle_task.xml' and e['invalid_ids']==['tm_052006_text'];s=raw.decode(e['source_encoding']);s,n=re.subn(r'<string\s+id="tm_052006_text"[^>]*>.*?</string>','',s,flags=re.S);assert n==1;ns=[n for n in ET.fromstring(s).findall('string') if n.get('id')==key]
        assert len(ns)==1 and len(ns[0].findall(lang))==1 and not len(ns[0].find(lang));v=ns[0].findtext(lang);assert v and v.strip();return v
    value=extract(b);assert extract(live)==value and sha(value.encode('utf8'))==r['value_utf8_sha256']
    try:value.encode('cp1251')
    except UnicodeEncodeError:pass
    else:raise ValueError('value is now CP1251 representable unexpectedly')
    values[(lang,key)]=value;file_records[e['file']]=e
HEADER=b'<?xml version="1.0" encoding="utf-8" ?>\r\n<string_table>\r\n';FOOTER=b'</string_table>\r\n';generated={};entries=[];chars=collections.Counter();chunks=[]
for lang in langs:
    parts=[];count=0
    for (ln,k),v in sorted(values.items()):
        if ln!=lang:continue
        # Consecutive physical newlines would be collapsed by IReader::r_string.
        text=html.escape(v,quote=False)
        text=re.sub(r'\n(?=\n)','&#10;',text)
        row=('\t<string id="'+html.escape(k,quote=True)+'"><text>'+text+'</text></string>\r\n').encode('utf-8');maxline=max(map(len,re.split(rb'\r\n|\n|\r',row)));assert maxline<4095 and b'\x00' not in row and not any(l.lstrip(b' \t').startswith(b'#') and b'#include' in l for l in re.split(rb'\r\n|\n|\r',row));parts.append(row);count+=1
        special=sorted({c for c in v if not c.encode('cp1251',errors='ignore')});chars.update(special);maxlogical=max(len(x.encode('utf8')) for x in re.split(r'\\n|\n',v));entries.append({'language':lang,'id':k,'source':next(x['sources'] for x in meta if x['language']==ln and x['id']==k),'value_utf8_sha256':sha(v.encode()),'bytes_utf8':len(v.encode()),'max_physical_xml_line_bytes':maxline,'max_logical_line_bytes':maxlogical,'non_cp1251_codepoints':[f'U+{ord(c):04X}' for c in special],'requires_long_text_render_review':maxlogical>=2048})
    data=HEADER+b''.join(parts)+FOOTER;assert len(data)<262144;parsed=ET.fromstring(data);assert {n.get('id'):n.findtext('text') for n in parsed.findall('string')}=={k:v for (ln,k),v in values.items() if ln==lang};digest=sha(data);filename=f'ui_st_op22_utf8_review_{lang}_{digest[:12]}.xml';target=f'gamedata/configs/text/{lang}/{filename}';assert not (dev/target).exists();generated[f'{lang}/{filename}']=data;chunks.append({'language':lang,'payload':f'{lang}/{filename}','suggested_target':target,'sha256':digest,'bytes':len(data),'rows':count})
manifest={'status':'REVIEW_ONLY_NOT_DEPLOYABLE','why':'Exact UTF8 XML parser/storage candidate; actual native UTF8 lookup and rendered font/wrapping/ellipsis need runtime proof. Long EN diary deferred pending proven multiline renderer bounds. No game files written.','strict_fragment_manifest_sha256':stage_hashes,'native_baseline':baseline,'source_records':list(file_records.values()),'entries':entries,'chunks':chunks,'unicode_chars':{f'U+{ord(c):04X}':unicodedata.name(c,'?') for c in chars}}
print(json.dumps({'status':manifest['status'],'rows':dict(collections.Counter(e['language'] for e in entries)),'chunks':chunks,'max_xml_line':max(e['max_physical_xml_line_bytes'] for e in entries),'long_review':[e['id'] for e in entries if e['requires_long_text_render_review']],'unicode_chars':manifest['unicode_chars']},indent=2))
if a.write_stage:
    out.mkdir(parents=True,exist_ok=True)
    def put(rel,b):
        f=(out/rel).resolve();assert f.is_relative_to(out);f.parent.mkdir(parents=True,exist_ok=True)
        if f.exists():assert f.read_bytes()==b
        else:f.write_bytes(b)
    for rel,b in generated.items():put(rel,b)
    put('manifest.json',json.dumps(manifest,indent=2,ensure_ascii=True).encode());print('ISOLATED UTF8 REVIEW STAGE PASS 39 exact proposed rows; no live writes')
else:print('NO WRITES')
