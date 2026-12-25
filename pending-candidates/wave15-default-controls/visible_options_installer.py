#!/usr/bin/env python3
"""Stand-alone real native Options UI fixture. No live gamedata or saved games edited."""
from pathlib import Path
import argparse, importlib.util, json, re, shutil, time
SCHEMAS={'v137':'ed00c47735ec6d62f46c8b513766305cfd4183c0f229bab5114585c53107aab8','disabled-bones-false-only':'81d29909fbecdc6cabee0b20006425def4c6f7bbe6e2e3dfb957a5d9aa016a3a'}
ROOT=Path(__file__).resolve().parent
SYSTEM14='520aa45f9d1115f4077950630dc87e2d0fbb98859dfaa3a7aaaa0e2203f76ef6'
SYSTEM15='c51d59cabff190899be416dfaefcd06c337fc621f3ee22aa9a6b1577ae523848'
STAGES={'bin_ixray_wave14':('326945eb68b1dbe47f3ea1e0b481b283103954718cab0bf1a4f484f1032cf1d1','df7ed2107db8bfc64d6564e9e6f05bf28b99c443fa997b04df620b7599e285dd','5e774e941ab49687635189aa1c530ee571e90bf5d0e410c70cb8929d03590c25'),'bin_ixray_wave15':('21af6860eb7b87c9041e1995c60111a791fcd2990f4d087b39550950a29fa3d4','f305f513f404271c59acd33c199089e35ead67320fd778c81a09c35a8897ef52','0a86a1a3098abc2bdfb567cb5af35f2e737b9d0d88056d66daf3e204a051eaa2')}
PAIR_GROUPS=[('GAMEDATA_SHOTGUN_SLOT14_CONFIG.json','6025d09e4d508d98a9219160144be2e30eb9aff56ef690218a3493571f822f7f','op22-gamedata-shotgun-slot14-config.patch','e2fb08a2e4365fa95dcee664ced0c47a43266c210c0ac60edd0d51b42c6de2fe'),('GAMEDATA_LEGACY_SATIETY_AFTER_SHOTGUN_SLOT14.json','28874222fb3b38bc08f74622ed8f94cbf7b8e052c567064d759a2eb119be0a40','op22-gamedata-legacy-satiety-after-shotgun-slot14.patch','8f4adecf1b4ba97cdaefbab43e43c23bd2a9b93cd9f94c8757dd31f9c0e72c6a'),('GAMEDATA_SHOTGUN_SLOT14_LABELS.json','d79099f1c4b4708ee14d0dd7455299a76a1b4334dcd70d35cb3ee267c2e7432e','op22-gamedata-shotgun-slot14-labels.patch','f9a6aa5167e455f474d5f25f0004b6745a0f6f3c951f177a017db9a220deff07'),('GAMEDATA_SHOTGUN_SLOT14_UI.json','59cc31fbedce84dcd7e60dc1d38fc5b9cec927af8b723ec5b8ad9b1a8eb228bb','op22-gamedata-shotgun-slot14-ui.patch','4031034b6c3dfea60e5ecacc5e08ddc9be02ec17c38e012420561ffe1d6ee186')]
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
def paired_wave15(a,h,dev,config_src):
    require,sha,hashfile=h.require,h.sha,h.hashfile
    live_system=hashfile(config_src/'system.ltx');selected=a.bin=='bin_ixray_wave15'
    if not selected:
        require(live_system==SYSTEM14,'Wave14 requires exact 520aa system');return live_system,live_system,{}, {'system.ltx':live_system},{'system.ltx':live_system},[],{}
    require(a.schema=='disabled-bones-false-only','Wave15 requires exact 81d2 only')
    require(live_system in (SYSTEM14,SYSTEM15),'Wave15 system must be exact 520aa preimage or exact c51 final postimage')
    apply_delta=load_file('paired_delta',a.repo/'tools/verify_native_patch_chain.py').apply_delta
    live={};target={};values={};groups=[]
    # Exact approved sequential system pair only; never treat an intermediate singleton as final.
    for i,(mn,mh,pn,ph) in enumerate(PAIR_GROUPS):
        mf=a.repo/'patches'/mn;pf=a.repo/'patches'/pn
        require(hashfile(mf)==mh and hashfile(pf)==ph,'explicit verified Wave15 patch/manifest drift '+mn)
        manifest=json.loads(mf.read_text('utf-8'));require(manifest['patch_sha256']==ph,'patch manifest mismatch')
        diff=pf.read_bytes();parts={s.splitlines()[0].decode():re.split(rb'(?m)^diff --git ',s,1)[0] for s in re.split(rb'(?m)^--- a/',diff)[1:]}
        require(set(parts)=={r['file'] for r in manifest['files']},'unexpected patch file set '+mn)
        if i<2 and live_system==SYSTEM15:
            # Both approved system changes already landed; current final exact hash proves pair, do not replay.
            key='system.ltx';live[key]=target[key]=live_system;groups.append({'manifest':mn,'manifest_sha':mh,'patch_sha':ph,'state':'already_exact_final_live_pair'});continue
        states=[];staged=[]
        for rec in manifest['files']:
            key=Path(rec['file']).relative_to(Path('gamedata/configs')).as_posix();p=(dev/rec['file']).resolve(strict=True);require(p.is_relative_to(config_src),'paired config path escape');cur=p.read_bytes();live.setdefault(key,sha(cur));cur=values.get(key,cur);actual=sha(cur)
            if actual==rec['before_sha256']:
                final=apply_delta(cur,parts[rec['file']]);require(sha(final)==rec['after_sha256'],'exact paired config replay mismatch '+key);states.append('before');staged.append((key,final))
            elif i>=2 and actual==rec['after_sha256']:
                final=cur;states.append('after')
            else:raise ValueError('unexpected or partial paired config preimage '+rec['file'])
            target[key]=sha(final)
        require(len(set(states))==1,'mixed pre/postimages in Wave15 group '+mn)
        for key,final in staged:values[key]=final
        groups.append({'manifest':mn,'manifest_sha':mh,'patch_sha':ph,'state':'clone_replayed_exact' if states[0]=='before' else 'already_exact_live'})
    require(target['system.ltx']==SYSTEM15,'Wave15 merged system c51 postimage failed')
    # Derive exact original RU/EN native labels from the approved patch postimages, never translate/change other labels.
    expected={}
    for lang in ('rus','eng'):
        expected[lang]={}
        for f,ids in [('ui_st_keybinding.xml',(4,5,6)),('ui_st_ixray.xml',(7,))]:
            key='text/'+lang+'/'+f;blob=values.get(key,(config_src/key).read_bytes());require(sha(blob)==target[key],'label postimage drift')
            for i in ids:
                row=re.findall(rb'<string\s+id="kb_weapon'+str(i).encode()+rb'"\s*>\s*<text>([^<]+)</text>\s*</string>',blob);require(len(row)==1 and row[0],'label entry missing or ambiguous');expected[lang]['kb_weapon'+str(i)]=row[0].hex()
    require(len(live)==7 and set(live)==set(target) and all(len(v)==4 for v in expected.values()),'paired exact file/label counts')
    return live_system,SYSTEM15,values,live,target,groups,expected

