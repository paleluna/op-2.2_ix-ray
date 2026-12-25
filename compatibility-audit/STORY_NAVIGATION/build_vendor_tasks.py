from __future__ import annotations
"""Enumerate OP generated numeric vendor tasks separately from registered XML templates."""
import pathlib,json,re,collections as C,hashlib
O=pathlib.Path(__file__).resolve().parent;D=pathlib.Path('C:/project/\u041e\u041f-2.2. dev/gamedata')
H=lambda b:hashlib.sha256(b).hexdigest()
M=json.loads((O/'source_manifest.json').read_bytes());G=json.loads((O/'story_graph.json').read_bytes());N={x['id']:x for x in G['nodes']}
def read(p):
 b=(D/p).read_bytes();assert H(b)==M['all_sources'][p]['sha256'];return b.decode('cp1251')
def parse(p):
 d={};dups=[];sec=None
 for l,line in enumerate(read(p).splitlines(),1):
  line=line.split(';',1)[0].strip();m=re.match(r'^\[([^]]+)\]\s*(?::.*)?$',line)
  if m:
   sec=m.group(1)
   if sec in d:dups.append([sec,l,d[sec]['line']])
   d.setdefault(sec,{'line':l,'fields':{},'bare':[]});continue
  if not line or sec is None:continue
  if '=' in line:
   k,v=line.split('=',1);k=k.strip();v=v.strip()
   if k in d[sec]['fields']:dups.append([sec,k,l,d[sec]['fields'][k][1]])
   d[sec]['fields'][k]=[v,l]
  else:d[sec]['bare'].append([line,l])
 return d,dups
CYCLE='configs/misc/cycle_task.ltx';LEG='configs/misc/task_manager.ltx'
c,dup=parse(CYCLE);old,dup2=parse(LEG);vendors={k:int(v[0]) for k,v in c['vendor']['fields'].items()};assert list(vendors)==[f'{i:03d}' for i in range(len(vendors))]
types={'eliminate_lager':0,'defend_lager':1,'kill_stalker':2,'monster_part':3,'artefact':4,'find_item':5,'chain':6}
numeric_keys={k for k in c if re.fullmatch(r'\d{6}',k)};reached=set();numeric={};missing_template=[]
for v in range(256):
 prefix=f'{v:03d}'
 if prefix+'000' not in c:break
 assert prefix in vendors
 for t in range(256):
  k=prefix+f'{t:03d}'
  if k not in c:
   assert prefix+f'{t+1:03d}' not in c
   break
  x=c[k];f=x['fields'];assert 'type' in f and 'target' in f and f['type'][0] in types
  typ=f['type'][0];template='tm_'+str(types[typ])+prefix;present='task:'+template in N and bool(N['task:'+template]['definitions'])
  if not present:missing_template.append([k,template])
  vendor=vendors[prefix];n={'id':k,'vendor_order':int(prefix),'vendor_story_number':vendor,'type':typ,'xml_template_id':template,'xml_template_defined':present,'source':[CYCLE,x['line']],'fields':f,'default_target_count':1 if typ in ('monster_part','artefact','find_item','chain') and 'target_count' not in f else None,'explicit_never':f.get('condlist',[''])[0].lower()=='never','availability':'declared in source registry; runtime flags/prior/status and condlist evaluate availability, not guaranteed'}
  numeric[k]=n;reached.add(k)
