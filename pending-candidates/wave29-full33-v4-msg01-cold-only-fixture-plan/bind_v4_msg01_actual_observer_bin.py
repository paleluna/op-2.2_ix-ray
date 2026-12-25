#!/usr/bin/env python3
"""Read-only final binding of fresh two V4 message-constructor observer fixtures to exact actual isolated diagnostic binary. --emit writes new immutable manifests only."""
from pathlib import Path
import json,hashlib,argparse,re
R=Path(__file__).resolve().parents[2];D=Path('C:/project/\u041e\u041f-2.2. dev');Q=R/'pending-candidates';P=Path(__file__).parent
def H(x):return hashlib.sha256(x if isinstance(x,bytes) else x.read_bytes()).hexdigest()
def need(x,m):assert x,m
def get(p,h):
 need(p.is_file() and re.fullmatch('[a-f0-9]{64}',h) and H(p)==h,'foreign receipt '+str(p));return json.loads(p.read_bytes())
def tree(p):return {f.relative_to(p).as_posix():H(f) for f in p.rglob('*') if f.is_file()}
def canon(t):return H(json.dumps(dict(sorted(t.items())),ensure_ascii=False,separators=(',',':')).encode())
def rec(p):return {'path':str(p.relative_to(R).as_posix()),'sha256':H(p),'bytes':p.stat().st_size}
def files(stage,b):
 need(stage.get('file_count')==58 and len(stage['files'])==58 and stage.get('game_launched') is False,'not exact fresh native stage')
 z={x['name']:x['sha256'] for x in stage['files']};need(len(z)==58 and all(Path(n).name==n for n in z),'native names')
 need({p.name for p in b.iterdir() if p.is_file()}==set(z) and all((b/x['name']).stat().st_size==x['size'] and H(b/x['name'])==x['sha256'] for x in stage['files']),'native exact files changed')
 return z
