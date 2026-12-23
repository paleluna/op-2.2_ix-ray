"""Bounded read-only original OP 2947ru db index decode. Pure Python LZHUF per IX-Ray LzHuf.cpp; payload via previously verified Wave13 lzo2. Writes no original files."""
from pathlib import Path
import sys,struct,hashlib,ctypes,zlib,re,json
repo,orig,d=map(Path,sys.argv[1:4]);src=repo/'.local/ixray-source/src/xrCore/compression/lzss/LzHuf.cpp';source=src.read_text(encoding='ascii',errors='replace')
def table(name):
 return [int(x,16) for x in re.findall(r'0x[0-9A-Fa-f]+',re.search(r'u8 '+name+r'\[256\] = \{(.*?)\};',source,re.S)[1])]
D_CODE,D_LEN=table('d_code'),table('d_len');assert len(D_CODE)==len(D_LEN)==256
N,F,TH=4096,60,2;NC=256-TH+F;T=2*NC-1;R=T-1

def dec(data,seedtype):
 iterations,ts,es={'ru':(2048,20091958,20031955),'ww':(1024,6011979,24031979)}[seedtype]
 def rnd(seed):
  while True:
   seed=(0x08088405*seed+1)&0xffffffff;yield seed>>24
 g=rnd(ts);alpha=list(range(256))
 for _ in range(iterations):
  j,k=next(g),next(g)
  while j==k:k=next(g)
  alpha[j],alpha[k]=alpha[k],alpha[j]
 inv=[0]*256
 for i,j in enumerate(alpha):inv[j]=i
 return bytes(inv[x^y] for x,y in zip(data,rnd(es)))

def lzhuf(data):
 assert len(data)>=4;size=struct.unpack_from('<I',data)[0];assert 0<size<=20_000_000
 freq=[0]*(T+1);son=[0]*T;prnt=[0]*(T+NC+1)
 for i in range(NC):freq[i]=1;son[i]=i+T;prnt[i+T]=i
 for j in range(NC,R+1):
  i=(j-NC)*2;freq[j]=freq[i]+freq[i+1];son[j]=i;prnt[i]=prnt[i+1]=j
 freq[T]=0xffff;prnt[R]=0
 def reconst():
  j=0
  for i in range(T):
   if son[i]>=T:freq[j]=(freq[i]+1)//2;son[j]=son[i];j+=1
  for j in range(NC,T):
   i=(j-NC)*2;f=freq[i]+freq[i+1];k=j-1
   while k>=0 and f<freq[k]:k-=1
   k+=1;freq[k+1:j+1]=freq[k:j];son[k+1:j+1]=son[k:j];freq[k]=f;son[k]=i
  for i,k in enumerate(son):
   prnt[k]=i
   if k<T:prnt[k+1]=i
 def upd(c):
  if freq[R]==0x4000:reconst()
  c=prnt[c+T]
  while True:
   freq[c]+=1;k=freq[c];l=c+1
   if k>freq[l]:
    l+=1
    while k>freq[l]:l+=1
    l-=1;freq[c]=freq[l];freq[l]=k;i=son[c];prnt[i]=l
    if i<T:prnt[i+1]=l
    j=son[l];son[l]=i;prnt[j]=c
    if j<T:prnt[j+1]=c
    son[c]=j;c=l
   c=prnt[c]
   if not c:break
 idx=4;buf=0;bits=0
 def get(n):
  nonlocal idx,buf,bits
  while bits<n:
   assert idx<=len(data)+2,'truncated compressed index';buf=(buf<<8)|(data[idx] if idx<len(data) else 0);idx+=1;bits+=8
  bits-=n;v=(buf>>bits)&((1<<n)-1);buf&=(1<<bits)-1;return v
 result=bytearray();window=bytearray(b' '*(N-F)+b'\0'*F);w=N-F
 while len(result)<size:
  c=son[R]
  while c<T:c=son[c+get(1)]
  c-=T;upd(c)
  if c<256:result.append(c);window[w]=c;w=(w+1)&(N-1)
  else:
   x=get(8);high=D_CODE[x]<<6;ext=D_LEN[x]-2;x=(x<<ext)|get(ext) if ext else x;start=(w-(high|(x&63))-1)&(N-1);n=c-255+TH
   for k in range(n):c=window[(start+k)&(N-1)];result.append(c);window[w]=c;w=(w+1)&(N-1)
 assert len(result)==size;return bytes(result)

def index(path):
 size=path.stat().st_size
 with path.open('rb') as f:
  p=0;z=None
  while p+8<=size:
   f.seek(p);i,n=struct.unpack('<II',f.read(8));assert p+8+n<=size
   if (i&0x7fffffff)==1:
    data=f.read(n);assert i&0x80000000
    for mode in ('ru','ww','none'):
     try:
      z=lzhuf(dec(data,mode) if mode!='none' else data);rows={};j=0
      while j<len(z):
       n=struct.unpack_from('<H',z,j)[0];j+=2;assert 16<=n<=1024 and j+n<=len(z);real,comp,crc=struct.unpack_from('<III',z,j);name=z[j+12:j+n-4].decode('cp1251').replace('\\','/').lower();offset=struct.unpack_from('<I',z,j+n-4)[0];assert offset+comp<=size;assert name not in rows;rows[name]=(real,comp,crc,offset);j+=n
      assert j==len(z) and len(rows)>20;return rows,mode,hashlib.sha256(z).hexdigest()
     except (AssertionError,ValueError,UnicodeDecodeError,struct.error,IndexError) as e:print(path.name,mode,'rejected',repr(e),file=sys.stderr)
    raise ValueError('no valid index decoding')
   p+=8+n
 raise ValueError('no archive index')

