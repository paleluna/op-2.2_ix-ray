from pathlib import Path
import sys,re,json,csv,hashlib,collections
from collections import defaultdict,Counter
from tree_sitter import Parser,Language
import tree_sitter_lua as tsl,tree_sitter_cpp as tsc
ROOT=Path(sys.argv[1]).resolve(); ST=ROOT/'graphify-op22'; SRC=ST/'ixray-source'/'src'; LUA=ST/'op22-dev'/'gamedata'/'scripts'; OUT=Path(__file__).resolve().parent; OUT.mkdir(exist_ok=True)
L=Parser(Language(tsl.language())); C=Parser(Language(tsc.language()))
def walk(n):
 stack=[n]
 while stack:
  a=stack.pop();yield a;stack.extend(reversed(a.named_children))
def txt(n,b):return b[n.start_byte:n.end_byte].decode('utf-8','replace') if n else ''
def rel(p):return p.relative_to(ROOT).as_posix()
def read(p):
 raw=p.read_bytes()
 for enc in ('utf-8-sig','cp1251','latin1'):
  try:return raw.decode(enc).encode('utf-8')
  except UnicodeError:pass
def fld(n,k):return n.child_by_field_name(k) if n else None
def flat(s):return ' '.join(s.split())
def args(n):return [a for a in n.named_children if a.type not in ('comment',)] if n else []
def literal(n,b):
 if not n:return ''
 s=txt(n,b)
 return s[1:-1] if n.type in ('string_literal','string') and len(s)>1 and s[0]==s[-1] and s[0] in "'\"" else ''
def csvout(name,rows,cols):
 with (OUT/name).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=cols,extrasaction='ignore');w.writeheader();w.writerows(rows)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
# Read historical export help as secondary evidence, never actual target-build truth.
helpfile=ST/'project-docs'/'lua_help.script.txt'
help_idx=defaultdict(list);oldclasses=set();klass='';hrows=[]
for i,line in enumerate(helpfile.read_text(encoding='utf-8',errors='replace').splitlines(),1):
 m=re.match(r'\s*C\+\+ class\s+([^\s:{]+)',line)
 if m:klass=m[1];oldclasses.add(klass)
 if re.match(r'\s*};',line):klass=''
 m=re.match(r'\s*function\s+([A-Za-z_]\w*)\s*\((.*)\)\s*;',line)
 if m:
  row={'lua_name':m[1],'owner':klass or '(global)','parameters':m[2],'line':i,'evidence':'historical help, not current OP2.2a registration proof'};help_idx[m[1]].append(row);hrows.append(row)
# Build C++ literal export inventory via AST calls. Include all likely registration units, not only filenames.
cppfiles=sorted(p for p in SRC.rglob('*') if p.is_file() and p.suffix.lower() in {'.cpp','.cxx','.cc','.h','.hpp','.inl'} and '3rd-party' not in p.parts and 'Assets' not in p.parts)
bindings=[];classrows=[];cpp_to_lua=defaultdict(set);cpp_trees=[];cpp_errors=[];source_versions=[]
verpat=re.compile(r'(?i)\b(?:XRCL_CURRENT_VERSION|AI_MAP_VERSION|SPAWN_VERSION|OGF_VERSION|GAME_GRAPH_VERSION|LEVEL_VERSION|XRAY_CURRENT_VERSION|OGF_HEADER|XRAI_CURRENT_VERSION|XRGAME_CURRENT_VERSION|CROSS_TABLE_VERSION|LEVEL_GRAPH_VERSION|DETAIL_VERSION|THM_VERSION|DDS_MAGIC|LEVEL_CHUNK_VERSION|LTX_VERSION|SAVE_VERSION|MOTION_VERSION)\b')
regpat=re.compile(rb'\b(?:def|property|def_readonly|def_readwrite|lua_register|luaL_register|lua_setglobal|luaL_setfuncs)\s*\(|\bclass_\s*<')
def cname(s):return s.strip().split(',')[0].strip()
def class_template(n,b):
 raw=txt(n,b)
 m=re.match(r'(?:luabind::)?class_\s*<(.+)>$',raw,re.S)
 return cname(flat(m[1])) if m else ''
