#!/usr/bin/env python3
"""Read-only R2 unshortened startup and NPC custody verification. Native official evidence required."""
import argparse,csv,hashlib,io,json,re,subprocess,sys
from pathlib import Path
R=Path(__file__).resolve().parents[2];D=Path('C:/project/\u041e\u041f-2.2. dev');APP=D/'_appdata_ixray_wave29_final_r2_a01';PARSER=R/'tests/audit_npc_weapon_ownership.py';PARSER_SHA='0e6aba1b8cfbc7b8217f66e520d5392847c048966bcbfa14d2f6188c61a391dc';PRIOR=R/'docs/WAVE23_A13_NPC_OWNERSHIP_AUTOTEST_RUNTIME.json';PRIOR_SHA='a55f59186c4236dda7a50124ffcefb3dfe676d06b60c895dadd3d6719e5fcdc9';LZO='98d9c51e17402c8b0c04b91d0879915f92fc4f15bb6f9dade1c666f8153eec8b'
def H(b):return hashlib.sha256(b).hexdigest()
def need(ok,msg):
 if not ok:raise ValueError(msg)
def checked(p,h):
 b=p.read_bytes();need(H(b)==h,'exact hash mismatch '+str(p));return b

def compare(pre,post,bin):
 need(H(PARSER.read_bytes())==PARSER_SHA and H(PRIOR.read_bytes())==PRIOR_SHA and re.fullmatch('bin_ixray_[A-Za-z0-9_]+',bin),'foreign native parser/bin');lzo=D/bin/'lzo2.dll';need(H(lzo.read_bytes())==LZO,'foreign LZO');old=json.loads(PRIOR.read_text(encoding='utf-8-sig'))
 result=json.loads(subprocess.check_output([sys.executable,'-B',str(PARSER),'--pre',str(pre),'--post',str(post),'--lzo-dll',str(lzo),'--expect-retained'],encoding='utf-8'))
 expected={x['pre']['name'] for x in old['npcs'] if x['pre'] and x['post'] and x['same_identity'] and x['pre']['health_update']>0 and x['post']['health_update']>0}
 rows=[x for x in result['npcs'] if x['pre'] and x['pre']['name'] in expected];need(len(rows)==16 and {x['pre']['name']for x in rows}==expected,'not all exact prior authored 16 names observed in fresh registry')
 count=0
 for row in rows:
  p,q=row['pre'],row['post'];need(row['same_identity'] and q and p['name']==q['name'] and p['id']==q['id'] and p['health_update']>0 and q['health_update']>0,'actual source NPC absent/dead/identity mismatch: '+p['name'])
  guns=[x for x in row['pre_item_outcomes'] if x['item']['kind']=='firearm_section'];need(guns,'original NPC lacked authored pre-firearm '+p['name'])
  for x in guns:need(x['state']=='same_parent' and x['post'] and x['post']['id']==x['item']['id'] and x['post']['parent']==p['id'] and x['item']['parent']==p['id'],'actual original native weapon changed owner/identity '+p['name']);count+=1
 need(count==17 and result['summary'].get('alive_npc_firearm_same_parent')==17,'not exact 17 preserved native weapons');return {'expected_original_names':sorted(expected),'preserved_native_owners':16,'preserved_native_weapons':count,'raw_report':result}

