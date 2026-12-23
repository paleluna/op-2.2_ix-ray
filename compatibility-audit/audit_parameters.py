from pathlib import Path
import csv,re,sys,collections,json
from collections import defaultdict,Counter
p=Path(__file__).resolve().parent
def read(x):
 with (p/x).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def split(s):
 out=[];depth=0;last=0
 for i,ch in enumerate(s):
  if ch in '<([{':depth+=1
  elif ch in '>)]}':depth=max(0,depth-1)
  elif ch==',' and depth==0:out.append(s[last:i].strip());last=i+1
 if s.strip() and s.strip()!='void':out.append(s[last:].strip())
 return out
def type_of(s):
 s=s.lower()
 if any(k in s for k in ('luabind::object','lua_state','std::function','...')):return 'unknown'
 if re.search(r'\b(bool|boolean)\b',s):return 'boolean'
 if re.search(r'\b(?:char|wchar_t)\s*(?:const\s*)?\*|\b(?:pcstr|lpcstr|lpstr|string|shared_str|xr_string)\b',s):return 'string'
 if re.search(r'\b(?:u8|u16|u32|u64|s8|s16|s32|s64|int|uint|short|long|float|double|unsigned|size_t|f32|f64|word|dword|byte)\b',s) and '*' not in s:return 'number'
 if '*' in s or '&' in s:return 'object'
 return 'unknown'
sigidx=defaultdict(list)
for sr in read('IXRAY_CPP_SIGNATURES.csv'):sigidx[sr['target']].append(sr)
def params(r):
 t=r['target'];m=re.search(r'\(\s*(?:[^()]*)\(\s*(?:[A-Za-z_]\w*::)?\*\s*\)\s*\((.*?)\)\s*(?:const)?\s*\)\s*&',t)
 if m:
  ps=split(m[1])
  if r['owner'] not in ('','(global)') and not re.search(r'::\s*\*',t) and ps and r['cpp_class'] and re.search(r'\b'+re.escape(r['cpp_class'])+r'\b',ps[0]):ps=ps[1:]
  return ps
 m=re.search(r'\[.*?\]\s*\((.*?)\)\s*(?:mutable\s*)?(?:->[^{}]+)?\{',t)
 if m:
  ps=split(m[1])
  if r['owner'] not in ('','(global)') and ps and re.search(r'\bself_?\b',ps[0]):ps=ps[1:]
  return ps
 rows=sigidx.get(r['cpp_target'],[])
 if not rows:return None
 # Use one unique normalized declaration signature (duplicates across header/implementation acceptable).
 combos={}
 for sr in rows:
  pp=json.loads(sr['parameters']); pp=[x['declaration'] for x in pp]; norm=tuple(type_of(x) for x in pp);combos[norm]=pp
 if len(combos)!=1:return None
 ps=next(iter(combos.values()))
 if r['owner'] not in ('','(global)') and '::' not in r['cpp_target']:
  if ps and r['cpp_class'] and re.search(r'\b'+re.escape(r['cpp_class'])+r'\b',ps[0]):ps=ps[1:]
  else:return None
 return ps
ix=read('IXRAY_EXPORTS.csv');calls=read('LUA_CALL_SITES.csv');idx=defaultdict(list)
for r in ix:idx[(r['owner'],r['lua_name'])].append(r)
checked=0;matched=0;diff=[];coverage=Counter()
for call in calls:
 owner=call['receiver_type_hint'] or (call['receiver_expression'] if call['call_kind']=='dot' else '(global)' if call['call_kind']=='global_or_local' else '')
 key=(owner,call['lua_name']);rr=idx.get(key,[])
 if not rr or call['status']!='ixray_export_owner_match':continue
 known=[(r,params(r)) for r in rr];unknown=sum(ps is None for r,ps in known)
 if unknown:continue
 types=call['argument_types'].split(';') if call['argument_types'] else []
 if not all(t in ('string','number','boolean','nil') for t in types):continue
 if any(any(type_of(a)=='unknown' or '=' in a for a in ps) for _,ps in known):continue
 checked+=1
 opts=[(r,[type_of(a) for a in ps]) for r,ps in known]
 compatible=[r for r,ts in opts if len(ts)==len(types) and all(t==u or (t=='nil' and u=='object') for t,u in zip(types,ts))]
 if compatible:matched+=1;coverage[call['lua_name']]+=1;continue
 diff.append({'name':call['lua_name'],'owner_hint':owner,'file':call['file'],'line':call['line'],'observed_literal_types':';'.join(types),'ixray_explicit_expected':'; '.join(','.join(ts) for r,ts in opts),'registration':'; '.join(r['file']+':'+r['line'] for r,ts in opts),'status':'parameter_candidate_only: luabind conversions, defaults, inheritance and build still require verification'})
cols=['name','owner_hint','file','line','observed_literal_types','ixray_explicit_expected','registration','status']
with (p/'API_PARAMETER_CHECK.csv').open('w',encoding='utf-8-sig',newline='') as f:w=csv.DictWriter(f,fieldnames=cols);w.writeheader();w.writerows(diff)
s={'strict_literal_call_sites_checked':checked,'matched_explicit_overload':matched,'parameter_candidate_sites':len(diff),'parameter_candidate_names':dict(Counter(r['name'] for r in diff)),'note':'This is deliberately limited to owner matches with fully known explicit casts, lambdas or uniquely resolved declarations and literal Lua arguments; untested calls are not automatically compatible.'}
(p/'PARAMETER_SUMMARY.json').write_text(json.dumps(s,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(s,ensure_ascii=False))

