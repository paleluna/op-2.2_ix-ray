from __future__ import annotations
"""Make readable offline story navigator, task cards, location pages. No network/game edits."""
import pathlib,json,collections as C,hashlib,re,html
O=pathlib.Path(__file__).resolve().parent;D=pathlib.Path('C:/project/\u041e\u041f-2.2. dev/gamedata')
H=lambda b:hashlib.sha256(b).hexdigest()
def load(n):return json.loads((O/n).read_bytes())
def write(n,s):(O/n).write_text(s,encoding='utf-8')
def dump(n,v):write(n,json.dumps(v,ensure_ascii=False,separators=(',',':')))
def md(s):return str(s).replace('|','\\|').replace('\n',' ').replace('\r',' ')
def key(x):return x.split(':',1)[1] if ':' in x else x
def anchor(p,l):return f'{p}:{l}'
G=load('story_graph.json');NG=load('native_geography.json');VG=load('graph_vertex_levels.json')['vertices'];N={x['id']:x for x in G['nodes']};E=G['edges']
A=C.defaultdict(list);B=C.defaultdict(list)
for e in E:A[e[0]].append(e);B[e[1]].append(e)
def nd(t,k,**attrs):
 i=t+':'+str(k);N.setdefault(i,{'id':i,'kind':t,'key':str(k),'definitions':[],'definition_status':'binary_or_view'});N[i].update(attrs);return i
def add(a,b,k,p,l,detail='',evidence='native_packet'):
 if a not in N or b not in N:return
 e=[a,b,k,p,l,detail,evidence];E.append(e);A[a].append(e);B[b].append(e)
lvnames={x['name'] for x in NG['graph']['levels'].values()}
level_by_lower={x['key'].lower():x['id'] for x in N.values() if x['kind']=='level' and x['definitions']}
for name in lvnames:
 if name.lower() not in level_by_lower:level_by_lower[name.lower()]=nd('level',name)
level_alias={'atp':'atp_for_test22','dshor':'l40_dshor','darkscape':'l41_darkscape_ogse','predbannik':'l42_predbannik','forest':'l45_forest','perimetr':'l44_perimetr','lostvalley':'l51_lostvalley','damned':'l49u_damned','kat':'l50u_katakomb','kur':'l37_kurchatov','labx5':'l38u_labx5','d_6':'l61u_d6','forg':'l58_forgotten','prm':'l48_promzone','pol':'l65_polesie','jund':'jupiter_underground','swa':'l52_swamp','out':'l57_outskirts','rosf':'red_forest'}
for x in N.values():
 if x.get('location_hint'):x['location_hint']=level_alias.get(x['location_hint'],x['location_hint'])
