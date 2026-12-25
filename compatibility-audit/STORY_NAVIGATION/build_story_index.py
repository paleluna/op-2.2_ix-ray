from __future__ import annotations
"""Static OP-2.2 plot index. Reads authorized DEV gamedata, never executes game/Lua."""
import collections as C,hashlib as H,html,json,pathlib,re,bisect
R=pathlib.Path(__file__).resolve().parents[2];O=pathlib.Path(__file__).resolve().parent
D=pathlib.Path('C:/project/\u041e\u041f-2.2. dev/gamedata')
N={};E=[];EH=set();S={};ERR=[];DY=[];ACTIVE={}
def dump(n,v):(O/n).write_text(json.dumps(v,ensure_ascii=False,separators=(',',':')),encoding='utf-8')
def rel(p):return p.relative_to(D).as_posix()
def read(p,role):
 b=p.read_bytes()
 for enc in ('utf-8-sig','cp1251','latin1'):
  try:s=b.decode(enc);break
  except UnicodeError:pass
 k=rel(p);d=S.setdefault(k,{'sha256':H.sha256(b).hexdigest(),'bytes':len(b),'encoding':enc,'lines':s.count('\n')+1,'roles':[]})
 if role not in d['roles']:d['roles'].append(role)
 return s
aliases=dict(esc='l01_escape',cor='l01_escape',cordon='l01_escape',escape='l01_escape',kordon='l01_escape',gar='l02_garbage',garbage='l02_garbage',agr='l03_agroprom',agroprom='l03_agroprom',agru='l03u_agr_underground',val='l04_darkvalley',darkvalley='l04_darkvalley',dar='l04u_labx18',bar='l05_bar',ros='l06_rostok',rostok='l06_rostok',yan='l08_yantar',yantar='l08_yantar',sci='l08u_brainlab',mil='l07_military',military='l07_military',rad='l10_radar',radar='l10_radar',sar='l12u_sarcofag',sarcofag='l12u_sarcofag',aes='l12_stancia',aes2='l12_stancia_2',pri='l11_pripyat',pesh='peshera',peshera='peshera',shaxter='peshera',miner='peshera',atp='atp',aver='aver',jupiter='jupiter',jup='jupiter',zat='zaton',marsh='marsh',swa='marsh',limansk='limansk',lim='limansk',red_forest='red_forest',rosf='red_forest',dead_city='dead_city',cit='dead_city',ds='darkscape',darkscape='darkscape',dshor='dshor',hos='hospital',generators='generators',gen='generators',pripyat='pripyat',predbannik='predbannik',forest='forest',lost_village='lost_village',lostvalley='lostvalley',labx5='labx5',labx8='labx8',kat='kat',perimetr='perimetr',out='out',kur='kur',avp='avp',rst='rst',damned='damned',pol='pol',mon='mon',forg='forg',prm='prm',jund='jund',d_6='d_6')
locpat=re.compile(r'(?<![a-z0-9])('+'|'.join(sorted(aliases,key=len,reverse=True))+r')(?=[_/ .]|$)',re.I)
def loc(path,key):
 parts=path.lower().split('/')
 if parts[:2]==['configs','scripts'] and len(parts)>3 and parts[2] in aliases:return aliases[parts[2]]
 m=locpat.search((key+' '+path).lower());return aliases[m.group(1).lower()] if m else None
def nd(t,k,p=None,l=None,**kw):
 k=str(k).strip()
 if not k:return None
 ident=t+':'+k;x=N.setdefault(ident,{'id':ident,'kind':t,'key':k,'definitions':[]})
 if p:
  a=[p,l]
  if a not in x['definitions']:x['definitions'].append(a)
  if t not in ('logic_file','script','config_section'):x.setdefault('location_hint',loc(p,k))
 for a,b in kw.items():
  if b is not None:
   if a not in x:x[a]=b
   elif x[a]!=b and a!='location_hint':x.setdefault('variants',{}).setdefault(a,[]);x['variants'][a].append(b) if b not in x['variants'][a] else None
 return ident
def edge(a,b,k,p,l,detail='',evidence='literal'):
 if not a or not b:return
 detail=str(detail).strip()[:250];key=(a,b,k,p,l,detail,evidence)
 if key in EH:return
 EH.add(key);e=[a,b,k,p,l]
 if detail or evidence!='literal':e.extend((detail,evidence))
 E.append(e)
