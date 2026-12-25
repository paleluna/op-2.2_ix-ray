#!/usr/bin/env python3
"""Read-only actual final pure V4 R1 native inventory/open-close receipt. No stage or execution of the game."""
import argparse, csv, hashlib, io, json, math, re, struct, subprocess, sys
from pathlib import Path
R=Path(__file__).resolve().parents[2]; D=Path('C:/project/\u041e\u041f-2.2. dev'); APP=D/'_appdata_ixray_wave29_final_r1_a01'; SEED=D/'_appdata_ixray_wave20_globalwnd_a04/savedgames/12334.scop'; KNOWN='88b691d1b99f849283d31b03549ccd0803f154fef389a941bb109a08128081b9'
RAW=R/'pending-candidates/wave29-native-quickdrag-full33-runtime-source-a01/verify_quickdrag.py'; RAW_SHA='ae25e1f149eab1a8827d4246bd12606fc26f1a53d8bd71450a71e6e45ac44d80'
CUSTODY={1:'device_torch',2:'device_pda',45821:'wpn_pm',46346:'bandage',46344:'medkit',6099:'ammo_9x18_fmj',6098:'ammo_20x76_buck',46345:'bandage',46343:'ammo_12x70_buck',46848:'medkit',6034:'wpn_toz34_short',6033:'wpn_pm',39194:'ammo_12x76_dart',39193:'ammo_9x18_pmm',39195:'bandage',39196:'energy_drink',39198:'beer_a'}
SCALES={'red_2':(1035,965,1232,979),'green_2':(1035,986,1232,1000),'yellow_2':(1035,1007,1232,1021),'red_3':(1119,697,1133,894),'green_3':(1140,697,1154,894),'yellow_3':(1161,697,1175,894),'red_21':(1035,902,1224,915),'green_21':(1035,923,1224,936),'yellow_21':(1035,944,1224,957)}
def need(ok,msg):
 if not ok: raise ValueError(msg)
def H(b):return hashlib.sha256(b).hexdigest()
def checked(p,h):
 b=p.read_bytes();need(H(b)==h,'exact immutable hash mismatch '+str(p));return b
def seed_check(bin):
 need(H(RAW.read_bytes())==RAW_SHA and re.fullmatch('bin_ixray_[A-Za-z0-9_]+',bin),'foreign raw parser/bin')
 x=json.loads(subprocess.check_output([sys.executable,'-B',str(RAW),'--phase','seed','--bin',bin],encoding='utf-8'));need(x['status']=='PASS_GENUINE_SEED_CUSTODY_EMPTY_REFS_NO_USE','native seed raw parser failed');need(x['seed']['sha256']==KNOWN and {int(k):v for k,v in x['seed']['owned'].items()}==CUSTODY,'seed identity/custody mismatch');return x

