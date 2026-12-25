import sys,struct,pathlib
def key(data,iterations,ts,es):
    def rng(seed):
        while 1:
            seed=(0x08088405*seed+1)&0xffffffff
            yield seed>>24
    g=rng(ts); a=list(range(256))
    for _ in range(iterations):
        j=next(g);k=next(g)
        while j==k:k=next(g)
        a[j],a[k]=a[k],a[j]
    inv=[0]*256
    for i,c in enumerate(a):inv[c]=i
    return bytes(inv[c^r] for c,r in zip(data,rng(es)))
N,F,T,R,C=4096,60,627,626,314
lens=[3]+[4]*3+[5]*8+[6]*12+[7]*24+[8]*16
codes=[0]*256; bits=[0]*256;start=0
for c,n in enumerate(lens):
    end=start+(1<<(8-n))
    codes[start:end]=[c]*(end-start);bits[start:end]=[n]*(end-start);start=end
assert start==256
def lzh(data):
    size=struct.unpack_from('<I',data)[0]
    if not 0<size<=8*1024*1024: raise ValueError(f'implausible {size}')
    freq=[0]*(T+1);son=[0]*T;prnt=[0]*(T+C)
    for i in range(C):freq[i]=1;son[i]=i+T;prnt[i+T]=i
    i=0
    for j in range(C,T):
        freq[j]=freq[i]+freq[i+1];son[j]=i;prnt[i]=prnt[i+1]=j;i+=2
    freq[T]=65535;prnt[R]=0
    pos=32
    def getbit():
        nonlocal pos
        if pos>=8*len(data):raise EOFError
        ret=(data[pos>>3]>>(7-(pos&7)))&1;pos+=1;return ret
    def update(c):
        if freq[R]==0x4000:
            j=0
            for i in range(T):
                if son[i]>=T:
                    freq[j]=(freq[i]+1)//2;son[j]=son[i];j+=1
            i=0
            for j in range(C,T):
                f=freq[i]+freq[i+1];k=j-1
                while f<freq[k]:k-=1
                k+=1
                freq[k+1:j+1]=freq[k:j];freq[k]=f
                son[k+1:j+1]=son[k:j];son[k]=i;i+=2
            for i in range(T):
                k=son[i];prnt[k]=i
                if k<T:prnt[k+1]=i
        c=prnt[c+T]
        while True:
            k=freq[c]+1;freq[c]=k;l=c+1
            if k>freq[l]:
                l+=1
                while k>freq[l]:l+=1
                l-=1
                freq[c],freq[l]=freq[l],k
                i=son[c];prnt[i]=l
                if i<T:prnt[i+1]=l
                j=son[l];son[l]=i;prnt[j]=c
                if j<T:prnt[j+1]=c
                son[c]=j;c=l
            c=prnt[c]
            if c==0:break
    out=bytearray();w=bytearray(b' '*(N-F)+bytes(F));r=N-F
    while len(out)<size:
        c=son[R]
        while c<T:c=son[c+getbit()]
        c-=T;update(c)
        if c<256:out.append(c);w[r]=c;r=(r+1)&4095
        else:
            i=0
            for _ in range(8):i=(i<<1)|getbit()
            z=codes[i]<<6
            for _ in range(bits[i]-2):i=(i<<1)|getbit()
            z|=i&63;l=c-253
            for k in range(l):
                v=w[(r-z-1)&4095];out.append(v);w[r]=v;r=(r+1)&4095
        if len(out)>size:raise ValueError('overflow')
    return out
def records(data,total):
    pos=0
    files={}
    while pos<len(data):
        size=struct.unpack_from('<H',data,pos)[0];pos+=2
        if not 16<=size<=1024 or pos+size>len(data):raise ValueError('record size')
        n,m,crc=struct.unpack_from('<III',data,pos)
        name=data[pos+12:pos+size-4].decode('cp1251').replace('\\','/').lower()
        ptr=struct.unpack_from('<I',data,pos+size-4)[0]
        if ptr+m>total or (not name) or '\0' in name:raise ValueError(f'record pointer {name} {ptr} {m}')
        files[name]=(n,m,crc,ptr);pos+=size
    if len(files)<4:raise ValueError('too few')
    return files
def index(fn):
    total=fn.stat().st_size
    with fn.open('rb') as f:
        p=0
        while p+8<=total:
            f.seek(p);typ,m=struct.unpack('<II', f.read(8))
            if p+8+m>total:raise ValueError(f'bad chunk {typ:x} {m}')
            if typ&0x7fffffff==1:
                if m>2*1024*1024:raise ValueError('oversize metadata')
                d=f.read(m);break
            p+=8+m
        else: raise ValueError('no metadata chunk')
    for kind,src in (('raw',d),('ru',key(d,2048,20091958,20031955)),('ww',key(d,1024,6011979,24031979))):
        try:return kind,records(lzh(src) if typ>>31 else src,total)
        except (ValueError,EOFError,IndexError,struct.error) as e:
            print(fn.name,kind,'FAILED',e)
    raise RuntimeError('no valid index')
