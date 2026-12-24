#!/usr/bin/env python3
"""Wave16 real native Options fixture: exact six-group source clone, empty profile.
Offline plan is read-only. Actual stage/PE/PDB pins are mandatory for prepare,
prelaunch verification and post-run checks. This file never launches a game.
"""
from pathlib import Path
import argparse, hashlib, importlib.util, json, os, re, shutil, subprocess, sys, time
ROOT=Path(__file__).resolve().parent
P=ROOT.parent
BIN='bin_ixray_wave16'
SCHEMA='disabled-bones-false-only'
NET_SHA='81d29909fbecdc6cabee0b20006425def4c6f7bbe6e2e3dfb957a5d9aa016a3a'
LIVE_SYSTEM='c51d59cabff190899be416dfaefcd06c337fc621f3ee22aa9a6b1577ae523848'
TEST_SYSTEM='e315f7955f866b9d96dabb2d1f396b2e26c17a0344727c71272bc1f115a92a43'
PAUSE_SHA='5eb4276bab0d05bd508cb7851f6cb917e66a0b0a260e1993e8afb730774dc7fe'
BASE_CONTROLS='1e52be75252ad8cff94171899bbbaf2977bd7d3f810456e60cb2c5127604d197'
OVERLAY_CONTROLS='23f9abd142d5f3fd665ff8b09de635f01dd439d7bcc5779de1a4dafd6f4bd14f'
CONTROLLER_SHA='46c75a960c061442363f76763b8074bb9d7f6a1cf4e7c1333ae12f91a7a5c92e'
COMPILER15='09fd13282c381f5b9afae3debb986474656d466006c80591e9da251f0ddcc47c'
PROBE_SHA='079306e89b5a9e3265da232027b1f56b1cacd1623f63a20dc6624eacc143e275'
LABEL_SHA='7e7b4863551776644bd94ba484b34b155062a5fe2b2f15ca9ef8b6d4841d285f'
LABEL_REPORT_SHA='3c4bef1857484451a43656584595b510b6fbb337b92b0108a006587bf1b1a12a'
DELTA_CHECKER_SHA='3e5f9923c970cd080c4462fce8247f22a9fa44f879652d8b873905c14fabf7ec'
HELPER_SHA='b4fc71c2096a6c2f3b379d7f0ea1df3a131c7c8133ce7edf700f3ad36da786ca'
DELTA_TOOL_SHA='f7677786fb8ae229005f71e544b21346b633633912acbdc045e05968279b8823'
NATIVE_TX_MANIFEST_SHA='f22a5b974b265e036e8d9d75114c287a768fcc5837bd069de5c383e3450a38ad'
DATA_TX_MANIFEST_SHA='05e161dd94d5cc7cca9f1b698937648d1753da851f5c52f079f5a8d5dccd10ae'
DATA_PLAN_SHA='13a79ef8c3d0ed5e32a19f0db3c5f0ee15dc8dd71d22a32d94620b5ccb564230'
DATA_PREPARED_SHA='937cc28256a525cfad622fe8cb4c3783520cf04dd0e682c03da97da40d318d34'
NATIVE_CHAIN_SHA='2869332961aa90340a2cd7eceb8ab55292b44dc2f23392145bd7e836cd20b5f2'
NATIVE_FIX_SHA='b3de8e5d8169749367677806dd24992bb223a03ebe02b712ad7c7e0f4d4fb185'
MAIN='ui/ui_main_menu.script'; OPT='ui/ui_mm_opt_main.script'; MOD='op22_visible_options_probe.script'
FIXTURE_CANONICAL_LIVE={'scripts':'d3fd6f3d0d377471f5835a21180ee481944cd2afbafdfd0e73cb3058c35167d1','configs':'8ee00b6462a725c52f8e53762946570a059b74f8f6ecb784f0c6e065ef22208a'}
FIXTURE_CANONICAL_A01={'scripts':'e1ea119a22bdcf40ba2e8c5d0535503525a283cf94cfe01217d88d727af9fa33','configs':'6dfa2c0a0c49d66d880e17bdebedb621b2d3f3874682c515edb0df714aea43bf'}
MUST_MODULES={'xrEngine.exe','xrGame.dll','xrUI.dll','xrEngineCore.dll','lua51.dll'}


