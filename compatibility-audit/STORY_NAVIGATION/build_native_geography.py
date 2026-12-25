from __future__ import annotations
"""Read-only authored all.spawn + game.graph navigation, version-gated, not runtime."""
import collections as C,struct,re,pathlib,hashlib,json,math
R=pathlib.Path(__file__).resolve().parents[2];O=pathlib.Path(__file__).resolve().parent;D=pathlib.Path('C:/project/\u041e\u041f-2.2. dev/gamedata')
H=lambda b:hashlib.sha256(b).hexdigest()
def dump(n,v):(O/n).write_text(json.dumps(v,ensure_ascii=False,separators=(',',':')),encoding='utf-8')
def z(b,o,enc='ascii'):
 j=b.index(0,o);return b[o:j].decode(enc),j+1
def graph():
 b=(D/'game.graph').read_bytes();v,n,e,dp=struct.unpack_from('<BHII',b);assert v==8 and n==11868 and e==29672 and dp==1479496
 o=27;c=b[o];o+=1;levels={}
 for _ in range(c):
  name,o=z(b,o);offset=struct.unpack_from('<3f',b,o);o+=12;k=b[o];o+=1;section,o=z(b,o);guid=b[o:o+16].hex();o+=16;assert k not in levels
  levels[k]={'name':name,'offset':offset,'section':section,'guid':guid,'vertex_count':0}
 assert c==65 and o+42*n+6*e+20*dp<=len(b)
 vv=[]
 for i in range(n):
  off=o+42*i;xyz=struct.unpack_from('<6fI4B2I2B',b,off);k=xyz[6]&255;node=xyz[6]>>8;assert k in levels;levels[k]['vertex_count']+=1
  vv.append({'level':levels[k]['name'],'level_id':k,'level_node':node,'local_position':xyz[:3],'global_position':xyz[3:6]})
 assert vv[7]['level']=='l01_escape' and vv[2866]['level']=='peshera' and vv[2880]['level']=='peshera'
 return {'file':'game.graph','sha256':H(b),'bytes':len(b),'version':v,'vertices':n,'edges':e,'death_points':dp,'header_bytes':o,'levels':levels,'vertex_record_bytes':42},vv
def scan(b):
 for m in re.finditer(rb'\x01\x00([a-zA-Z0-9_]{2,100})\x00([a-zA-Z0-9_]{1,120})\x00',b):
  i=m.start();j=m.end()
  if i<10:continue
  ch,sz,k=struct.unpack_from('<IIH',b,i-10)
  if ch or sz!=k+2 or i+k>len(b) or j+46>i+k:continue
  flags,v=struct.unpack_from('<HH',b,j+34)
  if v!=118:continue
  p=j+38;sv,cl=struct.unpack_from('<HH',b,p);p+=4+cl
  if p+4>i+k:continue
  sid,ss=struct.unpack_from('<HH',b,p);p+=4
  if p+ss-2!=i+k:continue
  assert sv==7;c,n=m.group(1).decode(),m.group(2).decode()
  yield {'section':c,'name':n,'packet_offset':i,'state_offset':p,'state_bytes':ss-2,'spawn_id_header':sid,'position':struct.unpack_from('<3f',b,j+2),'angles':struct.unpack_from('<3f',b,j+14),'version':v,'script_version':sv,'state_sha256':H(b[p:i+k])},b[p:i+k]
def common(st,o,vertices):
 g,dist,direct,node,flags=struct.unpack_from('<HfIII',st,o);ini,end=z(st,o+18,'cp1251');sid,ssid=struct.unpack_from('<II',st,end);end+=8
 assert g<len(vertices) and math.isfinite(dist) and direct in (0,1)
 return {'game_vertex':g,'level_vertex':node,'level':vertices[g]['level'],'distance':dist,'story_number':sid if sid!=0xffffffff else None,'spawn_story_number':ssid if ssid!=0xffffffff else None,'customdata_sha256':H(ini.encode('cp1251'))},ini,end
def trader(st,o):
 money=struct.unpack_from('<I',st,o)[0];specific,o=z(st,o+4);flags=struct.unpack_from('<I',st,o)[0];profile,o=z(st,o+4);o+=12;raw,o=z(st,o,'cp1251')
 return {'specific_profile':specific or None,'npc_profile':profile or None,'raw_character_name_key':raw if re.fullmatch(r'[\w.:-]+',raw) else None},o
def rxshape(st,o):
 n=st[o];o+=1;out=[]
 for _ in range(n):
  t=st[o];o+=1;assert t in (0,1)
  q=struct.unpack_from('<4f' if t==0 else '<12f',st,o);o+=16 if t==0 else 48;assert all(math.isfinite(x) for x in q)
  out.append({'type':'sphere' if t==0 else 'box','local_values':q})
 rt=st[o];return out,rt,o+1
def details(ini):
 # Keep only useful logic CFG, active/cond and short ID tokens; no entire raw asset.
 out=[]
 for l,line in enumerate(ini.splitlines(),1):
  if re.match(r'\s*(?:cfg|active|path|cond|on_\w+|story_id|spawn_story_id|condition)\s*=',line):
   k,v=line.split('=',1);out.append([l,k.strip(),v.strip()[:300]])
 return out