for p in cppfiles:
 b=read(p)
 for i,line in enumerate(b.decode('utf-8','replace').splitlines(),1):
  if verpat.search(line) and len(line)<500:source_versions.append({'file':rel(p),'line':i,'text':flat(line)})
 if not regpat.search(b):continue
 if not any(x in b for x in [b'luabind',b'script_register',b'lua_State',b'lua_register',b'luaL_register',b'lua_setglobal']):continue
 tree=C.parse(b);nodes=list(walk(tree.root_node));cpp_trees.append((p,b,tree))
 if tree.root_node.has_error:cpp_errors.append(rel(p))
 for n in nodes:
  if n.type=='call_expression':
   fun=fld(n,'function');a=args(fld(n,'arguments'));cl=class_template(fun,b)
   if cl and a and literal(a[0],b):lua=literal(a[0],b);cpp_to_lua[cl].add(lua);classrows.append({'cpp_class':cl,'lua_class':lua,'file':rel(p),'line':n.start_point.row+1,'kind':'class_ constructor'})
  elif n.type=='declaration':
   cl=class_template(fld(n,'type'),b);d=fld(n,'declarator')
   if cl and d and d.type=='init_declarator':
    a=args(fld(d,'value'))
    if a and literal(a[0],b):lua=literal(a[0],b);cpp_to_lua[cl].add(lua);classrows.append({'cpp_class':cl,'lua_class':lua,'file':rel(p),'line':n.start_point.row+1,'kind':'class_ named instance'})
print('CPP candidate files',len(cpp_trees),'classes',len(classrows),flush=True)
regnames={'def','property','def_readonly','def_readwrite','lua_register','lua_setglobal','luaL_register','luaL_setfuncs'}
def func_short(n,b):
 if not n:return ''
 if n.type=='field_expression':return txt(fld(n,'field'),b)
 if n.type=='qualified_identifier':return txt(fld(n,'name'),b)
 return txt(n,b)
def module_owner(n,b):
 a=n.parent
 while a:
  if a.type=='subscript_expression':
   base=fld(a,'argument');f=fld(base,'function')
   if base and base.type=='call_expression' and func_short(f,b)=='module':
    aa=args(fld(base,'arguments'));return literal(aa[1],b) if len(aa)>1 else '(global)'
  a=a.parent
 return ''