native_groups=[('native_transition','native_level_changers'),('native_restrictor','native_space_restrictors'),('native_npc','native_npc_profiles'),('native_story_candidate','other_registered_story_id_candidates')]
native_by_loc=C.defaultdict(list);native_story=C.defaultdict(set);profile_places=C.defaultdict(set)
for kind,group in native_groups:
 for r in NG[group]:
  n=nd(kind,r['name']+'@'+hex(r['packet_offset']),location_hint=r['level'],location_evidence='native_graph_vertex',native=r,definition_status='native_exact' if kind!='native_story_candidate' else 'common_prefix_candidate')
  native_by_loc[r['level']].append((n,r));p='spawns/all.spawn';off='@'+hex(r['packet_offset'])
  add(n,level_by_lower[r['level'].lower()],'authored_at_level',p,off)
  if kind=='native_transition':add(n,level_by_lower[r['destination_level_graph'].lower()],'destination_graph_level',p,off)
  for t,v in [('story_number',r.get('story_number')),('spawn_story_number',r.get('spawn_story_number'))]:
   if v is not None:
    q=t+':'+str(v)
    if q not in N:q=nd(t,v)
    add(n,q,'native_story_identity',p,off)
  for v in r['story_names']:
   q='story_id:'+v;add(n,q,'native_story_identity',p,off)
   if kind!='native_story_candidate':native_story[q].add(r['level'])
  for v in r['spawn_story_names']:add(n,'spawn_story_id:'+v,'native_spawn_story_identity',p,off)
  for t,v in [('profile',r.get('specific_profile')),('npc_profile',r.get('npc_profile')),('profile',r.get('npc_profile'))]:
   q=t+':'+str(v)
   if v and q in N:add(n,q,'authored_npc_profile',p,off);profile_places[q].add(r['level'])
  for _,k,v in r.get('logic',[]):
   if k=='cfg':add(n,'logic_file:'+v.replace('\\','/'),'custom_logic',p,off,k+'='+v)
   for bm in re.finditer(r'\{([^}]*)\}|%([^%]*)%',v):
    c=bm.group(1) is not None;z=bm.group(1) if c else bm.group(2)
    for m in re.finditer(r'([+-])\s*([A-Za-z_][\w.:-]*)',z):
     add(n,'info:'+m.group(2),('requires_flag' if m.group(1)=='+' else 'requires_absent_flag') if c else ('gives_flag' if m.group(1)=='+' else 'removes_flag'),p,off,k)
    for m in re.finditer(r'([=!])\s*([A-Za-z_][\w.]*)',z):add(n,'callback:'+m.group(2),'condition_callback' if c else 'effect_callback',p,off,k)
for n in list(N.values()):
 if n['kind']=='dynamic_spawn' and 0<=n.get('game_vertex',-1)<len(VG):
  v=VG[n['game_vertex']];n.update(location_hint=v['level'],location_evidence='literal_game_vertex_resolved_native_graph')
  p,l=n['definitions'][0];add(n['id'],level_by_lower[v['level'].lower()],'literal_spawn_level',p,l,evidence='Lua literal + native graph')
for i,places in list(profile_places.items())+list(native_story.items()):
 N[i]['authored_locations']=sorted(places)
 if len(places)==1:N[i].update(location_hint=next(iter(places)),location_evidence='native_profile_or_story_spawn')
# Generated numeric cycle registry: distinct from XML task templates.
VM=load('vendor_task_metadata.json');vendor_places=C.defaultdict(set)
for kind,group in native_groups:
 if kind=='native_story_candidate':continue
 for r in NG[group]:
  if r['story_number'] is not None:vendor_places[r['story_number']].add(r['level'])
