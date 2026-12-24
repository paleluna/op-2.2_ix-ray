#!/usr/bin/env python3
"""Wave14 actual PDA lifecycle fixture; isolated source clone only, plan/dry-check default. No game launch."""
from pathlib import Path
import argparse, importlib.util, json, re, shutil
ROOT=Path(__file__).resolve().parent
PDA_SHA='7e7a8a1d4d44f86de342797e057c39576527615afcf1176faa5280c59740cb1d'
ACTOR_SHA='35899bb363462622fca8607acc449306bedd4a14bbddcf7d35483cbf29310c49'
SCHEMAS={'v137':'ed00c47735ec6d62f46c8b513766305cfd4183c0f229bab5114585c53107aab8','disabled-bones-false-only':'81d29909fbecdc6cabee0b20006425def4c6f7bbe6e2e3dfb957a5d9aa016a3a'}
HEAL_SHA='5f0bb4dee73b1983a7db15bf998aa2f181200be44c989951dc44e064082f81e2';HEAL_SIZE=2150016;HEAL_PROOF='a8250de2676c42843e0efffcc83f3597b24720cdcf0ee902edbd647c6c7b5f8e';HEAL_REPORT='d11421a8386264033838afced507ff8e03570353692e774297460ea96df294df'
MODULES=('xrEngine.exe','xrGame.dll','xrUI.dll','xrEngineCore.dll','lua51.dll')
PHASES={'normal':['HUD_BASELINE','NORMAL_1','HUD_AFTER_1','NORMAL_2','HUD_AFTER_2'],'broken':['HUD_BASELINE','NORMAL_1','HUD_AFTER_1','BROKEN','HUD_AFTER_2','NORMAL_3','HUD_AFTER_3']}
def load(n,p):
 s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def patch(h,b,a,z):
 nl=b'\r\n' if b'\r\n' in b else b'\n';a=a.replace(b'\n',nl);z=z.replace(b'\n',nl);h.require(b.count(a)==1,'exact injection anchor mismatch '+repr(a));return b.replace(a,z,1)
