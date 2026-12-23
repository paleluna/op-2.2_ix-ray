#!/usr/bin/env python3
"""Read-only exact sealed create verification before a repeat same-save native reload.
No alias, probe, config, seed, or save writes. Use only a compatible native v136 build.
"""
from pathlib import Path
import argparse,importlib.util,json,re
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('exo_v4',HERE/'exo_wave11_runtime_installer_v4.py')
h=importlib.util.module_from_spec(spec);spec.loader.exec_module(h)
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',required=True,type=Path);p.add_argument('--tag',required=True);p.add_argument('--save-sha',required=True);a=p.parse_args()
 h.require(re.fullmatch(r'[a-z0-9_]{1,14}',a.tag),'unsafe tag');dev=a.game_root.resolve(strict=True);h.require(dev.name.casefold().endswith(' dev'),'DEV only');x=h.paths(dev,a.tag)
 proof=json.loads((x['app']/'op22_exo_sealed.json').read_text(encoding='ascii'));actual=h.check_create(x,a.tag,False)
 h.require(proof==actual and proof['save_sha256']==a.save_sha.lower(),'sealed proof/source mismatch')
 h.require(not (x['app']/f'op22_exo_{a.tag}_reload.probe').exists(),'previous reload probe already exists: preserve evidence and create explicit separate retry, do not append duplicate markers')
 h.require(actual.get('native_pause_on_load')=='off (isolated config only)' and actual.get('seed_source_and_copy_sha256')==h.SEED_SHA,'expected exact borrowed fresh IX seed/config proof')
 print(json.dumps({'status':'READY repeat actual same-save reload-only, source and seed/config evidence unchanged','fsltx':x['cfg'].name,'appdata':x['app'].name,'load_save':x['save'],'source_sha256':proof['save_sha256'],'native_required_version':136},indent=2))
if __name__=='__main__':main()
