#!/usr/bin/env python3
"""Add the proposed patchset as evidence to the repository's focused graph."""
from pathlib import Path
import collections,csv,json,hashlib,re
ROOT=Path(__file__).resolve().parents[1]
A=ROOT/'compatibility-audit'/'graphify-out'
G=A/'graph.json'
g=json.loads(G.read_text(encoding="utf-8-sig"))
g["nodes"]=[n for n in g["nodes"] if not n['id'].startswith('op22patch_')]
g["links"]=[e for e in g["links"] if not e["source"].startswith("op22patch_") and not e["target"].startswith("op22patch_")]
nodes={n['id']:n for n in g['nodes']};links=g['links'];com=max(n['community'] for n in g['nodes'])+1
def add(key,label,source,**kwargs):
 i='op22patch_'+key
 nodes[i]={'id':i,'label':label,'source_file':source,'source_location':'','file_type':'document','community':com,'community_name':'Proposed Lua/DLTX patch — mock-tested, not deployed','norm_label':label.casefold(),'kind':'proposed_patch','status':'proposed_mock_tested_not_deployed',**kwargs};return i
def edge(a,b,how='references',why='Patch evidence; runtime pending'):
 if a in nodes and b in nodes and a!=b:links.append({'source':a,'target':b,'relation':how,'confidence':'EXTRACTED','confidence_score':1,'source_file':'patches/op22-lua-dltx.patch','source_location':'','weight':1,'rationale':why})
hub=add('hub','OP-2.2 proposed patchset: Lua + DLTX','patches/PATCHSET.json')
root=next(k for k,n in nodes.items() if n['label']=='OP-2.2 → IX-Ray compatibility audit')
edge(root,hub,'contains')
spec=[
('ini','save_as: preserve resolved filename with empty string','save_as','gamedata/scripts/op22_compat.script'),
('matrix','r_matrix: pass matrix() output object','r_matrix','gamedata/scripts/binders/bind_ggun.script'),
('keyboard','Keyboard events: IX key_press / key_release + dik_to_bind','keyboard','gamedata/scripts/binders/bind_actor.script'),
('dltx','DLTX: disable 17 absent-base override blocks','DLTX','gamedata/configs/mod_system_ixray.ltx')]
for key,label,needle,file in spec:
 n=add(key,label,'patches/op22-lua-dltx.patch',patch_file=file);edge(hub,n,'contains')
 if key=='dltx':
  for k,o in list(nodes.items()):
   if o.get('community_name')=='Config schema candidates':edge(n,k,'addresses','Observed absent-base sections; comments disable overrides already ignored, no dummy definitions')
 elif key=='keyboard':
  for k,o in list(nodes.items()):
   if o['label'] in ('Lua API: on_keyboard_press','Lua API: on_keyboard_release','Lua API: dik_to_bind','Lua API: key_press','Lua API: key_release'):edge(n,k,'addresses')
  for nm in ['on_keyboard_press','on_keyboard_release','key_press','key_release','dik_to_bind']:
   if not any(o['label']=='Lua API: '+nm for o in nodes.values()):
    v=add('key_'+nm,'Lua API: '+nm,'docs/CODEX_HANDOFF.md');edge(n,v)
 else:
  for k,o in list(nodes.items()):
   if o['label']=='Lua API: '+needle:edge(n,k,'addresses')
with (ROOT/'compatibility-audit/FACTORY_CALLBACK_GAPS.csv').open(encoding='utf-8-sig',newline='') as ff:
 for row in csv.DictReader(ff):
  q=add('factory_'+row['name'],'Observed: '+row['name'],'compatibility-audit/FACTORY_CALLBACK_GAPS.csv',finding=row,status=row['status'])
  edge(root,q,'references',row['finding'])
  if row['name'].startswith('on_keyboard_'):edge(hub,q,'addresses','Proposed keyboard bridge; runtime pending')
t=add('tests' ,'11 passed patch checks: Lua syntax / mock behavior / hashes','docs/PATCH_TEST_RESULTS.json');edge(hub,t,'references')
g["nodes"]=list(nodes.values());g["links"]=links
G.write_text(json.dumps(g,ensure_ascii=False,separators=(',',':')),encoding='utf-8')
f=[''];r=[''];c=[''];fm={'':0};rm={'':0};cm={'':0}
def intern(v,arr,idx):
 if v not in idx:idx[v]=len(arr);arr.append(v)
 return idx[v]
idx={n['id']:i for i,n in enumerate(g['nodes'])}
nr=[[n['id'],n['label'],intern(n.get('source_file',''),f,fm),n.get('source_location',''),n.get('file_type','concept'),n['community']] for n in g['nodes']]
er=[[idx[e['source']],idx[e['target']],intern(e['relation'],r,rm),intern(e['confidence'],c,cm),intern(e.get('source_file',''),f,fm),e.get('source_location','')] for e in links]
labels={n['community']:n['community_name'] for n in g['nodes']}
(A/'graph-detail-data.js').write_text('window.OP22_GRAPH='+json.dumps({'root':'.','files':f,'originals':{},'relations':r,'confidence':c,'labels':labels,'nodes':nr,'edges':er},ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf-8')
tpl=(A/'graph-detail.html').read_text(encoding='utf-8-sig')
tpl=re.sub(r'function linkPath[^\n]*',lambda _: 'function linkPath(p){if(!p)return "";let k=p.replaceAll(String.fromCharCode(92),"/");if(k.startsWith("graphify-op22/ixray-source/"))k=".local/ixray-source/"+k.slice("graphify-op22/ixray-source/".length);return new URL(k,new URL("../../",location.href)).href;}',tpl,count=1)
tpl=re.sub(r'<title>.*?</title>','<title>OP-2.2 / IX-Ray — API audit</title>',tpl,count=1)
(A/'graph-detail.html').write_text(tpl,encoding='utf-8')
# Real named overview: retain every API, verified finding, class/binary binding, config/resource and patch node,
# plus one representative callsite per API. The full graph never loses nodes.
take={n["id"] for n in g["nodes"] if n.get("kind")!="callsite"}
one=set()
for e in links:
 n=nodes[e["source"]];target=nodes[e["target"]]
 if n.get("kind")=="callsite" and target.get("kind")=="api" and target['id'] not in one:
  take.add(n["id"]);one.add(target['id'])
overview={'directed':True,'multigraph':False,'graph':{},'nodes':[n for n in g['nodes'] if n['id'] in take],'links':[e for e in links if e['source'] in take and e['target'] in take],'hyperedges':[]}
tmp=ROOT/'.local'/'audit-overview';tmp.mkdir(parents=True,exist_ok=True)
(tmp/'graph.json').write_text(json.dumps(overview,ensure_ascii=False,separators=(',',':')),encoding='utf-8')
(tmp/'.graphify_labels.json').write_text(json.dumps(labels,ensure_ascii=False),encoding='utf-8')
print(json.dumps({'full_nodes':len(nodes),'full_edges':len(links),'overview_nodes':len(overview['nodes']),'overview_edges':len(overview['links'])}))

