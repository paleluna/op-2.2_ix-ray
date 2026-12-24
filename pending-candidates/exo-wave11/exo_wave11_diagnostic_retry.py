#!/usr/bin/env python3
"""Retry from exop01's immutable physical setup; distinct aliases, same logical fixture key.
Preserves prior no-input result, original source, exact old setup and seed. No game launch.
"""
from pathlib import Path
import argparse, importlib.util, json, shutil
ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('v5',ROOT/'exo_wave11_runtime_installer_v5.py')
v=importlib.util.module_from_spec(spec);spec.loader.exec_module(v)
h=v.h;require=v.require;sha=v.sha;hashfile=v.hashfile;put_new=v.put_new
TAG='exop01';ALIAS='exop01diag'
SETUP_SHA='fcd47996727ed4a72ccc6f3f1e3239697c1060c64ce1e57228ac3e2b50e9092a'
PREFIX_SHA='405f6c1571d0e7685e3f647a6e1110ba193eedc6b10036332726e20f9bd75fa2'

def paths(dev):
    p=v.paths(dev,ALIAS);p['save']='op22_exo_'+TAG;return p

def diagnostic(raw):
    marker=b'    if not run.ui then\n        if not normal_state(actor) then return true end\n        local m=ActorMenu.get_actor_menu();if not m or m:IsShown() then return true end\n'
    require(raw.count(marker)==1,'exact diagnostic preimage changed')
    extra=b'''    if not run.ui then
        local ok=normal_state(actor)
        local m=ActorMenu.get_actor_menu();local top=level.main_input_receiver()
        if not run.diag_tick or run.ticks-run.diag_tick>=20 then
            run.diag_tick=run.ticks
            local action=key_bindings.kINVENTORY;local d0=bind_to_dik(action,0)
            log(string.format("UI_GATE_DIAG tick=%d normal=%s ui=%s paused=%s top=%s tut=%s ready=%s precache=%s intro=%s retry=%s talking=%s running=%s action=%s dik0=%s bound=%s held=%s blocked=%s menu=%s shown=%s native_mode=%s",run.ticks,tostring(ok),tostring(level.is_ui_shown()),tostring(device():is_paused()),tostring(top and top:WindowName()),tostring(game.has_active_tutorial()),tostring(app_ready()),tostring(device().precache_frame),tostring(has_info("intro_dream_done")),tostring(Timer:has("op22_intro_dream_retry")),tostring(actor:is_talking()),tostring(game_is_running()),tostring(action),tostring(d0),tostring(bound_key("kINVENTORY")),tostring(any_binded_key_for_action_pressed_c(action)),tostring(level.is_block_action(action)),tostring(m~=nil),tostring(m and m:IsShown()),tostring(m and m:GetMenuMode())))
        end
        if not ok then return true end
        if not m or m:IsShown() then return true end
'''
    return raw.replace(marker,extra,1)