for section,typ in [('numeric','cycle_task_numeric'),('legacy','legacy_vendor_task')]:
 for k,v in VM[section].items():
  p,l=v['source'];f=v['fields'];field=lambda a:f.get(a,['',l])[0];fl=lambda a:f.get(a,['',l])[1]
  label=k+' · '+field('type')+' · '+field('target')
  if section=='numeric':label+=' · vendor story '+str(v['vendor_story_number'])
  x=nd(typ,k,pure_vendor_task=v,label=label,definition_status='generated_registry_definition' if section=='numeric' else 'legacy_registry_definition')
  N[x]['definitions']=[[p,l]]
  if section=='numeric':
   vendor_id=v['vendor_story_number'];q='story_number:'+str(vendor_id)
   if q not in N:q=nd('story_number',vendor_id)
   add(x,q,'vendor_story_number',p,l,evidence='numeric_vendor_order')
   add(x,'task:'+v['xml_template_id'],'loads_xml_template',p,l,evidence='cycle_task.script:233')
   places=vendor_places[vendor_id];N[x]['authored_locations']=sorted(places)
   if len(places)==1:N[x].update(location_hint=next(iter(places)),location_evidence='native_vendor_location_not_target')
  else:
   if 'profile:'+field('parent') in N:add(x,'profile:'+field('parent'),'legacy_vendor_profile',p,fl('parent'))
  for kt in ('target','defend_target','reward_item','reward_info','reward_dialog','reward_script'):
   text=field(kt)
   if not text:continue
   for token in re.findall(r'[A-Za-z_][\w.:-]*',text):
    target_type=['item','config_section','story_id','profile'] if kt in ('target','defend_target') else ['item'] if kt=='reward_item' else ['info'] if kt=='reward_info' else ['dialog'] if kt=='reward_dialog' else ['callback']
    for tt in target_type:
     ident=tt+':'+token
     if kt=='reward_script' and ident not in N:ident='callback:cycle_task.'+token
     if ident in N:add(x,ident,'vendor_'+kt,p,fl(kt),text[:180],evidence='literal_registry_field');break
  for kt in ('condlist','init_condition','cond'):
   for bm in re.finditer(r'\{([^}]*)\}|%([^%]*)%',field(kt)):
    iscond=bm.group(1) is not None;z=bm.group(1) if iscond else bm.group(2)
    for m in re.finditer(r'([+-])\s*([A-Za-z_][\w.:-]*)',z):
     add(x,'info:'+m.group(2),('requires_flag' if m.group(1)=='+' else 'requires_absent_flag') if iscond else ('gives_flag' if m.group(1)=='+' else 'removes_flag'),p,fl(kt),kt,evidence='literal_vendor_branch')
    for m in re.finditer(r'([=!])\s*([A-Za-z_][\w.]*)',z):add(x,'callback:'+m.group(2),'condition_callback' if iscond else 'effect_callback',p,fl(kt),kt,evidence='literal_vendor_branch')
want={key(e[1]) for e in E if e[2] in ('title_key','name_key') and N[e[0]]['kind'] in ('task','profile','npc_profile','item')}
labels={};locsrc={};dupl=[]
for f in sorted((D/'configs/text/rus').glob('*.xml')):
 if f.name.lower().startswith('mod_'):continue
 b=f.read_bytes()
 for enc in ['utf-8-sig','cp1251','latin1']:
  try:s=b.decode(enc);break
  except UnicodeError:pass
 pp=f.relative_to(D).as_posix();locsrc[pp]={'sha256':H(b),'bytes':len(b),'encoding':enc}
 for m in re.finditer(r'<string\s+id\s*=\s*["\']([^"\']+)["\'][^>]*>\s*<text[^>]*>(.*?)</text>\s*</string>',s,re.S|re.I):
  k=m.group(1)
  if k not in want:continue
  t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',m.group(2))).strip())
  if not t or len(t)>100 or '\\n' in t:continue
  q={'label':t,'source':pp,'line':s.count('\n',0,m.start())+1}
  if k in labels and q['label']!=labels[k]['label']:dupl.append([k,labels[k],q])
  else:labels[k]=q
for e in E:
 if e[2] in ('title_key','name_key') and key(e[1]) in labels and N[e[0]]['kind'] in ('task','profile','npc_profile','item'):
  N[e[0]].setdefault('label',labels[key(e[1])]['label']);N[e[0]].setdefault('label_source',[labels[key(e[1])]['source'],labels[key(e[1])]['line']])
for n in N.values():
 if n['kind']=='native_npc':
  r=n['native'];v=r.get('specific_profile') or r.get('npc_profile');q=N.get('profile:'+str(v),N.get('npc_profile:'+str(v),{}))
  if q.get('label'):n['label']=q['label']
