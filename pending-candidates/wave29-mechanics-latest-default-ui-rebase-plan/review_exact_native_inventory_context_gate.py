#!/usr/bin/env python3
"""A61d/A64c exact native inventory context token writer. Human/agent must first visually inspect the actual full screenshot. No GUI/computer use, no game launch, no state setters. Read-only default; --emit writes one unique isolated reviewed command token and receipt."""
from pathlib import Path
import argparse,ctypes,datetime,hashlib,json,math,os,re,struct
R=Path(__file__).resolve().parents[2];D=Path('C:/project/\u041e\u041f-2.2. dev')
def H(x):return hashlib.sha256(x if isinstance(x,bytes) else x.read_bytes()).hexdigest()
def need(x,m):assert x,m
def get(p,h):
 need(p.is_file() and re.fullmatch('[a-f0-9]{64}',h) and H(p)==h,'foreign receipt '+str(p));return json.loads(p.read_bytes())
def alive(pid,exe):
 k=ctypes.WinDLL('kernel32',use_last_error=True);k.OpenProcess.argtypes=[ctypes.c_ulong,ctypes.c_int,ctypes.c_ulong];k.OpenProcess.restype=ctypes.c_void_p
 k.GetExitCodeProcess.argtypes=[ctypes.c_void_p,ctypes.POINTER(ctypes.c_ulong)];k.QueryFullProcessImageNameW.argtypes=[ctypes.c_void_p,ctypes.c_ulong,ctypes.c_wchar_p,ctypes.POINTER(ctypes.c_ulong)];k.CloseHandle.argtypes=[ctypes.c_void_p]
 h=k.OpenProcess(0x1000,0,pid);need(h,'native process not accessible/live')
 try:
  code=ctypes.c_ulong();need(k.GetExitCodeProcess(h,ctypes.byref(code)) and code.value==259,'native fixture process not live')
  name=ctypes.create_unicode_buffer(32768);n=ctypes.c_ulong(32768);need(k.QueryFullProcessImageNameW(h,0,name,ctypes.byref(n)) and Path(name.value).resolve()==exe.resolve(),'live PID not exact selected fixture binary')
 finally:k.CloseHandle(h)