def err(p,l,k,v):ERR.append([p,l,k,str(v)[:180]])
def mask(s):return re.sub(r'<!--.*?(?:-->|$)',lambda m:re.sub(r'[^\r\n]',' ',m.group()),s,flags=re.S)
class X:
 def __init__(self,t,a,l):self.t=t;self.a=a;self.l=l;self.c=[];self.ch=[]
 def text(self):return html.unescape(''.join(self.ch)).strip()
 def each(self,t):return [z for z in self.c if z.t==t]
def xml(s,p):
 s=mask(s);ends=[m.start() for m in re.finditer('\n',s)];root=X('_',{},1);st=[root];at=0
 pat=r'<!\[CDATA\[.*?\]\]>|<\?[^>]*\?>|<![^>]*>|</?[A-Za-z_][\w:.-]*(?:[^"\'<>]|"[^"]*"|\'[^\']*\')*>'
 for m in re.finditer(pat,s,re.S):
  st[-1].ch.append(s[at:m.start()]);at=m.end();raw=m.group();l=bisect.bisect_left(ends,m.start())+1
  if raw.startswith('<![CDATA['):st[-1].ch.append(raw[9:-3]);continue
  if raw.startswith(('<?','<!')):continue
  t=re.match(r'</?([\w:.-]+)',raw).group(1).lower()
  if raw.startswith('</'):
   if st[-1].t==t:st.pop()
   else:
    j=next((k for k in range(len(st)-1,0,-1) if st[k].t==t),None);err(p,l,'xml_nesting_recovery',t)
    if j is not None:st=st[:j]
   continue
  a={k.lower():html.unescape(v[1:-1]) for k,v in re.findall(r'([\w:.-]+)\s*=\s*("[^"]*"|\'[^\']*\')',raw,re.S)}
  x=X(t,a,l);st[-1].c.append(x)
  if not raw.rstrip().endswith('/>'):st.append(x)
 if len(st)>1:err(p,st[-1].l,'xml_unclosed',st[-1].t)
 return root
def walk(x):
 for c in x.c:yield c;yield from walk(c)
def setting(s,a,b):
 m=re.search(r'(?mi)^\s*\['+a+r'\][^\n]*\n(.*?)(?=^\s*\[|\Z)',s,re.S|re.M)
 if not m:return []
 q=re.search(r'(?mi)^\s*'+b+r'\s*=\s*([^;\r\n]+)',m.group(1));return [x.strip() for x in q.group(1).split(',') if x.strip()] if q else []
def select():
 f=D/'configs/system.ltx';s=read(f,'active_registration')
 def inc(p,k,stack):
  if p in stack:return
  q=rel(p);ACTIVE.setdefault(q,set()).add(k);s=read(p,'registered_xml:'+k)
  for m in re.finditer(r'(?mi)^[ \t]*#include[ \t]+"([^"\r\n]+)"',mask(s)):
   n=m.group(1).replace('\\','/');a=D/'configs'/n;b=p.parent/n
   if a.is_file() or b.is_file():inc(a if a.is_file() else b,k,stack|{p})
   else:err(q,s.count('\n',0,m.start())+1,'missing_xml_include',n)
 for a,b,k in [('dialogs','files','dialog'),('profiles','specific_characters_files','profile'),('profiles','files','npc_profile'),('info_portions','files','info'),('game_tasks','files','task'),('encyclopedia','files','article')]:
  for n in setting(s,a,b):
   p=D/'configs/gameplay'/(n+'.xml' if not n.lower().endswith('.xml') else n)
   if p.is_file():inc(p,k,set())
   else:err(rel(f),1,'missing_xml_registration',n)