dump('short_labels.json',{'scope':'short task title / NPC / item name keys only, no dialogue or story prose','labels':labels,'source_files':locsrc,'conflicting_label_keys':dupl})
cards={};byloc=C.defaultdict(list);byfamily=C.defaultdict(list)
for n in list(N.values()):
 if n['kind']!='task' or not n['definitions']:continue
 i=n['id'];p,l=n['definitions'][0];fam=pathlib.PurePosixPath(p).stem.removeprefix('tasks_');obj=[];places=C.defaultdict(set);starts=[];producers=[];callbacks=set();items=[];reward=[]
 for e in A[i]:
  if e[2]!='has_objective':continue
  q=N[e[1]];ee=[]
  for x in A[q['id']]:
   if x[2] not in ('text_key','grants_article'):ee.append(x[1:])
   if x[2]=='target_story_id' and x[1] in native_story:
    for loc in native_story[x[1]]:places[loc].add('objective target '+key(x[1]))
   if N[x[1]]['kind']=='callback':callbacks.add(x[1])
  obj.append({'id':q['key'],'source':q['definitions'][0] if q['definitions'] else None,'relations':ee})
 for e in B[i]:
  if e[2]!='starts_task':continue
  f=e[0];starts.append(f)
  for pe in B[f]:
   if pe[2]!='gives_flag':continue
   source=pe[0];di='dialog:'+key(source).split('#',1)[0] if N[source]['kind']=='phrase' else source
   if di in N and N[di]['kind']=='dialog':
    for de in B[di]:
     if de[2] in ('starts_dialog','offers_dialog'):
      for loc in profile_places[de[0]]:places[loc].add('dialog partner '+key(de[0]))
    for de in A[di]:
     if de[2]=='precondition':callbacks.add(de[1])
   for x in A[source]:
    if x[2]=='action':callbacks.add(x[1])
   producers.append({'source':source,'trigger_flag':f,'anchor':pe[3:5]})
 for cb in sorted(callbacks):
  for e in A[cb]:
   if e[2] in ('requires_item_count','requires_good_item_count','tests_item'):items.append(e[:7])
   elif e[2] in ('gives_item','gives_money','gives_treasure','removes_item','removes_money','removes_good_item','removes_all_item'):reward.append(e[:7])
 if places:
  locs=sorted(places)
  for i2 in locs:byloc[i2].append((i,'explicit authored target or giver'))
  if len(locs)==1:n.update(location_hint=locs[0],location_evidence='authored target_or_dialog_partner')
 elif n.get('location_hint'):
  locs=[n['location_hint']];byloc[locs[0]].append((i,'identifier hint only'))
 else:locs=[];byloc['unknown'].append((i,'unknown'))
 c={'id':i,'label':n.get('label',key(i)),'family':fam,'source':[p,l],'locations':locs,'location_evidence':{a:sorted(b) for a,b in places.items()},'start_flags':starts,'producers':producers,'objectives':obj,'callback_item_conditions':items,'callback_item_or_money_effects':reward,'status':'authored task; mandatory/optional and runtime order not inferred'}
 cards[i]=c;byfamily[fam].append(i)
