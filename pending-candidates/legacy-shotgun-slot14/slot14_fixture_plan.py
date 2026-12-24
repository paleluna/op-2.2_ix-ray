#!/usr/bin/env python3
"""Offline Wave15 fictional inventory compatibility fixture plan. No engine launch/live writes.
Future actual clone generation requires root-owned exact new stage, postimages and runtime slot.
"""
from pathlib import Path
import sys,re,os,json,hashlib,importlib.util,argparse,struct
S=Path(__file__).resolve().parent
R=Path(os.environ.get('OP22_REPO',str(S.parents[1])))
SOURCE=R/'.local/agent-staging/actor-events/wave14-heal15/healthy_firstquest.scop'
SHA='5f0bb4dee73b1983a7db15bf998aa2f181200be44c989951dc44e064082f81e2'
SCHEMA='ed00c47735ec6d62f46c8b513766305cfd4183c0f229bab5114585c53107aab8'
USER='39f0a38038d4b142f1b2350e6c8e886e111faf958463ff61eb3f096c55a68e47'
MODULE='op22_slot14_probe.script';BINDER='binders/bind_actor.script';BASE={1:'device_torch',2:'device_pda',39450:'wpn_pm'}
sha=lambda b:hashlib.sha256(b).hexdigest()
def load(n,p):
 spec=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
old=load('slot14_reuse',R/'pending-candidates/wave13-exo-movement/exo_movement_fixture.py');h=old.h;v=old.v;hf=h.hashfile

def require(c,msg):
 if not c:raise ValueError(msg)

def paths(dev,tag,mode):
 stem='slot14_'+tag+'_'+mode
 return {'tag':tag+'_'+mode,'app':h.target(dev,'_appdata_ixray_'+stem),'scripts':h.target(dev,'_op22_scripts_'+stem),'configs':h.target(dev,'_op22_configs_'+stem),'fs':h.target(dev,'fsgame_'+stem+'.ltx'),'save':'op22_'+stem+'_input'}

def payload(dev,tag,mode,dll,full=65535,short=65535):
 x=paths(dev,tag,mode);src=dev/'gamedata/scripts';cfg=dev/'gamedata/configs';require(not (src/MODULE).exists(),'test module contaminated live scripts')
 bind=old.edit_binder((src/BINDER).read_bytes());before=b'op22_exo_movement_probe.tick(self.object)';require(bind.count(before)==1,'binder hook mismatch');bind=bind.replace(before,b'op22_slot14_probe.tick(self.object)',1)
 raw=(S/MODULE).read_bytes();fields={'TAG':x['tag'],'APP':x['app'].name,'SCRIPTS':x['scripts'].name,'CONFIG':x['configs'].name,'MODE':mode,'FULL_ID':full,'SHORT_ID':short}
 for k,val in fields.items():
  tok=('@@'+k+'@@').encode('ascii');require(raw.count(tok)==1,'probe token '+k);raw=raw.replace(tok,str(val).encode('ascii'),1)
 require(b'@@' not in raw,'unresolved probe token');schema=(src/'m_netpk.script').read_bytes();require(sha(schema)==SCHEMA,'current v137 schema mismatch')
 for b in (raw,bind,schema):h.compile_only(b,dll)
 fsgame=h.cfg_bytes((dev/'fsgame.ltx').read_bytes(),x['app'].name,x['scripts'].name);n=0;out=[]
 for l in fsgame.splitlines(True):
  if l.startswith(b'$game_config$'):
   require(l.count(b'$game_data$')==1 and l.count(b'configs\\')==1,'config alias mismatch');l=l.replace(b'$game_data$',b'$fs_root$').replace(b'configs\\',x['configs'].name.encode()+b'\\');n+=1
  out.append(l)
 require(n==1,'config alias count');fsgame=b''.join(out)
 params=(cfg/'op22_params.ltx').read_bytes();rx=rb'(?m)^([ \t]*pause_on_load[ \t]*=[ \t]*)on([ \t]*\r?$)';require(len(re.findall(rx,params))==1,'exact original pause setting');changed=re.sub(rx,rb'\g<1>off\g<2>',params,count=1)
 return {'paths':{k:str(z) for k,z in x.items()},'syntax_payloads':{MODULE:sha(raw),BINDER:sha(bind),'m_netpk.script':sha(schema)},'fsgame_sha':sha(fsgame),'pause_live_sha':sha(params),'pause_isolated_sha':sha(changed),'payload_bytes':{MODULE:raw,BINDER:bind},'fsgame':fsgame,'params':changed}

