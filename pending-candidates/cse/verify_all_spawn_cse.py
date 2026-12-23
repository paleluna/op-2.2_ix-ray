#!/usr/bin/env python3
"""Read-only bounded spawn packet evidence verification; no save access."""
from pathlib import Path
import hashlib,struct,re,collections,json,sys
E=json.loads((Path(__file__).parent/'ALL_SPAWN_CSE.json').read_text(encoding='ascii'))
B=Path(sys.argv[1]).read_bytes();sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(B)==E['all_spawn_sha256'] and len(B)==E['all_spawn_bytes']
counts=collections.Counter();records={}
for m in re.finditer(rb'\x01\x00([a-zA-Z0-9_]{2,100})\x00([a-zA-Z0-9_]{1,120})\x00',B):
 i=m.start();j=m.end()
 if i<10:continue
 ch,sz,k=struct.unpack_from('<IIH',B,i-10)
 if ch or sz!=k+2 or i+k>len(B) or j+46>i+k:continue
 flags,v=struct.unpack_from('<HH',B,j+34)
 if not 100<=v<=140:continue
 p=j+38+(2 if v>120 else 0);sv,cl=struct.unpack_from('<HH',B,p);p+=4+cl
 if p+4>i+k:continue
 sid,ss=struct.unpack_from('<HH',B,p);p+=4
 if p+ss-2!=i+k:continue
 cls,name=m.group(1).decode(),m.group(2).decode();counts[(cls,v,sv)]+=1
 if name not in E['records']:continue
 st=B[p:p+ss-2];end=i+k;u_ch,u_sz,u_k=struct.unpack_from('<IIH',B,end);assert u_ch==1 and u_sz==u_k+2
 upd=B[end+10:end+10+u_k];r={'class':cls,'spawn_offset':hex(i),'version':v,'script_version':sv,'state_length':len(st),'state_sha256':sha(st),'update_length':len(upd),'update_sha256':sha(upd)}
 if name in ('esc_zvezdochet','peshera_shaxter'):
  x=4
  def z():
   global x;y=st.index(0,x);q=st[x:y];x=y+1;return q.decode('ascii')
  specific=z();x+=4;profile=z();x+=12;character=z();graph,dist=struct.unpack_from('<Hf',st,x);r.update(old_trader_prefix_length=x,old_trader_next_graph_id=graph,old_trader_next_distance=dist,profile=profile,raw_character_name=character)
 elif name in ('atp_bread1','l01_escape_inventory_box_0003'):
  x=st.index(0,18)+1+8;x=st.index(0,x)+2;r['old_tail_hex']=st[x:].hex();r['old_tail_length']=len(st)-x
 records.setdefault(name,[]).append(r)
assert set(records)==set(E['records']) and sum(counts.values())==E['scanner_bounded_records'] and len(counts)==E['unique_classes'] and {(v,sv) for cls,v,sv in counts}=={(118,7)}
for name,expected in E['records'].items():assert expected in records[name],name
print(json.dumps({'status':'PASS bounded raw map records exact evidence','record_count':sum(counts.values()),'unique_classes':len(counts),'all_identified_versions':[[118,7]],'selected_name_matches':{n:[{k:r[k] for k in ('spawn_offset','state_length','state_sha256')} for r in rr] for n,rr in records.items()}},indent=2))
