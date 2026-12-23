#!/usr/bin/env python3
"""Fresh DEV-only Exo physical UI / native mass / save-load runtime fixture.
Prepares isolated aliases, never launches or changes live scripts or original game.
The integration owner uses real visible inventory actions on the disposable items.
"""
from pathlib import Path
import argparse, importlib.util, json, re, shutil, sys
ROOT=Path(__file__).resolve().parent
REPO=ROOT.parent.parent
spec=importlib.util.spec_from_file_location('fixture_helpers',REPO/'tests/timer_pending_isolated/timer_pending_runtime_fixture_v2.py')
h=importlib.util.module_from_spec(spec);spec.loader.exec_module(h)
require,sha,hashfile,put_new=h.require,h.sha,h.hashfile,h.put_new
ACTOR='35899bb363462622fca8607acc449306bedd4a14bbddcf7d35483cbf29310c49'
PRE='c9bdc3bdd37c169ecfaf068a0e5067605904956a28aa71ddc89b30c88be007ca'
POST='a756026e0b99db0284ae1eb53322c980dffe8eb7b77e267225bde72cc83744a5'
DELTA='11f24dae798fb79465613360fcf7a21e97c653e19f2d341131c5fa2460f6a61c'
HELPER='op22_exo_wave11_probe.script'
HELPER_SOURCE='op22_exo_wave11_probe_v5.script'
MODE_SAFE='a47644b53fd21bd27ad23c2877f0458e63b3e03d82615f1ebf28016efead1409'
MODE_DELTA='4b5d810b162a1862217898f3f2ed2718ee6fbe34ac00b14fe6fc70922ae261ac'
SEED_SHA='e0eb03872fe4f7b68c698bffb47e37078323078d627719b3af87ee634e79c2c0'
SEED_SIZE=2123606
ACT_REL='binders/bind_actor.script'
def apply_one(raw,patch):
    sys.path.insert(0,str(REPO/'tools'))
    from verify_native_patch_chain import apply_delta
    parts=re.split(rb'(?m)^--- a/',patch)
    require(len(parts)==2,'single exact Lua delta required')
    body=parts[1]
    # git diff --no-index may emit LF hunks for a wholly CRLF source.
    # Convert only the line ending; still require every context line and
    # the exact expected final SHA after replay.
    if raw.count(b'\r\n')==raw.count(b'\n') and b'\r\n' not in body:
        body=body.replace(b'\n',b'\r\n')
    return apply_delta(raw,body)
def schema_bytes(raw):
    if sha(raw)==MODE_SAFE:return raw
    if sha(raw)==POST:return mode_safe_bytes(raw)
    if sha(raw)!=PRE:
        base=REPO/'pending-candidates/cse';m=json.loads((base/'PATCH_MANIFEST.json').read_text(encoding='ascii'))
        require(sha(raw)==m['before_sha256'],'live m_netpk has unsupported baseline; do not overwrite')
        p=(base/'m_netpk-combined.patch').read_bytes()
        require(sha(p)==m['candidates']['combined']['sha256'],'CSE combined patch hash changed')
        raw=apply_one(raw,p)
        require(sha(raw)==PRE,'unexpected CSE combined preimage')
    p=(ROOT/'m_netpk-wave11.delta.diff').read_bytes();require(sha(p)==DELTA,'Wave11 Lua delta changed')
    out=apply_one(raw,p);require(sha(out)==POST,'Wave11 Lua delta did not reconstruct exact schema')
    return mode_safe_bytes(out)
def mode_safe_bytes(raw):
    require(sha(raw)==POST,'mode-safe requires exact a756 preimage')
    p=(REPO/'pending-candidates/m-netpk-mode-safe/op22-gamedata-m-netpk-mode-safe.patch').read_bytes()
    require(sha(p)==MODE_DELTA,'mode-safe delta hash changed')
    out=apply_one(raw,p);require(sha(out)==MODE_SAFE,'mode-safe exact replay mismatch')
    return out
def edit_binder(raw):
    nl=b'\r\n' if b'\r\n' in raw else b'\n'
    anchor=b'function actor_binder:update250(delta)'+nl+b'\tTimer:update()'+nl+b'end'
    require(raw.count(anchor)==1,'pristine binder update250 anchor changed')
    return raw.replace(anchor,anchor.replace(b'\tTimer:update()',b'\tTimer:update()'+nl+b'\top22_exo_wave11_probe.tick(self.object)'),1)