def xevents(ctx,x,p):
 typ={'has_info':('info','requires_flag'),'dont_has_info':('info','requires_absent_flag'),'give_info':('info','gives_flag'),'disable_info':('info','removes_flag'),'precondition':('callback','precondition'),'action':('callback','action'),'init_func':('callback','dynamic_dialog_init'),'function_complete':('callback','completion_condition'),'function_fail':('callback','fail_condition'),'infoportion_complete':('info','completion_condition'),'infoportion_fail':('info','fail_condition'),'infoportion_set_complete':('info','gives_on_completion'),'infoportion_set_fail':('info','gives_on_failure'),'task':('task','starts_task'),'article':('article','grants_article'),'object_story_id':('story_id','target_story_id'),'start_dialog':('dialog','starts_dialog'),'actor_dialog':('dialog','offers_dialog'),'actor_dialogs':('dialog','offers_dialog'),'specific_character':('profile','selects_profile')}
 for c in x.c:
  v=c.text();t=c.t
  if not v:continue
  if t in typ:
   k,r=typ[t];edge(ctx,nd(k,v),r,p,c.l)
  elif t in ('text','title','name','description','short_description') and re.fullmatch(r'[\w.:-]+',v):edge(ctx,nd('text_key',v),t+'_key',p,c.l)
  elif t in ('community','class','rank','reputation','map_location_type','icon','priority','time','objective_type'):N[ctx].setdefault('fields',{})[t]=v[:110]
def parse_registered():
 for p,kinds in sorted(ACTIVE.items()):
  for x in walk(xml(read(D/p,'active_xml'),p)):
   v=x.a.get('id');k={'dialog':'dialog','info_portion':'info','specific_character':'profile','character':'npc_profile','game_task':'task','article':'article'}.get(x.t)
   if not v or not k or k not in kinds:continue
   ctx=nd(k,v,p,x.l,attrs=x.a);xevents(ctx,x,p)
   if k=='dialog':
    for pl in x.each('phrase_list'):
     for ph in pl.each('phrase'):
      pid=ph.a.get('id')
      if pid is None:err(p,ph.l,'phrase_without_id',v);continue
      q=nd('phrase',v+'#'+pid,p,ph.l);edge(ctx,q,'has_phrase',p,ph.l);xevents(q,ph,p)
      for nx in ph.each('next'):edge(q,nd('phrase',v+'#'+nx.text()),'next_phrase',p,nx.l)
   elif k=='task':
    for j,obj in enumerate(x.each('objective')):
     q=nd('objective',v+'#'+str(j),p,obj.l);edge(ctx,q,'has_objective',p,obj.l);xevents(q,obj,p)
def ltx_clean(s):
 q=None;esc=False
 for i,c in enumerate(s):
  if esc:esc=False;continue
  if c=='\\' and q:esc=True;continue
  if c in ('"',"'"):
   if q==c:q=None
   elif not q:q=c
  elif c==';' and not q:return s[:i]
 return s
def rows(s):
 sec=None
 for l,raw in enumerate(s.splitlines(),1):
  t=ltx_clean(raw).strip();m=re.match(r'^\[([^\]]+)\]\s*(?::\s*(.*))?$',t)
  if m:sec=m.group(1);yield 'section',sec,m.group(2) or '',l;continue
  if not sec or not t:continue
  if '=' in t:
   k,v=t.split('=',1);yield 'field',k.strip(),v.strip(),l
  else:yield 'bare',t,'',l
def cond(ctx,v,p,l):
 for b in re.finditer(r'\{([^}]*)\}|%([^%]*)%',v):
  yes=b.group(1) is not None;t=b.group(1) if yes else b.group(2)
  for m in re.finditer(r'([+-])\s*([A-Za-z_][\w.:-]*)',t):
   edge(ctx,nd('info',m.group(2)),('requires_flag' if m.group(1)=='+' else 'requires_absent_flag') if yes else ('gives_flag' if m.group(1)=='+' else 'removes_flag'),p,l,'condition clause' if yes else 'effect clause')
  for m in re.finditer(r'([=!])\s*([A-Za-z_][\w.]*)\s*(\([^)]{0,180}\))?',t):
   edge(ctx,nd('callback',m.group(2)),('condition_callback' if m.group(1)=='=' else 'negated_callback') if yes else 'effect_callback',p,l,m.group(3) or '')
