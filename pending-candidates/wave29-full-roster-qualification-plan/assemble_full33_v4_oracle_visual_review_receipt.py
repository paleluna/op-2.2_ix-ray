from pathlib import Path
import json,hashlib,struct,subprocess,sys,argparse,re
R=Path(__file__).resolve().parents[2];D=next(x for x in Path(r'C:\project').iterdir() if x.name.endswith('. dev'));Q=Path(__file__).parent
def need(v,m):
 if not v:raise ValueError(m)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rec(p):return dict(path=str(p),sha256=sha(p),bytes=p.stat().st_size)
def get(p,h=None):
 need(p.is_file(),'missing '+str(p));need(h is None or sha(p)==h,'foreign hash '+str(p));return json.loads(p.read_bytes())
def verify(script,*args):return json.loads(subprocess.check_output([sys.executable,str(script),*args],encoding='utf-8'))
def main():
 ap=argparse.ArgumentParser(description='Read-only actual F33 visual record assembly. Human reviewer must supply exact observed PNG SHA and meaningful visual notes, no automatic visual claim. --emit writes new docs only.')
 ap.add_argument('--case',type=int,choices=(11,),required=True);ap.add_argument('--mode',choices=('warm','cold_restore'),required=True);ap.add_argument('--native-sha',required=True);ap.add_argument('--review-json',type=Path,required=True);ap.add_argument('--emit',action='store_true');z=ap.parse_args()
 need(re.fullmatch('[a-f0-9]{64}',z.native_sha),'invalid actual receipt SHA')
 case=f'{z.case:02d}';c=f'F33-{case}';k='f33'+case;mode=z.mode;cold=mode=='cold_restore';pfx='COLD' if cold else 'WARM';runmode='cold' if cold else 'warm';P=R/f'pending-candidates/wave29-full33-v4-{k}-source-only';A=D/f'_appdata_ixray_wave29_uiprofile_{k}v4a01'
 idx=get(Q/'FULL33_V4_ORACLE_TARGETED_SOURCE_ONLY_FIXTURE_INDEX.json','7838d5b17b578a349bac571481cfdc29143d94268c8deb7774578abd4d341243');row=next(x for x in idx['cases'] if x['case']==c);mfile=P/'manifest.binary_bound.sealed.json';manifest=get(mfile);need(manifest['source_only_manifest_sha256']==row['sha256'] and manifest['all16_source_index_sha256']=='7838d5b17b578a349bac571481cfdc29143d94268c8deb7774578abd4d341243' and manifest['actual_full33_native_stage']['all58_rehashed'] and manifest['actual_full33_native_stage']['exact_source_manifest_sha256']=='bcb3abd5ed010933646d3ef9ad2e67fca9ac490bc157d61180f74294003b107a' and 'v4' in manifest['future_actual_full33_bin'].lower(),'foreign actual V4 final manifest')
 # Receipt names already established by actual runner. No guessing later diagnostic presence.
 rname=f'WAVE29_FULL33_V4_F33{case}_{pfx}_NATIVE_'+('PERSIST_RESTORE' if cold else 'CANCEL_APPLY')+'_ATLAS_RAW_CFG_PASS.json'
 N=R/'docs'/rname;n=get(N,z.native_sha);need(n.get('manifest',{}).get('sha256')==sha(mfile),'native receipt bound to wrong manifest')
 off=n['native_official'];need(off['frames']==300 and off['errors']==0 and off['exit_code']==0 and off['natural_exit'],'official native fail')
 run=R/f'.local/reports/runtime/wave29-full33-v4-{k}-{runmode}-a01-run-status.json';st=get(run);need(st['mode']==mode and st['exit_code']==0 and st['natural_exit'] and st['remaining_engine_pids']==[] and st['normal_a01_empty'],'native process terminal/scope mismatch')
 need(st['source_seed_sha256']==st['copy_seed_sha256']==manifest['seed']['sha256'],'source/copy seed changed')
 p=A/'op22_uiprofile_p0.probe';pr=rec(p);data=p.read_bytes()
 native=verify(Q/'verify_full33_v4_oracle_native_evidence.py','--case',str(z.case),'--mode',mode,'--probe-sha',pr['sha256']);need(native['case']==c and native['mode']==mode,'independent native probe mismatch')
 sv={a['name']:a['sha256'] for a in st['save_files']};bp=sv[f'ui_profile_{mode}_before.scop'];ap=sv[f'ui_profile_{mode}_after.scop']
 V=P/f'verify_{k}_native_custody.py';C=P/f'verify_{k}_user_ltx.py'
 raw=verify(V,'--bin',manifest['future_actual_full33_bin'],'--mode',mode,'--before-sha',bp,'--after-sha',ap);cfg=verify(C,mode,'--final-sha',st['user_final_sha256'])
 need(raw['before']['owned']==raw['after']['owned']==raw['seed']['owned'] and len(raw['after']['owned'])==17 and raw['after']['quick']['refs']==[None]*5,'actual raw custody/ref invariant failed')
 need(cfg['actual']['g_current_hud']==('default_hud' if cold else manifest['target_pair'][0]) and cfg['actual']['g_current_inventory']==('default_medium' if cold else manifest['target_pair'][1]),'actual cfg pair mismatch')
 pngs=sorted((A/'screenshots').glob('*.png'),key=lambda p:p.stat().st_ctime);offset=11 if cold else 0;expected=6 if cold else 10
 need(len(pngs)==offset+expected+1 and len(st['native_png_files'])==len(pngs),'actual PNG set count mismatch')
 prior=None
 if cold:
  pp=R/'docs'/f'WAVE29_FULL33_V4_F33{case}_WARM_ACTUAL_VISUAL_RAW_CFG_VERIFIED.json';warm=get(pp);need(warm['status'].startswith('PASS_F33_') and warm['natural_exit'] and warm['official_measured_frames']==300 and warm['official_errors']==0,'prior exact warm visual not passed')
  need(hashlib.sha256(data[:warm['probe']['bytes']]).hexdigest()==warm['probe']['sha256'],'prior warm probe prefix changed')
  need(sha(pngs[0])==warm['native_autopause_png']['sha256'],'old autopause changed')
  for old,x in zip(pngs[1:11],warm['captures']):need(sha(old)==x['sha256'],'prior warm image changed')
  for name in ('before','after'):need(sha(A/'savedgames'/f'ui_profile_warm_{name}.scop')==warm['raw_result'][name],'old actual warm save changed')
  prior=rec(pp)
 review=get(z.review_json);need(review['case']==c and review['mode']==mode and review.get('reviewer') and len(review['captures'])==expected,'explicit visual reviewer metadata missing')
 notes={x['label']:x for x in review['captures']};need(len(notes)==expected,'duplicate reviewed labels');need(set(notes)=={x['label'] for x in native['native_capture_markers']},'manual review label count/set mismatch')
 screens=[]
 for i,(p,x) in enumerate(zip(pngs[offset+1:],native['native_capture_markers'])):
  b=p.read_bytes();need(b[:8]==b'\x89PNG\r\n\x1a\n' and struct.unpack('>II',b[16:24])==(1920,1080),'foreign screenshot dimensions')
  h=hashlib.sha256(b).hexdigest();nt=notes[x['label']];need(h==st['native_png_files'][offset+1+i]['sha256']==nt['sha256'],'actual screenshot not exact reviewed bytes')
  need(0<=p.stat().st_ctime-x['epoch']<=3,'actual screenshot time mismatch')
  need(nt['visual_reviewed'] is True and isinstance(nt['visual_observation'],str) and len(nt['visual_observation'].strip())>=20,'missing actual positive visual review note')
  screens.append({**x,**rec(p),'native_dimensions':[1920,1080],'visual_reviewed':True,'visual_observation':nt['visual_observation']})
 need(len(screens)==expected and len({x['frame'] for x in screens})==expected,'native marker cardinality')
 result=dict(status=f'PASS_F33_{case}_{pfx}_ACTUAL_NATIVE_VISUAL_ATLAS_'+('PERSIST_RESTORE' if cold else 'SELECTOR')+'_RAW_CFG',scope=review['scope'],reviewer=review['reviewer'],manual_review=rec(z.review_json),native_manifest=rec(mfile),warm_visual_receipt=prior,native_receipt=rec(N),run_status=rec(run),probe=pr,run_pid=st['pid'],elapsed_seconds=st['elapsed_seconds'],natural_exit=True,official_measured_frames=300,official_errors=0,parser=rec(Q/'verify_full33_v4_oracle_native_evidence.py'),native_parser_result=native,raw_verifier=rec(V),raw_result=dict(status=raw['status'],seed=raw['seed']['sha256'],before=raw['before']['sha256'],after=raw['after']['sha256'],owned_count=17,refs=raw['after']['quick']['refs']),cfg_verifier=rec(C),cfg_result=cfg,native_autopause_png=rec(pngs[offset]),captures=screens,cold_restore='same exact warm cfg/profile persisted and restored' if cold else 'GO only on parent release',warm_prefix_and_11_images_and_named_saves_unchanged=cold,cold_message_native_constructor_separate_required=bool(row['cold_message_window']))
 clock=next(x for x in screens if x['label']==('baseline_hud' if cold else 'apply_hud'))
 comp=Q/'compare_f3311_oracle_clock_actual_pixels_aspect_v2.py';need(sha(comp)=='60a05cc62ae9015ef40aeee2ea6493253643f7f3805efaacde1aa0dc73d2ba17','foreign exact aspect comparator')
 pix=verify(comp,'--mode',mode,'--candidate-png',clock['path'],'--candidate-sha',clock['sha256'],'--candidate-alias',manifest['aliases']['app'])
 need(pix['candidate_png_sha256']==clock['sha256'] and pix['old_regions']['clock_union_both_source_bounds']['authored_yellow_pixels']==0 and pix['candidate_regions']['clock_union_both_source_bounds']['authored_yellow_pixels']>0 and max(pix['candidate_regions'][k]['authored_yellow_pixels'] for k in ('clock_fallback_16_full','clock_aspect_16x9_full'))>0,'actual Oracle V4 clock remains blank within both original aspect bounds')
 need(review.get('oracle_clock_visible_and_legible') is True and review.get('oracle_map_health_ammo_refs_unchanged_reviewed') is True,'explicit Oracle clock and control visual review required')
 result.update(oracle_clock_actual_pixel_comparison=pix,oracle_clock_actual_visible_legible=True,oracle_map_health_ammo_refs_unchanged_reviewed=True,oracle_aspect_path_measured=False)
 out=R/'docs'/f'WAVE29_FULL33_V4_F33{case}_{pfx}_ACTUAL_VISUAL_RAW_CFG_VERIFIED.json'
 if z.emit:
  need(not out.exists(),'refusing to overwrite immutable visual receipt');out.write_text(json.dumps(result,ensure_ascii=True,indent=2)+'\n',encoding='ascii');print(out,sha(out))
 else: print(json.dumps({'status':'PASS_EXACT_VISUAL_RECEIPT_PREFLIGHT_ONLY_NOT_EMITTED','case':c,'mode':mode,'captures':expected,'native_sha256':z.native_sha,'final_output':str(out)},ensure_ascii=True))
if __name__=='__main__':main()

