#!/usr/bin/env python3
"""Append-only independent actual targeted Oracle V4 phase receipts; reads immutable archives, never stages/launches."""
from pathlib import Path
import hashlib,json,re,csv,struct,datetime
R=Path('C:/git/op-2.2_ix-ray');P=R/'pending-candidates/wave29-full-roster-qualification-plan';OUT=P/'FULL33_ACTUAL_RUNTIME_MATRIX.jsonl';h=lambda b:hashlib.sha256(b).hexdigest();fh=lambda p:h(p.read_bytes());j=lambda p:json.loads(p.read_text(encoding='utf-8-sig'));ref=lambda p:{'path':p.relative_to(R).as_posix(),'sha256':fh(p),'bytes':p.stat().st_size};line=lambda q:json.dumps(q,ensure_ascii=True,separators=(',',':'),sort_keys=True).encode('ascii')+b'\n'
idx=P/'FULL33_ALL16_SOURCE_ONLY_FIXTURE_INDEX.json';bind=P/'ALL16_BINARY_BOUND_INDEPENDENT_REVIEW_VERIFIED.json';timing=P/'FULL33_ALL16_ACTUAL_BIN_BOUND_TIMING_PLAN_V1.json';matrix=P/'ORIGINAL_PROFILE_33_EXPECTED_NATIVE_MATRIX.json';assert fh(idx)=='d6772545b9371e351f337fd4224888472e0cbd07bffc7a909dd22ed736a04a0f' and fh(bind)=='ce7cef102cace030377fe86b2579410f7d5815fd3dffc981aaae4d11a3e8c98d' and fh(timing)=='b8068f4a6d9912e97cbb9d5ce09bf6772f88b053a27b7623480062540860318f';A={x['profile']:x['atlas'] for x in j(matrix)['profiles'] if x['kind']=='huds'};cases={x['case']:x for x in j(idx)['cases']};binds={x['case']:x for x in j(bind)['case_records']};head={'event':'HEADER','status':'FULL33_NORMAL_CANONICAL_HOLD','source_index':ref(idx),'binary_bound_review':ref(bind),'timing_plan':ref(timing),'original_expected_matrix':ref(matrix),'scope':'Actual warm/cold native+raw+cfg+visual phase proof only. Empty quick refs preserved; no nonempty assignment/physical SDL/full campaign claim. Message observer cases must be separately qualified; no normal registration until all required proof and root GO.'}
# Targeted V4 Oracle only. V2/V3 history remains byte-exact and append-only.
import argparse
ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--actual-manifest-sha',required=True);ap.add_argument('--actual-bin-stage-sha',required=True);args=ap.parse_args()
assert re.fullmatch('[a-f0-9]{64}',args.actual_manifest_sha) and re.fullmatch('[a-f0-9]{64}',args.actual_bin_stage_sha)
idx4=P/'FULL33_V4_ORACLE_TARGETED_SOURCE_ONLY_FIXTURE_INDEX.json';assert fh(idx4)=='7838d5b17b578a349bac571481cfdc29143d94268c8deb7774578abd4d341243'
cases={x['case']:x for x in j(idx4)['cases']};assert set(cases)=={'F33-11'};entry=cases['F33-11'];source=R/entry['manifest'];assert fh(source)==entry['sha256']=='091c8a0ecbe5523c7ed1158e442492e96ca7b811b41ba1acc19cc967ec3365b1'
bound=source.parent/'manifest.binary_bound.sealed.json';assert fh(bound)==args.actual_manifest_sha;bind4=j(bound);assert bind4['source_only_manifest_sha256']==entry['sha256'] and bind4['targeted_v4_source_index_sha256']==fh(idx4) and bind4['actual_full33_native_stage']['all58_rehashed'] and bind4['actual_full33_native_stage']['sha256']==args.actual_bin_stage_sha and bind4['actual_full33_native_stage']['exact_source_manifest_sha256']=='bcb3abd5ed010933646d3ef9ad2e67fca9ac490bc157d61180f74294003b107a';stage=Path(bind4['actual_full33_native_stage']['path']);assert stage.is_file() and fh(stage)==args.actual_bin_stage_sha
control=Path(bind4['actual_full33_gateoff_receipt']['path']);assert control.is_file() and fh(control)==bind4['actual_full33_gateoff_receipt']['sha256'];assert j(control)['status'].upper().find('PASS')>=0
def check_ref(v):
 p=R/v['path'];assert p.exists() and fh(p)==v['sha256'] and p.stat().st_size==v['bytes']
