from __future__ import annotations
"""Quest-to-quest authored flag dependency candidates and bounded source lookup.
Never executes game code or changes game state. Relations are not promised chronology."""
import argparse,pathlib,json,collections as C,re
O=pathlib.Path(__file__).resolve().parent
def load(n):return json.loads((O/n).read_bytes())
def short(x):return x.split(':',1)[1] if ':' in x else x
def main():
 G=load('story_graph.json');cards=load('task_cards.json')['tasks'];geo=load('native_geography.json');N={n['id']:n for n in G['nodes']};A=C.defaultdict(list);B=C.defaultdict(list)
 for e in G['edges']:A[e[0]].append(e);B[e[1]].append(e)
 outcomes=C.defaultdict(list)
 for i,c in cards.items():
  for o in c['objectives']:
   for e in o['relations']:
    if e[1] in ('completion_condition','gives_on_completion') and e[0].startswith('info:'):
     outcomes[e[0]].append({'task':i,'objective':o['id'],'kind':e[1],'source':e[2:4]})
 result=[];seen=set();unconnected=[];branch=[]
 for i,c in cards.items():
  prereqs=[]
  for start in c['start_flags']:
   for record in outcomes.get(start,[]):
    if record['task']!=i:prereqs.append((record,start,'same_flag_starts_other_task',['info declaration',start]))
   for e in B[start]:
    if e[2]!='gives_flag':continue
    ctx=e[0];req=[]
    if N[ctx]['kind']=='phrase':
     dialog='dialog:'+short(ctx).split('#',1)[0]
     req.extend([(x,'dialog_flag_gate') for x in A[dialog] if x[2]=='requires_flag'])
     req.extend([(x,'phrase_flag_gate') for x in A[ctx] if x[2]=='requires_flag'])
     # Other preceding phrase paths are branch-dependent, not unconditional; bounded reverse traverse.
     stack=[(ctx,0)];visited={ctx}
     while stack:
      p,d=stack.pop()
      if d>=20:continue
      for nx in B[p]:
       if nx[2]!='next_phrase' or nx[0] in visited:continue
       before=nx[0];visited.add(before);req.extend([(x,'preceding_phrase_possible_branch') for x in A[before] if x[2]=='requires_flag'])
       stack.append((before,d+1))
     for x in A[dialog]+A[ctx]:
      if x[2]=='precondition':
       req.extend([(y,'precondition_callback_lexical_test') for y in A[x[1]] if y[2] in ('tests_flag','requires_flag')])
    elif N[ctx]['kind']=='dialog':req.extend([(x,'dialog_flag_gate') for x in A[ctx] if x[2]=='requires_flag'])
    elif N[ctx]['kind'] in ('callback','dynamic_logic','logic_event'):
     req.extend([(x,'lexical_callback_or_condlist_branch') for x in A[ctx] if x[2] in ('tests_flag','requires_flag')])
     # Incoming actual XML action means dialog gate may apply; not every invocation requires same dialog.
     for back in B[ctx]:
      if back[2]!='action' or N[back[0]]['kind'] not in ('phrase','dialog'):continue
      di='dialog:'+short(back[0]).split('#',1)[0] if N[back[0]]['kind']=='phrase' else back[0]
      req.extend([(x,'possible_invoking_dialog_gate') for x in A[di] if x[2]=='requires_flag'])
    for gate,how in req:
     f=gate[1]
     for record in outcomes.get(f,[]):
      if record['task']!=i:prereqs.append((record,f,how,gate[3:5]))
   # info flag external start but no producer indexed: record separately.
  for rec,flag,how,src in prereqs:
   k=(rec['task'],i,flag,how,tuple(src))
   if k in seen:continue
   seen.add(k);result.append({'from_task':rec['task'],'to_task':i,'via_flag':flag,'evidence':how,'producer_objective':rec['objective'],'producer_source':rec['source'],'consumer_gate_source':src,'literal_only':how in ('dialog_flag_gate','phrase_flag_gate','same_flag_starts_other_task'),'warning':'task completion flags may have other producers; task identity is not proven mandatory'})
  if not prereqs:unconnected.append(i)
 result.sort(key=lambda x:(x['to_task'],x['from_task'],x['via_flag'],x['evidence']))
 out={'scope':'candidate task dependency edges through literal flag links, branch alternatives kept separate. NOT a complete topological route and NO mandatory claim.','edges':result,'tasks_without_derived_predecessor':unconnected,'counts':{'registered_tasks':len(cards),'edges':len(result),'distinct_task_pairs':len({(x['from_task'],x['to_task']) for x in result}),'tasks_with_derived_predecessor':len(cards)-len(unconnected),'literal_direct_or_same_flag':sum(x['literal_only'] for x in result),'conditional_or_lexical':sum(not x['literal_only'] for x in result)}}
 (O/'quest_dependencies.json').write_text(json.dumps(out,ensure_ascii=False,separators=(',',':')),encoding='utf-8')
 print(json.dumps(out['counts'],indent=2))
if __name__=='__main__':main()