for p,b,tree in cpp_trees:
 ns=list(walk(tree.root_node));varclasses={}
 for n in ns:
  if n.type in ('declaration','parameter_declaration'):
   cl=class_template(fld(n,'type'),b);d=fld(n,'declarator')
   if cl and d:
    names=[txt(x,b) for x in walk(d) if x.type=='identifier']
    if names:varclasses[names[0]]=cl
 def receiver(n):
  if not n:return ('','')
  if n.type=='call_expression':
   f=fld(n,'function');a=args(fld(n,'arguments'));cl=class_template(f,b)
   if cl:return (literal(a[0],b) if a else '',cl)
   if f and f.type=='field_expression':return receiver(fld(f,'argument'))
  if n.type=='subscript_expression':return receiver(fld(n,'argument'))
  if n.type=='identifier':
   cl=varclasses.get(txt(n,b),'');owners=cpp_to_lua.get(cl,set());return (next(iter(owners)) if len(owners)==1 else '',cl)
  return ('','')
 for n in ns:
  if n.type!='call_expression':continue
  fun=fld(n,'function');short=func_short(fun,b);a=args(fld(n,'arguments'))
  if short not in regnames or not a:continue
  name=literal(a[0],b);offset=1
  if short in ('lua_register','lua_setglobal','luaL_register'):
   name=literal(a[1],b) if len(a)>1 else '';offset=2
  if not name or not re.fullmatch(r'[A-Za-z_]\w*|__[a-z_]+',name):continue
  owner=cl='';mode=''
  if fun.type=='field_expression':owner,cl=receiver(fld(fun,'argument'));mode='class-chain' if owner else 'unresolved-receiver'
  else: owner=module_owner(n,b);mode='module' if owner else 'unresolved-global'
  target=flat(txt(a[offset],b)) if len(a)>offset else ''
  ptrs=re.findall(r'&\s*([A-Za-z_]\w*(?:::[A-Za-z_]\w*)*)',target);target_name=ptrs[-1] if ptrs else ''
  if not target_name:
   ptr=re.search(r'\)\s*\(\s*([A-Za-z_]\w*(?:::[A-Za-z_]\w*)*)\s*\)\s*$',target)
   if ptr:target_name=ptr[1]
  if not owner and target_name and '::' in target_name:
   cp=target_name.rsplit('::',1)[0];owners=cpp_to_lua.get(cp,set())
   if len(owners)==1:owner=next(iter(owners));cl=cp;mode='pointer-class-inferred'
  if not owner:
   lam=re.search(r'\[.*?\]\s*\(\s*(\w+)\s*\*\s*(?:self|self_)\b',target)
   if lam and len(cpp_to_lua.get(lam[1],set()))==1:owner=next(iter(cpp_to_lua[lam[1]]));cl=lam[1];mode='lambda explicit self type'
  if not owner and cl and len(cpp_to_lua[cl])==1:owner=next(iter(cpp_to_lua[cl]));mode='instance-class'
  if short=='lua_register':owner='(global)';mode='C API lua_register'
  if short=='lua_setglobal':owner='(global)';mode='C API lua_setglobal, target stack value unknown'
  bindings.append({'lua_name':name,'owner':owner,'cpp_class':cl,'kind':short,'target':target[:450],'cpp_target':target_name,'file':rel(p),'line':(fld(fun,'field') or fun).start_point.row+1,'owner_evidence':mode,'arity':'','signature_evidence':''})
