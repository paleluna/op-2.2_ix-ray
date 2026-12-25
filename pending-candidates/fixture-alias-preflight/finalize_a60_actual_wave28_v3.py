#!/usr/bin/env python3
"""Seal A60 only after exact accepted Wave28 NORMAL actual stage receipt.
No active source/game edits or launch. Final output is a new pending manifest.
"""
from pathlib import Path
import argparse,ctypes,hashlib,json,re,runpy,sys
R=Path(r'C:\git\op-2.2_ix-ray');P=R/'pending-candidates'
D=Path('C:/project/\u041e\u041f-2.2. dev')
OUT=P/'wave28-native-trade-a60-pending'
H=lambda b:hashlib.sha256(b).hexdigest()
M=OUT/'A60_NATIVE_TRADE_MANIFEST.pending.json'
M_SHA='3eca583b40e3d6b2636e0c92210b62291955dd9242ca6cead5f31b3e1fd2baf4'
NATIVE=R/'docs/WAVE27B_STOP_NULL_GUARD_CANDIDATE_BUILD_STAGE_VERIFIED.json'
NATIVE_SHA='02f74a22862580e005f97938d78dc947a1dfde26a85c90fbaaf9fe4e0f9539d3'
A59=R/'docs/WAVE28_A59_WAVE27B_COLD_SAFE_REGRESSION_VERIFIED.json'
A59_SHA='5e1a43f9a3a46919621bd744a74eef0d6787ffe9c157bb4690327e00d12b5a72'
def exact(path,sha):
    path=path.resolve(strict=True);assert re.fullmatch('[a-f0-9]{64}',sha) and H(path.read_bytes())==sha,path
    return json.loads(path.read_bytes())