old=OUT.read_bytes() if OUT.exists() else b'';existing=[json.loads(l) for l in old.splitlines()];assert not old or existing[0]==head
for row in existing[1:]:
 for k in ('native','visual','raw','cfg','run_status','probe_archive','partial_receipt','stage_archive'):
  if k in row:check_ref(row[k])
seen={(r.get('case'),r.get('phase'),r.get('event'),r.get('native',r.get('partial_receipt',{})).get('sha256')) for r in existing[1:]};new=[]
for case,entry in cases.items():
 tag=case.replace('-','');target=entry['target_pair'];base=['default_hud','default_medium'];manifest=R/entry['manifest'];manifest=manifest.parent/'manifest.binary_bound.sealed.json';assert fh(manifest)==args.actual_manifest_sha;expected_manifest=fh(manifest)
 for phase in ('warm','cold'):
  stem=f'WAVE29_FULL33_V4_{tag}_{phase.upper()}';native=R/'docs'/(stem+('_NATIVE_CANCEL_APPLY_ATLAS_RAW_CFG_PASS.json' if phase=='warm' else '_NATIVE_PERSIST_RESTORE_ATLAS_RAW_CFG_PASS.json'));visual=R/'docs'/(stem+'_ACTUAL_VISUAL_RAW_CFG_VERIFIED.json');partial_visual=R/'docs'/(stem+'_ACTUAL_VISUAL_RAW_CFG_PARTIAL.json');is_partial=not visual.exists() and partial_visual.exists() and native.exists();visual=partial_visual if is_partial else visual;
  # Record explicit immutable partial receipts only, never infer from absence or active run.
  for partial in sorted((R/'docs').glob(stem+'*PARTIAL*.json')):
   if partial==partial_visual and native.exists():continue
   q=j(partial);status=str(q.get('status',''));key=(case,phase,'ACTUAL_PARTIAL',fh(partial));
   if ('PARTIAL' in status.upper() or 'INCONCLUSIVE' in status.upper() or 'FAIL' in status.upper()) and key not in seen:
    new.append({'event':'ACTUAL_PARTIAL','variant':'V4','case':case,'phase':phase,'status':status,'partial_receipt':ref(partial),'normal_qualification':False});seen.add(key)
  if not(native.exists() and visual.exists()):continue
  event='ACTUAL_PHASE_PARTIAL_VISUAL' if is_partial else 'ACTUAL_PHASE_PASS';key=(case,phase,event,fh(native));
  if key in seen:continue
  n=j(native);v=j(visual);assert 'PASS' in n['status'] and v['status'].startswith('PARTIAL' if is_partial else 'PASS');assert n['manifest']['sha256']==expected_manifest and v['native_manifest']['sha256']==expected_manifest and v['native_receipt']['sha256']==fh(native);official=n['native_official'];assert official['frames']==300 and official['errors']==0 and official['exit_code']==0 and official['natural_exit'] and v['official_measured_frames']==300 and v['official_errors']==0 and v['natural_exit'];arch=Path(n['archive']);assert arch.is_relative_to(R/'.local/reports/runtime') and arch.exists()
  for rec in n['records']:
   q=Path(rec['path'])
   if not(q.is_file() and q.stat().st_size==rec['bytes'] and fh(q)==rec['sha256']):
    candidates=[f for f in arch.rglob(q.name) if f.is_file() and f.stat().st_size==rec['bytes'] and fh(f)==rec['sha256']]
    assert len(candidates)==1,(q,candidates)
  p=arch/'op22_uiprofile_p0.probe';rawprobe=p.read_bytes();assert h(rawprobe)==v['probe']['sha256'];probe=rawprobe;prefix=0
  if phase=='cold':
   w=R/'.local/reports/runtime'/f'wave29-full33-v4-{tag.lower()}-warm-a01-evidence'/'op22_uiprofile_p0.probe';wb=w.read_bytes();assert rawprobe.startswith(wb) and n['warm_probe_prefix_exact'];prefix=len(wb);probe=rawprobe[prefix:]
  text=probe.decode('ascii');mode='warm' if phase=='warm' else 'cold_restore';assert ('P0_MODE '+mode) in text and 'P0_INCONCLUSIVE' not in text;assert ('PASS_WARM_CANCEL_APPLY' if phase=='warm' else 'PASS_COLD_PERSIST_RESTORE') in text
  counts={};rowtotal=0;observations=0
  for l in text.splitlines():
   if not l.startswith('F33_ATLAS_REGISTRY'):continue
   m=re.fullmatch(r'F33_ATLAS_REGISTRY case=(F33-\d\d) phase=(\w+) frame=(\d+) profile=(\w+) path=([^ ]+) count=(\d+) rows=(.+)',l);assert m,l[:100];cid,ph,frame,pf,path,nn,data=m.groups();assert cid==case and pf in (target[0],base[0]);expected=A[pf];assert path==expected['actual_expected_unique'].lower();d={}
   for item in data.split(';'):
    k,q=item.split(':');assert k not in d;d[k]=[float(y) for y in q.split(',')]
   assert d==expected['all_original_rects'] and len(d)==int(nn);counts[pf]=counts.get(pf,0)+1;rowtotal+=len(d);observations+=1
  assert rowtotal==n['registry_total_rows'] and observations==len(n['native_registry_actual_rows']) and set(counts)=={target[0],base[0]};raw=arch/'VERIFY_RAW_CUSTODY.json';cfg=arch/'VERIFY_CFG_PASS.json';r=j(raw);c=j(cfg);assert r['status'].startswith('PASS') and c['status'].startswith('PASS');assert r['before']['owned']==r['after']['owned'] and len(r['before']['owned'])==17 and r['before']['placement']==r['after']['placement'] and r['before']['quick']==r['after']['quick'];assert c['actual']==n['cfg'];want=target if phase=='warm' else base;assert c['actual']['g_current_hud']==want[0] and c['actual']['g_current_inventory']==want[1] and c['actual']['hud_art_panel_visible']=='on' and c['actual']['g_artefacts_on_hud']=='true';assert v['cfg_result']['sha256']==n['cfg_native_final_sha256']==c['sha256'];assert v['raw_result']['owned_count']==17 and v['raw_result']['before']==r['before']['sha256'] and v['raw_result']['after']==r['after']['sha256']
  shots={fh(q):q for q in (arch/'screenshots').glob('*.png')};caps=v['captures'];assert len(caps)==(10 if phase=='warm' else 6)
  for cap in caps:
   q=shots[cap['sha256']];assert cap['visual_reviewed'] and q.stat().st_size==cap['bytes'] and struct.unpack('>II',q.read_bytes()[16:24])==(1920,1080)
  run=next(arch.glob('*-run-status.json'));assert fh(run)==v['run_status']['sha256'];runj=j(run);assert runj['natural_exit'] and runj['exit_code']==0 and not runj['remaining_engine_pids'] and runj.get('official_frames',300)==300 and runj.get('official_errors',0)==0; logs=list((arch/'logs').glob('*.log')); matching=[log for log in logs if b'[autotest] frames=300 errors=0' in log.read_bytes() and b'[autotest] RESULT: PASS' in log.read_bytes()];assert len(logs)==len(matching)==1;csvp=arch/'logs/autotest.csv';frames=list(csv.DictReader(csvp.open()));assert len(frames)==300;first=int(frames[0]['device_frame']);last=int(frames[-1]['device_frame']);assert last>=first
  stp=next(arch.glob('*-stage.json'));st=j(stp);bm=j(manifest);assert st['manifest_sha256']==expected_manifest and st['bin_stage_sha256']==args.actual_bin_stage_sha and st['aliases']==bm['aliases']
  assert st['V4_sole_navigation_gate_exact'] and st['V4_overlay_sha256']=='964fcc5140deb48e366f39515f2157b3c4228b9d79e2be9c2aff5f5e4615dcc5'
  v3overlay='0b7ad0a9aab3f4b5bc6bff1bca43e36f71bfa62550d392930ac13c8906a6c7c4'
  if phase=='warm':assert st['V3_overlay_sha256']==v3overlay and st['V3_sole_layer_gate_exact']
  else:
   # Cold stage omits duplicate V3 overlay field; bind exact confirmed warm stage/receipts and directly rehash unchanged same isolated config, including both gates.
   wr=next(q for q in existing[1:] if q.get('variant')=='V4' and q.get('case')==case and q.get('phase')=='warm' and q.get('event')=='ACTUAL_PHASE_PASS');warmstage=j(R/wr['stage_archive']['path']);assert fh(R/wr['stage_archive']['path'])==wr['stage_archive']['sha256'] and warmstage['V3_overlay_sha256']==v3overlay and warmstage['V3_sole_layer_gate_exact'];assert st['warm_native_receipt_sha256']==wr['native']['sha256'] and st['independent_visual_sha256']==wr['visual']['sha256'] and warmstage['aliases']==st['aliases'] and warmstage['config']==[st['config_count'],st['config_canonical_sha256']]
   D=Path('C:/project/\u041e\u041f-2.2. dev');cr=D/bm['aliases']['configs'];data={q.relative_to(cr).as_posix():fh(q) for q in cr.rglob('*') if q.is_file()};canon=h(json.dumps(dict(sorted(data.items())),ensure_ascii=False,separators=(',',':')).encode());assert len(data)==5675 and canon==st['config_canonical_sha256']==bm['target_config']['canonical_sha256'];sys=(cr/'system.ltx').read_bytes();assert h(sys)=='10399a1d0e13eeac7a512f2415c1d512d90d071a382ce778df7186c74df2a89f' and b'legacy_ui_profile_weapon_layer_order = true' in sys and b'legacy_ui_profile_navigation_draw_order = true' in sys
  if phase=='warm':assert st['config']==[bm['target_config']['count'],bm['target_config']['canonical_sha256']] and st['scripts']==[bm['target_scripts']['count'],bm['target_scripts']['canonical_sha256']]
  else:assert st['config_count']==bm['target_config']['count'] and st['config_canonical_sha256']==bm['target_config']['canonical_sha256'] and st['scripts_count']==bm['target_scripts']['count'] and st['scripts_canonical_sha256']==bm['target_scripts']['canonical_sha256']
  row={'event':event,'variant':'V4','visual_status':v['status'],'visual_scope':v['scope'],'case':case,'phase':phase,'selected_final_pair':want,'official':official,'native':ref(native),'visual':ref(visual),'raw':ref(raw),'cfg':ref(cfg),'run_status':ref(run),'probe_archive':ref(p),'native_registry_total_rows':rowtotal,'native_registry_observations':observations,'native_registry_profiles':counts,'actual_visual_captures':len(caps),'last_actual_capture_frame':max(q['frame'] for q in caps),'first_measured_device_frame':first,'last_measured_device_frame':last,'warm_prefix_bytes':prefix,'raw_owned_count':17,'raw_five_refs_preserved':True,'exact_cfg':c['actual'],'native_manifest_sha256':expected_manifest,'v4_source_index':ref(idx4),'v4_binary_bound_manifest':ref(bound),'v4_actual_bin_stage':ref(stage),'v4_gateoff_receipt':ref(control),'stage_archive':ref(stp),'v4_exact_gate_config_sha256':bm['target_config']['canonical_sha256'],'message_cold_actual_proof_required':entry.get('cold_message_window') is not None,'message_cold_proof_this_pure_phase':False,'normal_qualification':False};new.append(row);seen.add(key);print(case,phase,event,'rows',rowtotal,'visual',len(caps))
assert old, "V2 append-only header and prior evidence required"
assert not OUT.exists() or OUT.read_bytes()==old
if new:
 with OUT.open('ab') as f:f.write(b''.join(line(q) for q in new))
 assert OUT.read_bytes().startswith(old)
print('matrix SHA',fh(OUT),'entries',len(OUT.read_bytes().splitlines())-1,'added',len(new)-(not old))
