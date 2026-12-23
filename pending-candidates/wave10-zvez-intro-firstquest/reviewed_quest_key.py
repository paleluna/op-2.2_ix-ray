"""Root-only, one actual numbered talk key after explicit review of real current screenshot.
Never calls game APIs, never selects from guessed phrase IDs, only writes token/step/key
command the running disposable native fixture may consume once.
"""
import argparse, hashlib, importlib.util, json, os, re, time
from pathlib import Path
from zvez_talk_probe_installer import req,sha,paths,gate_path,gate_bytes
spec=importlib.util.spec_from_file_location('capture_support',Path(__file__).with_name('collect-zvez-talk-capture.py'))
capture_support=importlib.util.module_from_spec(spec);spec.loader.exec_module(capture_support)
def inspect(dev,state,step):
    meta=json.loads((state/'manifest.json').read_text(encoding='utf-8'))
    req(meta.get('allow_reviewed_quest_keys') and meta.get('capture') and meta.get('disposable_no_save') and meta['game_root']==str(dev),'not matching reviewed disposable session')
    binder,module,evidence=paths(dev,meta['tag'])
    req(sha(binder.read_bytes())==meta['binder_after'] and sha(module.read_bytes())==meta['module_sha256'],'fixture not applied or changed')
    req(gate_path(evidence).read_bytes()==gate_bytes(meta['session_token']),'actual second-sync gate missing')
    data=evidence.read_bytes();req(data.splitlines()[0]==('OP22_ZVEZ_TALK_SESSION='+meta['session_token']).encode(),'probe header mismatch')
    text=data.decode('ascii')
    captures=re.findall(r'QUEST_UI_CAPTURE step=(\d+) epoch=(\d+) frame=(\d+) partner_id=(\d+) tag=(\w+)',text)
    req(captures and captures[-1][0]==str(step) and [int(x[0]) for x in captures]==list(range(1,step+1)),'not the latest unambiguous actual capture')
    req('QUEST_NUMBER_PRESS step='+str(step)+' ' not in text and 'QUEST_INPUT_FINISHED' not in text and 'QUEST_INPUT_STOP' not in text,'step already consumed or quest ended')
    s,epoch,frame,partner,tag=captures[-1];req(tag==meta['tag'],'wrong actual capture tag')
    before=(state/'screenshots-before.json').read_bytes();req(sha(before)==meta['screenshots_before_sha256'],'snapshot SHA mismatch')
    inv=json.loads(before);root=(dev/'_appdata_ixray_/screenshots').resolve(strict=True);req(root.is_relative_to(dev),'screenshot path escaped')
    used=set()
    for x in (state/'quest_captures').glob('*/capture.json'):
        v=json.loads(x.read_text(encoding='utf-8'));used.add(v['source'])
    candidates=[]
    for f in root.iterdir():
        if not (f.is_file() and f.name.startswith('ss_') and f.suffix.lower() in ('.jpg','.png','.tga') and f.name not in inv):continue
        real=f.resolve(strict=True);req(real.is_relative_to(root),'escaped screenshot')
        rel=real.relative_to(dev).as_posix()
        if rel in used:continue
        st=real.stat()
        if int(epoch)-1<=st.st_mtime_ns/1e9<=int(epoch)+12:candidates.append((real,st,rel))
    req(len(candidates)==1,'latest actual capture missing or ambiguous: '+str([x[0].name for x in candidates]))
    f,st,rel=candidates[0];b=f.read_bytes();req(len(b)==st.st_size and f.stat().st_mtime_ns==st.st_mtime_ns,'screenshot changed during read')
    dims=capture_support.image_dimensions(b,f.suffix.lower());req(dims==(1920,1200),'unexpected game render dimensions')
    return meta,{'step':step,'request_epoch':int(epoch),'request_frame':int(frame),'partner_id':int(partner),'tag':tag,'source':rel,'source_mtime_ns':st.st_mtime_ns,'bytes':len(b),'sha256':sha(b),'dimensions':list(dims),'copy_name':'review'+f.suffix.lower()},b
