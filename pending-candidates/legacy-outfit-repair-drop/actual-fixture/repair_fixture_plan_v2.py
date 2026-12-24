#!/usr/bin/env python3
"""Root-allocated isolated native outfit repair (NO physical input implementation).
Plan only on current Wave14; Wave15 prepare requires explicit verified stage/build
reports, exact native source and paired repair Lua. Gate is read-only PID/window
guard plus fresh reviewed native PNG; actual drag must be separately approved.
"""
from pathlib import Path
import argparse,ctypes,hashlib,importlib.util,json,math,re,shutil,subprocess
ROOT=Path(__file__).resolve().parent
PARENT=ROOT.parent
HEALED_SHA='5f0bb4dee73b1983a7db15bf998aa2f181200be44c989951dc44e064082f81e2'
HEALED_DIR='.local/agent-staging/actor-events/wave14-heal15'
HEALED_PROOF='a8250de2676c42843e0efffcc83f3597b24720cdcf0ee902edbd647c6c7b5f8e'
HEALED_REPORT='docs/RUNTIME_TEST_93_WAVE14_LEGACY_HUD_CONDITION_NATIVE_HEAL_QUICKSAVE_PASS.json'
HEALED_REPORT_SHA='d11421a8386264033838afced507ff8e03570353692e774297460ea96df294df'
NATIVE_PATCH='983d89d98665f37b5b03d56849039c1cb899c49b73a10949a74f55b93a686acc'
LUA_PATCH='6c3b40fc14b073879a55e6cf78e41bd35d1d1832894c8b15b565e5e9e8533f46'
NATIVE_MANIFEST='30a2917aa70396d6f544a7785dbba7a2dea7319c39f6759b685b37e1d820baa2'
LUA_MANIFEST='49fdecb7bddf7c13f1455467147e291d31b2b827f274f53ed70856207fa3378c'
MONEY_BEFORE='41da00fd6a7177495c670e5152fd1dde1d63bf2b9189ceac3e67bcd94887e2fc'
MONEY_AFTER='fa0f8dcd95d3dce625ce32e8d8642578bb33b4cd88e2de7c5322d9cdc7c9cdb2'
BINDER='35899bb363462622fca8607acc449306bedd4a14bbddcf7d35483cbf29310c49'
OUTFIT='ba4fee824c87d5b63e640bf32563c15791404493b246f72e312ecc7b9bc7181a'
ITEMS='4151dace6568a89e93018e1be7141aa1d2278d67afae72617882829e0f4b32c4'
SOUND='d6a98dc15819948bfc4d6bfd602a8e470e0b97a5898c3826fc58403a14c8eb7b'
SCHEMA='81d29909fbecdc6cabee0b20006425def4c6f7bbe6e2e3dfb957a5d9aa016a3a'
PDA='7d6731d16988e8541c4debbd2721cd50da81647260d926173c97b13ac17a98d1'
CONFIG_GROUPS=(
 ('GAMEDATA_SHOTGUN_SLOT14_CONFIG.json','op22-gamedata-shotgun-slot14-config.patch','6025d09e4d508d98a9219160144be2e30eb9aff56ef690218a3493571f822f7f','e2fb08a2e4365fa95dcee664ced0c47a43266c210c0ac60edd0d51b42c6de2fe'),
 ('GAMEDATA_LEGACY_SATIETY_AFTER_SHOTGUN_SLOT14.json','op22-gamedata-legacy-satiety-after-shotgun-slot14.patch','28874222fb3b38bc08f74622ed8f94cbf7b8e052c567064d759a2eb119be0a40','8f4adecf1b4ba97cdaefbab43e43c23bd2a9b93cd9f94c8757dd31f9c0e72c6a'),
 ('GAMEDATA_SHOTGUN_SLOT14_UI.json','op22-gamedata-shotgun-slot14-ui.patch','59cc31fbedce84dcd7e60dc1d38fc5b9cec927af8b723ec5b8ad9b1a8eb228bb','4031034b6c3dfea60e5ecacc5e08ddc9be02ec17c38e012420561ffe1d6ee186'),
 ('GAMEDATA_SHOTGUN_SLOT14_LABELS.json','op22-gamedata-shotgun-slot14-labels.patch','d79099f1c4b4708ee14d0dd7455299a76a1b4334dcd70d35cb3ee267c2e7432e','f9a6aa5167e455f474d5f25f0004b6745a0f6f3c951f177a017db9a220deff07'))
