#!/usr/bin/env python3
"""Isolated fresh original first quest phrase/normal-input observer; no engine launch."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,re,shutil,sys,time
H=Path(__file__).resolve().parent;R=H.parent.parent
OLD=R/'pending-candidates/wave10-zvez-intro-firstquest'
sys.path.insert(0,str(OLD));from zvez_talk_probe_installer import edit, replace_once, req, sha
sys.path.insert(0,str(R/'pending-candidates/wave11-postquest-load'));from prepare_postquest_load import verify_bin,schema_candidate,mode_safe_candidate,ACTOR,SCHEMA,MODE_SAFE,pause_off,PARAMS,PAUSE_BEFORE
sys.path.insert(0,str(R/'pending-candidates/native-multilingual-projection'));from prepare_loc_runtime import require_plain_tree,tree_hash,no_engine,put_new,config_bytes,compile_only
REL='binders/bind_actor.script';MOD='op22_zvez_talk_probe.script';XML='gameplay/dialogs_arhara.xml';MOVIE='ui/ui_movies.xml';MOVIE_SHA='9132f50b29600b093cfe468d35f70799b105ffdbdf8f844d7b8e64989cccb44f';INTRO_SHA='a239f83283fe3e16497b92df1274b3597931ee6dd72ec7b54a43a6809e776301'
ORIG='274dca5b9d9313c3c7a24d6fd4dfe80a685466ce01eeb55b26e958e5de210b39'
HF=lambda p:sha(p.read_bytes())
def xml_edit(raw):
    req(sha(raw)==ORIG,'exact original dialog XML required')
    start=b'<dialog id="zvezdochet_talk">';req(raw.count(start)==1,'dialog marker ambiguous')
    begin=raw.index(start);end=raw.index(b'</dialog>',begin)+len(b'</dialog>');part=raw[begin:end]
    nl=b'\r\n' if b'\r\n' in part else b'\n'
    req(re.findall(rb'<phrase id="(\d+)">',part)==[str(i).encode() for i in range(7)],'unexpected exact phrase IDs')
    additions=0
    for i in range(7):
        n=str(i).encode();mark=b'<phrase id="'+n+b'">'+nl+b'<text>zvezdochet_talk_'+n+b'</text>'+nl
        line=b'<action>op22_zvez_talk_probe.trace_phrase</action>'+nl
        part=replace_once(part,mark,mark+line,'phrase '+str(i));additions+=1
    out=raw[:begin]+part+raw[end:];req(out.count(b'<action>op22_zvez_talk_probe.trace_phrase</action>')==additions,'trace action count')
    req(out.replace(b'<action>op22_zvez_talk_probe.trace_phrase</action>'+nl,b'')==raw,'trace changed original XML bytes')
    return out

def config_clone(raw,app,scripts,configs):
    base=config_bytes(raw,app,scripts);lines=base.splitlines(True);n=0;out=[]
    for line in lines:
        if line.startswith(b'$game_config$'):
            req(line.count(b'$game_data$')==1 and line.count(b'configs\\')==1,'game config alias mismatch')
            line=line.replace(b'$game_data$',b'$fs_root$').replace(b'configs\\',configs.encode()+b'\\');n+=1
        out.append(line)
    req(n==1,'ambiguous game config alias');return b''.join(out)

def fixture(raw,app,scripts,configs,tag,token,skip_intro):
    body=(OLD/MOD).read_bytes();nl=b'\r\n' if b'\r\n' in body else b'\n'
    def rep(a,b):
        nonlocal body
        a=a.encode().replace(b'\n',nl);b=b.encode().replace(b'\n',nl);body=replace_once(body,a,b,'fixture exact anchor')
    for a,b in [('__OP22_TAG__',tag),('__OP22_TOKEN__',token),('__OP22_DELAY__','1000'),('__OP22_HOLD__','2500'),('__OP22_CAPTURE__','true'),('__OP22_ALLOW_USE__','true'),('__OP22_ALLOW_APPROACH__','true'),('__OP22_ALLOW_QUEST_KEYS__','true')]:rep(a,b)
    req(body.count(b'_appdata_ixray_/')==4,'unexpected fixture appdata references');body=body.replace(b'_appdata_ixray_/',app.encode()+b'/')
    # Guard all diagnostic writes/dispatch on these exact test aliases. No external trace source.
    helper=(H/'trace_helpers.lua').read_bytes().replace(b'\r\n',b'\n').replace(b'\n',nl)
    for k,v in [('APP',app),('SCRIPTS',scripts),('CONFIGS',configs),('SKIP','true' if skip_intro else 'false')]:helper=replace_once(helper,('@@'+k+'@@').encode(),v.encode(),'trace guard alias')
    anchor=b'local nav_cleanup'+nl;body=replace_once(body,anchor,anchor+helper+nl,'trace helper insert')
    rep('local function emit(message)','local function emit(message)\n assert(trace_guard(),"wrong isolated trace aliases")')
    rep('emit("MODULE_LOADED mode="..(ALLOW_USE and "allow_one_native_use" or "observe_only"))','trace_emit=emit\nif trace_guard() then emit("MODULE_LOADED mode="..(ALLOW_USE and "allow_one_native_use" or "observe_only")) end')
    rep('local function tick_inner(actor)','local function tick_inner(actor)\n if not trace_guard() then phase="done";return end')
    rep('if not (center==center and center>0 and center<2) then return nil,string.format("npc_center_outside_2m','if not (center==center and center>0 and center<=1.35) then return nil,string.format("npc_center_outside_1.35m')
    rep('ray>=2 or ray~=ray','ray>=1.6 or ray~=ray')
    rep('if f.center<2 and f.hit==f.id and f.ray<2 then','if f.center<=1.35 and f.hit==f.id and f.ray<1.6 then')
    rep('if f.center>1.72 then','if f.center>1.20 then')
    rep('math.max(next_at,now+2000)','math.max(next_at,now+1500)')
    # Explicit fixture dispatch labels; original native calls and exact arguments unchanged.
    rep('local ok,err=pcall(level.release_action,k.dik)','local ok,err=trace_native(level.release_action,k.dik,"fixture_nav_release")')
    rep('local ok,err=pcall(level.press_action,dik)','local ok,err=trace_native(level.press_action,dik,"fixture_nav_press")')
    rep('local pok,perr=pcall(level.press_action,e.dik)\n  local rok,rerr=pcall(level.release_action,e.dik)','local pok,perr=trace_native(level.press_action,e.dik,"fixture_use_press")\n  local rok,rerr=trace_native(level.release_action,e.dik,"fixture_use_release")')
    rep('local pok,perr=pcall(level.press_action,dik)\n local rok,rerr=pcall(level.release_action,dik)','local pok,perr=trace_native(level.press_action,dik,"fixture_reviewed_number_press")\n local rok,rerr=trace_native(level.release_action,dik,"fixture_reviewed_number_release")')
    # Passive restrictor baseline before the actual Use, post after flag even if strict talk hold partial.
    rep(' if not talk_pass then return end\n if not restr_before and not has_info("zvezdochet_talk_start") then',' if not restr_before and not has_info("zvezdochet_talk_start") and level.is_ui_shown() and not device():is_paused() and not game.has_active_tutorial() and phase~="waiting" then')
    # Quest controller starts after actual native Open screenshot rather than waiting long idle hold.
    rep(' if not ALLOW_QUEST_KEYS or qdone or not talk_pass then return end',' if not ALLOW_QUEST_KEYS or qdone or not (phase=="hold" or talk_pass) then return end')
    rep('function tick(actor,binder)\n local ok,err=pcall(tick_inner,actor)','function tick(actor,binder)\n pcall(trace_intro_tick,actor)\n local ok,err=pcall(tick_inner,actor)')
    # Original binder update and teardown anchors; read-only key trace before existing handlers.
    binder=edit(raw);bn=b'\r\n' if b'\r\n' in binder else b'\n'
    for d in ('press','release'):
        a=(f'function actor_binder:on_keyboard_{d}(key,binded_action)').encode()+bn
        binder=replace_once(binder,a,a+(f'\tpcall(op22_zvez_talk_probe.trace_key, "{d}", key, binded_action)').encode()+bn,'key trace '+d)
    return binder,body

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',type=Path,required=True);p.add_argument('--stage-report',type=Path,required=True);p.add_argument('--tag',required=True);p.add_argument('--allow-isolated-schema-reconstruction',action='store_true');p.add_argument('--seed-settings',action='store_true');p.add_argument('--no-pause-on-load',action='store_true');p.add_argument('--mode-safe-v136',action='store_true');p.add_argument('--allow-isolated-mode-safe-reconstruction',action='store_true');p.add_argument('--skip-intro-if-native-tick',action='store_true');g=p.add_mutually_exclusive_group(required=True);g.add_argument('--dry-run',action='store_true');g.add_argument('--prepare',action='store_true');a=p.parse_args()
    dev=a.game_root.resolve(strict=True);req(dev.name.casefold().endswith(' dev') and re.fullmatch(r'[a-z0-9_]{1,16}',a.tag),'unsafe DEV/tag')
    app=dev/('_appdata_ixray_ztrace_'+a.tag);scripts=dev/('_op22_ztrace_scripts_'+a.tag);configs=dev/('_op22_ztrace_configs_'+a.tag);cfg=dev/('fsgame_ztrace_'+a.tag+'.ltx')
    for f in (app,scripts,configs,cfg):req(f.resolve().parent==dev and not f.exists(),'unsafe/existing isolation target')
    src_s=(dev/'gamedata/scripts').resolve(strict=True);src_c=(dev/'gamedata/configs').resolve(strict=True);req(src_s.is_relative_to(dev) and src_c.is_relative_to(dev),'source escape')
    raw=(src_s/REL).read_bytes();req(sha(raw)==ACTOR,'clean actor required');raw_xml=(src_c/XML).read_bytes();xml=xml_edit(raw_xml);params=pause_off((src_c/PARAMS).read_bytes()) if a.no_pause_on_load else None
    raw_schema=(src_s/'m_netpk.script').read_bytes();req(not a.allow_isolated_mode_safe_reconstruction or a.mode_safe_v136,'explicit mode-safe flag required');schema,mode=mode_safe_candidate(raw_schema,a.allow_isolated_mode_safe_reconstruction) if a.mode_safe_v136 else schema_candidate(raw_schema,a.allow_isolated_schema_reconstruction);chosen_schema=sha(schema)
    movie=(src_c/MOVIE).read_bytes();req(sha(movie)==MOVIE_SHA,'original native movie config changed');intro=re.search(rb'<intro_dream2>(.*?)</intro_dream2>',movie,re.S);req(intro and re.search(rb'<play_each_item>1</play_each_item>',intro[1]) and re.search(rb'<can_be_stopped>on</can_be_stopped>',intro[1]) and re.search(rb'<function_on_stop>intro_dream.on_stop</function_on_stop>',intro[1]),'exact native original skip contract mismatch');req(HF(src_s/'intro_dream.script')==INTRO_SHA,'proven intro fix exact hash required')
    stage_sha,native,dll=verify_bin(dev,a.stage_report)
    raw_cfg=(dev/'fsgame.ltx').read_bytes();conf=config_clone(raw_cfg,app.name,scripts.name,configs.name)
    token=sha((str(dev)+'|'+a.tag+'|'+ACTOR+'|'+ORIG+'|'+chosen_schema+'|'+str(a.skip_intro_if_native_tick)+'|'+str(a.no_pause_on_load)).encode())[:24];binder,body=fixture(raw,app.name,scripts.name,configs.name,a.tag,token,a.skip_intro_if_native_tick)
    for b in (binder,body,schema):compile_only(b,dll)
    m={'game_root':str(dev),'tag':a.tag,'session_token':token,'prepared_ns':time.time_ns(),'app':app.name,'scripts':scripts.name,'configs':configs.name,'fsgame':cfg.name,'binder_before':ACTOR,'binder_after':sha(binder),'module_sha256':sha(body),'xml_before':ORIG,'xml_after':sha(xml),'config_sha256':sha(conf),'source_cfg_sha256':sha(raw_cfg),'live_schema_sha':sha(raw_schema),'schema_sha':chosen_schema,'schema_mode':mode,'native_skip_opt_in':a.skip_intro_if_native_tick,'no_pause_on_load':a.no_pause_on_load,'pause_before_sha':PAUSE_BEFORE if params else None,'pause_after_sha':sha(params) if params else None,'original_movie_sha':MOVIE_SHA,'deployed_intro_sha':INTRO_SHA,'native_stage_sha':stage_sha,'native_bin':native,'disposable_no_save':True,'allow_reviewed_quest_keys':True,'capture':True}
    print(json.dumps(m,indent=2,ensure_ascii=True))
    if a.dry_run:print('DRY_RUN PASS syntax and original XML exact reverse; NO WRITES');return
    no_engine();require_plain_tree(src_s);require_plain_tree(src_c);ht_s=tree_hash(src_s);ht_c=tree_hash(src_c)
    app.mkdir();[(app/k).mkdir() for k in ('savedgames','logs','screenshots','settings')]
    if a.seed_settings:
        base=(dev/'_appdata_ixray_').resolve(strict=True);req(base.is_relative_to(dev),'unsafe settings source')
        for k in ('user.ltx','ixr_options.ixr','ixr_options.ltx'):
            f=base/k
            if f.is_file():req(f.resolve().is_relative_to(base),'settings path escape');shutil.copy2(f,app/k)
        if (base/'settings').is_dir():
            for f in (base/'settings').glob('*.ltx'):req(f.resolve().is_relative_to(base/'settings'),'settings path escape');shutil.copy2(f,app/'settings'/f.name)
    req(not (src_s/MOD).exists(),'live trace module collision');shutil.copytree(src_s,scripts);shutil.copytree(src_c,configs)
    (scripts/REL).write_bytes(binder);(scripts/'m_netpk.script').write_bytes(schema);put_new(scripts/MOD,body);(configs/XML).write_bytes(xml);
    if params:(configs/PARAMS).write_bytes(params)
    put_new(cfg,conf)
    req(tree_hash(scripts,(REL,'m_netpk.script',MOD))==tree_hash(src_s,(REL,'m_netpk.script')) and tree_hash(configs,(XML,PARAMS) if params else (XML,))==tree_hash(src_c,(XML,PARAMS) if params else (XML,)),'unrelated clone bytes differ')
    req(tree_hash(src_s)==ht_s and tree_hash(src_c)==ht_c and HF(dev/'fsgame.ltx')==sha(raw_cfg),'live source changed independently')
    put_new(app/'ztrace_manifest.json',json.dumps(m,indent=2,ensure_ascii=True).encode('ascii'));print('PREPARE PASS; isolated new game, not launched')
if __name__=='__main__':main()