def paths(dev,tag):
    a='_appdata_ixray_exo_'+tag;s='_op22_exo_scripts_'+tag;c='fsgame_exo_'+tag+'.ltx';save='op22_exo_'+tag
    return {'app':h.target(dev,a),'scripts':h.target(dev,s),'cfg':h.target(dev,c),'save':save}
def pause_off_config(raw):
    rx=rb'(?m)^([ \t]*pause_on_load[ \t]*=[ \t]*)on([ \t]*\r?$)'
    require(len(re.findall(rx,raw))==1,'expected exact one live pause_on_load=on option')
    return re.sub(rx,rb'\g<1>off\g<2>',raw,count=1)
def config_alias(raw,name):
    out=[];n=0
    for line in raw.splitlines(True):
        if line.startswith(b'$game_config$'):
            require(line.count(b'$game_data$')==1 and line.count(b'configs\\')==1,'unexpected config alias')
            line=line.replace(b'$game_data$',b'$fs_root$').replace(b'configs\\',name.encode('ascii')+b'\\');n+=1
        out.append(line)
    require(n==1,'ambiguous config FS alias');return b''.join(out)
def checked_files(x):
    app=x['app'];m=json.loads((app/'op22_exo_manifest.json').read_text(encoding='ascii'))
    require(m['app']==app.name and m['scripts']==x['scripts'].name and m['cfg']==x['cfg'].name and m['save_name']==x['save'],'manifest alias mismatches')
    for p,k in [(x['scripts']/ACT_REL,'actor_clone_sha'),(x['scripts']/HELPER,'helper_clone_sha'),(x['scripts']/'m_netpk.script','schema_clone_sha'),(x['cfg'],'cfg_clone_sha')]:
        require(hashfile(p)==m[k],f'test input changed: {p.name}')
    if m.get('seed_source_path'):
        source=Path(m['seed_source_path']).resolve(strict=True)
        copy=(app/'savedgames'/(x['save']+'_seed.scop')).resolve(strict=True)
        require(not source.is_relative_to(app.parent) and copy.is_relative_to(app/'savedgames') and source.is_file() and copy.is_file(),'unsafe seed evidence paths')
        require(source.stat().st_size==copy.stat().st_size==SEED_SIZE and hashfile(source)==hashfile(copy)==SEED_SHA,'source or isolated input seed changed')
    if m.get('config_clone_alias'):
        live=(app.parent/'gamedata/configs').resolve(strict=True);clone=h.target(app.parent,m['config_clone_alias'])
        require(clone.is_dir() and live.is_relative_to(app.parent),'unsafe config evidence path')
        require(hashfile(live/'op22_params.ltx')==m['config_param_before_sha256'],'live pause setting changed')
        require(h.tree_hash(live)==m['config_live_tree_sha256'],'live configs changed during isolated run')
        require(h.tree_hash(clone,('op22_params.ltx',))==m['config_clone_other_tree_sha256'],'non-option clone configs changed')
        changed=(clone/'op22_params.ltx').read_bytes()
        require(len(re.findall(rb'(?m)^[ \t]*pause_on_load[ \t]*=[ \t]*off[ \t]*\r?$',changed))==1,'isolated option no longer off')
    return m
def once(log,word):
    require(log.count(word)==1,'missing or repeated runtime marker '+word)
def check_setup(x,tag):
    m=checked_files(x);require(m['mode']=='physical','setup seal is physical mode only')
    app=x['app'];p=app/f'op22_exo_{tag}_create.probe';raw=p.read_bytes();log=raw.decode('ascii')
    for mark in ('INTRO_NORMAL_READY','DISPOSABLE_CREATED','BREAD_MASS_ROUNDTRIP_PASS','PHYSICAL_NATIVE_BATTERY_DEFAULT','SETUP_READY','SETUP_SAVE_PUBLISHED'):once(log,mark)
    require('READY_UI_ATTACH' not in log and 'ATTACH_ACTUAL_PASS' not in log,'seal setup prior to input stage')
    if m.get('seed_source_path'):once(log,'SEED_POSTQUEST_CONFIRMED')
    if m.get('config_clone_alias'):once(log,'NATIVE_OPTION_PAUSE_OFF')
    save=app/'savedgames'/(x['save']+'_setup.scop');require(save.is_file() and save.stat().st_size>0,'fresh native setup save absent')
    proof={'setup_save_sha256':hashfile(save),'setup_log_prefix_size':len(raw),'setup_log_prefix_sha256':sha(raw)}
    put_new(app/'op22_exo_setup_seal.json',json.dumps(proof,indent=2).encode('ascii'))
    print(json.dumps({'status':'PASS setup actual intro and disposable native state',**proof},indent=2))
