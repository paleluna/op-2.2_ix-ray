"""Root-only gate release after actual disposable engine reaches its SECOND sync marker."""
from pathlib import Path
import argparse,hashlib,json,re,time
from native_hud_probe_installer import req,sha,paths,gate_path,gate_bytes

def release(dev,state,log,write):
    meta=json.loads((state/'manifest.json').read_text(encoding='utf-8'))
    req(meta['game_root']==str(dev) and meta.get('disposable_no_save'),'nonmatching disposable state')
    binder,module,evidence=paths(dev,meta['tag']); gate=gate_path(evidence)
    req(sha(binder.read_bytes())==meta['binder_after'] and sha(module.read_bytes())==meta['module_sha256'],'fixture not applied or changed')
    req(evidence.is_file(),'actor probe not loaded yet')
    token=meta['session_token']; req(re.fullmatch(r'[0-9a-f]{24}',token),'bad token')
    req(evidence.read_bytes().splitlines()[0]==('OP22_NATIVE_HUD_SESSION='+token).encode(),'probe header mismatch')
    snap=(state/'logs-before.json').read_bytes();req(sha(snap)==meta['logs_before_sha256'],'log inventory SHA mismatch')
    old=json.loads(snap); root=(dev/'_appdata_ixray_/logs').resolve(strict=True)
    req(log.is_file() and log.is_relative_to(root) and log.suffix.lower()=='.log' and log.name.startswith('ixray-') and log.name not in old,'not a new actual engine log')
    stat=log.stat();req(stat.st_ctime_ns>=meta['prepared_ns']-1000000000,'log predates fixture preparation')
    # Existing run logs contain two exact synchronization markers; first still loads HOM/world.
    data=log.read_bytes(); matches=[i+1 for i,l in enumerate(data.splitlines()) if l.strip()==b'* End of synchronization A[1] R[1]']
    req(len(matches)>=2,'waiting for second actual End of synchronization A[1] R[1]')
    req(not gate.exists(),'gate already present')
    report={'tag':meta['tag'],'engine_log':log.relative_to(dev).as_posix(),'observed_log_bytes':len(data),'observed_log_sha256':sha(data),'sync_marker_lines':matches,'released_epoch':time.time(),'gate_sha256':sha(gate_bytes(token))}
    if write:
        req(not (state/'sync-gate.json').exists(),'gate report exists')
        with (state/'sync-gate.json').open('x',encoding='utf-8') as f:json.dump(report,f,indent=2)
        with gate.open('xb') as f:f.write(gate_bytes(token))
        req(gate.read_bytes()==gate_bytes(token),'gate write verification')
    return report

def main():
    p=argparse.ArgumentParser();p.add_argument('--game-root',required=True,type=Path);p.add_argument('--state-dir',required=True,type=Path);p.add_argument('--engine-log',required=True,type=Path)
    g=p.add_mutually_exclusive_group(required=True);g.add_argument('--plan',action='store_true');g.add_argument('--release',action='store_true')
    a=p.parse_args();dev=a.game_root.resolve(strict=True);state=a.state_dir.resolve(strict=True);log=a.engine_log.resolve(strict=True)
    print(json.dumps(release(dev,state,log,a.release),indent=2))
if __name__=='__main__':main()
