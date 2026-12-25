from pathlib import Path
import argparse,hashlib,importlib.util,struct,json,math
S='5f0bb4dee73b1983a7db15bf998aa2f181200be44c989951dc44e064082f81e2'
H=lambda b:hashlib.sha256(b).hexdigest()
class Reader:
 def __init__(self,b,i=0,end=None):self.b=b;self.i=i;self.end=len(b) if end is None else end
 def take(self,n):assert 0<=n<=self.end-self.i;v=self.b[self.i:self.i+n];self.i+=n;return v
 def u8(self):return self.take(1)[0]
 def u32(self):return struct.unpack('<I',self.take(4))[0]
 def val(self):
  t=self.u8()
  if t==3:
   x=struct.unpack('<d',self.take(8))[0];assert math.isfinite(x) and x==int(x);return int(x)
  if t==4:return self.take(self.u32()).decode('ascii')
  if t==5:
   assert self.u8()==2,'shared/userdata/function not allowed in scoped plain table'
   n=self.u32();assert n<=self.end-self.i;end=self.i+n;q=Reader(self.b,self.i,end);out={}
   while q.i<end:
    k=q.val();assert isinstance(k,(str,int)) and k not in out;out[k]=q.val()
   assert q.i==end;self.i=end;return out
  raise ValueError(f'not a scoped plain value type {t}')
def named(m,k):
 tag=b'\x04'+struct.pack('<I',len(k))+k;assert m.count(tag)==1;pos=m.index(tag)+len(tag);p=Reader(m,pos);v=p.val();return v,pos,p.i,H(m[pos:p.i])
def main():
 p=argparse.ArgumentParser();p.add_argument('--repo',required=True,type=Path);p.add_argument('--game',required=True,type=Path);a=p.parse_args();r=a.repo;g=a.game;src=r/'.local/agent-staging/actor-events/wave14-heal15/healthy_firstquest.scop';raw=src.read_bytes();assert H(raw)==S;spec=importlib.util.spec_from_file_location('env',r/'tests/audit_save_envelope.py');e=importlib.util.module_from_spec(spec);spec.loader.exec_module(e);d=e.decode(raw,e.decoder(g/'bin_ixray_wave14/lzo2.dll'));q,n=e.chunks(d)[0xa];m=d[q+4:q+n];assert struct.unpack_from('<I',d,q)[0]==len(m) and m[0]==0x8e
 z,start,end,zh=named(m,b'op22_queues');assert set(z)=={'last','items'};items=z['items'];assert isinstance(z['last'],int) and all(isinstance(k,int) and 1<=k<=z['last'] for k in items)
 pending=[];size_hist={};ranges={}
 for i,v in items.items():
  assert set(v)=={'lo','hi','bag'} and v['lo']<=v['hi'];bag=v['bag'];assert sorted(bag)==list(range(1,len(bag)+1));values=[bag[k] for k in range(1,len(bag)+1)];assert len(values)==len(set(values)) and all(v['lo']<=x<=v['hi'] for x in values)
  size_hist[str(len(values))]=size_hist.get(str(len(values)),0)+1
  key=f"{v['lo']}..{v['hi']}";ranges[key]=ranges.get(key,0)+1
  if values:pending.append({'id':i,'lo':v['lo'],'hi':v['hi'],'next_order':values[::-1]})
 rq,rs,re,rh=named(m,b'rqueues');assert all(isinstance(k,str) and isinstance(v,int) and v in items for k,v in rq.items());assert len(set(rq.values()))==len(rq)
 assert H(src.read_bytes())==S;result={'status':'ACTUAL_RAW_FRESH_IX_COMPAT_QUEUE_SHAPE_PLAIN_DATA_VERIFIED','source_sha':S,'source_unchanged':True,'marshal_bytes':len(m),'marshal_sha':H(m),'queues_table_sha':zh,'queues_table_offset':start,'queues_table_bytes':end-start,'last':z['last'],'queue_count':len(items),'quest_rqueues_count':len(rq),'quest_rqueues_distinct_ids':len(set(rq.values())),'quest_rqueues_table_sha':rh,'pending_bag_size_histogram':size_hist,'range_histogram':ranges,'nonempty_pending':pending,'note':'Read-only exact native save decompressed via staged lzo2, scoped unique plain Lua Marshal TLV tables parsed without running Lua or interpreting saved functions. No old OP saves.'};print(json.dumps(result,indent=2))
if __name__=='__main__':main()