def ui_step(x,a):
    m=checked_files(x);require(m['mode']=='physical','UI gate only physical fixture')
    require(a.phase in ('create','reload') and isinstance(a.sequence,int) and 1<=a.sequence<=999,'UI sequence/phase required')
    require(a.verb in ('select_exo','select_battery','equip','charge','eject','capture','close'),'unsupported UI action')
    require(a.verb not in ('charge','select_battery','equip') or a.phase=='create','wrong UI phase')
    require(a.verb!='eject' or a.phase=='reload','wrong ejection phase')
    log=(x['app']/f'op22_exo_{a.tag}_{a.phase}.probe').read_text(encoding='ascii')
    require('NATIVE_UI_OPEN actual_inventory_receiver=true' in log,'no actual opened inventory evidence')
    digest='-';xpos=ypos=0
    if a.verb not in ('capture','close'):
        require(a.x is not None and a.y is not None and 0<=a.x<1024 and 0<=a.y<768,'provide reviewed native UI point 0..1024/768')
        require(a.screenshot and Path(a.screenshot).name==a.screenshot,'exact reviewed screenshot basename required')
        prefixes=re.findall(r'UI_CAPTURE prefix=([a-zA-Z0-9_]+)',log);require(prefixes,'no actual capture requested')
        expected_prefix=f'op22_exo_{a.tag}_{a.phase}_{a.sequence-1}_'
        require(prefixes[-1].startswith(expected_prefix),'latest capture belongs to another or pending input step')
        shot=x['app']/'screenshots'/a.screenshot
        require(shot.is_file() and shot.stat().st_size>0 and prefixes[-1].lower() in shot.name.lower(),'capture must be actual latest requested screenshot')
        require(shot.resolve().is_relative_to((x['app']/'screenshots').resolve()),'screenshot path escapes fixture')
        digest=hashfile(shot);xpos=a.x;ypos=a.y
    gate=x['app']/f'op22_exo_{a.tag}_{a.phase}_step_{a.sequence:03d}.txt'
    data=f'{a.tag} {a.phase} {a.sequence} {a.verb} {xpos:.3f} {ypos:.3f} {digest}\n'.encode('ascii')
    put_new(gate,data)
    print(json.dumps({'status':'one reviewed native input gate written','gate':str(gate),'sha256':sha(data),'screenshot_sha256':digest},indent=2))
