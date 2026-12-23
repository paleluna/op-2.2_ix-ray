"""Conservative second-phase projection of independently valid OP legacy string rows.
Source archive bytes and corresponding DEV root sources must match the strict stage.
No wrapper/source modifications; no source rows with conflicts or malformed fragments.
Builds stage outside both games; baseline explicitly assumes strict-stage XMLs installed.
"""
import argparse,collections,csv,hashlib,html,io,json,re,xml.etree.ElementTree as ET,zlib
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--dev-root',required=True,type=Path);p.add_argument('--original-root',required=True,type=Path);p.add_argument('--strict-stage',required=True,type=Path);p.add_argument('--output',required=True,type=Path);p.add_argument('--write-stage',action='store_true');a=p.parse_args()
dev=a.dev_root.resolve(strict=True);orig=a.original_root.resolve(strict=True);strict=a.strict_stage.resolve(strict=True);out=a.output.resolve()
assert dev!=orig and dev.name.lower().endswith(' dev') and all(not x.is_relative_to(y) for x in (strict,out) for y in (dev,orig)) and strict!=out
sha=lambda b:hashlib.sha256(b).hexdigest(); LANGS=('rus','eng'); HEADER=b'<?xml version="1.0" encoding="windows-1251" ?>\r\n<string_table>\r\n'; FOOTER=b'</string_table>\r\n'; MAX_ROWS=500;MAX_BYTES=262144
mbytes=(strict/'manifest.json').read_bytes();m=json.loads(mbytes); root=dev/'gamedata/configs/text';
# Confirm every native baseline byte, and permit only the strict stage already installed in full or completely absent.
native_baseline={}; current_strict=[]
for lang in LANGS:
    expected={f['file']:f['sha256'] for f in m['native_baseline'][lang]};stricte={Path(f['payload']).name:f['sha256'] for f in m['summary']['language'][lang]['chunks']}
    actual={x.name:sha(x.read_bytes()) for x in (root/lang).glob('*.xml')}
    assert all(actual.get(k)==v for k,v in expected.items()),'native baseline changed'
    assert set(actual)-set(expected)<=set(stricte),'unexpected native XML added'
    assert all(k not in actual or actual[k]==v for k,v in stricte.items()),'strict payload changed'
    current_strict.extend(k in actual for k in stricte)
    native_baseline[lang]=m['native_baseline'][lang]+[{'file':Path(f['payload']).name,'sha256':f['sha256'],'bytes':f['bytes'],'excluded_mod':False} for f in m['summary']['language'][lang]['chunks']]
assert all(current_strict) or not any(current_strict),'partially deployed strict stage'
# Restrict selection to strict generator's documented legacy-only exclusion, not any other exclusion reason.
with (strict/'rows.csv').open(newline='',encoding='utf-8') as f:known={(r['language'],r['id']):r for r in csv.DictReader(f)}
rows=collections.defaultdict(list); structure=[]
rowpat=re.compile(r'<string\b[^>]*\bid\s*=\s*["\x27]([^"\x27]+)["\x27][^>]*>.*?</string>',re.S)
for e in m['source_records']:
    if e['source_mode']=='strict':continue
    with (orig/e['archive']).open('rb') as f:f.seek(e['offset']);b=f.read(e['size'])
    assert len(b)==e['size'] and sha(b)==e['sha256'] and f'{zlib.crc32(b):08x}'==e['crc32'],e['file']
    live=(root/e['file']).read_bytes();assert live==b and sha(live)==e['local_sha256'],e['file']
    s=b.decode(e['source_encoding']);comments=re.findall(r'<!--.*?-->',s,re.S);assert not any(re.search(r'<string\b',x) for x in comments),'commented source rows require separate review'
    t=re.sub(r'<!--.*?-->','',s,flags=re.S);matches=list(rowpat.finditer(t));assert len(matches)==len(re.findall(r'<string\b',t))
    rest=rowpat.sub('',t);rest=re.sub(r'<\?xml.*?\?>','',rest).replace('<string_table>','').replace('</string_table>','').strip()
    assert rest==('#include "text\\string_table_ogg_flash_tracks.xml"' if e['file']=='string_table_ogg_player_ui.xml' else ''),'unconsumed original structure '+e['file']
    bad=[];valid=0
    for row in matches:
        k=row.group(1)
        try:n=ET.fromstring(row.group(0))
        except ET.ParseError:bad.append(k);continue
        assert n.get('id')==k;valid+=1
        v={}
        for lang in LANGS:
            vals=n.findall(lang)
            if len(vals)==1 and not len(vals[0]) and vals[0].text and vals[0].text.strip():v[lang]=vals[0].text
        rows[k].append((e['file'],v))
    assert sorted(bad)==sorted(e['invalid_ids']) and valid==e['original_rows'],e['file']
    structure.append({'file':e['file'],'valid_rows':valid,'bad':bad,'comment_count':len(comments),'unparsed_include':rest})
