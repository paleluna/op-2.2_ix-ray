"""Read-only class-resolved CBaseMonster restriction audit, immutable actual exos04/seed; no game/save writes."""
from pathlib import Path
import sys,hashlib,importlib.util,re,math,json,collections
repo=Path(__file__).resolve().parents[2] if (Path(__file__).resolve().parents[2]/'tests/audit_save_envelope.py').is_file() else Path(r'C:\2. Git\op-2.2_ix-ray');src=repo/'.local/ixray-source';sys.path.insert(0,str(repo/'tests'))
import struct
from audit_save_envelope import decoder,decode,chunks,inspect,need
h=lambda b:hashlib.sha256(b).hexdigest()
class Packet:
 def __init__(self,b):self.b=b;self.p=0
 def take(self,fmt):
  fmt='<'+fmt;n=struct.calcsize(fmt);need(self.p+n<=len(self.b),'packet cursor overrun');v=struct.unpack_from(fmt,self.b,self.p);self.p+=n;return v[0] if len(v)==1 else v
 def z(self):
  e=self.b.find(b'\0',self.p);need(e>=self.p,'unterminated packet stringZ');v=self.b[self.p:e];self.p=e+1;return v.decode('cp1251',errors='replace')
 def skip(self,n):need(n>=0 and self.p+n<=len(self.b),'packet skip overrun');self.p+=n
 def rest(self):return self.b[self.p:]

def header(raw):
 p=Packet(raw);need(p.take('H')==1,'wrong spawn message');section=p.z();name=p.z(); dummy,rp=p.take('BB');pos=p.take('3f');angles=p.take('3f');respawn,id,parent,phantom,flags,ver,game,script,cdlen=p.take('9H');need(ver in (135,136),'unexpected save CSE version');p.skip(cdlen);spawnid=p.take('H');size_at=p.p;size=p.take('H');need(size>=2 and size_at+size==len(raw),'STATE size differs from record length')
 return {'section':section,'name':name,'id':id,'parent':parent,'phantom':phantom,'flags':flags,'version':ver,'game_type':game,'script_version':script,'client_data_bytes':cdlen,'spawn_id':spawnid,'state_offset':p.p,'state_declared_bytes':size-2,'state_bytes':p.rest()}

def records(path,lzo):
 raw=path.read_bytes();data=decode(raw,decoder(lzo));env=inspect(data);top=chunks(data);pos,n=top[2];chunk=data[pos:pos+n];p=Packet(chunk);count=p.take('I');rows={}
 for i in range(count):
  n=p.take('H');spawn=p.b[p.p:p.p+n];p.skip(n);m=p.take('H');update=p.b[p.p:p.p+m];p.skip(m);a=header(spawn);need(a['id'] not in rows,'duplicate saved object id');rows[a['id']]=(a,spawn,update,i)
 need(p.p==len(chunk)==env['top_chunks']['0x2'],'object registry trailing bytes');need(h(path.read_bytes())==h(raw),'immutable save changed during read')
 return h(raw),env,rows

def base_visual(state):
 p=Packet(state);graph,distance,direct,node,flags=p.take('HfIII');custom=p.z();story,spawn_story=p.take('II');visual=p.z();visual_flags=p.take('B');return p,{'graph_id':graph,'distance':distance,'node_id':node,'alife_flags':flags,'visual':visual,'visual_flags':visual_flags,'story_id':story,'spawn_story_id':spawn_story}

root=Path(sys.argv[1]);cfg=root/'_op22_exo_configs_exos04';sc=root/'_op22_exo_scripts_exos04';app=root/'_appdata_ixray_exo_exos04/savedgames';lzo=root/'bin_ixray_wave11/lzo2.dll';assert cfg.is_dir() and sc.is_dir()
script=(sc/'class_registrator.script').read_text(encoding='cp1251');monster_classes=set(re.findall(r'cs_register\s*\(\s*object_factory\s*,\s*"[^"\n]+"\s*,\s*"se_monster\.se_monster"\s*,\s*"([^"\n]+)"',script))
factory=(src/'src/xrServerEntities/object_factory_register.cpp').read_text(encoding='cp1251');clsdefs=(src/'src/xrServerEntities/clsid_game.h').read_text(encoding='cp1251');names=set(re.findall(r'ADD\(\s*\w+\s*,\s*CSE_ALife(?:MonsterBase|PsyDogPhantom)\s*,\s*(\w+)',factory));
for n in names:
 a=re.search(r'#define\s+'+re.escape(n)+r'\s+MK_CLSID\(([^\n]+)\)',clsdefs);assert a,n;monster_classes.add(''.join(re.findall(r"'([^'])'",a[1])).strip())
