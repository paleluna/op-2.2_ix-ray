#!/usr/bin/env python3
"""Read-only independent FULL33 per-case native probe checker. No render, launch, or active changes."""
from pathlib import Path
import argparse,hashlib,json,re,math
R=Path(__file__).resolve().parents[2]
D=Path('C:/project/\u041e\u041f-2.2. dev')
M=R/'pending-candidates/wave29-full-roster-qualification-plan/ORIGINAL_PROFILE_33_EXPECTED_NATIVE_MATRIX.json'
INDEX=R/'pending-candidates/wave29-full-roster-qualification-plan/FULL33_V4_ORACLE_TARGETED_SOURCE_ONLY_FIXTURE_INDEX.json'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def need(x,msg):
 if not x:raise ValueError(msg)
def get(p,h):
 need(sha(p)==h,'foreign source manifest '+str(p));return json.loads(p.read_bytes())
matrix=get(M,'a2b544c1149d51fd3f0bc06517b44fddadb4ebf971c96d299b498d959cd70a8c')
index=get(INDEX,'7838d5b17b578a349bac571481cfdc29143d94268c8deb7774578abd4d341243')
prof={(x['kind'],x['profile']):x for x in matrix['profiles']};RES='1920x1080'
def bootstrap(case_index):
 global F,fixture,BASE,TARGET,APP,PROBE,CASE,case_row
 CASE=f'F33-{case_index:02d}';case_row=next(x for x in index['cases'] if x['case']==CASE)
 F=R/case_row['manifest'];fixture=get(F,case_row['sha256'])
 need(fixture['case']==CASE and fixture['target_pair']==case_row['target_pair'] and fixture['aliases']==case_row['aliases'],'case index/manifest mismatch')
 BASE=fixture['baseline_pair'];TARGET=fixture['target_pair'];APP=D/fixture['aliases']['app'];PROBE=APP/'op22_uiprofile_p0.probe'
def rect(s):
 a=[float(x) for x in s.split(',')];need(len(a)==4 and all(math.isfinite(x) for x in a),'invalid native rectangle');return a
def equal(a,b,tol=.01):
 return len(a)==len(b) and all(abs(x-y)<tol for x,y in zip(a,b))
def invrect(name):
 a=prof['inventory',name]['aspect_expected'][RES];b=a['back_texture_rect'];return a['bag_parent_rect_virtual'],[float(b['x']),float(b['y']),float(b['x'])+float(b['width']),float(b['y'])+float(b['height'])]
