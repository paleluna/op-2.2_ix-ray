
"""DEV-only native Zvezdochet native ordinary-use fixture installer, CAS guarded. Plan doesn't write."""
from pathlib import Path
import argparse, hashlib, json, os, re, tempfile, time
MOD='op22_zvez_talk_probe'
REL=Path('gamedata/scripts/binders/bind_actor.script')
MODULE=Path('gamedata/scripts')/(MOD+'.script')
def req(v,msg):
    if not v:raise ValueError(msg)
def sha(b):return hashlib.sha256(b).hexdigest()
def replace_once(b,a,c,desc):
    req(b.count(a)==1,'expected unique '+desc);return b.replace(a,c,1)
def paths(dev,tag):
    req(dev.is_dir() and dev.name.casefold().endswith(' dev'),'DEV root only')
    req(re.fullmatch(r'[A-Za-z0-9_]{1,48}',tag or '') is not None,'invalid tag')
    binder=(dev/REL).resolve(strict=True);module=(dev/MODULE).resolve();output=(dev/'_appdata_ixray_'/('op22_zvez_talk_'+tag+'.probe')).resolve()
    for path in (binder,module,output):req(path.is_relative_to(dev),'escaped DEV')
    req(binder.is_file() and output.parent.is_dir(),'missing binder/appdata')
    return binder,module,output
def edit(before):
    for marker in (MOD.encode(),b'op22_native_hud_probe',b'op22_native_pda_probe',b'op22_scroll_ui_probe',b'op22_inventory_runtime_probe',b'op22_actor_events_runtime_probe',b'op22_info_disable_probe',b'op22_on_object_hit_observer',b'__op22_p_',b'__op22_suite_tick'):
        req(marker not in before,'existing fixture marker '+str(marker))
    nl=b'\r\n' if b'\r\n' in before else b'\n'
    anchor=b'\tamk.oau_watchdog = 0'+nl+b'\tamk.oau_reason=""'+nl+b'end'+nl
    after=replace_once(before,anchor,anchor[:-len(b'end'+nl)]+b'\t'+MOD.encode()+b'.tick(self.object,self)'+nl+b'end'+nl,'actor update tail')
    a=b'function actor_binder:net_destroy()'+nl
    return replace_once(after,a,a+b'\t'+MOD.encode()+b'.stop("actor_net_destroy")'+nl,'actor net_destroy')
def cas(path,data,expected):
    req(path.is_file() and sha(path.read_bytes())==expected,'CAS precheck '+str(path))
    with tempfile.NamedTemporaryFile(dir=path.parent,prefix='zvez-talk-',suffix='.tmp',delete=False) as f:
        temp=Path(f.name);f.write(data);f.flush();os.fsync(f.fileno())
    try:
        req(sha(path.read_bytes())==expected,'CAS final check '+str(path))
        os.replace(temp,path)
    finally:
        if temp.exists():temp.unlink()
    req(sha(path.read_bytes())==sha(data),'CAS result hash')
def screenshot_snapshot(dev):
    root=(dev/'_appdata_ixray_/screenshots').resolve()
    req(root.is_relative_to(dev),'screenshots escaped DEV')
    result={}
    if root.is_dir():
        for f in root.iterdir():
            if f.is_file() and f.name.startswith('ss_') and f.suffix.lower() in ('.jpg','.png','.tga'):
                s=f.stat();result[f.name]={'size':s.st_size,'mtime_ns':s.st_mtime_ns}
    return json.dumps(result,sort_keys=True,indent=2).encode()
def log_snapshot(dev):
    root=(dev/'_appdata_ixray_/logs').resolve(); req(root.is_relative_to(dev),'logs escaped DEV')
    result=sorted(f.name for f in root.glob('*.log') if f.is_file()) if root.is_dir() else []
    return json.dumps(result,sort_keys=True,indent=2).encode()
