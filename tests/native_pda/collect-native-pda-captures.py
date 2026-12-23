
"""Correlate only new game-render screenshots; never renames or deletes engine originals."""
from pathlib import Path
import argparse,hashlib,json,re,struct,zlib
PHASES=['QUESTS','MAP','DIARY','CONTACTS','RANKING','STATISTICS','ENCYCLOPEDIA']
def req(v,msg):
    if not v:raise ValueError(msg)
def sha(b):return hashlib.sha256(b).hexdigest()
def image_dimensions(data,ext):
    if ext=='.png':
        req(data.startswith(b'\x89PNG\r\n\x1a\n'),'invalid PNG signature')
        off=8;dims=None;ended=False
        while off+12<=len(data):
            size=struct.unpack_from('>I',data,off)[0];kind=data[off+4:off+8]
            req(off+12+size<=len(data),'truncated PNG chunk')
            payload=data[off+8:off+8+size]
            crc=struct.unpack_from('>I',data,off+8+size)[0]
            req(zlib.crc32(kind+payload)&0xffffffff==crc,'PNG CRC mismatch')
            if kind==b'IHDR':req(size==13,'invalid IHDR');dims=struct.unpack_from('>II',payload)
            off+=12+size
            if kind==b'IEND':ended=True;break
        req(dims and ended and off==len(data),'incomplete PNG')
        return dims
    if ext=='.jpg':
        req(data[:2]==b'\xff\xd8' and data[-2:]==b'\xff\xd9','invalid/truncated JPEG')
        at=2
        while at<len(data)-4:
            req(data[at]==0xff,'bad JPEG marker')
            while at<len(data) and data[at]==0xff:at+=1
            marker=data[at];at+=1
            req(marker!=0xda,'JPEG missing SOF')
            if marker in (0x01,0xd8) or 0xd0<=marker<=0xd7:continue
            n=struct.unpack_from('>H',data,at)[0]
            req(n>=2 and at+n<=len(data),'truncated JPEG segment')
            if marker in (0xc0,0xc1,0xc2,0xc3,0xc5,0xc6,0xc7,0xc9,0xca,0xcb,0xcd,0xce,0xcf):
                req(n>=8,'short JPEG frame')
                h,w=struct.unpack_from('>HH',data,at+3);return w,h
            at+=n
        raise ValueError('JPEG missing dimensions')
    if ext=='.tga':
        req(len(data)>18 and data[2] in (2,10) and data[16] in (24,32),'invalid TGA')
        w,h=struct.unpack_from('<HH',data,12)
        req(w and h,'invalid TGA dimensions')
        if data[2]==2:req(len(data)>=18+data[0]+w*h*(data[16]//8),'truncated uncompressed TGA')
        return w,h
    raise ValueError('unsupported engine screenshot extension')

def plan(dev,state):
    meta=json.loads((state/'manifest.json').read_text(encoding='utf-8'))
    req(meta.get('capture') and meta['game_root']==str(dev),'not matching capture-enabled fixture state')
    tag=meta['tag'];req(re.fullmatch(r'[A-Za-z0-9_]{1,48}',tag),'bad tag')
    before_bytes=(state/'screenshots-before.json').read_bytes()
    req(sha(before_bytes)==meta['screenshots_before_sha256'],'snapshot SHA mismatch')
    before=json.loads(before_bytes)
    evidence=(dev/meta['evidence_rel']).resolve(strict=True)
    req(evidence.is_relative_to(dev) and evidence.name=='op22_native_pda_'+tag+'.probe','bad evidence path')
    requests=[]
    for phase,epoch,frame,foundtag in re.findall(r'CAPTURE_REQUEST phase=(\w+) epoch=(\d+) frame=(\d+) tag=(\w+)',evidence.read_text(encoding='utf-8')):
        req(foundtag==tag,'wrong tag in evidence');requests.append((phase,int(epoch),int(frame)))
    # Gated/unavailable tabs are explicitly skipped; never fabricate a screenshot.
    phases=[p for p,_,_ in requests]
    req(phases and len(phases)==len(set(phases)) and phases==[p for p in PHASES if p in phases],'invalid/empty or out-of-order capture requests: '+str(requests))
    report=evidence.read_text(encoding='utf-8')
    for phase in phases:
        req(re.search(r'TAB_STATE phase='+phase+r' index=\d+ id=\w+ section=\w+',report) is not None,'missing native tab proof '+phase)
    req('NATIVE_PDA_DONE' in report,'probe still running or interrupted before terminal summary')
    req(all(a[1]<b[1] and a[2]<b[2] for a,b in zip(requests,requests[1:])),'nonmonotone native captures')
    root=(dev/'_appdata_ixray_/screenshots').resolve(strict=True)
    req(root.is_relative_to(dev),'screenshots escaped DEV')
    candidates=[]
    for f in root.iterdir():
        if not f.is_file() or f.name in before or not f.name.startswith('ss_') or f.suffix.lower() not in ('.jpg','.png','.tga'):continue
        real=f.resolve(strict=True);req(real.is_relative_to(root),'screenshot path escaped')
        st=f.stat()
        if requests[0][1]-1 <= st.st_mtime_ns/1e9 <= requests[-1][1]+meta['hold_ms']/1000+10:
            candidates.append((st.st_mtime_ns,f,st.st_size))
    candidates.sort(key=lambda t:(t[0],t[1].name))
    req(len(candidates)==len(requests),'ambiguous/partial new engine screenshot count '+str([x[1].name for x in candidates]))
    out=[]
    for (phase,epoch,frame),(mtime,p,size) in zip(requests,candidates):
        req(epoch-1<=mtime/1e9<=epoch+meta['hold_ms']/1000+10,'screenshot outside request window '+phase)
        data=p.read_bytes();s=p.stat()
        req(len(data)==size and s.st_mtime_ns==mtime and s.st_size==size,'screenshot changed during read')
        dims=image_dimensions(data,p.suffix.lower())
        req(dims==(1920,1200),'unexpected game render size '+str(dims))
        out.append({'phase':phase,'request_epoch':epoch,'request_device_frame':frame,'source':str(p.relative_to(dev)),'sha256':sha(data),'bytes':size,'mtime_ns':mtime,'dimensions':list(dims),'copy_name':tag+'_'+phase+p.suffix.lower(),'visual_check_required':True})
    return meta,out
def copy(dev,state,meta,files):
    target=(state/'captures').resolve()
    req(target.is_relative_to(state) and not target.exists(),'capture destination collision')
    # Revalidate all sources before writing; no user screenshot is changed.
    for f in files:
        p=(dev/f['source']).resolve(strict=True)
        req(p.is_relative_to(dev) and p.stat().st_mtime_ns==f['mtime_ns'] and p.stat().st_size==f['bytes'] and sha(p.read_bytes())==f['sha256'],'source changed')
    target.mkdir()
    for f in files:
        p=dev/f['source'];data=p.read_bytes();req(sha(data)==f['sha256'],'source changed during copy')
        dst=target/f['copy_name']
        with dst.open('xb') as o:o.write(data)
        req(sha(dst.read_bytes())==f['sha256'],'copied bytes mismatch')
    (target/'capture-manifest.json').write_text(json.dumps({'tag':meta['tag'],'files':files},indent=2),encoding='utf-8')
def main():
    p=argparse.ArgumentParser()
    p.add_argument('--game-root',required=True,type=Path);p.add_argument('--state-dir',required=True,type=Path)
    g=p.add_mutually_exclusive_group(required=True);g.add_argument('--plan',action='store_true');g.add_argument('--copy',action='store_true')
    a=p.parse_args();dev=a.game_root.resolve(strict=True);state=a.state_dir.resolve(strict=True)
    meta,files=plan(dev,state)
    if a.copy:copy(dev,state,meta,files)
    print(json.dumps({'capture_correlation':'exact correlated game-engine files for real captured tabs; visually inspect actual selected tab and contents; absent/skipped tabs remain partial','tag':meta['tag'],'files':files},indent=2))
if __name__=='__main__':main()
