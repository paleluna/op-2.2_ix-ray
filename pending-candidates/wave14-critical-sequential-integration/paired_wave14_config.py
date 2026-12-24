"""Pure-bytes exact paired config adapter for isolated Wave14 fixture cloning. No deployment, no direct writes."""
from pathlib import Path
import hashlib,json,re,sys
ROOT=Path(__file__).resolve().parents[2]
BEFORE='02de30042785d535fa720dd453dded3018154ddd99df0e480c65782e2a37ab71'
MID='f3890fae8d8c32294e149f1f880b153105998cdff633671af61951dd5baf6de1'
AFTER='520aa45f9d1115f4077950630dc87e2d0fbb98859dfaa3a7aaaa0e2203f76ef6'
STAGES=[('legacy-hud-condition','legacy-hud-condition','NATIVE_LEGACY_HUD_CONDITION.json','GAMEDATA_LEGACY_HUD_CONDITION.json','65c8febc8f1c06c8e58c2f6b20f38cbb075fe2fd36b3d0ef99f3fd31cf642892','f099f2dfe4242b508c0d84279f0cd528a7981f949db9a43527cccd1133936b06',BEFORE,MID),('legacy-food-psy-health','legacy-food-psy-health','NATIVE_LEGACY_FOOD_PSY_HEALTH.json','GAMEDATA_LEGACY_FOOD_PSY_HEALTH.json','eeb624ba53313f535a7417ca1161f0b53a90ba4d796ea262172755c6379080cb','40f8b0da678e849116ba2eb804c572e5055d614b1fc5860f1488c516a755d935',MID,AFTER)]
def sha(x):return hashlib.sha256(x).hexdigest()
def require(ok,msg):
 if not ok:raise ValueError(msg)

def paired_system_bytes(current,repo=ROOT):
 """Returns exact patched isolated system.ltx bytes + witness. Caller writes only isolated clone prior to manifest hashes. Refuses live already-deployed schema for this pre-deployment fixture."""
 require(sha(current)==BEFORE,'not exact untouched live Wave13 system.ltx preimage; refuse hidden fallback')
 sys.path.insert(0,str(repo/'tools'));from verify_native_patch_chain import apply_delta
 rows=[];b=current;previous=None
 for folder,key,nm,gm,nsha,psha,before,after in STAGES:
  path=repo/'pending-candidates'/folder;native=json.loads((path/nm).read_text(encoding='utf-8-sig'));m=json.loads((path/gm).read_text(encoding='utf-8-sig'));p=(path/f'op22-gamedata-{key}.patch').read_bytes();require(sha(p)==m['patch_sha256']==psha and native['patch_sha256']==m['requires_native_sha256']==nsha,'paired patch mismatch');require(m.get('requires_prior_gamedata_patch_sha256')==previous,'paired order mismatch');require(m['files']==[{'file':'gamedata/configs/system.ltx','before_sha256':before,'after_sha256':after}] and sha(b)==before,'exact system.ltx preimage mismatch');b=apply_delta(b,p);require(sha(b)==after,'exact config postimage mismatch');previous=psha;rows.append({'key':key,'before':before,'after':after,'patch':psha,'native_patch':nsha})
 require(sha(b)==AFTER and b.startswith(current) and len(re.findall(rb'(?mi)^\[op22_compatibility\]',b))==1,'wrong final config bytes');require(b.count(b'legacy_hud_condition = true')==1 and b.count(b'legacy_food_psy_health = true')==1,'missing or duplicate explicit opt-ins')
 return b,{'system_config_before':BEFORE,'system_config_after':AFTER,'pair_steps':rows,'scope':'pure bytes replay only; caller must preserve live system.ltx and record exact isolated clone hashes'}

if __name__=='__main__':
 import argparse
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--repo',type=Path,default=ROOT);ap.add_argument('--game-root',type=Path,required=True);a=ap.parse_args();dev=a.game_root.resolve(strict=True);require(dev.name.casefold().endswith(' dev'),'DEV only');p=dev/'gamedata/configs/system.ltx';current=p.read_bytes();b,w=paired_system_bytes(current,a.repo);require(p.read_bytes()==current,'live system.ltx unexpectedly changed');print(json.dumps({'status':'PASS_PLAN_ONLY_EXACT_ISOLATED_CONFIG_PAIR_REPLAY','final_bytes':len(b),**w},indent=2))
