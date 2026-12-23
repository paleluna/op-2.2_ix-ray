from pathlib import Path
import json,csv,hashlib,sys,collections,re
from collections import defaultdict,Counter
ROOT=Path(sys.argv[1]).resolve();OUT=Path(__file__).resolve().parent;G=OUT/'graphify-out';G.mkdir(exist_ok=True)
def load(name):
 with (OUT/name).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def write(name,rows,cols):
 with (OUT/name).open('w',encoding='utf-8-sig',newline='') as f:w=csv.DictWriter(f,fieldnames=cols,extrasaction='ignore');w.writeheader();w.writerows(rows)
calls=load('LUA_CALL_SITES.csv');ix=load('IXRAY_EXPORTS.csv');op=load('OP22_BINARY_REGISTRATIONS.csv');xref=load('OP22_BINARY_STRING_XREFS.csv');hist=load('API_TRIAGE.csv')
bycall=defaultdict(list);byix=defaultdict(list);byop=defaultdict(list);byref=defaultdict(list);prior={x['name']:x for x in hist}
for c in calls:bycall[c['lua_name']].append(c)
for c in ix:byix[c['lua_name']].append(c)
for c in op:
 if c['name']=='assign_story_id' and c['implementation_address']=='180646270' and c['registration_function']=='180644e90':
  c['owner']='alife_simulator';c['owner_evidence']='manual verification: class_base alife_simulator immediately before registration, pseudocode line 932898'
 byop[c['name']].append(c)
for c in xref:byref[c['name']].append(c)
# Explicit evidence levels; "gap" is static missing registration candidate, not runtime proof.
verified=load('VERIFIED_PRIORITY_FINDINGS.csv') if (OUT/'VERIFIED_PRIORITY_FINDINGS.csv').exists() else []
vmap={r['name']:r for r in verified}
summary=[];status_count=Counter();call_status=Counter()
for name,cc in bycall.items():
 oo=byop[name];ii=byix[name];xx=byref[name];sc=Counter(x['status'] for x in cc)
 engine_calls=sum(v for k,v in sc.items() if k not in ('lua_standard','lua_definition','lua_name_only','dynamic_call'))
 opowners={x['owner'] for x in oo if x['owner']};ixowners={x['owner'] for x in ii if x['owner']};both=sorted(opowners&ixowners);onlyop=sorted(opowners-ixowners);unknownix=sum(not x['owner'] for x in ii)
 if oo and not ii and engine_calls: status='P1_static_missing_export' if name in {'assign_story_id','set_ini_lua_string','add_shape'} else 'P2_static_missing_export'
 elif oo and ii and onlyop and not both:status='P2_owner_mismatch_candidate'
 elif oo and ii and onlyop and both:status='P2_partial_owner_coverage_candidate'
 elif sc['arity_candidate']:status='P2_explicit_arity_candidate'
 elif oo and both:status='P3_owner_name_match_semantics_pending'
 elif oo and ii:status='P3_name_match_owner_unresolved'
 elif not ii and xx and engine_calls:status='P3_original_string_only'
 elif not ii and name in prior and engine_calls:status='P3_historical_candidate'
 elif ii and engine_calls:status='P4_ixray_only_or_original_unresolved'
 else:status='P5_unresolved_or_lua'
 if name=='save_as' and name in vmap:status='P0_verified_build_dependent_contract_candidate'
 if name=='r_matrix' and name in vmap:status='P1_verified_signature_difference_static'
 row={'priority_status':status,'lua_name':name,'total_call_sites':len(cc),'engine_candidate_sites':engine_calls,'files':len({c['file'] for c in cc}),'call_status_counts':json.dumps(sc,ensure_ascii=False),'arg_counts':';'.join(str(x) for x in sorted({int(c['argument_count']) for c in cc})),'arg_types':'; '.join(sorted({c['argument_types'] for c in cc})[:12]),'op22_registration_patterns':len(oo),'op22_literal_refs':len(xx),'op22_owners':'; '.join(sorted(opowners)),'ixray_registrations':len(ii),'ixray_owners':'; '.join(sorted(ixowners)),'ixray_unresolved_owner':unknownix,'matching_owners':'; '.join(both),'op22_owners_without_ixray_match':'; '.join(onlyop),'ixray_explicit_arities':'; '.join(sorted({x['arity'] for x in ii if x['arity'] and x['signature_evidence'].startswith('explicit')})),'op22_targets':'; '.join(sorted({x['module']+':'+x['implementation_address'] for x in oo})),'ixray_sources':'; '.join(sorted({x['file']+':'+x['line'] for x in ii})[:10]),'example_calls':'; '.join(x['file']+':'+x['line'] for x in cc[:8]),'notes':'Name/owner match does not prove behavior or inheritance; static missing export may be macro or conditional; resource headers alone do not prove complete format.'}
 summary.append(row);status_count[status]+=1;call_status[status]+=len(cc)
