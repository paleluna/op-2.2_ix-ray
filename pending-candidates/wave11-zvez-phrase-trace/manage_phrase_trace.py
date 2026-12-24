#!/usr/bin/env python3
"""Gate and reviewed normal number-key command controller for an isolated fresh trace run."""
from pathlib import Path
import argparse,importlib.util,json,re,sys,time
from prepare_phrase_trace import H,R,req,sha,HF,REL,MOD,XML,ORIG,ACTOR,SCHEMA,MODE_SAFE,MOVIE,MOVIE_SHA,INTRO_SHA,PARAMS,PAUSE_BEFORE,put_new
spec=importlib.util.spec_from_file_location('capture_support',R/'pending-candidates/wave10-zvez-intro-firstquest/collect-zvez-talk-capture.py');helper=importlib.util.module_from_spec(spec);spec.loader.exec_module(helper)
def sess(dev,tag):
    mpath=dev/('_appdata_ixray_ztrace_'+tag)/'ztrace_manifest.json';m=json.loads(mpath.read_bytes());req(m['tag']==tag and m['game_root']==str(dev) and m['disposable_no_save'],'wrong exact isolated session')
    app,scripts,configs,cfg=[(dev/m[k]).resolve(strict=True) for k in ('app','scripts','configs','fsgame')]
    for p in (app,scripts,configs,cfg):req(p.parent==dev,'fixture path escape')
    req(HF(scripts/REL)==m['binder_after'] and HF(scripts/MOD)==m['module_sha256'] and HF(configs/XML)==m['xml_after'] and m['schema_sha'] in (SCHEMA,MODE_SAFE) and HF(scripts/'m_netpk.script')==m['schema_sha'] and HF(configs/MOVIE)==MOVIE_SHA and HF(scripts/'intro_dream.script')==INTRO_SHA and HF(cfg)==m['config_sha256'],'isolated fixture changed')
    if m.get('no_pause_on_load'):req(HF(dev/'gamedata/configs'/PARAMS)==PAUSE_BEFORE==m['pause_before_sha'] and HF(configs/PARAMS)==m['pause_after_sha'],'original/isolated pause option changed')
    ev=app/('op22_zvez_talk_'+tag+'.probe');gate=ev.with_suffix('.gate');prefix='OP22_ZVEZ_TALK_SESSION='+m['session_token'];data=ev.read_bytes();req(data.splitlines()[0]==prefix.encode(),'actual session token mismatch')
    return m,app,ev,gate,prefix,data.decode('ascii')
def gate_release(dev,tag,log):
    m,app,ev,gate,prefix,text=sess(dev,tag);req(not gate.exists(),'gate already released')
    log=log.resolve(strict=True);req(log.is_relative_to((app/'logs').resolve(strict=True)) and log.name.startswith('ixray-') and log.suffix.lower()=='.log','wrong isolated actual engine log')
    req(log.stat().st_ctime_ns>=m['prepared_ns']-1000000000,'stale engine log');b=log.read_bytes();rows=[i+1 for i,line in enumerate(b.splitlines()) if line.strip()==b'* End of synchronization A[1] R[1]'];req(len(rows)>=2,'waiting for actual second sync')
    g=(prefix+':SYNC_OK\n').encode();put_new(gate,g);out={'engine_log':log.relative_to(dev).as_posix(),'observed_log_sha256':sha(b),'sync_marker_lines':rows,'gate_sha256':sha(g),'released_epoch':time.time()};put_new(app/'sync_gate.json',json.dumps(out,indent=2).encode('ascii'));print(json.dumps(out,indent=2))
def requests(text,tag):
    r=[]
    for line in text.splitlines():
        a=re.search(r'DIAGNOSTIC_CAPTURE phase=INTRO epoch=(\d+) frame=(\d+) ok=true',line)
        b=re.search(r'CAPTURE_REQUEST phase=OPEN epoch=(\d+) frame=(\d+) tag=(\w+)',line)
        c=re.search(r'QUEST_UI_CAPTURE step=(\d+) epoch=(\d+) frame=(\d+) partner_id=(\d+) tag=(\w+)',line)
        if a:r.append({'type':'INTRO','epoch':int(a[1]),'frame':int(a[2])})
        if b:req(b[3]==tag,'open tag mismatch');r.append({'type':'OPEN','epoch':int(b[1]),'frame':int(b[2])})
        if c:req(c[5]==tag,'quest tag mismatch');r.append({'type':'QUEST','step':int(c[1]),'epoch':int(c[2]),'frame':int(c[3]),'partner_id':int(c[4])})
    req(all(a['frame']<b['frame'] and a['epoch']<=b['epoch'] for a,b in zip(r,r[1:])),'native capture order mismatch');return r

