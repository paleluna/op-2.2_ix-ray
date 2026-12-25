#!/usr/bin/env python3
"""Read-only actual final Full33 V4 runtime receipt checks; no game launch or stage."""
import argparse,csv,hashlib,io,json,re,struct,subprocess,sys
from pathlib import Path
P=Path(__file__).resolve().parent; R=P.parents[1]; D=Path('C:/project/\u041e\u041f-2.2. dev')
def need(ok,msg):
 if not ok: raise ValueError(msg)
def H(b):return hashlib.sha256(b).hexdigest()
def checked(p,h):
 b=p.read_bytes();need(H(b)==h,'exact immutable hash mismatch '+str(p));return b
def raw(p,*args):return json.loads(subprocess.check_output([sys.executable,'-B',str(p),*map(str,args)],encoding='utf-8'))
def one(pat,text):
 m=list(re.finditer(pat,text,re.M));need(len(m)==1,'missing/duplicate '+pat);return m[0]
def official(a,app):
 need(all((a.final_manifest,a.final_manifest_sha,a.log,a.log_sha,a.status,a.status_sha,a.probe_sha,a.pause_sha,a.csv_sha,a.shot)),'actual final receipts required')
 m=json.loads(checked(a.final_manifest,a.final_manifest_sha));need(m['final_qualified_V4_stage_sha256'] and m['final_qualified_V4_normal_all58_sha256'] and m['actual_native_bin']==a.bin and m['target_aliases']['app']==app.name,'final canonical V4 exact native bound missing')
 need(a.log.resolve().parent==(app/'logs').resolve(),'foreign log');log=checked(a.log,a.log_sha).decode('utf-8',errors='replace');need(log.count('[OP22 LOADING]')==1 and '[autotest] frames=300 errors=0' in log and '[autotest] RESULT: PASS' in log and not re.search(r'FATAL ERROR|Unknown command: crash|LUA error|global_wnd',log,re.I),'actual native handoff/error/official failure')
 rr=list(csv.DictReader(io.StringIO(checked(app/'logs/autotest.csv',a.csv_sha).decode('utf-8-sig'))));need([int(x['frame'])for x in rr]==list(range(300)),'actual official frame CSV mismatch')
 st=json.loads(checked(a.status,a.status_sha));need(st['exit_code']==0 and st['natural_exit'] is True and not st['remaining_engine_pids'] and st['official_frames']==300 and st['official_errors']==0 and st['official_pass'] is True and st['csv_sha256']==a.csv_sha and st['probe_sha256']==a.probe_sha and st['log']['sha256']==a.log_sha and Path(st['log']['path']).resolve()==a.log.resolve() and not st['script_fatal_errors'],'native actual terminal mismatch')
 return st
def shots(a,app,st,roles,nums,expected_count):
 need([x[0]for x in a.shot]==roles,'exact screenshot roles required');native={z['name']:z for z in st['native_png_files']};out=[]
 for role,path,sha in a.shot:
  path=Path(path).resolve();need(path.parent==(app/'screenshots').resolve() and path.name in native and native[path.name]['sha256']==sha,'foreign native screenshot');b=checked(path,sha);need(b[:8]==b'\x89PNG\r\n\x1a\n' and struct.unpack('>II',b[16:24])==(1920,1080),'native screenshot geometry');out.append({'role':role,'path':str(path),'sha256':sha})
 need(len({x['sha256']for x in out})==len(roles) and len(native)==expected_count and [int(re.search(r'_(\d+)\.png$',Path(x['path']).name).group(1))for x in out]==nums,'distinct native screenshot sequence')
 return out
def args():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--seed-only',action='store_true');p.add_argument('--bin',required=True);p.add_argument('--final-manifest',type=Path);p.add_argument('--log',type=Path);p.add_argument('--status',type=Path)
 for k in ('final-manifest','log','status','probe','pause','csv','final-save'):p.add_argument('--'+k+'-sha')
 p.add_argument('--shot',action='append',nargs=3,metavar=('ROLE','PATH','SHA'));a=p.parse_args();need(re.fullmatch('bin_ixray_[A-Za-z0-9_]+',a.bin),'foreign bin');return a