def check_create(x,tag,seal):
    m=checked_files(x);app=x['app'];logpath=app/f'op22_exo_{tag}_create.probe';log=logpath.read_text(encoding='ascii')
    mode=m['mode'];require(mode in ('physical','script'),'manifest mode invalid')
    marks=['INTRO_NORMAL_READY','DISPOSABLE_CREATED','BREAD_MASS_ROUNDTRIP_PASS']+(['PHYSICAL_NATIVE_BATTERY_DEFAULT','SETUP_READY','SETUP_SAVE_PUBLISHED','SETUP_RELOAD_PASS','READY_UI_ATTACH','NATIVE_UI_OPEN','NATIVE_UI_ACTION_CLICK action=charge','NATIVE_UI_CLOSE','ATTACH_ACTUAL_PASS'] if mode=='physical' else ['SCRIPT_SET_FALSE_PASS'])+['SAME_CALLBACK_SAVE_ENTER','SAVE_PUBLISHED']
    if m.get('config_clone_alias'):marks.insert(0,'NATIVE_OPTION_PAUSE_OFF')
    if m.get('seed_source_path'):marks.insert(0,'SEED_POSTQUEST_CONFIRMED')
    for word in marks:once(log,word)
    require([log.index(k) for k in marks]==sorted(log.index(k) for k in marks),'create evidence order invalid')
    mapok=log.count('MAP_PREPLACED_READ_PASS')==1
    require(mapok or log.count('MAP_PREPLACED_INCONCLUSIVE')==1,'original map read availability not recorded')
    ids=re.search(r'DISPOSABLE_CREATED bread=(\d+) exo=(\d+) battery=(\d+) exact_actor=(\d+)',log)
    require(ids and len(set(ids.groups()[:3]))==3,'distinct caller-created IDs missing')
    bread,exo,battery,actor=ids.groups()
    require(f'BREAD_MASS_ROUNDTRIP_PASS id={bread} override_false=0 override_true=1' in log,'native raw mass overrides missing')
    if mode=='physical':
        require(f'READY_UI_ATTACH exo={exo} battery={battery}' in log and f'ATTACH_ACTUAL_PASS consumed_id={battery} absent_server=true absent_inventory=true' in log and f'NATIVE_UI_ACTION_CLICK action=charge id={battery}' in log,'actual physical IDs mismatch')
        sealdata=json.loads((app/'op22_exo_setup_seal.json').read_text(encoding='ascii'))
        require(sha(logpath.read_bytes()[:sealdata['setup_log_prefix_size']])==sealdata['setup_log_prefix_sha256'] and hashfile(app/'savedgames'/(x['save']+'_setup.scop'))==sealdata['setup_save_sha256'],'setup source/save proof changed')
    else:require(f'SCRIPT_SET_FALSE_PASS exo={exo} retained_physical_control={battery}' in log,'published API control ID mismatch')
    save=app/'savedgames'/(x['save']+'.scop');require(save.is_file() and save.stat().st_size>0,'fresh isolated save missing')
    proof={'tag':tag,'mode':mode,'save_name':x['save'],'save_sha256':hashfile(save),'create_log_sha256':hashfile(logpath),
        'schema_sha256':m['schema_clone_sha'],'ids':[int(bread),int(exo),int(battery),int(actor)],'map_read_pass':mapok}
    if m.get('seed_source_path'):proof['seed_source_and_copy_sha256']=SEED_SHA
    if m.get('config_clone_alias'):proof['native_pause_on_load']='off (isolated config only)';proof['config_param_before_sha256']=m['config_param_before_sha256'];proof['config_param_after_sha256']=m['config_param_after_sha256']
    preview=save.with_suffix('.dds')
    if preview.is_file():proof['preview_sha256']=hashfile(preview)
    if seal:
        p=app/'op22_exo_sealed.json';put_new(p,json.dumps(proof,indent=2).encode('ascii'))
    print(json.dumps({'status':('PASS create physical native state (capture evidence separately required)' if mode=='physical' else 'PASS create published API native state; PHYSICAL_UI_NOT_TESTED'),**proof},indent=2))
    return proof