def seed_proof(dev):
 p=SOURCE.resolve(strict=True);require(p.is_relative_to(R) and hf(p)==SHA and p.stat().st_size==2150016,'not exact genuine report93 sealed v137 healthy save')
 lzo=dev/'bin_ixray_wave14/lzo2.dll';hs,env,rows=v.records(R,p,lzo,137);require(hs==SHA,'source save changed');a=rows[0];health=v.base_visual(a['state']).take('BBBf')[-1];update=struct.unpack_from('<f',a['update'],2)[0];owned={i:x['section'] for i,x in rows.items() if x['parent']==0};require(a['section']=='actor' and abs(health-.39644449949264526)<1e-6 and abs(update-health)<1e-5 and owned==BASE,'actual report93 seed raw state mismatch')
 require(hf(dev/'_appdata_ixray_early_heal15/user.ltx')==USER,'actual approved native profile changed');return {'path':str(p.relative_to(R)),'sha':hs,'bytes':p.stat().st_size,'actor_health':health,'update_health':update,'actor_owned':{str(k):x for k,x in owned.items()},'profile_sha':USER,'envelope':env}

def plan(dev,tag):
 # Current stage Wave14 used only for portable Lua bytecode parser; never for actual candidate proof.
 dll=dev/'bin_ixray_wave14/lua51.dll';require(hf(dll)=='09fd13282c381f5b9afae3debb986474656d466006c80591e9da251f0ddcc47c','actual proven Wave14 LuaJIT syntax parser differs')
 seed=seed_proof(dev);create=payload(dev,tag,'create',dll);reload=payload(dev,tag,'reload',dll,1111,2222)
 for o in (create,reload):
  for k in ('app','scripts','configs','fs'):require(not Path(o['paths'][k]).exists(),'future isolated alias exists')
  for k in ('payload_bytes','fsgame','params'):o.pop(k)
 # This invokes actual exact patch replay in memory for all 13 postimages and source/model tests.
 source=load('slot14_contract',S/'test_slot_contract.py');os.environ['OP22_GAME_ROOT']=str(dev);files=source.verified_postimages();require(len(files)==13,'unexpected paired candidate count')
 return {'status':'OFFLINE_SOURCE_GATED_PLAN_ONLY_NO_RUNTIME','actual_genuine_seed':seed,'candidate_postimages':{k:sha(b) for k,b in files.items()},'create_payload_plan':create,'reload_syntax_only_future_actual_IDs_required':reload,'required_future_gate':{'actual_root_granted_runtime_slot':True,'actual_new_Wave15_or_later_exact_PE_PDB_stage_and_build_manifest_required':True,'actual_native_candidate_postimages_required':True,'actual_system_pair_final_root_sha_required_after_satiety_rebase':True,'actual_UI_and_labels_postimages_required':True,'actual_current_v137_schema_sha':SCHEMA,'no_live_or_original_changes':True},'actual_fixture_limits':'Controlled disposable virtual item creation in genuine isolated checkpoint; no combat, quest writes, actor/health setters or forced native slot activation. Reviewed real inventory native input, ID/ownership proof, ordinary bound keys and F5, exact saved reload required. No runtime conducted.'}