def main():
 p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--game-root',type=Path,required=True);p.add_argument('--tag',required=True);p.add_argument('--schema',choices=SCHEMAS,required=True);p.add_argument('--case',choices=PHASES,default='normal');p.add_argument('--broken-rect-candidate',action='store_true',help='exact isolated 7d67 preimage candidate only; live remains 7e7a');g=p.add_mutually_exclusive_group(required=True);g.add_argument('--plan',action='store_true');g.add_argument('--prepare',action='store_true');g.add_argument('--check',action='store_true');a=p.parse_args()
 repo=a.repo.resolve(strict=True);dev=a.game_root.resolve(strict=True);h=load('helper',repo/'tests/timer_pending_isolated/timer_pending_runtime_fixture_v2.py');req=h.require
 req(dev.name.casefold().endswith(' dev') and re.fullmatch(r'[a-z0-9_]{1,24}',a.tag),'DEV and safe tag only');tag=a.tag;bin='bin_ixray_wave14';an='_appdata_ixray_pdalife_'+tag;sn='_op22_pdalife_scripts_'+tag;cn='_op22_pdalife_configs_'+tag;fsn='fsgame_pdalife_'+tag+'.ltx';seedname='op22_pdalife_'+tag+'_seed';app,clone,cc,fs=(h.target(dev,n) for n in (an,sn,cn,fsn));src=(dev/'gamedata/scripts').resolve(strict=True);cfg=(dev/'gamedata/configs').resolve(strict=True);req(src.is_relative_to(dev) and cfg.is_relative_to(dev),'source escape')
 stages=json.loads((repo/'docs/WAVE14_BUILD_STAGE.json').read_text('utf-8-sig'));stage={r['name']:r for r in stages['files']};mods={}
 for n in MODULES:
  f=(dev/bin/n).resolve(strict=True);req(f.is_relative_to(dev/bin) and f.stat().st_size==stage[n]['size'] and h.hashfile(f)==stage[n]['sha256'],'exact Wave14 native stage mismatch '+n);mods[n]=stage[n]['sha256']
 live={ 'gamedata/scripts/pda_addons.script':PDA_SHA,'gamedata/scripts/binders/bind_actor.script':ACTOR_SHA,'gamedata/scripts/m_netpk.script':SCHEMAS[a.schema],'gamedata/configs/ui/ui_pda_add.xml':'964bf0d5bda81096c72eb4a021db88798bf715d423d21d9ddba15e58ecf46793','gamedata/textures/ui/ui_bsod.dds':'b348e3f83fd059cbea4aee74394a7f0a3ef50d80fdc5b7b612640aeeB5cc11fa'.lower()}
 for r,sha in live.items():req(h.hashfile(dev/r)==sha,'exact active paired source/resource drift '+r)
 rect_candidate=None;chosen_pda=(src/'pda_addons.script').read_bytes()
 if a.broken_rect_candidate:
  req(a.case=='broken','candidate only in separate broken case');cd=(repo/'pending-candidates/wave15-pda-broken-rect').resolve(strict=True);cm=cd/'GAMEDATA_PDA_BROKEN_RECT.json';cp=cd/'op22-pda-broken-rect.patch';candidate=cd/'pda_addons.script'
  req(cd.is_relative_to(repo) and h.hashfile(cm)=='44f71db31cd85b1aa46d5059a50c0391de6b5b0d392fa30f3a2180c56cdef62d' and h.hashfile(cp)=='f671d252fe1037e0daf935b500d5e84fc8134993528b5afa90cf56a6c2fdd241' and h.hashfile(candidate)=='7d6731d16988e8541c4debbd2721cd50da81647260d926173c97b13ac17a98d1','exact isolated rect candidate mismatch')
  req(h.replay(chosen_pda,cp.read_bytes())==candidate.read_bytes(),'exact candidate replay mismatch');chosen_pda=candidate.read_bytes();rect_candidate={'manifest_sha':h.hashfile(cm),'patch_sha':h.hashfile(cp),'after_source_sha':h.sha(chosen_pda),'live_before_sha':PDA_SHA}

 native={'xrGame/ui/UIPdaWnd.cpp':'1cc3b50dd1acdf56c24e60d815b09e9ec64b03179043cbb318a3bde12e111aed','xrGame/ui/UIPdaWnd.h':'971c21fc5e5cbc3f5e6361c0ab1387e1dd0678cc2b65bc381d6b1c6be6238bf9','xrUI/Widgets/UIDialogHolder.cpp':'ea05c7ec358f6c8f6a593fbb9bb7d38640f5c2c4ae0747165cd69df877d353c9','xrGame/ui/UIGameSP.cpp':'8b8fce861510c9fb8b44cd7890284dae312e67bac93770f538ac37c7abc5e4ff','xrGame/ui/UIGameCustom_script.cpp':'b3035d2ac9614d7f0c8739895a7b14d697a42684ffe627a232f9ae49bcb5264d','xrGame/ui/UIScriptWnd.cpp':'a1d16c511f8d01943f31f34ef51617fe9d57c293958c8a5f450f9ec47e4ccbb7','xrGame/key_binding_registrator_script.cpp':'4b13360fa30562fa7603bb2a25948041c11ad2e9c7f57ef02d06dd961eb5497e','xrGame/level_script.cpp':'4f3f309dbde76a458f73bebc89b73f5eb21b955d269b1a746341be656ef18d1f'}
 for r,sha in native.items():req(h.hashfile(repo/'.local/ixray-source/src'/r)==sha,'exact native source drift '+r)
 req(re.search(rb'<info_portion\s+id="pda_dont_work"\s*/>',(cfg/'gameplay/info_arhara.xml').read_bytes()) is not None,'synthetic flag now has additional side effects; refuse')
 sd=repo/'.local/agent-staging/actor-events/wave14-heal15';seed=(sd/'healthy_firstquest.scop').resolve(strict=True);req(seed.is_relative_to(repo) and seed.stat().st_size==HEAL_SIZE and h.hashfile(seed)==HEAL_SHA and h.hashfile(sd/'checkpoint_proof.json')==HEAL_PROOF and h.hashfile(repo/'docs/RUNTIME_TEST_93_WAVE14_LEGACY_HUD_CONDITION_NATIVE_HEAL_QUICKSAVE_PASS.json')==HEAL_REPORT,'sealed native healed seed mismatch')
 if a.check:
  m=json.loads((app/'manifest.json').read_text('utf-8'));req(m['tag']==tag and m['schema']==a.schema and m['case']==a.case and m['game_root']==str(dev) and m['modules']==mods and m['live_exact']==live and m['native_sources']==native and m.get('broken_rect_candidate')==rect_candidate and h.hashfile(fs)==m['fsgame_sha'],'manifest mismatch')
  req(h.tree_hash(src)==m['live_scripts_sha'] and h.tree_hash(cfg)==m['live_configs_sha'] and h.tree_hash(clone)==m['clone_scripts_sha'] and h.tree_hash(cc)==m['clone_configs_sha'],'live/clone scripts/config drift')
  req(h.hashfile(app/'savedgames'/(seedname+'.scop'))==HEAL_SHA and {f.name for f in (app/'savedgames').iterdir()}=={seedname+'.scop'},'unexpected save or seed drift')
  run=json.loads((app/'run.json').read_text('utf-8-sig'));req(run['tag']==tag and run['exit_code']==0 and run['forced_close'] is False and run['modules']==mods and run['reason'] in ('probe_pass_request','natural_exit'),'native process did not cleanly finish')
  proof=app/('op22_pda_lifecycle_'+tag+'.probe');lines=proof.read_text('ascii').splitlines();logs=list((app/'logs').glob('*.log'));req(len(logs)==1,'expected one actual runtime log');log=logs[0].read_bytes().decode('cp1251',errors='replace')
  req(not re.search(r'FATAL ERROR|\[LUA\] Error:|!!!DLTX ERROR|OP22 PDA broken overlay refused',log) and not any(l.startswith('INCONCLUSIVE') for l in lines),'actual native runtime errors')
  count=2 if a.case=='normal' else 3
  def matching(s):return [l for l in lines if l.startswith(s)]
  req(len(matching('NATIVE_BOUND_PDA_OPEN'))==count and len(matching('ACTUAL_PDA_OPEN'))==count and len(matching('ACTUAL_PDA_HIDE_ENTRY'))==count and len(matching('ACTUAL_PDA_HIDE_RETURN'))==count and len(matching('ACTUAL_PDA_CLOSE_HUD_RESTORED'))==count and len(matching('NATIVE_MOUSE_CLICK'))==2 and len(matching('ORIGINAL_BUTTON_CALLBACK_REQUEST_TRUE'))==2 and len(matching('NATIVE_PDA_IDENTITY_RESTORED'))==1,'actual PDA open, physical close, native hide/HUD evidence incomplete')
  req(len(matching('ORIGINAL_BROKEN_KEY_CALLBACK'))==(1 if a.case=='broken' else 0) and len(matching('SYNTHETIC_ISOLATED_EMPTY_INFO'))==(2 if a.case=='broken' else 0),'broken overlay synthetic scope mismatch')
  expected='PDA_LIFECYCLE_ACTUAL_PASS mode='+a.case+f' opens={count} hides={count} physical_closures={count} captures={len(PHASES[a.case])}';req(matching('PDA_LIFECYCLE_ACTUAL_PASS')==[expected],'native terminal mismatch')
  captures=re.findall(r'^CAPTURE_REQUEST phase=(\w+) epoch=(\d+) frame=(\d+) tag=(\w+)$','\n'.join(lines),re.M);req([v[0] for v in captures]==PHASES[a.case] and all(v[3]==tag for v in captures),'screenshot request phases')
  shots=sorted((f for f in (app/'screenshots').iterdir() if f.is_file() and f.name.startswith('ss_') and f.suffix.lower() in ('.png','.jpg','.tga')),key=lambda f:f.stat().st_mtime_ns);req(len(shots)==len(captures),'actual native screenshot count mismatch')
  cap=load('captures',repo/'pending-candidates/wave9-native-hud/collect-native-hud-captures.py');records=[]
  for (phase,t,f,tag2),shot in zip(captures,shots):
   req(shot.resolve(strict=True).is_relative_to(app/'screenshots') and int(t)-1<=shot.stat().st_mtime_ns/1e9<=int(t)+11,'screenshot timing mismatch');data=shot.read_bytes();sim=cap.image_dimensions(data,shot.suffix.lower());req(sim[0]>=800 and sim[1]>=600,'screenshot dimensions invalid');records.append({'phase':phase,'file':shot.name,'sha256':h.sha(data),'dimensions':sim,'frame':int(f)})
  req(all(x['frame']<y['frame'] for x,y in zip(records,records[1:])),'native screenshots same frame')
  out={'status':'ACTUAL_NATIVE_PDA_LIFECYCLE_PASS_VISUAL_INSPECTION_REQUIRED','case':a.case,'schema':a.schema,'modules':mods,'broken_rect_candidate':rect_candidate,'proof_sha':h.hashfile(proof),'log_sha':h.hashfile(logs[0]),'captures':records,'scope':'2 actual bound PDA opens + focused original mouse button close; optional separate synthetic empty broken-device flag and actual mapped close. No quest progression or save writes.'};(app/'evidence.json').write_text(json.dumps(out,ensure_ascii=True,indent=2),encoding='utf-8');print(json.dumps(out,indent=2));return
 req(not any(x.exists() for x in (app,clone,cc,fs)),'fresh unique aliases required')
 b=(src/'binders/bind_actor.script').read_bytes();b=patch(h,b,b'function actor_binder:update250(delta)\n\tTimer:update()\nend',b'function actor_binder:update250(delta)\n\tTimer:update()\n\top22_pda_lifecycle_probe.tick(self.object)\nend')
 w=chosen_pda;w=patch(h,w,b'\t\twnd:ActivateBroken()\n',b'\t\twnd:ActivateBroken()\n\t\top22_pda_lifecycle_probe.observe_open(wnd)\n');w=patch(h,w,b'\t\t\told:DetachWnd()\n',b'\t\t\top22_pda_lifecycle_probe.observe_hide(old,"before")\n\t\t\told:DetachWnd()\n\t\t\top22_pda_lifecycle_probe.observe_hide(old,"after")\n');w=patch(h,w,b'\t\t\tget_hud():RequestOp22PdaClose()\n',b'\t\t\tlocal accepted=get_hud():RequestOp22PdaClose()\n\t\t\top22_pda_lifecycle_probe.observe_click(accepted)\n');w=patch(h,w,b'\t\t\tself.close_requested=true\n\t\tend\n\tend\n\treturn true',b'\t\t\tself.close_requested=true\n\t\t\top22_pda_lifecycle_probe.observe_broken_key(bind)\n\t\tend\n\tend\n\treturn true')
 probe=(ROOT/'op22_pda_lifecycle_probe.script').read_bytes()
 for k,v in {'TAG':tag,'APP':an,'SCRIPTS':sn,'CONFIG':cn,'MODE':a.case}.items():
  token=('@@'+k+'@@').encode();req(probe.count(token)==1,'probe token mismatch');probe=probe.replace(token,v.encode())
 req(b'@@' not in probe,'unresolved probe placeholder')
 payload={'binders/bind_actor.script':b,'pda_addons.script':w,'op22_pda_lifecycle_probe.script':probe}
 for v in payload.values():h.compile_only(v,dev/bin/'lua51.dll')
 orig=(dev/'fsgame.ltx').read_bytes();fsg=h.cfg_bytes(orig,an,sn);out=[];n=0
 for line in fsg.splitlines(True):
  if line.startswith(b'$game_config$'):
   req(line.count(b'$game_data$')==1 and line.count(b'configs\\')==1,'unexpected config alias');line=line.replace(b'$game_data$',b'$fs_root$').replace(b'configs\\',cn.encode()+b'\\');n+=1
  out.append(line)
 req(n==1,'ambiguous config FS alias');fsg=b''.join(out)
 raw=(cfg/'op22_params.ltx').read_bytes();rx=rb'(?m)^([ \t]*pause_on_load[ \t]*=[ \t]*)on([ \t]*\r?$)';req(len(re.findall(rx,raw))==1,'exact live pause on required');changed=re.sub(rx,rb'\g<1>off\g<2>',raw,count=1)
 m={'tag':tag,'schema':a.schema,'case':a.case,'game_root':str(dev),'bin':bin,'modules':mods,'live_exact':live,'native_sources':native,'broken_rect_candidate':rect_candidate,'fsgame':fsn,'fsgame_sha':h.sha(fsg),'seed_source':str(seed),'seed_name':seedname,'seed_sha':HEAL_SHA,'payloads':{k:h.sha(v) for k,v in payload.items()},'pause_before_sha':h.sha(raw),'pause_after_sha':h.sha(changed)}
 if a.plan:print(json.dumps(m,indent=2,ensure_ascii=True));print('PLAN PASS three exact Lua payloads syntax-checked against Wave14 lua51.dll; no writes or launch.');return
 h.no_engine();h.require_plain_tree(src);h.require_plain_tree(cfg);profile=(dev/'_appdata_ixray_').resolve(strict=True);h.require_plain_tree(profile/'settings');req(profile.is_relative_to(dev),'profile path escape')
 m['live_scripts_sha']=h.tree_hash(src);m['live_configs_sha']=h.tree_hash(cfg);shutil.copytree(src,clone);shutil.copytree(cfg,cc)
 for k,v in payload.items():f=(clone/k).resolve();req(f.is_relative_to(clone),'clone path escape');f.write_bytes(v)
 (cc/'op22_params.ltx').write_bytes(changed);req(h.tree_hash(src,tuple(payload))==h.tree_hash(clone,tuple(payload)) and h.tree_hash(cfg,('op22_params.ltx',))==h.tree_hash(cc,('op22_params.ltx',)),'unexpected clone differences')
 req(h.tree_hash(src)==m['live_scripts_sha'] and h.tree_hash(cfg)==m['live_configs_sha'],'live trees changed during copy');m['clone_scripts_sha']=h.tree_hash(clone);m['clone_configs_sha']=h.tree_hash(cc)
 app.mkdir();[ (app/k).mkdir() for k in ('logs','screenshots','savedgames') ];shutil.copytree(profile/'settings',app/'settings')
 for name in ('user.ltx','ixr_options.ixr'):
  f=(profile/name).resolve(strict=True);req(f.is_relative_to(profile),'profile file escaped');shutil.copy2(f,app/name)
 shutil.copy2(seed,app/'savedgames'/(seedname+'.scop'));req(h.hashfile(app/'savedgames'/(seedname+'.scop'))==HEAL_SHA,'seed clone mismatch');fs.write_bytes(fsg)
 (app/'manifest.json').write_text(json.dumps(m,ensure_ascii=True,indent=2),encoding='utf-8');print(json.dumps(m,ensure_ascii=True,indent=2));print('PREPARED isolated native PDA fixture, no game launch.')
if __name__=='__main__':main()