listed={x[0]:x[1] for x in old['list']['bare']};legacy={k:dict(id=k,listed_in_legacy_list=k in listed,list_line=listed.get(k),source=[LEG,v['line']],fields=v['fields'],availability='legacy registry declaration, not runtime enabled proof') for k,v in old.items() if k!='list' and 'type' in v['fields']}
s={'scope':'separate generated numeric cycle tasks, not 1:1 with registered game_task XML templates; legacy task manager separately','source_sha256':{p:M['all_sources'][p]['sha256'] for p in (CYCLE,LEG,'scripts/cycle_task.script','scripts/task_manager.script')},'source_contracts':['scripts/cycle_task.script:49–123 (continuous numeric registry, runtime gating)','scripts/cycle_task.script:233 (loads template tm_<type-number><vendor-order>)','scripts/cycle_task.script:762–807 (actual authored reward logic)','scripts/cycle_task.script:1086–1088 (vendor numeric story id by row order)'],'types':types,'vendor_order_to_story_id':vendors,'numeric':numeric,'unreachable_registry_definitions':sorted(numeric_keys-reached),'missing_xml_template':missing_template,'legacy':legacy,'legacy_list_missing_definition':sorted(set(listed)-set(legacy)),'duplicates':dup+dup2,'random_reward_pools':{k:v['bare'] for k,v in c.items() if k.startswith('random_')},'counts':{'numeric_sections':len(numeric_keys),'contiguous_runtime_enumerated':len(numeric),'vendors':len(vendors),'unique_templates':len({v['xml_template_id'] for v in numeric.values()}),'explicit_never':sum(x['explicit_never'] for x in numeric.values()),'missing_template_occurrences':len(missing_template),'legacy_defined':len(legacy),'legacy_listed':len(listed),'legacy_unlisted':sum(not x['listed_in_legacy_list'] for x in legacy.values())}}
assert len(numeric_keys)==2557 and len(vendors)==98 and len(numeric)==len(numeric_keys) and not s['unreachable_registry_definitions']
(O/'vendor_task_metadata.json').write_text(json.dumps(s,ensure_ascii=False,separators=(',',':')),encoding='utf-8')
lines=['# Динамический каталог циклических заданий ОП-2.2','', 'Это отдельный уровень: runtime CCycleTask по числовым секциям vendor+task использует один из XML-шаблонов; не складывать с XML count как число уникальных обязательных сюжетных заданий.', '', f"Всего: {len(numeric)} непрерывно перечисляемых numeric ID, {len(vendors)} vendor order. Отдельно {len(legacy)} legacy определения, {len(listed)} в legacy list. Реальная доступность зависит от condlist, prior, статуса, таймеров, NPC. Названия и цели могут создаваться в runtime.",'','- Source contracts: cycle_task.script:49–123,233,762–807,1086–1088. Reward_random — пул и количество, не фиксированный предмет. Reward_script запускает authored callback; не вызывать напрямую для прохождения.','- В STORY_MAP.html фильтр cycle_task_numeric / legacy_vendor_task. Поиск по шестизначному ID или vendor story number; поля и источник показываются в деталях.','- Машиночитаемые все поля/строки: vendor_task_metadata.json.','']
for prefix,v in vendors.items():
 lines += [f'## Вендор {prefix}: story {v}', '', '| ID | Тип | Цель | Условие | Item/quantity / reward_money / info | XML template | Source |','|---|---|---|---|---|---|---|']
 for k,x in numeric.items():
  if not k.startswith(prefix):continue
  f=x['fields'];val=lambda v:f.get(v,['–'])[0].replace('|','\\|')
  rewards='; '.join(y+'='+val(y) for y in ('reward_item','reward_random','reward_money','reward_info','reward_dialog','reward_script','reward_treasure') if y in f) or 'defaults/other'
  lines.append(f"| {k} | {x['type']} | {val('target')} ×{val('target_count')} | {val('condlist')} | {rewards} | {x['xml_template_id']} | {CYCLE}:{x['source'][1]} |")
 lines.append('')
lines+=['## Legacy task_manager.ltx', '', 'Отдельный исходный список; наличие секции не означает её доступность.','', '| ID | listed | type | target | parent | source |','|---|---|---|---|---|---|']
for k,x in legacy.items():
 f=x['fields'];val=lambda v:f.get(v,['–'])[0].replace('|','\\|');lines.append(f"| {k} | {x['listed_in_legacy_list']} | {val('type')} | {val('target')} | {val('parent')} | {LEG}:{x['source'][1]} |")
(O/'VENDOR_TASKS.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(json.dumps(s['counts'],indent=2))
