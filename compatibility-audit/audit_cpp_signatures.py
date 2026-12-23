from pathlib import Path
import csv,json,re,sys,collections
from tree_sitter import Parser,Language
import tree_sitter_cpp as cpp
ROOT=Path(sys.argv[1]).resolve();OUT=Path(__file__).resolve().parent;SRC=ROOT/'graphify-op22'/'ixray-source'/'src'
P=Parser(Language(cpp.language()))
with (OUT/'IXRAY_EXPORTS.csv').open(encoding='utf-8-sig',newline='') as f: regs=list(csv.DictReader(f))
targets={r['cpp_target'] for r in regs if r['cpp_target']};shorts={n.rsplit('::',1)[-1] for n in targets}
def txt(n,b):return b[n.start_byte:n.end_byte].decode('utf-8','replace') if n else ''
def field(n,key):return n.child_by_field_name(key) if n else None
def walk(n):
 stk=[n]
 while stk:
  a=stk.pop();yield a;stk.extend(reversed(a.named_children))
def rel(p):return p.relative_to(ROOT).as_posix()
def read(p):
 b=p.read_bytes()
 try:return b.decode('utf-8-sig').encode('utf-8')
 except UnicodeError:return b.decode('cp1251','replace').encode('utf-8')
# Efficient tokens candidate prefilter: actual function names appearing immediately before '('.
pre=re.compile(rb'\b(?:'+b'|'.join(re.escape(s.encode()) for s in sorted(shorts,key=len,reverse=True))+rb')\s*\(')
rows=[];files=0;bad=0;bytarget=collections.defaultdict(list)
roots={'xrGame','xrServerEntities','xrScripts','xrEngine','xrCore','xrUI','xrPhysics','xrSound','xrNetServer','xrServer','xrPlay'}
for d in sorted(SRC.iterdir()):
 if d.name not in roots or not d.is_dir():continue
 for f in d.rglob('*'):
  if not f.is_file() or f.suffix.lower() not in {'.cpp','.h','.hpp','.cxx','.cc','.inl'}:continue
  b=read(f)
  if not pre.search(b):continue
  files+=1;t=P.parse(b)
  if t.root_node.has_error:bad+=1
  for n in walk(t.root_node):
   if n.type!='function_declarator':continue
   dn=field(n,'declarator');ps=field(n,'parameters')
   if not dn or not ps:continue
   name=txt(dn,b);leaf=name.split('::')[-1].strip()
   if leaf not in shorts:continue
   scope=[];parent=n.parent
   while parent:
    if parent.type in ('class_specifier','struct_specifier','namespace_definition'):
     pp=field(parent,'name');v=txt(pp,b)
     if v:scope.append(v)
    parent=parent.parent
   qual=name if '::' in name else '::'.join(list(reversed(scope))+[name]) if scope else name
   # Compare exact qualified target, or namespace suffix when actual definition qualified only locally.
   poss=[x for x in targets if x==qual or ('::' in x and qual.endswith('::'+x))]
   if not poss and name==leaf and not scope and leaf in targets:poss=[leaf]
   if not poss:continue
   params=[{'declaration':' '.join(txt(z,b).split()),'type':' '.join(txt(field(z,'type'),b).split()),'has_default':z.type=='optional_parameter_declaration'} for z in ps.named_children if z.type in ('parameter_declaration','optional_parameter_declaration','variadic_parameter_declaration')]
   # Parent node must be declaration or definition, not cast/expression. Check nearest declaration context.
   pn=n.parent
   while pn and pn.type in ('pointer_declarator','reference_declarator','qualified_identifier','attributed_declarator','function_declarator','init_declarator'):pn=pn.parent
   if not pn or pn.type not in ('declaration','field_declaration','function_definition','template_declaration'):continue
   for x in poss:
    row={'target':x,'qualified':qual,'file':rel(f),'line':n.start_point.row+1,'parameters':json.dumps(params,ensure_ascii=False),'arity':len(params),'kind':pn.type};rows.append(row);bytarget[x].append(row)
 print(d.name,files,len(rows),flush=True)
cols=['target','qualified','file','line','parameters','arity','kind']
with (OUT/'IXRAY_CPP_SIGNATURES.csv').open('w',encoding='utf-8-sig',newline='') as f:w=csv.DictWriter(f,fieldnames=cols);w.writeheader();w.writerows(rows)
s={'target_names':len(targets),'parsed_files':files,'files_with_parser_errors':bad,'signature_rows':len(rows),'resolved_targets':len(bytarget),'unresolved_targets':len(targets)-len(bytarget)}
(OUT/'CPP_SIGNATURE_SUMMARY.json').write_text(json.dumps(s,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(s),flush=True)

