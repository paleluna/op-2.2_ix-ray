from pathlib import Path
import csv,json,re,sys,collections
from collections import defaultdict,Counter
ROOT=Path(sys.argv[1]).resolve();BIN=Path(sys.argv[2]).resolve();OUT=Path(__file__).resolve().parent
def stream(path):
 if not path.exists():return
 for line in path.open(encoding='utf-8'):
  try:yield json.loads(line)
  except ValueError:pass
def save(name,rows,cols):
 with (OUT/name).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=cols,extrasaction='ignore');w.writeheader();w.writerows(rows)
with (OUT/'LUA_CALL_SITES.csv').open(encoding='utf-8-sig') as f:
 calls=list(csv.DictReader(f)); names={r['lua_name'] for r in calls}
rows=[];matches=[];coverage=Counter()
# Registration confidence: exact string in a luabind-containing function + call containing address-of local function pointer + prior direct FUN assignment.
clpat=re.compile(r'luabind::detail::class_base::class_base\([^;]*?,\s*"([A-Za-z_]\w*)"\s*\)',re.S)
modpat=re.compile(r'luabind::module_::module_\([^;]*?,\s*"([A-Za-z_]\w*)"\s*\)',re.S)
defpat=re.compile(r'(?P<wrapper>(?:FUN_[0-9a-f]+|[A-Za-z_][\w:]*)\s*)\([^;]*?,\s*"(?P<name>[A-Za-z_]\w*)"\s*,\s*&(?P<ptr>(?:local_|[a-z]Var)[0-9a-fA-F]+)\b',re.S)
# Use local bounded search (avoid matching across nested calls or arbitrarily long sections).
defpat=re.compile(r'(?P<wrapper>FUN_[0-9a-f]+|[A-Za-z_][\w:]*)\s*\([^,\n;]{1,140},\s*"(?P<name>[A-Za-z_]\w*)"\s*,\s*&(?P<ptr>(?:local_|[a-z]Var)[0-9a-fA-F]+)\b')
assignpat=re.compile(r'\b(?P<ptr>(?:local_|[a-z]Var)[0-9a-fA-F]+)\s*=\s*(?:\([^;\n]{0,80}\)\s*)?(?P<target>FUN_[0-9a-f]+|[A-Za-z_]\w*::[A-Za-z_]\w*)\s*;')
for d in sorted((BIN/'modules').iterdir()):
 if not d.is_dir():continue
 fp=d/'functions.jsonl';pc=d/'pseudocode.c';refs=d/'identifier_refs.jsonl'
 if not (fp.exists() and pc.exists() and refs.exists()):continue
 byfn=defaultdict(list)
 for r in stream(refs):
  if r['text'] not in names or not r.get('from_function'):continue
  byfn[r['from_function']].append(r);rows.append({'name':r['text'],'module':d.name,'referencing_function':r['from_function'],'reference_address':r.get('from_address',''),'string_address':r.get('string_address','')})
 fns={f['address']:f for f in stream(fp)}
 selected=sorted((fns[k] for k in byfn if k in fns and fns[k].get('line_start',0)),key=lambda x:x['line_start'])
 if not selected:continue
 coverage[d.name]=len(selected)
 def process(f,body):
  if 'luabind::' not in body:return
  actual={x['text'] for x in byfn[f['address']]}
  classes=set(clpat.findall(body));mods=set(modpat.findall(body))
  if len(classes)==1:owner=next(iter(classes));owner_evidence='unique class_base constructor in same registration function'
  elif len(classes)>1:owner='';owner_evidence='multiple class_base constructors; owner unresolved'
  elif len(mods)==1:owner=next(iter(mods));owner_evidence='unique module constructor in same function'
  else:owner='';owner_evidence='global or unresolved class/module'
  if not (classes or mods or 'luabind::module_::module_' in body or 'luabind::scope::scope' in body):return
  known={}
  events=[(m.start(),0,m) for m in assignpat.finditer(body)]+[(m.start(),1,m) for m in defpat.finditer(body)]
  for pos,kind,m in sorted(events,key=lambda e:(e[0],e[1])):
   if kind==0:known[m['ptr']]=m['target'];continue
   name=m['name'];target=known.get(m['ptr'],'')
   if name not in actual or not target:continue
   addr=target.removeprefix('FUN_') if target.startswith('FUN_') else ''
   t=fns.get(addr,{})
   matches.append({'name':name,'module':d.name,'owner':owner,'owner_evidence':owner_evidence,'registration_function':f['address'],'registration_line':f['line_start']+body.count('\n',0,pos),'wrapper':m['wrapper'],'implementation_symbol':target,'implementation_address':addr,'implementation_line':t.get('line_start',''),'implementation_end':t.get('line_end',''),'implementation_present':bool(t),'confidence':'registration pattern with preceding function-pointer assignment; verify inferred class/semantics'})
 with pc.open(encoding='utf-8',errors='replace') as inp:
  j=0;f=selected[0];buf=[]
  for i,line in enumerate(inp,1):
   if i<f['line_start']:continue
   if i<=f['line_end']:buf.append(line)
   if i==f['line_end']:
    process(f,''.join(buf));j+=1;buf=[]
    if j>=len(selected):break
    f=selected[j]
 print(d.name,'referencing functions',len(selected),'registration matches total',len(matches),flush=True)
save('OP22_BINARY_STRING_XREFS.csv',rows,['name','module','referencing_function','reference_address','string_address'])
save('OP22_BINARY_REGISTRATIONS.csv',matches,['name','module','owner','owner_evidence','registration_function','registration_line','wrapper','implementation_symbol','implementation_address','implementation_line','implementation_end','implementation_present','confidence'])
print(json.dumps({'literal_refs':len(rows),'literal_names':len({r['name'] for r in rows}),'binding_patterns':len(matches),'binding_names':len({r['name'] for r in matches}),'with_implementation_index':sum(r['implementation_present'] for r in matches),'selected_functions':dict(coverage)},ensure_ascii=False),flush=True)