def prepare(dev):
    old=v.paths(dev,TAG);new=paths(dev);meta=v.checked_files(old);require(meta['mode']=='physical','wrong source')
    h.no_engine();require(all(not new[x].exists() for x in ('app','scripts','cfg')),'new retry aliases exist')
    seal=json.loads((old['app']/'op22_exo_setup_seal.json').read_text('ascii'))
    oldlog=old['app']/f'op22_exo_{TAG}_create.probe';rawlog=oldlog.read_bytes();prefix=rawlog[:seal['setup_log_prefix_size']]
    require(sha(prefix)==seal['setup_log_prefix_sha256']==PREFIX_SHA and b'READY_UI_ATTACH' in rawlog and b'NATIVE_UI_OPEN' not in rawlog and b'ATTACH_ACTUAL_PASS' not in rawlog,'unexpected prior state')
    setup=old['app']/'savedgames'/(old['save']+'_setup.scop');require(hashfile(setup)==seal['setup_save_sha256']==SETUP_SHA,'old setup changed')
    h.require_plain_tree(old['scripts']);oldtree=h.tree_hash(old['scripts'])
    helper=(old['scripts']/v.HELPER).read_bytes();require(sha(helper)==meta['helper_clone_sha'],'helper changed')
    helper=diagnostic(helper)
    for k in ('app','scripts'):
        a=old[k].name.encode('ascii');b=new[k].name.encode('ascii');require(helper.count(a)==1,'unexpected alias occurrences');helper=helper.replace(a,b,1)
    rawcfg=old['cfg'].read_bytes();cfg=rawcfg
    for k in ('app','scripts'):
        a=old[k].name.encode('ascii');b=new[k].name.encode('ascii');require(cfg.count(a)==1,'unexpected FS alias occurrences');cfg=cfg.replace(a,b,1)
    h.compile_only(helper,dev/'bin_ixray_wave12'/'lua51.dll')
    new['app'].mkdir()
    for d in ('savedgames','logs','screenshots','settings'):(new['app']/d).mkdir()
    for name in ('user.ltx','ixr_options.ixr','ixr_options.ltx'):
        src=old['app']/name
        if src.is_file():shutil.copy2(src,new['app']/name)
    for f in (old['app']/'settings').glob('*.ltx'):shutil.copy2(f,new['app']/'settings'/f.name)
    for name,expected in [(old['save']+'_seed.scop',v.SEED_SHA),(old['save']+'_setup.scop',SETUP_SHA)]:
        src=old['app']/'savedgames'/name;dst=new['app']/'savedgames'/name;shutil.copy2(src,dst);require(hashfile(src)==hashfile(dst)==expected,'copy mismatch')
    put_new(new['app']/oldlog.name,prefix);put_new(new['app']/'op22_exo_setup_seal.json',(old['app']/'op22_exo_setup_seal.json').read_bytes())
    shutil.copytree(old['scripts'],new['scripts']);require(h.tree_hash(new['scripts'])==oldtree,'source clone mismatch');(new['scripts']/v.HELPER).write_bytes(helper)
    require(h.tree_hash(new['scripts'],(v.HELPER,))==h.tree_hash(old['scripts'],(v.HELPER,)) and h.tree_hash(old['scripts'])==oldtree,'unrelated scripts changed')
    put_new(new['cfg'],cfg)
    meta.update(app=new['app'].name,scripts=new['scripts'].name,cfg=new['cfg'].name,helper_clone_sha=sha(helper),cfg_clone_sha=sha(cfg),diagnostic_from=old['app'].name,diagnostic_old_probe_sha256=sha(rawlog),source_setup_sha256=SETUP_SHA,source_setup_path=str(setup))
    put_new(new['app']/'op22_exo_manifest.json',json.dumps(meta,indent=2).encode('ascii'))
    v.checked_files(new);require(hashfile(setup)==SETUP_SHA and hashfile(oldlog)==sha(rawlog),'source evidence changed')
    print(json.dumps({'status':'PASS diagnostic-only clone from same exact setup/seed','app':new['app'].name,'fs':new['cfg'].name,'save':new['save']+'_setup','setup_sha256':SETUP_SHA,'source_no_input_log_sha256':sha(rawlog),'helper_sha256':sha(helper)},indent=2))

def main():
    p=argparse.ArgumentParser();p.add_argument('--game-root',type=Path,required=True);p.add_argument('--phase',choices=('create','reload'));p.add_argument('--sequence',type=int);p.add_argument('--verb');p.add_argument('--x',type=float);p.add_argument('--y',type=float);p.add_argument('--screenshot')
    g=p.add_mutually_exclusive_group(required=True);g.add_argument('--prepare',action='store_true');g.add_argument('--ui-step',action='store_true');g.add_argument('--check-create',action='store_true');g.add_argument('--check-reload',action='store_true')
    a=p.parse_args();dev=a.game_root.resolve(strict=True);require(dev.name.casefold().endswith(' dev'),'DEV only');a.tag=TAG
    if a.prepare:prepare(dev)
    elif a.ui_step:v.ui_step(paths(dev),a)
    elif a.check_create:v.check_create(paths(dev),TAG,True)
    elif a.check_reload:v.check_reload(paths(dev),TAG)
if __name__=='__main__':main()
