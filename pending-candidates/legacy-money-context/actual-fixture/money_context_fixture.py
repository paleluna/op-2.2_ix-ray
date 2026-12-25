#!/usr/bin/env python3
"""Exact disposable native money context fixture. Plan/prepare/check only, no game launch or live writes."""
from pathlib import Path
import argparse, importlib.util, json, re, shutil
ROOT=Path(__file__).resolve().parent
CAND=ROOT.parent
HEALED_SHA='5f0bb4dee73b1983a7db15bf998aa2f181200be44c989951dc44e064082f81e2'
HEALED_SIZE=2150016
PROOF_SHA='a8250de2676c42843e0efffcc83f3597b24720cdcf0ee902edbd647c6c7b5f8e'
BASE_SHA='e0eb03872fe4f7b68c698bffb47e37078323078d627719b3af87ee634e79c2c0'
HEALED_DIR='.local/agent-staging/actor-events/wave14-heal15'
REPORT='docs/RUNTIME_TEST_93_WAVE14_LEGACY_HUD_CONDITION_NATIVE_HEAL_QUICKSAVE_PASS.json'
REPORT_SHA='d11421a8386264033838afced507ff8e03570353692e774297460ea96df294df'
CAND_SHA='1d5a8fd473f8d9d57ce924377631985ab69b03193359590dcd33423218f63acd'
MANIFEST_SHA='05a02d50201ec25d32616f475766aa5f8d4a859f1cc9be2e5a148eafd0bfa858'
BIN='bin_ixray_wave14'
BIN_SHA={'xrEngine.exe':'cac182da501ede56bbbcc464fdde1241b9e2f320819699baf71f248da4e04b52','xrGame.dll':'5e774e941ab49687635189aa1c530ee571e90bf5d0e410c70cb8929d03590c25','lua51.dll':'09fd13282c381f5b9afae3debb986474656d466006c80591e9da251f0ddcc47c'}
EXACT_CONFIG={'system.ltx':'520aa45f9d1115f4077950630dc87e2d0fbb98859dfaa3a7aaaa0e2203f76ef6','ui/inventory_new_16.xml':'e070d64a2971b88698598b1c5f560d807daa0c30e509d812592d291eb62da402','ui/inventory_new.xml':'01f86ee0861dcac8085f7706ccbd36852b6a51cbec3cf07452b400be14bb6ab2','misc/items.ltx':'4151dace6568a89e93018e1be7141aa1d2278d67afaE72617882829e0f4b32c4'.lower(),'ui/textures_descr/op22_charger_atlas.xml':'893b80377c05d2da1edf317d9b5c5316d30f218910bc81f32becaad91158e0e2','ui/textures_descr/op22_charger_background.xml':'535a3de6ef76aa2bd22bf32a7678a598dcba33eaa886449ab5ee567c04916c11'}
EXACT_SCRIPT={'binders/bind_actor.script':'35899bb363462622fca8607acc449306bedd4a14bbddcf7d35483cbf29310c49','m_netpk.script':'ed00c47735ec6d62f46c8b513766305cfd4183c0f229bab5114585c53107aab8','callbacks/callback_ui.script':'ac8a12e801966b5534a0c60b961410141295b55f6c7823c1a18870f92360aa8c'}
PHASES=['INVENTORY_BEFORE','SINGLE_CONTEXT','ALL_CONTEXT','INVENTORY_AFTER']
MARKERS=['SEED_POSTQUEST_CONFIRMED','BASELINE','NATIVE_INVENTORY_KEY_OPEN','ACTUAL_NATIVE_INVENTORY_RECEIVER','SINGLE_PASS','CANCEL_PASS','ALL_PASS','NATIVE_INVENTORY_KEY_CLOSE','FINAL_POSITION_DELTA','MONEY_CONTEXT_ACTUAL_PASS']

