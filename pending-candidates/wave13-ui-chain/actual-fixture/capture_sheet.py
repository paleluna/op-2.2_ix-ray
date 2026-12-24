#!/usr/bin/env python3
"""Contact sheet from six verified engine captures; does not modify originals."""
from pathlib import Path
import argparse,hashlib,json
from PIL import Image,ImageDraw
ap=argparse.ArgumentParser();ap.add_argument('--app',type=Path,required=True);ap.add_argument('--output',type=Path,required=True);a=ap.parse_args()
app=a.app.resolve(strict=True);e=json.loads((app/'op22_grid_evidence.json').read_text(encoding='utf-8'));assert e['result']=='ACTUAL_NATIVE_SCRIPT_GRID_PASS_VISUAL_INSPECTION_REQUIRED';assert len(e['screenshots'])==6
sheet=Image.new('RGB',(2880,1270),(35,35,35));d=ImageDraw.Draw(sheet)
for i,r in enumerate(e['screenshots']):
 f=(app/'screenshots'/r['file']).resolve(strict=True);assert f.is_relative_to(app/'screenshots') and hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256'];im=Image.open(f).convert('RGB');assert im.size==(1920,1200)
 x=(i%3)*960;y=(i//3)*635;d.text((x+10,y+8),r['phase']+'  frame '+str(r['frame']),fill='white');sheet.paste(im.resize((960,600),Image.Resampling.LANCZOS),(x,y+30))
assert not a.output.exists(),'fresh contact sheet only';sheet.save(a.output);print(a.output)