def parse_ltx():
 for f in sorted((D/'configs').rglob('*.ltx')):
  p=rel(f);logic=f.is_relative_to(D/'configs/scripts');s=read(f,'logic_ltx' if logic else 'section_and_location_registry');rr=list(rows(s));known={k for t,k,v,l in rr if t=='section'};ctx=None;sec=None
  for t,k,v,l in rr:
   if t=='section':
    sec=k;ctx=nd('logic',p+'#'+k,p,l) if logic else nd('level_section' if p.endswith('game_levels.ltx') else 'config_section',k,p,l)
    if logic:
     edge(nd('logic_file',p.removeprefix('configs/'),p,1),ctx,'contains_logic',p,l)
     if v:
      for b in v.split(','):edge(ctx,nd('logic',p+'#'+b.strip()),'inherits_scheme',p,l)
    continue
   if t!='field' or not ctx:continue
   if logic:
    if k=='active':
     cond(ctx,v,p,l)
     for b in re.finditer(r'(?:^|[},])\s*([A-Za-z_][\w@.-]+)',v):
      if b.group(1)!='nil':edge(ctx,nd('logic',p+'#'+b.group(1)),'initial_active',p,l)
    elif k=='cfg':edge(ctx,nd('logic_file',v.replace('\\','/')),'includes_logic',p,l)
    elif k.startswith(('on_','meet','combat_ignore','danger','combat','suitable','info','respawn','spawn','cond','use')):
     q=nd('logic_event',p+'#'+sec+':'+k+'@'+str(l),p,l,event_key=k,branch_count=len(re.findall(r'\{',v)) or 1)
     edge(ctx,q,'has_event',p,l);cond(q,v,p,l)
     plain=re.sub(r'\{[^}]*\}|%[^%]*%',' ',v)
     for a in re.findall(r'(?<![\w.])([A-Za-z_][\w@.-]*)(?![\w.])',plain):
      if a=='nil':edge(q,nd('terminal','nil'),'terminates_scheme',p,l)
      elif a in known:edge(q,nd('logic',p+'#'+a),'switches_scheme',p,l)
     if k in ('meet_dialog','use') and 'dialog:'+v in N:edge(q,nd('dialog',v),'offers_dialog',p,l)
     if k.startswith(('on_timer','on_game_timer')):N[q]['timer_literals']=re.findall(r'(?<![\w.])\d+(?:\.\d+)?',plain)[:8]
   elif p.endswith('game_story_ids.ltx') and k.isdigit():
    q=nd('story_id',v.strip('"'),p,l,number=int(k));edge(q,nd('story_number',str(int(k)),p,l),'numeric_story_id',p,l)
   elif p.endswith('game_spawn_story_ids.ltx') and k.isdigit():
    q=nd('spawn_story_id',v.strip('"'),p,l,number=int(k));edge(q,nd('spawn_story_number',str(int(k)),p,l),'numeric_spawn_id',p,l)
   elif p.endswith('game_levels.ltx') and k in ('name','id','caption','offset','music_tracks','weathers'):
    N[ctx].setdefault('fields',{})[k]=v
    if k=='name':edge(ctx,nd('level',v.strip('"'),p,l),'native_level_name',p,l)
   elif k=='inv_name':
    q=nd('item',sec,p,l);edge(q,nd('text_key',v),'name_key',p,l);edge(q,ctx,'config_definition',p,l)
   elif k=='character_profile':edge(ctx,nd('npc_profile',v),'character_profile',p,l)
   elif k in ('story_id','spawn_story_id'):edge(ctx,nd(k,v),'declares_'+k,p,l)
   elif k=='custom_data':edge(ctx,nd('logic_file',v.replace('\\','/')),'custom_logic',p,l)
   elif k in ('class','spec_communities') and len(v)<120:N[ctx].setdefault('fields',{})[k]=v
def lua_tokens(s):
 pat=r'--\[(=*)\[.*?\]\1\]|--[^\r\n]*|\[(=*)\[.*?\]\2\]|"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\''
 clean=list(s);ss=[]
 for m in re.finditer(pat,s,re.S):
  q=m.group()
  if q.startswith('--'):
   for i in range(m.start(),m.end()):
    if clean[i] not in '\r\n':clean[i]=' '
  else:ss.append((m.start(),m.end(),q))
 return ''.join(clean),ss
def literal(v):
 if len(v)>1 and v[0] in ('"',"'") and v[-1]==v[0]:return v[1:-1].replace(r'\n','\n').replace(r'\r','\r').replace(r'\t','\t').replace(r'\\','\\')
 return None