def latest(dev,tag,step):
    m,app,ev,gate,prefix,text=sess(dev,tag);req(gate.read_bytes()==(prefix+':SYNC_OK\n').encode(),'actual sync gate not authorized')
    r=requests(text,tag);q=[x for x in r if x['type']=='QUEST'];req(q and q[-1]['step']==step and [x['step'] for x in q]==list(range(1,step+1)),'not latest exact native quest step')
    req('QUEST_NUMBER_PRESS step='+str(step)+' ' not in text and 'QUEST_INPUT_FINISHED' not in text and 'QUEST_INPUT_STOP' not in text,'step consumed or stopped')
    return m,app,ev,prefix,r,q[-1],text

def capture(dev,tag,step):
    m,app,ev,prefix,r,q,text=latest(dev,tag,step);req(r[-1]==q,'fresh quest not latest capture')
    root=(app/'screenshots').resolve(strict=True);pics=[]
    for f in root.iterdir():
        if not (f.is_file() and f.name.startswith('ss_') and f.suffix.lower() in ('.jpg','.png','.tga')):continue
        real=f.resolve(strict=True);req(real.is_relative_to(root),'screenshot path escape');s=real.stat()
        seq=re.search(r'_(\d+)\.(?:png|jpg|tga)$',real.name,re.I);req(seq is not None,'not a Wave11 async native screenshot with sequence')
        pics.append((int(seq[1]),s.st_mtime_ns,real.name,real,s.st_size))
    # AsyncScreenshotService.cpp:38,156 starts sequence=0 and increments each
    # actual normal capture; use exact sequence if Windows mtimes share one second.
    pics.sort();req(len(pics)==len(r),'actual render screenshot count ambiguous or pending: '+str([x[2] for x in pics]));req([x[0] for x in pics]==list(range(1,len(r)+1)),'ambiguous or unexplained extra native capture sequence')
    for request,pic in zip(r,pics):req(request['epoch']-1<=pic[1]/1e9<=request['epoch']+12,'render screenshot outside actual request time')
    seq,mt,name,f,size=pics[-1];b=f.read_bytes();req(len(b)==size and f.stat().st_mtime_ns==mt,'image changed during read');dims=helper.image_dimensions(b,f.suffix.lower());req(dims==(1920,1200),'unexpected actual render size')
    d=app/'reviewed_captures'/str(step);d.mkdir(parents=True,exist_ok=False);copy=d/('review'+f.suffix.lower());put_new(copy,b)
    record={**q,'sha256':sha(b),'source':f.relative_to(dev).as_posix(),'source_mtime_ns':mt,'native_sequence':seq,'dimensions':list(dims),'copy':copy.name};put_new(d/'capture.json',json.dumps(record,ensure_ascii=True,indent=2).encode('ascii'));print(json.dumps({**record,'review_path':str(copy),'visual_review_required':True},ensure_ascii=True,indent=2))

def select(dev,tag,step,key,reviewed):
    m,app,ev,prefix,r,q,text=latest(dev,tag,step);d=app/'reviewed_captures'/str(step);rec=json.loads((d/'capture.json').read_bytes())
    req(all(rec[k]==q[k] for k in q) and rec['sha256']==reviewed and re.fullmatch(r'[0-9a-f]{64}',reviewed),'stale/wrong review');req(HF(d/rec['copy'])==reviewed,'review capture changed');src=(dev/rec['source']).resolve(strict=True);req(src.is_relative_to((app/'screenshots').resolve(strict=True)) and src.stat().st_mtime_ns==rec['source_mtime_ns'] and HF(src)==reviewed,'actual source capture changed');req(time.time()-q['epoch']<50,'stale capture')
    cmd=ev.parent/('op22_zvez_talk_'+tag+'_quest_'+str(step)+'.cmd');data=(prefix+':QUEST_STEP='+str(step)+':KEY='+str(key)+':SHOT='+reviewed+'\n').encode();put_new(cmd,data);print('ROOT_REVIEWED_NORMAL_KEY_ONLY step='+str(step)+' key='+str(key))

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',type=Path,required=True);p.add_argument('--tag',required=True);p.add_argument('--engine-log',type=Path);p.add_argument('--step',type=int,choices=range(1,11));p.add_argument('--key',type=int,choices=range(1,10));p.add_argument('--reviewed-sha');g=p.add_mutually_exclusive_group(required=True);g.add_argument('--release',action='store_true');g.add_argument('--capture',action='store_true');g.add_argument('--select',action='store_true');a=p.parse_args();dev=a.game_root.resolve(strict=True);req(dev.name.casefold().endswith(' dev') and re.fullmatch(r'[a-z0-9_]{1,16}',a.tag),'unsafe DEV/tag')
    if a.release:req(a.engine_log is not None,'actual isolated log required');gate_release(dev,a.tag,a.engine_log)
    elif a.capture:req(a.step and not a.key and not a.reviewed_sha,'capture before visual review');capture(dev,a.tag,a.step)
    else:req(a.step and a.key and a.reviewed_sha,'explicit actual image visual review required');select(dev,a.tag,a.step,a.key,a.reviewed_sha)
if __name__=='__main__':main()
