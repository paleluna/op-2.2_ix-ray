"""Read-only independent P1 HUD actual native widget + exact official DeviceFrame/TGA join.
No game launch, no state writes, no rendering or visual automatic claim.
"""
import argparse,pathlib,re,json,hashlib,csv,math,struct
H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
SEED={'cordon':'88b691d1b99f849283d31b03549ccd0803f154fef389a941bb109a08128081b9','exo':'6d63bfbf98193b8227c500e8e4fea0433874245a6d0834a17053da052853c54c'}
SCALE={'red_2':(1035,965,1232,979),'green_2':(1035,986,1232,1000),'yellow_2':(1035,1007,1232,1021),'red_3':(1119,697,1133,894),'green_3':(1140,697,1154,894),'yellow_3':(1161,697,1175,894),'red_21':(1035,902,1224,915),'green_21':(1035,923,1224,936),'yellow_21':(1035,944,1224,957)}
f32=lambda v:struct.unpack('<f',struct.pack('<f',float(v)))[0]
def read(p,expected):
 assert H(p)==expected and p.stat().st_size>0,(p,'authorized actual hash differs')
 return p.read_bytes().decode('cp1251',errors='replace')
def fields(s,tag):
 tail=s.split(tag+' ',1)[1]
 found=list(re.finditer(r'(?:^| )([a-z_0-9]+)=',tail))
 d={}
 for i,m in enumerate(found):
  k=m.group(1); assert k not in d
  end=found[i+1].start() if i+1<len(found) else len(tail)
  d[k]=tail[m.end():end].rstrip()
 return d
def integer(d,k):return int(d[k])
def number(d,k):
 v=float(d[k]);assert math.isfinite(v),(k,v);return v
def rows(s,tag):return [fields(l,tag) for l in s.splitlines() if tag+' ' in l]
def expected_warning(value,thr):
 a=[f32(x) for x in thr];value=f32(value)
 if value<a[0]:return None
 t=max(x for x in a if x<=value)
 f=f32(f32(2*f32(t-a[0]))/f32(a[-1]-a[0]))
 r=int(max(0,min(255,f32(255*f))));g=int(max(0,min(255,f32(255*f32(2-f)))))
 return (255<<24)|(r<<16)|(g<<8)
def warning(d,color):
 assert integer(d,'exists')==1
 if color is None:
  assert integer(d,'shown')==0 and integer(d,'member_count')==0 and integer(d,'color_valid')==0
 else:
  assert integer(d,'shown')==1 and integer(d,'member_count')==1 and integer(d,'ancestor')==1 and integer(d,'color_valid')==1
  assert int(d['color'],16)==color,(d['name'],d['color'],hex(color))
def tga_proof(path,w,h):
 raw=path.read_bytes();assert len(raw)==18+w*h*4 and raw[2]==2 and raw[16]==32 and struct.unpack_from('<HH',raw,12)==(w,h)
 return {'path':str(path),'sha256':hashlib.sha256(raw).hexdigest(),'bytes':len(raw),'width':w,'height':h}