dump('task_cards.json',{'scope':'registered tasks, literal callback conditions/effects only; not all dynamic prerequisite history','tasks':cards})
(O/'locations').mkdir(exist_ok=True);(O/'quest_families').mkdir(exist_ok=True)
for lv in sorted(lvnames):
 rr=native_by_loc[lv];lines=[f'# {lv}', '', 'Статическая карта, не инструкция телепорта. Координаты — authored center; проходимость и условия проверяются обычной игрой.','', '## Переходы', '', '| Переход / packet | Центр XYZ | Цель graph / заявленное имя | Story ID | Silent |','|---|---|---|---:|---|']
 for i,r in rr:
  if N[i]['kind']!='native_transition':continue
  pos=', '.join(f'{v:.3f}' for v in r['position']);dst=', '.join(f'{v:.3f}' for v in r['destination_position']);lines.append(f"| {r['name']} {hex(r['packet_offset'])} | {pos} | {r['destination_level_graph']} ({r['destination_level_declared']}) / {dst} | {r['story_number']} | {r['silent']} |")
 lines+=['','## Задачи с привязкой / подсказкой','', '| Задача | ID | Основание | Источник |','|---|---|---|---|']
 for i,why in sorted(byloc[lv],key=lambda t:cards[t[0]]['label'].lower()):
  t=cards[i];lines.append(f"| {md(t['label'])} | {key(i)} | {why} | {anchor(*t['source'])} |")
 lines+=['','## NPC: реальные места из all.spawn','', '| NPC / profile | XYZ | story ID | Packet |','|---|---|---:|---|']
 for i,r in rr:
  if N[i]['kind']!='native_npc':continue
  v=r.get('specific_profile') or r.get('npc_profile');q=N.get('profile:'+str(v),N.get('npc_profile:'+str(v),{}));lines.append(f"| {md(q.get('label',r['name']))} / {r['name']} / {v} | {', '.join(f'{a:.2f}' for a in r['position'])} | {r['story_number']} | {hex(r['packet_offset'])} |")
 lines+=['','## Рестрикторы: native static','', '| ID/name | XYZ | story ID | cfg/logic | Packet |','|---|---|---:|---|---|']
 for i,r in rr:
  if N[i]['kind']!='native_restrictor':continue
  logic='; '.join(k+'='+v for _,k,v in r['logic'][:2]);lines.append(f"| {r['name']} | {', '.join(f'{a:.2f}' for a in r['position'])} | {r['story_number']} | {md(logic)} | {hex(r['packet_offset'])} |")
 lines+=['','## Lua динамические спавны (точная принадлежность game vertex)','', '| Авторский callback / объект | XYZ | graph/node | Источник |','|---|---|---|---|']
 for x in N.values():
  if x['kind']=='dynamic_spawn' and x.get('location_hint')==lv:
   lines.append(f"| {x['key']} {x['section']} | {', '.join(f'{a:.2f}' for a in x['position'])} | {x['game_vertex']}/{x['level_vertex']} | {anchor(*x['definitions'][0])} |")
 write(f'locations/{lv}.md','\n'.join(lines)+'\n')
for fam,ii in sorted(byfamily.items()):
 lines=[f'# Ветка tasks_{fam}', '', 'Файл активной регистрации. Принадлежность ветке не означает обязательность, порядок или достижимость. Для каждого задания — исходный ID, info-start, objective и явные item/callback effects.','']
 for i in sorted(ii,key=lambda i:cards[i]['label'].lower()):
  c=cards[i];lines += [f"## {c['label']} — {key(i)}",f"- Источник: {anchor(*c['source'])}.",f"- Локации: {', '.join(c['locations']) or 'не подтверждено'}.",f"- Запуск через info: {', '.join(key(v) for v in c['start_flags']) or 'неявный/скриптовый' }."]
  for o in c['objectives']:
   rel='; '.join(key(x[0])+': '+x[1] for x in o['relations'])
   lines.append(f"- Цель {o['id'].rsplit('#',1)[-1]}: {rel or 'нет literal условных полей'} ({anchor(*o['source']) if o['source'] else '?'})")
  if c['callback_item_conditions']:lines.append('- Явные предметы: '+ '; '.join(key(e[1])+' '+(e[5] if len(e)>5 else '')+' ('+anchor(e[3],e[4])+')' for e in c['callback_item_conditions'][:15]))
  if c['callback_item_or_money_effects']:lines.append('- Эффекты callback (не гарантированная награда): '+'; '.join(e[2]+' '+key(e[1])+' '+(e[5] if len(e)>5 else '')+' ('+anchor(e[3],e[4])+')' for e in c['callback_item_or_money_effects'][:15]))
  lines.append('')
 write(f'quest_families/{fam}.md','\n'.join(lines)+'\n')
