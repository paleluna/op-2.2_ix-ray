#!/usr/bin/env python3
"""Read-only final binding of three isolated latest original UI mechanics fixtures. --emit writes new immutable manifest only; no staging/launch."""
from pathlib import Path
import json,hashlib,argparse,re
R=Path(__file__).resolve().parents[2];Q=R/'pending-candidates';P=Path(__file__).parent;D=Path('C:/project/\u041e\u041f-2.2. dev')
def H(x):return hashlib.sha256(x if isinstance(x,bytes) else x.read_bytes()).hexdigest()
def need(x,m):assert x,m
def get(p,h):
 need(p.is_file() and re.fullmatch('[a-f0-9]{64}',h) and H(p)==h,'foreign receipt '+str(p));return json.loads(p.read_bytes())
def tree(p):return {f.relative_to(p).as_posix():H(f) for f in p.rglob('*') if f.is_file()}
def canon(t):return H(json.dumps(dict(sorted(t.items())),ensure_ascii=False,separators=(',',':')).encode())
def rec(p):return {'path':str(p.relative_to(R).as_posix()),'sha256':H(p),'bytes':p.stat().st_size}
def main():
 a=argparse.ArgumentParser();a.add_argument('--case',choices=('A61d','A64c','A60c'),required=True);a.add_argument('--normal-stage-json',type=Path,required=True);a.add_argument('--normal-stage-sha',required=True);a.add_argument('--emit',action='store_true');x=a.parse_args()
 # Source-only scope was independently reviewed and actual model/seed preflight executed on exact V4 binary.
 idx=P/'MECHANICS_LATEST_DEFAULT_UI_V4_ALL3_SOURCE_ONLY_FIXTURE_INDEX.json';j=get(idx,'2f6a49715ab901403dbc19830cf4263ddb325f9de3694c2744eca398fc98606d')
 pf=P/'MECHANICS_LATEST_DEFAULT_UI_V4_ACTUAL_BINARY_PRECHECK_MODELS_RAW_SEED_PASS.json';f=get(pf,'c956d74382d6d687f19d7d1910a379f3c325b41642a7c561748825853bd303d5')
 row=next(z for z in j['cases'] if z['case']==x.case);mp=R/row['manifest'];m=get(mp,row['sha256']);pd=mp.parent
 check=next(z for z in f['cases'] if z['case']==x.case);need(check['source_manifest_sha256']==H(mp),'actual model preflight mismatched')
 # No path guessed; parent supplies exact latest qualified production stage with all33 complete, no diagnostic observer.
 np=x.normal_stage_json.resolve();need(np.is_relative_to((R/'docs').resolve()) or np.is_relative_to((R/'.local/reports/runtime').resolve()),'normal receipt outside exact repo')
 n=get(np,x.normal_stage_sha);status=n.get('status','').upper();need('QUALIFIED' in status and 'NORMAL' in status and not any(z in status for z in ('PENDING','INCONCLUSIVE','HOLD','UNQUALIFIED')),'normal not qualified')
 need(n.get('game_launched') is False and n.get('qualification_manifest_sha256') and n.get('canonical_registration_sha256'),'not a pristine accepted normal stage/registration')
 na=n['aliases'];need(set(na)=={'app','scripts','config','fsgame'},'unknown accepted alias schema')
 sp=D/na['scripts'];cp=D/na['config'];ap=D/na['app'];fp=D/na['fsgame'];st=tree(sp);ct=tree(cp);app=tree(ap)
 need(len(st)==704 and canon(st)==m['source_actual_scripts']['canonical_sha256']==n['scripts']['canonical'] and n['scripts']['count']==704,'actual accepted pure scripts differ')
 need(len(ct)==5675 and canon(ct)==m['source_config_expected']['canonical_sha256']==n['config']['canonical'] and n['config']['count']==5675,'actual accepted pure config differs')
 need(app=={'user.ltx':m['user_seed_sha256']} and n['app_files']==app and H(fp)==n['fsgame'],'accepted normal not pristine or exact user seed')
 need(ct['system.ltx']=='10399a1d0e13eeac7a512f2415c1d512d90d071a382ce778df7186c74df2a89f' and ct['ui/ui_movies.xml']=='9132f50b29600b093cfe468d35f70799b105ffdbdf8f844d7b8e64989cccb44f','actual system/normal original intro differ')
 need(b'legacy_ui_profile_messages_probe' not in (cp/'system.ltx').read_bytes(),'observer gate in accepted normal')
 bin_name='bin_ixray_wave29_full33_ui_profiles_v4_candidate_a01';B=D/bin_name;stagep=R/'.local/reports/runtime/wave29-full33-v4-bin-stage-verified.json';stage=get(stagep,'96b5199f49d9786062419811c3ac9855d3386ecd6cd5e625cf76b42222021fc5')
 gatep=R/'docs/WAVE29_FULL33_V4_GATE_OFF_MENU_NATIVE_VERIFIED.json';gate=get(gatep,'c497eb1b43028c995428058c73f715a0e119c730f3dd91ddd57e4db9919a92a6')
 need(Path(n['bin']['path']).resolve()==B.resolve() and n['bin']['stage_sha256']==H(stagep) and n['bin']['files']==58 and f['actual_v4_stage_sha256']==H(stagep),'wrong final normal native bin')
 need(len(stage['files'])==58 and stage['source_candidate_manifest_sha256']==m['source_v4_manifest_sha256'] and all(H(B/z['name'])==z['sha256'] and (B/z['name']).stat().st_size==z['size'] for z in stage['files']),'native exact stage changed')
 need({p.name for p in B.iterdir() if p.is_file()}=={z['name'] for z in stage['files']},'unexpected native bin files')
 need(H(B/'lua51.dll')==f['actual_lua51_sha256'] and H(B/'lzo2.dll')==f['actual_lzo_sha256'],'actual native model/seed libraries changed')
 need(b'OP22_FULL33_MESSAGES_NATIVE_COLD_INIT' not in (B/'xrGame.dll').read_bytes(),'test-only messages observer in accepted native bin')
 for k,z in m['payloads'].items():need(H(pd/k)==z['sha256'] and (pd/k).stat().st_size==z['bytes'],'source fixture payload changed '+k)
 for z in m['script_delta']:need(st.get(z['target'])==z['pre_sha256'],'script base preimage mismatch');st[z['target']]=z['post_sha256']
 for z in m['config_delta']:need(ct.get(z['target'])==z['pre_sha256'],'config base preimage mismatch');ct[z['target']]=z['post_sha256']
 need(len(st)==706 and canon(st)==m['target_scripts']['canonical_sha256'] and len(ct)==5675 and canon(ct)==m['target_config']['canonical_sha256'],'target canonical mismatch')
 ta=m['target_aliases'];need(all(not (D/n).exists() for n in ta.values()),'fixture alias not fresh')
 fs=fp.read_bytes()
 for key in ('app','scripts','config'):fs=fs.replace(na[key].encode(),ta[key].encode())
 need(fs==(pd/ta['fsgame']).read_bytes(),'fixture fsgame non-alias delta vs final accepted normal')
 need(H(D/m['seed']['source'])==m['seed']['sha256'] and (D/m['seed']['source']).stat().st_size==m['seed']['bytes'],'genuine raw source seed changed')
 # Preserve own final model seed status and exact source evidence; production accepted normal is never modified.
 result=dict(m);result.update(status='SEALED_ACTUAL_QUALIFIED_NORMAL_V4_BIN_BOUND_PENDING_ROOT_GO_NO_STAGE_NO_LAUNCH',source_only_manifest_sha256=H(mp),source_index_sha256=H(idx),actual_final_v4_bin=bin_name,actual_final_v4_stage=rec(stagep),actual_final_v4_gateoff=rec(gatep),actual_qualified_normal_stage=rec(np),actual_qualified_normal_aliases=na,actual_qualified_normal_source_scripts=str(sp),actual_qualified_normal_source_configs=str(cp),actual_final_lua_and_raw_seed_proofs=check,actual_model_seed_preflight_receipt=rec(pf),actual_readonly_preflight=dict(full58_rehashed=True,normal_pristine=True,normal_fsgame_reverse_alias_exact=True,all_payloads_rehashed=True,target_scripts_canonical=canon(st),target_config_canonical=canon(ct),all_target_aliases_absent=True),scope_final='Exact accepted normal only, actual source/build/normal/model/seed binding finished. Staging and launch separate root GO. Prior test controls preserve actual new UI metadata and native screenshot/hash/hovers.')
 out=pd/'manifest.binary_bound.sealed.json'
 if x.emit:
  need(not out.exists(),'refusing to overwrite immutable final seal');out.write_text(json.dumps(result,ensure_ascii=True,indent=2)+'\n',encoding='ascii');print(out,H(out))
 else: print(json.dumps({'status':'PASS_EXACT_MECHANICS_V4_BIND_PREFLIGHT_ONLY_NOT_EMITTED','case':x.case,'target_scripts':m['target_scripts'],'target_config':m['target_config'],'actual_normal_sha256':H(np),'actual_native_stage_sha256':H(stagep)},indent=2))
if __name__=='__main__':main()