def main():
 G,V=graph();p=D/'spawns/all.spawn';b=p.read_bytes();assert H(b)=='6e6d87ebb7ec252f484a779dac6cbf4a953fa64fd57f3321280149a635eca5ae' and len(b)==9905055
 J=json.loads((O/'story_graph.json').read_bytes());P={x['key'] for x in J['nodes'] if x['kind'] in ('profile','npc_profile') and x['definitions']};names=dict();spawnnames=dict()
 for x in J['nodes']:
  if x['kind']=='story_id' and 'number' in x:names.setdefault(x['number'],[]).append(x['key'])
  if x['kind']=='spawn_story_id' and 'number' in x:spawnnames.setdefault(x['number'],[]).append(x['key'])
 cc=C.Counter();lc=[];rs=[];npc=[];other=[];unknown=[];all_name_dups=C.Counter();known_humans={'stalker','stalker_monolith','stalker_sniper','stalker_sakharov','stalker_zombied','stalker_antisniper','stalker_trader','stalker_inferno','sim_bandit_master_kocherga','stalker_inferno_electric','m_barman','m_osoznanie'}
 for row,st in scan(b):
  c=row['section'];cc[c]+=1;all_name_dups[row['name']]+=1
  if c in ('level_changer','space_restrictor'):
   q,ini,end=common(st,0,V);shape,rt,o=rxshape(st,end);row.update(q,shape=shape,restrictor_type=rt,logic=details(ini),evidence='exact v118 state cursor')
   if c=='level_changer':
    dest,node,*vec=struct.unpack_from('<HI6f',st,o);o+=30;lev,o=z(st,o);point,o=z(st,o);silent=st[o];o+=1
    assert o==len(st) and silent in (0,1) and dest<len(V) and all(math.isfinite(x) for x in vec)
    row.update(destination_game_vertex=dest,destination_level_vertex=node,destination_position=vec[:3],destination_angles=vec[3:],destination_level_declared=lev,destination_point=point,destination_level_graph=V[dest]['level'],silent=bool(silent));lc.append(row)
   else:assert o==len(st);rs.append(row)
  elif c in known_humans or c=='m_trader':
   if c=='m_trader':
    q,ini,o=common(st,0,V);_,o=z(st,o);tr,o=trader(st,o+1);assert st[o:]==b'\x00\x00';row['uninterpreted_original_trader_tail_bytes']=2
   else:
    tr,o=trader(st,0);assert tr['specific_profile'] in P or tr['npc_profile'] in P,(row,tr)
    q,ini,o=common(st,o,V)
   row.update(q|tr,logic=details(ini),evidence='source-validated v118 trader/common prefix; only named profile fields, not complete NPC tail');npc.append(row)
  else:
   try:
    q,ini,o=common(st,0,V)
    # Generic common prefix only; only records whose story number is registered are indexed.
    # It is not complete class-specific decode, therefore explicitly candidate status.
    if q['story_number'] in names or q['spawn_story_number'] in spawnnames:
     row.update(q,logic=details(ini),evidence='registered story ID in plausible common v118 prefix; class tail not independently parsed');other.append(row)
   except (ValueError,AssertionError,struct.error,UnicodeError,IndexError):
    unknown.append([c,row['name'],row['packet_offset']])
 assert sum(cc.values())==23341 and len(cc)==237 and len(lc)==115 and len(rs)==1467
 for row in lc+rs+npc+other:
  row['story_names']=names.get(row['story_number'],[]);row['spawn_story_names']=spawnnames.get(row['spawn_story_number'],[]);row['name_ambiguous']=all_name_dups[row['name']]>1
 # Cordon exact prior check: packet offset includes M_SPAWN two bytes.
 check=[r for r in lc if r['packet_offset']==0xd2f52];assert len(check)==1 and check[0]['story_number']==91 and check[0]['level']=='l01_escape' and check[0]['destination_game_vertex']==253 and check[0]['destination_level_vertex']==209876
 mis=[r['packet_offset'] for r in lc if r['destination_level_declared'].lower()!=r['destination_level_graph'].lower()]
 out={'status':'exact static v118 geometry/index; no navigation or gameplay run','graph':G,'all_spawn':{'file':'spawns/all.spawn','sha256':H(b),'bytes':len(b),'bounded_records':sum(cc.values()),'unique_classes':len(cc),'class_counts':cc},'native_level_changers':lc,'native_space_restrictors':rs,'native_npc_profiles':npc,'other_registered_story_id_candidates':other,'generic_prefix_unparsed_records':len(unknown),'destination_level_name_mismatch_offsets':mis,'source_layout':['src/xrEngine/AI/game_graph_inline.h:237-270','src/xrEngine/AI/game_graph_space.h:83-118','src/xrServerEntities/xrServer_Objects_ALife.cpp:505-539,901-914,1020-1059','src/xrServerEntities/xrServer_Objects_ALife_Monsters.cpp:218-289,623-639,2294-2303','pending-candidates/cse/verify_all_spawn_cse.py','tests/level_transition_runtime_probe.py:spawn_evidence'],'limits':['all.spawn bounded scanner only, exact section names, no runtime-created entities or inheritance aliases','native static coordinates are authored centers, not walk-safe teleport positions','registered story ID candidates only common prefix, class-specific tails unverified','transition target graph/level mismatches reported, never altered','numeric story/spawn story IDs not header spawn ID and not runtime object IDs','dynamic Lua anchors separately resolved via game.graph']}
 dump('native_geography.json',out);dump('graph_vertex_levels.json',{'graph_sha256':G['sha256'],'vertices':V})
 print(json.dumps({'status':out['status'],'levels':len(G['levels']),'vertices':G['vertices'],'level_changers':len(lc),'restrictors':len(rs),'native_npc_profiles':len(npc),'candidate_story_entities':len(other),'unparsed_generic':len(unknown),'level_name_disagreements':len(mis),'silent':sum(r['silent'] for r in lc)},indent=2))
if __name__=='__main__':main()