def gate_path(output):return output.with_suffix('.gate')
def gate_bytes(token):return ('OP22_ZVEZ_TALK_SESSION='+token+':SYNC_OK\n').encode()
def plan(dev,state,tag,delay,hold,capture=False,allow_use=False,allow_approach=False,allow_quest_keys=False):
    binder,module,output=paths(dev,tag)
    req(not state.exists() and not module.exists() and not output.exists() and not gate_path(output).exists() and not (output.parent/('op22_zvez_quest_'+tag+'.observe')).exists() and not any(output.parent.glob('op22_zvez_talk_'+tag+'_quest_*.cmd')),'state/module/evidence collision')
    req(not allow_quest_keys or (allow_use and capture),'reviewed quest input requires explicit capture and allow-use');req(not allow_approach or allow_use,'ordinary approach requires explicit allow-use and allow-approach');req(1000<=delay<=60000 and 2000<=hold<=30000 and (not capture or hold>=5000),'Delay/Hold outside allowed range (capture requires hold>=5000)')
    before=binder.read_bytes();after=edit(before)
    fixture=Path(__file__).with_name(MOD+'.script').read_bytes()
    token=sha((str(dev)+'|'+str(state)+'|'+tag+'|'+sha(before)).encode())[:24]
    for old,new in ((b'__OP22_TAG__',tag.encode()),(b'__OP22_TOKEN__',token.encode()),(b'__OP22_DELAY__',str(delay).encode()),(b'__OP22_HOLD__',str(hold).encode()),(b'__OP22_CAPTURE__',b'true' if capture else b'false'),(b'__OP22_ALLOW_USE__',b'true' if allow_use else b'false'),(b'__OP22_ALLOW_APPROACH__',b'true' if allow_approach else b'false'),(b'__OP22_ALLOW_QUEST_KEYS__',b'true' if allow_quest_keys else b'false')):
        fixture=replace_once(fixture,old,new,'template token')
    meta={'game_root':str(dev),'tag':tag,'delay_ms':delay,'hold_ms':hold,'binder_before':sha(before),'binder_after':sha(after),'module_sha256':sha(fixture),'evidence_rel':output.relative_to(dev).as_posix(),'disposable_no_save':True,'capture':capture,'allow_single_native_use':allow_use,'allow_ordinary_approach':allow_approach,'allow_reviewed_quest_keys':allow_quest_keys,'session_token':token,'prepared_ns':time.time_ns(),'logs_before_sha256':sha(log_snapshot(dev)),'screenshots_before_sha256':sha(screenshot_snapshot(dev)) if capture else None}
    return binder,module,output,before,after,fixture,meta
def apply(dev,state,tag,delay,hold,capture=False,allow_use=False,allow_approach=False,allow_quest_keys=False):
    binder,module,output,before,after,fixture,meta=plan(dev,state,tag,delay,hold,capture,allow_use,allow_approach,allow_quest_keys)
    state.mkdir(parents=True,exist_ok=False)
    (state/'binder.before').write_bytes(before);(state/'binder.after').write_bytes(after)
    (state/'manifest.json').write_text(json.dumps(meta,indent=2),encoding='utf-8')
    logs_before=log_snapshot(dev)
    req(sha(logs_before)==meta['logs_before_sha256'],'engine log list changed during plan/apply')
    (state/'logs-before.json').write_bytes(logs_before)
    if capture:
        screenshot_before=screenshot_snapshot(dev)
        req(sha(screenshot_before)==meta['screenshots_before_sha256'],'screenshot list changed between plan and apply')
        (state/'screenshots-before.json').write_bytes(screenshot_before)
    req(sha(binder.read_bytes())==meta['binder_before'] and not module.exists() and not output.exists() and not gate_path(output).exists(),'CAS conflict just before apply')
    with module.open('xb') as f:f.write(fixture)
    req(sha(module.read_bytes())==meta['module_sha256'],'module hash')
    try:cas(binder,after,meta['binder_before'])
    except Exception:
        if module.exists() and sha(module.read_bytes())==meta['module_sha256']:module.unlink()
        raise
    print(json.dumps(meta,indent=2))
