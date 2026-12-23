from pathlib import Path
import re, json, hashlib,base64,sys
ROOT=Path(__file__).resolve().parents[1]
src=ROOT/'.local'/'audit-overview'/'graph.html'
dest=ROOT/'compatibility-audit'/'graphify-out'/'graph.html'
binary=(ROOT/'bin_decompiled'/'binary_graph'/'graph.html').read_text(encoding="utf-8")
script=re.search(r'<script>\n([\s\S]*?)\n</script>',binary)
if not script:raise RuntimeError("Offline vis-network bundle not found in binary map")
bundle=script[1]
expected="Ux6phic9PEHJ38YtrijhkzyJ8yQlH8i/+buBR8s3mAZOJrP1gwyvAcIYl3GWtpX1"
if base64.b64encode(hashlib.sha384(bundle.encode()).digest()).decode()!=expected:
 raise RuntimeError("Offline library integrity mismatch")
s=src.read_text(encoding='utf-8')
s,n=re.subn(r'<script src="https://unpkg\.com/vis-network@9\.1\.6/standalone/umd/vis-network\.min\.js"[\s\S]*?</script>',lambda _: '<script>\n'+bundle+'\n</script>',s,count=1)
assert n==1
s=re.sub(r'<title>.*?</title>','<title>ОП-2.2 → IX-Ray — карта адаптации</title>',s,count=1)
s=s.replace('</body>','<div style="position:fixed;left:15px;bottom:15px;z-index:10000;background:#17212e;color:#eef6ff;padding:11px 15px;border:1px solid #456078;border-radius:9px;font:13px system-ui"><b>ОП-2.2 → IX-Ray · обзор совместимости</b><br>Реальные методы, регистрации и приоритеты · полный граф: отдельный поиск<br><a style="color:#75d2ef" href="graph-detail.html">Открыть все точные связи →</a></div></body>',1)
dest.write_text(s,encoding='utf-8',newline='\n')
data=json.loads(re.search(r'const RAW_NODES = (\[.*?\]);',s,re.S)[1]);edges=json.loads(re.search(r'const RAW_EDGES = (\[.*?\]);',s,re.S)[1])
expected=json.loads((ROOT/'.local'/'audit-overview'/'graph.json').read_text(encoding='utf-8'));assert len(data)==len(expected['nodes']) and len(edges)==len(expected['links'])
for name in ('assign_story_id','set_ini_lua_string','add_shape','r_matrix','save_as'):
 assert any(name in n['label'] for n in data)
for p in (dest,ROOT/'compatibility-audit'/'graphify-out'/'graph-detail.html'):
 text=p.read_text(encoding='utf-8')
 (ROOT/'.local'/'audit-overview'/('check-'+p.stem+'.js')).write_text('\n'.join(re.findall(r'<script(?:\s[^>]*)?>([\s\S]*?)</script>',text)),encoding='utf-8',newline='\n')
print("Interactive overview verified:",len(data),len(edges))

