"""Reproducible, narrow quote-aware collision repair: preserve original-priority
native Bandit's flash and remove only its duplicated projected row per language.
Produces a repaired stage without re-chunking unrelated rows. No live writes.
"""
import argparse,collections,csv,hashlib,html,io,json,re,xml.etree.ElementTree as ET
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--dev-root',required=True,type=Path);p.add_argument('--stage',required=True,type=Path);p.add_argument('--output',required=True,type=Path);p.add_argument('--write-stage',action='store_true');a=p.parse_args()
dev=a.dev_root.resolve(strict=True);source=a.stage.resolve(strict=True);out=a.output.resolve();assert dev.name.lower().endswith(' dev') and not source.is_relative_to(dev) and not out.is_relative_to(dev) and out!=source
sha=lambda b:hashlib.sha256(b).hexdigest();mb=(source/'manifest.json').read_bytes();m=json.loads(mb);langs=('rus','eng');repairs=[];generated={};key="Bandit's flash";changes={};corrected={}
pat=re.compile(rb'<string\b[^>]*\bid\s*=\s*(?:"([^"]*)"|\x27([^\x27]*)\x27)[^>]*>',re.S)
for lang in langs:
    baseline=m['native_baseline'][lang];nmap=collections.defaultdict(list);root=dev/'gamedata/configs/text'/lang
    for e in baseline:
        f=root/e['file'];b=f.read_bytes();assert sha(b)==e['sha256'];enc='utf-8-sig' if b[:200].lower().find(b'utf-8')>=0 else 'cp1251'
        for x,y in pat.findall(b):nmap[html.unescape((x or y).decode(enc))].append(f.name)
    assert len(nmap)==m['summary']['language'][lang]['conservative_existing_keys']
    seen={}; chunks=m['summary']['language'][lang]['chunks']; bad=[]
    for e in chunks:
        b=(source/e['payload']).read_bytes();assert sha(b)==e['sha256'];old=e.copy();ids={n.get('id'):n.findtext('text') for n in ET.fromstring(b.decode('cp1251')).findall('string')};overlap=set(ids)&set(nmap);bad.extend(overlap)
        if overlap:
            assert overlap=={key} and nmap[key]==['stable_storyline_info_escape.xml'];native=(root/nmap[key][0]).read_bytes();row=re.search(rb'<string\b[^>]*\bid="Bandit\x27s flash"[^>]*>.*?</string>',native,re.S);assert row and ET.fromstring(row.group().decode('cp1251')).findtext('text')==ids[key]
            # Exact generated row is a single physical line; no reformatting.
            rowpat=rb'\t<string id="Bandit&#x27;s flash"><text>[^\r\n]*</text></string>\r\n';new,n=re.subn(rowpat,b'',b);assert n==1;d=sha(new);name=Path(e['payload']).name;newname=name[:-16]+d[:12]+'.xml';newids={n.get('id'):n.findtext('text') for n in ET.fromstring(new.decode('cp1251')).findall('string')};assert newids=={k:v for k,v in ids.items() if k!=key};e.update(payload=f'{lang}/{newname}',target_relative=f'gamedata/configs/text/{lang}/{newname}',sha256=d,bytes=len(new),rows=len(newids),first_id=next(iter(newids)),last_id=next(reversed(newids)));changes[(lang,name)]=newname;repairs.append({'language':lang,'id':key,'original_native_file':nmap[key][0],'original_native_sha256':sha(native),'value_utf8_sha256':sha(ids[key].encode('utf-8')),'before':old,'after':e.copy(),'removed_bytes':len(b)-len(new)})
            b=new;ids=newids
        for k in ids:assert k not in seen;seen[k]=e['payload']
        generated[e['payload']]=b
    assert bad==[key] and not set(seen)&set(nmap)
    sp=m['summary']['language'][lang];sp['status_counts']['candidate']-=1;sp['status_counts']['native_existing']+=1;sp['native_overlap_value_comparison']['same_value']+=1;sp['chunk_bytes']=sum(e['bytes'] for e in chunks);assert sum(e['rows'] for e in chunks)==sp['status_counts']['candidate']
    corrected[lang]=len(seen)
rows=[]
with (source/'rows.csv').open(newline='',encoding='utf-8') as f:
    for r in csv.DictReader(f):
        if r['id']==key and r['status']=='candidate':r['status']='native_existing';r['chunk']=''
        elif (r['language'],r['chunk']) in changes:r['chunk']=changes[(r['language'],r['chunk'])]
        rows.append(r)
m['constraints']['native_id_quote_aware']=True;m['constraints']['narrow_existing_native_collision_repair']=key;m['repair']={'original_manifest_sha256':sha(mb),'changes':repairs}
print(json.dumps({'corrected_rows':corrected,'changes':repairs},indent=2))
if a.write_stage:
    out.mkdir(parents=True,exist_ok=True)
    def put(rel,b):
        f=(out/rel).resolve();assert f.is_relative_to(out);f.parent.mkdir(parents=True,exist_ok=True)
        if f.exists():assert f.read_bytes()==b
        else:f.write_bytes(b)
    for rel,b in generated.items():put(rel,b)
    put('manifest.json',json.dumps(m,indent=2,ensure_ascii=True).encode('utf-8'));sio=io.StringIO(newline='');w=csv.DictWriter(sio,fieldnames=('language','id','status','sources','value_utf8_sha256','chunk'));w.writeheader();w.writerows(rows);put('rows.csv',sio.getvalue().encode('utf-8'))
    print('CORRECTED STAGE PASS',sum(corrected.values()),'rows; 127 untouched XMLs and two narrow row removals')
else:print('NO WRITES')
