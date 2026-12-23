#!/usr/bin/env python3
"""Stand-alone real native Options UI fixture. No live gamedata or saved games edited."""
from pathlib import Path
import argparse, importlib.util, json, re, shutil, time
ROOT=Path(__file__).resolve().parent
def load_file(n,p):
    spec=importlib.util.spec_from_file_location(n,p)
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
MAIN='ui/ui_main_menu.script'
OPT='ui/ui_mm_opt_main.script'
MOD='op22_visible_options_probe.script'
PHASES=['CONTROLS_ORIGINAL','CONTROLS_PREVIEW','MAIN_CANCEL','CONTROLS_REOPEN','CONTROLS_PREVIEW_AGAIN','MAIN_ACCEPT','MAIN_RETURN']
def edit(raw,name,method):
    nl=b'\r\n' if b'\r\n' in raw else b'\n'
    anchor= ('function '+name+':Update()').encode()+nl+b'\tCUIScriptWnd.Update(self)'+nl+b'end'
    assert raw.count(anchor)==1,'update block not unique '+name
    assert b'op22_visible_options_probe' not in raw
    return raw.replace(anchor,anchor[:-3]+b'\top22_visible_options_probe.'+method.encode()+b'(self)'+nl+b'end',1)
def put_new(path,data):
    with path.open('xb') as f:f.write(data)
