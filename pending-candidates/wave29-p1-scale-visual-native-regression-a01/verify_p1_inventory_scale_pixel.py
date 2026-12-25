
"""Independent read-only P1 inventory scale pixel/native receipt audit, not a renderer."""
from pathlib import Path
import argparse,collections,hashlib,json,math,re,struct,zlib
R=Path(__file__).resolve().parents[2]
P=Path(__file__).resolve().parent
H=lambda b:hashlib.sha256(b).hexdigest()
prior=R/'docs/WAVE29_P0_UI_PROFILES_V5_WARM_ACTUAL_VISUAL_RAW_CFG_VERIFIED.json'
assert H(prior.read_bytes())=='d09b657bd9cffbd415796063895ad7ddb1e716090c508cb74687b6c9d6747a7c'
GEOMETRY={'baseline':{'profile':'default_medium','health':(143,72,152,173),'psy':(157,72,166,173),'radiation':(171,72,180,173)},'cancel':{'profile':'default_medium','health':(143,72,152,173),'psy':(157,72,166,173),'radiation':(171,72,180,173)},'apply':{'profile':'project_x_medium','health':(314,11,433,24),'psy':(314,32,433,44),'radiation':(314,51,433,64)}}
SCALE={'red_2':(1035,965,1232,979),'green_2':(1035,986,1232,1000),'yellow_2':(1035,1007,1232,1021),'red_3':(1119,697,1133,894),'green_3':(1140,697,1154,894),'yellow_3':(1161,697,1175,894),'red_21':(1035,902,1224,915),'green_21':(1035,923,1224,936),'yellow_21':(1035,944,1224,957)}
COLORS={'health':'red','psy':'green','radiation':'yellow'}
def checked(path,sha):
 data=path.read_bytes();assert H(data)==sha,(path,'actual hash mismatch');return data
def png(data):
 assert data[:8]==b'\x89PNG\r\n\x1a\n';i=8;z=[];header=None
 while i<len(data):
  n,t=struct.unpack_from('>I4s',data,i);assert i+12+n<=len(data);d=data[i+8:i+8+n];crc=struct.unpack_from('>I',data,i+8+n)[0];assert zlib.crc32(t+d)==crc;(i0,i)=(i,i+12+n)
  if t==b'IHDR':header=struct.unpack('>IIBBBBB',d)
  elif t==b'IDAT':z.append(d)
  elif t==b'IEND':break
 assert header is not None
 w,h,depth,color,compress,filtermode,inter=header;assert (w,h)==(1920,1080) and depth==8 and color in (2,6) and compress==filtermode==inter==0
 ch=3 if color==2 else 4;stride=w*ch;raw=zlib.decompress(b''.join(z));assert len(raw)==h*(stride+1)
 prev=bytearray(stride);rows=[]
 for y in range(h):
  off=y*(stride+1);mode=raw[off];assert mode<=4;r=bytearray(raw[off+1:off+1+stride])
  if mode:
   for x in range(stride):
    a=r[x-ch] if x>=ch else 0;bb=prev[x];c=prev[x-ch] if x>=ch else 0
    if mode==1:v=a
    elif mode==2:v=bb
    elif mode==3:v=(a+bb)//2
    else:
     v0=a+bb-c;d1=abs(v0-a);d2=abs(v0-bb);d3=abs(v0-c);v=a if d1<=d2 and d1<=d3 else bb if d2<=d3 else c
    r[x]=(r[x]+v)&255
  rows.append(r);prev=r
 return w,h,ch,rows
def crop(img,rect):
 w,h,ch,rows=img;x1,y1,x2,y2=rect;x1,x2=round(x1*w/1024),round(x2*w/1024);y1,y2=round(y1*h/768),round(y2*h/768);pixels=collections.Counter(tuple(rows[y][x*ch:x*ch+3]) for y in range(y1,y2) for x in range(x1,x2))
 red=sum(n for (r,g,b),n in pixels.items() if r>g+35 and r>b+35);green=sum(n for (r,g,b),n in pixels.items() if g>r+12 and g>b+20);yellow=sum(n for (r,g,b),n in pixels.items() if r>g+15 and g>b+23)
 return {'pixel_rect':[x1,y1,x2,y2],'population':sum(pixels.values()),'red_dominant':red,'green_dominant':green,'yellow_dominant':yellow,'top_rgb':pixels.most_common(5)}
def rows(text,tag):
 out=[]
 for l in text.splitlines():
  if tag+' ' not in l:continue
  t=l.split(tag+' ',1)[1];d={}
  for k,v in re.findall(r'([a-zA-Z0-9_]+)=([^ ]+)',t):assert k not in d;d[k]=v
  out.append(d)
 return out