def main():
 a=argparse.ArgumentParser();a.add_argument('--mode',choices=SEED,required=True);a.add_argument('--native-log',type=pathlib.Path,required=True);a.add_argument('--lua-probe',type=pathlib.Path,required=True);a.add_argument('--csv',type=pathlib.Path,required=True);a.add_argument('--seed-copy',type=pathlib.Path,required=True);a.add_argument('--expected-native-log-sha',required=True);a.add_argument('--expected-lua-probe-sha',required=True);a.add_argument('--expected-csv-sha',required=True);a.add_argument('--official-exit-receipt',type=pathlib.Path,required=True);a.add_argument('--expected-official-receipt-sha',required=True);X=a.parse_args()
 assert H(X.seed_copy)==SEED[X.mode] and H(X.official_exit_receipt)==X.expected_official_receipt_sha
 official=json.loads(X.official_exit_receipt.read_bytes())
 native_status=official.get('native_official',official.get('official_run_status',official))
 assert native_status.get('natural_exit') is True and native_status.get('exit_code')==0,('actual native completion not natural zero',native_status)
 if 'frames' in native_status or 'measured_frames' in native_status:assert native_status.get('frames',native_status.get('measured_frames'))==360
 if 'errors' in native_status:assert native_status['errors']==0
 if 'remaining_engine_pids' in native_status:assert native_status['remaining_engine_pids']==[]
 if 'source_seed_sha256' in native_status:assert native_status['source_seed_sha256']==SEED[X.mode]
 if 'copy_seed_sha256' in native_status:assert native_status['copy_seed_sha256']==SEED[X.mode]
 native=read(X.native_log,X.expected_native_log_sha);lua=read(X.lua_probe,X.expected_lua_probe_sha);read(X.csv,X.expected_csv_sha)
 assert '[autotest] frames=360 errors=0' in native and '[autotest] RESULT: PASS' in native
 assert not any(v in native for v in ('[LUA] Error','FATAL ERROR','Unknown command: crash')) and 'INCONCLUSIVE' not in lua
 with X.csv.open(encoding='ascii',newline='') as f:raw=list(csv.DictReader(f))
 assert len(raw)==360 and [int(x['frame']) for x in raw]==list(range(360))
 index={int(x['device_frame']):int(x['frame']) for x in raw};assert len(index)==360
 ready=rows(lua,'P1_LUA_READY');assert len(ready)==1 and ready[0]['mode']==X.mode;rf=integer(ready[0],'frame')
 L=rows(lua,'P1_LUA_READBACK');assert len(L)>=2 and len({integer(q,'frame') for q in L})==len(L)
 for q in L:
  assert q['mode']==X.mode and integer(q,'actor')==0 and integer(q,'detector')==65535 and integer(q,'belt')==0
  assert integer(q,'persistent')==(17 if X.mode=='cordon' else 5) and integer(q,'outfit')==(65535 if X.mode=='cordon' else 1189)
  if X.mode=='exo':assert abs(number(q,'exo_charge')-.8)<.004
 scale=rows(lua,'P1_SCALE_ATLAS');assert len(scale)==9 and len({z['id'] for z in scale})==9
 for z in scale:
  assert z['file']=='ui\\ui_inventory2' and tuple(map(int,z['rect'].split(',')))==SCALE[z['id'][len('ui_scale_'):]]
 U=rows(native,'P1_WIDGET_UPDATE');F=rows(native,'P1_WIDGET_FIELD');C=rows(native,'P1_WIDGET_CONTENT');D=rows(native,'P1_WIDGET_DRAW')
 assert 1<=len(U)<=8 and len({(integer(x,'seq'),integer(x,'frame')) for x in U})==len(U)
 def unique(q,tag,k):
  out={}
  for z in q:
   t=(integer(z,'seq'),integer(z,'frame'))+((z[k],) if k else ());assert t not in out,(tag,t);out[t]=z
  return out
 fm=unique(F,'field','name');cm=unique(C,'content',None);dm=unique(D,'draw',None);valid=[];ignored=[]
 for q in U:
  seq,frame=integer(q,'seq'),integer(q,'frame');key=(seq,frame)
  if frame<rf or frame not in index or key not in dm:
   ignored.append({'seq':seq,'frame':frame,'reason':'pre-ready/no exact official same-frame draw CSV'});continue
  assert key in cm;content=cm[key];draw=dm[key];assert draw['profile']==q['profile']=='cop' and integer(draw,'actor')==0 and integer(draw,'normal_draw_completed')==1
  assert integer(q,'actor')==0 and integer(q,'detector')==65535 and integer(q,'detector_owned')==0 and integer(q,'belt_items')==integer(q,'belt_counted')==integer(q,'belt_artefacts')==0 and number(q,'belt_add')==0
  cap=number(q,'inventory_base');total=number(q,'total_weight');read_sum=number(q,'read_sum');assert cap>0 and total>=0 and read_sum>=0 and integer(q,'items')==integer(q,'counted') and integer(q,'skipped')==0
  assert integer(q,'outfit_slot')==(65535 if X.mode=='cordon' else 1189)
  assert integer(q,'outfit_present')==integer(q,'exo')==integer(q,'installed')==(0 if X.mode=='cordon' else 1)
  if X.mode=='exo':
   assert q['battery_section']=='akkumulytor' and abs(number(q,'charge')-.8)<.004 and abs(number(q,'outfit_condition')-1)<.00001
  denominator=cap+number(q,'outfit_add2')*number(q,'outfit_condition')+number(q,'belt_add');assert denominator>0
  ratio=total*100/denominator
  assert number(content,'bar_target')==0 and number(content,'range_min')==0 and number(content,'range_max')==100 and integer(content,'compass')==0
  assert q['game'][:5]==content['clock_text'] and re.fullmatch(r'\d{2}:\d{2}',content['clock_text'])
  rad=f32(number(q,'radiation')); ex=number(q,'charge');assert rad>=0
  prev=bool(integer(content,'danger_before'));expected= False if rad<f32(.1) else False if float(rad)>=.7 else prev
  assert bool(integer(content,'danger_after'))==expected
  for name in ('clock','radiation_root','radiation_bar','radiation_danger','radiation_icon','weight','exo'):assert key+(name,) in fm
  for name in ('clock','radiation_root','radiation_bar'):
   f=fm[key+(name,)];assert integer(f,'exists')==1 and integer(f,'direct')==1
  danger=fm[key+('radiation_danger',)];assert integer(danger,'exists')==1 and bool(integer(danger,'shown'))==expected
  warning(fm[key+('radiation_icon',)],None);warning(fm[key+('weight',)],expected_warning(ratio,[100,103,105,107]));warning(fm[key+('exo',)],None if X.mode=='cordon' else expected_warning(1-ex,[.8,.84,.88,.92,.96]))
  w,h=map(int,q['target'].split('x'));assert (w,h)==(1920,1080)
  shot=X.csv.parent/f'autotest_{index[frame]:04d}.tga';assert shot.is_file(),shot
  valid.append({'seq':seq,'device_frame':frame,'official_csv_frame':index[frame],'clock':content['clock_text'],'radiation':rad,'actual_total':total,'independent_item_sum':read_sum,'native_base':cap,'display_capacity':denominator,'weight_ratio':ratio,'source_charge':ex,'expected_danger':expected,'screenshot':tga_proof(shot,w,h)})
 assert len(valid)>=2,('no two exact same-frame native widget+draw+TGA matches after actual readiness',valid,ignored)
 assert H(X.seed_copy)==SEED[X.mode] and H(X.native_log)==X.expected_native_log_sha and H(X.lua_probe)==X.expected_lua_probe_sha and H(X.csv)==X.expected_csv_sha
 mass_cache_consistent=all(abs(q['actual_total']-q['independent_item_sum'])<.02 for q in valid);status='P1_ACTUAL_NATIVE_WIDGET_READBACK_SCALE_PASS_VISUAL_REVIEW_REQUIRED' if mass_cache_consistent else 'PARTIAL_ACTUAL_WIDGET_READBACK_PASS_MASS_CACHE_DIAGNOSTIC_MISMATCH';clock_changed=len({q['clock'] for q in valid})>1;print(json.dumps({'status':status,'mode':X.mode,'clock_transition_observed':clock_changed,'clock_transition_status':'PASS' if clock_changed else 'PARTIAL_NO_NATURAL_MINUTE_TRANSITION','mass_cache_consistent_diagnostic':mass_cache_consistent,'native_matches':valid,'ignored_samples':ignored,'actual_scale_count':9,'seed_sha256':SEED[X.mode],'official_exit_receipt_sha256':X.expected_official_receipt_sha,'scope':'Same-frame native getter + actual draw + official TGA exact indexed file only. Visual review still required, no positive detector/belt/hazard or full campaign claim.'},indent=2))
if __name__=='__main__':main()
