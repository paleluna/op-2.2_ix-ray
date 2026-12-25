from __future__ import annotations
"""Read-only bounded source navigator. Example: python query_story.py --find open_door_sidor
python query_story.py --node info:open_door_sidor --depth 2 --max 40
python query_story.py --task storyline_eliminate_gunslinger"""
import argparse,json,pathlib,collections as C
O=pathlib.Path(__file__).resolve().parent
def load(n):return json.loads((O/n).read_bytes())
def main():
 p=argparse.ArgumentParser();g=p.add_mutually_exclusive_group(required=True);g.add_argument('--find');g.add_argument('--node');g.add_argument('--task');g.add_argument('--vendor');p.add_argument('--depth',type=int,choices=[1,2,3],default=1);p.add_argument('--max',type=int,default=50);p.add_argument('--kind');p.add_argument('--location');a=p.parse_args();assert 1<=a.max<=500
 if a.vendor:
  v=load('vendor_task_metadata.json');q=a.vendor
  print(json.dumps({'numeric':v['numeric'].get(q),'legacy':v['legacy'].get(q),'counts':v['counts']},ensure_ascii=False,indent=2));return
 if a.task:
  cards=load('task_cards.json')['tasks'];t=a.task if a.task.startswith('task:') else 'task:'+a.task
  dep=load('quest_dependencies.json')['edges'];print(json.dumps({'card':cards.get(t),'candidate_predecessors':[x for x in dep if x['to_task']==t][:a.max],'candidate_successors':[x for x in dep if x['from_task']==t][:a.max]},ensure_ascii=False,indent=2));return
 G=load('story_graph.json');N={x['id']:x for x in G['nodes']};A=C.defaultdict(list);B=C.defaultdict(list)
 if a.find:
  q=a.find.lower();L=load('short_labels.json')['labels'];matches=[]
  for e in G['edges']:
   if e[2] in ('name_key','title_key'):
    k=e[1].split(':',1)[1]
    if k in L:N[e[0]].setdefault('label',L[k]['label'])
  for x in N.values():
   if a.kind and x['kind']!=a.kind or a.location and x.get('location_hint')!=a.location:continue
   if q in (x['id']+' '+x.get('label','')).lower():matches.append(x)
  geo=load('native_geography.json');native=[]
  for t in ['native_level_changers','native_space_restrictors','native_npc_profiles','other_registered_story_id_candidates']:
   for r in geo[t]:
    v=' '.join((r['name'],r['section'],str(r['story_number']),str(r.get('npc_profile') or ''),' '.join(r['story_names'])))
    if q in v.lower() and (not a.location or a.location==r['level']):native.append(r)
  matches.sort(key=lambda x:(x['key'].lower()!=q,x['id'].lower()!=q,x['id']));print(json.dumps({'matches':len(matches),'results':matches[:a.max],'native_matches':len(native),'native_results':native[:a.max]},ensure_ascii=False,indent=2));return
 for e in G['edges']:A[e[0]].append(e);B[e[1]].append(e)
 if a.node not in N:raise SystemExit('Unknown exact ID; use --find')
 seen={a.node};queue=C.deque([(a.node,0)]);edges=[];relevant={'requires_flag','requires_absent_flag','gives_flag','removes_flag','starts_task','precondition','action','gives_item','requires_item_count','requires_good_item_count','removes_item','gives_money','calls','starts_timer','timer_callback','spawns_literal_geometry','has_objective','completion_condition','gives_on_completion','creates_dynamic_logic','effect_callback','has_phrase','next_phrase','starts_dialog','offers_dialog'}
 while queue and len(edges)<a.max:
  i,d=queue.popleft()
  if d>=a.depth:continue
  ee=sorted(A[i]+B[i],key=lambda x:(x[2] not in relevant,x[2],x[0],x[1]))
  for e in ee:
   if len(edges)>=a.max:break
   edges.append(e);j=e[1] if e[0]==i else e[0]
   if j not in seen:seen.add(j);queue.append((j,d+1))
 print(json.dumps({'scope':'bounded source graph, not runtime order','node':N[a.node],'nodes':[N[i] for i in sorted(seen)],'edges':edges,'cap':a.max},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