def check_reload(x,tag):
    app=x['app'];old=json.loads((app/'op22_exo_sealed.json').read_text(encoding='ascii'))
    proof=check_create(x,tag,False)
    require(old==proof,'source save/create proof changed during reload')
    logpath=app/f'op22_exo_{tag}_reload.probe';log=logpath.read_text(encoding='ascii')
    ready='READY_UI_EJECT' if old['mode']=='physical' else 'SCRIPT_TRUE_EJECT_REQUEST'
    finish='PASS actual native disposable' if old['mode']=='physical' else 'PASS actual native published Lua'
    for word in ('RELOAD_ACTUAL_PASS',ready,'EJECT_ACTUAL_PASS',finish):once(log,word)
    if old['mode']=='physical':
        for word in ('NATIVE_UI_OPEN','NATIVE_UI_ACTION_CLICK action=eject','NATIVE_UI_CLOSE'):once(log,word)
    require('DISPOSABLE_CREATED' not in log and 'SAVE_PUBLISHED' not in log,'reload created or replaced source data')
    bread,exo,battery,actor=old['ids']
    require(f'RELOAD_ACTUAL_PASS exo={exo} bread={bread}' in log and f'{ready} exo={exo}' in log,'same native object IDs not proved after reload')
    new=re.search(r'EJECT_ACTUAL_PASS new_battery_id=(\d+) exact_count=1 id_reused=([01])',log);require(new and int(new[2])==int(int(new[1])==battery),'ejected actual single battery ID/reuse evidence missing')
    require(log.index('RELOAD_ACTUAL_PASS')<log.index(ready)<log.index('EJECT_ACTUAL_PASS')<log.index(finish),'reload evidence order invalid')
    print(json.dumps({'status':('PASS actual native mass+physical transfer+reload' if old['mode']=='physical' else 'PASS actual native published Lua save/load/eject; PHYSICAL_UI_NOT_TESTED'),**old,'new_ejected_id':int(new[1]),'reload_log_sha256':hashfile(logpath)},indent=2))
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',type=Path,required=True)
    p.add_argument('--lua-dll',type=Path);p.add_argument('--tag',required=True);p.add_argument('--actor-sha',default=ACTOR)
    p.add_argument('--baseline-file',type=Path,help='verified pristine binder backup (dry run only)')
    p.add_argument('--seed-save',type=Path,help='exact immutable fresh IX postquest .scop; never original OP save')
    p.add_argument('--pause-off',action='store_true',help='clone configs and set only actual supported pause_on_load=off; never live config')
    p.add_argument('--seed-settings',action='store_true');p.add_argument('--script-only',action='store_true',help='published API persistence test; explicitly no physical UI claim')
    p.add_argument('--phase',choices=('create','reload'));p.add_argument('--sequence',type=int);p.add_argument('--verb');p.add_argument('--x',type=float);p.add_argument('--y',type=float);p.add_argument('--screenshot')
    g=p.add_mutually_exclusive_group(required=True);g.add_argument('--dry-run',action='store_true');g.add_argument('--prepare',action='store_true')
    g.add_argument('--check-create',action='store_true');g.add_argument('--check-reload',action='store_true');g.add_argument('--check-setup',action='store_true');g.add_argument('--ui-step',action='store_true');a=p.parse_args()
    require(re.fullmatch(r'[a-z0-9_]{1,14}',a.tag),'new safe ASCII tag required')
    dev=a.game_root.resolve(strict=True);require(dev.name.casefold().endswith(' dev'),'DEV only');x=paths(dev,a.tag)
    if a.ui_step:ui_step(x,a);return
    if a.check_setup:check_setup(x,a.tag);return
    if a.check_create:check_create(x,a.tag,True);return
    if a.check_reload:check_reload(x,a.tag);return
    require(a.lua_dll is not None,'provide exact current test Lua DLL')
    seed=None;seed_data=None
    if a.seed_save:
        seed=a.seed_save.resolve(strict=True)
        require(seed.is_file() and not seed.is_relative_to(dev) and seed.suffix.lower()=='.scop','seed must be preserved copy outside DEV')
        seed_data=seed.read_bytes();require(len(seed_data)==SEED_SIZE and sha(seed_data)==SEED_SHA,'not the exact already-verified fresh IX postquest seed')
    require(not a.baseline_file or a.dry_run,'alternate binder only dry run')
    require(all(not x[k].exists() for k in ('app','scripts','cfg')),'test alias already exists; choose new unique tag')
    src=(dev/'gamedata/scripts').resolve(strict=True);require(src.is_relative_to(dev),'unsafe script source')
    actor=src/ACT_REL;raw_actor=(a.baseline_file.resolve(strict=True) if a.baseline_file else actor).read_bytes()
    require(sha(raw_actor)==a.actor_sha.lower(),'pristine binder hash mismatch; restore prior test')
    raw_schema=(src/'m_netpk.script').read_bytes();schema=schema_bytes(raw_schema)
    cfg=dev/'fsgame.ltx';rawcfg=cfg.read_bytes();config=h.cfg_bytes(rawcfg,x['app'].name,x['scripts'].name)
    cfgsrc=None;cfgdst=None;cfgraw=None;cfgedit=None
    if a.pause_off:
        cfgsrc=(dev/'gamedata/configs').resolve(strict=True);require(cfgsrc.is_relative_to(dev),'unsafe config source')
        cfgdst=h.target(dev,'_op22_exo_configs_'+a.tag);require(not cfgdst.exists(),'config alias exists')
        cfgraw=(cfgsrc/'op22_params.ltx').read_bytes();cfgedit=pause_off_config(cfgraw);config=config_alias(config,cfgdst.name)
    require(not (src/HELPER).exists(),'test module exists in live scripts')
    helper=(ROOT/HELPER_SOURCE).read_bytes()
    mode='script' if a.script_only else 'physical'
    for k,v in [('TAG',a.tag),('APP',x['app'].name),('SCRIPTS',x['scripts'].name),('SAVE',x['save']),('MODE',mode),('SEED','yes' if seed else 'no'),('CONFIG',cfgdst.name if cfgdst else '')]:
        marker=('@@'+k+'@@').encode('ascii');require(helper.count(marker)==1,'helper placeholder invalid');helper=helper.replace(marker,v.encode('ascii'))
    require(b'@@' not in helper,'unexpanded helper marker')
    binder=edit_binder(raw_actor);dll=a.lua_dll.resolve(strict=True)
    for data in (helper,binder,schema):h.compile_only(data,dll)
    if a.dry_run:
        print('PASS dry run exact schema/binder/probe Lua compile and FS aliases; no writes')
        print(x['cfg'].name,x['app'].name,x['save'],MODE_SAFE,'seed='+str(seed is not None));return
    h.no_engine();h.require_plain_tree(src);tree=h.tree_hash(src)
    app=x['app'];app.mkdir()
    for folder in ('savedgames','logs','screenshots','settings'):(app/folder).mkdir()
    if a.seed_settings:
        base=(dev/'_appdata_ixray_').resolve(strict=True);require(base.is_relative_to(dev),'unsafe settings source')
        for name in ('user.ltx','ixr_options.ixr','ixr_options.ltx'):
            f=base/name
            if f.is_file():require(f.resolve().is_relative_to(base),'unsafe settings path');shutil.copy2(f,app/name)
        if (base/'settings').is_dir():
            for f in (base/'settings').glob('*.ltx'):
                require(f.resolve().is_relative_to(base/'settings'),'unsafe settings path');shutil.copy2(f,app/'settings'/f.name)
    if seed:
        put_new(app/'savedgames'/(x['save']+'_seed.scop'),seed_data)
        require(hashfile(seed)==hashfile(app/'savedgames'/(x['save']+'_seed.scop'))==SEED_SHA,'seed changed during copy')
    if cfgdst:
        h.require_plain_tree(cfgsrc);config_tree=h.tree_hash(cfgsrc);config_other=h.tree_hash(cfgsrc,('op22_params.ltx',))
        shutil.copytree(cfgsrc,cfgdst);require(h.tree_hash(cfgdst)==config_tree,'unmodified config clone mismatch')
        (cfgdst/'op22_params.ltx').write_bytes(cfgedit)
        require(h.tree_hash(cfgdst,('op22_params.ltx',))==config_other and h.tree_hash(cfgsrc)==config_tree,'live or unrelated clone config changed')
    dst=x['scripts'];shutil.copytree(src,dst)
    (dst/ACT_REL).write_bytes(binder);(dst/'m_netpk.script').write_bytes(schema);put_new(dst/HELPER,helper)
    require(h.tree_hash(dst,(ACT_REL,'m_netpk.script',HELPER))==h.tree_hash(src,(ACT_REL,'m_netpk.script')),'unrelated clone changed')
    put_new(x['cfg'],config)
    require(h.tree_hash(src)==tree and rawcfg==cfg.read_bytes(),'live source changed independently while preparing')
    meta={'tag':a.tag,'mode':mode,'app':app.name,'scripts':dst.name,'cfg':x['cfg'].name,'save_name':x['save'],
        'actor_source_sha':sha(raw_actor),'source_tree_sha':tree,'schema_source_sha':sha(raw_schema),
        'schema_clone_sha':sha(schema),'helper_clone_sha':sha(helper),'actor_clone_sha':sha(binder),'cfg_clone_sha':sha(config)}
    if seed:
        meta['seed_source_path']=str(seed);meta['seed_sha256']=SEED_SHA
    if cfgdst:
        meta.update(config_clone_alias=cfgdst.name,config_param_before_sha256=sha(cfgraw),config_param_after_sha256=sha(cfgedit),config_live_tree_sha256=config_tree,config_clone_other_tree_sha256=config_other)
        require(h.tree_hash(cfgsrc)==config_tree,'live config tree changed after prep')
    put_new(app/'op22_exo_manifest.json',json.dumps(meta,indent=2).encode('ascii'))
    print('Prepared only isolated aliases, no game launch/live writes:')
    print(x['cfg'].name,app.name,x['save'])
    if seed:print('Use -LoadSave '+x['save']+'_seed (actual verified postquest; no intro bypass)')
    if cfgdst: print('Isolated real pause_on_load OFF only; live config remains ON',sha(cfgraw),sha(cfgedit))
if __name__=='__main__':main()