def load_module(name,path):
    spec=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

def read_json(path): return json.loads(path.read_text(encoding='utf-8-sig'))

def require(ok,msg):
    if not ok: raise ValueError(msg)

def exact_json(path,expected,h):
    require(h.hashfile(path)==expected,'exact report hash drift '+path.name);return read_json(path)

def contained(root,rel):
    p=Path(rel);require(not p.is_absolute() and '..' not in p.parts,'unsafe relative path '+str(rel));q=(root/p).resolve(strict=True);require(q.is_relative_to(root.resolve(strict=True)),'relative path escape '+str(rel));return q

def planned_tree_hash(root,h,edits):
    rows={q.relative_to(root).as_posix():h.hashfile(q) for q in root.rglob('*') if q.is_file()}
    rows.update({k:h.sha(v) for k,v in edits.items()})
    return h.sha(json.dumps(dict(sorted(rows.items())),ensure_ascii=False,separators=(',',':')).encode())

def planned_fixture_tree_hash(root,h,edits):
    rows={q.relative_to(root).as_posix():h.hashfile(q) for q in root.rglob('*') if q.is_file()}
    rows.update({k:h.sha(v) for k,v in edits.items()})
    return h.sha(json.dumps(sorted(rows.items()),ensure_ascii=True,separators=(',',':')).encode())

def patch_map(raw):
    # Same exact section splitting as the repository deploy tools. Never identify arbitrary paths.
    parts={}
    for sec in re.split(rb'(?m)^--- a/',raw)[1:]:
        name=sec.splitlines()[0].decode();require(name not in parts,'duplicate exact patch section');parts[name]=re.split(rb'(?m)^diff --git ',sec,1)[0]
    return parts

def all_profile_hashes(dev,h):
    live=contained(dev,'_appdata_ixray_'); settings=contained(live,'settings')
    h.require_plain_tree(settings)
    files={name:h.hashfile(contained(live,name)) for name in ('user.ltx','ixr_options.ixr','ixr_options.ltx') if (live/name).is_file()}
    return files,h.tree_hash(settings)