NATIVE_GROUPS=(
 ('NATIVE_SHOTGUN_SLOT14.json','c2e707002cfc45ab2699da9e0dc630a230838d1cd2c1a37174a39eeeab4c3e45','2f8b46b4978c8ad14d22dfd9188c05302cb41564c3787f784c1f2198f2a72fdf'),
 ('NATIVE_LEGACY_SATIETY.json','ca8e6ff99e5d045b317fbaa87e90498676e093ff94c64b704d764850db2c8efd','1e80659c1aeb682a60bce887c8c5b95f0673a0130830e04e6b98033a65e1d8e8'),
 ('NATIVE_LEGACY_OUTFIT_REPAIR_DROP.json',NATIVE_MANIFEST,NATIVE_PATCH))
PAIR_MODES=('clone-old-all','clone-repair-only','live-final')

def load(n,p):
 s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def readj(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def swap(h,b,old,new):
 nl=b'\r\n'if b'\r\n'in b else b'\n';old=old.replace(b'\n',nl);new=new.replace(b'\n',nl);h.require(b.count(old)==1,'fixture insertion exact anchor mismatch '+repr(old));return b.replace(old,new,1)
def aliases(h,dev,tag):
 app='_appdata_ixray_grid_'+tag;script='_op22_grid_scripts_'+tag;conf='_op22_grid_configs_'+tag;cfg='fsgame_grid_'+tag+'.ltx';seed='op22_grid_'+tag+'_seed'
 return {'app':h.target(dev,app),'scripts':h.target(dev,script),'config':h.target(dev,conf),'fs':h.target(dev,cfg),'appname':app,'scriptname':script,'configname':conf,'cfgname':cfg,'seedname':seed}
def paired(h,repo,dev,plan,mode):
 nm=PARENT/'NATIVE_LEGACY_OUTFIT_REPAIR_DROP.json';lm=PARENT/'GAMEDATA_LEGACY_OUTFIT_REPAIR_DROP.json';np=PARENT/'op22-native-legacy-outfit-repair-drop.patch';lp=PARENT/'op22-gamedata-legacy-outfit-repair-drop.patch'
 h.require(h.hashfile(nm)==NATIVE_MANIFEST and h.hashfile(lm)==LUA_MANIFEST and h.hashfile(np)==NATIVE_PATCH and h.hashfile(lp)==LUA_PATCH,'exact repair candidate changed')
 n=readj(nm)['files'][0];l=readj(lm)['files'][0];native=(repo/'.local/ixray-source'/n['file']).read_bytes();v=load('delta',repo/'tools/verify_native_patch_chain.py')
 h.require(h.sha(native)==n['after_sha256'],'root Wave15 native exact repair branch not integrated')
 b=(dev/l['file']).read_bytes()
 if mode in ('clone-old-all','clone-repair-only'):
  h.require(h.sha(b)==l['before_sha256'],'explicit clone repair mode requires exact old live repair Lua')
  b=v.apply_delta(b,re.split(rb'(?m)^--- a/',lp.read_bytes())[1])
 else:
  h.require(mode=='live-final' and h.sha(b)==l['after_sha256'],'explicit live-final mode requires exact deployed repair Lua')
 h.require(h.sha(b)==l['after_sha256'],'exact paired Lua repair candidate mismatch')
 return b,n,l
def payloads(h,dev,pair,tag,x,dll):
 src=dev/'gamedata/scripts';out={}
 b,n,l=pair
 h.compile_only(b,dll)
 # Exact original repair unchanged. Observer sees primitive kit ID and real target
 # only at actual new native bridge dispatch, before/after original routine.
 b=swap(h,b,b'    op22_outfit_repair_pending[id]=name\n    repair_repkit(kit,target)\n',b'    op22_outfit_repair_pending[id]=name\n    op22_outfit_repair_probe.observe_repair("entry",id,target)\n    repair_repkit(kit,target)\n    op22_outfit_repair_probe.observe_repair("exit",id,target)\n')
 out['repair_check.script']=b
 rel='actor_menu.script';b=(src/rel).read_bytes();digest=h.sha(b);h.require(digest==MONEY_AFTER,'explicit Wave15 paired money postimage required')
 if digest==MONEY_AFTER:b=swap(h,b,b'\tmoney_fill(prop_box,wanted,epoch)\nend',b'\tmoney_fill(prop_box,wanted,epoch)\n\top22_outfit_repair_probe.observe_box(prop_box,item,menu_mode)\nend')
 else:b=swap(h,b,b'\tSendScriptCallback("on_actor_menu_prop_box_fill", prop_box, item, menu_mode)\nend',b'\tSendScriptCallback("on_actor_menu_prop_box_fill", prop_box, item, menu_mode)\n\top22_outfit_repair_probe.observe_box(prop_box,item,menu_mode)\nend')
 out[rel]=b
 rel='binders/bind_actor.script';b=(src/rel).read_bytes();h.require(h.sha(b)==BINDER,'actual clean binder changed')
 out[rel]=swap(h,b,b'function actor_binder:update250(delta)\n\tTimer:update()\nend',b'function actor_binder:update250(delta)\n\tTimer:update()\n\top22_outfit_repair_probe.tick(self.object)\nend')
 t=(ROOT/'op22_outfit_repair_probe.script').read_bytes()
 for k,value in {'TAG':tag,'APP':x['appname'],'SCRIPTS':x['scriptname'],'CONFIG':x['configname']}.items():
  token=('@@'+k+'@@').encode();h.require(t.count(token)==1,'fixture token mismatch');t=t.replace(token,value.encode())
 h.require(b'@@'not in t,'unresolved probe placeholder');out['op22_outfit_repair_probe.script']=t
 for rel,b in out.items():h.compile_only(b,dll)
 return out
def common(h,repo,dev):
 h.require(h.hashfile(repo/HEALED_REPORT)==HEALED_REPORT_SHA,'actual healthy seed report changed')
 sd=(repo/HEALED_DIR).resolve(strict=True);source=sd/'healthy_firstquest.scop';proof=sd/'checkpoint_proof.json'
 h.require(sd.is_relative_to(repo)and not sd.is_relative_to(dev)and source.stat().st_size==2150016 and h.hashfile(source)==HEALED_SHA and h.hashfile(proof)==HEALED_PROOF,'immutable healed IX checkpoint changed')
 j=readj(proof);h.require(j['checkpoint_sha256']==HEALED_SHA and j['raw_saved']['actor_owned']=={'1':'device_torch','2':'device_pda','39450':'wpn_pm'} and .35<j['raw_saved']['health']<.45 and j['native_condition_spawn']['after_disable']==0 and j['raw_medkit_id_absent']==39451,'actual original checkpoint provenance wrong')
 c=dev/'gamedata/configs';s=dev/'gamedata/scripts'
 for k,v in {'misc/outfit.ltx':OUTFIT,'misc/items.ltx':ITEMS}.items():h.require(h.hashfile(c/k)==v,'actual original sample config changed '+k)
 h.require(h.hashfile(s/'zvuki.script')==SOUND,'original authored repair sound changed')
 xml=(c/'ui/inventory_new_16.xml').read_bytes()
 h.require(b'<bag_static x="131" y="240"' in xml and b'<dragdrop_bag x="22" y="34" width="237" height="440"'in xml and b'cell_width="32"'in xml and b'cell_height="42"'in xml,'exact active bag geometry changed')
 return source,proof
def native_and_lua_postimages(h,repo,dev):
 source=(repo/'.local/ixray-source').resolve(strict=True);out={}
 h.require(subprocess.check_output(['git','-C',str(source),'rev-parse','HEAD']).decode().strip()=='ebfe2458295a73b4e3e1c011576a5f621f629ce4','pinned native source moved')
 for name,digest,patch_digest in NATIVE_GROUPS:
  m=repo/'patches'/name;h.require(h.hashfile(m)==digest,'root native manifest changed '+name)
  j=readj(m);h.require(j['patch_sha256']==patch_digest and j['source_commit']=='ebfe2458295a73b4e3e1c011576a5f621f629ce4','root native grouping mismatch '+name)
  for z in j['files']:
   path=z['file'];actual=(source/path).resolve(strict=True)
   h.require(actual.is_relative_to(source/'src')and h.hashfile(actual)==z['after_sha256'],'native postimage mismatch '+path);out[path]=z['after_sha256']
 for name,expected in {'gamedata/scripts/m_netpk.script':SCHEMA,'gamedata/scripts/actor_menu.script':MONEY_AFTER,'gamedata/scripts/pda_addons.script':PDA}.items():
  h.require(h.hashfile(dev/name)==expected,'exact root live paired Lua mismatch '+name);out[name]=expected
 return out

def config_pair(h,repo,dev,mode):
 h.require(mode in PAIR_MODES,'explicit config/repair pairing mode required')
 config=dev/'gamedata/configs';v=load('delta_config',repo/'tools/verify_native_patch_chain.py')
 groups=[];first={};last={}
 for mn,pn,md,pd in CONFIG_GROUPS:
  mf=repo/'patches'/mn;pf=repo/'patches'/pn
  h.require(h.hashfile(mf)==md and h.hashfile(pf)==pd,'root config group changed '+mn)
  j=readj(mf);h.require(j['patch_sha256']==pd,'root patch manifest hash mismatch '+mn)
  chunks=re.split(rb'(?m)^--- a/',pf.read_bytes())[1:]
  h.require(len(chunks)==len(j['files']),'root config patch/file count mismatch '+mn)
  for meta,chunk in zip(j['files'],chunks):
   full=meta['file'];h.require(full.startswith('gamedata/configs/')and chunk.startswith(full.encode()+b'\n')or chunk.startswith(full.encode()+b'\r\n'),'root patch path mismatch '+full)
   rel=full.removeprefix('gamedata/configs/')
   h.require(rel and (config/rel).resolve(strict=True).is_relative_to(config.resolve(strict=True)),'unsafe paired config path '+rel)
   if rel not in first:first[rel]=meta['before_sha256']
   elif rel in last:h.require(last[rel]==meta['before_sha256'],'root sequential patch preimage chain discontinuity '+rel)
   last[rel]=meta['after_sha256'];groups.append((rel,meta,chunk))
 h.require(last['system.ltx']=='c51d59cabff190899be416dfaefcd06c337fc621f3ee22aa9a6b1577ae523848'and first['system.ltx']=='520aa45f9d1115f4077950630dc87e2d0fbb98859dfaa3a7aaaa0e2203f76ef6','root old/final exact system preimage chain mismatch')
 out={};proof={}
 if mode=='clone-old-all':
  for rel,meta,chunk in groups:
   b=out.get(rel,(config/rel).read_bytes());h.require(h.sha(b)==meta['before_sha256'],'explicit clone-old config preimage mismatch '+rel)
   b=v.apply_delta(b,chunk);h.require(h.sha(b)==meta['after_sha256'],'exact clone config postimage mismatch '+rel);out[rel]=b
  for rel,b in out.items():proof[rel]={'live_before':first[rel],'clone_after':last[rel]}
 else:
  for rel,expected in last.items():
   h.require(h.hashfile(config/rel)==expected,'explicit final-config mode requires exact root paired config '+rel)
   proof[rel]={'live_before':expected,'clone_after':expected}
 xml=out.get('ui/inventory_new_16.xml',(config/'ui/inventory_new_16.xml').read_bytes())
 h.require(b'<bag_static x="131" y="240"' in xml and b'<dragdrop_bag x="22" y="34" width="237" height="440"'in xml and b'cell_width="32"'in xml and b'cell_height="42"'in xml,'exact final clone legacy bag geometry changed')
 return out,proof

def future_stage(h,repo,dev,a):
 h.require(all((a.bin,a.stage_report,a.verified_report,a.stage_sha,a.verified_sha,a.build_patch)),'explicit root verified Wave15 parameters needed')
 slot=load('slot14_stage',repo/'pending-candidates/legacy-shotgun-slot14/slot14_wave15_runtime_fixture.py')
 stage=slot.verify_stage(dev,a);post=native_and_lua_postimages(h,repo,dev)
 return stage,post
def foreground_guard(h,dev,bin,pid):
 # Read-only foreground inspection. No input, no focus change and no bypass.
 u=ctypes.WinDLL('user32',use_last_error=True);k=ctypes.WinDLL('kernel32',use_last_error=True)
 u.GetForegroundWindow.restype=ctypes.c_void_p;u.GetWindowThreadProcessId.argtypes=[ctypes.c_void_p,ctypes.POINTER(ctypes.c_ulong)]
 win=u.GetForegroundWindow();got=ctypes.c_ulong();u.GetWindowThreadProcessId(win,ctypes.byref(got));h.require(win and got.value==pid,'different foreground window; do not input')
 k.OpenProcess.argtypes=[ctypes.c_ulong,ctypes.c_int,ctypes.c_ulong];k.OpenProcess.restype=ctypes.c_void_p;k.QueryFullProcessImageNameW.argtypes=[ctypes.c_void_p,ctypes.c_ulong,ctypes.c_wchar_p,ctypes.POINTER(ctypes.c_ulong)];k.CloseHandle.argtypes=[ctypes.c_void_p]
 handle=k.OpenProcess(0x1000,0,pid);h.require(handle,'cannot verify exact controlled process identity')
 try:
  buf=ctypes.create_unicode_buffer(32768);size=ctypes.c_ulong(len(buf));h.require(k.QueryFullProcessImageNameW(handle,0,buf,ctypes.byref(size))!=0,'cannot confirm foreground engine file')
  h.require(Path(buf.value).resolve()==(dev/bin/'xrEngine.exe').resolve(),'different foreground process binary')
 finally:k.CloseHandle(handle)

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--repo',type=Path,required=True);ap.add_argument('--game-root',type=Path,required=True);ap.add_argument('--tag',required=True)
 for name in ('bin','stage-report','verified-report','stage-sha','verified-sha','build-patch'):ap.add_argument('--'+name)
 ap.add_argument('--pair-mode',choices=PAIR_MODES);ap.add_argument('--pid',type=int);ap.add_argument('--trial',choices=['denial','success']);ap.add_argument('--screenshot');ap.add_argument('--review-sha');ap.add_argument('--source-x',type=float);ap.add_argument('--source-y',type=float);ap.add_argument('--target-x',type=float);ap.add_argument('--target-y',type=float)
 g=ap.add_mutually_exclusive_group(required=True);g.add_argument('--plan',action='store_true');g.add_argument('--verify-stage',action='store_true');g.add_argument('--prepare',action='store_true');g.add_argument('--gate',action='store_true');a=ap.parse_args()
 repo=a.repo.resolve(strict=True);dev=a.game_root.resolve(strict=True);h=load('helper',repo/'tests/timer_pending_isolated/timer_pending_runtime_fixture_v2.py')
 h.require(ROOT.is_relative_to(repo/'pending-candidates')and dev.name.lower().endswith(' dev')and re.fullmatch(r'repair[a-z0-9_]{1,18}',a.tag),'unsafe fixture root/tag')
 x=aliases(h,dev,a.tag)
 if a.gate:
  m=readj(x['app']/'op22_grid_manifest.json');h.require(m['pair_mode'] in PAIR_MODES and (not a.pair_mode or a.pair_mode==m['pair_mode']),'actual explicit pairing mode mismatch');h.require(a.pid and a.trial and a.screenshot and a.review_sha and m['tag']==a.tag and m['bin']==a.bin,'identify exact authorized active fixture and reviewed screenshot')
  foreground_guard(h,dev,m['bin'],a.pid)
  probe=x['app']/('op22_outfit_repair_'+a.tag+'.probe');lines=probe.read_text(encoding='ascii').splitlines()
  h.require(lines and lines[-1].startswith('WAIT_VISUAL_GATE phase='+a.trial+' ')and not any(z.startswith('INCONCLUSIVE')for z in lines),'actual current original trial not waiting gate')
  wanted='DENIAL_BEFORE'if a.trial=='denial'else'SUCCESS_BEFORE'
  cap=[(phase,int(t),int(frame))for phase,t,frame,u in re.findall(r'CAPTURE_REQUEST phase=(\w+) epoch=(\d+) frame=(\d+) tag=(\w+)','\n'.join(lines))if u==a.tag]
  h.require(cap[-1][0]==wanted,'current capture not expected fixture phase')
  shots=sorted((f for f in (x['app']/'screenshots').iterdir()if f.is_file()and f.suffix.lower()=='.png'),key=lambda f:(f.stat().st_ctime_ns,f.name));shot=(x['app']/'screenshots'/a.screenshot).resolve(strict=True)
  h.require(shot.parent==(x['app']/'screenshots').resolve()and shots[-1]==shot and len(shots)==len(cap)and h.hashfile(shot)==a.review_sha and cap[-1][1]-1<=shot.stat().st_ctime_ns/1e9<=cap[-1][1]+11,'reviewed native screenshot identity/order not exact')
  capture=load('capture',repo/'pending-candidates/wave9-native-hud/collect-native-hud-captures.py');h.require(capture.image_dimensions(shot.read_bytes(),'.png')==(1920,1200),'wrong actual native render dimensions')
  sx,sy,tx,ty=a.source_x,a.source_y,a.target_x,a.target_y
  h.require(all(isinstance(v,float)and math.isfinite(v)for v in (sx,sy,tx,ty))and 158<sx<385 and 158<tx<385 and 280<sy<708 and 280<ty<708 and abs(sx-tx)+abs(sy-ty)>24,'gate coordinates outside exact actual bag')
  path=x['app']/('repair_gate_'+a.tag+'_'+a.trial+'.txt');h.require(not path.exists(),'gate already supplied; one shot only')
  h.require(probe.read_text(encoding='ascii').splitlines()[-1]==lines[-1],'native fixture changed since reviewed gate')
  foreground_guard(h,dev,m['bin'],a.pid)
  with path.open('xb')as f:f.write(f'{a.tag} {a.trial} {sx:.3f} {sy:.3f} {tx:.3f} {ty:.3f} {a.review_sha}\n'.encode('ascii'))
  print('Verified actual foreground PID and native reviewed image; one-shot identity gate written. NO physical mouse input issued.');return
 h.require(a.pair_mode in PAIR_MODES,'explicit --pair-mode required: clone-old-all, clone-repair-only, live-final')
 source,proof=common(h,repo,dev);pair=paired(h,repo,dev,a.plan,a.pair_mode);config_bytes,config_proof=config_pair(h,repo,dev,a.pair_mode);native_pair=native_and_lua_postimages(h,repo,dev)
 src=dev/'gamedata/scripts';cfg=dev/'gamedata/configs'
 stage=None;post=native_pair
 if a.plan:
  # Wave14 DLL used purely as compiler for exact paired candidate + observer.
  dll=dev/'bin_ixray_wave14/lua51.dll';h.require(h.hashfile(dll)=='09fd13282c381f5b9afae3debb986474656d466006c80591e9da251f0ddcc47c','current verified Lua compiler changed')
 else:
  stage,post=future_stage(h,repo,dev,a);dll=dev/a.bin/'lua51.dll'
 payload=payloads(h,dev,pair,a.tag,x,dll)
 h.require(not any(x[k].exists()for k in ('app','scripts','config','fs'))and not(src/'op22_outfit_repair_probe.script').exists(),'fresh isolated aliases required')
 raw=(cfg/'op22_params.ltx').read_bytes();rx=rb'(?m)^([ \t]*pause_on_load[ \t]*=[ \t]*)on([ \t]*\r?$)';h.require(len(re.findall(rx,raw))==1,'one exact original load-pause toggle required');changed=re.sub(rx,rb'\g<1>off\g<2>',raw,count=1)
 fsdata=h.cfg_bytes((dev/'fsgame.ltx').read_bytes(),x['appname'],x['scriptname']);lines=[];n=0
 for line in fsdata.splitlines(True):
  if line.startswith(b'$game_config$'):
   h.require(line.count(b'$game_data$')==1 and line.count(b'configs\\')==1,'ambiguous config FS alias')
   line=line.replace(b'$game_data$',b'$fs_root$').replace(b'configs\\',x['configname'].encode()+b'\\');n+=1
  lines.append(line)
 h.require(n==1,'missing unique config alias');fsdata=b''.join(lines)
 m={'tag':a.tag,'bin':a.bin if stage else 'UNBUILT_WAVE15_PLAN_ONLY','appdata':x['appname'],'scripts':x['scriptname'],'config_clone_alias':x['configname'],'fsgame':x['cfgname'],'config_sha':h.sha(fsdata),'seed_name':x['seedname'],'seed_sha':HEALED_SHA,'seed_size':2150016,'seed_proof_sha':HEALED_PROOF,'native_repair_patch_sha':NATIVE_PATCH,'paired_repair_lua_sha':pair[2]['after_sha256'],'pair_mode':a.pair_mode,'exact_config_pair':config_proof,'stage_paired_postimages':native_pair,'config_param_before_sha':h.sha(raw),'config_param_after_sha':h.sha(changed),'payloads':{k:{'before':h.hashfile(src/k)if(src/k).exists()else None,'after':h.sha(b)}for k,b in payload.items()},'native_lua_compiler_sha':h.hashfile(dll),'sample_config_sha':{'outfit':OUTFIT,'items':ITEMS,'original_sound':SOUND},'scope':'Actual original nonweapon outfit repair physical drag with real held state only; no synthetic drag/direct callback. Gate verifies native ID and actual foreground PID. Real physical input via separately approved native UI only.'}
 if a.plan or a.verify_stage:
  if a.verify_stage:m['build']=stage
  print(json.dumps(m,indent=2));print('EXACT ROOT WAVE15 STAGE AND PAIRED REPLAY DRY PASS; actual staged Lua DLL syntax, no game/input/live writes.' if a.verify_stage else 'PLAN PASS native Lua DLL syntax, exact repair replay; no game/input/live writes.');return
 h.no_engine();h.require_plain_tree(src);h.require_plain_tree(cfg)
 m.update({'game_root':str(dev),'seed_source':str(source),'seed_proof':{'proof_path':str(proof),'proof_sha256':HEALED_PROOF},'engine_sha':stage['files']['xrEngine.exe'],'game_sha':stage['files']['xrGame.dll'],'lua_sha':stage['files']['lua51.dll'],'build':stage,'stage_paired_postimages':post})
 live=h.tree_hash(src);m['live_scripts_sha']=live;shutil.copytree(src,x['scripts'])
 for k,b in payload.items():
  f=(x['scripts']/k).resolve();h.require(f.is_relative_to(x['scripts']),'isolated write escaped');f.write_bytes(b);h.require(f.read_bytes()==b,'isolated payload mismatch')
 h.require(h.tree_hash(x['scripts'],tuple(payload))==h.tree_hash(src,tuple(payload))and h.tree_hash(src)==live,'other cloned/live scripts changed');m['clone_scripts_sha']=h.tree_hash(x['scripts'])
 livec=h.tree_hash(cfg);shutil.copytree(cfg,x['config']);h.require(h.tree_hash(x['config'])==livec,'config clone differs')
 for rel,b in config_bytes.items():
  dst=(x['config']/rel).resolve();h.require(dst.is_relative_to(x['config'])and dst.parent.is_dir(),'paired config write escaped clone');dst.write_bytes(b);h.require(h.hashfile(dst)==config_proof[rel]['clone_after'],'actual isolated paired config postimage mismatch '+rel)
 (x['config']/'op22_params.ltx').write_bytes(changed)
 for rel,expected in config_proof.items():h.require(h.hashfile(cfg/rel)==expected['live_before']and h.hashfile(x['config']/rel)==expected['clone_after'],'exact actual root live/clone config mismatch '+rel)
 exceptions=('op22_params.ltx',*config_bytes)
 h.require(h.tree_hash(x['config'],exceptions)==h.tree_hash(cfg,exceptions)and h.tree_hash(cfg)==livec,'other cloned/live configs changed');m['config_live_tree_sha']=livec;m['config_clone_tree_sha']=h.tree_hash(x['config'])
 app=x['app'];app.mkdir();[(app/k).mkdir()for k in ('logs','screenshots','savedgames')]
 template=(dev/'_appdata_ixray_').resolve(strict=True);h.require(template.is_relative_to(dev),'profile outside DEV');h.require_plain_tree(template/'settings');shutil.copytree(template/'settings',app/'settings')
 for name in ('user.ltx','ixr_options.ixr'):
  f=(template/name).resolve(strict=True);h.require(f.is_relative_to(template),'profile file outside DEV');shutil.copy2(f,app/name)
 seedcopy=app/'savedgames'/(x['seedname']+'.scop');shutil.copy2(source,seedcopy);h.require(h.hashfile(seedcopy)==h.hashfile(source)==HEALED_SHA,'immutable seed copy mismatch')
 x['fs'].write_bytes(fsdata);h.require(h.hashfile(x['fs'])==m['config_sha'],'fsgame mismatch')
 (app/'op22_grid_manifest.json').write_text(json.dumps(m,indent=2,ensure_ascii=True),encoding='utf-8')
 print('PREPARED exact isolated scripts/config/profile/seed only; no game or input.')
if __name__=='__main__':main()