def restore(dev,state):
    meta=json.loads((state/'manifest.json').read_text(encoding='utf-8'))
    req(meta['game_root']==str(dev) and meta['disposable_no_save']==True,'state/dev mismatch')
    binder,module,output=paths(dev,meta['tag'])
    before=(state/'binder.before').read_bytes();after=(state/'binder.after').read_bytes()
    req(sha(before)==meta['binder_before'] and sha(after)==meta['binder_after'],'state backup hash conflict')
    current=sha(binder.read_bytes())
    req(current in (meta['binder_before'],meta['binder_after']),'binder changed outside probe; no restore')
    if module.exists():req(sha(module.read_bytes())==meta['module_sha256'],'module changed; no restore')
    gate=gate_path(output)
    if gate.exists():req(gate.is_file() and gate.read_bytes()==gate_bytes(meta['session_token']),'gate changed; no restore')
    quest_commands=[]
    for i in range(1,11):
        q=output.parent/('op22_zvez_talk_'+meta['tag']+'_quest_'+str(i)+'.cmd')
        if q.exists():
            b=q.read_bytes();req(meta['allow_reviewed_quest_keys'] and re.fullmatch(rb'OP22_ZVEZ_TALK_SESSION='+meta['session_token'].encode()+rb':QUEST_STEP='+str(i).encode()+rb':KEY=[1-9]:SHOT=[0-9a-f]{64}\n',b),'quest command CAS conflict');quest_commands.append((q,b))
    if current==meta['binder_after']:cas(binder,before,current)
    if module.exists():
        req(sha(module.read_bytes())==meta['module_sha256'],'module CAS conflict')
        module.unlink()
    if gate.exists():
        req(gate.read_bytes()==gate_bytes(meta['session_token']),'gate CAS conflict')
        gate.unlink()
    for q,b in quest_commands:
        req(q.read_bytes()==b,'quest command changed before restore');q.unlink()
    req(sha(binder.read_bytes())==meta['binder_before'] and not module.exists() and not gate.exists() and not any(q.exists() for q,_ in quest_commands),'restore verification failed')
    print('RESTORED',meta['binder_before'],'module absent; evidence retained')
def main():
    p=argparse.ArgumentParser()
    p.add_argument('--game-root',required=True,type=Path);p.add_argument('--state-dir',required=True,type=Path)
    p.add_argument('--capture',action='store_true');p.add_argument('--allow-use',action='store_true');p.add_argument('--allow-approach',action='store_true');p.add_argument('--allow-quest-keys',action='store_true');p.add_argument('--tag');p.add_argument('--delay-ms',type=int,default=8000);p.add_argument('--hold-ms',type=int,default=7000);p.add_argument('--disposable-no-save',action='store_true')
    g=p.add_mutually_exclusive_group(required=True);g.add_argument('--plan',action='store_true');g.add_argument('--apply',action='store_true');g.add_argument('--restore',action='store_true')
    a=p.parse_args();dev=a.game_root.resolve(strict=True);state=a.state_dir.resolve()
    req(not state.is_relative_to(dev) and not dev.is_relative_to(state),'state must be separate from DEV')
    if a.plan or a.apply:req(a.disposable_no_save,'explicit disposable-no-save required')
    if a.plan:print(json.dumps(plan(dev,state,a.tag,a.delay_ms,a.hold_ms,a.capture,a.allow_use,a.allow_approach,a.allow_quest_keys)[-1],indent=2))
    elif a.apply:apply(dev,state,a.tag,a.delay_ms,a.hold_ms,a.capture,a.allow_use,a.allow_approach,a.allow_quest_keys)
    else:restore(dev,state)
if __name__=='__main__':main()