def main():
 a=argparse.ArgumentParser();a.add_argument('--stage-json',type=Path,required=True);a.add_argument('--stage-sha',required=True);a.add_argument('--emit',action='store_true');x=a.parse_args()
 ob=Q/'wave29-full33-v4-cold-messages-testonly-observer-v4msg01';om=get(ob/'manifest.sealed.json','6aeb42346d77a933d6afff06c0da88bc40f1304a170d805d881ae5b4e6dde796')
 ov=get(ob/'config.overlay.sealed.json','b60d635505a118beec41749af056b4ea87af11df6a0887e8554ac0fd3977c66c')
 idx=P/'MSG01_COLD_ONLY_SOURCE_PLANS_INDEX.json';j=get(idx,'9364aa741a4a21707b0b6a0d72beda626dd5862ca6e8dd18a0f1beffa133940f')
 vp=R/'.local/reports/runtime/wave29-full33-v4-bin-stage-verified.json';pure=get(vp,'96b5199f49d9786062419811c3ac9855d3386ecd6cd5e625cf76b42222021fc5');pb=D/pure['dev_bin_name'];pf=files(pure,pb)
 sp=x.stage_json.resolve();need(sp.is_relative_to((R/'.local/reports/runtime').resolve()),'diagnostic stage outside exact repo')
 s=get(sp,x.stage_sha);need(H(ob/'manifest.sealed.json') in (s.get('source_candidate_manifest_sha256'),s.get('observer_manifest_sha256'),s.get('messages_observer_manifest_sha256'),s.get('manifest_sha256')),'actual observer source not exact')
 need(s.get('source_patch_sha256')==om['patch_sha256'] or s.get('observer_patch_sha256')==om['patch_sha256'],'actual observer patch not exact')
 n=s['dev_bin_name'];need(n=='bin_ixray_wave29_full33_ui_profiles_v4_msg01_observer_candidate_a01','unexpected observer bin name');b=D/n
 need(Path(s['dev_target']).resolve()==b.resolve(),'actual observer target mismatch');ff=files(s,b)
 need(set(pf)==set(ff) and {n for n in pf if pf[n]!=ff[n]}=={'xrGame.dll','xrGame.pdb'},'diagnostic build changes beyond sole Game pair')
 marker=b'OP22_FULL33_MESSAGES_NATIVE_COLD_INIT'
 need(marker in (b/'xrGame.dll').read_bytes() and marker not in (pb/'xrGame.dll').read_bytes(),'observer presence/production absence not proven')
 # Exact clean V4 pure config reconstructed by reversing only previously verified Oracle fixture metadata.
 p=Q/'wave29-full33-v4-f3311-source-only/manifest.pending.json';m=get(p,'091c8a0ecbe5523c7ed1158e442492e96ca7b811b41ba1acc19cc967ec3365b1');ct=tree(D/m['aliases']['configs']);need(canon(ct)==m['target_config']['canonical_sha256'],'actual V4 fixture config changed')
 for z in m['metadata_delta']:need(ct[z['target']]==z['post_sha256'],'metadata reverse preimage');ct[z['target']]=z['pre_sha256']
 need(canon(ct)==ov['pure_v4_config_canonical_sha256'] and ct['system.ltx']==ov['base_v4_system_sha256'],'pure V4 config reverse')
 post=(P/'system.msg01.postimage.ltx').read_bytes();line=ov['sole_new_line_exact'].encode();need(H(post)==ov['new_v4_msg01_system_sha256'] and post.count(line)==1 and H(post.replace(line,b'',1))==ct['system.ltx'],'observer sole gate reverse')
 ct['system.ltx']=H(post);need(canon(ct)==ov['msg01_config_canonical_sha256'],'projected message config canonical')
 outputs=[]
 for z in j['cases']:
  p=R/z['actual_cfg_bound_path'];m=get(p,z['actual_cfg_bound_sha256']);need(m['source_plan_sha256']==z['sha256'] and m['source_msg01_observer_sha256']==H(ob/'manifest.sealed.json') and m['actual_observer_bin_stage_sha256'] is None,'prior actual cfg binding scope')
  c=m['committed_warm_cfg'];cfg=R/c['path'];need(H(cfg)==c['sha256']==z['archived_cfg_sha256'] and cfg.stat().st_size==c['bytes'],'actual committed archive changed')
  for key in ('pure_warm_visual_receipt','pure_cold_visual_receipt','pure_warm_native_receipt'):get(R/c[key]['path'],c[key]['sha256'])
  a=m['aliases'];need(all(not (D/n).exists() for n in a.values()),'fixture alias no longer pristine')
  need(H(P/m['fsgame']['payload'])==m['fsgame']['sha256'] and H(D/m['seed']['source'])==m['seed']['sha256'],'fsgame/authentic seed changed')
  ss=tree(D/m['scripts']['source']);need(len(ss)==704 and canon(ss)==m['scripts']['canonical_sha256'],'pure scripts changed')
  need(len(ct)==m['config']['target_count'] and canon(ct)==m['config']['target_canonical_sha256'],'exact isolated config target mismatch')
  m.update(status='SEALED_ACTUAL_V4_MSG01_OBSERVER_BIN_BOUND_PENDING_ROOT_GO_NO_STAGE_NO_LAUNCH',source_cfg_bound_sha256=H(p),actual_observer_bin_stage_sha256=H(sp),actual_observer_bin_stage=rec(sp),actual_observer_bin=n,actual_pure_v4_bin_stage=rec(vp),all58_observer_and_pure_rehashed=True,only_game_dll_pdb_changed=True,observer_marker_only_diagnostic_bin=True,actual_v4_target_config_projection_sha256=canon(ct))
  out=P/(p.name.replace('_CFG_BOUND.json','_ACTUAL_BIN_BOUND.json'))
  if x.emit:
   need(not out.exists(),'refusing to overwrite immutable final bind');out.write_text(json.dumps(m,ensure_ascii=True,indent=2)+'\n',encoding='ascii');outputs.append({'case':m['case'],'manifest':str(out.relative_to(R).as_posix()),'sha256':H(out)})
  else:outputs.append({'case':m['case'],'manifest':str(out.relative_to(R).as_posix()),'actual_preflight_pass':True})
 print(json.dumps(outputs,indent=2))
if __name__=='__main__':main()