FUNC=re.compile(r'(?m)^[ \t]*(?:local[ \t]+)?function[ \t]+([A-Za-z_][\w.:]*)[ \t]*\(|^[ \t]*(?:local[ \t]+)?([A-Za-z_][\w.:]*)[ \t]*=[ \t]*function[ \t]*\(')
CALL=re.compile(r'(?<![\w])((?:[A-Za-z_][\w.]*[.:])?[A-Za-z_]\w*)\s*\(')
ARG=re.compile(r'\s*("(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|[-+]?\d+)\s*(?=[,\)])',re.S)
FNS={'give_info':('info','gives_flag'),'give_info_portion':('info','gives_flag'),'transfer_info':('info','gives_flag'),'disable_info':('info','removes_flag'),'disable_info_portion':('info','removes_flag'),'has_info':('info','tests_flag'),'has_alife_info':('info','tests_flag'),'actor_has_info':('info','tests_flag'),'dont_has_info':('info','tests_absent_flag'),'actor_dont_has_info':('info','tests_absent_flag'),'give_task':('task','give_task'),'set_task_state':('task','set_task_state'),'get_task':('task','get_task'),'create':('config_section','spawns_section'),'alife_create':('config_section','spawns_section'),'create_item':('item','spawns_section'),'give_item':('item','gives_item'),'has_item':('item','tests_item'),'remove_item':('item','removes_item'),'story_object':('story_number','story_object'),'set_story_id':('story_number','set_story_id'),'get_story_id':('story_number','get_story_id'),'set_spawn_story_id':('spawn_story_number','set_spawn_story_id'),'spawn_story_object':('spawn_story_number','spawn_story_object'),'change_level':('level','change_level'),'teleport_actor':('level','teleport_actor'),'actor_teleport':('level','actor_teleport'),'add_timer':('timer','add_timer'),'set_timer':('timer','set_timer'),'register_timer':('timer','register_timer'),'start_timer':('timer','start_timer')}
def parse_lua():
 modules={p.stem for p in (D/'scripts').rglob('*.script')}
 for f in sorted((D/'scripts').rglob('*.script')):
  p=rel(f);s=read(f,'lua_quest_call_index');m,ss=lua_tokens(s);lines=[x.start() for x in re.finditer('\n',m)];ln=lambda pos:bisect.bisect_left(lines,pos)+1
  starts=[a for a,b,t in ss]
  def in_string(i):
   j=bisect.bisect_right(starts,i)-1;return j>=0 and i<ss[j][1]
  fs=[(x.start(),x.group(1) or x.group(2)) for x in FUNC.finditer(m) if not in_string(x.start())]
  poses=[q[0] for q in fs];contexts=[nd('callback',f.stem+'.'+n,p,ln(a),context_kind='lexical_named_function') for a,n in fs];filectx=nd('script',p,p,1)
  for a,c in zip(poses,contexts):edge(filectx,c,'declares_function',p,ln(a))
  def context(i):
   j=bisect.bisect_right(poses,i)-1;return contexts[j] if j>=0 else filectx
  for c in CALL.finditer(m):
   if in_string(c.start()):continue
   full=c.group(1);fun=re.split(r'[.:]',full)[-1];ctx=context(c.start());l=ln(c.start())
   if '.' in full and ':' not in full and full.split('.')[0] in modules:edge(ctx,nd('callback',full),'calls',p,l,evidence='lexical_call')
   spec=FNS.get(fun)
   if full.startswith(('Timer.','Timer:','timer.','timer:')) and fun in ('add','has','remove','start'):spec=('timer',fun)
   if full in ('has','has_good','got','lost','lost_good','lost_all','got_item','lost_item','got_treasure','got_money','lost_money'):
    helper={'has':('item','requires_item_count'),'has_good':('item','requires_good_item_count'),'got':('item','gives_item'),'lost':('item','removes_item'),'lost_good':('item','removes_good_item'),'lost_all':('item','removes_all_item'),'got_item':('item','gives_item'),'lost_item':('item','removes_item'),'got_treasure':('treasure','gives_treasure'),'got_money':('money','gives_money'),'lost_money':('money','removes_money')}[full]
    a=ARG.match(m,c.end());raw=a.group(1) if a else '';v=literal(raw) if raw else None
    if v is None and raw and raw.lstrip('+-').isdigit():v=raw
    if v and re.fullmatch(r'[\w.:-]+',v):
     after=m[a.end():a.end()+100];q=re.match(r'\s*,\s*([0-9]+)\s*\)',after);detail='count='+q.group(1) if q else 'count=default_or_computed'
     edge(ctx,nd(helper[0],v),helper[1],p,l,detail,evidence='literal_OP_global_helper')
    elif not full in ('has','got','lost') or not re.match(r'\s*[si]\s*,',m[c.end():]):DY.append([p,l,ctx,full,'computed_OP_global_helper'])
    continue
   if full=='timer':
    q=re.match(r'\s*["\']([^"\']+)["\']\s*,\s*([0-9]+(?:\.\d+)?)\s*,\s*["\']([A-Za-z_][\w.]*)(?:\([^"\']{0,180}\))?["\']',m[c.end():])
    if q:
     name,delay,fn=q.groups();ev=nd('timer_event',N[ctx]['key']+'@'+str(l),p,l,timer_name=name,delay_seconds=float(delay));edge(ctx,ev,'starts_timer',p,l,evidence='literal_OP_timer');edge(ev,nd('callback',fn),'timer_callback',p,l,detail='delay_seconds='+delay,evidence='string_callback')
    else:DY.append([p,l,ctx,full,'computed_OP_timer'])
    continue
   if not spec:
    if fun in ('set_ini_lua_string','add_shape','release','transfer_item','spawn_restrictor'):DY.append([p,l,ctx,full,'runtime_object_or_effect'])
    continue
   a=ARG.match(m,c.end());raw=a.group(1) if a else '';v=literal(raw) if raw else None
   if v is None and raw and raw.lstrip('+-').isdigit():v=raw
   t,k=spec
   if v and re.fullmatch(r'[\w.:-]+',v):
    if t=='config_section' and 'item:'+v in N:t='item'
    edge(ctx,nd(t,v),k,p,l,evidence='lexical_literal')
   else:DY.append([p,l,ctx,full,'computed_or_nonfirst_arg'])
  for a,b,t in ss:
   v=literal(t)
   if not v:continue
   ctx=context(a);l=ln(a)
   if re.search(r'(?m)^\s*(?:on_[\w]+|active|cfg)\s*=',v) or ('[logic]' in v and 'sr_' in v):
    for sub in v.splitlines():
     q=re.match(r'\s*(on_\w+|active|cfg)\s*=\s*(.*)',sub)
     if q:
      k,y=q.groups();ev=nd('dynamic_logic',N[ctx]['key']+'@'+str(l)+':'+k,p,l,event_key=k)
      edge(ctx,ev,'creates_dynamic_logic',p,l,evidence='lua_string');cond(ev,y,p,l)
      if k.startswith(('on_timer','on_game_timer')):N[ev]['timer_literals']=re.findall(r'(?<![\w.])\d+(?:\.\d+)?',y)[:8]
   if re.fullmatch(r'[A-Za-z_][\w.]*\([^\r\n]{0,180}\)',v):
    name=v.split('(',1)[0]
    if '.' in name and name.split('.')[0] in modules:edge(ctx,nd('callback',name),'references_string_callback',p,l,evidence='literal_string_not_direct_execution')
   if re.fullmatch(r'[\w.:-]+',v) and 'item:'+v in N:edge(ctx,nd('item',v),'references_item',p,l,evidence='string_literal_not_proof_of_requirement')
  num=r'[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?'
  pat=r'(?<![\w])(?:create|alife_create|alife\(\)\s*:\s*create)\s*\(\s*["\'](space_restrictor|level_changer)["\']\s*,\s*(?:xyz|vector\(\):set)\s*\(\s*('+num+r')\s*,\s*('+num+r')\s*,\s*('+num+r')\s*\)\s*,\s*(\d+)\s*,\s*(\d+)'
  for x in re.finditer(pat,m):
   if in_string(x.start()):continue
   z,X,Y,Z,node,graph=x.groups();l=ln(x.start());ctx=context(x.start());q=nd('dynamic_spawn',N[ctx]['key']+'@'+str(l),p,l,section=z,position=[float(X),float(Y),float(Z)],level_vertex=int(node),game_vertex=int(graph));edge(ctx,q,'spawns_literal_geometry',p,l,evidence='lua_literal')
