#!/usr/bin/env python3
"""Read-only P0 native quick reference chunk and exact actor item custody comparator."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,os,re,struct,sys
R=Path(__file__).resolve().parents[2];D=Path('C:/project/\u041e\u041f-2.2. dev')
SEED=D/'_appdata_ixray_wave20_globalwnd_a04/savedgames/12334.scop'
APP=D/'_appdata_ixray_wave29_uiprofile_f3309v3a01'
KNOWN='88b691d1b99f849283d31b03549ccd0803f154fef389a941bb109a08128081b9'
LZO_SHA='98d9c51e17402c8b0c04b91d0879915f92fc4f15bb6f9dade1c666f8153eec8b'
CHUNK=0x32325153;MAGIC=0x3153514F;VERSION=3;N=5
def require(ok,msg):
 if not ok:raise ValueError(msg)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(n,p):
 s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
q=load('slot_verify',R/'pending-candidates/wave28-a61c-slot14-lifecycle/verify_slot14_save.py')
a=load('save_envelope',R/'tests/audit_save_envelope.py')
def parse_refs(blob):
 if blob is None:return {"chunk_present":False,"refs":[None]*N,"raw_hex":None}
 require(6+N<=len(blob)<=6+N*257,'quick-ref payload bounds')
 magic,version,n=struct.unpack_from('<IBB',blob);require((magic,version,n)==(MAGIC,VERSION,N),'quick-ref magic/version/count')
 i=6;refs=[]
 for _ in range(N):
  require(i<len(blob),'truncated presence');p=blob[i];i+=1;require(p in (0,1),'presence byte')
  if not p:refs.append(None);continue
  stop=blob.find(b'\0',i,min(i+256,len(blob)));require(i<stop,'empty/truncated/overlong section')
  sec=blob[i:stop].decode('ascii','strict');require(re.fullmatch(r'[A-Za-z0-9_\-]+',sec) is not None,'unexpected section token');refs.append(sec);i=stop+1
 require(i==len(blob),'trailing quick-ref bytes')
 active=[x for x in refs if x is not None];require(len(active)==len(set(active)) and active,'serialized refs must contain distinct nonempty section per native writer')
 return {"chunk_present":True,"refs":refs,"raw_hex":blob.hex()}
def refs(p,lzo):
 raw=p.read_bytes();data=a.decode(raw,a.decoder(lzo));a.inspect(data);chunks=a.chunks(data)
 blob=None
 if CHUNK in chunks:
  off,n=chunks[CHUNK];blob=data[off:off+n]
 info=parse_refs(blob);require(sha(p)==hashlib.sha256(raw).hexdigest(),'save changed during inspection');return info
def inspect(p,lzo,expect):
 require(p.is_file() and sha(p)==expect,'foreign/missing/unsealed save')
 q.LZO=lzo;h,env,rows,client=q.decode(p);require(h==expect,'save digest changed')
 require(q.owned(rows)==q.BASE,'actual native custody mismatch')
 place={str(i):q.slot(client,i) for i in q.BASE if len(client[i])>=3}
 require(place['6034']['type']==1 and place['6034']['slot']==2 and place['6034']['base']==2,'genuine initial physical slot2 mismatch')
 return {'sha256':h,'bytes':p.stat().st_size,'object_count':env['objects'],'owned':q.owned(rows),'placement':place,'quick':refs(p,lzo)}
def compare(x,y):
 require(x['owned']==y['owned'],'native actor custody diff')
 # Client-data size can vary independently of the placement bits with authored save scheduling.
 require({k:v['raw_hex']for k,v in x['placement'].items()}=={k:v['raw_hex']for k,v in y['placement'].items()},'native physical placement changed')
 require(x['quick']['refs']==y['quick']['refs'] and x['quick']['chunk_present']==y['quick']['chunk_present'],'five native quick references changed')
def models():
 for blob in (b'',struct.pack('<IBB',MAGIC,VERSION,4)+b'\0'*5,struct.pack('<IBB',MAGIC,VERSION,N)+b'\2'+b'\0'*4,struct.pack('<IBB',MAGIC,VERSION,N)+b'\1abc\0'+b'\0'*3,struct.pack('<IBB',MAGIC,VERSION,N)+b'\1a\0\1a\0'+b'\0'*3,struct.pack('<IBB',MAGIC,VERSION,N)+b'\0'*5):
  try:parse_refs(blob)
  except (ValueError,UnicodeDecodeError):pass
  else:raise ValueError('bad model accepted')
 assert parse_refs(None)['refs']==[None]*5
 blob=struct.pack('<IBB',MAGIC,VERSION,N)+b'\1bandage\0\0\0\1medkit\0\0'
 assert parse_refs(blob)['refs']==['bandage',None,None,'medkit',None]
 return 8
def main():
 p=argparse.ArgumentParser();p.add_argument('--seed-only',action='store_true');p.add_argument('--bin',required=True);p.add_argument('--mode',choices=('warm','cold_restore'),default='warm');p.add_argument('--before-sha');p.add_argument('--after-sha');x=p.parse_args()
 require(re.fullmatch(r'bin_ixray_[A-Za-z0-9_]+',x.bin) is not None,'unexpected exact DEV bin alias')
 lzo=D/x.bin/'lzo2.dll';require(lzo.is_file() and sha(lzo)==LZO_SHA,'foreign LZO');os.add_dll_directory(str(lzo.parent))
 seed=inspect(SEED,lzo,KNOWN)
 if x.seed_only:print(json.dumps({'status':'PASS_GENUINE_SEED_CUSTODY_QUICK_REFERENCE_READONLY','models':models(),'seed':seed},indent=2));return
 require(x.before_sha and re.fullmatch('[a-f0-9]{64}',x.before_sha) and x.after_sha and re.fullmatch('[a-f0-9]{64}',x.after_sha),'both natural-final save SHA required')
 require(sha(APP/'savedgames/ui_profile_seed.scop')==KNOWN,'isolated original seed changed')
 before=inspect(APP/'savedgames'/('ui_profile_'+x.mode+'_before.scop'),lzo,x.before_sha);after=inspect(APP/'savedgames'/('ui_profile_'+x.mode+'_after.scop'),lzo,x.after_sha)
 compare(seed,before);compare(before,after)
 require(sha(SEED)==KNOWN and sha(APP/'savedgames/ui_profile_seed.scop')==KNOWN,'seed changed')
 print(json.dumps({'status':'PASS_NATIVE_RAW_CUSTODY_PHYSICAL_PLACEMENT_AND_FIVE_QUICK_REFS','mode':x.mode,'seed':seed,'before':before,'after':after,'scope':'Empty reference seed proves preservation of empty five; no nonempty assignment claim. Visual and settings receipts separate.'},indent=2))
if __name__=='__main__':main()