def report_segment(lines,mode):
 if mode=='warm':
  initial,target=BASE,TARGET
  phases=['world_start','world_start','hud_choose','inv_choose','resolve','menu_return','world_after_cancel','hud_choose','inv_choose','resolve','menu_return','world_after_apply']
  huds=[BASE[0]]*10+[TARGET[0]]*2
  pairs=[BASE,BASE,TARGET,BASE,BASE,TARGET,TARGET,TARGET]
  selectors=[('hud',TARGET[0]),('inventory',TARGET[1])]*2
  inventories=[BASE[1]]*4+[TARGET[1]]*2
  labels=fixture['native_visual_protocol']['warm']
  stages=['baseline','cancel','apply']
  terminal='PASS_WARM_CANCEL_APPLY'
 else:
  initial,target=TARGET,BASE
  phases=['world_start','world_start','hud_choose','inv_choose','resolve','menu_return','world_after_apply']
  huds=[TARGET[0]]*5+[BASE[0]]*2
  pairs=[TARGET,TARGET,BASE,BASE,BASE]
  selectors=[('hud',BASE[0]),('inventory',BASE[1])]
  inventories=[TARGET[1]]*2+[BASE[1]]*2
  labels=fixture['native_visual_protocol']['cold']
  stages=['baseline','apply']
  terminal='PASS_COLD_PERSIST_RESTORE'
 need(lines and lines[0].startswith('F33_CASE '+CASE+' '),'foreign case start')
 need(sum(x.startswith('P0_MODE '+mode) for x in lines)==1 and sum(x.startswith('P0_MODE ') for x in lines)==1,'wrong mode segment')
 need(sum(x=='P0_PROFILE_ROSTER verified=true huds=18 inventory=15' for x in lines)==1,'actual native roster absent')
 need(not any('INCONCLUSIVE' in x for x in lines),'fixture did not qualify')
 need(sum(x.startswith('P0_UI_DONE '+terminal+' ') for x in lines)==1 and sum(x.startswith('P0_UI_DONE ') for x in lines)==1,'actual terminal missing/wrong')
 need(lines[-1].startswith('P0_UI_DONE '+terminal+' ') and 'actual_original_ui_callbacks=true physical_input_proven=false' in lines[-1] and f'captures={len(labels)} ' in lines[-1],'terminal scope/capture mismatch')
 observed_atlas=[];actual_huds=[];applied_phase=[];frames=[];last_direct=None
 observed_pairs=[];selected_rows=[];screens=[];actual_bag=[];actual_back=[];state={};requests=[];published=[]
 atlas_re=re.compile(r'^F33_ATLAS_REGISTRY case=(\S+) phase=(\S+) frame=(\d+) profile=(\S+) path=(\S+) count=(\d+) rows=(.*)$')
 direct_re=re.compile(r'^P0_NATIVE_APPLIED_ATLAS profile=(\S+) path=(\S+) rect=(\S+)$')
 for line in lines:
  m=direct_re.fullmatch(line)
  if m:
   need(last_direct is None,'unpaired previous direct atlas');last_direct=m.groups();continue
  m=atlas_re.fullmatch(line)
  if m:
   case,phase,frame,hud,path,n,rows=m.groups();need(case==CASE and hud in (BASE[0],TARGET[0]),'wrong applied profile')
   a=prof['huds',hud]['atlas'];want=a['actual_expected_unique'].lower(); need(path==want,'actual unique atlas path mismatch')
   need(last_direct is not None and last_direct[:2]==(hud,path) and equal(rect(last_direct[2]),a['native_readback_ui_hud_map']),'direct native map vs registry mismatch')
   last_direct=None;seen={}
   for entry in rows.split(';'):
    k,sep,v=entry.partition(':');need(sep and k and k not in seen,'duplicate/empty registry row');seen[k]=rect(v)
   need(int(n)==a['id_count']==len(seen) and set(seen)==set(a['all_original_rects']),'native region roster mismatch')
   for k,v in seen.items():need(equal(v,a['all_original_rects'][k]),'actual original atlas rectangle mismatch '+hud+' '+k)
   frames.append(int(frame));actual_huds.append(hud);applied_phase.append(phase);observed_atlas.append(dict(profile=hud,phase=phase,frame=int(frame),path=path,count=len(seen),rows_sha256=hashlib.sha256(rows.encode()).hexdigest()))
   continue
  m=re.fullmatch(r'P0_SELECTED_PAIR hud=(\S+) inventory=(\S+)',line)
  if m:observed_pairs.append(list(m.groups()));continue
  m=re.fullmatch(r'P0_ORIGINAL_LIST_CALLBACK kind=(\S+) item=(\S+) index=(\d+) preview=(\S+) applied_unchanged=true',line)
  if m:
   k,n,index,path=m.groups();kind='huds' if k=='hud' else 'inventory';need(k in ('hud','inventory') and (kind,n) in prof,'wrong real selector')
   preview='preview' if kind=='inventory' else Path(prof[kind,n]['original_preview']['image']).stem.lower()
   need(path==f'op22_skin/{kind}/{n}/{preview}' and int(index)<(18 if k=='hud' else 15),'actual selected preview/index mismatch');selected_rows.append((k,n));continue
  m=re.fullmatch(r'P0_CAPTURE label=(\S+) frame=(\d+) prefix=(\S+) epoch=(\d+) actual_native_render_review_required=true',line)
  if m:
   label,frame,prefix,epoch=m.groups();need(prefix==f'op22_uiprofile_{mode}_{len(screens)+1}_{label}_{frame}','wrong native capture prefix/sequence marker');screens.append(dict(label=label,frame=int(frame),epoch=int(epoch)));continue
  m=re.fullmatch(r'F33_NATIVE_INVENTORY_BACK_RECT case=(\S+) profile=(\S+) rect=(\S+) actual_filename_not_exported=true',line)
  if m:
   case,n,coords=m.groups();need(case==CASE and n in (BASE[1],TARGET[1]) and equal(rect(coords),invrect(n)[1],.06),'native back actual rect mismatch');actual_back.append(n);continue
  m=re.fullmatch(r'P0_NATIVE_INVENTORY_GEOMETRY profile=(\S+) rect=(\S+) parent=(\S+)',line)
  if m:
   n,coords,parent=m.groups();need(n in (BASE[1],TARGET[1]) and parent=='op22_p0_inv_'+n and equal(rect(coords),invrect(n)[0],.06),'native bag actual rect mismatch');actual_bag.append(n);continue
  m=re.fullmatch(r'P0_NATIVE_ACTOR_STATE (\S+) (.*)',line)
  if m:
   label,s=m.groups();need(label not in state,'duplicate actor snapshot label');state[label]=s;continue
  m=re.fullmatch(r'P0_NATIVE_NAMED_SAVE_REQUEST (\S+) original_can_save=true',line)
  if m:requests.append(m.group(1));continue
  m=re.fullmatch(r'P0_NATIVE_NAMED_SAVE_PUBLISHED (\S+) bytes=(\d+) raw_5_reference_verification_required=true',line)
  if m:need(int(m.group(2))>1000,'bad native save publication size');published.append(m.group(1));continue
 need(last_direct is None and observed_atlas and frames==sorted(frames) and len(frames)==len(set(frames)),'atlas pairing/nonunique frames')
 need(applied_phase==phases and actual_huds==huds,'actual atlas lifecycle mismatch '+str(list(zip(applied_phase,actual_huds))))
 need(observed_pairs==pairs,'actual selected pair lifecycle mismatch')
 need(selected_rows==selectors,'actual authentic list callback lifecycle mismatch')
 need(actual_bag==inventories and actual_back==inventories,'actual inventory observation lifecycle mismatch')
 need([x['label'] for x in screens]==labels and all(a['frame']<b['frame'] and a['epoch']<=b['epoch'] for a,b in zip(screens,screens[1:])),'native capture marker lifecycle mismatch')
 state_labels=[x+y for x in stages for y in ('','_inventory','_closed')]+['final'];need(list(state)==state_labels and len(set(state.values()))==1,'actual actor-state signature changed/labels missing')
 sig=state['baseline'];need(len(sig.split('|')[0].split(','))==17 and '|money=40|' in sig,'foreign actor custody signature')
 saves=['ui_profile_'+mode+'_before','ui_profile_'+mode+'_after'];need(requests==saves and published==saves,'original actual native save lifecycle missing')
 art=[x for x in lines if x.startswith('P0_NATIVE_ART_SETTING_PASS ')]
 need(len(art)==(12 if mode=='warm' else 7) and all(x.endswith(' legacy=on underlying=true') for x in art),'actual art alias lifecycle mismatch')
 need(sum(x=='P0_NATIVE_ORIGINAL_ART_CHECKBOX checked=true' for x in lines)==(2 if mode=='warm' else 1),'actual checkbox readback missing')
 return dict(status='PASS_ACTUAL_NATIVE_PROBE_ATLAS_SELECTOR_GEOMETRY_CUSTODY_MARKERS',mode=mode,atlas_registry_observations=observed_atlas,actor_state_sha256=hashlib.sha256(sig.encode()).hexdigest(),actor_state_samples=len(state),native_capture_markers=screens,actual_native_saved_names=published,scopes_not_proven_by_probe=['official natural native exit and measured errors','actual PNG visual review and SHA mapping','actual raw save custody and quick-ref packet verification','actual final user.ltx effective settings','physical SDL input','source-to-render direct native background texture filename absent getter'])
