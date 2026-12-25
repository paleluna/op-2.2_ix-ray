#!/usr/bin/env python3
"""Apply pending exact patch in memory; compile full extracted candidate KillEntity with MSVC modeled services."""
import argparse, hashlib, json, pathlib, re, subprocess
sha=lambda x: hashlib.sha256(x).hexdigest()
def patch_bytes(source,patch):
    lines=source.splitlines(keepends=True); pl=patch.splitlines(keepends=True); result=[]; pos=0; i=2
    while i<len(pl):
        m=re.match(rb'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@',pl[i]); assert m,pl[i]; start=int(m.group(1))-1; result+=lines[pos:start]; pos=start; i+=1
        while i<len(pl) and not pl[i].startswith(b'@@'):
            mark,line=pl[i][:1],pl[i][1:]
            if mark in (b' ',b'-'): assert lines[pos]==line; pos+=1
            if mark in (b' ',b'+'): result.append(line)
            assert mark in (b' ',b'-',b'+'); i+=1
    return b''.join(result+lines[pos:])
def main():
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('--entity',required=True,type=pathlib.Path);a.add_argument('--system',required=True,type=pathlib.Path);a.add_argument('--out',required=True,type=pathlib.Path);a.add_argument('--vcvars',required=True,type=pathlib.Path);x=a.parse_args(); here=pathlib.Path(__file__).parent; meta=json.loads((here/'LEGACY_ACTOR_DEATH_MANIFEST.json').read_text()); assert not x.out.exists()
    native=x.entity.read_bytes(); cfg=x.system.read_bytes(); assert sha(native)==meta['native']['before_sha256'] and sha(cfg)==meta['gamedata']['before_sha256']
    patch=(here/'op22-native-legacy-actor-death.patch').read_bytes(); data=(here/'op22-gamedata-legacy-actor-death.patch').read_bytes(); assert sha(patch)==meta['native']['patch_sha256'] and sha(data)==meta['gamedata']['patch_sha256']
    after=patch_bytes(native,patch); cp=patch_bytes(cfg,data); assert sha(after)==meta['native']['after_sha256'] and sha(cp)==meta['gamedata']['after_sha256']
    start=after.index(b'void CEntity::KillEntity('); end=after.index(b'\r\nvoid CEntity::reinit()',start); extracted=after[start:end]; assert b'legacy_actor_death_emit' in extracted
    x.out.mkdir(parents=True); src=x.out/'probe.cpp'; src.write_bytes((here/'harness_prefix.h').read_bytes()+b'\n'+extracted+b'\n'+(here/'harness_cases.h').read_bytes()); bat=x.out/'compile.bat'; bat.write_text(f'@echo off\ncall "{x.vcvars}" >nul\ncl.exe /nologo /EHsc /std:c++20 /MD /DNDEBUG /utf-8 probe.cpp /Fe:probe.exe\nexit /b %errorlevel%\n',encoding='ascii'); build=subprocess.run(['cmd.exe','/d','/c',str(bat)],cwd=x.out,capture_output=True,text=True); print(build.stdout,build.stderr); assert build.returncode==0
    run=subprocess.run([str(x.out/'probe.exe')],cwd=x.out,capture_output=True,text=True); print(run.stdout,run.stderr); assert run.returncode==0
    assert sha(x.entity.read_bytes())==sha(native) and sha(x.system.read_bytes())==sha(cfg)
    report={'status':'exact extracted MSVC release-style model PASS; actual engine runtime pending','output':run.stdout.strip(),'candidate_entity_sha256':sha(after),'candidate_system_sha256':sha(cp),'extracted_function_sha256':sha(extracted),'probe_cpp_sha256':sha(src.read_bytes()),'probe_exe_sha256':sha((x.out/'probe.exe').read_bytes()),'sources_unchanged':True}; (x.out/'report.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
if __name__=='__main__':main()