entries=[];manrows=[];generated={}; summary={'language':{},'structure':structure,'strict_stage_manifest_sha256':sha(mbytes),'strict_stage_was_installed':all(current_strict)}
for lang in LANGS:
    statuses=collections.Counter();candidate=[];chunks=[]
    for (ln,k),meta in sorted(known.items()):
        if ln!=lang or meta['status']!='legacy_fragment_review':continue
        rs=rows[k];vals={v[lang] for _,v in rs if lang in v}; status='candidate';value=None
        if len(vals)!=1:status='invalid_or_ambiguous_fragment'
        else:
            value=next(iter(vals));assert sha(value.encode('utf-8'))==meta['value_utf8_sha256'],(lang,k)
            try:r=('\t<string id="'+html.escape(k,quote=True)+'"><text>'+html.escape(value,quote=False)+'</text></string>\r\n').encode('cp1251')
            except UnicodeEncodeError:status='nonrepresentable_cp1251'
            else:
                plines=re.split(rb'\r\n|\n|\r',r)
                if any(len(line)>=4095 or (line.lstrip(b' \t').startswith(b'#') and b'#include' in line) for line in plines):status='native_physical_line_review'
                elif len(r)+len(HEADER)+len(FOOTER)>MAX_BYTES:status='oversized_single_entry_review'
                else:candidate.append((k,value,r))
        statuses[status]+=1;manrows.append({'language':lang,'id':k,'status':status,'sources':meta['sources'],'value_utf8_sha256':sha(value.encode('utf-8')) if value is not None else '', 'chunk':''})
    assert sum(statuses.values())==m['summary']['language'][lang]['status_counts']['legacy_fragment_review']
    ids={};group=[];size=len(HEADER)+len(FOOTER)
    def finish():
        if not group:return
        data=HEADER+b''.join(x[2] for x in group)+FOOTER;digest=sha(data);nr=m['summary']['language'][lang]['chunk_count']+len(chunks)+1;fn=f'ui_st_op22_root_{lang}_{nr:03d}_{digest[:12]}.xml';target=f'gamedata/configs/text/{lang}/{fn}';assert not (dev/target).exists();rootnode=ET.fromstring(data.decode('cp1251'));assert [(n.get('id'),n.findtext('text')) for n in rootnode.findall('string')]==[(k,v) for k,v,_ in group]
        e={'language':lang,'payload':f'{lang}/{fn}','target_relative':target,'sha256':digest,'bytes':len(data),'rows':len(group),'first_id':group[0][0],'last_id':group[-1][0]};chunks.append(e);generated[e['payload']]=data
        for k,_,_ in group:ids[k]=fn
    for row in candidate:
        if group and (len(group)>=MAX_ROWS or size+len(row[2])>MAX_BYTES):finish();group=[];size=len(HEADER)+len(FOOTER)
        group.append(row);size+=len(row[2])
    finish()
    for r in manrows:
        if r['language']==lang and r['status']=='candidate':r['chunk']=ids[r['id']]
    summary['language'][lang]={'status_counts':dict(statuses),'chunk_count':len(chunks),'chunk_bytes':sum(e['bytes'] for e in chunks),'chunks':chunks};assert len(ids)==statuses['candidate']==sum(e['rows'] for e in chunks)
manifest={'summary':summary,'source_records':m['source_records'],'native_baseline':native_baseline,'constraints':{'max_rows':MAX_ROWS,'max_bytes':MAX_BYTES,'native_encoding':'windows-1251','legacy_fragments_exact_archive_and_local_only':True,'strict_stage_must_be_installed_before_deploy':True,'exclude_conflicts_and_malformed':True}}
print(json.dumps({lang:{k:v for k,v in spec.items() if k!='chunks'} for lang,spec in summary['language'].items()},indent=2));print('Strict stage installed:',all(current_strict))
if a.write_stage:
    out.mkdir(parents=True,exist_ok=True)
    def safe_write(rel,data):
        f=(out/rel).resolve();assert f.is_relative_to(out);f.parent.mkdir(parents=True,exist_ok=True)
        if f.exists():assert f.read_bytes()==data,'existing stage differs'
        else:f.write_bytes(data)
    for rel,data in generated.items():safe_write(rel,data)
    safe_write('manifest.json',json.dumps(manifest,indent=2).encode('utf-8'));sio=io.StringIO(newline='');w=csv.DictWriter(sio,fieldnames=('language','id','status','sources','value_utf8_sha256','chunk'));w.writeheader();w.writerows(manrows);safe_write('rows.csv',sio.getvalue().encode('utf-8'));safe_write('strict-manifest.json',mbytes)
    print('FRAGMENT STAGE ONLY PASS',sum(v['status_counts']['candidate'] for v in summary['language'].values()),'rows',len(generated),'new chunks')
else:print('NO WRITES')
