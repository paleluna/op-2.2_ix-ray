#!/usr/bin/env python3
"""Review the exact latest actual native screenshot before one scoped ordinary input; no game launch."""
from pathlib import Path
import argparse,importlib.util,json,re,time
from prepare_intended_route import R,require,sha,hf,session,put_new
spec=importlib.util.spec_from_file_location('capture_support',R/'pending-candidates/wave10-zvez-intro-firstquest/collect-zvez-talk-capture.py');helper=importlib.util.module_from_spec(spec);spec.loader.exec_module(helper)

def requests(text,tag):
 out=[]
 for l in text.splitlines():
  a=re.fullmatch(r'CAPTURE label=(\w+) epoch=(\d+) frame=(\d+) tag=(\w+)',l)
  b=re.fullmatch(r'INTENDED_UI_CAPTURE step=(\d+) label=(\w+) epoch=(\d+) frame=(\d+) tag=(\w+)',l)
  if a:require(a[4]==tag,'wrong passive native capture tag');out.append({'type':'PASSIVE','label':a[1],'epoch':int(a[2]),'frame':int(a[3])})
  if b:require(b[5]==tag,'wrong intended native capture tag');out.append({'type':'INTENDED','step':int(b[1]),'label':b[2],'epoch':int(b[3]),'frame':int(b[4])})
 require(all(a['frame']<b['frame'] and a['epoch']<=b['epoch'] for a,b in zip(out,out[1:])),'native capture request order mismatch');return out

def latest(dev,tag,copy,step):
 app,m,ev,gate,header=session(dev,tag,copy);require(m.get('drive_intended_route') and not m.get('passive_only'),'not exact root-enabled intended controller')
 require(gate.read_bytes()==(header+':SYNC_OK\n').encode(),'actual sync gate not accepted');text=ev.read_text(encoding='ascii');require('INTENDED_SEGMENT_START stage=corpse ' in text and 'INTENDED_HEALTHY_SEED_RELOAD ' in text,'actual intended stage or low-health original-medkit phase absent')
 require('CONTROL_PASS ' not in text and 'CONTROL_PARTIAL ' not in text,'actual controller ended');r=requests(text,tag);q=[x for x in r if x['type']=='INTENDED'];require(q and q[-1]['step']==step and [x['step'] for x in q]==list(range(1,step+1)),'not the latest native review step')
 require('INTENDED_REVIEWED_COMMAND step='+str(step)+' ' not in text and r[-1]==q[-1],'already consumed or not latest capture');return app,m,header,r,q[-1]

def capture(dev,tag,copy,step):
 app,m,header,r,q=latest(dev,tag,copy,step);root=(app/'screenshots').resolve(strict=True);pics=[]
 for f in root.iterdir():
  if not (f.is_file() and f.name.startswith('ss_') and f.suffix.lower() in ('.jpg','.png','.tga')):continue
  real=f.resolve(strict=True);require(real.is_relative_to(root),'screenshot path escape');s=real.stat();seq=re.search(r'_(\d+)\.(?:png|jpg|tga)$',real.name,re.I);require(seq is not None,'not exact native async screenshot sequence');pics.append((int(seq[1]),s.st_mtime_ns,real,s.st_size))
 pics.sort();require(len(pics)==len(r) and [x[0] for x in pics]==list(range(1,len(r)+1)),'actual native capture count/sequence ambiguous or pending')
 for request,pic in zip(r,pics):require(request['epoch']-1<=pic[1]/1e9<=request['epoch']+12,'native screenshot outside request time')
 seq,mt,f,size=pics[-1];b=f.read_bytes();require(len(b)==size and f.stat().st_mtime_ns==mt,'image changed during read');dims=helper.image_dimensions(b,f.suffix.lower());require(dims==(1920,1200),'actual render resolution unexpected')
 d=app/'intended_reviewed_captures'/str(step);d.mkdir(parents=True,exist_ok=False);copy_path=d/('review'+f.suffix.lower());put_new(copy_path,b)
 rec={**q,'sha256':sha(b),'source':f.relative_to(dev).as_posix(),'source_mtime_ns':mt,'native_sequence':seq,'dimensions':list(dims),'copy':copy_path.name};put_new(d/'capture.json',json.dumps(rec,ensure_ascii=True,indent=2).encode('ascii'));print(json.dumps({**rec,'review_path':str(copy_path),'visual_review_required':True},ensure_ascii=True,indent=2))