def run():
    p=argparse.ArgumentParser()
    p.add_argument('--repo',required=True,type=Path);p.add_argument('--game-root',required=True,type=Path);p.add_argument('--lua-dll',required=True,type=Path)
    p.add_argument('--tag',required=True);p.add_argument('--seed-settings',action='store_true');p.add_argument('--candidate',type=Path,help='optional exact staged native-option candidate (isolated configs+scripts copies)')
    g=p.add_mutually_exclusive_group(required=True);g.add_argument('--plan',action='store_true');g.add_argument('--prepare',action='store_true');g.add_argument('--check',action='store_true')
    a=p.parse_args()
    h=load_file('fixture',a.repo/'tests/timer_pending_isolated/timer_pending_runtime_fixture_v2.py')
    require,sha,hashfile=h.require,h.sha,h.hashfile
    dev=a.game_root.resolve(strict=True);require(dev.name.casefold().endswith(' dev'),'DEV only')
    tag=a.tag;require(re.fullmatch(r'[a-z0-9_]{1,24}',tag),'safe ASCII tag required')
    an='_appdata_ixray_options_'+tag;sn='_op22_options_scripts_'+tag;cn='fsgame_options_'+tag+'.ltx'
    app=h.target(dev,an);scripts=h.target(dev,sn);cfg=h.target(dev,cn)
    config_name='_op22_options_configs_'+tag if a.candidate else 'gamedata/configs'
    config_src=(dev/'gamedata/configs').resolve(strict=True)
    config_clone=h.target(dev,config_name) if a.candidate else config_src
    src=(dev/'gamedata/scripts').resolve(strict=True);require(src.is_relative_to(dev),'source escaped')
    if a.check:
        m=json.loads((app/'op22_options_manifest.json').read_text(encoding='ascii'))
        require(m['tag']==tag and m['game_root']==str(dev) and hashfile(cfg)==m['config_sha'],'manifest mismatch')
        for path,sha256 in m['clone_files'].items():
            require(hashfile(scripts/path)==sha256,'clone changed '+path)
        for path,sha256 in m.get('config_clone_files',{}).items():
            require(hashfile(config_clone/path)==sha256,'config clone changed '+path)
        evidence=app/f'op22_visible_options_{tag}.probe'
        logs=sorted((app/'logs').glob('*.log'));require(len(logs)==1,'one fresh native log required')
        log=logs[0].read_bytes().decode('cp1251',errors='replace')
        text=evidence.read_text(encoding='ascii',errors='replace') if evidence.exists() else ''
        print(text)
        require('MAIN_READY' in text and 'OPTIONS_CALLBACK_RETURNED' in text and 'OPTIONS_READY' in text,'actual main/options callbacks did not complete')
        require(text.count('NATIVE_OPTIONS_DRAW_REQUEST_PASS captures=7')==1 and text.count('CANCEL_RETURNED')==1 and text.count('SETTINGS_UNCHANGED')==1,'full sequence failed')
        require('FATAL ERROR' not in log and '[LUA] Error:' not in log and '!!!DLTX ERROR' not in log and 'Creating new game' not in log,'runtime error or non-menu world')
        if m.get('custom_aliases_expected'):
            keys=re.findall(r'CUSTOM_ACTION_READBACK index=(\d+) name=(custom\d+) handler=(true|false)',text)
            require(keys==[(str(i),'custom'+str(i),'true') for i in range(1,7)],'six actual native custom handlers missing')
            require(not re.search(r'action_name use_user_action[0-5]\b',log),'legacy unmapped custom row warning')
            expected_unavailable={'car_body_take_all','creep','crouch_toggle','use_quick_slot0','use_quick_slot1','use_quick_slot2','use_quick_slot3','use_quick_slot4','wpn_gl_ops','wpn_scope_ops','wpn_sl_ops'}
            unavailable=set(re.findall(r'OP22 legacy key binding unavailable: \[([^\]]+)\]',log))
            require(unavailable==expected_unavailable,'native unsupported action set mismatch '+str(sorted(unavailable)))
            print('NATIVE_UNSUPPORTED_ACTIONS 17 original -> 11 retained N/A; six actual custom aliases restored')
            require("Can't find texture 'ui_cb_arrow_e'" not in log and "Can't find texture 'ui_cb_arrow_h'" not in log,'old arrow warning remains')
        if m.get('reset_disabled_expected'):
            require(text.count('DEFAULT_DISABLED_GUARD_PASS')==1 and text.count('BIND_LIST_BEFORE_DISABLED_DEFAULT')==1 and text.count('BIND_LIST_AFTER_DISABLED_DEFAULT')==1 and text.count('BIND_LIST_AFTER_CANCEL')==1,'disabled reset guard did not execute')
            lists=re.findall(r'--- Bind list start ---\s*\r?\n(.*?)--- Bind list end\s+---',log,re.S)
            def bind_rows(block):
                return re.findall(r'\[([^\]]+)\] primary is\[([^\]]*)\] secondary is\[([^\]]*)\] gamepad primary is \[([^\]]*)\] gamepad secondary is \[([^\]]*)\]',block)
            require(len(lists)>=3,'three real native binding lists required')
            a1,a2,a3=[bind_rows(x) for x in lists[-3:]]
            require(len(a1)>50 and len(a1)==len(a2)==len(a3) and any(x[1]!='nullptr' for x in a1) and a1==a2==a3,'native keyboard/gamepad bind list changed')
            print('DISABLED_DEFAULT_NATIVE_BINDINGS_UNCHANGED',len(a1),'actions, primary/secondary keyboard and gamepad; Cancel verified')
        require(text.count('DEFAULT_TRANSACTION_PASS')==1 and text.count('ACCEPT_RETURNED')==1,'actual native transaction not completed')
        require(re.findall(r'DEFAULT_SNAPSHOT (\w+)',text)==['before','preview','after_cancel','preview_again','after_accept'],'snapshot sequence incomplete')
        def read_bindings(path):
            lines=path.read_text(encoding='cp1251',errors='strict').splitlines()
            cmds={'bind','bind_sec','bind_gamepad','bind_gamepad_sec','bind_console','slot_0','slot_1','slot_2','slot_3'}
            return [x.split() for x in lines if x.split() and x.split()[0] in cmds]
        snaps=[read_bindings(app/('op22_defaults_'+label+'.ltx')) for label in ('before','preview','after_cancel','preview_again','after_accept')]
        before,preview,cancel,preview2,accept=snaps
        require(before==preview==cancel==preview2,'live keyboard/gamepad/console/quick slot values changed before Accept')
        require(all([cmd,'custom1',key] in before for cmd,key in [('bind','kF11'),('bind_sec','kF10'),('bind_gamepad','cSTART'),('bind_gamepad_sec','cBACK')]),'real nondefault keyboard and gamepad sentinel missing')
        require(any(row[0]=='bind_console' and 'rs_fps_limit' in ' '.join(row) and 'kF8' in ' '.join(row) for row in before),'real console sentinel missing')
        require(['slot_0','bandage'] in before and ['slot_0','medkit'] in accept,'real quick-slot default did not reset')
        require(not any(len(row)>1 and row[1]=='custom1' for row in accept) and not any(row[0]=='bind_console' for row in accept),'default did not remove isolated custom/console binds')
        # Independent simulator of the exact native base/SOC keyboard and gamepad command order.
        source=(a.repo/'.local/ixray-source/src/xrEngine/xr_level_controller.cpp').read_text(encoding='latin1')
        table=source[source.index('ENGINE_API _action  actions[]'):source.index('_keyboard keyboards[]')]
        actions={name:(kg,ag) for name,_id,kg,ag in re.findall(r'\{\s*"([^"]+)"\s*,\s*(\w+)\s*,\s*(\w+)\s*,\s*(\w+)\s*\}',table)}
        keytable=source[source.index('_keyboard keyboards[]'):source.index('void initialize_bindings()')]
        names=set(re.findall(r'\{\s*"([^"\n]+)"',keytable))
        ideal={name:[None,None,None,None] for name in actions}
        slots={}
        for name in ('default_controls.ltx','default_controls_soc.ltx'):
            actual=(config_clone/'ixray_settings'/name).read_text(encoding='ascii').splitlines()
            for line in actual:
                x=line.split()
                if len(x)==2 and x[0].startswith('slot_'):slots[x[0]]=x[1]
                if len(x)!=3 or x[0] not in ('bind','bind_sec','bind_gamepad','bind_gamepad_sec'):continue
                cmd,action,key=x
                if action not in actions or key not in names:continue
                idx=('bind','bind_sec','bind_gamepad','bind_gamepad_sec').index(cmd);ideal[action][idx]=key;kg,ag=actions[action]
                for other,(okg,oag) in actions.items():
                    if other==action or {kg,okg}=={'_sp','_mp'} or ag!=oag:continue
                    for peer in range((idx//2)*2,(idx//2)*2+2):
                        if ideal[other][peer]==key:ideal[other][peer]=None
        expected={(cmd,action,key) for action,values in ideal.items() for cmd,key in zip(('bind','bind_sec','bind_gamepad','bind_gamepad_sec'),values) if key is not None}
        actual={tuple(row) for row in accept if row[0] in ('bind','bind_sec','bind_gamepad','bind_gamepad_sec')}
        require(actual==expected,'actual accepted native defaults differ from independent stock simulation: missing='+str(sorted(expected-actual))+' extra='+str(sorted(actual-expected)))
        require({row[0]:row[1] for row in accept if row[0].startswith('slot_')}==slots,'actual accepted quick slots differ from stock')
        print('DEFAULT TRANSACTION actual full keyboard/gamepad/console/quick slot snapshots unchanged through Cancel; all',len(expected),'native default binds exactly match stock after explicit Accept')
        require(not any((app/'savedgames').glob('*')),'unexpected save')
        rows=[(k,int(t),int(f),u) for k,t,f,u in re.findall(r'CAPTURE_REQUEST phase=(\w+) epoch=(\d+) frame=(\d+) tag=(\w+)',text)]
        require([k for k,_,_,_ in rows]==PHASES and all(u==tag for *_,u in rows),'capture phase mismatch')
        require(all(a[1]<b[1] and a[2]<b[2] for a,b in zip(rows,rows[1:])),'nonmonotone screenshot requests')
        c=load_file('capture',a.repo/'pending-candidates/wave9-native-hud/collect-native-hud-captures.py')
        shots=[]
        for f in (app/'screenshots').iterdir():
            if f.is_file() and f.name.startswith('ss_') and f.suffix.lower() in ('.jpg','.png','.tga'):
                require(f.resolve(strict=True).is_relative_to(app/'screenshots'),'unsafe capture path')
                shots.append(f)
        shots.sort(key=lambda f:(f.stat().st_mtime_ns,f.name));require(len(shots)==len(rows),'expected seven exact new engine renders')
        # All screenshots were made in fresh isolated appdata. Match native UTC epoch
        # and verify image bytes; visual inspection is still mandatory.
        entries=[]
        for (phase,t,frame,_),f in zip(rows,shots):
            before=f.stat();data=f.read_bytes();after=f.stat()
            require(before.st_mtime_ns==after.st_mtime_ns and before.st_size==after.st_size==len(data),'capture changed')
            require(t-1<=after.st_mtime<=t+7,'capture outside request interval')
            dims=c.image_dimensions(data,f.suffix.lower())
            require(dims[0]>0 and dims[1]>0,'invalid render dimensions')
            entries.append({'phase':phase,'file':str(f),'size':len(data),'sha256':sha(data),'dimensions':dims,'request_epoch':t,'frame':frame})
        report={'result':'NATIVE OPTIONS callbacks, tab visibility, screenshot bytes, cancel and console unchanged verified; VISUAL INSPECTION REQUIRED','log':str(logs[0]),'log_sha256':hashfile(logs[0]),'evidence_sha256':hashfile(evidence),'captures':entries}
        print(json.dumps(report,indent=2))
        return
    require(not any(x.exists() for x in (app,scripts,cfg)) and (not a.candidate or not config_clone.exists()),'unique aliases required')
    h.require_plain_tree(src)
    orig={path:(src/path).read_bytes() for path in (MAIN,OPT)}
    candidate_scripts={};candidate_configs={};candidate_manifest=None
    if a.candidate:
        h.require_plain_tree(config_src)
        cp=a.candidate.resolve(strict=True);candidate_manifest=json.loads((cp/'GAMEDATA_NATIVE_OPTION_GUARDS.json').read_text(encoding='ascii'))
        require(hashfile(cp/'op22-gamedata-native-option-guards.patch')==candidate_manifest['patch_sha256'],'candidate patch hash mismatch')
        for rec in candidate_manifest['files']:
            rel=rec['file'];rp=Path(rel);require(not rp.is_absolute() and '..' not in rp.parts,'candidate file path escape')
            dest=(dev/rp).resolve(strict=True);source=(cp/'candidate'/rp).resolve(strict=True)
            require(dest.is_relative_to(dev/'gamedata') and source.is_relative_to(cp/'candidate'),'candidate path escape')
            require(hashfile(dest)==rec['before_sha256'] and hashfile(source)==rec['after_sha256'],'candidate file hash drift '+rel)
            if rp.is_relative_to(Path('gamedata/scripts')):candidate_scripts[rp.relative_to('gamedata/scripts').as_posix()]=source.read_bytes()
            elif rp.is_relative_to(Path('gamedata/configs')):candidate_configs[rp.relative_to('gamedata/configs').as_posix()]=source.read_bytes()
            else:raise ValueError('unexpected candidate file '+rel)
    edits=dict(candidate_scripts)
    edits[MAIN]=edit(candidate_scripts.get(MAIN,orig[MAIN]),'main_menu','main_tick')
    edits[OPT]=edit(candidate_scripts.get(OPT,orig[OPT]),'options_dialog','options_tick')
    require(not (src/MOD).exists(),'live module exists')
    lua=(ROOT/MOD).read_bytes()
    for old,new in ((b'@@APP@@',an.encode()),(b'@@SCRIPTS@@',sn.encode()),(b'@@TAG@@',tag.encode()),(b'@@CONFIGS@@',config_name.encode())):
        require(lua.count(old)==1,'template marker')
        lua=lua.replace(old,new)
    edits[MOD]=lua
    dll=a.lua_dll.resolve(strict=True)
    require(dll.is_relative_to(dev) and dll.name.casefold()=='lua51.dll','unexpected Lua runtime')
    for data in edits.values():h.compile_only(data,dll)
    cfg_data=h.cfg_bytes((dev/'fsgame.ltx').read_bytes(),an,sn)
    if a.candidate:
        lines=cfg_data.splitlines(True);handled=0
        for i,line in enumerate(lines):
            if line.startswith(b'$game_config$'):
                require(line.count(b'$game_data$')==1 and line.count(b'configs\\')==1,'config alias mismatch')
                lines[i]=line.replace(b'$game_data$',b'$fs_root$').replace(b'configs\\',config_name.encode()+b'\\');handled+=1
        require(handled==1,'config alias unique');cfg_data=b''.join(lines)
    metadata={'game_root':str(dev),'tag':tag,'prepared_epoch':int(time.time()),'app':an,'scripts':sn,'fsgame':cn,'config_sha':sha(cfg_data),'clone_files':{k:sha(v) for k,v in edits.items()},'live_script_sha':{k:sha(v) for k,v in orig.items()},'seed_settings':a.seed_settings,'config_clone_files':{k:sha(v) for k,v in candidate_configs.items()},'candidate_patch_sha':candidate_manifest['patch_sha256'] if candidate_manifest else None,'custom_aliases_expected':bool(candidate_manifest and candidate_manifest.get('custom_aliases')),'reset_disabled_expected':bool(candidate_manifest and candidate_manifest.get('reset_disabled'))}
    if a.plan:
        print(json.dumps(metadata,indent=2));return
    h.no_engine()
    app.mkdir();scripts_parent=scripts.parent
    for sub in ('logs','screenshots','savedgames','settings'):(app/sub).mkdir()
    base=(dev/'_appdata_ixray_').resolve(strict=True);require(base.is_relative_to(dev),'settings escape')
    if a.seed_settings:
        for name in ('user.ltx','ixr_options.ixr','ixr_options.ltx'):
            s=base/name
            if s.is_file():
                require(s.resolve(strict=True).is_relative_to(base),'settings link escape')
                shutil.copy2(s,app/name)
        for s in (base/'settings').glob('*.ltx'):
            require(s.resolve(strict=True).is_relative_to(base/'settings'),'settings link escape')
            shutil.copy2(s,app/'settings'/s.name)
    src_tree=h.tree_hash(src)
    shutil.copytree(src,scripts)
    require(h.tree_hash(scripts)==src_tree and h.tree_hash(src)==src_tree,'source changed while cloning')
    for name,data in edits.items():
        dest=(scripts/name).resolve();require(dest.is_relative_to(scripts),'clone escape')
        if name==MOD:put_new(dest,data)
        else:
            require(dest.read_bytes()==(src/name).read_bytes(),'source clone mismatch')
            dest.write_bytes(data)
        require(hashfile(dest)==metadata['clone_files'][name],'clone hash mismatch')
    require(h.tree_hash(src)==src_tree,'live source changed independently while preparing')
    if a.candidate:
        tree=h.tree_hash(config_src);shutil.copytree(config_src,config_clone)
        require(h.tree_hash(config_clone)==tree and h.tree_hash(config_src)==tree,'config clone source drift')
        for name,data in candidate_configs.items():
            dest=(config_clone/name).resolve(strict=True);require(dest.is_relative_to(config_clone),'config clone path escape')
            require(dest.read_bytes()==(config_src/name).read_bytes(),'config source clone mismatch')
            dest.write_bytes(data);require(hashfile(dest)==metadata['config_clone_files'][name],'config clone hash mismatch')
        require(h.tree_hash(config_src)==tree,'live configs changed independently while preparing')
    put_new(cfg,cfg_data)
    put_new(app/'op22_options_manifest.json',json.dumps(metadata,ensure_ascii=True,indent=2).encode('ascii'))
    print(json.dumps(metadata,indent=2))
if __name__=='__main__':run()
