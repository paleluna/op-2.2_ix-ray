#!/usr/bin/env python3
"""Stage and verify native item-use/grid fixture from an exact already verified fresh IX postquest seed. No live writes."""
from pathlib import Path
import argparse, importlib.util, json, re, shutil
ROOT=Path(__file__).resolve().parent
SEED_SHA="e0eb03872fe4f7b68c698bffb47e37078323078d627719b3af87ee634e79c2c0"
SEED_SIZE=2123606
HEALED_SHA="5f0bb4dee73b1983a7db15bf998aa2f181200be44c989951dc44e064082f81e2"
HEALED_SIZE=2150016
HEALED_PROOF_SHA="a8250de2676c42843e0efffcc83f3597b24720cdcf0ee902edbd647c6c7b5f8e"
HEALED_DIR=".local/agent-staging/actor-events/wave14-heal15"
HEALED_REPORT_SHA="d11421a8386264033838afced507ff8e03570353692e774297460ea96df294df"
PHASES=['CHARGER_BEFORE','CHARGER_INSERTED','CHARGER_EJECTED','CONTAINER_BEFORE','CONTAINER_INSERTED','CONTAINER_EJECTED']
MARKERS=['SEED_POSTQUEST_CONFIRMED','NATIVE_OPTION_PAUSE_OFF','INTRO_NORMAL_READY','SPAWN_DISPOSABLE_IDS','DISPOSABLE_ACTUAL_READY','NATIVE_INVENTORY_KEY_OPEN','ACTUAL_NATIVE_INVENTORY_RECEIVER','NATIVE_USE_EVENT','ACTUAL_VIEWER_CONSTRUCTED kind=charger','ACTUAL_VIEWER_TOP kind=charger','CHARGER_NATIVE_BATTERY_INSERT_PASS','CHARGER_NATIVE_BATTERY_EJECT_PASS','CHARGER_NATIVE_FUEL_INSERT_PASS','CHARGER_NATIVE_FUEL_EJECT_PASS','CHARGER_NATIVE_CLOSE_PASS','ARTIFACT_JUST_IN_TIME_SPAWN','ARTIFACT_ACTUAL_LOW_RADIATION_READY','NATIVE_USE_EVENT','ACTUAL_VIEWER_CONSTRUCTED kind=container','ACTUAL_VIEWER_TOP kind=container','CONTAINER_NATIVE_INSERT_PASS','CONTAINER_NATIVE_EJECT_PASS','CONTAINER_NATIVE_RESEAL_PASS','CONTAINER_NATIVE_CLOSE_PASS','NATIVE_INVENTORY_KEY_CLOSE','ACTOR_UNMODIFIED_HEALTH_READ','SCRIPT_GRID_ACTUAL_PASS']

def load(name,path):
    s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

def event_id(header):
    t=re.sub(r'/\*.*?\*/|//[^\r\n]*','',header.read_text(encoding='latin1'),flags=re.S)
    t=t[t.index('GE_RESPAWN,'):t.index('GE_FORCEDWORD')]
    names=[x.strip() for x in t.split(',') if x.strip()]
    if not all(re.fullmatch(r'\w+',x) for x in names) or len(names)!=len(set(names)) or names.count('GEG_OP22_PLAYER_ITEM_USE_ONLY')!=1:
        raise ValueError('native event enum not uniquely sequential')
    return names.index('GEG_OP22_PLAYER_ITEM_USE_ONLY')

def replace(h,b,old,new):
    nl=b'\r\n' if b'\r\n' in b else b'\n'
    old=old.replace(b'\n',nl);new=new.replace(b'\n',nl)
    h.require(b.count(old)==1,'fixture insertion exact anchor mismatch '+repr(old))
    return b.replace(old,new,1)