def source_data(repo,dev,h):
    dry=exact_json(repo/'docs/WAVE16_GAMEDATA_CANDIDATE_DRYRUN.json',DATA_PLAN_SHA,h)
    prepared=exact_json(repo/'docs/WAVE16_ISOLATED_DATA_PREPARED.json',DATA_PREPARED_SHA,h)
    require(dry['status']=='exact_combined_gamedata_dryrun_untouched_live_only' and dry['distinct_paths']==11 and len(dry['groups'])==6,'six exact candidate groups missing')
    require(prepared['status']=='candidate_isolated_data_verified_not_launched' and prepared['plan_sha']==DATA_PLAN_SHA and prepared['exact_changed_paths']==dry['final_sha'] and prepared['original_auto_pause_preserved'] and prepared['fresh_profile_no_imports'] and not prepared['game_launched'],'candidate report mismatch')
    expected_aliases={'scripts':'_op22_wave16_candidate_scripts_a01','configs':'_op22_wave16_candidate_configs_a01','app':'_appdata_ixray_wave16_candidate_a01','fsgame':'fsgame_wave16_candidate_a01.ltx'}
    require(prepared['aliases']==expected_aliases,'unexpected Wave16 candidate aliases')
    live={k:contained(dev,'gamedata/'+k) for k in ('scripts','configs')};base={k:contained(dev,expected_aliases[k]) for k in ('scripts','configs')}
    for k in ('scripts','configs'):
        h.require_plain_tree(live[k]);h.require_plain_tree(base[k])
        require(planned_tree_hash(live[k],h,{})==prepared['live_hashes'][k],'live '+k+' drift from approved report')
        require(planned_tree_hash(base[k],h,{})==prepared['clone_expected_hashes'][k],'prepared Wave16 '+k+' drift')
        require(h.tree_hash(live[k])==FIXTURE_CANONICAL_LIVE[k] and h.tree_hash(base[k])==FIXTURE_CANONICAL_A01[k],'independent fixture canonical '+k+' mismatch')
        require(sum(q.is_file() for q in base[k].rglob('*'))==prepared['file_counts'][k],'candidate file count drift '+k)
    alias=contained(dev,expected_aliases['fsgame']);require(h.hashfile(alias)==prepared['alias_sha'],'exact a01 fsgame changed')
    dt=contained(repo,'tools/verify_native_patch_chain.py');require(h.hashfile(dt)==DELTA_TOOL_SHA,'exact staged native chain tool drift');delta=load_module('options_wave16_delta',dt)
    payloads={};live_sha={};groups=[]
    for g in dry['groups']:
        mf=contained(repo,'patches/GAMEDATA_'+g['ident']+'.json');pf=contained(repo,'patches/op22-gamedata-'+g['key']+'.patch')
        require(h.hashfile(mf)==g['manifest_sha'] and h.hashfile(pf)==g['patch_sha'],'six-group patch manifest drift '+g['key'])
        m=read_json(mf);require(m['files']==g['changes'] and m['patch_sha256']==g['patch_sha'],'candidate row mismatch '+g['key'])
        sections=patch_map(pf.read_bytes());require(set(sections)=={x['file'] for x in m['files']},'unexpected patch files '+g['key'])
        for rec in m['files']:
            rel=rec['file'];rp=Path(rel);require(len(rp.parts)>=3 and rp.parts[:2] in (('gamedata','scripts'),('gamedata','configs')),'non-data candidate path')
            typ=rp.parts[1];relative=Path(*rp.parts[2:]).as_posix();q=contained(live[typ],relative)
            if rel not in payloads:payloads[rel]=q.read_bytes();live_sha[rel]=h.sha(payloads[rel])
            require(h.sha(payloads[rel])==rec['before_sha256'],'candidate preimage drift '+rel)
            payloads[rel]=delta.apply_delta(payloads[rel],sections[rel]);require(h.sha(payloads[rel])==rec['after_sha256'],'candidate replay drift '+rel)
        groups.append({'key':g['key'],'manifest_sha':g['manifest_sha'],'patch_sha':g['patch_sha'],'state':'exact_replayed_to_prepared_a01'})
    require({k:h.sha(v) for k,v in payloads.items()}==dry['final_sha'],'all eleven final postimages mismatch')
    for rel,value in payloads.items():
        rp=Path(rel);require(contained(base[rp.parts[1]],Path(*rp.parts[2:]).as_posix()).read_bytes()==value,'a01 candidate exact bytes differ '+rel)
    for typ in ('scripts','configs'):
        edits={Path(*Path(k).parts[2:]).as_posix():v for k,v in payloads.items() if Path(k).parts[1]==typ}
        require(planned_tree_hash(live[typ],h,edits)==prepared['clone_expected_hashes'][typ],'live+six group exact whole-tree replay mismatch '+typ)
        require(planned_fixture_tree_hash(live[typ],h,edits)==FIXTURE_CANONICAL_A01[typ],'independent fixture canonical candidate replay mismatch '+typ)
    require(h.hashfile(live['configs']/'system.ltx')==LIVE_SYSTEM and h.hashfile(base['configs']/'system.ltx')==TEST_SYSTEM,'live/candidate system mismatch')
    require(h.hashfile(live['scripts']/'m_netpk.script')==NET_SHA==h.hashfile(base['scripts']/'m_netpk.script'),'explicit Lua CSE schema mismatch')
    for root in (live['configs'],base['configs']):
        pause=contained(root,'op22_params.ltx');require(h.hashfile(pause)==PAUSE_SHA,'original pause config changed')
        b=pause.read_text(encoding='cp1251');require(re.findall(r'(?m)^\s*pause_on_load\s*=\s*(\w+)',b)==['on'] and re.findall(r'(?m)^\s*pause_on_load_call_sound\s*=\s*(\w+)',b)==['on'],'original pause settings not both on')
    require(h.hashfile(base['configs']/'ixray_settings/default_controls.ltx')==BASE_CONTROLS and h.hashfile(base['configs']/'ixray_settings/default_controls_soc.ltx')==OVERLAY_CONTROLS,'candidate stock controls not exact')
    return live,base,prepared,alias,groups,live_sha,dry['final_sha']