summary.sort(key=lambda x:(x['priority_status'],-x['engine_candidate_sites'],x['lua_name']))
cols=list(summary[0])
write('API_COMPARISON_ALL.csv',summary,cols)
focus=[r for r in summary if r['priority_status'].startswith(('P0','P1','P2','P3')) and (r['engine_candidate_sites'] or r['op22_registration_patterns'])]
write('API_ACTION_QUEUE.csv',focus,cols)
write('OP22_BINARY_REGISTRATIONS_REVIEWED.csv',op,list(op[0]))
# Focused evidence graph: all comparison API names selected and actual source registration nodes; aggregate Lua sites per file and name.
nodes={};links=[];edgekeys=set();comm={}
def node(kind,key,label,src='',location='',group='',**extra):
 i='compat_'+kind+'_'+hashlib.sha1(key.encode('utf-8')).hexdigest()[:22]
 if i not in nodes:
  if group not in comm:comm[group]=len(comm)
  nodes[i]={'id':i,'label':label,'file_type':'code' if kind in ('callsite','binding','original') else 'document' if kind in ('resource','report','file') else 'concept','source_file':src,'source_location':str(location),'community':comm[group],'community_name':group,'norm_label':label.casefold(),'kind':kind,**extra}
 return i
def edge(a,b,how,src='',line='',confidence='EXTRACTED',why=''):
 k=(a,b,how)
 if a==b or k in edgekeys:return
 edgekeys.add(k);links.append({'source':a,'target':b,'relation':how,'confidence':confidence,'confidence_score':1.0 if confidence=='EXTRACTED' else .75,'source_file':src,'source_location':str(line),'weight':1,'rationale':why})
api_nodes={}
audit=node('report','audit','OP-2.2 → IX-Ray compatibility audit','compatibility-audit/API_ACTION_QUEUE.csv','','Audit')
for r in focus:
 name=r['lua_name'];grp=r['priority_status'];n=node('api',name,'Lua API: '+name,'compatibility-audit/API_ACTION_QUEUE.csv','',grp,comparison=r);edge(audit,n,'contains','compatibility-audit/API_ACTION_QUEUE.csv');api_nodes[name]=n
 byfile=defaultdict(list)
 for c in bycall[name]:byfile[c['file']].append(c)
 for f,cc in byfile.items():
  site=node('callsite',name+'|'+f,f.rsplit('/',1)[-1]+': '+name,f,'L'+cc[0]['line'],grp,call_count=len(cc),call_lines=[int(x['line']) for x in cc]);edge(site,n,'calls',f,'L'+cc[0]['line'],'EXTRACTED','Lua AST literal call name; receiver resolution may be uncertain')
 for i,b in enumerate(byix[name]):
  bn=node('binding',f"{name}|{b['owner']}|{b['file']}|{b['line']}|{i}",'IX-Ray: '+(b['owner']+'::' if b['owner'] else '')+name,b['file'],'L'+b['line'],'IX-Ray registrations',target=b['cpp_target'],signature=b['target'],arity=b['arity'],owner=b['owner']);edge(n,bn,'references',b['file'],'L'+b['line'],'EXTRACTED','Literal registration; compare owner and semantics')
 for i,b in enumerate(byop[name]):
  label='OP-2.2: '+(b['owner']+'::' if b['owner'] else '')+name+' @ '+b['implementation_address']
  bn=node('original',f"{name}|{b['module']}|{b['registration_function']}|{i}",label,'bin_decompiled/modules/'+b['module']+'/pseudocode.c','L'+b['registration_line'],'Original binary registration',registration=b['registration_function'],implementation=b['implementation_address'],owner=b['owner']);edge(n,bn,'references','compatibility-audit/OP22_BINARY_REGISTRATIONS_REVIEWED.csv','','INFERRED','Function-pointer assignment in luabind registration context')
 if byref[name] and not byop[name]:
  bn=node('original',name+'|literal', 'OP-2.2 string references: '+name,'compatibility-audit/OP22_BINARY_STRING_XREFS.csv','','Original binary string references',count=len(byref[name]));edge(n,bn,'references','compatibility-audit/OP22_BINARY_STRING_XREFS.csv','','EXTRACTED','String reference only, not a proved Lua export')