def trace(text,pause):
 text=text.replace('\r\n','\n');pause=pause.replace('\r\n','\n')
 need('R1_PARTIAL' not in text and 'INCONCLUSIVE' not in pause and 'AUTOPAUSE_REAL_RESUME_PASS' in pause and pause.count('AUTOPAUSE_REAL_RESUME_PASS')==1,'actual original resume/fixture readiness failure')
 need(text.count('R1_DONE PASS inventory_open_close=true verified_custody17=true no_use_save_move=true physical_SDL=false')==1,'actual native R1 pass absent')
 prof=re.findall(r'^R1_PROFILE_PASS frame=(\d+) hud=default_hud inventory=default_medium roster=18/15 art=on map=op22_skin/huds/default_hud/textures/ui/ui_hud map_rect=1024,0,1373,241 frag_rect=745,0,981,40$',text,re.M);need(len(prof)==1,'native exact default profile/atlas absent')
 sc=re.findall(r'^R1_SCALE_ATLAS id=ui_scale_(\w+) file=ui\\ui_inventory2 rect=(\d+),(\d+),(\d+),(\d+)$',text,re.M);need(len(sc)==9 and {k:tuple(map(int,v)) for k,*v in sc}==SCALES,'all nine actual scales mismatch')
 cust=re.findall(r'^R1_ACTUAL_CUSTODY (before|opened|before_close|after) (.+)$',text,re.M);need([k for k,_ in cust]==['before','opened','before_close','after'] and len({v for _,v in cust})==1,'actual native inventory changed')
 sig=cust[0][1];s= sig.split('|');need(len(s)==5 and s[1].startswith('slots=') and s[2].startswith('quick=') and s[3]=='money=40' and s[4].startswith('flags='),'native custody signature shape')
 items={}
 for x in s[0].split(','):
  k,sec,cond,slot,belt=x.split(':');i=int(k);need(i not in items and 0<=float(cond)<=1.001 and slot in ('true','false') and belt=='false','native item state malformed');items[i]=sec
 need(items==CUSTODY and len(s[1].split('=',1)[1].split(','))==32 and len(s[2].split('=',1)[1].split(','))==4,'exact actual original custody/slots missing')
 acts=re.findall(r'^R1_NATIVE_INVENTORY_ACTION phase=(open|close) frame=(\d+) dik=(\d+) press=true release=true physical_SDL=false$',text,re.M);need([v[0]for v in acts]==['open','close'] and all(int(v[2])>0 for v in acts) and acts[0][2]==acts[1][2],'exact native actual two I actions')
 opened=re.findall(r'^R1_ACTUAL_OPEN frame=(\d+) actor_cant_move=true native_legacy=true root=0,0,1024,768 bag=(0\.00,35[25]\.00,1024\.00,76[47]\.00)$',text,re.M);need(len(opened)==1 and opened[0][1] in ('0.00,355.00,1024.00,767.00','0.00,352.00,1024.00,764.00'),'actual selected original geometry/lock absent')
 closed=re.findall(r'^R1_ACTUAL_CLOSE frame=(\d+) actor_cant_move=false native_receiver_absent=true HUD=true active_slot_same=true flags_same=true custody_same=true$',text,re.M);need(len(closed)==1,'original inventory close/restore absent')
 captures=re.findall(r'^R1_CAPTURE label=(world_before|inventory_open|world_after) frame=(\d+) epoch=(\d+) clock=(\d\d):(\d\d) actor=0 hp=([^ ]+) rad=([^ ]+)$',text,re.M);need([v[0]for v in captures]==['world_before','inventory_open','world_after'],'exact actual 3 captures')
 for _,f,t,h,m,hp,rad in captures:need(int(t)>0 and 0<=int(h)<24 and 0<=int(m)<60 and .27<=float(hp)<=1.001 and 0<=float(rad)<=.2,'unsafe native capture condition')
 f0,f1,f2=map(lambda x:int(x[1]),captures);need(int(prof[0])==f0 and f0<int(acts[0][1])<int(opened[0][0])==f1<int(acts[1][1])<int(closed[0])==f2,'native actual distinct frame order')
 return {'profile':'default_hud/default_medium','roster':[18,15],'scale_ids':sorted(SCALES),'native_custody17':True,'native_two_actual_I_actions':acts,'actual_inventory_geometry':opened[0][1],'native_frames':[f0,f1,f2],'captures':[{'label':k,'frame':int(f),'epoch':int(t),'clock':h+':'+m}for k,f,t,h,m,_,_ in captures],'physical_SDL':False,'no_movement_use_save_claim':True}

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--seed-only',action='store_true');p.add_argument('--bin',required=True);p.add_argument('--final-manifest',type=Path);p.add_argument('--log',type=Path);p.add_argument('--status',type=Path)
 for k in ('final-manifest','log','status','probe','pause','csv'):p.add_argument('--'+k+'-sha')
 p.add_argument('--shot',action='append',nargs=3,metavar=('ROLE','PATH','SHA'));a=p.parse_args();seed=seed_check(a.bin)
 if a.seed_only:print(json.dumps(seed,ensure_ascii=True));return
 need(all((a.final_manifest,a.final_manifest_sha,a.log,a.log_sha,a.status,a.status_sha,a.probe_sha,a.pause_sha,a.csv_sha,a.shot)),'actual final receipts required')
 m=json.loads(checked(a.final_manifest,a.final_manifest_sha));need(m['final_qualified_V4_stage_sha256'] and m['final_qualified_V4_normal_all58_sha256'] and m['actual_native_bin']==a.bin and m['target_aliases']['app']==APP.name,'final canonical V4 exact native bound missing')
 need(a.log.resolve().parent==(APP/'logs').resolve(),'foreign final log');log=checked(a.log,a.log_sha).decode('utf-8',errors='replace');need(log.count('[OP22 LOADING]')==1 and '[autotest] frames=300 errors=0' in log and '[autotest] RESULT: PASS' in log and not re.search(r'FATAL ERROR|Unknown command: crash|LUA error|global_wnd',log,re.I),'actual native handoff/error/official failure')
 rr=list(csv.DictReader(io.StringIO(checked(APP/'logs/autotest.csv',a.csv_sha).decode('utf-8-sig'))));need([int(x['frame'])for x in rr]==list(range(300)),'actual official frame CSV mismatch')
 st=json.loads(checked(a.status,a.status_sha));need(st['exit_code']==0 and st['natural_exit'] is True and not st['remaining_engine_pids'] and st['source_seed_sha256']==st['copy_seed_sha256']==KNOWN and st['official_frames']==300 and st['official_errors']==0 and st['official_pass'] is True and st['csv_sha256']==a.csv_sha and st['probe_sha256']==a.probe_sha and st['log']['sha256']==a.log_sha and Path(st['log']['path']).resolve()==a.log.resolve() and not st['script_fatal_errors'],'native actual terminal/seed mismatch')
 saves=list((APP/'savedgames').glob('*.scop'));need(len(saves)==1 and saves[0].name=='r1_cordon_seed.scop' and H(saves[0].read_bytes())==H(SEED.read_bytes())==KNOWN,'actual native original seed altered or extra save')
 text=checked(APP/'op22_r1.probe',a.probe_sha).decode('utf-8');pause=checked(APP/'op22_r1_autopause.probe',a.pause_sha).decode('utf-8');out=trace(text,pause)
 need([x[0]for x in a.shot]==['world_before','inventory_open','world_after'],'exact screenshot roles required')
 nativefiles={z['name']:z for z in st['native_png_files']};shots=[]
 for role,path,sha in a.shot:
  path=Path(path).resolve();need(path.parent==(APP/'screenshots').resolve() and path.name in nativefiles and nativefiles[path.name]['sha256']==sha,'foreign native screenshot');b=checked(path,sha);need(b[:8]==b'\x89PNG\r\n\x1a\n' and struct.unpack('>II',b[16:24])==(1920,1080),'native screenshot geometry');shots.append({'role':role,'path':str(path),'sha256':sha})
 need(len({x['sha256']for x in shots})==3 and len(nativefiles)==4,'distinct three actual capture identities plus original pause screenshot')
 # Native screenshot prefix may be ignored; exact sequence suffixes from active fresh alias distinguish actual captures.
 nums=[int(re.search(r'_(\d+)\.png$',Path(x['path']).name).group(1))for x in shots];need(nums==[2,3,4],'actual capture sequence mismatch')
 out.update(status='PASS_NATIVE_R1_LOG_RAW_SEED_SCREEN_IDENTITIES_REVIEW_REQUIRED',screens=shots,seed=seed,official_frames=300,no_new_save=True,visual_scope='Independent actual image inspection remains required; hashes alone do not prove appearance.');print(json.dumps(out,indent=2,ensure_ascii=True))
if __name__=='__main__':main()