def native_source(repo,h):
    chain=exact_json(repo/'docs/WAVE16_NATIVE_CHAIN_DEPLOYMENT.json',NATIVE_CHAIN_SHA,h)
    fix=exact_json(repo/'docs/WAVE16_NATIVE_COMPILE_FIX_DEPLOYMENT.json',NATIVE_FIX_SHA,h)
    require(chain['cumulative_native_groups']==103 and fix['cumulative_native_groups']==104 and fix['baseline_native_count']==103,'wrong native source chain count')
    merged={k:v['after'] for k,v in chain['source_before_after'].items()}
    for k,v in fix['source_before_after'].items():require(merged[k]==v['before'],'native compile-fix chain discontinuity');merged[k]=v['after']
    src=contained(repo,'.local/ixray-source')
    require(all(h.hashfile(contained(src,k))==v for k,v in merged.items()),'Wave16 native source postimage drift')
    require(h.hashfile(src/'src/xrEngine/xr_level_controller.cpp')==CONTROLLER_SHA,'158 native controller postimage drift')
    m=exact_json(contained(repo,'pending-candidates/wave12-default-controls/native-default-controls-transaction/NATIVE_DEFAULT_CONTROLS_TRANSACTION.json'),NATIVE_TX_MANIFEST_SHA,h)
    require(m['patch_sha256']=='f22f89ded3e1aaa3e70e1c301f4e3e528c049c316755565993432baab9bafc29' and len(m['files'])==6,'native default-transaction patch identity')
    for f in m['files']: require(h.hashfile(contained(src,f['file']))==f['after_sha256'],'native controls UI transaction drift '+f['file'])
    return {'native_chain_sha':NATIVE_CHAIN_SHA,'native_compile_fix_sha':NATIVE_FIX_SHA,'chain_after_sha':fix['chain_after_sha'],'cumulative_groups':104,'postimage_hashes':merged,'native_controls_transaction_files':{x['file']:x['after_sha256'] for x in m['files']}}

def stage_check(a,repo,dev,h):
    if a.offline_plan:
        require(a.stage_sha is None and a.build_sha is None and a.game_sha is None,'offline plan must not assume a build')
        compiler=contained(dev,'bin_ixray_wave15/lua51.dll');require(h.hashfile(compiler)==COMPILER15,'known fallback Lua compiler changed')
        return {'native_stage_verified':False,'stage_manifest_sha':None,'verified_manifest_sha':None,'modules':{},'full_stage_files':{},'compiler_scope':'Wave15 exact Lua compiler syntax only, no Wave16 native stage assumption'},compiler
    for s in (a.stage_sha,a.build_sha,a.game_sha):require(isinstance(s,str) and bool(re.fullmatch(r'[0-9a-f]{64}',s)),'explicit actual Wave16 stage/build/xrGame SHA required')
    stage=exact_json(contained(repo,'docs/WAVE16_BUILD_STAGE.json'),a.stage_sha,h);verified=exact_json(contained(repo,'docs/WAVE16_BUILD_VERIFIED.json'),a.build_sha,h)
    require(stage['target']=='dev/'+BIN and verified['build']['status']=='success' and verified['build']['commit']=='ebfe2458295a73b4e3e1c011576a5f621f629ce4','Wave16 actual build/stage not confirmed')
    bindir=contained(dev,BIN);files={}
    for row in stage['files']:
        name=row['name'];require(Path(name).name==name and name not in files,'invalid staged file name');q=contained(bindir,name)
        require(q.is_file() and q.stat().st_size==row['size'] and h.hashfile(q)==row['sha256'],'full staged file hash/size mismatch '+name);files[name]=row['sha256']
    require(len(files)==stage['file_count'] and MUST_MODULES.issubset(files),'stage file count or core modules mismatch')
    require(not any(q.is_file() and q.suffix.lower() in ('.exe','.dll') and q.name not in files for q in bindir.iterdir()),'unlisted executable in native stage')
    modules={k:files[k] for k in sorted(MUST_MODULES)};require(modules['xrGame.dll']==a.game_sha,'explicit xrGame PE mismatch')
    pairs={x['binary']:x for x in verified['verified_module_pdb_pairs']};require(MUST_MODULES-{'lua51.dll'}<=set(pairs),'core PE/PDB verification missing')
    for name,row in pairs.items():
        require(name in files and files[name]==row['sha256'] and contained(bindir,name).stat().st_size==row['bytes'],'verified PE drift '+name)
        require(row['matching_pdbs'] and all(x['name'] in files and files[x['name']]==x['sha256'] and contained(bindir,x['name']).stat().st_size==x['bytes'] for x in row['matching_pdbs']),'verified PDB mismatch '+name)
    require(not (dev/'user.ltx').exists() and not (bindir/'user.ltx').exists(),'relative user.ltx fallback exists')
    compiler=contained(bindir,'lua51.dll');return {'native_stage_verified':True,'stage_manifest_sha':a.stage_sha,'verified_manifest_sha':a.build_sha,'modules':modules,'full_stage_files':files,'verified_pdb_pairs':sorted(pairs),'compiler_scope':'exact selected Wave16 native Lua compiler syntax-only'},compiler