def intro_contract(log):
 tokens=['intro_start intro_logo','intro_delete ::update_logo_intro','[OP22 LOADING] native renderer handoff, OP input lifecycle preserved','intro_start intro_game','intro_delete ::update_game_intro'];positions=[]
 for t in tokens:need(log.count(t)==1,'missing/duplicate original intro marker '+t);positions.append(log.index(t))
 need(positions==sorted(positions) and not re.search(r'global_wnd|FATAL ERROR|Unknown command: crash|LUA error',log,re.I),'native intro sequencing/error')
 s=re.findall(r'Set slots blocked: activating slot \[-1\], Frame\[(\d+)\]',log);e=re.findall(r'Set slots blocked: activating prev slot \[(\d+)\], Frame\[(\d+)\]',log);need(len(s)==len(e)==1 and e[0][0]=='6','native original slot block/restore mismatch');a,b=int(s[0]),int(e[0][1]);need(4300<=b-a<=4700,'actual block frame interval insufficient to corroborate full original movie+wakeup at30fps (partial until independently resolved)')
 need(log.index('Set slots blocked: activating slot')>positions[-1] and log.index('Set slots blocked: activating prev slot')>log.index('Set slots blocked: activating slot'),'native original block sequence mismatch')
 return {'native_slot_block_frame':a,'native_slot_restore_frame':b,'delta_frames':b-a,'duration_corroboration_30fps':(b-a)/30,'scope':'authored full config + native observed interval and actual post-intro screenshots; no direct per-video on_stop claim'}

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--prior-proof',action='store_true');p.add_argument('--bin',required=True);p.add_argument('--final-manifest',type=Path);p.add_argument('--log',type=Path);p.add_argument('--status',type=Path);p.add_argument('--frames-image',action='append',nargs=2,metavar=('PATH','SHA'))
 for k in ('final-manifest','log','status','csv','pre','post'):p.add_argument('--'+k+'-sha')
 a=p.parse_args()
 if a.prior_proof:
  j=json.loads(checked(PRIOR,PRIOR_SHA));pre=Path(j['pre_save']['path']);post=Path(j['post_save']['path']);checked(pre,j['pre_save']['sha256']);checked(post,j['post_save']['sha256']);x=compare(pre,post,a.bin);print(json.dumps({'status':'PASS_EXISTING_PRIOR_ACTUAL_RAW_A13_ONLY',**x},ensure_ascii=True));return
 need(all((a.final_manifest,a.final_manifest_sha,a.log,a.log_sha,a.status,a.status_sha,a.csv_sha,a.pre_sha,a.post_sha,a.frames_image)),'actual final R2 evidence missing')
 m=json.loads(checked(a.final_manifest,a.final_manifest_sha));need(m['final_qualified_V4_stage_sha256'] and m['final_qualified_V4_normal_all58_sha256'] and m['actual_native_bin']==a.bin and m['target_aliases']['app']==APP.name,'final canonical V4 binding absent');need(m['exact_full_authored_ui_movies_sha256']=='9132f50b29600b093cfe468d35f70799b105ffdbdf8f844d7b8e64989cccb44f','wrong full original intro source');cfg=D/m['target_aliases']['config'];checked(cfg/'ui/ui_movies.xml',m['exact_full_authored_ui_movies_sha256'])
 need(a.log.resolve().parent==(APP/'logs').resolve(),'foreign actual native log');log=checked(a.log,a.log_sha).decode('utf-8',errors='replace');intro=intro_contract(log);need(log.count('[autotest] post: save r2_npc_post')==1 and log.index('[autotest] post: save r2_npc_post')>log.index('Set slots blocked: activating prev slot'),'native checkpoint not requested after original intro');need('[autotest] frames=300 errors=0' in log and '[autotest] RESULT: PASS' in log,'native official R2 not clean');rr=list(csv.DictReader(io.StringIO(checked(APP/'logs/autotest.csv',a.csv_sha).decode('utf-8-sig'))));need([int(x['frame'])for x in rr]==list(range(300)),'native exact CSV')
 st=json.loads(checked(a.status,a.status_sha));need(st['exit_code']==0 and st['natural_exit'] is True and not st['remaining_engine_pids'],'native terminal not clean');pre=APP/'savedgames/all.scop';post=APP/'savedgames/r2_npc_post.scop';checked(pre,a.pre_sha);checked(post,a.post_sha);need(a.pre_sha!=a.post_sha and {p.name for p in (APP/'savedgames').glob('*.scop')}=={'all.scop','r2_npc_post.scop'},'only actual fresh natural pre/post accepted');sf={x['name']:x['sha256']for x in st['save_files']};need(sf.get(pre.name)==a.pre_sha and sf.get(post.name)==a.post_sha,'actual terminal raw save identity')
 res=compare(pre,post,a.bin);imgs=[]
 for path,h in a.frames_image:
  pth=Path(path).resolve();need(pth.parent==(APP/'logs').resolve() or pth.parent==(APP/'screenshots').resolve(),'foreign native renderer image');need(re.fullmatch(r'autotest_(0000|0150)\.tga',pth.name),'foreign renderer frame');b=checked(pth,h);need(len(b)>18 and int.from_bytes(b[12:14],'little')==1920 and int.from_bytes(b[14:16],'little')==1080 and b[16] in (24,32),'actual native TGA size');imgs.append({'path':str(pth),'sha256':h})
 need(len(imgs)==2 and len({Path(x['path']).name for x in imgs})==2,'exact actual native two renderer samples');res.update(status='PASS_ACTUAL_NATIVE_R2_RAW_AND_INTRO_LOG_SCREEN_IDENTITIES_VISUAL_REVIEW_REQUIRED',intro=intro,images=imgs,official_frames=300,visual_scope='Independent actual post-intro HUD/world/bolt/PDA visual review required. No forced state, no physical input or full campaign claim.');print(json.dumps(res,indent=2,ensure_ascii=True))
if __name__=='__main__':main()
