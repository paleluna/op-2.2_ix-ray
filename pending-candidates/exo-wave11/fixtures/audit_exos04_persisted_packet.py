"""Read-only actual IX v6 save and exact v136 item CSE packets. No game, no writes to saves."""
from pathlib import Path
import sys,struct,hashlib,json,math
REPO=Path(r'C:\2. Git\op-2.2_ix-ray');sys.path.insert(0,str(REPO/'tests'))
from audit_save_envelope import decoder,decode,chunks,inspect,need
h=lambda b:hashlib.sha256(b).hexdigest()
class Packet:
 def __init__(self,b):self.b=b;self.p=0
 def take(self,fmt):
  fmt='<'+fmt;n=struct.calcsize(fmt);need(self.p+n<=len(self.b),'packet cursor overrun');v=struct.unpack_from(fmt,self.b,self.p);self.p+=n;return v[0] if len(v)==1 else v
 def z(self):
  e=self.b.find(b'\0',self.p);need(e>=self.p,'unterminated packet stringZ');v=self.b[self.p:e];self.p=e+1;return v.decode('cp1251',errors='replace')
 def skip(self,n):need(n>=0 and self.p+n<=len(self.b),'packet skip overrun');self.p+=n
 def rest(self):return self.b[self.p:]

def header(raw):
 p=Packet(raw);need(p.take('H')==1,'wrong spawn message');section=p.z();name=p.z(); dummy,rp=p.take('BB');pos=p.take('3f');angles=p.take('3f');respawn,id,parent,phantom,flags,ver,game,script,cdlen=p.take('9H');need(ver in (135,136),'unexpected save CSE version');p.skip(cdlen);spawnid=p.take('H');size_at=p.p;size=p.take('H');need(size>=2 and size_at+size==len(raw),'STATE size differs from record length')
 return {'section':section,'name':name,'id':id,'parent':parent,'phantom':phantom,'flags':flags,'version':ver,'game_type':game,'script_version':script,'client_data_bytes':cdlen,'spawn_id':spawnid,'state_offset':p.p,'state_declared_bytes':size-2,'state_bytes':p.rest()}

def records(path,lzo):
 raw=path.read_bytes();data=decode(raw,decoder(lzo));env=inspect(data);top=chunks(data);pos,n=top[2];chunk=data[pos:pos+n];p=Packet(chunk);count=p.take('I');rows={}
 for i in range(count):
  n=p.take('H');spawn=p.b[p.p:p.p+n];p.skip(n);m=p.take('H');update=p.b[p.p:p.p+m];p.skip(m);a=header(spawn);need(a['id'] not in rows,'duplicate saved object id');rows[a['id']]=(a,spawn,update,i)
 need(p.p==len(chunk)==env['top_chunks']['0x2'],'object registry trailing bytes');need(h(path.read_bytes())==h(raw),'immutable save changed during read')
 return h(raw),env,rows

def base_visual(state):
 p=Packet(state);graph,distance,direct,node,flags=p.take('HfIII');custom=p.z();story,spawn_story=p.take('II');visual=p.z();visual_flags=p.take('B');return p,{'graph_id':graph,'distance':distance,'node_id':node,'alife_flags':flags,'visual':visual,'visual_flags':visual_flags,'story_id':story,'spawn_story_id':spawn_story}

def read_item(a,up):
 p,fields=base_visual(a['state_bytes']);fields['condition']=p.take('f');n=p.take('I');need(n<=1000,'impossible upgrades count');fields['upgrades']=[p.z() for _ in range(n)];fields['weight_override'],fields['weight']=p.take('Bf');need(fields['weight_override'] in (0,1) and math.isfinite(fields['weight']),'invalid persisted mass')
 if a['section']=='exo_military_outfit':
  fields['battery_section']=p.z();fields['battery_charge_raw_q8']=p.take('B');fields['battery_charge_normalized']=fields['battery_charge_raw_q8']/255
  # Actual subclass UPDATE ends with base ordinary outfit condition q8 then battery q8.
  fields['update_outfit_condition_q8']=up[-2];fields['update_battery_charge_raw_q8']=up[-1];need(fields['battery_charge_raw_q8']==fields['update_battery_charge_raw_q8'],'STATE/UPDATE battery q8 differs in saved wire')
 fields['subclass_remaining_hex']=p.rest().hex();fields['state_consumed_bytes']=p.p;fields['state_total_bytes']=len(p.b);fields['update_hex']=up.hex();return fields