def payloads(h,source,tag,app,scripts,event,config,dll,healed):
    out={}
    rel='binders/bind_actor.script';b=(source/rel).read_bytes()
    out[rel]=replace(h,b,b'function actor_binder:update250(delta)\n\tTimer:update()\nend',b'function actor_binder:update250(delta)\n\tTimer:update()\n\top22_script_grid_probe.tick(self.object)\nend')
    for rel,kind,cls,before,after in [
      ('ui/charger_viewer.script','charger','CBViewer',b'\tself.object:binded_object().UI=self\nend',b'\tself.object:binded_object().UI=self\n\top22_script_grid_probe.observe("charger",self)\nend'),
      ('ui/container_viewer.script','container','CAViewer',b'\tself:InitControls()\n\tself:FillActorItems()\n\tself:FillContainerItems()\nend',b'\tself:InitControls()\n\tself:FillActorItems()\n\tself:FillContainerItems()\n\top22_script_grid_probe.observe("container",self)\nend')]:
        b=(source/rel).read_bytes();h.require(not re.search(rb'function\s+'+cls.encode()+rb':Update\s*\(',b),'existing real Update override; refuse replacement')
        b=replace(h,b,before,after);nl=b'\r\n' if b'\r\n' in b else b'\n'
        if kind=='charger':
            b=replace(h,b,b'function CBViewer:on_quit()\n',b'function CBViewer:on_quit()\n\top22_script_grid_probe.quit_observe("charger","entry",self)\n')
            b=replace(h,b,b'\tlevel.start_stop_menu(level.main_input_receiver(), true)\nend',b'\tlevel.start_stop_menu(level.main_input_receiver(), true)\n\top22_script_grid_probe.quit_observe("charger","exit",self)\nend')
        else:
            b=replace(h,b,b'function CAViewer:on_quit()\n',b'function CAViewer:on_quit()\n\top22_script_grid_probe.quit_observe("container","entry",self)\n')
            b=replace(h,b,b'\tself:GetHolder():start_stop_menu (self,true)\nend',b'\tself:GetHolder():start_stop_menu (self,true)\n\top22_script_grid_probe.quit_observe("container","exit",self)\nend')
        b+=nl+(f'local op22_original_grid_quit={cls}.on_quit\nfunction {cls}:on_quit()\n  local trace=(debug and debug.traceback) or tostring\n  local ok,err=xpcall(function()op22_original_grid_quit(self)end,trace)\n  if not ok then op22_script_grid_probe.quit_error("{kind}",err);error(err,0)end\nend\nfunction {cls}:Update()\n  CUIScriptWnd.Update(self)\n  op22_script_grid_probe.view_tick(self)\nend\n'.encode().replace(b'\n',nl))
        out[rel]=b
    t=(ROOT/'op22_script_grid_probe.script').read_bytes()
    for k,v in {'TAG':tag,'APP':app,'SCRIPTS':scripts,'EVENT':str(event),'CONFIG':config,'HEALED':'true' if healed else 'false'}.items():
        token=('@'+ '@'+k+'@@').encode();h.require(t.count(token)==1,'probe token count');t=t.replace(token,v.encode())
    h.require(b'@@' not in t,'unresolved probe placeholder');out['op22_script_grid_probe.script']=t
    for rel,b in out.items():
        h.compile_only(b,dll)
    return out

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--repo',type=Path,required=True);ap.add_argument('--game-root',type=Path,required=True);ap.add_argument('--lua-dll',type=Path);ap.add_argument('--bin',default='bin_ixray_wave12');ap.add_argument('--tag',required=True);ap.add_argument('--event-header',type=Path,help='only valid with --plan; candidate source proof');
    ap.add_argument('--healed-seed',action='store_true',help='exact original heal15 native F5 checkpoint: real bound medkit, stationary, no injected items, immutable raw proof')
    ap.add_argument('--config-candidate',type=Path,help='exact isolated original viewer font candidate manifest; no live config writes');
    ap.add_argument('--atlas-candidate',type=Path,help='exact original charger three-region texture descriptor candidate manifest; no live writes')
    ap.add_argument('--background-candidate',type=Path,help='exact original charger background descriptor (one additional ID); no live writes')
    g=ap.add_mutually_exclusive_group(required=True);g.add_argument('--plan',action='store_true');g.add_argument('--prepare',action='store_true');g.add_argument('--check',action='store_true');a=ap.parse_args()
    repo=a.repo.resolve(strict=True);dev=a.game_root.resolve(strict=True);h=load('fixture_helper',repo/'tests/timer_pending_isolated/timer_pending_runtime_fixture_v2.py')
    h.require(dev.name.lower().endswith(' dev') and re.fullmatch(r'[a-z0-9_]{1,24}',a.tag),'unsafe fixture root or tag')
    h.require(re.fullmatch(r'bin_ixray_[a-zA-Z0-9_]+',a.bin),'non-isolated engine bin')
    appname='_appdata_ixray_grid_'+a.tag;scriptname='_op22_grid_scripts_'+a.tag;cfgname='fsgame_grid_'+a.tag+'.ltx';configname='_op22_grid_configs_'+a.tag;seedname='op22_grid_'+a.tag+'_seed'
    app=h.target(dev,appname);clone=h.target(dev,scriptname);cfg=h.target(dev,cfgname);source=(dev/'gamedata/scripts').resolve(strict=True)
    h.require(source.is_relative_to(dev),'live scripts outside DEV')
    config_source=(dev/'gamedata/configs').resolve(strict=True);config_clone=h.target(dev,configname)
    seedproof=None;seed_sha=SEED_SHA;seed_size=SEED_SIZE;seed=(repo/'.local/agent-staging/actor-events/wave11-postquest-source/firstquest_native.scop').resolve(strict=True)
    if a.healed_seed:
        h.require(a.bin=='bin_ixray_wave14','healed seed requires exact Wave14 native runtime')
        h.require(h.hashfile(repo/'docs/RUNTIME_TEST_93_WAVE14_LEGACY_HUD_CONDITION_NATIVE_HEAL_QUICKSAVE_PASS.json')==HEALED_REPORT_SHA and h.hashfile(config_source/'system.ltx')=='520aa45f9d1115f4077950630dc87e2d0fbb98859dfaa3a7aaaa0e2203f76ef6','actual healed report93 or paired live configuration changed')
        sd=(repo/HEALED_DIR).resolve(strict=True);h.require(sd.is_relative_to(repo) and not sd.is_relative_to(dev),'unsafe healed checkpoint directory')
        p=sd/'checkpoint_proof.json';h.require(h.hashfile(p)==HEALED_PROOF_SHA,'sealed heal15 raw proof changed');proof=json.loads(p.read_text(encoding='utf-8'))
        h.require(proof['checkpoint_sha256']==HEALED_SHA and proof['checkpoint_bytes']==HEALED_SIZE and proof['source_save_sha']==SEED_SHA and proof['preserved_checkpoint']==HEALED_DIR+'/healthy_firstquest.scop','healed checkpoint provenance mismatch')
        h.require(proof['native_condition_spawn']['after_disable']==0 and proof['native_condition_spawn']['god']==0 and proof['server_absent_at_first_verified_effect'] is True and proof['raw_medkit_id_absent']==39451 and proof['raw_saved']['actor_owned']=={'1':'device_torch','2':'device_pda','39450':'wpn_pm'} and .35<proof['raw_saved']['health']<.45,'healed checkpoint actual actor/medkit raw proof mismatch')
        h.require(len(proof['terminal'])==1 and 'walk_pulses=0 turn_pulses=0 distance_m=0.000 medkit_dispatches=1 quicksave_dispatches=1' in proof['terminal'][0],'healed checkpoint was not one real medkit/F5, stationary')
        seed=(sd/'healthy_firstquest.scop').resolve(strict=True);seed_sha=HEALED_SHA;seed_size=HEALED_SIZE;seedproof={'proof_path':str(p),'proof_sha256':HEALED_PROOF_SHA,'report93_sha256':HEALED_REPORT_SHA,'raw_actor_health':proof['raw_saved']['health'],'actor_owned':proof['raw_saved']['actor_owned'],'raw_medkit_id_absent':39451,'original_source_sha':SEED_SHA}
    h.require(config_source.is_relative_to(dev) and seed.is_relative_to(repo) and not seed.is_relative_to(dev) and seed.stat().st_size==seed_size and h.hashfile(seed)==seed_sha,'unsafe config or unexpected immutable IX seed')
    config_payloads={};config_candidate=None
    if a.config_candidate:
        mod=load('viewer_fonts',repo/'pending-candidates/wave13-ui-chain/viewer-fonts/stage_viewer_fonts.py')
        config_payloads,config_candidate=mod.candidate_payloads(repo,config_source,a.config_candidate)
    atlas_candidate=None
    if a.atlas_candidate:
        p=a.atlas_candidate.resolve(strict=True);h.require(p==repo/'pending-candidates/wave13-ui-chain/charger-atlas/CHARGER_ATLAS.json' and h.hashfile(p)=='01c0db003342443e0a4c752b00c6328396f618709877a339149f5cc412c44a27','atlas candidate manifest mismatch')
        m0=json.loads(p.read_text(encoding='utf-8'));k=m0['file'].removeprefix('gamedata/configs/');new=(p.parent/'op22_charger_atlas.xml').read_bytes()
        h.require(k=='ui/textures_descr/op22_charger_atlas.xml' and m0['before_sha256'] is None and not (config_source/k).exists() and h.sha(new)==m0['after_sha256']=='893b80377c05d2da1edf317d9b5c5316d30f218910bc81f32becaad91158e0e2','atlas candidate new-file gate failed')
        h.require(h.hashfile(dev/'gamedata/textures/ui/ui_inventory2.dds')==m0['dev_dds_exact_sha256'],'exact original backing DDS changed')
        for f in (config_source/'ui/textures_descr').glob('*.xml'):
            h.require(not any(('id="'+i['id']+'"').encode() in f.read_bytes() or ("id='"+i['id']+"'").encode() in f.read_bytes() for i in m0['descriptor']),'atlas ID collision: '+str(f))
        config_payloads[k]=new;atlas_candidate={'manifest_sha256':h.hashfile(p),'file':m0['file'],'after_sha256':m0['after_sha256'],'dds_sha256':m0['dev_dds_exact_sha256']}
    background_candidate=None
    if a.background_candidate:
        p=a.background_candidate.resolve(strict=True);h.require(p==repo/'pending-candidates/wave13-ui-chain/charger-background/CHARGER_BACKGROUND.json' and h.hashfile(p)=='dbe014fa7de829a52b4865267911527d1eeb03ef6ca342067d24fe33c619051c','background candidate manifest mismatch')
        m0=json.loads(p.read_text(encoding='utf-8'));k=m0['file'].removeprefix('gamedata/configs/');new=(p.parent/'op22_charger_background.xml').read_bytes()
        h.require(k=='ui/textures_descr/op22_charger_background.xml' and m0['before_sha256'] is None and not (config_source/k).exists() and h.sha(new)==m0['after_sha256']=='535a3de6ef76aa2bd22bf32a7678a598dcba33eaa886449ab5ee567c04916c11','background exact new-file gate failed')
        h.require(h.hashfile(dev/'gamedata/textures/ui/ui_inventory2.dds')==m0['dev_dds_exact_sha256'],'exact original backing DDS changed')
        for f in (config_source/'ui').rglob('*.xml'):
            h.require(not re.search(rb'\bid\s*=\s*["\']ui_pzu["\']',f.read_bytes()),'background ID collision: '+str(f))
        config_payloads[k]=new;background_candidate={'manifest_sha256':h.hashfile(p),'file':m0['file'],'after_sha256':m0['after_sha256'],'dds_sha256':m0['dev_dds_exact_sha256']}
    if a.check:
        manifest=json.loads((app/'op22_grid_manifest.json').read_text(encoding='utf-8'));h.require(manifest['tag']==a.tag and manifest['game_root']==str(dev) and manifest['bin']==a.bin and manifest['config_sha']==h.hashfile(cfg),'fixture manifest mismatch')
        h.require(manifest['live_scripts_sha']==h.tree_hash(source),'live source changed during fixture; cannot claim isolated proof')
        h.require(manifest['clone_scripts_sha']==h.tree_hash(clone),'isolated script tree changed since preflight')
        seedcopy=(app/'savedgames'/(seedname+'.scop')).resolve(strict=True);h.require(seedcopy.is_relative_to(app/'savedgames') and h.hashfile(seedcopy)==h.hashfile(seed)==seed_sha and seedcopy.stat().st_size==seed_size and manifest['seed_source']==str(seed) and manifest['seed_sha']==seed_sha and manifest.get('seed_size',SEED_SIZE)==seed_size and manifest.get('seed_proof')==seedproof,'immutable IX seed changed')
        h.require(manifest['config_live_tree_sha']==h.tree_hash(config_source) and manifest['config_clone_tree_sha']==h.tree_hash(config_clone) and manifest['config_param_before_sha']==h.hashfile(config_source/'op22_params.ltx') and manifest['config_param_after_sha']==h.hashfile(config_clone/'op22_params.ltx'),'live or isolated config changed')
        h.require(manifest.get('config_candidate')==config_candidate and manifest.get('atlas_candidate')==atlas_candidate and manifest.get('background_candidate')==background_candidate,'actual isolated candidate identity mismatch')
        for k,v in config_payloads.items():h.require((config_clone/k).read_bytes()==v,'actual isolated candidate postimage changed: '+k)
        exe=dev/a.bin/'xrEngine.exe';game=dev/a.bin/'xrGame.dll';h.require(h.hashfile(exe)==manifest['engine_sha'] and h.hashfile(game)==manifest['game_sha'],'native binaries changed')
        run=json.loads((app/'op22_grid_run.json').read_text(encoding='utf-8-sig'));h.require(run['reason']=='probe_pass_request' and run['exit_code']==0 and run['engine_sha'].lower()==manifest['engine_sha'] and run['game_sha'].lower()==manifest['game_sha'],'actual controlled run did not complete successfully')
        probe=app/('op22_script_grid_'+a.tag+'.probe');report=probe.read_text(encoding='ascii');h.require('INCONCLUSIVE' not in report,'actual fixture inconclusive')
        if a.healed_seed:
            actual_healed=re.findall(r'HEALED_NATIVE_SEED_RESTORED actual_actor_health=([0-9.]+) no_health_setter',report);h.require(len(actual_healed)==1 and float(actual_healed[0])>=.35,'actual healed native seed HP not restored')
        report_lines=report.splitlines();pos=-1
        for marker in MARKERS:
            pos=next((i for i in range(pos+1,len(report_lines)) if report_lines[i].startswith(marker)),None);h.require(pos is not None,'missing/out-of-order proof '+marker)
        if atlas_candidate or background_candidate:
            h.require(re.findall(r'NATIVE_QUIT_FOCUS kind=(charger|container) frame=\d+ distinct_frame_wait=180',report)==['charger','container'],'actual physical quit focus timing missing')
            callbacks=re.findall(r'NATIVE_QUIT_CALLBACK kind=(charger|container) side=(entry|exit) ([^\r\n]+)',report)
            h.require([(k,s) for k,s,_ in callbacks]==[('charger','entry'),('charger','exit'),('container','entry'),('container','exit')] and all('diagnostic_error=' not in st for *_,st in callbacks),'actual original Quit callbacks/receiver states not proven')
            h.require(re.findall(r'NATIVE_QUIT_AFTER kind=(charger|container)',report)==['charger','container'],'actual post-Quit receiver state missing')
        h.require(report.count('SCRIPT_GRID_ACTUAL_PASS')==1 and report.count('NATIVE_CLICK point=')==16 and report.count('NATIVE_DOUBLE_CLICK exact_cell=')==7,'unexpected physical click count')
        dbl=[int(x) for x in re.findall(r'NATIVE_DOUBLE_CLICK exact_cell=\w+ id=\w+ elapsed_ms=(\d+)',report)];h.require(len(dbl)==7 and all(0<=x<250 for x in dbl),'physical native double-click timing outside original window')
        exp=[int(x) for x in re.findall(r'CONTAINER_NATIVE_(?:INSERT|RESEAL)_PASS[^\r\n]*exposure_ms=(\d+)',report)];h.require(len(exp)==2 and all(0<=x<=10000 for x in exp),'positive artifact exposure not bounded')
        keys=re.findall(r'NATIVE_INVENTORY_KEY_(OPEN|CLOSE) current_bound_dik=(\d+)',report);h.require(len(keys)==2 and keys[0][0]=='OPEN' and keys[1][0]=='CLOSE' and keys[0][1]==keys[1][1] and int(keys[0][1])>0,'native current inventory key open/close not physically proven')
        events=re.findall(r'NATIVE_USE_EVENT id=(\d+) section=(\w+) event=(\d+)',report);h.require([s for _,s,_ in events]==['portable_charger','arc_art_box_basic'] and all(int(e)==manifest['native_event_id'] for *_,e in events),'wrong actual native event')
        logs=list((app/'logs').glob('*.log'));h.require(len(logs)==1,'expected single isolated new game log');log=logs[0];lines=log.read_text(encoding='cp1251',errors='replace')
        h.require('* Creating new game' not in lines and '* Game '+seedname+' is successfully loaded' in lines and '* Loading spawn registry' in lines,'not exact saved IX postquest load')
        if atlas_candidate or background_candidate:
            h.require(not re.search(r"Can't find texture '(?:ui_inv_exo_power_progress|ui_inv_pzu|ui_inv_pzu_s)'",lines),'actual original charger texture atlas still missing')
        if background_candidate:h.require("Can't find texture 'ui_pzu'" not in lines,'actual original charger background texture still missing')
        for pattern in [r'^FATAL ERROR\s*$',r'\[LUA\] Error:',r'!!!DLTX ERROR',r'Cannot register class',r'OP22 missing callback:']:
            h.require(not re.search(pattern,lines,re.M),f'actual engine error: {pattern}')
        h.require(set(x.name for x in (app/'savedgames').iterdir())=={seedname+'.scop'},'unexpected new save generated')
        cap=load('capture',repo/'pending-candidates/wave9-native-hud/collect-native-hud-captures.py');rows=[(n,int(t),int(f),u) for n,t,f,u in re.findall(r'CAPTURE_REQUEST phase=(\w+) epoch=(\d+) frame=(\d+) tag=(\w+)',report)]
        h.require([n for n,*_ in rows]==PHASES and all(u==a.tag for *_,u in rows) and all(x[1]<y[1] and x[2]<y[2] for x,y in zip(rows,rows[1:])),'native capture request order')
        shots=sorted((f for f in (app/'screenshots').iterdir() if f.is_file() and f.name.startswith('ss_') and f.suffix.lower() in ('.png','.jpg','.tga')),key=lambda f:(f.stat().st_mtime_ns,f.name));h.require(len(shots)==6,'expected six isolated actual renders')
        entries=[]
        for (phase,t,frame,u),f in zip(rows,shots):
            h.require(f.resolve(strict=True).is_relative_to(app/'screenshots'),'unsafe capture path');b=f.read_bytes();s=f.stat();h.require(t-1<=s.st_mtime_ns/1e9<=t+11,'capture timing mismatch');dims=cap.image_dimensions(b,f.suffix.lower());h.require(dims==(1920,1200),'unexpected actual render size');entries.append({'phase':phase,'file':f.name,'sha256':h.sha(b),'bytes':len(b),'dimensions':dims,'request_epoch':t,'frame':frame,'mtime_ns':s.st_mtime_ns})
        out={'result':'ACTUAL_NATIVE_SCRIPT_GRID_PASS_VISUAL_INSPECTION_REQUIRED','probe_sha':h.hashfile(probe),'log_sha':h.hashfile(log),'engine_sha':manifest['engine_sha'],'game_sha':manifest['game_sha'],'native_event_id':manifest['native_event_id'],'immutable_ix_seed_sha':seed_sha,'seed_proof':seedproof,'isolated_pause_off':'verified actual config only','isolated_config_candidate':manifest.get('config_candidate'),'isolated_atlas_candidate':manifest.get('atlas_candidate'),'isolated_background_candidate':manifest.get('background_candidate'),'screenshots':entries,'scope':'Physical native mouse selection, double-click moves/ejects/reseals original viewers, native use event bypasses only inventory popup click. Positive sample just-in-time and finally shielded; no actor health setters. No storage/drag coverage.'}
        p=app/'op22_grid_evidence.json';p.write_text(json.dumps(out,indent=2),encoding='utf-8');print(json.dumps(out,indent=2));return
    h.require(not a.event_header or a.plan,'unbuilt candidate event header is plan-only')
    header=(a.event_header or repo/'.local/ixray-source/src/xrServerEntities/xrMessages.h').resolve(strict=True);event=event_id(header)
    dll=(a.lua_dll or dev/a.bin/'lua51.dll').resolve(strict=True)
    h.require(not app.exists() and not clone.exists() and not cfg.exists() and not config_clone.exists(),'fresh aliases required');h.require(not (source/'op22_script_grid_probe.script').exists(),'live probe contamination')
    payload=payloads(h,source,a.tag,appname,scriptname,event,configname,dll,a.healed_seed)
    orig=(dev/'fsgame.ltx').read_bytes();cfgb=h.cfg_bytes(orig,appname,scriptname)
    lines=[];n=0
    for line in cfgb.splitlines(True):
        if line.startswith(b'$game_config$'):
            h.require(line.count(b'$game_data$')==1 and line.count(b'configs\\')==1,'unexpected config alias');line=line.replace(b'$game_data$',b'$fs_root$').replace(b'configs\\',configname.encode()+b'\\');n+=1
        lines.append(line)
    h.require(n==1,'ambiguous config FS alias');cfgb=b''.join(lines)
    raw=(config_source/'op22_params.ltx').read_bytes();rx=rb'(?m)^([ \t]*pause_on_load[ \t]*=[ \t]*)on([ \t]*\r?$)';h.require(len(re.findall(rx,raw))==1,'expected exact one live pause_on_load=on');changed=re.sub(rx,rb'\g<1>off\g<2>',raw,count=1)
    m={'tag':a.tag,'game_root':str(dev),'bin':a.bin,'appdata':appname,'scripts':scriptname,'fsgame':cfgname,'config_sha':h.sha(cfgb),'event_header_sha':h.hashfile(header),'native_event_id':event,'seed_name':seedname,'seed_source':str(seed),'seed_sha':seed_sha,'seed_size':seed_size,'seed_proof':seedproof,'config_clone_alias':configname,'config_param_before_sha':h.sha(raw),'config_param_after_sha':h.sha(changed),'payloads':{k:{'before':h.hashfile(source/k) if (source/k).exists() else None,'after':h.sha(v)} for k,v in payload.items()}}
    m['config_candidate']=config_candidate;m['atlas_candidate']=atlas_candidate;m['background_candidate']=background_candidate
    if a.plan:print(json.dumps(m,indent=2));print('PLAN four exact isolated Lua payloads compile with native Lua DLL. No writes or launch.');return
    h.require(h.hashfile(source/'m_netpk.script')=='ed00c47735ec6d62f46c8b513766305cfd4183c0f229bab5114585c53107aab8','requires exact proven v137 radiation schema before actual fixture')
    h.require(h.hashfile(source/'binders/bind_actor.script')=='35899bb363462622fca8607acc449306bedd4a14bbddcf7d35483cbf29310c49','live actor binder must be clean verified preimage, no temporary probe')
    h.require(h.hashfile(header)=='9f668bf1fe312ed153c879fa11116de4ef73ac1fc65d28e212686e4a643573c7','actual native use-only event header not exact staged')
    native=repo/'.local/ixray-source/src/xrGame';h.require(h.hashfile(native/'ScriptXMLInit.cpp')==('9642230b88b84d672ee1850e8d298f020c9374e43895d3d2e3581537b4344fc0' if a.bin=='bin_ixray_wave14' else 'ffd0f3ffd755c92d4a240a7441d151f1cd865555b2c2986d004330cb492b7f55') and h.hashfile(native/'ui/UICellItem.h')=='5acd0d05579735da99a675bef080dcd3a2e4a26081c86833fd557ef1f0324c47' and h.hashfile(native/'ui/UICellCustomItems.cpp')=='6cdb029812a4705188c8300976c30bae8ef29394fd80d4cbbc3a5c43fc9099dc','actual native grid V4, tombstone guard or original legacy layout not exact integrated')
    h.no_engine();h.require(dll==dev/a.bin/'lua51.dll','actual fixture must compile against selected native bin Lua DLL');h.require((dev/a.bin/'xrEngine.exe').is_file() and (dev/a.bin/'xrGame.dll').is_file(),'actual engine/game native binaries absent')
    h.require_plain_tree(source);h.require_plain_tree(config_source);template=(dev/'_appdata_ixray_').resolve(strict=True);h.require(template.is_relative_to(dev),'live profile outside DEV');h.require_plain_tree(template/'settings')
    live=h.tree_hash(source);m['live_scripts_sha']=live;m['engine_sha']=h.hashfile(dev/a.bin/'xrEngine.exe');m['game_sha']=h.hashfile(dev/a.bin/'xrGame.dll');m['lua_sha']=h.hashfile(dll)
    shutil.copytree(source,clone)
    for k,v in payload.items():
        dst=(clone/k).resolve();h.require(dst.is_relative_to(clone),'probe path escaped isolated clone');dst.write_bytes(v);h.require(dst.read_bytes()==v,'payload write mismatch')
    h.require(h.tree_hash(clone,tuple(payload))==h.tree_hash(source,tuple(payload)) and h.tree_hash(source)==live,'other cloned/live scripts changed');m['clone_scripts_sha']=h.tree_hash(clone)
    app.mkdir();[(app/k).mkdir() for k in ('logs','screenshots','savedgames')];shutil.copytree(template/'settings',app/'settings')
    for name in ('user.ltx','ixr_options.ixr'):
        src=(template/name).resolve(strict=True);h.require(src.is_relative_to(template),'profile file outside DEV');shutil.copy2(src,app/name)
    seedcopy=app/'savedgames'/(seedname+'.scop');shutil.copy2(seed,seedcopy);h.require(seedcopy.stat().st_size==seed_size and h.hashfile(seedcopy)==h.hashfile(seed)==seed_sha,'IX immutable seed copy mismatch')
    config_live=h.tree_hash(config_source);exceptions=('op22_params.ltx',*config_payloads);config_other=h.tree_hash(config_source,exceptions);shutil.copytree(config_source,config_clone);h.require(h.tree_hash(config_clone)==config_live,'exact isolated config clone mismatch');(config_clone/'op22_params.ltx').write_bytes(changed)
    for k,v in config_payloads.items():
        dst=(config_clone/k).resolve();h.require(dst.is_relative_to(config_clone) and dst.parent.is_dir(),'isolated viewer config path escaped clone');dst.write_bytes(v);h.require(dst.read_bytes()==v,'isolated config candidate postimage mismatch: '+k)
    h.require(h.tree_hash(config_clone,exceptions)==config_other and h.tree_hash(config_source)==config_live,'other cloned/live configs changed');m['config_live_tree_sha']=config_live;m['config_clone_tree_sha']=h.tree_hash(config_clone)
    cfg.write_bytes(cfgb);h.require(h.hashfile(cfg)==m['config_sha'],'isolated fsgame mismatch');(app/'op22_grid_manifest.json').write_text(json.dumps(m,indent=2,ensure_ascii=True),encoding='utf-8')
    print(json.dumps(m,indent=2));print('PREPARED fresh isolated clone/profile/config and exact IX seed; live scripts/config/seed unchanged. No engine launch.')
if __name__=='__main__':main()
