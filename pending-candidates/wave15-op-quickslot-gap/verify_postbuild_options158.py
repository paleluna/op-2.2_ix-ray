#!/usr/bin/env python3
"""Read-only delta checker for a future explicitly pinned Wave16+ isolated controls run.
No installer, no game launch, no write, no actual-input claim. Full native/visual
acceptance also requires the parent fixture's whole-tree checking and screenshots inspection.
"""
import argparse,hashlib,json,pathlib,re,struct,importlib.util
sha=lambda x:hashlib.sha256(x).hexdigest(); hashfile=lambda p:sha(p.read_bytes())
def req(ok,msg):
 if not ok: raise ValueError(msg)
def read_json(p):return json.loads(p.read_text(encoding='utf-8-sig'))
SNAPS=('startup','before','preview','after_cancel','preview_again','after_accept')
PHASES=('CONTROLS_ORIGINAL','CONTROLS_PREVIEW','MAIN_CANCEL','CONTROLS_REOPEN','CONTROLS_PREVIEW_AGAIN','MAIN_ACCEPT','MAIN_RETURN')
QUICK=(('use_quick_slot0','kINSERT'),('use_quick_slot1','kHOME'),('use_quick_slot2','kDELETE'),('use_quick_slot3','kEND'),('use_quick_slot4',None))
CMDS=('bind','bind_sec','bind_gamepad','bind_gamepad_sec')
BASE_SHA='1e52be75252ad8cff94171899bbbaf2977bd7d3f810456e60cb2c5127604d197'
OVERLAY_SHA='23f9abd142d5f3fd665ff8b09de635f01dd439d7bcc5779de1a4dafd6f4bd14f'
CONTROLLER_SHA='46c75a960c061442363f76763b8074bb9d7f6a1cf4e7c1333ae12f91a7a5c92e'

def matrices_from_log(log):
 blocks=re.findall(r'--- Bind list start ---\s*\r?\n(.*?)--- Bind list end\s+---',log,re.S)
 return [re.findall(r'\[([^\]]+)\] primary is\[([^\]]*)\] secondary is\[([^\]]*)\] gamepad primary is \[([^\]]*)\] gamepad secondary is \[([^\]]*)\]',b) for b in blocks]

def binding_rows(path):
 return [tuple(x.split()) for x in path.read_text('cp1251',errors='strict').splitlines() if x.split() and (x.split()[0] in (*CMDS,'bind_console','slot_0','slot_1','slot_2','slot_3'))]