def edit(raw,name,method):
    nl=b'\r\n' if b'\r\n' in raw else b'\n';anchor=('function '+name+':Update()').encode()+nl+b'\tCUIScriptWnd.Update(self)'+nl+b'end'
    require(raw.count(anchor)==1 and b'op22_visible_options_probe' not in raw,'menu Update hook mismatch '+name)
    return raw.replace(anchor,anchor[:-3]+b'\top22_visible_options_probe.'+method.encode()+b'(self)'+nl+b'end',1)

def probe_payload(repo,dev,h,base,alias,a,compiler):
    tag=a.tag;an='_appdata_ixray_options_'+tag;sn='_op22_options_scripts_'+tag;cn='fsgame_options_'+tag+'.ltx';config_name='_op22_options_configs_'+tag
    original=alias.read_bytes();cfg=original
    for old,new in (('_appdata_ixray_wave16_candidate_a01',an),('_op22_wave16_candidate_scripts_a01',sn),('_op22_wave16_candidate_configs_a01',config_name)):
        o=old.encode()+b'\\';n=new.encode()+b'\\';require(cfg.count(o)==1 and n not in cfg,'candidate alias not unique');cfg=cfg.replace(o,n,1)
    reverse=cfg
    for old,new in (('_appdata_ixray_wave16_candidate_a01',an),('_op22_wave16_candidate_scripts_a01',sn),('_op22_wave16_candidate_configs_a01',config_name)):reverse=reverse.replace(new.encode()+b'\\',old.encode()+b'\\')
    require(reverse==original and b'_op22_wave16_candidate' not in cfg and b'_appdata_ixray_wave16_candidate' not in cfg,'alias replacement not exactly reversible')
    src=base['scripts'];require(h.hashfile(src/MAIN)=='42888961f4e1d1b9ea9c7fe12faebd2311dcfc5f91682a25a4ee4b234c37f0b3','main menu source drift')
    m=exact_json(contained(repo,'pending-candidates/wave12-default-controls/gamedata-default-controls-transaction/GAMEDATA_DEFAULT_CONTROLS_TRANSACTION.json'),DATA_TX_MANIFEST_SHA,h)
    require(m['patch_sha256']=='14e796e00d2844ad0c933f0015b998489587a07f18d1cfe3a7ce966bd6e04dbf' and len(m['files'])==2,'gamedata default controls source manifest changed')
    for row in m['files']:require(h.hashfile(contained(src,Path(row['file']).relative_to('gamedata/scripts').as_posix()))==row['after_sha256'],'actual default controls Lua drift '+row['file'])
    require(h.hashfile(src/'ui/ui_mm_opt_creator.script')=='d6ef0a3aa734fec9e49cbed5afece39ff87d8f49bb55a410a87a24744b2457db','live difficulty guard exact d6ef absent')
    require(not (src/MOD).exists() and not (dev/'gamedata/scripts'/MOD).exists(),'probe must be absent in source')
    label_report=exact_json(P/'QUICK_SLOT_OPTIONS_158_PROBE_COMPILE_PROOF.json',LABEL_REPORT_SHA,h);labels=label_report['original_native_label_values_cp1251_hex'];require(all(len(v)==9 for v in labels.values()),'native original nine label expectations missing')
    for lang,expect in labels.items():
        for key,value in expect.items():
            matches=[]
            for f in (base['configs']/'text'/lang).glob('*.xml'):matches.extend(re.findall(rb'<string\s+id="'+key.encode()+rb'"\s*>\s*<text>([^<]+)</text>\s*</string>',f.read_bytes()))
            require(matches==[bytes.fromhex(value)],'candidate localized XML label drift '+lang+'/'+key)
    probe=P/'op22_visible_options_probe_158.script';proof=P/'quickslot_options_158_label_proof.lua';require(h.hashfile(probe)==PROBE_SHA and h.hashfile(proof)==LABEL_SHA,'158 probe template hash drift')
    lua=probe.read_bytes()
    for old,new in ((b'@@APP@@',an.encode()),(b'@@SCRIPTS@@',sn.encode()),(b'@@CONFIGS@@',config_name.encode()),(b'@@TAG@@',tag.encode()),(b'@@LABEL_PROOF@@',proof.read_bytes())):
        require(lua.count(old)==1,'template marker not unique');lua=lua.replace(old,new)
    require(b'@@' not in lua,'unresolved probe marker')
    edits={MAIN:edit((src/MAIN).read_bytes(),'main_menu','main_tick'),OPT:edit((src/OPT).read_bytes(),'options_dialog','options_tick'),MOD:lua}
    for value in edits.values():h.compile_only(value,compiler)
    return edits,cfg,labels,{'app':an,'scripts':sn,'configs':config_name,'fsgame':cn}

