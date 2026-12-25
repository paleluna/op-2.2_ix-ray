from pathlib import Path
import argparse,hashlib,json,math,importlib.util
R=Path(__file__).resolve().parents[2];Q=Path(__file__).parent;D=next(x for x in Path(r'C:\project').iterdir() if x.name.endswith('. dev'))
def need(x,m):
 if not x:raise ValueError(m)
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
p=Q/'compare_f3301_v2_v3_actual_ammo_pixels.py';need(h(p)=='07e3ab6fae861e530f18c9bbf718359ac4351017de09d006a20194ebc8907312','foreign lossless decoder')
spec=importlib.util.spec_from_file_location('op22_png_readonly',p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
olds={'warm':'66f2ba4c9f9808800e0d04824759b563e4d8320ad3b88050d76bb229a9ec2ffb','cold_restore':'2b6fd4e02bfd63b715480520eef2518f8f18a0a8bc0c2edfb1dbf6301e814183'}
RGS={'clock_fallback_16_full':[77,606,177,622],'clock_fallback_16_digit_tight':[77,606,116,622],'clock_aspect_16x9_full':[69,603,105,619],'clock_union_both_source_bounds':[69,603,177,622],'ammo_counter':[235,721,272,751],'ammo_type':[180,690,256,707],'ammo_icon':[140,709,200,749],'health_vertical':[12,547,21,645]}
def stats(rows,r):
 a=m.stats(rows,r);x1,y1,x2,y2=a['pixel_rect'];yellow=[]
 for y in range(y1,y2):
  for x in range(x1,x2):
   red,green,blue=rows[y][3*x:3*x+3]
   if min(red,green)>=95 and abs(red-green)<=35 and min(red,green)-blue>=45:yellow.append((x,y))
 a['authored_yellow_pixels']=len(yellow);a['yellow_bbox']=None if not yellow else [min(x for x,y in yellow),min(y for x,y in yellow),max(x for x,y in yellow)+1,max(y for x,y in yellow)+1];return a
def main():
 a=argparse.ArgumentParser();a.add_argument('--mode',required=True,choices=('warm','cold_restore'));a.add_argument('--candidate-png',type=Path);a.add_argument('--candidate-sha');a.add_argument('--candidate-alias');x=a.parse_args()
 phase='WARM' if x.mode=='warm' else 'COLD';r=R/'docs'/f'WAVE29_FULL33_V3_F3311_{phase}_ACTUAL_VISUAL_RAW_CFG_PARTIAL.json';need(h(r)==olds[x.mode],'unexpected V3 actual partial receipt')
 j=json.loads(r.read_bytes());need(j['visual_hold']=='ORACLE_AUTHORED_CLOCK_BLANK' and j['official_errors']==0 and j['official_measured_frames']==300,'prior actual scope mismatch')
 q=next(c for c in j['captures'] if c['label']==('apply_hud' if x.mode=='warm' else 'baseline_hud'));v3=Path(q['path']);v=m.decode(v3,q['sha256']);old={k:stats(v,b) for k,b in RGS.items()}
 out={'status':'ACTUAL_V3_ORACLE_CLOCK_BOTH_AUTHORED_ASPECT_BOUNDS_BASELINE_READONLY_NOT_RUNTIME_FIX','mode':x.mode,'source_partial_receipt_sha256':h(r),'actual_v3_png':str(v3),'actual_v3_png_sha256':q['sha256'],'source_original_clock_local_fallback_16':[46,-11,100,16],'source_original_clock_local_aspect_16x9':[38,-14,36,16],'source_original_clock_aspect_16x9_alignment':'center','actual_runtime_aspect_path_measured':False,'source_original_map_parent_origin':[31,617],'source_original_clock_rgba':[229,229,42,180],'old_regions':old,'scope':'Same genuine seed snapshots; exact PNG raw CRC/SHA. Both authored aspect alternative regions and their union are tested; actual resolved runtime aspect path not measured. Objective yellow pixels and ammo/health controls are not automated visual judgement; no pixel-perfect or full rendering claim.'}
 if x.candidate_png:
  need(x.candidate_sha and x.candidate_alias and x.candidate_alias=='_appdata_ixray_wave29_uiprofile_f3311v4a01','new candidate exact alias/hash required')
  pp=x.candidate_png.resolve();need(pp.parent==(D/x.candidate_alias/'screenshots').resolve(),'new candidate PNG outside exact alias')
  c=m.decode(pp,x.candidate_sha);new={k:stats(c,b) for k,b in RGS.items()};out.update(status='ACTUAL_V3_TO_V4_ORACLE_CLOCK_BOTH_AUTHORED_ASPECT_BOUNDS_READONLY_PIXEL_COMPARISON_VISUAL_REVIEW_REQUIRED',candidate_png=str(pp),candidate_png_sha256=x.candidate_sha,candidate_regions=new,delta_yellow_pixels={k:new[k]['authored_yellow_pixels']-old[k]['authored_yellow_pixels'] for k in RGS})
 print(json.dumps(out,indent=2,ensure_ascii=True))
if __name__=='__main__':main()