def labels_lua(expected):
    if not expected:return b'local function verify_original_labels() end'
    def lua_quoted(hexstr):return '"'+''.join('\\'+str(x).zfill(3) for x in bytes.fromhex(hexstr))+'"'
    rows=[]
    for lang,values in expected.items():rows.append(lang+'={'+','.join(k+'='+lua_quoted(v) for k,v in values.items())+'}')
    return ('local function verify_original_labels()\n local candidates={'+','.join(rows)+'}\n local found=nil\n for language,expected in pairs(candidates) do local match=true; for key,value in pairs(expected) do if translate(key)~=value then match=false end end; if match then assert(found==nil,"ambiguous locale");found=language end end\n assert(found~=nil,"native original weapon4..7 label mismatch");emit("NATIVE_ORIGINAL_WEAPON_LABELS locale="..found.." count=4 exact=true")\nend').encode('ascii')
def run():
    p=argparse.ArgumentParser()
    p.add_argument('--repo',required=True,type=Path);p.add_argument('--game-root',required=True,type=Path);p.add_argument('--lua-dll',required=True,type=Path)
    p.add_argument('--schema',choices=SCHEMAS,required=True);p.add_argument('--bin',choices=('bin_ixray_wave14','bin_ixray_wave15'),default='bin_ixray_wave14');p.add_argument('--difficulty-guard-candidate',action='store_true',help='exact candidate d6ef isolated-only from live preimage 0d50');p.add_argument('--tag',required=True);p.add_argument('--seed-settings',action='store_true');p.add_argument('--candidate',type=Path,help='optional exact staged native-option candidate (isolated configs+scripts copies)')
    g=p.add_mutually_exclusive_group(required=True);g.add_argument('--plan',action='store_true');g.add_argument('--prepare',action='store_true');g.add_argument('--check',action='store_true')
    a=p.parse_args()
    h=load_file('fixture',a.repo/'tests/timer_pending_isolated/timer_pending_runtime_fixture_v2.py')
    require,sha,hashfile=h.require,h.sha,h.hashfile
    dev=a.game_root.resolve(strict=True);require(dev.name.casefold().endswith(' dev'),'DEV only')
    tag=a.tag;require(re.fullmatch(r'[a-z0-9_]{1,24}',tag),'safe ASCII tag required')
    an='_appdata_ixray_options_'+tag;sn='_op22_options_scripts_'+tag;cn='fsgame_options_'+tag+'.ltx'
    app=h.target(dev,an);scripts=h.target(dev,sn);cfg=h.target(dev,cn)
    config_name='_op22_options_configs_'+tag
    config_src=(dev/'gamedata/configs').resolve(strict=True)
    config_clone=h.target(dev,config_name)
    require(not a.candidate and a.seed_settings,'exact already deployed paired scripts and copied profile required')
    src=(dev/'gamedata/scripts').resolve(strict=True);require(src.is_relative_to(dev),'source escaped')
    require(hashfile(src/'m_netpk.script')==SCHEMAS[a.schema],'explicit m_netpk schema mismatch')
    live_system_sha,system_sha,paired_payloads,paired_live,paired_target,paired_groups,expected_labels=paired_wave15(a,h,dev,config_src)
    require(hashfile(src/'ui/ui_main_menu.script')=='42888961f4e1d1b9ea9c7fe12faebd2311dcfc5f91682a25a4ee4b234c37f0b3','exact native main Lua mismatch')
    data_manifest=json.loads((a.repo/'pending-candidates/wave12-default-controls/gamedata-default-controls-transaction/GAMEDATA_DEFAULT_CONTROLS_TRANSACTION.json').read_text('utf-8'))
    for r in data_manifest['files']:require(hashfile(dev/r['file'])==r['after_sha256'],'exact paired controls Lua changed '+r['file'])
    native_manifest=json.loads((a.repo/'pending-candidates/wave12-default-controls/native-default-controls-transaction/NATIVE_DEFAULT_CONTROLS_TRANSACTION.json').read_text('utf-8'))
    for r in native_manifest['files']:require(hashfile(a.repo/'.local/ixray-source'/r['file'])==r['after_sha256'],'exact native controls transaction source changed '+r['file'])
    defaults={'default_controls.ltx':'1e52be75252ad8cff94171899bbbaf2977bd7d3f810456e60cb2c5127604d197','default_controls_soc.ltx':'6083817b6dafefea6b13bd346e925ccab4fc0c81edb286ff5b1d1a8a6d62d7a1'}
    for n,v in defaults.items():require(hashfile(config_src/'ixray_settings'/n)==v,'stock controls changed '+n)
    wave=a.bin.removeprefix('bin_ixray_').upper();stagefile=a.repo/('docs/'+wave+'_BUILD_STAGE.json');verifiedfile=a.repo/('docs/'+wave+'_BUILD_VERIFIED.json')
    stage_pin,verified_pin,game_pin=STAGES[a.bin];require(hashfile(stagefile)==stage_pin and hashfile(verifiedfile)==verified_pin,'selected exact stage/verified manifest hash drift');stage=json.loads(stagefile.read_text('utf-8-sig'));verified=json.loads(verifiedfile.read_text('utf-8-sig'));modnames={'xrEngine.exe','xrGame.dll','xrUI.dll','xrEngineCore.dll','lua51.dll'};modules={r['name']:r['sha256'] for r in stage['files'] if r['name'] in modnames}
    require(stage['target']=='dev/'+a.bin and verified['build']['status']=='success','selected explicit verified native stage missing')
    require(set(modules)==modnames and modules['xrGame.dll']==game_pin and all(hashfile(dev/a.bin/n)==v for n,v in modules.items()),'selected explicit native stage changed')
    verified_pairs={row['binary']:row['sha256'] for row in verified['verified_module_pdb_pairs']};require(all(verified_pairs[n]==modules[n] for n in ('xrEngine.exe','xrGame.dll','xrUI.dll','xrEngineCore.dll')),'PE/PDB verified pair mismatch')
    require(a.lua_dll.resolve(strict=True)==dev/a.bin/'lua51.dll','actual selected native Lua compiler only')
    difficulty_candidate=None;creator_payload=None
    if a.difficulty_guard_candidate:
        cd=(a.repo/'pending-candidates/wave15-menu-difficulty-inventory-guard').resolve(strict=True);cm=cd/'GAMEDATA_OPTIONS_DIFFICULTY_INVENTORY_GUARD.json';cp=cd/'op22-menu-difficulty-inventory-guard.patch';candidate=cd/'ui_mm_opt_creator.script'
        require(cd.is_relative_to(a.repo.resolve(strict=True)) and hashfile(cm)=='a45bd6e5bcb4830e811dce74f8e50503143abaace85c1b5d7d8a9a8c0fcc21a1' and hashfile(cp)=='3e31f35cc8f22d34bbeb178911649e64b8dc44957574987731dd0f57704d65ff' and hashfile(candidate)=='d6ef0a3aa734fec9e49cbed5afece39ff87d8f49bb55a410a87a24744b2457db','exact isolated difficulty guard candidate mismatch')
        c=json.loads(cm.read_text('utf-8'));origin=src/'ui/ui_mm_opt_creator.script';require(hashfile(origin)==c['before_sha256'] and h.replay(origin.read_bytes(),cp.read_bytes())==candidate.read_bytes(),'exact difficulty guard replay mismatch')
        for path,row in c['source_contract'].items():
            target=(a.repo/'.local/ixray-source'/path.removeprefix('ixray/')) if path.startswith('ixray/') else (dev/path)
            require(hashfile(target)==row['sha256'],'difficulty guard source contract changed '+path)
        creator_payload=candidate.read_bytes();difficulty_candidate={'manifest_sha':hashfile(cm),'patch_sha':hashfile(cp),'before_sha':c['before_sha256'],'after_sha':c['after_sha256']}


    if a.check:
        m=json.loads((app/'op22_options_manifest.json').read_text(encoding='ascii'))
        require(m['tag']==tag and m['game_root']==str(dev) and m['schema']==a.schema and m['system_sha']==system_sha and m['live_system_sha']==live_system_sha and m['paired_config_live']==paired_live and m['paired_config_target']==paired_target and m['wave15_labels']==expected_labels and m['paired_groups']==paired_groups and m['modules']==modules and m.get('bin','bin_ixray_wave14')==a.bin and m.get('difficulty_guard_candidate')==difficulty_candidate and hashfile(cfg)==m['config_sha'],'manifest mismatch')
        require(h.tree_hash(src)==m['live_scripts_sha'] and h.tree_hash(config_src)==m['live_configs_sha'],'live scripts or configs changed')
        base=(dev/'_appdata_ixray_').resolve(strict=True);require(base.is_relative_to(dev),'live profile escape');require({n:hashfile(base/n) for n in ('user.ltx','ixr_options.ixr','ixr_options.ltx') if (base/n).is_file()}==m['live_profile_sha'] and h.tree_hash(base/'settings')==m['live_profile_settings_sha'],'live user profile changed')
        runmeta=json.loads((app/'op22_options_run.json').read_text('utf-8-sig'));require(runmeta['exit_code']==0 and runmeta['modules']==modules and runmeta['bin']==a.bin and not runmeta['forced_close'],'native options process not cleanly closed')
        for n,v in defaults.items():require(hashfile(config_clone/'ixray_settings'/n)==v,'isolated stock controls changed '+n)
        for n,v in paired_target.items():require(hashfile(config_clone/n)==v,'isolated Wave15 paired postimage drift '+n)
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
        if expected_labels:
            actual_labels=re.findall(r'NATIVE_ORIGINAL_WEAPON_LABELS locale=(rus|eng) count=4 exact=true',text);require(len(actual_labels)==1,'native original label readback missing')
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
        require(re.findall(r'NATIVE_ORIGINAL_CONTROL_BUTTON name=(\w+) rect=.+? callback_only=true',text)==['btn_keyb_default','btn_cancel','btn_keyb_default','btn_accept'],'actual native button visibility/geometry evidence missing')
        require(re.findall(r'DEFAULT_SNAPSHOT (\w+)',text)==['before','preview','after_cancel','preview_again','after_accept'],'snapshot sequence incomplete')
        def read_bindings(path):
            lines=path.read_text(encoding='cp1251',errors='strict').splitlines()
            cmds={'bind','bind_sec','bind_gamepad','bind_gamepad_sec','bind_console','slot_0','slot_1','slot_2','slot_3'}
            return [x.split() for x in lines if x.split() and x.split()[0] in cmds]
        snaps=[read_bindings(app/('op22_defaults_'+label+'.ltx')) for label in ('before','preview','after_cancel','preview_again','after_accept')]
        before,preview,cancel,preview2,accept=snaps
        require(before==preview==cancel==preview2,'live keyboard/gamepad/console/quick slot values changed before Accept')
        require(all([cmd,'custom1',key] in before for cmd,key in [('bind','kF11'),('bind_sec','kF10'),('bind_gamepad','cSTART'),('bind_gamepad_sec','cBACK')]),'real nondefault keyboard and gamepad sentinel missing')
        require(any(row[0]=='bind_console' and row==['bind_console','rs_fps_limit','F8'] for row in before),'real console sentinel missing')
        require(['slot_0','bandage'] in before and ['slot_0','medkit'] in accept,'real quick-slot default did not reset')
        require(not any(len(row)>1 and row[1]=='custom1' for row in accept) and not any(row[0]=='bind_console' for row in accept),'default did not remove isolated custom/console binds')
        # Independent simulator of the exact native base/SOC keyboard and gamepad command order.
        source=(a.repo/'.local/ixray-source/src/xrEngine/xr_level_controller.cpp').read_text(encoding='latin1')
        table=source[source.index('ENGINE_API _action  actions[]'):source.index('_keyboard keyboards[]')]
        actions={name:(kg,ag) for name,_id,kg,ag in re.findall(r'\{\s*"([^"]+)"\s*,\s*(\w+)\s*,\s*(\w+)\s*,\s*(\w+)\s*\}',table)}
        native_lists=re.findall(r'--- Bind list start ---\s*\r?\n(.*?)--- Bind list end\s+---',log,re.S)
        native_rows=lambda b:re.findall(r'\[([^\]]+)\] primary is\[([^\]]*)\] secondary is\[([^\]]*)\] gamepad primary is \[([^\]]*)\] gamepad secondary is \[([^\]]*)\]',b)
        matrices=list(map(native_rows,native_lists));require(len(matrices)==5 and all(len(x)==len(actions) and {r[0] for r in x}==set(actions) for x in matrices),'actual five complete native binding matrices required')
        require(matrices[0]==matrices[1]==matrices[2]==matrices[3] and matrices[4]!=matrices[0] and next(r for r in matrices[4] if r[0]=='custom1')==('custom1','nullptr','nullptr','nullptr','nullptr'),'actual native matrix transaction failed')
        print('NATIVE MATRICES',len(matrices),'x',len(actions),'x4; first four equal, accepted sentinel cleared')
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
        report={'result':'NATIVE OPTIONS original displayed buttons and callbacks-only transaction, tab visibility, screenshot bytes, native bindings unchanged through Cancel; VISUAL INSPECTION REQUIRED','input_scope':'actual original callbacks only; no physical/mouse claim; standalone level unloaded','live_scripts_sha':m['live_scripts_sha'],'live_configs_sha':m['live_configs_sha'],'live_profile_sha':m['live_profile_sha'],'live_profile_settings_sha':m['live_profile_settings_sha'],'isolated_configs_before':m['isolated_configs_before'],'isolated_configs_after':h.tree_hash(config_clone),'isolated_scripts_before':m['isolated_scripts_before'],'isolated_scripts_after':h.tree_hash(scripts),'system_sha':system_sha,'native_modules':modules,'native_binding_matrices':{'count':len(matrices),'rows_per_matrix':len(actions),'slots_per_row':4,'first_four_equal':True,'accepted_native_custom1_cleared':True},'difficulty_guard_candidate':difficulty_candidate,'bin':a.bin,'live_system_sha':live_system_sha,'paired_config_live':paired_live,'paired_config_target':paired_target,'paired_groups':paired_groups,'native_original_label_values_cp1251_hex':expected_labels,'native_original_label_locale':actual_labels[0] if expected_labels else None,'log':str(logs[0]),'log_sha256':hashfile(logs[0]),'evidence_sha256':hashfile(evidence),'captures':entries}
        (app/'op22_controls_evidence.json').write_text(json.dumps(report,ensure_ascii=True,indent=2),encoding='utf-8');print(json.dumps(report,indent=2))
        return
    require(not any(x.exists() for x in (app,scripts,cfg,config_clone)),'unique aliases required')
    h.require_plain_tree(src)
    orig={path:(src/path).read_bytes() for path in (MAIN,OPT)}
    candidate_scripts={};candidate_configs=dict(paired_payloads);candidate_manifest=None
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
    if creator_payload is not None:edits['ui/ui_mm_opt_creator.script']=creator_payload
    edits[MAIN]=edit(candidate_scripts.get(MAIN,orig[MAIN]),'main_menu','main_tick')
    edits[OPT]=edit(candidate_scripts.get(OPT,orig[OPT]),'options_dialog','options_tick')
    require(not (src/MOD).exists(),'live module exists')
    lua=(ROOT/MOD).read_bytes()
    for old,new in ((b'@@APP@@',an.encode()),(b'@@SCRIPTS@@',sn.encode()),(b'@@TAG@@',tag.encode()),(b'@@CONFIGS@@',config_name.encode())):
        require(lua.count(old)==1,'template marker')
        lua=lua.replace(old,new)
    require(lua.count(b'@@LABEL_PROOF@@')==1,'label proof marker mismatch');lua=lua.replace(b'@@LABEL_PROOF@@',labels_lua(expected_labels))
    edits[MOD]=lua
    dll=a.lua_dll.resolve(strict=True)
    require(dll.is_relative_to(dev) and dll.name.casefold()=='lua51.dll','unexpected Lua runtime')
    for data in edits.values():h.compile_only(data,dll)
    cfg_data=h.cfg_bytes((dev/'fsgame.ltx').read_bytes(),an,sn)
    if True:
        lines=cfg_data.splitlines(True);handled=0
        for i,line in enumerate(lines):
            if line.startswith(b'$game_config$'):
                require(line.count(b'$game_data$')==1 and line.count(b'configs\\')==1,'config alias mismatch')
                lines[i]=line.replace(b'$game_data$',b'$fs_root$').replace(b'configs\\',config_name.encode()+b'\\');handled+=1
        require(handled==1,'config alias unique');cfg_data=b''.join(lines)
    metadata={'game_root':str(dev),'tag':tag,'prepared_epoch':int(time.time()),'app':an,'scripts':sn,'fsgame':cn,'config_sha':sha(cfg_data),'clone_files':{k:sha(v) for k,v in edits.items()},'live_script_sha':{k:sha(v) for k,v in orig.items()},'seed_settings':a.seed_settings,'config_clone_files':{k:sha(v) for k,v in candidate_configs.items()},'schema':a.schema,'system_sha':system_sha,'live_system_sha':live_system_sha,'paired_config_live':paired_live,'paired_config_target':paired_target,'paired_groups':paired_groups,'wave15_labels':expected_labels,'modules':modules,'bin':a.bin,'stage_manifest_sha':hashfile(stagefile),'verified_manifest_sha':hashfile(verifiedfile),'difficulty_guard_candidate':difficulty_candidate,'candidate_patch_sha':candidate_manifest['patch_sha256'] if candidate_manifest else None,'custom_aliases_expected':bool(candidate_manifest and candidate_manifest.get('custom_aliases')),'reset_disabled_expected':bool(candidate_manifest and candidate_manifest.get('reset_disabled'))}
    if a.plan:
        print(json.dumps(metadata,indent=2));return
    h.no_engine()
    app.mkdir();scripts_parent=scripts.parent
    for sub in ('logs','screenshots','savedgames','settings'):(app/sub).mkdir()
    base=(dev/'_appdata_ixray_').resolve(strict=True);require(base.is_relative_to(dev),'settings escape')
    metadata['live_profile_sha']={n:hashfile(base/n) for n in ('user.ltx','ixr_options.ixr','ixr_options.ltx') if (base/n).is_file()};metadata['live_profile_settings_sha']=h.tree_hash(base/'settings')
    if a.seed_settings:
        for name in ('user.ltx','ixr_options.ixr','ixr_options.ltx'):
            s=base/name
            if s.is_file():
                require(s.resolve(strict=True).is_relative_to(base),'settings link escape')
                shutil.copy2(s,app/name)
        for s in (base/'settings').glob('*.ltx'):
            require(s.resolve(strict=True).is_relative_to(base/'settings'),'settings link escape')
            shutil.copy2(s,app/'settings'/s.name)
    src_tree=h.tree_hash(src);metadata['live_scripts_sha']=src_tree;metadata['live_configs_sha']=h.tree_hash(config_src)
    shutil.copytree(src,scripts)
    require(h.tree_hash(scripts)==src_tree and h.tree_hash(src)==src_tree,'source changed while cloning')
    for name,data in edits.items():
        dest=(scripts/name).resolve();require(dest.is_relative_to(scripts),'clone escape')
        if name==MOD:put_new(dest,data)
        else:
            require(dest.read_bytes()==(src/name).read_bytes(),'source clone mismatch')
            dest.write_bytes(data)
        require(hashfile(dest)==metadata['clone_files'][name],'clone hash mismatch')
    require(h.tree_hash(src)==src_tree,'live source changed independently while preparing');metadata['isolated_scripts_before']=h.tree_hash(scripts)
    if True:
        h.require_plain_tree(config_src);tree=h.tree_hash(config_src);shutil.copytree(config_src,config_clone)
        require(h.tree_hash(config_clone)==tree and h.tree_hash(config_src)==tree,'config clone source drift')
        for name,data in candidate_configs.items():
            dest=(config_clone/name).resolve(strict=True);require(dest.is_relative_to(config_clone),'config clone path escape')
            require(dest.read_bytes()==(config_src/name).read_bytes(),'config source clone mismatch')
            dest.write_bytes(data);require(hashfile(dest)==metadata['config_clone_files'][name],'config clone hash mismatch')
        require(h.tree_hash(config_src)==tree,'live configs changed independently while preparing');metadata['isolated_configs_before']=h.tree_hash(config_clone)
        for n,v in paired_target.items():require(hashfile(config_clone/n)==v,'isolated exact paired postimage mismatch '+n)
        for n,v in paired_live.items():require(hashfile(config_src/n)==v,'live paired source changed '+n)
    require({n:hashfile(base/n) for n in ('user.ltx','ixr_options.ixr','ixr_options.ltx') if (base/n).is_file()}==metadata['live_profile_sha'] and h.tree_hash(base/'settings')==metadata['live_profile_settings_sha'],'live profile changed during clone')
    put_new(cfg,cfg_data)
    put_new(app/'op22_options_manifest.json',json.dumps(metadata,ensure_ascii=True,indent=2).encode('ascii'))
    print(json.dumps(metadata,indent=2))
if __name__=='__main__':run()
