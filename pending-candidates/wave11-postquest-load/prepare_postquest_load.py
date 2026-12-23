#!/usr/bin/env python3
"""Fresh IX-Ray postquest load-only probe; isolated scripts/appdata, exact source save. No engine launch."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,re,shutil,sys,time
HERE=Path(__file__).resolve().parent
REPO=HERE.parent.parent
sys.path.insert(0,str(REPO/'pending-candidates/native-multilingual-projection'))
from prepare_loc_runtime import require,put_new,tree_hash,no_engine,require_plain_tree,compile_only,config_bytes
sys.path.insert(0,str(REPO/'pending-candidates/isolated-load-option'));from prepare_load_option import pause_off,config_alias,REL as PARAMS,BEFORE as PAUSE_BEFORE
ACTOR='35899bb363462622fca8607acc449306bedd4a14bbddcf7d35483cbf29310c49'
SAVE='e0eb03872fe4f7b68c698bffb47e37078323078d627719b3af87ee634e79c2c0'
SCHEMA='a756026e0b99db0284ae1eb53322c980dffe8eb7b77e267225bde72cc83744a5'
BEFORE='c9bdc3bdd37c169ecfaf068a0e5067605904956a28aa71ddc89b30c88be007ca'
MODE_SAFE='a47644b53fd21bd27ad23c2877f0458e63b3e03d82615f1ebf28016efead1409'
MODE_MANIFEST='8267673c3d016066cbff2618db960c32cd63e3530233375e69d51e07bfdaa12f'
REL='binders/bind_actor.script';MOD='op22_postquest_probe.script'
SOURCE_SAVE='\u0423\u0431\u0438\u0442\u044c \u0421\u0442\u0440\u0435\u043b\u043a\u0430.scop'
SAVE_ASCII='firstquest_native'
sha=lambda b:hashlib.sha256(b).hexdigest()
def hf(p):return sha(p.read_bytes())
def paths(dev,tag):
    a=dev/('_appdata_ixray_postquest_'+tag);s=dev/('_op22_postquest_scripts_'+tag);c=dev/('fsgame_postquest_'+tag+'.ltx')
    for p in (a,s,c):require(p.resolve().parent==dev,'fixture path escape')
    return a,s,c
def source_save(dev):
    p=(dev/'_appdata_ixray_/savedgames'/SOURCE_SAVE).resolve(strict=True)
    require(p.is_relative_to(dev) and p.is_file(),'unsafe source save')
    return p
def verify_bin(dev,report):
    b=report.resolve(strict=True).read_bytes();m=json.loads(b);require(m['target']=='dev/bin_ixray_wave11','stage report wrong target')
    bin_dir=(dev/'bin_ixray_wave11').resolve(strict=True);require(bin_dir.is_relative_to(dev),'unsafe Wave11 bin')
    files={x['name']:x for x in m['files']};out={}
    for n in ('xrEngine.exe','xrGame.dll','xrServerEntities.dll','lua51.dll'):
        f=bin_dir/n
        if n=='xrServerEntities.dll' and n not in files:continue
        require(n in files and f.is_file() and f.stat().st_size==files[n]['size'] and hf(f)==files[n]['sha256'],'Wave11 stage binary mismatch '+n)
        out[n]=hf(f)
    return sha(b),out,bin_dir/'lua51.dll'
def schema_candidate(raw,allow_isolated):
    m=json.loads((REPO/'patches/GAMEDATA_EXO_MASS_V136.json').read_text(encoding='utf-8'))
    require(m['requires_native_version']==136 and m['files'][0]['after_sha256']==SCHEMA and m['files'][0]['before_sha256']==BEFORE,'schema manifest mismatch')
    h=sha(raw)
    if h==SCHEMA:return raw,'live_exact_v136'
    require(allow_isolated and h==BEFORE,'Wave11 schema not deployed; use explicit --allow-isolated-schema-reconstruction only with exact before SHA')
    patch_path=next((REPO/'patches').glob('op22-gamedata-exo-mass-v136.patch'),None)
    if not patch_path:
        patch_path=next(p for p in (REPO/'patches').glob('*.patch') if hf(p)==m['patch_sha256'])
    patch=patch_path.read_bytes();require(sha(patch)==m['patch_sha256'],'schema patch hash mismatch')
    sys.path.insert(0,str(REPO/'tools'))
    from verify_native_patch_chain import apply_delta
    parts=re.split(rb'(?m)^--- a/',patch);require(len(parts)==2 and parts[1].startswith(b'gamedata/scripts/m_netpk.script'),'wrong schema patch target')
    out=apply_delta(raw,parts[1]);require(sha(out)==SCHEMA,'schema reconstructed SHA mismatch')
    return out,'isolated_exact_v136_reconstruction'
def mode_safe_candidate(raw,allow_reconstruction):
    p=REPO/'pending-candidates/m-netpk-mode-safe';mb=(p/'GAMEDATA_M_NETPK_MODE_SAFE.json').read_bytes();require(sha(mb)==MODE_MANIFEST,'mode-safe manifest hash mismatch')
    m=json.loads(mb);require(m['files']==[{'file':'gamedata/scripts/m_netpk.script','before_sha256':SCHEMA,'after_sha256':MODE_SAFE}] and m['patch_sha256']=='4b5d810b162a1862217898f3f2ed2718ee6fbe34ac00b14fe6fc70922ae261ac','mode-safe exact manifest mismatch')
    patch=(p/'op22-gamedata-m-netpk-mode-safe.patch').read_bytes();require(sha(patch)==m['patch_sha256'],'mode-safe exact patch hash mismatch')
    if sha(raw)==MODE_SAFE:return raw,'live_exact_v136_mode_safe'
    require(allow_reconstruction and sha(raw)==SCHEMA,'mode-safe v136 live/isolated source mismatch')
    sys.path.insert(0,str(REPO/'tools'));from verify_native_patch_chain import apply_delta
    parts=re.split(rb'(?m)^--- a/',patch);require(len(parts)==2 and parts[1].startswith(b'gamedata/scripts/m_netpk.script'),'wrong mode-safe patch target')
    out=apply_delta(raw,parts[1]);require(sha(out)==MODE_SAFE,'mode-safe reconstruction SHA mismatch');return out,'isolated_exact_v136_mode_safe_reconstruction'
def edit(raw,tag,app,scripts,token,configs=""):
    nl=b'\r\n' if b'\r\n' in raw else b'\n'
    anchor=b'\tamk.oau_watchdog = 0'+nl+b'\tamk.oau_reason=""'+nl+b'end'+nl
    require(raw.count(anchor)==1,'actor update anchor mismatch')
    changed=raw.replace(anchor,anchor[:-len(b'end'+nl)]+b'\top22_postquest_probe.tick(self.object)'+nl+b'end'+nl,1)
    destroy=b'function actor_binder:net_destroy()'+nl
    require(changed.count(destroy)==1,'actor destroy anchor mismatch')
    changed=changed.replace(destroy,destroy+b'\top22_postquest_probe.stop()'+nl,1)
    body=(HERE/MOD).read_bytes()
    for k,v in (('TAG',tag),('APP',app),('SCRIPTS',scripts),('TOKEN',token),('CONFIGS',configs)):
        needle=('@@'+k+'@@').encode();require(body.count(needle)==1,'bad fixture token');body=body.replace(needle,v.encode(),1)
    require(b'@@' not in body,'unexpanded fixture token')
    return changed,body
def manifest(app):return json.loads((app/'postquest_manifest.json').read_text(encoding='utf-8'))
def isolated_config_dir(dev,tag):
    p=dev/('_op22_postquest_configs_'+tag);require(p.resolve().parent==dev,'config clone path escape');return p
def verify_pause_option(dev,m):
    if not m.get('no_pause_on_load'):return
    c=isolated_config_dir(dev,m['tag']);require(c.name==m['configs'] and c.is_dir(),'missing exact config clone')
    live=(dev/'gamedata/configs'/PARAMS).resolve(strict=True);require(live.is_relative_to(dev) and hf(live)==PAUSE_BEFORE==m['pause_before_sha'],'live original setting changed')
    require(hf(c/PARAMS)==m['pause_after_sha'] and sha(pause_off(live.read_bytes()))==m['pause_after_sha'],'isolated pause option changed')
def release_gate(dev,app,scripts,cfg,tag,log):
    m=manifest(app);require(m['tag']==tag and m['game_root']==str(dev),'manifest wrong tag/dev');verify_pause_option(dev,m)
    require(hf(scripts/REL)==m['actor_clone_sha'] and hf(scripts/MOD)==m['probe_sha'] and m['schema_sha'] in (SCHEMA,MODE_SAFE) and hf(scripts/'m_netpk.script')==m['schema_sha'] and hf(cfg)==m['config_sha'],'fixture changed')
    log=log.resolve(strict=True);require(log.is_relative_to((app/'logs').resolve(strict=True)) and log.name.startswith('ixray-') and log.suffix.lower()=='.log','wrong isolated actual engine log')
    require(log.stat().st_ctime_ns>=m['prepared_ns']-1000000000,'stale engine log')
    evidence=app/f'op22_postquest_{tag}.probe';require(evidence.is_file(),'actor probe not loaded')
    header=('OP22_POSTQUEST_SESSION='+m['token']).encode()
    require(evidence.read_bytes().splitlines()[0]==header,'session token mismatch')
    lines=log.read_bytes().splitlines();sync=[i+1 for i,l in enumerate(lines) if l.strip()==b'* End of synchronization A[1] R[1]']
    require(len(sync)>=2,'waiting for second actual synchronization')
    gate=app/f'op22_postquest_{tag}.gate';require(not gate.exists(),'gate already exists')
    g=header+b':SYNC_OK\n';put_new(gate,g)
    report={'engine_log':log.relative_to(dev).as_posix(),'observed_log_sha256':hf(log),'sync_marker_lines':sync,'released_epoch':time.time(),'gate_sha256':sha(g)}
    put_new(app/'sync_gate.json',json.dumps(report,indent=2).encode('ascii'));print(json.dumps(report,indent=2))
def check(dev,app,scripts,cfg,tag,source_copy):
    m=manifest(app);require(m['tag']==tag and m['game_root']==str(dev),'wrong manifest tag or dev');verify_pause_option(dev,m)
    src=source_save(dev);require(hf(src)==hf(source_copy)==hf(app/'savedgames'/(SAVE_ASCII+'.scop'))==SAVE,'source or input copy changed')
    live=(dev/'gamedata/scripts').resolve(strict=True);require(hf(live/REL)==ACTOR and hf(live/'m_netpk.script')==m['live_schema_sha'],'live scripts changed')
    require(hf(scripts/REL)==m['actor_clone_sha'] and hf(scripts/MOD)==m['probe_sha'] and m['schema_sha'] in (SCHEMA,MODE_SAFE) and hf(scripts/'m_netpk.script')==m['schema_sha'] and hf(cfg)==m['config_sha'],'fixture files changed')
    e=app/f'op22_postquest_{tag}.probe';text=e.read_text(encoding='ascii');require(text.splitlines()[0]=='OP22_POSTQUEST_SESSION='+m['token'],'evidence token mismatch')
    rows=re.findall(r'^RESTRICTOR_COUNT marker=(\S+) count=(\d+) native_shape=(\d+) codec_shape=(\d+) ids=(.*)$',text,re.M)
    raw_ok=len(rows)==7 and len({x[0] for x in rows})==7 and all(x[1:3]==('1','1') for x in rows)
    codec_ok=raw_ok and all(x[3]=='1' for x in rows)
    done=re.findall(r'^(?:PASS|PARTIAL) POSTQUEST_LOAD.*$',text,re.M)
    shot=re.findall(r'^HUD_CAPTURE epoch=(\d+) frame=(\d+) tag=(\w+)$',text,re.M)
    screenshot=None
    if len(shot)==1:
        ep,frame,tt=shot[0];require(tt==tag,'HUD capture tag mismatch')
        c=[p for p in (app/'screenshots').iterdir() if p.is_file() and p.suffix.lower() in ('.png','.jpg','.tga') and int(ep)-1<=p.stat().st_mtime<=int(ep)+12]
        if len(c)==1:
            spec=importlib.util.spec_from_file_location('capture_support',REPO/'pending-candidates/wave10-zvez-intro-firstquest/collect-zvez-talk-capture.py');helper=importlib.util.module_from_spec(spec);spec.loader.exec_module(helper)
            b=c[0].read_bytes();dims=helper.image_dimensions(b,c[0].suffix.lower())
            screenshot={'file':c[0].relative_to(dev).as_posix(),'sha256':sha(b),'bytes':len(b),'dimensions':list(dims),'frame':int(frame),'epoch':int(ep),'visual_inspection_required':True}
    out={'status':'PASS native postquest load state; visual inspection still required' if raw_ok and codec_ok and len(done)==1 and done[0].startswith('PASS ') and screenshot else 'PARTIAL inspect actual evidence','tag':tag,'source_save_sha256':SAVE,'source_and_copy_unchanged':True,'native_bin':m['native_bin'],'schema_sha256':m['schema_sha'],'schema_mode':m['schema_mode'],'no_pause_on_load':m.get('no_pause_on_load',False),'pause_option_evidence':re.findall(r'^PAUSE_OPTION .+$',text,re.M),'gate':json.loads((app/'sync_gate.json').read_text()),'proof_sha256':hf(e),'native_exact_restrictors':raw_ok,'codec_exact_restrictors':codec_ok,'rows':rows,'quest_state':re.findall(r'^QUEST_STATE .+$',text,re.M),'hud':re.findall(r'^HUD_NATIVE_READY .+$',text,re.M),'terminal':done,'screenshot':screenshot}
    print(json.dumps(out,indent=2,ensure_ascii=True))
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',required=True,type=Path);p.add_argument('--source-copy',required=True,type=Path);p.add_argument('--stage-report',required=True,type=Path);p.add_argument('--tag',required=True)
    p.add_argument('--seed-settings',action='store_true');p.add_argument('--no-pause-on-load',action='store_true');p.add_argument('--allow-isolated-schema-reconstruction',action='store_true');p.add_argument('--mode-safe-v136',action='store_true');p.add_argument('--allow-isolated-mode-safe-reconstruction',action='store_true');p.add_argument('--engine-log',type=Path)
    g=p.add_mutually_exclusive_group(required=True);g.add_argument('--dry-run',action='store_true');g.add_argument('--prepare',action='store_true');g.add_argument('--release',action='store_true');g.add_argument('--check',action='store_true')
    a=p.parse_args();dev=a.game_root.resolve(strict=True);require(dev.name.casefold().endswith(' dev'),'DEV only');require(re.fullmatch(r'[a-z0-9_]{1,16}',a.tag),'unsafe tag')
    src_copy=a.source_copy.resolve(strict=True);require(not src_copy.is_relative_to(dev) and src_copy.is_file() and hf(src_copy)==SAVE,'preserved fresh IX source copy hash mismatch')
    app,scripts,cfg=paths(dev,a.tag)
    if a.release:require(a.engine_log is not None,'actual engine log required');release_gate(dev,app,scripts,cfg,a.tag,a.engine_log);return
    if a.check:check(dev,app,scripts,cfg,a.tag,src_copy);return
    src=source_save(dev);b=src.read_bytes();require(sha(b)==SAVE and len(b)==2123606 and src_copy.read_bytes()==b,'exact actual fresh IX save mismatch')
    stage_sha,native,dll=verify_bin(dev,a.stage_report)
    live=(dev/'gamedata/scripts').resolve(strict=True);require(live.is_relative_to(dev),'unsafe live scripts')
    actor=live/REL;raw=actor.read_bytes();require(sha(raw)==ACTOR,'clean actor required')
    source_schema=(live/'m_netpk.script').read_bytes();
    require(not a.allow_isolated_mode_safe_reconstruction or a.mode_safe_v136,'explicit --mode-safe-v136 required');
    schema,mode=mode_safe_candidate(source_schema,a.allow_isolated_mode_safe_reconstruction) if a.mode_safe_v136 else schema_candidate(source_schema,a.allow_isolated_schema_reconstruction)
    chosen_schema=sha(schema)
    raw_cfg=(dev/'fsgame.ltx').read_bytes();conf=config_bytes(raw_cfg,app.name,scripts.name)
    configs=None;cfgsource=None;params=None
    if a.no_pause_on_load:
        configs=isolated_config_dir(dev,a.tag);require(not configs.exists(),'isolated config clone exists')
        cfgsource=(dev/'gamedata/configs').resolve(strict=True);require(cfgsource.is_relative_to(dev),'unsafe config source')
        params=pause_off((cfgsource/PARAMS).read_bytes());conf=config_alias(conf,configs.name)
    token=sha((str(dev)+'|'+a.tag+'|'+SAVE+'|'+chosen_schema+'|'+ACTOR+('|pause_off' if configs else '')).encode())[:24]
    binder,probe=edit(raw,a.tag,app.name,scripts.name,token,configs.name if configs else '');compile_only(binder,dll);compile_only(probe,dll);compile_only(schema,dll)
    require(all(not x.exists() for x in (app,scripts,cfg)),'disposable targets exist; new tag required')
    out={'game_root':str(dev),'tag':a.tag,'token':token,'prepared_ns':time.time_ns(),'source_save':src.relative_to(dev).as_posix(),'source_save_sha':SAVE,'isolated_save_name':SAVE_ASCII,'actor_source_sha':ACTOR,'actor_clone_sha':sha(binder),'live_schema_sha':sha(source_schema),'schema_sha':chosen_schema,'schema_mode':mode,'native_version':136,'native_stage_sha':stage_sha,'native_bin':native,'config_sha':sha(conf),'source_cfg_sha':sha(raw_cfg),'probe_sha':sha(probe),'no_pause_on_load':bool(configs),'configs':configs.name if configs else None,'pause_before_sha':PAUSE_BEFORE if configs else None,'pause_after_sha':sha(params) if configs else None}
    print(json.dumps(out,indent=2,ensure_ascii=True))
    if a.dry_run:print('DRY_RUN PASS exact source save, clean binder, Wave11 binary report and paired v136 schema, syntax only; NO WRITES');return
    no_engine();require_plain_tree(live);tree=tree_hash(live)
    if configs:require_plain_tree(cfgsource);config_tree=tree_hash(cfgsource)
    app.mkdir();[(app/k).mkdir() for k in ('savedgames','logs','screenshots','settings')]
    if a.seed_settings:
        base=(dev/'_appdata_ixray_').resolve(strict=True);require(base.is_relative_to(dev),'unsafe settings source')
        for k in ('user.ltx','ixr_options.ixr','ixr_options.ltx'):
            f=base/k
            if f.is_file():require(f.resolve().is_relative_to(base),'settings path escape');shutil.copy2(f,app/k)
        if (base/'settings').is_dir():
            for f in (base/'settings').glob('*.ltx'):require(f.resolve().is_relative_to(base/'settings'),'settings path escape');shutil.copy2(f,app/'settings'/f.name)
    put_new(app/'savedgames'/(SAVE_ASCII+'.scop'),b);require(not (live/MOD).exists(),'live probe collision')
    shutil.copytree(live,scripts);(scripts/REL).write_bytes(binder);(scripts/'m_netpk.script').write_bytes(schema);put_new(scripts/MOD,probe)
    require(tree_hash(scripts,(REL,'m_netpk.script',MOD))==tree_hash(live,(REL,'m_netpk.script')),'clone unrelated source differs')
    require(hf(scripts/REL)==sha(binder) and hf(scripts/'m_netpk.script')==chosen_schema and hf(src)==hf(src_copy)==SAVE,'clone or original source changed')
    if configs:
        shutil.copytree(cfgsource,configs);(configs/PARAMS).write_bytes(params)
        require(tree_hash(configs,(PARAMS,))==tree_hash(cfgsource,(PARAMS,)) and tree_hash(cfgsource)==config_tree,'unrelated configs or live changed')
        out['source_configs_tree_sha']=config_tree;verify_pause_option(dev,out)
    put_new(cfg,conf);out['source_tree_sha']=tree;put_new(app/'postquest_manifest.json',json.dumps(out,indent=2,ensure_ascii=True).encode('ascii'))
    require(tree_hash(live)==tree and (dev/'fsgame.ltx').read_bytes()==raw_cfg and hf(src)==SAVE,'live source changed independently')
    print('PREPARE PASS; no game launch, original IX save and live binder unchanged. Run '+cfg.name+' '+app.name+' -LoadSave '+SAVE_ASCII)
if __name__=='__main__':main()