def rect(s):return tuple(float(x) for x in s.split(','))
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--before-only',action='store_true');ap.add_argument('--probe',type=Path);ap.add_argument('--probe-sha');ap.add_argument('--log',type=Path);ap.add_argument('--log-sha')
 for k in GEOMETRY:ap.add_argument('--'+k,type=Path);ap.add_argument('--'+k+'-sha')
 a=ap.parse_args();prev=json.loads(prior.read_bytes());old={};after={};stat={}
 for phase,g in GEOMETRY.items():
  c=next(x for x in prev['captures'] if x['label']==phase+'_inventory');b=checked(Path(c['path']),c['sha256']);img=png(b);old[phase]={'sha256':c['sha256'],'crops':{k:crop(img,g[k]) for k in COLORS}}
  assert old[phase]['crops']['health']['red_dominant']==0 and old[phase]['crops']['psy']['green_dominant']==0
 if a.before_only:
  print(json.dumps({'status':'ACTUAL_V5_BEFORE_NATIVE_SCREENS_PIXEL_BASELINE_PROVEN','before':old},indent=2));return
 assert a.probe and a.probe_sha and a.log and a.log_sha
 probe=checked(a.probe,a.probe_sha).decode('utf-8',errors='replace');log=checked(a.log,a.log_sha).decode('cp1251',errors='replace')
 assert '[autotest] frames=300 errors=0' in log and '[autotest] RESULT: PASS' in log
 assert not any('ui_scale_' in l.lower() and any(x in l.lower() for x in ("can't find texture","not existing","missing texture","not found","failed")) for l in log.splitlines())
 assert not any(x in log for x in ('[LUA] Error','FATAL ERROR')) and 'P0_INCONCLUSIVE' not in probe and 'PASS_WARM_CANCEL_APPLY' in probe
 scale=rows(probe,'P1_ACTUAL_SCALE_ATLAS');assert len(scale)==27
 inst=rows(probe,'P1_ACTUAL_SCALE_INSTANCE');assert len(inst)==9
 captures=rows(probe,'P0_CAPTURE');assert len(captures)==10
 # Exact original condition/placement invariants, no synthetic repair or damage.
 actor=[l.split('P0_NATIVE_ACTOR_STATE ',1)[1].split(' ',1)[1] for l in probe.splitlines() if 'P0_NATIVE_ACTOR_STATE ' in l]
 assert len(actor)>=7 and len(set(actor))==1 and '6033:wpn_pm:0.59999973' in actor[0] and '6034:wpn_toz34_short:0.38039199' in actor[0]
 for phase,g in GEOMETRY.items():
  pscale=[x for x in scale if x['phase']==phase];assert len(pscale)==9 and len(set(t['id'] for t in pscale))==9
  for x in pscale:assert x['file']==r'ui\ui_inventory2' and rect(x['rect'])==SCALE[x['id'][len('ui_scale_'):]]
  pinst=[x for x in inst if x['phase']==phase];assert len(pinst)==3 and {x['type'] for x in pinst}==set(COLORS);capture=next(x for x in captures if x['label']==phase+'_inventory')
  vital={}
  for x in pinst:
   k=x['type'];assert x['profile']==g['profile'] and x['frame']==capture['frame'] and rect(x['native_rect'])==g[k]
   family='2' if phase=='apply' else '3';assert rect(x['atlas_rect'])==SCALE[COLORS[k]+'_'+family]
   v=float(x['actor_vital']);assert math.isfinite(v) and 0<=v<=1.001;vital[k]=v
   if x['actual_target']!='unexported':assert abs(float(x['actual_target'])-v*100)<.3
  path=getattr(a,phase);sha=getattr(a,phase+'_sha');assert path and sha
  b=checked(path,sha);img=png(b);after[phase]={'path':str(path),'sha256':sha,'capture_frame':int(capture['frame']),'actor_vitals':vital,'crops':{k:crop(img,g[k]) for k in COLORS}}
  red=after[phase]['crops']['health']['red_dominant'];green=after[phase]['crops']['psy']['green_dominant']
  stat[phase]={'red_fill_evidence':red>0 if vital['health']>.05 else None,'green_fill_evidence':green>0 if vital['psy']>.05 else None,'radiation_zero_not_required_yellow':vital['radiation']<.01}
 visual=all(x['red_fill_evidence'] is True and x['green_fill_evidence'] is True for x in stat.values())
 print(json.dumps({'status':'PASS_EXACT_NATIVE_SCALE_AND_POSITIVE_RED_GREEN_PIXEL_EVIDENCE_VISUAL_REVIEW_REQUIRED' if visual else 'PARTIAL_EXACT_NATIVE_SCALE_BUT_PIXEL_EVIDENCE_INSUFFICIENT','probe_sha256':a.probe_sha,'native_log_sha256':a.log_sha,'before':old,'after':after,'pixel_flags':stat,'scope':'Pixel classifier is supporting evidence, not claim full image parity; actual PNG hash/time/capture list must be independently bound by runner. Zero radiation may remain empty; no forced values.'},indent=2))
if __name__=='__main__':main()