APP=D/'_appdata_ixray_wave29_final_r3_a01'; SEED=D/'_appdata_ixray_wave24_caveprobe_a25/savedgames/cave_probe_seed.scop'; KNOWN='b87201bc93a21386109e525d2ee365c5f40676b21af4b07ae16f3be3fb890634'
RAW=R/'pending-candidates/wave29-a66c-full33-genuine-exo-source-only/verify_exo_save.py'; RAW_SHA='726a806486d258bd06692e244ce23c7a770833f12b90666f759290fe2cef1199'
def seed_check():
 checked(RAW,RAW_SHA);x=raw(RAW,'--seed-only');need(x['status']=='A66_NATIVE_GENUINE_EXO_BATTERY_SEED_PASS' and abs(x['seed']['actor_hp']-.6027538776397705)<1e-8 and H(SEED.read_bytes())==x['seed']['sha256']==KNOWN and SEED.stat().st_size==3939958 and {int(k):v for k,v in x['seed']['actor_owned'].items()}=={1:'device_torch',2:'device_pda'},'exact cave raw original seed identity');return x
def trace(text,pause):
 text=text.replace('\r\n','\n');pause=pause.replace('\r\n','\n')
 need('R3_PARTIAL' not in text and 'INCONCLUSIVE' not in pause and pause.count('AUTOPAUSE_REAL_RESUME_PASS')==1,'original autopause/fixture readiness failure')
 lines=[r'^R3_COLD_WRAPPER frame=(\d+) raw_hp=0\.602753878 level=peshera no_level=true no_alife=true$',r'^R3_ORIGINAL_REGISTERED_MAIN_LOAD_CALLBACK frame=(\d+)$',r'^R3_ORIGINAL_LIST_CALLBACK frame=(\d+) name=r3_cave_seed cold=true raw_hp=0\.602753878 rendered_pct=60 actual_original_text=true$',r'^R3_ACTUAL_NATIVE_LIST_SELECTED frame=(\d+) index=0 method=NextItem callback_count=1 raw_hp=0\.602753878$',r'^R3_CAPTURE label=cold_preview frame=(\d+) epoch=(\d+) rendered_pct=60$',r'^R3_ORIGINAL_REGISTERED_NATIVE_LOAD_CALLBACK frame=(\d+) selected=r3_cave_seed actual_cold=true no_direct_console_start=true$',r'^R3_ACTUAL_CAVE_LOAD_PASS frame=(\d+) actor=0 hp=([0-9.]+) level=peshera owned2=true original_HUD=true$',r'^R3_CAPTURE label=world_loaded frame=(\d+) epoch=(\d+)$',r'^R3_DONE PASS original_native_selected_preview60_and_cold_load=true no_text_setter_or_save=true physical_SDL=false$']
 mm=[one(p,text)for p in lines];f=[int(m.group(1))for m in mm[:-1]];need([m.start()for m in mm]==sorted(m.start()for m in mm) and f[0]==f[1]<f[2]==f[3]==f[4]<f[5]<f[6]==f[7] and abs(float(mm[6].group(2))-.6027538776397705)<.03,'native callback/frame ordering or actual HP mismatch');need(int(mm[4].group(2))>0 and int(mm[7].group(2))>=int(mm[4].group(2)),'capture epoch mismatch');return {'actual_cold_preview_pct':60,'raw_hp':.602753878,'native_selected_original_callback':True,'native_original_load_callback':True,'native_world_hp':float(mm[6].group(2)),'native_frames':f,'no_text_setter_save_or_direct_console_load':True,'physical_SDL':False}
def main():
 a=args();seed=seed_check()
 if a.seed_only:print(json.dumps(seed,ensure_ascii=True));return
 st=official(a,APP);need(st['source_seed_sha256']==st['copy_seed_sha256']==KNOWN,'native seed binding mismatch');saves=list((APP/'savedgames').glob('*.scop'));need(len(saves)==1 and saves[0].name=='r3_cave_seed.scop' and H(saves[0].read_bytes())==H(SEED.read_bytes())==KNOWN,'actual native original seed altered or extra save');out=trace(checked(APP/'op22_r3.probe',a.probe_sha).decode(),checked(APP/'op22_r3_autopause.probe',a.pause_sha).decode());out.update(status='PASS_NATIVE_R3_ORIGINAL_COLD_PREVIEW_LOAD_REVIEW_REQUIRED',screens=shots(a,APP,st,['cold_preview','world_loaded'],[1,3],3),seed=seed,official_frames=300,no_new_save=True,visual_scope='Independent actual image inspection required; hashes alone do not prove appearance.');print(json.dumps(out,indent=2,ensure_ascii=True))
if __name__=='__main__':main()