def parse(text,mode):
 lines=text.splitlines();starts=[i for i,x in enumerate(lines) if x.startswith('F33_CASE ')]
 need(len(starts)==(1 if mode=='warm' else 2) and starts[0]==0,'unexpected prior/run segment count')
 if mode=='cold_restore': report_segment(lines[:starts[1]],'warm')
 return report_segment(lines[starts[-1]:],mode)
def selftest():
 # Read-only independent parser models: exact rows and deliberate malformed tuples. Do not claim actual runtime.
 a=prof['huds',TARGET[0]]['atlas'];s=';'.join(k+':'+','.join(str(v) for v in x) for k,x in a['all_original_rects'].items())
 seen={k:rect(v) for k,v in (i.split(':') for i in s.split(';'))};need(len(seen)==a['id_count'] and set(seen)==set(a['all_original_rects']),'positive model set')
 need(equal(seen['ui_hud_map'],a['native_readback_ui_hud_map']),'positive model map')
 m=list(a['native_readback_ui_hud_map']);m[0]+=1;need(not equal(m,a['native_readback_ui_hud_map']),'negative shifted rectangle')
 need(not equal([0,0,185],a['native_readback_ui_hud_map']),'negative arity')
 for z in ['nan,0,185,195','1,0,185']:
  try:rect(z)
  except ValueError:pass
  else:raise ValueError('bad native tuple accepted')
 need(invrect(TARGET[1])[0]==prof['inventory',TARGET[1]]['aspect_expected'][RES]['bag_parent_rect_virtual'],'exact native layout source')
 try:parse('F33_CASE '+CASE+' bad\nP0_MODE warm\nP0_INCONCLUSIVE phase=foo reason=fixture_failure','warm')
 except ValueError:pass
 else:raise ValueError('incomplete model accepted')
 return dict(status='PASS_PARSER_MODEL_ONLY_NOT_RUNTIME',case=CASE,checks=8)
def main():
 p=argparse.ArgumentParser();p.add_argument('--case',type=int,choices=(11,),required=True);p.add_argument('--selftest',action='store_true');p.add_argument('--mode',choices=('warm','cold_restore'));p.add_argument('--probe-sha')
 z=p.parse_args();bootstrap(z.case)
 if z.selftest:print(json.dumps(selftest(),indent=2));return
 need(z.mode is not None and z.probe_sha and re.fullmatch('[a-f0-9]{64}',z.probe_sha),'exact stable actual probe hash required')
 need(PROBE.exists() and sha(PROBE)==z.probe_sha,'foreign native probe hash')
 b=PROBE.read_bytes();j=parse(b.decode('utf-8'),z.mode);need(sha(PROBE)==z.probe_sha==hashlib.sha256(b).hexdigest(),'native probe mutated during read')
 j['case']=CASE;j['exact_probe_path']=str(PROBE);j['exact_probe_sha256']=z.probe_sha;j['matrix_sha256']=sha(M);j['fixture_sha256']=sha(F);j['all16_index_sha256']=sha(INDEX);j['targeted_v4_index_sha256']=sha(INDEX);j['cold_message_constructor_native_evidence_required']=case_row['cold_message_window'];j['cold_message_constructor_native_evidence_proven_by_this_Lua_probe']=False
 print(json.dumps(j,ensure_ascii=False,indent=2))
if __name__=='__main__':main()

