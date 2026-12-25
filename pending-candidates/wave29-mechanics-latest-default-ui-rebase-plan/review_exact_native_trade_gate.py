#!/usr/bin/env python3
"""A60c isolated actual native trade screenshot gate. Only after explicit actual full PNG human/agent review. No UI/launch or state setters. Default cancellation only; optional sale/buyback requires separate pre-existing exact authorization intent and native eligibility. --emit publishes one reviewed token."""
from pathlib import Path
import argparse,ctypes,hashlib,json,math,os,re,struct,runpy
R=Path(__file__).resolve().parents[2];D=Path('C:/project/\u041e\u041f-2.2. dev')
base=Path(__file__).with_name('review_exact_native_inventory_context_gate.py')
def H(x):return hashlib.sha256(x if isinstance(x,bytes) else x.read_bytes()).hexdigest()
def need(x,m):assert x,m
def get(p,h):
 need(p.is_file() and re.fullmatch('[a-f0-9]{64}',h) and H(p)==h,'foreign receipt '+str(p));return json.loads(p.read_bytes())
def main():
 a=argparse.ArgumentParser();a.add_argument('--manifest-sha',required=True);a.add_argument('--launch-json',type=Path,required=True);a.add_argument('--launch-sha',required=True);a.add_argument('--seq',type=int,choices=range(1,15),required=True);a.add_argument('--frame',type=int,required=True);a.add_argument('--verb',required=True);a.add_argument('--png',type=Path,required=True);a.add_argument('--png-sha',required=True);a.add_argument('--pixel-x',type=int,required=True);a.add_argument('--pixel-y',type=int,required=True);a.add_argument('--actor-offer',type=int,required=True);a.add_argument('--partner-offer',type=int,required=True);a.add_argument('--visual-observation',required=True);a.add_argument('--emit',action='store_true');x=a.parse_args()
 need(H(base)=='66acd48f756800a4d8cd3fe31a14ef5d562d287a76e5521388bb7a577607c19f','foreign process-readback helper');alive=runpy.run_path(str(base))['alive']
 need(len(x.visual_observation.strip())>=40,'explicit independent actual visual identity/offer totals observation required')
 mpath=R/'pending-candidates/wave29-a60c-latest-default-ui-source-only/manifest.binary_bound.sealed.json';m=get(mpath,x.manifest_sha);need(m['case']=='A60c' and m['status']=='SEALED_ACTUAL_QUALIFIED_NORMAL_V4_BIN_BOUND_PENDING_ROOT_GO_NO_STAGE_NO_LAUNCH','wrong actual final fixture')
 lpath=x.launch_json.resolve();need(lpath.is_relative_to((R/'.local/reports/runtime').resolve()),'foreign launch receipt path');l=get(lpath,x.launch_sha);need(l['manifest_sha256']==x.manifest_sha and l.get('no_parallel_engine') is True,'actual manifest/launch/sole process mismatch')
 app=D/m['target_aliases']['app'];exe=D/m['actual_final_v4_bin']/'xrEngine.exe'
 args=l.get('args','');need(m['target_aliases']['fsgame'] in args and 'start server(trade_probe_seed/single/alife/load)' in args and Path(l['exe']).resolve()==exe.resolve(),'not exact genuine seed warm launch')
 alive(int(l['pid']),exe)
 verbs=['select_bag','offer','select_offer','cancel','confirm','sale_select_bag','sale_offer','sale_perform','sale_confirm','select_partner_bag','buy_offer','buy_perform','buy_confirm','leave']
 v=verbs[x.seq-1];need(x.verb==v and x.frame>=0 and 0<=x.actor_offer<=1000000 and 0<=x.partner_offer<=1000000,'wrong native seq/verb/totals')
 probe=app/'op22_a55_trade.probe';lines=probe.read_text(encoding='utf-8',errors='replace').splitlines()
 cap=[i for i,line in enumerate(lines) if line.startswith('NATIVE_CAPTURE seq=')]
 need(cap,'actual native trade capture absent');line=lines[cap[-1]]
 expected=f'NATIVE_CAPTURE seq={x.seq} verb={v} target=39198 frame={x.frame} prefix=op22_a55_trade_{x.seq}_{v}_{x.frame} review_actual_ui_hash_and_both_totals=true'
 need(line==expected,'actual latest native capture marker different')
 need(any(z.startswith('NATIVE_DEFAULT_PROFILE_GUARD_PASS selected_hud=default_hud selected_inventory=default_medium applied_hud_native_atlas=true') for z in lines[:cap[-1]]) and any(z.startswith('NATIVE_REAL_TRADE_BUTTON_CLICK actual_localized_trade_not_upgrade partner=') for z in lines[:cap[-1]]) and any(z.startswith('TRADE_ACTUAL_OPEN actual_native_owner_conditions_and_wallet_exact=true') for z in lines[:cap[-1]]),'actual default and native trade open guards absent')
 need(not any('A55_TRADE_DONE' in z or 'REVIEWED_ACTUAL_UI seq=' in z for z in lines[cap[-1]+1:]),'capture already consumed or actual terminal')
 # Exact two prerequisite PNGs (autopause and actual real dialog) then each native trade capture, no guesses.
 pp=x.png.resolve();need(pp.parent==(app/'screenshots').resolve() and pp.is_file() and pp.suffix.lower()=='.png','not actual isolated native PNG')
 ps=sorted((app/'screenshots').glob('*.png'),key=lambda p:p.stat().st_ctime_ns);need(len(ps)==len(cap)+2 and pp==ps[-1].resolve() and len({p.stat().st_ctime_ns for p in ps})==len(ps),'native screenshot/capture chronology not unique')
 b=pp.read_bytes();need(b[:8]==b'\x89PNG\r\n\x1a\n' and struct.unpack('>II',b[16:24])==(1920,1080) and H(b)==x.png_sha,'native exact reviewed PNG bytes/dimensions differ')
 need(0<=x.pixel_x<1920 and 0<=x.pixel_y<1080,'reviewed pixel outside actual screenshot');vx=x.pixel_x*1024/1920;vy=x.pixel_y*768/1080
 if v in ('confirm','sale_confirm','buy_confirm'):need(x.pixel_x==x.pixel_y==0,'confirm must not send native cursor click')
 prior={}
 for t in app.glob('op22_a55_trade_step_*.txt'):
  z=t.read_text(encoding='ascii').strip().split(':');need(len(z)==10 and z[0]=='A55' and z[3] in verbs and z[4]=='39198','foreign prior reviewed token');prior[int(z[1])]=z
 if v in ('offer','cancel','sale_offer','buy_offer'):
  q=prior.get(x.seq-1);need(q and abs(vx-float(q[5]))<=1 and abs(vy-float(q[6]))<=1,'actual second reviewed cell differs')
 if v=='select_offer':need(x.actor_offer>0 and x.partner_offer==0,'positive actor offer must be actual reviewed')
 elif v in ('cancel','sale_perform'):need(3 in prior and x.actor_offer==int(prior[3][8]) and x.partner_offer==0,'actor price differs from reviewed exact prior offering')
 elif v=='buy_perform':need(x.actor_offer==0 and 0<x.partner_offer<=250,'partner offer price not actual bounded')
 else:need(x.actor_offer==x.partner_offer==0,'both offer totals must be actual reviewed zero')
 if x.seq>=6:
  need(any(z.startswith('NATIVE_RUCK_OFFER_CANCEL_PASS actual_reviewed_return_once_empty_offers_zero_prices owner_slot_condition_wallet_unchanged=true') for z in lines[:cap[-1]]),'actual ordinary cancel not yet confirmed')
 if 6<=x.seq<=13:
  intent=app/'op22_a55_optional.txt';need(intent.is_file(),'no separate optional game-only intent')
  mode=intent.read_text(encoding='ascii').strip().split(':');need(len(mode)==3 and mode[0]=='A55' and mode[1] in ('sale_only','sale_buyback') and mode[2]==m['seed']['sha256'] and any(z.startswith('OPTIONAL_SALE_GATE actual_policy='+mode[1]+' finite_wallet=true no_partner_beer_before=true') for z in lines[:cap[-1]]),'actual optional authorization/finite wallet eligibility absent')
  if x.seq>=10:need(mode[1]=='sale_buyback' and any(z.startswith('NATIVE_REAL_SALE_PASS same_id_native_partner_owner_and_money_delta=true') for z in lines[:cap[-1]]),'actual same-ID sale not confirmed')
  if v=='sale_perform':need(0<x.actor_offer<=250,'optional game price cap')
 token=f'A55:{x.seq}:{x.frame}:{v}:39198:{vx:.4f}:{vy:.4f}:{x.png_sha}:{x.actor_offer}:{x.partner_offer}\n'.encode('ascii')
 target=app/f'op22_a55_trade_step_{x.seq}.txt';need(not target.exists(),'review token already exists')
 dest=R/'.local/reports/runtime'/f'wave29-a60c-actual-native-trade-review-{x.seq}.json';need(not dest.exists(),'prior independent review exists')
 receipt={'status':'ACTUAL_NATIVE_TRADE_VISUAL_REVIEW_BINDING_ONLY_NO_RUNTIME_ACTION_CLAIM','case':'A60c','manifest_sha256':x.manifest_sha,'launch_sha256':x.launch_sha,'pid':l['pid'],'capture_marker':line,'capture_frame':x.frame,'seq':x.seq,'verb':v,'item_id':39198,'native_png_path':str(pp),'native_png_sha256':H(b),'native_png_dimensions':[1920,1080],'reviewed_native_pixel':[x.pixel_x,x.pixel_y],'virtual_cursor':[vx,vy],'actual_reviewed_actor_offer':x.actor_offer,'actual_reviewed_partner_offer':x.partner_offer,'visual_reviewed':True,'visual_observation':x.visual_observation,'reviewer':'max_trade_native','token_path':str(target),'token_sha256':H(token),'action_issued_by_native_fixture_only':True,'physical_input_proven':False}
 if x.emit:
  alive(int(l['pid']),exe);need(H(pp)==x.png_sha and probe.read_text(encoding='utf-8',errors='replace').splitlines()==lines,'native screenshot/phase changed during review')
  temp=target.with_name(target.name+'.pending_exact_review');need(not temp.exists(),'stale pending token');temp.write_bytes(token);os.rename(temp,target);need(H(target)==H(token),'exact token published bytes differ');dest.write_text(json.dumps(receipt,ensure_ascii=True,indent=2)+'\n',encoding='ascii');print(dest,H(dest));print(token.decode().strip())
 else:print(json.dumps(receipt,ensure_ascii=True,indent=2))
if __name__=='__main__':main()