for v in verified:
 vn=node('report',v['name']+'|verified',v['priority']+' verified: '+v['name'],'compatibility-audit/VERIFIED_PRIORITY_FINDINGS.csv','','Verified priority evidence',finding=v)
 edge(audit,vn,'contains','compatibility-audit/VERIFIED_PRIORITY_FINDINGS.csv')
 if v['name'] in api_nodes:edge(vn,api_nodes[v['name']],'references','compatibility-audit/VERIFIED_PRIORITY_FINDINGS.csv','','EXTRACTED','Manually checked source/binary evidence; runtime tests pending')
for d in load('CONFIG_DLTX_GAPS.csv') if (OUT/'CONFIG_DLTX_GAPS.csv').exists() else []:
 rn=node('resource',d['path']+'|'+d['line'],d['section']+' — DLTX base missing',d['path'],'L'+d['line'],'Config schema candidates',status=d['status'])
 edge(audit,rn,'references','compatibility-audit/CONFIG_DLTX_GAPS.csv','','INFERRED','Missing base in active-file snapshot, not runtime proof')
res=load('RESOURCE_FORMAT_MATRIX.csv') if (OUT/'RESOURCE_FORMAT_MATRIX.csv').exists() else []
for r in res:
 label=r['format']+' '+r['header_value']+' '+r['status'];rn=node('resource',label,label,'compatibility-audit/RESOURCE_FORMAT_CHECK.csv','','Resource formats',count=int(r['files']));edge(audit,rn,'references','compatibility-audit/RESOURCE_FORMAT_MATRIX.csv')
for m in load('RESOURCE_MISMATCHES.csv') if (OUT/'RESOURCE_MISMATCHES.csv').exists() else []:
 rn=node('resource',m['path'],'Resource mismatch: '+m['path'],'compatibility-audit/RESOURCE_MISMATCHES.csv','','Verified resource header mismatch',finding=m);edge(audit,rn,'references','compatibility-audit/RESOURCE_MISMATCHES.csv','','EXTRACTED','JPEG/JFIF header with DDS extension')
 for v in m['references'].split('; '):
  fn,loc=v.split(':',1);cn=node('file',fn,fn,'graphify-op22/op22-dev/'+fn,'L'+loc,'Config references');edge(cn,rn,'references','compatibility-audit/RESOURCE_MISMATCHES.csv','','EXTRACTED','Literal config texture reference')
g={'directed':True,'multigraph':False,'graph':{'schema_version':'compatibility-audit-1'},'nodes':list(nodes.values()),'links':links,'hyperedges':[]}
(G/'graph.json').write_text(json.dumps(g,ensure_ascii=False,separators=(',',':')),encoding='utf-8')
f=[''];r=[''];c=[''];fm={'':0};rm={'':0};cm={'':0}
def intern(v,arr,idx):
 if v not in idx:idx[v]=len(arr);arr.append(v)
 return idx[v]
idx={n['id']:i for i,n in enumerate(g['nodes'])}
nr=[[n['id'],n['label'],intern(n['source_file'],f,fm),n['source_location'],n['file_type'],n['community']] for n in g['nodes']]
er=[[idx[e['source']],idx[e['target']],intern(e['relation'],r,rm),intern(e['confidence'],c,cm),intern(e['source_file'],f,fm),e['source_location']] for e in links]
(G/'graph-detail-data.js').write_text('window.OP22_GRAPH='+json.dumps({'root':str(ROOT),'files':f,'originals':{},'relations':r,'confidence':c,'labels':{v:k for k,v in comm.items()},'nodes':nr,'edges':er},ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf-8')
template=(ROOT/'graphify-out'/'graph-detail.html').read_text(encoding='utf-8')
template=re.sub(r'<nav>.*?</nav>','<nav><a href="../API_ACTION_QUEUE.csv">API action queue</a><a href="../API_COMPARISON_ALL.csv">All comparisons</a><a href="../RESOURCE_FORMAT_MATRIX.csv">Resources</a></nav>',template,flags=re.S)
template=re.sub(r'<select id="layer">.*?</select>','<select id="layer"><option value="">All evidence</option></select>',template,flags=re.S)
(G/'graph-detail.html').write_text(template,encoding='utf-8');(G/'graph.html').write_text(template,encoding='utf-8')
s={'all_names':len(summary),'action_queue_names':len(focus),'categories':dict(status_count),'call_sites_by_category':dict(call_status),'graph_nodes':len(nodes),'graph_edges':len(links),'strong_static_missing':[r for r in focus if r['priority_status'].endswith('static_missing_export')],'resource_matrix':res}
(OUT/'COMPARISON_SUMMARY.json').write_text(json.dumps(s,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in s.items() if k not in ('strong_static_missing','resource_matrix')},ensure_ascii=False),flush=True)