def allowed(label,action):
 if label=='CORPSE_LOOT':
  m=re.fullmatch(r'TAKEALL,(\d+),(\d+)',action);return bool(m and 0<=int(m[1])<=1023 and 0<=int(m[2])<=767)
 if label in ('CORPSE_CLOSE','SHOTGUN_CLOSE'):return action=='CLOSE'
 if label=='SHOTGUN_INVENTORY':return action=='INVENTORY'
 if label=='SHOTGUN_EQUIP':return action=='EQUIP'
 if label=='SHOTGUN_RELOAD':return action=='RELOAD'
 if label in ('SHOTGUN_UI','SHOTGUN_CONTEXT'):
  m=re.fullmatch(r'(SELECT|SLOT),(\d+),(\d+)',action);return bool(m and m[1]==('SELECT' if label=='SHOTGUN_UI' else 'SLOT') and 0<=int(m[2])<=1023 and 0<=int(m[3])<=767)
 if label=='BRIDGE_APPROACH':return action=='CONTINUE'
 if label=='FARM_CRATE':return action in ('EQUIP_PM','EQUIP_KNIFE','CRATE','RELOAD')
 if label=='FARM_PICKUP':return action=='PICKUP'
 if label in ('BRIDGE_TALK','DOCTOR_TALK'):return re.fullmatch(r'KEY[1-9]',action) is not None
 if label in ('HEAL_INVENTORY','POTION_INVENTORY'):return action=='INVENTORY'
 if label=='HEAL_CLOSE':return action=='CLOSE'
 if label in ('POTION_UI','POTION_CONTEXT','HEAL_UI','HEAL_CONTEXT'):
  m=re.fullmatch(r'(SELECT|USE),(\d+),(\d+)',action);return bool(m and m[1]==('SELECT' if label in ('POTION_UI','HEAL_UI') else 'USE') and 0<=int(m[2])<=1023 and 0<=int(m[3])<=767)
 return False

def select(dev,tag,copy,step,action,reviewed):
 app,m,header,r,q=latest(dev,tag,copy,step);d=app/'intended_reviewed_captures'/str(step);rec=json.loads((d/'capture.json').read_bytes())
 require(all(rec[k]==q[k] for k in q) and rec['sha256']==reviewed and re.fullmatch(r'[0-9a-f]{64}',reviewed),'stale/wrong review');require(hf(d/rec['copy'])==reviewed,'review capture changed');src=(dev/rec['source']).resolve(strict=True);require(src.is_relative_to((app/'screenshots').resolve(strict=True)) and src.stat().st_mtime_ns==rec['source_mtime_ns'] and hf(src)==reviewed,'actual source capture changed');require(time.time()-q['epoch']<75,'stale review');require(allowed(q['label'],action),'action not allowed at exact review label')
 cmd=app/('op22_early_'+tag+'_intended_'+str(step)+'.cmd');data=(header+':INTENDED_STEP='+str(step)+':LABEL='+q['label']+':ACTION='+action+':SHOT='+reviewed+'\n').encode();put_new(cmd,data);print('ROOT_VISUALLY_REVIEWED_SCOPED_NORMAL_INPUT step='+str(step)+' label='+q['label']+' action='+action)

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',type=Path,required=True);p.add_argument('--source-copy',type=Path,required=True);p.add_argument('--tag',required=True);p.add_argument('--step',required=True,type=int,choices=range(1,81));p.add_argument('--action');p.add_argument('--reviewed-sha');g=p.add_mutually_exclusive_group(required=True);g.add_argument('--capture',action='store_true');g.add_argument('--select',action='store_true');a=p.parse_args();dev=a.game_root.resolve(strict=True);copy=a.source_copy.resolve(strict=True);require(dev.name.casefold().endswith(' dev') and re.fullmatch(r'[a-z0-9_]{1,16}',a.tag),'unsafe DEV/tag')
 if a.capture:require(not a.action and not a.reviewed_sha,'capture before visual review');capture(dev,a.tag,copy,a.step)
 else:require(a.action and a.reviewed_sha,'explicit actual image visual review required');select(dev,a.tag,copy,a.step,a.action,a.reviewed_sha)
if __name__=='__main__':main()
