#!/usr/bin/env python3
"""Read only actual isolated native cfg_save result plus exact seed setting values."""
from pathlib import Path
import argparse,hashlib,json,re
D=Path('C:/project/\u041e\u041f-2.2. dev')
def sha(b):return hashlib.sha256(b).hexdigest()
MODE={'warm':('p1scalea01','cop','project_x_medium'),'cold_restore':('p1scalea01','default_hud','default_medium'),'cold_fallback':('p0a04','default_hud','default')}
def parse(raw):
 found={}
 for line in raw.splitlines():
  s=line.strip().split()
  if len(s)!=2:continue
  key=s[0].decode('ascii','ignore')
  if key not in ('g_current_hud','g_current_inventory','hud_art_panel_visible','g_artefacts_on_hud','hud_qs_panel_visible','hud_qsp_empty_slot_visible','hud_qspanel_anim_time','vid_mode'):continue
  if key in found:raise ValueError(f'duplicate relevant actual cfg setting {key}')
  found[key]=s[1].decode('ascii','strict')
 return found
def main():
 p=argparse.ArgumentParser();p.add_argument('mode',choices=tuple(MODE));p.add_argument('--final-sha',required=True);a=p.parse_args()
 alias,h,i=MODE[a.mode];assert re.fullmatch('[a-f0-9]{64}',a.final_sha)
 f=D/('_appdata_ixray_wave29_uiprofile_'+alias)/'user.ltx';raw=f.read_bytes();assert sha(raw)==a.final_sha
 s=parse(raw);assert s.get('g_current_hud')==h and s.get('g_current_inventory')==i,s
 for key,value in {'hud_art_panel_visible':'on','g_artefacts_on_hud':'true','hud_qs_panel_visible':'on','hud_qsp_empty_slot_visible':'on','hud_qspanel_anim_time':'2000'}.items():assert s.get(key)==value,(key,s)
 assert sha(f.read_bytes())==a.final_sha
 print(json.dumps({'status':'PASS_ACTUAL_NATIVE_CFG_SAVE_SELECTED_PAIR_AND_QUICK_HUD_SETTING_VALUES','mode':a.mode,'path':str(f),'sha256':a.final_sha,'actual':s,'note':'Resolution proven by matching native PNG dimensions, not inferred from cfg token.'},indent=2))
if __name__=='__main__':main()