def canon(d):return H(json.dumps(dict(sorted(d.items())),ensure_ascii=False,separators=(',',':')).encode())
def scan(root):return {p.relative_to(root).as_posix():H(p.read_bytes()) for p in root.rglob('*') if p.is_file()}
def main():
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('--normal-stage-doc',type=Path,required=True)
    a.add_argument('--normal-stage-doc-sha',required=True)
    a.add_argument('--raw-normal-stage',type=Path,required=True)
    a.add_argument('--root-authorized',action='store_true')
    v=a.parse_args();assert v.root_authorized,'root has not explicitly released W28 actual stage for A60 bind'
    assert v.normal_stage_doc.resolve().is_relative_to((R/'docs').resolve())
    assert v.raw_normal_stage.resolve().is_relative_to((R/'.local/reports/runtime').resolve())
    j=exact(v.normal_stage_doc,v.normal_stage_doc_sha)
    stage=exact(v.raw_normal_stage,j['normal_stage_sha256'])
    assert stage==j['normal_stage'] and stage['profile_initial_empty'] and stage['no_test_fixture_hooks'] and not stage['game_launched'] and j['normal_a01_still_pristine']
    assert stage['bin_stage_sha256']=='20a20fdbd4f3399c1db00513bf17f64b037bbb2d13a7426a8f8a59ca65570f22'
    m=exact(M,M_SHA)
    assert m['source_wave28_actual_stage_receipt_sha256'] is None and m['native_bin'] is None
    # Require exact source and actual accepted stage identities, not pending plan.
    sm=stage.get('scripts');cm=stage.get('config')
    assert isinstance(sm,dict) and isinstance(cm,dict)
    src=Path(m['source_scripts']).resolve(strict=True);cfg=Path(m['source_configs']).resolve(strict=True)
    assert src.parent==D.resolve() and cfg.parent==D.resolve()
    assert src.name=='_op22_wave28_normal_scripts_a01' and cfg.name=='_op22_wave28_normal_configs_a01'
    assert Path(sm['target']).resolve()==src and Path(cm['target']).resolve()==cfg
    assert sm['count']==704 and sm['canonical']==m['source_projected_scripts_canonical']
    assert cm['count']==5270 and cm['canonical']==m['source_projected_configs_canonical']
    normal_manifest=stage['sealed_plan_sha256']
    assert j['smoke_clone_stage']['sealed_plan_sha256']==normal_manifest
    assert normal_manifest=='0e12525b3bc161c9a0f275f7b03c457dc314e7f0df9b7fd0531aae84c10b14b7'
    normal_sealed=P/'wave28-normal-promotion-pending/WAVE28_NORMAL_CANDIDATE_PLAN.sealed.json'
    assert H(normal_sealed.read_bytes())==normal_manifest
    ss,cc=scan(src),scan(cfg)
    assert len(ss)==704 and canon(ss)==sm['canonical'] and len(cc)==5270 and canon(cc)==cm['canonical']
    assert ss['nsafe/safe_storageviewer.script']==m['source_projected_pure_script_delta']['after']
    assert ss['nsafe/safe_stealmanager.script']=='62bc7e83a2529f619e86e5ebded27261916b15d2ed0dfa7ec16a416134cd1748'
    assert ss['binders/bind_restrictor.script']=='667b7897184500022f6ed2cf4cd0a621dc534442c26dcbfc10ec71fa96a0b75c'
    assert ss['xr_logic.script']=='29612d13b4b2ad928731a4ad257334d0749af05c056fd5cc6e1bd81e5b9df47b'
    assert cc['system.ltx']==m['source_projected_normal_system_sha256']
    assert cc['ui/ui_movies.xml']==m['fast_intro_only']['normal_before']
    assert cc['op22_params.ltx']==m['source_normal_pristine_params_sha256']
    system=(cfg/'system.ltx').read_bytes()
    for gate in m['normal_four_gates_true']:assert re.search(rb'(?m)^'+gate.encode()+rb'\s*=\s*true(?:\s|;|$)',system),gate
    assert b'save_menu_health_diagnostics' not in system
    # Exact A59 successful native scope; accepted new native bin all58.
    a59=exact(A59,A59_SHA);assert a59['status']=='FULL_SCOPED_WAVE27B_COLD_GATE_ON_REGRESSION_AND_ALL_THREE_NATIVE_RAW_VERIFIERS_PASS'
    assert a59['native_run']['exit_code']==0 and a59['native_run']['natural_exit']
    nd=exact(NATIVE,NATIVE_SHA);nb=nd['actual_stage'];binname=nb['dev_bin_name']
    assert binname=='bin_ixray_wave27b_script_dialog_stop_candidate_a01'
    sb=stage.get('bin')
    if isinstance(sb,dict):sb=sb.get('alias') or sb.get('target') or sb.get('path')
    assert isinstance(sb,str) and Path(sb).name==binname,'accepted NORMAL stage native bin differs'
    binpath=D/binname;hashes={x['name']:x['sha256'] for x in nb['files']}
    assert len(hashes)==58 and {f.name for f in binpath.iterdir() if f.is_file()}==set(hashes)
    for name,sha in hashes.items():assert H((binpath/name).read_bytes())==sha,name
    assert hashes['lua51.dll']==m['source_only_actual_lua_library']['dll_sha256']
    # Accepted normal fsgame must match exact projected bytes used to derive fresh A60.
    fs=D/'fsgame_wave28_normal_a01.ltx';assert H(fs.read_bytes())==m['fsgame']['projected_normal_fsgame_sha256']
    assert all(not (D/x).exists() for x in m['aliases'].values()),'A60 aliases no longer fresh'
    for name,sha in m['artifacts_sha256'].items():assert H((OUT/name).read_bytes())==sha,name
    assert H((OUT/'A60_ALIAS_PREFLIGHT_RECEIPT.json').read_bytes())=='f0a2ee9407394eae6b73c043c1910a77a00d43607cf15864d234f6d6ac828737'
    # Verify actual source preimages and canonical projected target exactly again.
    s,c=dict(ss),dict(cc)
    for row in m['files']:
        target=s if row['kind']=='scripts' else c
        assert target.get(row['target'])==row['before'],row['target']
        target[row['target']]=row['after']
    assert len(s)==706 and canon(s)==m['scripts_target_canonical'] and len(c)==5270 and canon(c)==m['configs_target_canonical']
    sys.path.insert(0,str(R/'tools'));from verify_native_patch_chain import apply_delta
    for kind,rec in m['patches'].items():
        patch=(OUT/rec['file']).read_bytes();assert H(patch)==rec['sha256']
        parts=patch.split(b'--- a/')[1:];rows=[r for r in m['files'] if r['kind']==kind and r['before'] is not None]
        assert len(parts)==len(rows)
        for part,row in zip(parts,rows):
            old=((src if kind=='scripts' else cfg)/row['target']).read_bytes()
            assert H(old)==row['before'] and apply_delta(old,part)==(OUT/row['postimage']).read_bytes(),row
    L=ctypes.CDLL(str(binpath/'lua51.dll'));L.luaL_newstate.restype=ctypes.c_void_p
    L.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];L.luaL_loadbuffer.restype=ctypes.c_int
    L.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];L.lua_tolstring.restype=ctypes.c_char_p;L.lua_close.argtypes=[ctypes.c_void_p]
    synt={}
    for row in m['files']:
        if row['kind']!='scripts':continue
        b=(OUT/row['postimage']).read_bytes();ls=L.luaL_newstate();code=L.luaL_loadbuffer(ls,b,len(b),row['target'].encode());err=L.lua_tolstring(ls,-1,None) if code else None;L.lua_close(ls);assert code==0,(row['target'],err);synt[row['target']]=H(b)
    assert synt==m['source_only_actual_lua_library']['full_exact_chunks']
    # Exact model receipt uses identical actual Lua DLL/source chunks, not a new game claim.
    model=exact(OUT/m['actual_extracted_models']['receipt'],m['actual_extracted_models']['sha256'])
    assert model['dll_sha256']==hashes['lua51.dll'] and model['controller_sha256']==synt['op22_a55_native_trade.script']
    assert H(Path(m['seed']['source']).read_bytes())==m['seed']['sha256']
    checker=runpy.run_path(str(P/'fixture-alias-preflight/verify_fixture_aliases_v2.py'))
    assert checker['check'](M)['status']=='PASS'
    m.update(status='SEALED_A60_ACTUAL_ACCEPTED_WAVE28_NORMAL_SOURCE_BIN_NO_STAGE_NO_LAUNCH',
        source_wave28_actual_stage_receipt_sha256=j['normal_stage_sha256'],
        source_wave28_actual_stage_doc_sha256=v.normal_stage_doc_sha,
        source_wave28_actual_normal_manifest_sha256=normal_manifest,
        source_actual_scripts_canonical=canon(ss),source_actual_configs_canonical=canon(cc),
        required_actual_source_before_final_seal=False,
        native_bin=binname,native_hashes=hashes,required_actual_native_stage_receipt_sha256=nd['stage_receipt_sha256'],
        actual_native_durable_stage_doc_sha256=NATIVE_SHA,actual_a59_full_receipt_sha256=A59_SHA,
        prior_pending_manifest_sha256=M_SHA,alias_preflight_receipt_sha256='f0a2ee9407394eae6b73c043c1910a77a00d43607cf15864d234f6d6ac828737',
        actual_bound_lua_syntax={'dll_sha256':hashes['lua51.dll'],'exact_chunks':synt,'count':5},
        finalizer_sha256=H(Path(__file__).read_bytes()))
    out=OUT/'A60_NATIVE_TRADE_MANIFEST.sealed.json';assert not out.exists()
    out.write_bytes(json.dumps(m,ensure_ascii=True,indent=2).encode()+b'\n')
    assert checker['check'](out)['status']=='PASS'
    print(json.dumps({'manifest':str(out),'sha256':H(out.read_bytes()),'source_scripts':canon(ss),
        'source_configs':canon(cc),'native_bin':binname,'native_all58':True,
        'target_scripts':canon(s),'target_configs':canon(c),'alias_preflight':'PASS',
        'stage':False,'launch':False},indent=2))

if __name__=='__main__':main()