lzo=ctypes.CDLL(str(d/'bin_ixray_wave13/lzo2.dll')).lzo1x_decompress_safe;lzo.argtypes=[ctypes.c_void_p,ctypes.c_size_t,ctypes.c_void_p,ctypes.POINTER(ctypes.c_size_t),ctypes.c_void_p];lzo.restype=ctypes.c_int

def extract(path,record):
 real,comp,crc,offset=record
 with path.open('rb') as f:f.seek(offset);data=f.read(comp)
 assert len(data)==comp
 if real!=comp:
  out=ctypes.create_string_buffer(real);n=ctypes.c_size_t(real);ret=lzo(data,comp,out,ctypes.byref(n),None);assert ret==0 and n.value==real;data=out.raw
 assert len(data)==real and zlib.crc32(data)==crc,(path.name,real,comp,hex(crc),hex(zlib.crc32(data)));return data

def actor_packet(data):
 result=[]
 for m in re.finditer(rb'\x01\x00actor\x00([^\x00]{0,120})\x00',data):
  i=m.start();j=m.end()
  if i<10:continue
  ch,sz,k=struct.unpack_from('<IIH',data,i-10)
  if ch or sz!=k+2 or i+k>len(data) or j+46>i+k:continue
  flags,v=struct.unpack_from('<HH',data,j+34)
  if not 100<=v<=140:continue
  pos=j+38+(2 if v>120 else 0);sv,cl=struct.unpack_from('<HH',data,pos);pos+=4+cl
  if pos+4>i+k:continue
  sid,ss=struct.unpack_from('<HH',data,pos);pos+=4
  if pos+ss-2!=i+k:continue
  st=data[pos:i+k];end=i+k;u_ch,u_sz,u_k=struct.unpack_from('<IIH',data,end);assert u_ch==1 and u_sz==u_k+2
  upd=data[end+10:end+10+u_k];x=st.index(0,18)+1+8;x=st.index(0,x)+2;team,squad,group,health=struct.unpack_from('<BBBf',st,x)
  result.append({'name':m[1].decode('cp1251'),'offset':hex(i),'version':v,'script_version':sv,'state_sha':hashlib.sha256(st).hexdigest(),'update_sha':hashlib.sha256(upd).hexdigest(),'state_len':len(st),'update_len':len(upd),'raw_health_state':health,'raw_health_update':struct.unpack_from('<f',upd,2)[0],'update_message':struct.unpack_from('<H',upd)[0],'update_health_bytes':upd[2:6].hex(),'state_health_bytes':st[x+3:x+7].hex()})
 assert len(result)==1;return result[0]
want=['spawns/all.spawn','scripts/intro_dream.script','scripts/binders/bind_actor.script','config/creatures/actor.ltx','configs/creatures/actor.ltx','scripts/zvezdochet_dialog.script','scripts/buusty_dialog.script','scripts/arhara_dialog.script','scripts/dialogs.script','config/gameplay/dialogs_escape.xml','config/gameplay/dialogs_arhara.xml','scripts/new_spawn.script','scripts/xr_effects.script'];found={}
for name in ('gamedata.db_adata_0','gamedata.db_bdata_0','gamedata.db_cdata_0'):
 path=orig/name;rows,mode,hs=index(path);print(name,'validated',len(rows),'header records',mode,hs,file=sys.stderr)
 for n in want:
  if n in rows:
   data=extract(path,rows[n]);dest=d/'gamedata'/n.replace('config/','configs/',1);found[n]={'archive':name,'record':rows[n],'sha256':hashlib.sha256(data).hexdigest(),'bytes':len(data),'dev_sha256':hashlib.sha256(dest.read_bytes()).hexdigest() if dest.is_file() else None,'dev_byte_exact':dest.is_file() and dest.read_bytes()==data}
   if n=='spawns/all.spawn':found[n]['original_actor']=actor_packet(data);found[n]['dev_actor']=actor_packet(dest.read_bytes());found[n]['actor_packet_exact_old_vs_dev']=all(found[n]['original_actor'][k]==found[n]['dev_actor'][k] for k in ('state_sha','update_sha','version','script_version','raw_health_update','raw_health_state'))
   # Emit only narrow text excerpts and raw metadata; original data is never written.
   if n.endswith('intro_dream.script'):found[n]['original_intro_lines']=data.decode('cp1251',errors='replace').splitlines()
   if n.endswith('dialog.script') or n.endswith('dialogs.script') or n.endswith('dialogs_escape.xml') or n.endswith('dialogs_arhara.xml'):
    lines=data.decode('cp1251',errors='replace').splitlines();found[n]['relevant_firstquest_lines']=[{'line':i+1,'text':x.strip()} for i,x in enumerate(lines) if ('zvezdochet' in x.lower() and any(k in x.lower() for k in ('medkit','start','talk','first')))][:45]
   if n.endswith('actor.ltx'):found[n]['original_health_config_lines']=[x for x in data.decode('cp1251',errors='replace').splitlines() if re.match(r'^\s*(satiety_health_v|radiation_health_v|health_restore_v|health_v|limping_health_begin|limping_health_end)\s*=',x)]
print(json.dumps(found,indent=2,ensure_ascii=True))

