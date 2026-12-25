#!/usr/bin/env python3
"""Append exact V3 visual-fix comparison evidence, not an additional phase count."""
from pathlib import Path
import hashlib,json
R=Path('C:/git/op-2.2_ix-ray');P=R/'pending-candidates/wave29-full-roster-qualification-plan';OUT=P/'FULL33_ACTUAL_RUNTIME_MATRIX.jsonl';h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();j=lambda p:json.loads(p.read_text(encoding='utf-8-sig'));ref=lambda p:{'path':p.relative_to(R).as_posix(),'sha256':h(p),'bytes':p.stat().st_size};before=OUT.read_bytes();rows=[json.loads(l) for l in before.splitlines()];new=[]
for phase in ('warm','cold'):
 p=R/'docs'/f'WAVE29_FULL33_V3_F3303_{phase.upper()}_ACTUAL_AMMO_PIXEL_COMPARISON.json'
 if not p.exists():continue
 v2=next((x for x in rows if x.get('case')=='F33-03' and x.get('phase')==phase and x['event']=='ACTUAL_PHASE_PARTIAL_VISUAL' and x.get('variant')!='V3'),None)
 v3=next((x for x in rows if x.get('case')=='F33-03' and x.get('phase')==phase and x['event']=='ACTUAL_PHASE_PASS' and x.get('variant')=='V3'),None)
 if not v2 or not v3:continue
 if any(x.get('event')=='V3_VISUAL_FIX_COMPARISON' and x.get('phase')==phase and x['comparison']['sha256']==h(p) for x in rows):continue
 q=j(p);assert q['status']=='ACTUAL_V2_V3_NATIVE_PNG_READONLY_COMPARISON_VISUAL_REVIEW_REQUIRED' and q['mode']==('warm' if phase=='warm' else 'cold_restore');assert q['prior_v2_receipt_sha256']==v2['visual']['sha256'];old=j(R/v2['visual']['path']);newer=j(R/v3['visual']['path']);label='apply_hud' if phase=='warm' else 'baseline_hud';a=next(x for x in old['captures'] if x['label']==label);b=next(x for x in newer['captures'] if x['label']==label);assert a['sha256']==q['prior_v2_png_sha256'] and b['sha256']==q['v3_sha256'] and a['visual_reviewed'] and b['visual_reviewed'];assert h(Path(q['v3_png']))==q['v3_sha256'];reg=q['regions'];assert reg['health_control_red']['v2']==reg['health_control_red']['v3'];assert reg['counter_logical_narrow']['delta_bright_neutral']>0 and reg['ammo_type_logical']['delta_bright_neutral']>0 and reg['shell_icon_logical']['delta_red_orange']>0;new.append({'event':'V3_VISUAL_FIX_COMPARISON','variant':'V3','case':'F33-03','phase':phase,'comparison':ref(p),'v2_partial_receipt':v2['visual'],'v3_full_visual_receipt':v3['visual'],'actual_old_capture_sha256':a['sha256'],'actual_new_capture_sha256':b['sha256'],'actual_counter_neutral_pixels':[reg['counter_logical_narrow']['v2']['bright_neutral'],reg['counter_logical_narrow']['v3']['bright_neutral']],'actual_ammo_type_neutral_pixels':[reg['ammo_type_logical']['v2']['bright_neutral'],reg['ammo_type_logical']['v3']['bright_neutral']],'actual_shell_orange_pixels':[reg['shell_icon_logical']['v2']['red_orange'],reg['shell_icon_logical']['v3']['red_orange']],'actual_health_control_exact_statistics':True,'scope':'Same genuine selected profile/weapon/seed distinct actual processes, original layer fix objective improvement and independently reviewed visible result; not exact frame-time identity or full roster qualification. Not an additional phase count.'})
assert OUT.read_bytes()==before
if new:
 with OUT.open('ab') as f:f.write(b''.join(json.dumps(x,ensure_ascii=True,separators=(',',':'),sort_keys=True).encode()+b'\n' for x in new))
assert OUT.read_bytes().startswith(before);print('comparison append',len(new),'matrix',h(OUT))
