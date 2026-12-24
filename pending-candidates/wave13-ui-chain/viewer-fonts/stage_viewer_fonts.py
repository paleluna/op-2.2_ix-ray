#!/usr/bin/env python3
"""Prepare/replay narrow original viewer font compatibility without editing live DEV."""
from pathlib import Path
import argparse,difflib,hashlib,importlib.util,json,re,xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parent
PATCH='op22-viewer-fonts.patch'; MAN='VIEWER_FONTS.json'
OLD_TIMER=b'<text vert_align="c" align="c" complex_mode="0">13:00</text>'
NEW_TIMER=b'<text vert_align="c" align="c" complex_mode="0" font="ui_font_letterica16_russian">13:00</text>'
OLD_INFO=b'<text vert_align="c" align="l" complex_mode="1"></text>'
NEW_INFO=b'<text vert_align="c" align="l" complex_mode="1" font="ui_font_letterica16_russian"></text>'
TIMER_FILES=['charger_viewer.xml','charger_viewer_16.xml','charger_viewer_21.xml']
FILES=TIMER_FILES+['container_viewer.xml']
def sha(b):return hashlib.sha256(b).hexdigest()
def load_verifier(repo):
 s=importlib.util.spec_from_file_location('native_patch_verifier',repo/'tools/verify_native_patch_chain.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

def author_delta(name,b):
 x=ET.fromstring(b)
 if name in TIMER_FILES:
  old=x.find('.//view_what/charge_timer/text');font=x.find('.//view_what/charge_timer/font');assert old is not None and font is not None and old.attrib=={'vert_align':'c','align':'c','complex_mode':'0'} and old.text=='13:00';assert font.attrib=={'font':'graffiti19','r':'240','g':'217','b':'182'};assert b.count(OLD_TIMER)==1; out=b.replace(OLD_TIMER,NEW_TIMER);old.attrib["font"]="ui_font_letterica16_russian"
 else:
  for parent in ['container_info','actor_info']:
   p=x.find('.//'+parent);old=p.find('text');assert p.find('font') is None and old.attrib=={'vert_align':'c','align':'l','complex_mode':'1'} and old.text is None;old.attrib['font']='ui_font_letterica16_russian'
  assert b.count(OLD_INFO)==2;out=b.replace(OLD_INFO,NEW_INFO)
 assert ET.tostring(x)==ET.tostring(ET.fromstring(out)),name
 return out

def candidate_payloads(repo,config_source,manifest_path):
 manifest_path=manifest_path.resolve(strict=True);assert manifest_path.name==MAN and manifest_path.is_relative_to(repo/'pending-candidates');manifest=json.loads(manifest_path.read_text(encoding='utf-8'));patch=manifest_path.with_name(PATCH);diff=patch.read_bytes();assert sha(diff)==manifest['patch_sha256'];verify=load_verifier(repo);sections={}
 for sec in re.split(rb'(?m)^--- a/',diff)[1:]:
  rel=sec.splitlines()[0].decode();sections[rel]=re.split(rb'(?m)^diff --git ',sec,1)[0]
 payloads={}
 assert [r['file'] for r in manifest['files']]==['gamedata/configs/ui/'+name for name in FILES] and set(sections)==set(r['file'] for r in manifest['files'])
 for rec in manifest['files']:
  rel=rec['file'];config_rel=rel.removeprefix('gamedata/configs/');p=(config_source/config_rel).resolve(strict=True);assert p.is_relative_to(config_source);b=p.read_bytes();assert sha(b)==rec['before_sha256'];out=verify.apply_delta(b,sections[rel]);assert out==author_delta(p.name,b) and sha(out)==rec['after_sha256'];payloads[config_rel]=out
 return payloads,{'manifest':str(manifest_path),'manifest_sha256':sha(manifest_path.read_bytes()),'patch_sha256':manifest['patch_sha256'],'files':manifest['files']}

def main():
 p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--game-root',type=Path,required=True);p.add_argument('--prepare',action='store_true');a=p.parse_args();repo=a.repo.resolve(strict=True);dev=a.game_root.resolve(strict=True);assert dev.name.lower().endswith(' dev');cfg=dev/'gamedata/configs';assert ROOT.is_relative_to(repo/'pending-candidates')
 if a.prepare:
  records=[];diff=b''
  for name in FILES:
   rel='gamedata/configs/ui/'+name;b=(dev/rel).read_bytes();out=author_delta(name,b);records.append({'file':rel,'before_sha256':sha(b),'after_sha256':sha(out),'changed_text_nodes':1 if name in TIMER_FILES else 2});r=rel.encode();diff+=b'diff --git a/'+r+b' b/'+r+b'\n'+b''.join(difflib.diff_bytes(difflib.unified_diff,b.splitlines(keepends=True),out.splitlines(keepends=True),fromfile=b'a/'+r,tofile=b'b/'+r))
  manifest={'patch_sha256':sha(diff),'files':records,'scope':'3 actual timer and 2 actual container original implicit default font nodes. No global override, no unused charger container_info placeholder changes. No native build required.','provenance':{'timer_font':'original XML explicit sibling graffiti19 RGB 240,217,182 retained unchanged; original static init FUN_180b028a0 only reads :text and :text_color:e/d/t/h, no :font path. Lua only SetText timer; original default retained (same ctor & SetText provenance as container), not retroactively activate ignored sibling.','container_default':'original xrGame.dll FUN_180b028a0 -> FUN_180b04670 -> FUN_180b042e0 -> FUN_180b04cf0 retains existing font when inline absent, CUILines ctor FUN_180b41dc0 and SetText FUN_180b40570 select ui_font_letterica16_russian. White default retained; actual Lua constructs both statics.','registry':'DEV fonts.ltx aliases graffiti19:ui_font_graffiti19:font_graffiti (Graffiti1CTT), ui_font_letterica16_russian:ui_font_letterica16:font_condensed (RobotoCondensed). eng/rus both .ttf present.'}}
  (ROOT/PATCH).write_bytes(diff);(ROOT/MAN).write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
 out,proof=candidate_payloads(repo,cfg,ROOT/MAN);print(json.dumps(proof,indent=2));print('PASS exact XML structural equivalence except five font-only attributes; byte-diff replay + pre/post SHA; no live writes.')
if __name__=='__main__':main()