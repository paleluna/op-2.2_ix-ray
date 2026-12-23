"""Independent read-only UTF8 review stage verifier. No deploy action.
Checks current native directory snapshot, exact original archive records and DEV
source text, non-CP1251 character preservation, unique string IDs and roundtrip.
"""
from pathlib import Path
import argparse,collections,hashlib,html,json,re,xml.etree.ElementTree as ET,zlib
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--dev-root',required=True,type=Path);p.add_argument('--original-root',required=True,type=Path);p.add_argument('--stage',required=True,type=Path);a=p.parse_args();dev=a.dev_root.resolve(strict=True);orig=a.original_root.resolve(strict=True);stage=a.stage.resolve(strict=True);assert dev.name.lower().endswith(' dev') and not stage.is_relative_to(dev) and not stage.is_relative_to(orig);m=json.loads((stage/'manifest.json').read_bytes());assert m['status']=='REVIEW_ONLY_NOT_DEPLOYABLE';sha=lambda b:hashlib.sha256(b).hexdigest();root=dev/'gamedata/configs/text';sources={e['file']:e for e in m['source_records']};values={};natives={};langs=('rus','eng');id_re=re.compile(rb'<string\b[^>]*\bid\s*=\s*(?:"([^"]*)"|\x27([^\x27]*)\x27)[^>]*>',re.S)
for lang in langs:
    current={};ids=set()
    for f in (root/lang).glob('*.xml'):
        raw=f.read_bytes();current[f.name]=sha(raw);enc='utf-8-sig' if b'utf-8' in raw[:200].lower() else 'cp1251';ids.update(html.unescape((first or second).decode(enc)) for first,second in id_re.findall(raw))
    assert current=={e['file']:e['sha256'] for e in m['native_baseline'][lang]},'native baseline changed; regenerate review stage';natives[lang]=ids
for row in m['entries']:
    lang,key,source=row['language'],row['id'],row['source'];e=sources[source];af=(orig/e['archive']).resolve(strict=True);assert af.is_relative_to(orig)
    with af.open('rb') as f:f.seek(e['offset']);b=f.read(e['size'])
    assert len(b)==e['size'] and sha(b)==e['sha256'] and f'{zlib.crc32(b):08x}'==e['crc32']
    local=(root/source).resolve(strict=True);assert local.is_relative_to(root.resolve()) and sha(local.read_bytes())==e['local_sha256']
    # Independent isolated row matching, not full-wrapper removal as generator uses.
    def read(raw):
        text=raw.decode(e['source_encoding']);text=re.sub(r'<!--.*?-->','',text,flags=re.S);matches=re.findall(r'<string\b[^>]*\bid\s*=\s*(?:"'+re.escape(key)+r'"|\x27'+re.escape(key)+r'\x27)[^>]*>.*?</string>',text,re.S);assert len(matches)==1,(source,key);n=ET.fromstring(matches[0]);assert n.get('id')==key and len(n.findall(lang))==1 and not len(n.find(lang));v=n.findtext(lang);assert v and v.strip();return v
    v=read(b);assert read(local.read_bytes())==v and sha(v.encode('utf8'))==row['value_utf8_sha256'];expected_unicode={f'U+{ord(c):04X}' for c in v if not c.encode('cp1251',errors='ignore')};assert expected_unicode==set(row['non_cp1251_codepoints']) and expected_unicode;assert key not in natives[lang] and (lang,key) not in values;values[lang,key]=v
seen=set()
for chunk in m['chunks']:
    f=(stage/chunk['payload']).resolve(strict=True);assert f.is_relative_to(stage);b=f.read_bytes();assert sha(b)==chunk['sha256'] and len(b)==chunk['bytes'] and b'encoding="utf-8"' in b[:100];assert not (dev/chunk['suggested_target']).exists();assert max(map(len,re.split(rb'\r\n|\n|\r',b)))<4095
    parsed=ET.fromstring(b);lang=chunk['language'];rows=parsed.findall('string');assert len(rows)==chunk['rows']
    for n in rows:
        key=(lang,n.attrib['id']);assert key not in seen and n.findtext('text')==values[key];seen.add(key)
assert seen==set(values) and collections.Counter(k[0] for k in seen)=={'rus':1,'eng':38}
print('INDEPENDENT UTF8 REVIEW PASS 39 exact original values; native baseline unchanged; no live writes; not game rendering proof')