def put_new(path,data):
    with path.open('xb') as f:f.write(data)

def quiet_machine(h):
    h.no_engine();text=subprocess.check_output(['tasklist','/FO','CSV','/NH'],encoding='utf-8',errors='replace')
    require(not re.search(r'"(?:msbuild|cl|link)\.exe"',text,re.I),'Close build before actual fixture preparation or launch')

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--repo',required=True,type=Path);ap.add_argument('--game-root',required=True,type=Path);ap.add_argument('--tag',required=True);ap.add_argument('--stage-sha');ap.add_argument('--build-sha');ap.add_argument('--game-sha');g=ap.add_mutually_exclusive_group(required=True);g.add_argument('--offline-plan',action='store_true');g.add_argument('--plan',action='store_true');g.add_argument('--prepare',action='store_true');g.add_argument('--prelaunch-check',action='store_true');g.add_argument('--check',action='store_true');a=ap.parse_args()
    repo=a.repo.resolve(strict=True);dev=a.game_root.resolve(strict=True);require(dev.name.casefold().endswith(' dev') and bool(re.fullmatch(r'[a-z0-9_]{1,24}',a.tag)),'explicit safe DEV/tag required')
    helper=contained(repo,'tests/timer_pending_isolated/timer_pending_runtime_fixture_v2.py');require(hashlib.sha256(helper.read_bytes()).hexdigest()==HELPER_SHA,'known fixture helper changed');h=load_module('options_wave16_helper',helper)
    live,base,prepared,alias,groups,data_before,data_after=source_data(repo,dev,h);source_report=native_source(repo,h);stage,compiler=stage_check(a,repo,dev,h);edits,cfg,labels,names=probe_payload(repo,dev,h,base,alias,a,compiler)
    paths={k:h.target(dev,v) for k,v in names.items()};profile,settings_hash=all_profile_hashes(dev,h);predicted=planned_tree_hash(base['scripts'],h,edits);fixture_predicted=planned_fixture_tree_hash(base['scripts'],h,edits)
    meta={'status':'exact_probe_only_plan','game_root':str(dev),'tag':a.tag,'bin':BIN,'schema':SCHEMA,'seed_settings':False,'fresh_profile_prelaunch_user_ltx_absent':None,'original_auto_pause_preserved':True,'pause_on_load':'on','pause_on_load_call_sound':'on','op22_params_sha':PAUSE_SHA,'data_plan_sha':DATA_PLAN_SHA,'data_prepared_sha':DATA_PREPARED_SHA,'candidate_source_aliases':prepared['aliases'],'candidate_source_tree_sha':prepared['clone_expected_hashes'],'live_scripts_sha':prepared['live_hashes']['scripts'],'live_configs_sha':prepared['live_hashes']['configs'],'live_profile_sha':profile,'live_profile_settings_sha':settings_hash,'paired_config_live':{k.removeprefix('gamedata/configs/'):v for k,v in data_before.items() if k.startswith('gamedata/configs/')},'paired_config_target':{k.removeprefix('gamedata/configs/'):v for k,v in data_after.items() if k.startswith('gamedata/configs/')},'paired_data_live':data_before,'paired_data_target':data_after,'paired_groups':groups,'system_sha':TEST_SYSTEM,'live_system_sha':LIVE_SYSTEM,'native_source':source_report,'clone_files':{k:h.sha(v) for k,v in edits.items()},'clone_script_originals':{k:h.hashfile(base['scripts']/k) for k in (MAIN,OPT)},'isolated_scripts_before':predicted,'isolated_configs_before':prepared['clone_expected_hashes']['configs'],'independent_fixture_tree_sha':{'live':FIXTURE_CANONICAL_LIVE,'candidate':FIXTURE_CANONICAL_A01,'probe':{'scripts':fixture_predicted,'configs':FIXTURE_CANONICAL_A01['configs']}},'config_sha':h.sha(cfg),'native_labels':labels,'expected_native_matrix_count':6,'expected_native_rows':158,'expected_stock_bind_count':156,'compiler_sha':h.hashfile(compiler),**stage,**names}
    if a.offline_plan or a.plan:
        require(not any(q.exists() for q in paths.values()),'unique probe-only alias required')
        print(json.dumps(meta,ensure_ascii=True,indent=2));return
    if a.prepare:
        quiet_machine(h);require(shutil.disk_usage(dev).free>100*1024**3,'DEV free space must exceed 100 GiB');require(not any(q.exists() for q in paths.values()),'unique probe-only alias required')
        paths['app'].mkdir();
        for n in ('logs','screenshots','savedgames','settings'):(paths['app']/n).mkdir()
        require(not any((paths['app']/n).exists() for n in ('user.ltx','ixr_options.ixr','ixr_options.ltx')),'fresh profile not empty')
        # Never copy any appdata. Only exact already prepared a01 script/config trees.
        shutil.copytree(base['scripts'],paths['scripts']);shutil.copytree(base['configs'],paths['configs'])
        require(planned_tree_hash(paths['scripts'],h,{})==prepared['clone_expected_hashes']['scripts'] and planned_tree_hash(paths['configs'],h,{})==prepared['clone_expected_hashes']['configs'],'candidate source changed during copy')
        require(h.tree_hash(paths['scripts'])==FIXTURE_CANONICAL_A01['scripts'] and h.tree_hash(paths['configs'])==FIXTURE_CANONICAL_A01['configs'],'independent candidate clone digest mismatch')
        for k,value in edits.items():
            q=(paths['scripts']/k).resolve();require(q.is_relative_to(paths['scripts']),'probe script path escape')
            if k==MOD:put_new(q,value)
            else:require(q.read_bytes()==(base['scripts']/k).read_bytes(),'probe script source changed');q.write_bytes(value)
            require(h.hashfile(q)==meta['clone_files'][k],'probe script write mismatch')
        require(planned_tree_hash(paths['scripts'],h,{})==predicted and planned_tree_hash(paths['configs'],h,{})==meta['isolated_configs_before'],'probe-only whole tree verification failed')
        require(h.tree_hash(paths['scripts'])==fixture_predicted and h.tree_hash(paths['configs'])==FIXTURE_CANONICAL_A01['configs'],'independent probe-only clone digest mismatch')
        for typ in ('scripts','configs'):
            require(planned_tree_hash(base[typ],h,{})==prepared['clone_expected_hashes'][typ] and planned_tree_hash(live[typ],h,{})==prepared['live_hashes'][typ],'source/live changed during prepare')
            require(h.tree_hash(base[typ])==FIXTURE_CANONICAL_A01[typ] and h.tree_hash(live[typ])==FIXTURE_CANONICAL_LIVE[typ],'independent source/live changed during prepare')
        require(all_profile_hashes(dev,h)==(profile,settings_hash),'live profile changed during prepare')
        put_new(paths['fsgame'],cfg);meta['status']='exact_probe_only_clone_prepared';meta['fresh_profile_prelaunch_user_ltx_absent']=True;meta['prepared_epoch']=int(time.time())
        put_new(paths['app']/'op22_options_manifest.json',json.dumps(meta,ensure_ascii=True,indent=2).encode('ascii'));print(json.dumps(meta,ensure_ascii=True,indent=2));return
    require(all(q.exists() for q in paths.values()),'prepared probe-only aliases missing');m=read_json(paths['app']/'op22_options_manifest.json');require(m.get('status')=='exact_probe_only_clone_prepared' and m.get('fresh_profile_prelaunch_user_ltx_absent') is True,'fresh prepare attestation missing');
    for k,v in meta.items():
        if k not in ('status','fresh_profile_prelaunch_user_ltx_absent'):require(m.get(k)==v,'prepared/current exact manifest differs '+k)
    require(h.hashfile(paths['fsgame'])==meta['config_sha'],'probe-only fsgame drift');h.require_plain_tree(paths['scripts']);h.require_plain_tree(paths['configs']);require(planned_tree_hash(paths['scripts'],h,{})==predicted and planned_tree_hash(paths['configs'],h,{})==meta['isolated_configs_before'],'probe-only clone scripts/configs drift')
    require(h.tree_hash(paths['scripts'])==fixture_predicted and h.tree_hash(paths['configs'])==FIXTURE_CANONICAL_A01['configs'],'independent probe-only clone digest drift')
    require(h.hashfile(paths['configs']/'op22_params.ltx')==PAUSE_SHA,'probe-only original pause config changed')
    if a.prelaunch_check:
        quiet_machine(h);require(not any((paths['app']/n).exists() for n in ('user.ltx','ixr_options.ixr','ixr_options.ltx','op22_options_run.json',f'op22_visible_options_{a.tag}.probe')),'already used profile')
        require(all(not any((paths['app']/n).iterdir()) for n in ('logs','screenshots','savedgames','settings')),'fresh profile directories not empty')
        print(json.dumps({'status':'PASS_EXACT_WAVE16_PRELAUNCH_FRESH_PROFILE','tag':a.tag,'modules':stage['modules'],'manifest_sha':h.hashfile(paths['app']/'op22_options_manifest.json'),'original_auto_pause_preserved':True},indent=2));return
    quiet_machine(h)
    checker=P/'verify_postbuild_options158.py';require(h.hashfile(checker)==DELTA_CHECKER_SHA,'read-only 158 checker drift')
    cmd=[sys.executable,'-B',str(checker),'--repo',str(repo),'--game-root',str(dev),'--tag',a.tag,'--bin',BIN,'--stage-sha',a.stage_sha,'--build-sha',a.build_sha]
    raw=subprocess.check_output(cmd,encoding='utf-8');delta=json.loads(raw);require(delta['status']=='PASS_POSTBUILD_NATIVE_OPTIONS158_DELTA_REQUIRES_VISUAL_AND_WHOLE_TREE_CHECK','158 checker failed')
    log=next((paths['app']/'logs').glob('*.log')).read_text('cp1251',errors='replace');require(all(x not in log for x in ('FATAL ERROR','[LUA] Error:','!!!DLTX ERROR','Creating new game')),'runtime error or non-menu world');proof=(paths['app']/f'op22_visible_options_{a.tag}.probe').read_text('ascii');require(re.findall(r'NATIVE_ORIGINAL_CONTROL_BUTTON name=(\w+) rect=.+? callback_only=true',proof)==['btn_keyb_default','btn_cancel','btn_keyb_default','btn_accept'],'native original control buttons missing')
    require(proof.count('CANCEL_RETURNED')==1 and proof.count('ACCEPT_RETURNED')==1 and proof.count('NATIVE_OPTIONS_DRAW_REQUEST_PASS captures=7')==1,'full original callback sequence missing')
    out={'status':'PASS_WAVE16_NATIVE_OPTIONS158_FRESH_PROFILE_AND_WHOLE_TREE_REQUIRES_VISUAL_INSPECTION','delta':delta,'candidate_source_and_live_trees_unchanged':True,'isolated_probe_scripts_and_configs_unchanged':True,'original_auto_pause_preserved':True,'seed_settings':False,'scope':'standalone callbacks only, no actual physical input or in-world quickslot use, visual inspection still required'}
    # Fresh report; refuse overwrite of existing evidence.
    put_new(paths['app']/'op22_controls_evidence.json',json.dumps(out,ensure_ascii=True,indent=2).encode('ascii'));print(json.dumps(out,indent=2))
if __name__=='__main__':main()