def graph_sources():
 p=R/'compatibility-audit/graphify-out/graph.json';b=p.read_bytes();g=json.loads(b);a=[]
 for name in ['WAVE15_SYNTHETIC_QUEST_PREREQUISITE_GRAPH.json','WAVE15_EARLY_ROUTE_DOCTOR_MINER_ANCHORS.json','GRAPHIFY_WAVE15_QUEST_LOCALIZATION_LINKS.json','WAVE15_EARLY_ROUTE_DOCTOR_MINER_LOCALIZATION.md','EARLY_QUEST_SMOKE_PLAN.md','POST_CAVE_CORDON_AGROPROM_AUDIT.md','CAVE_TRANSITION_PERSISTENCE_AUDIT.md','ALL_SPAWN_CSE.json']:
  q=R/'compatibility-audit'/name;bb=q.read_bytes();a.append({'path':q.relative_to(R).as_posix(),'sha256':H.sha256(bb).hexdigest(),'bytes':len(bb)})
 return {'graphify':{'path':p.relative_to(R).as_posix(),'sha256':H.sha256(b).hexdigest(),'nodes':len(g['nodes']),'edges':len(g['links']),'used':'existing graph provenance and selected targeted anchors, not unrelated compatibility audit'},'existing_targeted_anchors':a}