def read_creature_prefix(a):
 p,fields=base_visual(a['state_bytes']);team,squad,group,health=p.take('BBBf');need(0<=health<=1000 and math.isfinite(health),'invalid health field indication')
 n=p.take('I');need(n<=4096 and 2*n<=len(p.rest()),'invalid dynamic out restrictor count');out=[p.take('H') for _ in range(n)]
 n=p.take('I');need(n<=4096 and 2*n<=len(p.rest()),'invalid dynamic in restrictor count');inside=[p.take('H') for _ in range(n)];killer=p.take('H');death=p.take('Q');return fields,out,inside

def main():
 lzo=Path(sys.argv[1]);save=Path(sys.argv[2]);seed=Path(sys.argv[3]);digest,env,rows=records(save,lzo);sd,se,old=records(seed,lzo)
 need(digest=='b6843c80f6e7a7ecfb85e5d7b88b87631156fc9b215ae95391beb707713eeaa0' and sd=='e0eb03872fe4f7b68c698bffb47e37078323078d627719b3af87ee634e79c2c0','input hash not exact known fresh IX probes')
 items=[]
 for id,sec in [(1287,'bread'),(1473,'exo_military_outfit'),(1369,'akkumulytor')]:
  a,sp,up,index=rows[id];need(a['section']==sec and a['parent']==0 and a['version']==136 and a['script_version']==7,'actual saved disposable identity mismatch')
  d=read_item(a,up);x={k:v for k,v in a.items() if k!='state_bytes'};x.update(index=index,spawn_bytes=len(sp),update_bytes=len(up),spawn_sha256=h(sp),update_sha256=h(up),actual_fields=d,seed_same_id_section=old[id][0]['section'] if id in old else None);items.append(x)
 need(items[0]['actual_fields']['weight_override']==1 and abs(items[0]['actual_fields']['weight']-.675)<1e-6,'bread persisted mass mismatch')
 ex=items[1]['actual_fields'];need(ex['weight_override']==1 and ex['weight']==16.375 and ex['battery_section']=='akkumulytor' and ex['battery_charge_raw_q8']==105 and ex['state_consumed_bytes']==ex['state_total_bytes'],'Exo persisted mass or charge mismatch')
 # Physical control is retained by identity; report actual server condition separately.
 control_condition_matches=abs(items[2]['actual_fields']['condition']-.61)<1/255
 # Initial narrow scope of known nonhuman monster visual paths. For exact
 # species classification further corroborate current section/class mapping.
 def monster_dangling(rs):
  missing=[];parsed=0;bad=[];ids=set(rs)
  for id,(a,sp,up,i) in rs.items():
   try:
    p,v=base_visual(a['state_bytes'])
    if not v['visual'].lower().replace('/','\\').startswith('monsters\\'):continue
    fields,out,inside=read_creature_prefix(a);parsed+=1
   except (ValueError,struct.error):continue
   for direction,refs in [('out',out),('in',inside)]:
    for rid in refs:
     if rid not in ids:missing.append({'monster_id':id,'section':a['section'],'name':a['name'],'visual':v['visual'],'direction':direction,'missing_restrictor_id':rid,'graph_id':v['graph_id'],'all_dynamic_ids':refs})
  return parsed,missing
 np,nm=monster_dangling(rows);op,om=monster_dangling(old)
 report={'status':'PASS actual persisted v136 named disposable CSE fields; client reload blocked by separate native creature restriction AV','save_sha256':digest,'seed_sha256':sd,'save_envelope':env,'seed_envelope':se,'items':items,'control_condition_matches_client_setpoint':control_condition_matches,'restrictor_narrow_scan':{'method':'known visual prefix monsters\\; exact native creature prefix and u32 count/u16 id vectors; excludes other creature class layouts; missing IDs checked in actual full saved registry','seed_parsed':op,'seed_missing':om,'save_parsed':np,'save_missing':nm}}
 print(json.dumps(report,indent=2,ensure_ascii=True))
if __name__=='__main__':main()