def main():
 a=argparse.ArgumentParser();a.add_argument('--case',choices=('A61d','A64c'),required=True);a.add_argument('--manifest-sha',required=True);a.add_argument('--launch-json',type=Path,required=True);a.add_argument('--launch-sha',required=True);a.add_argument('--seq',type=int,choices=(1,2,3,4),required=True);a.add_argument('--frame',type=int,required=True);a.add_argument('--verb',required=True);a.add_argument('--item-id',type=int,required=True);a.add_argument('--png',type=Path,required=True);a.add_argument('--png-sha',required=True);a.add_argument('--pixel-x',type=int,required=True);a.add_argument('--pixel-y',type=int,required=True);a.add_argument('--visual-observation',required=True);a.add_argument('--emit',action='store_true');x=a.parse_args()
 need(len(x.visual_observation.strip())>=30,'explicit independent actual visual observation required')
 mpath=R/f'pending-candidates/wave29-{x.case.lower()}-latest-default-ui-source-only/manifest.binary_bound.sealed.json';m=get(mpath,x.manifest_sha);need(m['case']==x.case and m['status']=='SEALED_ACTUAL_QUALIFIED_NORMAL_V4_BIN_BOUND_PENDING_ROOT_GO_NO_STAGE_NO_LAUNCH','wrong actual final fixture')
 lpath=x.launch_json.resolve();need(lpath.is_relative_to((R/'.local/reports/runtime').resolve()),'foreign launch receipt path');l=get(lpath,x.launch_sha);need(l['manifest_sha256']==x.manifest_sha and l.get('no_parallel_engine') is True,'actual manifest/launch/sole process mismatch')
 app=D/m['target_aliases']['app'];exe=D/m['actual_final_v4_bin']/'xrEngine.exe'
 args=l.get('args','');need(m['target_aliases']['fsgame'] in args and 'start server('+m['seed']['name'].removesuffix('.scop')+'/single/alife/load)' in args,'not exact warm genuine seed launch')
 need(Path(l['exe']).resolve()==exe.resolve(),'launch executable not exact qualified binary')
 alive(int(l['pid']),exe)
 if x.case=='A61d':
  base='op22_a39_slot14';tokenbase='op22_a39_step_';prefix='op22_a39_';mark='A61C_NATIVE_INVENTORY_IDENTITY_PASS';protocol='A39';verbs=['select_full_slot14','ruck_full','select_full_ruck','equip_full']
 else:
  base='op22_a24b_weapon';tokenbase='op22_a24b_weapon_step_';prefix='op22_a24b_weapon_';mark='A64B_NATIVE_INVENTORY_IDENTITY_PASS';protocol='A24B';verbs=['select_toz','ruck_toz','select_pm','equip_pm'];need(x.item_id==[6034,6034,45821,45821][x.seq-1],'wrong original weapon ID')
 need(x.verb==verbs[x.seq-1] and x.frame>=0 and 2<x.item_id<65535,'wrong native seq/verb/id')
 probe=app/(base+'.probe');lines=probe.read_text(encoding='utf-8',errors='replace').splitlines()
 cap=[i for i,line in enumerate(lines) if line.startswith('NATIVE_UI_CAPTURE expected=')]
 need(len(cap)==x.seq,'actual context capture count/phase mismatch')
 line=lines[cap[-1]]
 expected=f'NATIVE_UI_CAPTURE expected={x.verb} id={x.item_id} frame={x.frame} prefix={prefix}{x.seq}_{x.verb}_{x.frame} '
 need(line.startswith(expected),'actual latest native capture marker different')
 need(any(z.startswith('NATIVE_DEFAULT_PROFILE_GUARD_PASS selected_hud=default_hud selected_inventory=default_medium applied_hud_native_atlas=true') for z in lines[:cap[-1]]) and any(z.startswith(mark) for z in lines[:cap[-1]]),'actual default and native retained/fresh identity gates absent')
 need(not any('INCONCLUSIVE' in z or '_PARTIAL' in z or 'REVIEWED_NATIVE_CONTEXT_ACTION' in z or 'REVIEWED_CURSOR_POSITION_ONLY' in z or 'NATIVE_RECEIVER_HOVER_READY' in z for z in lines[cap[-1]+1:]),'capture already consumed or actual terminal')
 # Exactly one ordinary autopause capture and one per native context phase in the pristine isolated warm run.
 pp=x.png.resolve();need(pp.parent==(app/'screenshots').resolve() and pp.is_file() and pp.suffix.lower()=='.png','not actual isolated native PNG')
 ps=sorted((app/'screenshots').glob('*.png'),key=lambda p:p.stat().st_ctime_ns);need(len(ps)==x.seq+1 and pp==ps[-1].resolve() and len({p.stat().st_ctime_ns for p in ps})==len(ps),'native screenshot/capture chronology not unique')
 b=pp.read_bytes();need(b[:8]==b'\x89PNG\r\n\x1a\n' and struct.unpack('>II',b[16:24])==(1920,1080) and H(b)==x.png_sha,'native exact reviewed PNG bytes/dimensions differ')
 need(0<=x.pixel_x<1920 and 0<=x.pixel_y<1080,'reviewed pixel outside actual screenshot')
 vx=x.pixel_x*1024/1920;vy=x.pixel_y*768/1080
 # Individual visual actual target and context row checked by caller; this is only fail-closed protocol binding, not visual recognition.
 token=f'{protocol}:{x.seq}:{x.frame}:{x.verb}:{x.item_id}:{vx:.4f}:{vy:.4f}:{x.png_sha}\n'.encode('ascii')
 target=app/(tokenbase+str(x.seq)+'.txt');need(not target.exists(),'review token already exists')
 for i in range(1,x.seq):need((app/(tokenbase+str(i)+'.txt')).is_file(),'prior review token missing')
 dest=R/'.local/reports/runtime'/f'wave29-{x.case.lower()}-actual-native-context-review-{x.seq}.json'
 need(not dest.exists(),'prior independent review exists')
 receipt={'status':'ACTUAL_NATIVE_CONTEXT_VISUAL_REVIEW_BINDING_ONLY_NO_RUNTIME_ACTION_CLAIM','case':x.case,'manifest_sha256':x.manifest_sha,'launch_sha256':x.launch_sha,'pid':l['pid'],'capture_marker':line,'capture_frame':x.frame,'seq':x.seq,'verb':x.verb,'item_id':x.item_id,'native_png_path':str(pp),'native_png_sha256':H(b),'native_png_dimensions':[1920,1080],'reviewed_native_pixel':[x.pixel_x,x.pixel_y],'virtual_cursor':[vx,vy],'visual_reviewed':True,'visual_observation':x.visual_observation,'reviewer':'max_trade_native','token_path':str(target),'token_sha256':H(token),'action_issued_by_native_fixture_only':True,'physical_input_proven':False}
 if x.emit:
  alive(int(l['pid']),exe);need(H(pp)==x.png_sha and probe.read_text(encoding='utf-8',errors='replace').splitlines()==lines,'native screenshot/phase changed during review')
  temp=target.with_name(target.name+'.pending_exact_review');need(not temp.exists(),'stale pending token');temp.write_bytes(token);os.rename(temp,target)
  need(H(target)==H(token),'exact token published bytes differ');dest.write_text(json.dumps(receipt,ensure_ascii=True,indent=2)+'\n',encoding='ascii');print(dest,H(dest));print(token.decode().strip())
 else:print(json.dumps(receipt,ensure_ascii=True,indent=2))
if __name__=='__main__':main()