def finish():
 adj=C.defaultdict(list);rev=C.defaultdict(list)
 for e in E:adj[e[0]].append(e);rev[e[1]].append(e)
 for k,x in N.items():
  if x.get('location_hint'):continue
  if x['kind'] in ('dialog','task','info','objective','phrase'):
   votes=[N[e[1] if e[0]==k else e[0]].get('location_hint') for e in rev[k]+adj[k] if e[2] in ('offers_dialog','starts_dialog','has_phrase','has_objective','target_story_id','starts_task')]
   votes=list(filter(None,votes))
   if votes and len(set(votes))==1:x['location_hint']=votes[0];x['location_evidence']='linked_hint_not_runtime'
 for x in N.values():
  x['degree']=[len(adj[x['id']]),len(rev[x['id']])];x['definition_status']='defined' if x['definitions'] else 'reference_only';x['location_evidence']=x.get('location_evidence','filename_or_id_hint' if x.get('location_hint') else 'unknown')
 counts=C.Counter(x['kind'] for x in N.values());rels=C.Counter(e[2] for e in E);unres=C.Counter(x['kind'] for x in N.values() if not x['definitions']);dups=[{'id':k,'definitions':v['definitions']} for k,v in N.items() if len(v['definitions'])>1 and v['kind'] in ('dialog','task','profile','info','phrase','npc_profile','story_id','spawn_story_id')]
 meta={'schema':'op22_static_story_graph_v1','scope':'active registrations plus all static Lua/logic/config, source-linked; not full runtime reachability','node_counts':dict(sorted(counts.items())),'edge_counts':dict(sorted(rels.items())),'nodes':len(N),'edges':len(E),'sources':len(S),'source_roles':C.Counter(z for v in S.values() for z in v['roles']),'registration_files':len(ACTIVE),'references_without_definition':unres,'source_parse_issues':len(ERR),'computed_calls_unresolved':len(DY),'duplicates':len(dups),'prior_graph':graph_sources()}
 for x in N.values():
  for p,l in x['definitions']:assert p in S and 1<=l<=S[p]['lines'],(x['id'],p,l)
 for a,b,k,p,l,*_ in E:assert a in N and b in N and p in S and 1<=l<=S[p]['lines'],(a,b,p,l)
 E.sort(key=lambda e:(e[0],e[2],e[1],e[3],e[4]));nodes=sorted(N.values(),key=lambda x:x['id'])
 dump('story_graph.json',{'meta':meta,'schema_edge':['from','to','relation','source','line','optional_detail','optional_evidence'],'nodes':nodes,'edges':E})
 dump('source_manifest.json',{'source':'DEV gamedata read-only','active_registered_xml':{k:sorted(v) for k,v in sorted(ACTIVE.items())},'all_sources':S})
 dump('unresolved.json',{'issues':ERR,'computed_calls':DY,'duplicate_defs':dups,'reference_only_summary':unres,'not_proven':['Lua computed flags/IDs or table aliases','dynamic dialog init callbacks','runtime ordering, timers, spawn probabilities, state-dependent conditions','semantic AND/OR and mandatory vs optional branches','actual native level_changer geometry requires source packet map','all quests are not a single topological chain']})
 dump('coverage.json',meta);print(json.dumps(meta,ensure_ascii=True,indent=2))
if __name__=='__main__':
 assert D.name=='gamedata' and O.name=='STORY_NAVIGATION' and O.parent.name=='compatibility-audit'
 select();parse_registered();parse_ltx();parse_lua();finish()
