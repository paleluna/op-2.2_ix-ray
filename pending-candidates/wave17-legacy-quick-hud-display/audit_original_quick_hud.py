from pathlib import Path
import sys,zlib,hashlib,re
from original_archive_index import index
O,D=map(Path,sys.argv[1:]);m={}
for f in ('gamedata.db_bdata_0','gamedata.dbz_patch'):
 p=O/f;k,rows=index(p)
 for n,rec in rows.items():
  if n.startswith('config/ui/') and n.endswith('.xml') and ('maingame' in n or 'main_game' in n or 'main_ingame' in n or 'hud' in n):m[n]=(p,rec)
for n,(p,(size,dsize,crc,offset)) in sorted(m.items()):
 if size!=dsize:continue
 with p.open('rb') as f:f.seek(offset);b=f.read(size)
 assert len(b)==size and zlib.crc32(b)==crc
 lines=[(i,line) for i,line in enumerate(b.splitlines(),1) if b'quick' in line.lower()]
 if not lines:continue
 print(n,p.name,len(b),f'{crc:08x}',hashlib.sha256(b).hexdigest(),'quick lines',len(lines))
 for i,line in lines[:25]:print(i,line.decode('cp1251',errors='replace'))