def load(name,path):
 s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def replace(h,b,old,new):
 nl=b'\r\n' if b'\r\n' in b else b'\n'
 old=old.replace(b'\n',nl);new=new.replace(b'\n',nl)
 h.require(b.count(old)==1,'fixture insertion exact anchor mismatch '+repr(old))
 return b.replace(old,new,1)
def payloads(h,repo,src,tag,appname,scriptname,configname,dll):
 mf=CAND/'GAMEDATA_LEGACY_MONEY_CONTEXT.json';patch=CAND/'op22-gamedata-legacy-money-context.patch'
 h.require(h.hashfile(mf)==MANIFEST_SHA and h.hashfile(patch)==CAND_SHA,'exact money candidate changed')
 m=json.loads(mf.read_text(encoding='utf-8'));meta=m['files'][0]
 rel='actor_menu.script';b=(src/rel).read_bytes();h.require(h.sha(b)==meta['before_sha256'],'live actor_menu preimage changed')
 v=load('delta',repo/'tools/verify_native_patch_chain.py')
 b=v.apply_delta(b,re.split(rb'(?m)^--- a/',patch.read_bytes())[1]);h.require(h.sha(b)==meta['after_sha256'],'exact candidate replay mismatch')
 h.compile_only(b,dll)
 # Diagnostic observations only: observe exact native callbacks (not called by fixture).
 # Click observer uses primitives before original existing signal and queued release.
 b=replace(h,b,b'\tmoney_fill(prop_box,wanted,epoch)\nend',b'\tmoney_fill(prop_box,wanted,epoch)\n\top22_money_context_probe.observe_fill(prop_box,item,menu_mode,money_box_context)\nend')
 b=replace(h,b,b'\tlocal tag=selected_item:GetTAG()\n\tSendScriptCallback',b'\tlocal tag=selected_item:GetTAG()\n\top22_money_context_probe.observe_click(item:id(),item:section(),menu_mode,tag)\n\tSendScriptCallback')
 out={rel:b}
 rel='binders/bind_actor.script';b=(src/rel).read_bytes()
 out[rel]=replace(h,b,b'function actor_binder:update250(delta)\n\tTimer:update()\nend',b'function actor_binder:update250(delta)\n\tTimer:update()\n\top22_money_context_probe.tick(self.object)\nend')
 t=(ROOT/'op22_money_context_probe.script').read_bytes()
 for k,value in {'TAG':tag,'APP':appname,'SCRIPTS':scriptname,'CONFIG':configname}.items():
  token=('@@'+k+'@@').encode();h.require(t.count(token)==1,'fixture token mismatch');t=t.replace(token,value.encode())
 h.require(b'@@' not in t,'unresolved probe placeholder');out['op22_money_context_probe.script']=t
 for rel,b in out.items():h.compile_only(b,dll)
 return out,meta

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--repo',type=Path,required=True);ap.add_argument('--game-root',type=Path,required=True);ap.add_argument('--tag',required=True)
 g=ap.add_mutually_exclusive_group(required=True);g.add_argument('--plan',action='store_true');g.add_argument('--prepare',action='store_true');g.add_argument('--check',action='store_true');a=ap.parse_args()
 repo=a.repo.resolve(strict=True);dev=a.game_root.resolve(strict=True);h=load('fixture_helper',repo/'tests/timer_pending_isolated/timer_pending_runtime_fixture_v2.py')
 h.require(ROOT.is_relative_to(repo/'pending-candidates') and dev.name.lower().endswith(' dev') and re.fullmatch(r'money[a-z0-9_]{1,19}',a.tag),'unsafe fixture root or tag')
 appname='_appdata_ixray_grid_'+a.tag;scriptname='_op22_grid_scripts_'+a.tag;cfgname='fsgame_grid_'+a.tag+'.ltx';configname='_op22_grid_configs_'+a.tag;seedname='op22_grid_'+a.tag+'_seed'
 app=h.target(dev,appname);clone=h.target(dev,scriptname);cfg=h.target(dev,cfgname);config_clone=h.target(dev,configname)
 src=(dev/'gamedata/scripts').resolve(strict=True);conf=(dev/'gamedata/configs').resolve(strict=True)
 h.require(src.is_relative_to(dev) and conf.is_relative_to(dev),'live source outside DEV')
 h.require(h.hashfile(repo/REPORT)==REPORT_SHA,'original real healed seed report changed')
 sd=(repo/HEALED_DIR).resolve(strict=True);proof=sd/'checkpoint_proof.json';seed=sd/'healthy_firstquest.scop'
 h.require(sd.is_relative_to(repo) and not sd.is_relative_to(dev) and h.hashfile(proof)==PROOF_SHA and h.hashfile(seed)==HEALED_SHA and seed.stat().st_size==HEALED_SIZE,'exact healed seed changed')
 p=json.loads(proof.read_text(encoding='utf-8'))
 h.require(p['checkpoint_sha256']==HEALED_SHA and p['source_save_sha']==BASE_SHA and p['raw_saved']['actor_owned']=={'1':'device_torch','2':'device_pda','39450':'wpn_pm'} and .35<p['raw_saved']['health']<.45 and p['native_condition_spawn']['after_disable']==0 and p['native_condition_spawn']['god']==0 and p['raw_medkit_id_absent']==39451,'healed provenance mismatches')
 for k,v in EXACT_SCRIPT.items():h.require(h.hashfile(src/k)==v,'paired script changed '+k)
 for k,v in EXACT_CONFIG.items():h.require(h.hashfile(conf/k)==v,'paired config/layout changed '+k)
 h.require(not (conf/'ui/actor_menu.xml').exists() and not (conf/'ui/actor_menu_16.xml').exists(),'properties box active layout changed')
 for k,v in BIN_SHA.items():h.require(h.hashfile(dev/BIN/k)==v,'verified native binary changed '+k)
 payload,meta=payloads(h,repo,src,a.tag,appname,scriptname,configname,dev/BIN/'lua51.dll')
 raw=(conf/'op22_params.ltx').read_bytes();rx=rb'(?m)^([ \t]*pause_on_load[ \t]*=[ \t]*)on([ \t]*\r?$)';h.require(len(re.findall(rx,raw))==1,'one actual pause_on_load=on required');changed=re.sub(rx,rb'\g<1>off\g<2>',raw,count=1)
 cfgb=h.cfg_bytes((dev/'fsgame.ltx').read_bytes(),appname,scriptname)
 lines=[];n=0
 for line in cfgb.splitlines(True):
  if line.startswith(b'$game_config$'):
   h.require(line.count(b'$game_data$')==1 and line.count(b'configs\\')==1,'unexpected config alias')
   line=line.replace(b'$game_data$',b'$fs_root$').replace(b'configs\\',configname.encode()+b'\\');n+=1
  lines.append(line)
 h.require(n==1,'ambiguous config FS alias');cfgb=b''.join(lines)
 m={'tag':a.tag,'game_root':str(dev),'bin':BIN,'appdata':appname,'scripts':scriptname,'fsgame':cfgname,'config_sha':h.sha(cfgb),'config_clone_alias':configname,'seed_name':seedname,'seed_source':str(seed),'seed_sha':HEALED_SHA,'seed_size':HEALED_SIZE,'seed_proof':{'proof_path':str(proof),'proof_sha256':PROOF_SHA},'engine_sha':BIN_SHA['xrEngine.exe'],'game_sha':BIN_SHA['xrGame.dll'],'lua_sha':BIN_SHA['lua51.dll'],'production_candidate_sha':meta['after_sha256'],'config_param_before_sha':h.sha(raw),'config_param_after_sha':h.sha(changed),'payloads':{k:{'before':h.hashfile(src/k) if (src/k).exists() else None,'after':h.sha(b)} for k,b in payload.items()}}
 if a.check:
  mm=json.loads((app/'op22_grid_manifest.json').read_text(encoding='utf-8'));h.require(all(mm[k]==v for k,v in m.items()),'actual manifest/preimage mismatch')
  h.require(h.tree_hash(src)==mm['live_scripts_sha'] and h.tree_hash(clone)==mm['clone_scripts_sha'] and h.tree_hash(conf)==mm['config_live_tree_sha'] and h.tree_hash(config_clone)==mm['config_clone_tree_sha'] and h.hashfile(cfg)==m['config_sha'],'live/clone mutated')
  for k,b in payload.items():h.require((clone/k).read_bytes()==b,'actual candidate payload mismatch '+k)
  h.require((config_clone/'op22_params.ltx').read_bytes()==changed,'actual pause clone mismatch')
  seedcopy=app/'savedgames'/(seedname+'.scop');h.require(set(x.name for x in (app/'savedgames').iterdir())=={seedname+'.scop'} and h.hashfile(seedcopy)==h.hashfile(seed)==HEALED_SHA,'unexpected new or changed actual save')
  run=json.loads((app/'op22_grid_run.json').read_text(encoding='utf-8-sig'));h.require(run['reason']=='probe_pass_request' and run['exit_code']==0 and run['engine_sha'].lower()==m['engine_sha'] and run['game_sha'].lower()==m['game_sha'],'controlled native process not clean PASS')
  probe=app/('op22_money_context_'+a.tag+'.probe');report=probe.read_text(encoding='ascii');h.require('INCONCLUSIVE' not in report,'fixture inconclusive')
  pos=-1;lines=report.splitlines()
  for marker in MARKERS:
   pos=next((i for i in range(pos+1,len(lines)) if lines[i].startswith(marker)),None);h.require(pos is not None,'missing/out-of-order proof '+marker)
  h.require(report.count('MONEY_CONTEXT_ACTUAL_PASS')==1,'unexpected terminal count')
  spawn=re.findall(r'^DISPOSABLE_PACK id=(\d+) section=(\w+)$',report,re.M);h.require([s for _,s in spawn]==['money_loot']*3+['money_usa'] and len(set(i for i,_ in spawn))==4,'original disposable pack IDs mismatch');loot=set(i for i,s in spawn if s=='money_loot');other=spawn[-1][0]
  base=re.search(r'^BASELINE wallet=(\d+) loot_count=3 other_id=(\d+)$',report,re.M);single=re.search(r'^SINGLE_PASS wallet=(\d+) delta=(\d+) gone=(\d+) remain=([0-9,]+) other_id=(\d+)$',report,re.M);cancel=re.search(r'^CANCEL_PASS wallet=(\d+) loot_count=2 other_id=(\d+)$',report,re.M);allp=re.search(r'^ALL_PASS wallet=(\d+) delta=(\d+) all_gone=([0-9,]+) other_id=(\d+)$',report,re.M)
  h.require(base and single and cancel and allp and 100<=int(single[2])<=400 and 200<=int(allp[2])<=800 and int(single[1])-int(base[1])==int(single[2]) and int(allp[1])-int(cancel[1])==int(allp[2]) and single[1]==cancel[1] and single[3] in loot and set(single[4].split(','))==loot-{single[3]} and set(allp[3].split(','))==loot and (base[2],single[5],cancel[2],allp[4])==(other,)*4,'native original payout or exact ownership mismatch')
  clicks=re.findall(r'^ACTUAL_NATIVE_CLICK id=(\d+) section=money_loot mode=1 tag=(\d+) action=(single|all)$',report,re.M);focus=re.findall(r'^NATIVE_ROW_FOCUS action=(single|all) tag=(\d+) frame=(\d+)$',report,re.M)
  fills=re.findall(r'^ACTUAL_NATIVE_FILL id=(\d+) section=money_loot mode=1 tags=([0-9,]+) single=(\d+) all=(\d+) drop_count=(\d+) eat_count=0 intention=(single|cancel|all)$',report,re.M)
  h.require(len(clicks)==2 and len(focus)==2 and len(fills)==3 and [x[5] for x in fills]==['single','cancel','all'] and [x[2] for x in clicks]==['single','all'] and clicks[0][0]==single[3] and clicks[1][0] in loot-{single[3]} and [(a,t) for _,t,a in clicks]==[(a,t) for a,t,_ in focus] and all(x[1].split(',')[:2]==[x[2],x[3]] and x[2]!=x[3] and int(x[4])>=1 for x in fills) and len({t for x in fills for t in (x[2],x[3])})==6 and clicks[0][:2]==(fills[0][0],fills[0][2]) and clicks[1][:2]==(fills[2][0],fills[2][3]),'actual assigned tags or native fill/click/row focus mismatch')
  samples=re.findall(r'^ACTOR_SAMPLE label=(\w+) hp=([0-9.]+) radiation=([-0-9.]+) bleeding=([-0-9.]+) wallet=(\d+)$',report,re.M);h.require(len(samples)==2 and samples[0][0]=='healed_seed' and float(samples[0][1])>=.35 and samples[1][0]=='final' and float(samples[1][1])>.25,'actual health safety evidence missing')
  keys=re.findall(r'^NATIVE_INVENTORY_KEY_(OPEN|CLOSE) dik=(\d+)$',report,re.M);h.require(len(keys)==2 and keys[0][0]=='OPEN' and keys[1][0]=='CLOSE' and keys[0][1]==keys[1][1],'native inventory open/close binding mismatch')
  logs=list((app/'logs').glob('*.log'));h.require(len(logs)==1,'expected one native log');log=logs[0];data=log.read_text(encoding='cp1251',errors='replace')
  h.require('* Creating new game' not in data and '* Game '+seedname+' is successfully loaded' in data,'not exact saved IX postquest load')
  for pattern in [r'^FATAL ERROR\s*$',r'\[LUA\] Error:',r'!!!DLTX ERROR',r'Cannot register class',r'OP22 missing callback:']:
   h.require(not re.search(pattern,data,re.M),'actual engine error: '+pattern)
  cap=load('capture',repo/'pending-candidates/wave9-native-hud/collect-native-hud-captures.py')
  rows=[(n,int(t),int(f),u) for n,t,f,u in re.findall(r'CAPTURE_REQUEST phase=(\w+) epoch=(\d+) frame=(\d+) tag=(\w+)',report)]
  shots=sorted((f for f in (app/'screenshots').iterdir() if f.is_file() and f.name.startswith('ss_') and f.suffix.lower() in ('.png','.jpg','.tga')),key=lambda f:(f.stat().st_ctime_ns,f.name))
  h.require([n for n,*_ in rows]==PHASES and all(u==a.tag for *_,u in rows) and all(x[1]<=y[1] and x[2]<y[2] for x,y in zip(rows,rows[1:])) and len(shots)==len(PHASES) and all(x.stat().st_ctime_ns<y.stat().st_ctime_ns and x.stat().st_mtime_ns<=y.stat().st_mtime_ns for x,y in zip(shots,shots[1:])) and all(f.stem.endswith('_'+str(i)) for i,f in enumerate(shots,1)),'native capture order')
  entries=[]
  for (phase,t,f,u),shot in zip(rows,shots):
   b=shot.read_bytes();s=shot.stat();dims=cap.image_dimensions(b,shot.suffix.lower());h.require(t-1<=s.st_ctime_ns/1e9<=t+11 and dims==(1920,1200),'actual native capture timing/dimensions mismatch');entries.append({'phase':phase,'file':shot.name,'sha256':h.sha(b),'bytes':len(b),'dimensions':dims,'request_epoch':t,'frame':f,'creation_ns':s.st_ctime_ns})
  out={'result':'ACTUAL_NATIVE_MONEY_CONTEXT_PASS_VISUAL_INSPECTION_REQUIRED','probe_sha':h.hashfile(probe),'log_sha':h.hashfile(log),'engine_sha':m['engine_sha'],'game_sha':m['game_sha'],'immutable_ix_seed_sha':HEALED_SHA,'candidate_actor_menu_sha':m['production_candidate_sha'],'spawn_loot_ids':sorted(loot),'foreign_currency_id':other,'actual_single_delta':int(single[2]),'actual_all_delta':int(allp[2]),'baseline_wallet':int(base[1]),'after_single_wallet':int(single[1]),'after_all_wallet':int(allp[1]),'single_id':single[3],'actual_box_dynamic_tags':[{ 'intention':x[5],'id':x[0],'single':x[2],'all':x[3]} for x in fills],'condition_samples':samples,'screenshots':entries,'scope':'Actual native physical legacy inventory context single, cancel, all for disposable same-section packs; authoritative CSE+client absence and unrelated currency preserved. No new save, wallet or health setter, campaign progression, or general callback parity claim.'}
  (app/'op22_grid_evidence.json').write_text(json.dumps(out,indent=2),encoding='utf-8');print(json.dumps(out,indent=2));return
 h.require(not any(x.exists() for x in (app,clone,cfg,config_clone)),'fresh aliases required')
 h.require(not (src/'op22_money_context_probe.script').exists(),'live probe contamination')
 if a.plan:
  portable={k:v for k,v in m.items() if k not in ('game_root','seed_source','seed_proof')};portable['seed_proof_sha']=PROOF_SHA;print(json.dumps(portable,indent=2));print('PLAN PASS: actual native Lua DLL candidate + probe syntax verified, no writes or engine launch.');return
 h.no_engine();h.require_plain_tree(src);h.require_plain_tree(conf)
 template=(dev/'_appdata_ixray_').resolve(strict=True);h.require(template.is_relative_to(dev),'live profile outside DEV');h.require_plain_tree(template/'settings')
 live=h.tree_hash(src);m['live_scripts_sha']=live;shutil.copytree(src,clone)
 for k,b in payload.items():
  dst=(clone/k).resolve();h.require(dst.is_relative_to(clone),'isolated write escaped');dst.write_bytes(b);h.require(dst.read_bytes()==b,'payload write mismatch')
 h.require(h.tree_hash(clone,tuple(payload))==h.tree_hash(src,tuple(payload)) and h.tree_hash(src)==live,'other cloned/live scripts changed');m['clone_scripts_sha']=h.tree_hash(clone)
 app.mkdir();[(app/k).mkdir() for k in ('logs','screenshots','savedgames')];shutil.copytree(template/'settings',app/'settings')
 for name in ('user.ltx','ixr_options.ixr'):
  f=(template/name).resolve(strict=True);h.require(f.is_relative_to(template),'profile file outside DEV');shutil.copy2(f,app/name)
 seedcopy=app/'savedgames'/(seedname+'.scop');shutil.copy2(seed,seedcopy);h.require(h.hashfile(seedcopy)==h.hashfile(seed)==HEALED_SHA,'immutable seed copy mismatch')
 config_live=h.tree_hash(conf);shutil.copytree(conf,config_clone);h.require(h.tree_hash(config_clone)==config_live,'config clone mismatch');(config_clone/'op22_params.ltx').write_bytes(changed)
 h.require(h.tree_hash(config_clone,('op22_params.ltx',))==h.tree_hash(conf,('op22_params.ltx',)) and h.tree_hash(conf)==config_live,'other cloned/live configs changed')
 m['config_live_tree_sha']=config_live;m['config_clone_tree_sha']=h.tree_hash(config_clone);cfg.write_bytes(cfgb);h.require(h.hashfile(cfg)==m['config_sha'],'isolated fsgame mismatch')
 (app/'op22_grid_manifest.json').write_text(json.dumps(m,indent=2),encoding='utf-8');print(json.dumps(m,indent=2,ensure_ascii=True));print('PREPARED fresh isolated clone/profile/config and exact IX seed; no live changes or engine launch.')
if __name__=='__main__':main()