def check_markers(lines,mode):
 require(mode in ('create','reload'),'wrong phase');require(not any(l.startswith('SLOT14_FIXTURE_ERROR ') for l in lines),'actual fixture error')
 def one(prefix):
  x=[(i,l) for i,l in enumerate(lines) if l.startswith(prefix)];require(len(x)==1,'missing/repeated actual marker '+prefix);return x[0]
 terminal,tl=one('SLOT14_DONE ');require(tl.startswith('SLOT14_DONE PASS mode='+mode+' ') and 'no_story_writes=true no_actor_setters=true no_fire=true' in tl,'actual partial/unsafe')
 ids=re.search(r'full=(\d+) short=(\d+)',tl);require(ids and len(set(ids.groups()))==2,'actual IDs absent/aliased');f,s=map(int,ids.groups());require(f not in BASE and s not in BASE and f<65535 and s<65535,'invalid controlled IDs')
 if mode=='create':
  d,dl=one('DISPOSABLE_CREATED ');o,ol=one('NATIVE_OWNERSHIP_PASS ');require(f'full={f} short={s}' in dl and f'full={f} short={s} exact_all_five_owned=true' in ol and d<o,'actual disposable proof differs')
 else:o,ol=one('RELOAD_NATIVE_SLOT_PASS ');require(f'full={f} slot14={f} short={s} slot2={s} exact_all_five_owned=true' in ol,'actual sealed reload ownership differs')
 ui,uil=one('NATIVE_LEGACY_UI_OPEN ');cl,cll=one('NATIVE_UI_CLOSE_PASS ');require(o<ui<cl<terminal and f'slot14={f} slot2={s}' in cll,'actual UI sequence/slots mismatch')
 if mode=='create':
  require('real_ui_full=true real_ui_short=true' in tl,'real UI state proof missing')
  prior=ui
  for verb,id_,slot in [('equip_full',f,'14'),('equip_short',s,'2')]:
   j,jl=one('NATIVE_UI_ACTION_CLICK action='+verb+' ');k,kl=one('NATIVE_SLOT_CHANGE_PASS action='+verb+' ');require(prior<j<k<cl and f'id={id_} ' in jl and 'actual_native_input=true' in jl and re.search(r'screenshot_sha=[a-f0-9]{64}$',jl) and f'id={id_} ' in kl and f'slot{slot}={id_}' in kl and 'exact_all_five_owned=true' in kl,'actual reviewed native UI proof missing '+verb);prior=k
 matched=[(i,re.fullmatch(r'NATIVE_HOTKEY_PASS action=(kWPN_[24]) active_id=(\d+) slot14=(\d+) slot2=(\d+)',l)) for i,l in enumerate(lines) if l.startswith('NATIVE_HOTKEY_PASS ')]
 require(all(m and cl<i<terminal and int(m[3])==f and int(m[4])==s for i,m in matched),'actual native active slot evidence invalid')
 seq=[(m[1],int(m[2])) for _,m in matched];require(seq in [[('kWPN_4',f),('kWPN_4',65535),('kWPN_2',s)],[('kWPN_4',65535),('kWPN_4',f),('kWPN_4',65535),('kWPN_2',s)]],'actual native key selection/toggle sequence differs')
 if mode=='create':
  q,ql=one('NATIVE_QUICKSAVE_REQUEST ');require(matched[-1][0]<q<terminal and f'full={f} short={s} active={s}' in ql and 'external_file_verification_required=true' in ql,'actual normal save request differs')
 else:require(not any(l.startswith('DISPOSABLE_CREATED ') or l.startswith('NATIVE_QUICKSAVE_REQUEST ') for l in lines),'reload must not create/save')
 return {'full':f,'short':s,'mode':mode,'native_key_sequence':seq,'terminal':tl,'scope':'log proof only; actual screenshot SHA/visual review and runner/save file verification required externally'}

if __name__=='__main__':
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--game-root',type=Path,required=True);ap.add_argument('--tag',required=True);ap.add_argument('--plan',action='store_true',required=True);a=ap.parse_args();dev=a.game_root.resolve(strict=True);require(dev.name.casefold().endswith(' dev') and re.fullmatch(r'[a-z0-9]{1,10}',a.tag),'DEV and safe tag only');print(json.dumps(plan(dev,a.tag),indent=2,ensure_ascii=True))