# Recover visible luabind literals in parser-error regions. Keep lexical fallback explicitly labelled.
existing={(x['file'],x['line'],x['lua_name']) for x in bindings}
lex_count=0
for p,b,tree in cpp_trees:
 text=b.decode('utf-8','replace')
 # Mask comments without moving line numbers; preserve string literals and ignore comment tokens inside them.
 toks=re.compile(r'//[^\n]*|/\*[\s\S]*?\*/|"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'')
 text=toks.sub(lambda m: ''.join('\n' if c=='\n' else ' ' for c in m[0]) if m[0].startswith(('//','/*')) else m[0],text)
 for m in re.finditer(r'(?<![\w])(?P<kind>def|property|def_readonly|def_readwrite)\s*\(\s*"(?P<name>[A-Za-z_]\w*)"\s*,',text):
  name=m['name'];line=text.count('\n',0,m.start())+1
  if (rel(p),line,name) in existing:continue
  # Read only second argument: balanced parentheses, brackets and braces.
  start=m.end();end=start;depth=0;quote='';esc=False
  for i in range(start,min(len(text),start+1600)):
   ch=text[i]
   if quote:
    if esc:esc=False
    elif ch=='\\':esc=True
    elif ch==quote:quote=''
    continue
   if ch in ('"',"'"):quote=ch;continue
   if ch in '([{':depth+=1
   elif ch in ')]}':
    if depth==0:break
    depth-=1
   elif ch==',' and depth==0:break
   end=i+1
  target=flat(text[start:end]);ptrs=re.findall(r'&\s*([A-Za-z_]\w*(?:::[A-Za-z_]\w*)*)',target);target_name=ptrs[-1] if ptrs else ''
  if not target_name:
   # Cast with parenthesized function target, e.g. (Type(*)(...))(alife_object)
   ptr=re.search(r'\)\s*\(\s*([A-Za-z_]\w*(?:::[A-Za-z_]\w*)*)\s*\)\s*$',target)
   if ptr:target_name=ptr[1]
  cp=target_name.rsplit('::',1)[0] if '::' in target_name else '';owners=cpp_to_lua.get(cp,set());owner=next(iter(owners)) if len(owners)==1 else ''
  if not owner:
   lam=re.search(r'\[.*?\]\s*\(\s*(\w+)\s*\*\s*(?:self|self_)\b',target)
   if lam and len(cpp_to_lua.get(lam[1],set()))==1:cp=lam[1];owner=next(iter(cpp_to_lua[cp]))
  bindings.append({'lua_name':name,'owner':owner,'cpp_class':cp,'kind':m['kind'],'target':target[:450],'cpp_target':target_name,'file':rel(p),'line':line,'owner_evidence':'lexical fallback, pointer-class inferred' if owner else 'lexical fallback, owner unknown','arity':'','signature_evidence':''});lex_count+=1
print('AST + lexical binding records',len(bindings),'fallback',lex_count,'unique',len({x['lua_name'] for x in bindings}),flush=True)
# Resolve C++ signatures from explicit pointer casts and exact declarations in registration units + same basename headers.
# Never infer argument mismatch from name alone. Explicit cast with class pointer counts excludes implicit self.
def splitparams(s):
 if not s.strip() or s.strip()=='void':return []
 out=[];st=0;deep=0
 for i,ch in enumerate(s):
  if ch in '<([{':deep+=1
  elif ch in '>)]}':deep=max(0,deep-1)
  elif ch==',' and deep==0:out.append(s[st:i].strip());st=i+1
 out.append(s[st:].strip());return out
targetshorts={r['cpp_target'].split('::')[-1] for r in bindings if r['cpp_target']}
sig_index=defaultdict(set);sig_location=defaultdict(set)
# Parse declaration/definition nodes in binding source files and relevant nearby headers/implementation files.
scanned_paths=set()
for p,b,tree in cpp_trees:
 scanned_paths.add(p)
 for n in walk(tree.root_node):
  if n.type!='function_declarator':continue
  dn=fld(n,'declarator');pars=fld(n,'parameters')
  if not dn or not pars:continue
  name=txt(dn,b);leaf=name.split('::')[-1].strip()
  if leaf not in targetshorts:continue
  paramtxt=txt(pars,b)[1:-1];params=splitparams(paramtxt)
  key=leaf;sig_index[key].add(tuple(params));sig_location[(key,tuple(params))].add(f'{rel(p)}:{n.start_point.row+1}')
for r in bindings:
 t=r['target'];m=re.search(r'\(\s*(?:[^()]*)\(\s*(?:[A-Za-z_]\w*::)?\*\s*\)\s*\((.*?)\)\s*(?:const)?\s*\)\s*(?:\(\s*&|&|\(\s*[A-Za-z_])',t)
 if m:
  ps=splitparams(m[1]); ar=len(ps)
  if r['owner'] not in ('','(global)') and not re.search(r'::\s*\*',t) and ps and r['cpp_class'] and re.search(r'\b'+re.escape(r['cpp_class'])+r'\b',ps[0]):ar-=1
  r['arity']=str(ar);r['signature_evidence']='explicit pointer cast';continue
 lam=re.search(r'\[.*?\]\s*\((.*?)\)\s*(?:mutable\s*)?(?:->[^{}]+)?\{',t)
 if lam:
  ps=splitparams(lam[1]);ar=len(ps)
  if r['owner'] not in ('','(global)') and ps and re.search(r'\bself_?\b',ps[0]):ar-=1
  r['arity']=str(ar);r['signature_evidence']='explicit lambda parameters';continue
 short=r['cpp_target'].split('::')[-1];xs=sig_index.get(short,set())
 if len(xs)==1:
  ps=next(iter(xs));r['arity']=str(len(ps));r['signature_evidence']='unique declaration by short name in registration units; self/wrapper may need adjustment'
binding_idx=defaultdict(list)
for r in bindings:binding_idx[r['lua_name']].append(r)
# Original OP binary string xrefs. These are evidence of literal use, not registration.
BIN=Path(sys.argv[2]).resolve();binary_idx=defaultdict(list)
with (BIN/'OP22_BINARY_API_BRIDGE.csv').open(encoding='utf-8-sig',newline='') as f:
 for r in csv.DictReader(f):binary_idx[r['api_candidate']].append(r)
hist={}
with (ROOT/'graphify-out'/'OP22_API_TRIAGE.csv').open(encoding='utf-8-sig',newline='') as f:
 for r in csv.DictReader(f):hist[r['name']]=r
# Lua AST: exact sites; inventory definitions (qualified module, method, local names) before comparisons.
scripts=sorted(p for p in LUA.rglob('*') if p.is_file() and p.suffix.lower() in ('.script','.lua'))
lua_trees=[];module_defs=defaultdict(set);all_defs=defaultdict(set);file_defs=defaultdict(set);parse_errors=[];module_names={p.stem for p in scripts}
def lua_name(n,b):
 if not n:return ('','','')
 if n.type=='identifier':return ('global_or_local','',txt(n,b))
 if n.type=='dot_index_expression':return ('dot',txt(fld(n,'table'),b),txt(fld(n,'field'),b))
 if n.type=='method_index_expression':return ('colon',txt(fld(n,'table'),b),txt(fld(n,'method'),b))
 return ('dynamic','',txt(n,b))
for p in scripts:
 b=read(p);t=L.parse(b);lua_trees.append((p,b,t));r=rel(p)
 if t.root_node.has_error:parse_errors.append(r)
 for n in walk(t.root_node):
  if n.type=='function_declaration':
   k,owner,name=lua_name(fld(n,'name'),b)
   if name:
    file_defs[r].add(name);all_defs[name].add(r);module_defs[p.stem].add(name)
    if owner:module_defs[owner].add(name)
  elif n.type=='assignment_statement':
   nl=fld(n,'variable_list') or next((x for x in n.named_children if x.type=='variable_list'),None);el=next((x for x in n.named_children if x.type=='expression_list'),None)
   if nl and el:
    for left,right in zip(nl.named_children,el.named_children):
     if right.type=='function_definition':
      k,owner,name=lua_name(left,b);file_defs[r].add(name);all_defs[name].add(r);module_defs[p.stem].add(name)
      if owner:module_defs[owner].add(name)
stdlib=set('assert collectgarbage dofile error getfenv getmetatable ipairs load loadfile loadstring next pairs pcall print rawequal rawget rawset require select setfenv setmetatable tonumber tostring type unpack xpcall module newproxy gcinfo'.split())
stdlibmods={'string','table','math','coroutine','os','io','debug','package','bit','bit32'}
known_classes={x['lua_class'] for x in classrows}|oldclasses
# Conservative receiver inference from explicit known constructors and select verified familiar factory APIs.
factory={'alife':'alife_simulator','level.object_by_id':'game_object','level.get_actor':'game_object','db.actor':'game_object','vector':'vector','ini_file':'ini_file','system_ini':'ini_file','game_ini':'ini_file','device':'render_device','sound_object':'sound_object','packet':'net_packet','net_packet':'net_packet','get_hud':'CUIGameCustom'}
def receiver_type(s,vars):
 s=flat(s)
 if s in vars and len(vars[s])==1:return next(iter(vars[s]))
 if s in factory:return factory[s]
 if re.match(r'^alife\s*\(\s*\)\s*:\s*(create|object|story_object)\s*\(',s):return 'cse_abstract (derived object)'
 base=re.fullmatch(r'([\w.]+)\s*\([^()]*(?:\([^()]*\)[^()]*)*\)',s)
 if base:
  key=base[1]
  if key in factory:return factory[key]
  if key in known_classes:return key
 if s=='db.actor':return 'game_object'
 return ''
callrows=[];classes=Counter();namecalls=Counter();files_with_calls=set()
argkind={'string':'string','number':'number','true':'boolean','false':'boolean','nil':'nil','table_constructor':'table','function_definition':'function','vararg_expression':'vararg'}
for p,b,t in lua_trees:
 r=rel(p);ns=list(walk(t.root_node));vars=defaultdict(set)
 for n in ns:
  if n.type!='assignment_statement':continue
  a=next((x for x in n.named_children if x.type=='variable_list'),None);v=next((x for x in n.named_children if x.type=='expression_list'),None)
  if not a or not v:continue
  for x,y in zip(a.named_children,v.named_children):
   if x.type!='identifier':continue
   inferred=receiver_type(txt(y,b),vars)
   if inferred:vars[txt(x,b)].add(inferred)
 for n in ns:
  if n.type!='function_call':continue
  k,owner,name=lua_name(fld(n,'name'),b)
  av=args(fld(n,'arguments'));arity=len(av);types=';'.join(argkind.get(a.type,'expression') for a in av)
  receiver=receiver_type(owner,vars);bs=binding_idx.get(name,[]);hs=help_idx.get(name,[]);is_hist=name in hist;op=bool(binary_idx.get(name));status='unresolved';why=''
  if k=='dynamic':status='dynamic_call';why='indirect call; no static target'
  elif k=='global_or_local' and name in stdlib:status='lua_standard';why='Lua 5.1 standard function'
  elif k=='dot' and owner in stdlibmods:status='lua_standard';why='Lua standard library namespace'
  elif (k=='global_or_local' and name in file_defs[r]) or (owner in module_defs and name in module_defs[owner]):status='lua_definition';why='definition found in project, scope may require review'
  elif k=='global_or_local' and name in known_classes:status='class_constructor';why='constructor name in IX-Ray or historical help; class provenance checked separately'
  elif bs:
   exact=[x for x in bs if (receiver and x['owner']==receiver) or (k=='dot' and x['owner']==owner) or (k=='global_or_local' and x['owner']=='(global)')]
   if exact:
    status='ixray_export_owner_match';why='literal registration and receiver/module match, runtime semantics unverified'
    cast=[x for x in exact if x['signature_evidence'] in ('explicit pointer cast','explicit lambda parameters') and x['arity']!='']
    effective_arity=arity-1 if k=='dot' and av and txt(av[0],b)=='self' and owner in known_classes else arity
    if len(cast)==len(exact) and all(int(x['arity'])!=effective_arity for x in cast) and not any(a.type in ('vararg_expression','function_call') for a in av):
     status='arity_candidate';why='all matched explicit arities differ; wrapper/self/defaults still require validation'
   else:status='ixray_name_only';why='literal IX-Ray name found; receiver/overload unresolved'
  elif name in all_defs:status='lua_name_only';why='Lua definition elsewhere; receiver/scope unresolved'
  elif is_hist or op or hs:status='engine_gap_candidate';why='historical scan/help or OP binary string anchor, no literal IX-Ray registration found'
  elif k=='colon' and receiver:status='engine_unresolved_receiver';why='inferred engine receiver, no exact registration'
  else:status='unresolved';why='no decisive static evidence, may be Lua/engine/dynamic'
  row={'file':r,'line':n.start_point.row+1,'column':n.start_point.column+1,'call_kind':k,'receiver_expression':flat(owner)[:180],'receiver_type_hint':receiver,'lua_name':name[:220],'argument_count':arity,'argument_types':types,'status':status,'evidence':why,'ixray_binding_count':len(bs),'historical_help_count':len(hs),'op22_candidate_string_refs':len(binary_idx.get(name,[])),'prior_audit_candidate':is_hist}
  callrows.append(row);classes[status]+=1;namecalls[name]+=1;files_with_calls.add(r)
print('Lua files',len(scripts),'calls',len(callrows),'classes',dict(classes),flush=True)
cols=['file','line','column','call_kind','receiver_expression','receiver_type_hint','lua_name','argument_count','argument_types','status','evidence','ixray_binding_count','historical_help_count','op22_candidate_string_refs','prior_audit_candidate']
csvout('LUA_CALL_SITES.csv',callrows,cols)
csvout('IXRAY_EXPORTS.csv',bindings,['lua_name','owner','cpp_class','kind','target','cpp_target','file','line','owner_evidence','arity','signature_evidence'])
csvout('IXRAY_LUA_CLASSES.csv',classrows,['cpp_class','lua_class','file','line','kind'])
csvout('HISTORICAL_LUA_HELP.csv',hrows,['lua_name','owner','parameters','line','evidence'])
csvout('RESOURCE_VERSION_SOURCE.csv',source_versions,['file','line','text'])
gaps=defaultdict(list)
for a in callrows:
 if a['status'] in {'engine_gap_candidate','engine_unresolved_receiver','arity_candidate'} or a['prior_audit_candidate']:gaps[a['lua_name']].append(a)
triage=[]
for name,rows in gaps.items():
 h=hist.get(name,{});b=binding_idx.get(name,[]);o=binary_idx.get(name,[]);ss=Counter(x['status'] for x in rows)
 triage.append({'name':name,'calls':len(rows),'files':len({x['file'] for x in rows}),'prior_general_calls':h.get('general_calls',''),'status_counts':json.dumps(ss,ensure_ascii=False),'ixray_bindings':len(b),'ixray_owners':'; '.join(sorted({x['owner'] or '?' for x in b})),'ixray_sites':'; '.join(f"{x['file']}:{x['line']}" for x in b[:8]),'op22_binary_refs':len(o),'op22_refs':'; '.join(f"{x['module']}:{x['referencing_function_address']}" for x in o[:8]),'receiver_hints':'; '.join(sorted({x['receiver_type_hint'] for x in rows if x['receiver_type_hint']})),'argument_counts':'; '.join(str(x) for x in sorted({x['argument_count'] for x in rows})),'sample_sites':'; '.join(f"{x['file']}:{x['line']}" for x in rows[:8]),'priority':'P1' if name in {'set_ini_lua_string','add_shape','assign_story_id'} else ('P2' if len(rows)>=10 and not b else 'P3')})
triage.sort(key=lambda x:(x['priority'],-x['calls'],x['name']))
csvout('API_TRIAGE.csv',triage,['priority','name','calls','files','prior_general_calls','status_counts','ixray_bindings','ixray_owners','ixray_sites','op22_binary_refs','op22_refs','receiver_hints','argument_counts','sample_sites'])
summary={'lua_files':len(scripts),'files_with_calls':len(files_with_calls),'lua_parse_error_files':parse_errors,'lua_calls':len(callrows),'lua_status_counts':dict(classes),'distinct_call_names':len(namecalls),'cpp_source_files_considered':len(cppfiles),'cpp_registration_files_parsed':len(cpp_trees),'cpp_registration_files_with_parser_errors':cpp_errors,'literal_binding_records':len(bindings),'lexical_fallback_records':lex_count,'literal_binding_names':len(binding_idx),'binding_owned':sum(bool(x['owner']) for x in bindings),'binding_explicit_cast_arity_count':sum(x['signature_evidence']=='explicit pointer cast' for x in bindings),'lua_class_registrations':len(classrows),'historical_help_records':len(hrows),'historical_audit_names':len(hist),'triage_names':len(triage),'resource_version_source_rows':len(source_versions),'top_triage':triage[:12],'limitations':['No runtime presence or semantics proven. Lua dataflow is file-local conservative hints, not type checking; dynamic/inherited calls need review.','C++ AST may have errors around luabind DSL, conditional compilation and casts. Not every registration path follows literal def/property; missing means not found in scanned evidence.','Historical Lua Help dated 2010 is secondary, OP binary string xrefs are not proof of actual Lua binding.']}
(OUT/'AUDIT_SUMMARY.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in summary.items() if k not in ('top_triage','cpp_registration_files_with_parser_errors','lua_parse_error_files','limitations')},ensure_ascii=False),flush=True)

