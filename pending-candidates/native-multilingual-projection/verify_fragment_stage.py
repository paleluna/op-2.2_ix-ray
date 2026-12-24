"""Independent second-stage verification: full-fragment wrapper parse, original archive proof,
local exact source identity, installed strict+base native baseline, no duplicate IDs.
No writes. Suitable for guarded deploy_verified.py as --verifier.
"""
from pathlib import Path
import argparse,collections,csv,hashlib,html,json,re,xml.etree.ElementTree as ET,zlib
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--dev-root',required=True,type=Path);p.add_argument('--original-root',required=True,type=Path);p.add_argument('--stage',required=True,type=Path);a=p.parse_args()
dev=a.dev_root.resolve(strict=True);orig=a.original_root.resolve(strict=True);stage=a.stage.resolve(strict=True);assert dev!=orig and dev.name.lower().endswith(' dev') and not stage.is_relative_to(dev) and not stage.is_relative_to(orig)
sha=lambda b:hashlib.sha256(b).hexdigest();langs=('rus','eng');root=dev/'gamedata/configs/text'
manifest=json.loads((stage/'manifest.json').read_bytes());strict_bytes=(stage/'strict-manifest.json').read_bytes();strict=json.loads(strict_bytes);assert sha(strict_bytes)==manifest['summary']['strict_stage_manifest_sha256']
assert manifest['source_records']==strict['source_records']
strict_ids=set();legacy=collections.defaultdict(list); malformed=set()
for e in strict['source_records']:
    af=(orig/e['archive']).resolve(strict=True);assert af.is_relative_to(orig)
    with af.open('rb') as f:f.seek(e['offset']);b=f.read(e['size'])
    assert len(b)==e['size'] and sha(b)==e['sha256'] and f'{zlib.crc32(b):08x}'==e['crc32'],e['file']
    local=(root/e['file']).resolve(strict=True);assert local.is_relative_to(root.resolve()) and sha(local.read_bytes())==e['local_sha256'],e['file']
    if e['source_mode']=='strict':
        strict_ids.update(n.get('id') for n in ET.fromstring(b).findall('string'));continue
    assert local.read_bytes()==b
    # Independently parse complete legacy source. The sole malformed row is deliberately excluded.
    s=b.decode(e['source_encoding'])
    if e['file']=='cycle_task.xml':
        assert e['invalid_ids']==['tm_052006_text'];s,n=re.subn(r'<string\s+id="tm_052006_text"[^>]*>.*?</string>','',s,flags=re.S);assert n==1;malformed.add('tm_052006_text')
        node=ET.fromstring(s)
    else:
        if e['file']=='string_table_ogg_player_ui.xml':
            include='#include "text\\string_table_ogg_flash_tracks.xml"';assert s.count(include)==1;s=s.replace(include,'',1)
        node=ET.fromstring('<string_table>'+s+'</string_table>')
    ns=node.findall('string');assert len(ns)==e['original_rows']
    for n in ns:
        k=n.attrib['id'];values={}
        for lang in langs:
            vals=n.findall(lang)
            if len(vals)==1 and not len(vals[0]) and vals[0].text and vals[0].text.strip():values[lang]=vals[0].text
            elif len(vals)>1 or any(len(v) for v in vals):values[lang]='AMBIGUOUS'
        legacy[k].append(values)
expected={}
with (stage/'rows.csv').open(newline='',encoding='utf-8') as f:
    for row in csv.DictReader(f):
        if row['status']=='candidate':
            key=(row['language'],row['id']);assert key not in expected;expected[key]=(row['value_utf8_sha256'],row['chunk'])
seen=set();id_re=re.compile(rb'<string\b[^>]*\bid\s*=\s*(?:"([^"]*)"|\x27([^\x27]*)\x27)[^>]*>',re.S)
for lang in langs:
    bbase=strict['native_baseline'][lang]+[{'file':Path(x['payload']).name,'sha256':x['sha256'],'bytes':x['bytes'],'excluded_mod':False} for x in strict['summary']['language'][lang]['chunks']];assert bbase==manifest['native_baseline'][lang]
    actual={x.name:sha(x.read_bytes()) for x in (root/lang).glob('*.xml')};base={x['file']:x['sha256'] for x in bbase};assert actual==base,'strict stage plus native baseline must be fully installed and unchanged: '+lang
    native=set()
    for f in (root/lang).glob('*.xml'):
        raw=f.read_bytes();enc='utf-8-sig' if b'utf-8' in raw[:200].lower() else 'cp1251';native.update(html.unescape((x or y).decode(enc)) for x,y in id_re.findall(raw))
    expected_count=manifest['summary']['language'][lang]['status_counts']['candidate'];local_count=0
    for e in manifest['summary']['language'][lang]['chunks']:
        src=(stage/e['payload']).resolve(strict=True);dst=(dev/e['target_relative']).resolve();assert src.is_relative_to(stage) and dst.is_relative_to(dev) and not dst.exists()
        data=src.read_bytes();assert sha(data)==e['sha256'] and len(data)==e['bytes'] and len(data)<=262144
        doc=ET.fromstring(data.decode('cp1251'));ns=doc.findall('string');assert len(ns)==e['rows']<=500
        for n in ns:
            key=n.attrib['id'];val=n.findtext('text');pair=(lang,key)
            assert key not in strict_ids and key not in malformed and key not in native and pair not in seen,(lang,key)
            assert {x[lang] for x in legacy[key] if lang in x}=={val},(lang,key)
            assert expected.get(pair)==(sha(val.encode('utf-8')),src.name),(lang,key)
            seen.add(pair);local_count+=1
    assert local_count==expected_count
assert seen==set(expected)
print('INDEPENDENT FRAGMENT PASS',len(seen),'rows;',sum(v['chunk_count'] for v in manifest['summary']['language'].values()),'chunks; original archive and local exact, complete wrapper parse, no strict/native conflicts')
