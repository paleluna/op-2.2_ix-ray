"""Guarded deployment of the verified localization stage, additive only.
Default is read-only status. Explicit --execute is required for apply/rollback.
No recursive actions. Only matching individual manifest XMLs may be removed.
Run while all game processes are stopped. Keep original game read-only.
"""
from pathlib import Path
import argparse, csv, hashlib, html, json, os, re, subprocess, sys, xml.etree.ElementTree as ET
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--dev-root',required=True,type=Path)
p.add_argument('--original-root',required=True,type=Path)
p.add_argument('--stage',required=True,type=Path)
p.add_argument('--verifier',required=True,type=Path)
p.add_argument('--operation',choices=('status','apply','rollback'),default='status')
p.add_argument('--execute',action='store_true')
a=p.parse_args()
dev=a.dev_root.resolve(strict=True); orig=a.original_root.resolve(strict=True); stage=a.stage.resolve(strict=True)
if not dev.name.lower().endswith(' dev') or orig==dev or stage.is_relative_to(dev) or stage.is_relative_to(orig):raise SystemExit('invalid DEV/original/stage separation')
if not (dev/'gamedata/configs/text').is_dir():raise SystemExit('no DEV native text directory')
sha=lambda b:hashlib.sha256(b).hexdigest()
manifest_bytes=(stage/'manifest.json').read_bytes()
manifest=json.loads(manifest_bytes)
if manifest['constraints']['native_encoding']!='windows-1251':raise SystemExit('unexpected stage encoding')
langs=('rus','eng')
entries=[]; seen_paths=set(); seen_ids={k:set() for k in langs}; overlaps={k:set() for k in langs}
for lang in langs:
    baseline={x['file']:x['sha256'] for x in manifest['native_baseline'][lang]}
    target_dir=(dev/f'gamedata/configs/text/{lang}').resolve(strict=True)
    if not target_dir.is_relative_to(dev):raise SystemExit('target dir escapes DEV')
    native_id=re.compile(rb'<string\b[^>]*\bid\s*=\s*(?:"([^"]*)"|\x27([^\x27]*)\x27)[^>]*>',re.S)
    for key in baseline:
        f=(target_dir/key).resolve(strict=True)
        if f.parent!=target_dir or sha(f.read_bytes())!=baseline[key]:raise SystemExit('baseline changed: '+str(f))
        raw=f.read_bytes();enc="utf-8-sig" if b"utf-8" in raw[:200].lower() else "cp1251"
        overlaps[lang].update(html.unescape((x or y).decode(enc)) for x,y in native_id.findall(raw))
    for e in manifest['summary']['language'][lang]['chunks']:
        filename=Path(e['payload']).name
        if not re.fullmatch(r'ui_st_op22_root_'+lang+r'_\d{3}_[0-9a-f]{12}\.xml',filename):raise SystemExit('unsafe candidate name: '+filename)
        if e['language']!=lang or e['payload']!=f'{lang}/{filename}' or e['target_relative']!=f'gamedata/configs/text/{lang}/{filename}':raise SystemExit('target manifest path mismatch')
        source=(stage/e['payload']).resolve(strict=True); dst=(target_dir/filename).resolve()
        if not source.is_relative_to(stage) or dst.parent!=target_dir or dst.name!=filename or dst in seen_paths:raise SystemExit('candidate path escapes or duplicates target')
        data=source.read_bytes()
        if sha(data)!=e['sha256'] or e['sha256'][:12]!=filename[-16:-4] or len(data)!=e['bytes'] or len(data)>262144:raise SystemExit('candidate payload mismatch '+filename)
        # Engine ParseFile uses string4096 and asserts size < 4095.
        for line in re.split(rb'\r\n|\n|\r',data):
            if len(line)>=4095 or (line.lstrip(b' \t').startswith(b'#') and b'#include' in line):raise SystemExit('unsafe native XML line '+filename)
        if b'\x00' in data:raise SystemExit('embedded NUL '+filename)
        parsed=ET.fromstring(data.decode('cp1251')); rows=parsed.findall('string')
        if parsed.tag!='string_table' or len(rows)!=e['rows'] or len(rows)>500:raise SystemExit('row count mismatch '+filename)
        for row in rows:
            key=row.attrib['id']; value=row.findtext('text')
            if key in seen_ids[lang] or key in overlaps[lang] or not value or not value.strip():raise SystemExit('duplicate/empty translation '+lang+':'+key)
            seen_ids[lang].add(key)
        seen_paths.add(dst); entries.append((dst,data,e['sha256']))
    all_xml={f.resolve() for f in target_dir.glob('*.xml')}
    allowed={(target_dir/key).resolve() for key in baseline}|{x for x in seen_paths if x.parent==target_dir}
    unexpected=all_xml-allowed
    if unexpected:raise SystemExit('unverified native additions present: '+str(sorted(str(x) for x in unexpected)[:8]))
for dst,data,digest in entries:
    if dst.exists() and (not dst.is_file() or sha(dst.read_bytes())!=digest):raise SystemExit('candidate target not exact; refusing any changes '+str(dst))
installed=[(dst,data,digest) for dst,data,digest in entries if dst.exists()]
print(json.dumps({'operation':a.operation,'execute':a.execute,'manifest_sha256':sha(manifest_bytes),'rows':{lang:len(seen_ids[lang]) for lang in langs},'chunks':len(entries),'exact_installed':len(installed),'target_absent':len(entries)-len(installed)},indent=2))
if a.operation=='status':raise SystemExit(0)
if a.operation=='apply':
    if installed:raise SystemExit('apply requires all targets absent; use verified rollback if interrupted, then apply')
    subprocess.run([sys.executable,'-B',str(a.verifier.resolve(strict=True)),'--dev-root',str(dev),'--original-root',str(orig),'--stage',str(stage)],check=True)
    if not a.execute:print('APPLY PLAN PASS no writes');raise SystemExit(0)
    created=[]
    try:
        for dst,data,digest in entries:
            with dst.open('xb') as f:
                created.append(dst)
                f.write(data);f.flush();os.fsync(f.fileno())
            if sha(dst.read_bytes())!=digest:raise RuntimeError('post-copy hash failed '+str(dst))
    except BaseException:
        for dst in reversed(created):
            # Never remove any changed data. Partial failed write is left for review.
            if dst.is_file() and sha(dst.read_bytes())==next(h for path,_,h in entries if path==dst):dst.unlink()
        raise
    print('APPLIED EXACT',len(created),'new XMLs; baseline unchanged')
else:
    if not a.execute:print('ROLLBACK PLAN PASS',len(installed),'matching files only; no writes');raise SystemExit(0)
    # Full preflight already checked; re-test each exact hash before unlinking it.
    for dst,data,digest in installed:
        if not dst.is_file() or sha(dst.read_bytes())!=digest:raise SystemExit('rollback halted: changed target '+str(dst))
        dst.unlink()
    print('ROLLED BACK',len(installed),'exact manifest XMLs, no baseline writes')
