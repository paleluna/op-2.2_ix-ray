import sys,re,collections,pathlib,json
D=pathlib.Path(sys.argv[1]); C=D/'gamedata/configs';
incs=re.compile(r'^\s*#include\s+["<]([^">]+)[">]');section=re.compile(r'^\s*([!@]?)\[([^]]+)\]\s*(?::\s*(.*))?$');entry=re.compile(r'^\s*([\w.]+)\s*=\s*(.*)$')
seen=set();missing=[];duplicates=[];secs={};explicit=[]
def parse(p):
 p=p.resolve();
 if p in seen:return
 seen.add(p)
 cur=None
 for n,raw in enumerate(p.read_text(encoding='cp1251',errors='replace').splitlines(),1):
  line=raw.split(';',1)[0].strip();m=incs.match(line)
  if m:
   name=m[1].replace('\\','/');q=p.parent/name
   if not q.exists():q=C/name
   if q.exists():parse(q)
   else:missing.append((str(p.relative_to(C)),n,name))
   continue
  m=section.match(line)
  if m:
   mode,cur,parents=m.groups();cur=cur.strip().lower()
   if cur in secs and not mode:duplicates.append((cur,str(p.relative_to(C)),n))
   if cur not in secs:secs[cur]={'parents':[],'keys':{},'orig':(str(p.relative_to(C)),n)}
   if parents:secs[cur]['parents']=[x.strip().lower() for x in parents.split(',') if x.strip()]
   continue
  m=entry.match(line)
  if cur and m:
   key,value=m.groups();key=key.lower();value=value.strip();secs[cur]['keys'][key]=(value,str(p.relative_to(C)),n)
   if key=='slot':explicit.append((cur,value,str(p.relative_to(C)),n))
for p in [C/'system.ltx', *sorted(C.glob('mod_system*.ltx'))]:parse(p)
unknown=set()
def get(s,k,visited=()):
 if s in visited:return None
 if s not in secs:unknown.add(s);return None
 rv=secs[s]['keys'].get(k)
 if rv:return rv
 # CInifile inheritance parsing order exact policy later check; use unique inherited slot consensus and record conflicts
 vs=[get(x,k,visited+(s,)) for x in secs[s]['parents']];vs=[v for v in vs if v is not None]
 if len({v[0] for v in vs})>1:conflicts.add((s,k,tuple(v[0] for v in vs)))
 return vs[-1] if vs else None
conflicts=set();slots=collections.defaultdict(list)
for s in secs:
 v=get(s,'slot')
 if v:
  cls=get(s,'class');slots[v[0]].append((s,cls[0] if cls else None,*v[1:]))
print('system closure files',len(seen),'sections',len(secs),'unresolved includes',len(missing),'duplicate sections',len(duplicates),'slot/class conflicts',len(conflicts),'missing parents',len(unknown));print('missing',missing[:12]);print('duplicates',duplicates[:12]);print('conflicts',list(conflicts)[:12]);print('explicit counts',dict(collections.Counter(v[1] for v in explicit)));print('effective distribution:')
for val,rows in sorted(slots.items(),key=lambda x:int(x[0])):
 print(val,len(rows),collections.Counter(x[1] for x in rows));
 if int(val) in (4,5,7,8,9,10,11,12,14): print('  examples',rows[:22])
for val in ('12','14'):
 print('all',val,slots[val])
print('grid over original size:');
for val in ('0','4','8','11','12','14'):
 for section,cls,*_ in slots[val]:
  wd,ht=get(section,'inv_grid_width'),get(section,'inv_grid_height');
  if wd and ht:
   try:
    w,h=float(wd[0]),float(ht[0]);
    if w>(3 if val=='0' else 2) or h>2: print(val,section,cls,w,h,wd[1:],ht[1:]);
   except ValueError: print('bad dims',section,wd,ht);
print('all config files actual declarations:',collections.Counter(m.group(1).decode().strip() for p in C.rglob('*.ltx') for m in re.finditer(rb'(?mi)^\s*slot\s*=\s*([^;\r\n]+)',p.read_bytes())))