nodes=sorted(N.values(),key=lambda x:x['id']);idx={x['id']:i for i,x in enumerate(nodes)};paths=sorted({e[3] for e in E}|{p for x in nodes for p,l in x['definitions']});pi={p:i for i,p in enumerate(paths)}
kinds=sorted({x['kind'] for x in nodes});ki={k:i for i,k in enumerate(kinds)};relations=sorted({e[2] for e in E});ri={r:i for i,r in enumerate(relations)};locations=sorted(lvnames|{x['location_hint'] for x in nodes if x.get('location_hint')});li={l:i for i,l in enumerate(locations)}
compact=[]
for x in nodes:
 extra={k:x[k] for k in ('fields','position','section','level_vertex','game_vertex','event_key','timer_literals','timer_name','delay_seconds','location_evidence','authored_locations','definition_status','label_source','number','pure_vendor_task') if k in x}
 if 'native' in x:
  r=x['native'];extra['native']={k:r[k] for k in ('packet_offset','section','name','position','level','game_vertex','level_vertex','story_number','spawn_story_number','story_names','spawn_story_names','logic','shape','destination_level_graph','destination_level_declared','destination_position','destination_level_vertex','destination_game_vertex','destination_point','silent','name_ambiguous','evidence','npc_profile','specific_profile') if k in r}
 compact.append([x['key'],ki[x['kind']],x.get('label',''),li.get(x.get('location_hint'),-1),[[pi[p],l] for p,l in x['definitions']],extra])
edges=[[idx[e[0]],idx[e[1]],ri[e[2]],pi[e[3]],e[4],*(e[5:7])] for e in E];assert len(edges)==len(E) and len(nodes)==len(N)
payload={'nodes':compact,'edges':edges,'kinds':kinds,'relations':relations,'locations':locations,'paths':paths,'featured':[idx[i] for i in ['task:storyline_eliminate_gunslinger','profile:esc_zvezdochet','dialog:zvezdochet_talk','dialog:kordon_doctor_dialog','profile:doktor1','dialog:arhara_shaxter','profile:peshera_shaxter','info:open_door_sidor','task:agroprom_get_military_documents','task:find_railroad_passage','task:bar_darklab_documents','task:yan_find_ghost_task','task:bar_radar_deactivate','task:sar_secret_lab'] if i in idx]}
data=json.dumps(payload,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
template=(O/'navigator_template.html').read_text(encoding='utf-8');assert template.count('@@PAYLOAD@@')==1;write('STORY_MAP.html',template.replace('@@PAYLOAD@@',data))
summary={'base_nodes':G['meta']['nodes'],'base_edges':G['meta']['edges'],'view_nodes':len(nodes),'view_edges':len(edges),'labels':len(labels),'registered_task_cards':len(cards),'task_families':{f:len(v) for f,v in byfamily.items()},'locations':len(lvnames),'tasks_with_native_target_or_giver':sum(bool(v['location_evidence']) for v in cards.values()),'tasks_with_hint':sum(bool(v['locations']) and not v['location_evidence'] for v in cards.values()),'tasks_location_unknown':sum(not v['locations'] for v in cards.values()),'native':{k:len(NG[g]) for k,g in native_groups},'dynamic_vendor_catalog':VM['counts'],'output_offline':True}
dump('view_coverage.json',summary)
write('LOCATIONS.md','# Все 65 локаций\n\nТочные native locations из game.graph. Задачи — подтверждённая привязка цели/NPC или отдельно помеченная подсказка.\n\n'+'\n'.join(f"- [{lv}](locations/{lv}.md) — {sum(N[i]['kind']=='native_transition' for i,r in native_by_loc[lv])} переходов; {sum(N[i]['kind']=='native_npc' for i,r in native_by_loc[lv])} NPC; {len(byloc[lv])} привязанных задач" for lv in sorted(lvnames))+'\n')
write('QUEST_FAMILIES.md','# Задания по авторским файлам\n\nНе считать весь список обязательной цепочкой: порядок зависит от реальных флагов/веток.\n\n'+'\n'.join(f'- [{f}](quest_families/{f}.md) — {len(ii)} зарегистрированных задач' for f,ii in sorted(byfamily.items()))+f"\n\nБез надёжной локации: {summary['tasks_location_unknown']}. Все задачи с объективами также в task_cards.json и STORY_MAP.html.\n")
print(json.dumps(summary,ensure_ascii=False,indent=2))
