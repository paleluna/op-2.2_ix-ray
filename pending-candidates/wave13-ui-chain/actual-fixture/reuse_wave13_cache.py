#!/usr/bin/env python3
"""Optional verified generated-cache reuse ONLY after completed exact Wave13 CSE create/reload; no saves/profile/log/config copied."""
from pathlib import Path
import argparse,importlib.util,json,re,shutil

def load(name,p):
 s=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

def main():
 p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--game-root',type=Path,required=True);p.add_argument('--tag',required=True);p.add_argument('--source-tag',required=True);p.add_argument('--execute',action='store_true');a=p.parse_args()
 r=a.repo.resolve(strict=True);dev=a.game_root.resolve(strict=True);h=load('helper',r/'tests/timer_pending_isolated/timer_pending_runtime_fixture_v2.py');cse=load('v137',r/'pending-candidates/wave13-v137-runtime/v137_runtime_fixture.py')
 h.require(dev.name.lower().endswith(' dev') and all(re.fullmatch(r'[a-z0-9_]{1,24}',x) for x in (a.tag,a.source_tag)),'unsafe native cache alias');h.no_engine()
 src=h.target(dev,'_appdata_ixray_v137_'+a.source_tag);dst=h.target(dev,'_appdata_ixray_grid_'+a.tag);h.require(src.is_dir() and dst.is_dir() and src!=dst,'cache source/dest must be distinct isolated prepared aliases')
 sm=json.loads((src/'op22_v137_manifest.json').read_text(encoding='utf-8'));dm=json.loads((dst/'op22_grid_manifest.json').read_text(encoding='utf-8'));bin=dm['bin'];h.require(bin=='bin_ixray_wave13' and sm['bin']==bin and sm['game_root']==dm['game_root']==str(dev),'not same exact Wave13 bin/DEV')
 actual_build=cse.build_stage(r,dev,bin);h.require(actual_build==sm['build'] and all(actual_build[k]==dm[k] for k in ('engine_sha','game_sha','lua_sha')),'exact staged native/R2 build changed')
 # Require completed actual create AND reload proof. Parent has separately verified the full CSE gate.
 for mode in ('create','reload'):
  probe=(src/('op22_v137_'+a.source_tag+'_'+mode+'.probe')).resolve(strict=True);h.require(probe.is_relative_to(src),'CSE proof escaped source')
  report=probe.read_text(encoding='ascii',errors='strict');marker='V137_'+mode.upper()+'_PASS';h.require(report.count(marker)==1 and 'FATAL ERROR' not in report,'completed CSE '+mode+' proof missing')
  result=r/'.local/reports/runtime'/('wave13-v137-'+a.source_tag+'-'+mode+'.json');run=json.loads(result.read_text(encoding='utf-8-sig'));h.require(run['engine_sha256'].lower()==actual_build['engine_sha'] and run['exit_code']==0 and run.get('dltx_errors',0)==0 and not run.get('fatal_fields'),'CSE '+mode+' exact verified clean native run missing')
 source_config=h.target(dev,sm['config']);target_config=h.target(dev,dm['config_clone_alias']);h.require(h.tree_hash(source_config)==sm['clone_config_sha']==dm['config_clone_tree_sha']==h.tree_hash(target_config),'source/target isolated config tree not byte-identical')
 h.require(h.tree_hash(dev/'gamedata/configs',('op22_params.ltx',))==h.tree_hash(source_config,('op22_params.ltx',)) and h.hashfile(source_config/'op22_params.ltx')==dm['config_param_after_sha'],'not same original configs plus exact pause-only toggle')
 for name in ('user.ltx','ixr_options.ixr'):
  h.require(h.hashfile(src/name)==h.hashfile(dst/name)==h.hashfile(dev/'_appdata_ixray_'/name),'renderer/quality profile differs '+name)
 h.require(h.tree_hash(src/'settings')==h.tree_hash(dst/'settings')==h.tree_hash(dev/'_appdata_ixray_/settings'),'quality settings tree differs')
 h.require(not any((dst/'logs').iterdir()) and not any((dst/'screenshots').iterdir()),'destination already ran')
 evidence={'source':src.name,'target':dst.name,'build':actual_build,'identical_config_tree_sha':dm['config_clone_tree_sha'],'user_sha':h.hashfile(dst/'user.ltx'),'quality_tree_sha':h.tree_hash(dst/'settings'),'caches':{}}
 for n in ('shaders_cache','level_cache'):
  ss=(src/n).resolve(strict=True);ds=(dst/n).resolve();h.require(ss.is_relative_to(src) and ds.parent==dst and not ds.exists(),'unsafe or used cache destination');h.require_plain_tree(ss)
  fs=[f for f in ss.rglob('*') if f.is_file()];h.require(fs,'cache empty '+n)
  if n=='level_cache':h.require({f.relative_to(ss).as_posix() for f in fs}=={'l01_escape/cform.cache','l01_escape/hom.cache','l01_escape/portals.cache'},'unexpected non-static level cache files')
  if n=='shaders_cache':h.require(all(f.relative_to(ss).parts[0]=='r2' for f in fs),'unexpected shader renderer')
  digest=h.tree_hash(ss);evidence['caches'][n]={'sha':digest,'files':len(fs),'bytes':sum(f.stat().st_size for f in fs)}
  if a.execute:
   shutil.copytree(ss,ds);h.require(h.tree_hash(ds)==h.tree_hash(ss)==digest,'cache source changed or copy mismatch '+n)
 if a.execute:(dst/'op22_grid_cache_reuse.json').write_text(json.dumps(evidence,indent=2),encoding='ascii')
 print(json.dumps(evidence,indent=2));print('Verified cache copy only' if a.execute else 'Read-only provenance plan; no cache copied')
if __name__=='__main__':main()