monster_classes={x.strip().upper() for x in monster_classes};assert len(monster_classes)>=30
# Actual system include graph, no unrelated config traversal. Known clone DLTX class override only DYNA_WM, not monsters.
secs={};visited=set();dups=[];unresolved=[]
def parse(path,stack=()):
 path=path.resolve();assert path.is_relative_to(cfg.resolve());assert path not in stack,('include cycle',path);visited.add(path);current=None
 text=path.read_text(encoding='cp1251',errors='replace')
 for i,line in enumerate(text.splitlines(),1):
  line=line.split(';',1)[0].strip()
  if not line:continue
  q=re.match(r'#include\s+"([^"\n]+)"',line,re.I)
  if q:
   rel=q[1].replace('\\','/');p=path.parent/rel
   if not p.is_file():p=cfg/rel
   if p.is_file():parse(p,stack+(path,))
   else:unresolved.append((str(path.relative_to(cfg)),i,rel))
   continue
  q=re.match(r'^\[([^]]+)\]\s*(?::\s*(.*))?$',line)
  if q:
   current=q[1].strip().lower();parents=[x.strip().lower() for x in (q[2] or '').split(',') if x.strip()]
   if current in secs:dups.append((current,str(path.relative_to(cfg)),i))
   secs[current]={'parents':parents,'class':None,'origin':f'{path.relative_to(cfg)}:{i}'};continue
  q=re.match(r'^class\s*=\s*(.*?)\s*$',line,re.I)
  if q and current:secs[current]['class']=q[1].strip().upper()
parse(cfg/'system.ltx');
from functools import lru_cache
@lru_cache(None)
def resolve(name):
 s=secs.get(name)
 if not s:return set()
 if s['class']:return {s['class']}
 ans=set()
 for p in s['parents']:
  if p!=name:ans.update(resolve(p))
 return ans
print('system parse',len(visited),'files',len(secs),'sections',len(dups),'duplicate headers',len(unresolved),'unresolved includes','monster native+script classes',sorted(monster_classes),file=sys.stderr)
if dups: print('first duplicate headers',dups[:5],file=sys.stderr)
if unresolved:print('unresolved includes',unresolved[:5],file=sys.stderr)
def scan(file,expect):
 digest,env,rows=records(file,lzo);assert digest==expect;ids=set(rows);out=[];bad=[];uncls=collections.Counter();classes=collections.Counter();visualoutside=[];dead=0;refstats=collections.Counter();targets=collections.Counter();refrows=[]
 for id,(a,sp,up,i) in rows.items():
  section=a['section'].lower();cl=resolve(section)
  if not cl:uncls[section]+=1;continue
  if not cl.intersection(monster_classes):continue
  if not cl.issubset(monster_classes):bad.append((id,section,'ambiguous classes',sorted(cl)));continue
  try:
   p,v=base_visual(a['state_bytes']);team,squad,group,health=p.take('BBBf');assert math.isfinite(health) and -1000<=health<=1000
   n=p.take('I');assert n<=4096 and 2*n<=len(p.rest());outs=[p.take('H') for _ in range(n)]
   n=p.take('I');assert n<=4096 and 2*n<=len(p.rest());ins=[p.take('H') for _ in range(n)];killer=p.take('H');death=p.take('Q');staticout=p.z();staticin=p.z();smart=p.take('H');task=p.take('B');assert task in (0,1)
  except (ValueError,AssertionError,Exception) as e:bad.append((id,section,'parse failure',str(e),sorted(cl)));continue
  classes.update(cl);dead += health<=0
  if not v['visual'].lower().replace('/','\\').startswith('monsters\\'):visualoutside.append({'id':id,'section':section,'class':sorted(cl),'visual':v['visual'],'name':a['name'],'health':health})
  for direction,refs in [('out',outs),('in',ins)]:
   refstats[direction]+=len(refs)
   for rid in refs:
    if rid not in ids:out.append({'owner_id':id,'owner_name':a['name'],'owner_section':section,'graph':v['graph_id'],'direction':direction,'missing_id':rid,'ref_ids':refs})
    else:
     t=rows[rid][0];target_cls=resolve(t['section'].lower());targets[(t['section'],','.join(sorted(target_cls)))]+=1;tpacket=Packet(t['state_bytes']);tgraph,tdistance,tdirect,tnode,tflags=tpacket.take('HfIII');tcustom=tpacket.z();tstory,tspawn_story=tpacket.take('II');refrows.append({'owner_id':id,'owner_name':a['name'],'owner_section':section,'owner_graph':v['graph_id'],'direction':direction,'target_id':rid,'target_name':t['name'],'target_section':t['section'],'target_class':sorted(target_cls),'target_graph':tgraph,'target_node':tnode,'target_flags':hex(tflags),'target_story':tstory,'target_spawn_story':tspawn_story,'target_ini':tcustom})
 return {'sha':digest,'objects':env['objects'],'parsed_monsters':sum(classes.values()),'classes':dict(classes),'dead_or_zero':dead,'nonstandard_visual_monsters':visualoutside,'bad_parse':bad,'unclassified_sections':dict(uncls),'missing_refs':out,'ref_counts':dict(refstats),'ref_rows':refrows,'referenced_target_classes':[{'section':s,'class':c,'count':n} for (s,c),n in targets.most_common()]}
final=scan(app/'op22_exo_exos04.scop','b6843c80f6e7a7ecfb85e5d7b88b87631156fc9b215ae95391beb707713eeaa0');seed=scan(app/'op22_exo_exos04_seed.scop','e0eb03872fe4f7b68c698bffb47e37078323078d627719b3af87ee634e79c2c0');print(json.dumps({'method':'actual clone system.ltx include/inherit class resolution + native CSE_MonsterBase and Lua se_monster registrations, signed health, exact creature prefix and static restrictions/task fields','monster_classes':sorted(monster_classes),'parse_unresolved_includes':unresolved,'parse_duplicate_headers':dups,'final':final,'seed':seed},indent=2,ensure_ascii=True))