def expected(stock,source):
 text=source.read_text('latin1');table=text[text.index('ENGINE_API _action  actions[]'):text.index('_keyboard keyboards[]')];actions={n:(kg,ag) for n,i,kg,ag in re.findall(r'\{\s*"([^"]+)"\s*,\s*(\w+)\s*,\s*(\w+)\s*,\s*(\w+)\s*\}',table)};req(len(actions)==158 and list(actions)[-5:]==[n for n,_ in QUICK],'exact action table158 mismatch')
 kt=text[text.index('_keyboard keyboards[]'):text.index('void initialize_bindings()')];keys={n.lower():n for n in re.findall(r'\{\s*"([^"\n]+)"',kt)};ideal={n:[None]*4 for n in actions};slots={}
 for f in stock:
  for line in f.read_text('ascii').splitlines():
   x=line.split()
   if len(x)==2 and x[0].startswith('slot_'):slots[x[0]]=x[1]
   if len(x)!=3 or x[0] not in CMDS or x[1] not in actions or x[2].lower() not in keys:continue
   cmd,n,k=x;v=keys[k.lower()];idx=CMDS.index(cmd);ideal[n][idx]=v;kg,ag=actions[n]
   for other,vals in ideal.items():
    og,oa=actions[other]
    if n==other or {kg,og}=={'_sp','_mp'} or ag!=oa:continue
    for j in (range(0,2) if idx<2 else range(2,4)):
     if vals[j]==v:vals[j]=None
 tuples={(CMDS[i],n,v) for n,vals in ideal.items() for i,v in enumerate(vals) if v is not None};req(len(tuples)==156 and all(ideal[n]==[k,None,None,None] for n,k in QUICK),'stock156 mismatch');req(slots=={'slot_0':'medkit','slot_1':'bandage','slot_2':'antirad','slot_3':'conserva'},'modern four stock slots mismatch');return actions,tuples,slots

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo',required=True,type=pathlib.Path);p.add_argument('--game-root',required=True,type=pathlib.Path);p.add_argument('--tag',required=True);p.add_argument('--bin',required=True);p.add_argument('--stage-sha',required=True);p.add_argument('--build-sha',required=True);a=p.parse_args();dev=a.game_root.resolve(strict=True);repo=a.repo.resolve(strict=True);req(dev.name.casefold().endswith(' dev') and bool(re.fullmatch(r'[a-z0-9_]{1,24}',a.tag)) and bool(re.fullmatch(r'bin_ixray_wave[0-9]+',a.bin)),'safe explicit DEV alias required');app=(dev/('_appdata_ixray_options_'+a.tag)).resolve(strict=True);clone=(dev/('_op22_options_configs_'+a.tag)).resolve(strict=True);req(app.is_relative_to(dev) and clone.is_relative_to(dev),'alias escape');m=read_json(app/'op22_options_manifest.json');run=read_json(app/'op22_options_run.json');req(m['tag']==a.tag and m['bin']==a.bin and m['seed_settings'] is False and m.get('fresh_profile_prelaunch_user_ltx_absent') is True,'fresh profile installer evidence required');req(run['tag']==a.tag and run['bin']==a.bin and run['exit_code']==0 and run['reason']=='probe_pass_request' and run['forced_close'] is False,'native run not clean')
 wave=a.bin.removeprefix('bin_ixray_').upper();stagefile=repo/('docs/'+wave+'_BUILD_STAGE.json');buildfile=repo/('docs/'+wave+'_BUILD_VERIFIED.json');req(hashfile(stagefile)==a.stage_sha==m['stage_manifest_sha'] and hashfile(buildfile)==a.build_sha==m['verified_manifest_sha'],'explicit module stage pins mismatch');stage=read_json(stagefile);build=read_json(buildfile);names={'xrEngine.exe','xrGame.dll','xrUI.dll','xrEngineCore.dll','lua51.dll'};modules={x['name']:x['sha256'] for x in stage['files'] if x['name'] in names};req(set(modules)==names and run['modules']==m['modules']==modules and all(hashfile(dev/a.bin/name)==v for name,v in modules.items()),'stage/native module mismatch');req(stage['target']=='dev/'+a.bin and build['build']['status']=='success','build not verified');pairs={x['binary']:x['sha256'] for x in build['verified_module_pdb_pairs']};req(all(pairs[n]==modules[n] for n in names-{'lua51.dll'}),'PE/PDB verified mismatch')
 src=repo/'.local/ixray-source/src/xrEngine/xr_level_controller.cpp';req(hashfile(src)==CONTROLLER_SHA,'exact backend controller postimage differs; explicit rebase needed');stock=(clone/'ixray_settings/default_controls.ltx',clone/'ixray_settings/default_controls_soc.ltx');req(hashfile(stock[0])==BASE_SHA and hashfile(stock[1])==OVERLAY_SHA,'stock files mismatch');actions,expected_tuples,expected_slots=expected(stock,src)
 logs=list((app/'logs').glob('*.log'));req(len(logs)==1,'one fresh runtime log required');log=logs[0].read_text('cp1251',errors='replace');proof=app/f'op22_visible_options_{a.tag}.probe';t=proof.read_text('ascii');req('level is loaded' not in t and 'INCONCLUSIVE' not in t and 'DEFAULT_TRANSACTION_PASS' in t,'native probe not pass');req(re.findall(r'DEFAULT_SNAPSHOT (\w+)',t)==list(SNAPS),'six exact snapshot order');req('default_controls_soc.ltx' in log and 'Cannot open script file [user.ltx]' in log,'fresh real startup default execution/missing profile log absent');req(not re.search(r'(?:OP22 legacy key binding unavailable: \[|cant find corresponding \[id\] for action_name )use_quick_slot[0-4]',log),'original quick action missing')
 native=matrices_from_log(log);req(len(native)==6 and all(len(x)==158 and {row[0] for row in x}==set(actions) for x in native),'six complete native158x4 matrices required');req(native[0]==native[5] and native[1]==native[2]==native[3]==native[4] and native[0]!=native[1],'startup/default/Cancel matrix transaction mismatch');req(next(row for row in native[5] if row[0]=='custom1')==('custom1','nullptr','nullptr','nullptr','nullptr'),'custom sentinel persisted')
 snaps={n:app/f'op22_defaults_{n}.ltx' for n in SNAPS};values={n:binding_rows(f) for n,f in snaps.items()};req(values['before']==values['preview']==values['after_cancel']==values['preview_again'],'native bindings changed before Apply');req(len(set(hashfile(snaps[n]) for n in SNAPS[1:5]))==1,'full config bytes changed before Apply');b=values['before'];req(all((c,'custom1',key) in b for c,key in zip(CMDS,('kF11','kF10','cSTART','cBACK'))) and ('bind_console','rs_fps_limit','F8') in b and ('slot_0','bandage') in b,'native sentinel missing');
 for n in ('startup','after_accept'):
  rows=values[n]; binds=[row for row in rows if row[0] in CMDS];req(len(binds)==156 and set(binds)==expected_tuples,'actual exact156 stock binding tuples mismatch '+n);req({row[0]:row[1] for row in rows if row[0].startswith('slot_')}==expected_slots and not any(row[0]=='bind_console' or (len(row)>1 and row[1]=='custom1') for row in rows),'modern quick slot/default sentinel mismatch '+n);req(not any(len(row)>1 and row[1]=='use_quick_slot4' for row in rows),'fifth default must remain unbound')
 req((app/'user.ltx').read_bytes()==snaps['after_accept'].read_bytes(),'actual clean exit user.ltx != accepted snapshot');req(not any((app/'savedgames').glob('*')),'standalone test created save');lang1=re.findall(r'NATIVE_ORIGINAL_WEAPON_LABELS locale=(rus|eng) count=4 exact=true',t);lang2=re.findall(r'NATIVE_ORIGINAL_QUICK_LABELS locale=(rus|eng) count=5 exact=true',t);req(len(lang1)==1 and lang1==lang2,'nine original native labels mismatch')
 captures=re.findall(r'CAPTURE_REQUEST phase=(\w+) epoch=(\d+) frame=(\d+) tag=(\w+)',t);req([x[0] for x in captures]==list(PHASES) and all(x[3]==a.tag for x in captures),'screenshot requests mismatch');imgs=sorted((app/'screenshots').glob('*.png'),key=lambda f:f.stat().st_mtime_ns);req(len(imgs)==7,'seven fresh screenshots required');images=[]
 for row,file in zip(captures,imgs):
  raw=file.read_bytes();req(raw[:8]==b'\x89PNG\r\n\x1a\n' and raw[12:16]==b'IHDR','invalid screenshot');dims=struct.unpack_from('>II',raw,16);req(all(dims),'empty render dims');req(abs(file.stat().st_mtime-int(row[1]))<=8,'screenshot timing mismatch');images.append({'phase':row[0],'sha256':sha(raw),'dimensions':dims})
 print(json.dumps({'status':'PASS_POSTBUILD_NATIVE_OPTIONS158_DELTA_REQUIRES_VISUAL_AND_WHOLE_TREE_CHECK','scope':'Standalone actual native callbacks only; no physical input or world quick-slot use claim.','fresh_startup_and_accepted_tuples':156,'native_matrices':[6,158,4],'first_four_transaction_equal':True,'startup_equals_accepted_matrix':True,'original_quick_actions':dict(QUICK),'actual_locale':lang1[0],'modern_stock_slots':expected_slots,'accepted_equals_persisted_user_ltx':True,'core_modules':modules,'log_sha':hashfile(logs[0]),'proof_sha':hashfile(proof),'snapshots_sha':{n:hashfile(f) for n,f in snaps.items()},'captures':images},indent=2))
if __name__=='__main__':main()