def save_capture(dev,state,step):
    meta,m,b=inspect(dev,state,step)
    d=state/'quest_captures'/str(step);d.mkdir(parents=True,exist_ok=False)
    (d/m['copy_name']).write_bytes(b);req(sha((d/m['copy_name']).read_bytes())==m['sha256'],'capture copy failed')
    (d/'capture.json').write_text(json.dumps(m,indent=2),encoding='utf-8')
    print(json.dumps({**m,'review_path':str(d/m['copy_name']),'must_visually_review_numbered_original_dialog_choice':True},indent=2))
def select(dev,state,step,key,reviewed_sha):
    d=state/'quest_captures'/str(step);m=json.loads((d/'capture.json').read_text(encoding='utf-8'))
    req(m['step']==step and m['sha256']==reviewed_sha and re.fullmatch(r'[0-9a-f]{64}',reviewed_sha),'reviewed image SHA mismatch')
    req(sha((d/m['copy_name']).read_bytes())==reviewed_sha,'reviewed copy changed')
    # Revalidate original bytes and state, and latest exact probe capture. Do not recapture.
    meta=json.loads((state/'manifest.json').read_text(encoding='utf-8'))
    req(meta.get('allow_reviewed_quest_keys') and meta.get('capture') and meta['game_root']==str(dev) and meta['tag']==m['tag'],'wrong reviewed session')
    binder,module,evidence=paths(dev,meta['tag'])
    req(sha(binder.read_bytes())==meta['binder_after'] and sha(module.read_bytes())==meta['module_sha256'] and gate_path(evidence).read_bytes()==gate_bytes(meta['session_token']),'fixture changed or not gated')
    text=evidence.read_text(encoding='ascii')
    caps=re.findall(r'QUEST_UI_CAPTURE step=(\d+) epoch=(\d+) frame=(\d+) partner_id=(\d+) tag=(\w+)',text)
    req(caps and caps[-1]==(str(step),str(m['request_epoch']),str(m['request_frame']),str(m['partner_id']),m['tag']),'stale screenshot not latest actual step')
    req('QUEST_NUMBER_PRESS step='+str(step)+' ' not in text and 'QUEST_INPUT_FINISHED' not in text and 'QUEST_INPUT_STOP' not in text,'step already consumed or quest ended')
    src=(dev/m['source']).resolve(strict=True);root=(dev/'_appdata_ixray_/screenshots').resolve(strict=True)
    req(src.is_relative_to(root) and src.stat().st_mtime_ns==m['source_mtime_ns'] and sha(src.read_bytes())==reviewed_sha,'source changed')
    req(time.time()-m['request_epoch']<52,'stale review; step timed out')
    cmd=evidence.parent/('op22_zvez_talk_'+meta['tag']+'_quest_'+str(step)+'.cmd')
    data=('OP22_ZVEZ_TALK_SESSION='+meta['session_token']+':QUEST_STEP='+str(step)+':KEY='+str(key)+':SHOT='+reviewed_sha+'\n').encode()
    with cmd.open('xb') as f:f.write(data)
    req(cmd.read_bytes()==data,'command write verification')
    print(json.dumps({'step':step,'reviewed_screenshot_sha256':reviewed_sha,'native_number_key':key,'status':'ROOT_REVIEWED_KEY_REQUEST_ONLY; await actual native press/release and state observation'},indent=2))
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',required=True,type=Path);p.add_argument('--state-dir',required=True,type=Path)
    p.add_argument('--step',required=True,type=int,choices=range(1,11));p.add_argument('--key',type=int,choices=range(1,10));p.add_argument('--reviewed-sha')
    g=p.add_mutually_exclusive_group(required=True);g.add_argument('--capture',action='store_true');g.add_argument('--select',action='store_true')
    a=p.parse_args();dev=a.game_root.resolve(strict=True);state=a.state_dir.resolve(strict=True)
    if a.capture:req(a.key is None and a.reviewed_sha is None,'capture first, inspect image, only then select');save_capture(dev,state,a.step)
    else:req(a.key is not None and a.reviewed_sha is not None,'explicit reviewed numbered key and image SHA required');select(dev,state,a.step,a.key,a.reviewed_sha)
if __name__=='__main__':main()

