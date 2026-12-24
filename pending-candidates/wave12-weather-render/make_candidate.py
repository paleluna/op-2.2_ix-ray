"""Generate separate weather-format and R2 deferred legacy lighting candidates.
Review only: no deployment, no live game/source edits. Exact SHA guards.
"""
from pathlib import Path
import argparse,difflib,hashlib,json,re,subprocess,shutil
P=argparse.ArgumentParser(description=__doc__);P.add_argument('--repo',required=True,type=Path);P.add_argument('--game',required=True,type=Path);P.add_argument('--output',required=True,type=Path);a=P.parse_args();repo=a.repo.resolve(strict=True);dev=a.game.resolve(strict=True);out=a.output.resolve();src=repo/'.local/ixray-source';assert dev.name.lower().endswith(' dev') and not out.is_relative_to(dev) and not out.is_relative_to(src)
base='ebfe2458295a73b4e3e1c011576a5f621f629ce4';assert subprocess.check_output(['git','-C',str(src),'rev-parse','HEAD']).decode().strip()==base
sha=lambda x:hashlib.sha256(x).hexdigest()
def put(name,b):
 p=out/name;p.parent.mkdir(parents=True,exist_ok=True)
 if p.exists():assert p.read_bytes()==b,p
 else:p.write_bytes(b)
def patch(root,name,manifest,edits,scope,native):
 diff=b'';records=[]
 for rel,h0,transforms in edits:
  old=(root/rel).read_bytes();assert sha(old)==h0,(rel,sha(old));nl=b'\r\n' if b'\r\n' in old else b'\n';new=old
  for x,y in transforms:
   x=x.replace(b'\n',nl);y=y.replace(b'\n',nl);assert new.count(x)==1,rel;new=new.replace(x,y)
  assert new!=old;d=b''.join(difflib.diff_bytes(difflib.unified_diff,old.splitlines(keepends=True),new.splitlines(keepends=True),('a/'+rel).encode(),('b/'+rel).encode(),lineterm=b'\n'));diff+=d;records.append({'file':rel,'before_sha256':h0,'after_sha256':sha(new)});put('after/'+rel,new)
 m={'patch_sha256':sha(diff),'files':records,'scope':scope,'status':'REVIEW_ONLY_NOT_RUNTIME_VERIFIED'}
 if native:m['source_commit']=base
 put(name,diff);put(manifest,json.dumps(m,indent=2).encode()+b'\n');print(json.dumps(m,indent=2))
patch(src,'op22-native-weather-format.patch','NATIVE_WEATHER_FORMAT.json', [('src/xrEngine/Environment_misc.cpp','74057b9a0442d240903a8c33d77121aa204151b4a1039a409fa2ad9ceacf24e6',[(b'\t\toldStyle = true;\n\t}\n\n\tIvector3 tm',b'\t\toldStyle = true;\n\t}\n\told_style = oldStyle;\n\n\tIvector3 tm')])], 'Preserve actual loaded legacy named-section classification on descriptor for cycles; unchanged modern and no-config sentinels. WeatherFX explicit assignment, mixer, copy, colors, weather time selection untouched.',True)
patch(src,'op22-native-r2-legacy-light.patch','NATIVE_R2_LEGACY_LIGHT.json',[('src/Layers/xrRenderPC_R2/r2_rendertarget_phase_combine.cpp','f78945baf1420399cfbd3d46487305660a412ba875a929d681c0a6e0d94905d3',[(b'\t\tRCache.set_c\t\t\t\t("env_color",\t\tenvclr\t);\n\t\tRCache.set_c\t\t\t\t("fog_color",\t\tfogclr\t);\n\t\tRCache.set_c\t\t\t\t("ssao_params"',b'\t\tRCache.set_c\t\t\t\t("env_color",\t\tenvclr\t);\n\t\t// The legacy OP deferred shader used the existing sky-based envclr RGB.\n\t\t// Pass its exact units and loaded weather format independently of skybox brightness.\n\t\tRCache.set_c("L_soc_legacy_environment", envclr.x, envclr.y, envclr.z, envdesc.old_style ? 1.f : 0.f);\n\t\tRCache.set_c\t\t\t\t("fog_color",\t\tfogclr\t);\n\t\tRCache.set_c\t\t\t\t("ssao_params"')])], 'Only R2 deferred combine pass supplies original-unit existing envclr and actual loaded legacy classification. Absent constant is a native no-op. Requires weather-format member fix and guarded shader pair; no other backend/forward/volumetric pass changes.',True)
condition=b'#if defined(OP22_R2_DEFERRED_LEGACY_ENV) && defined(USE_LEGACY_LIGHT) && defined(USE_SOC_LIGHTING) && defined(USE_DIFFUSE_SKY_COLOR) && !defined(USE_BGRA_SKYCOLOR)'
patch(dev,'op22-gamedata-r2-legacy-light.patch','GAMEDATA_R2_LEGACY_LIGHT.json',[
 ('gamedata/shaders/r2/combine_1.ps.hlsl','e6458b0a6d359adf3b9df387119376cbe6560f97ab532e71715379229109ca94',[(b'#include "hmodel.hlsli"',b'#define OP22_R2_DEFERRED_LEGACY_ENV\n#include "hmodel.hlsli"')]),
 ('gamedata/shaders/r2/hmodel.hlsli','8ba7c2b31375cae2c408f5febe5e64b9313fdefe24496d60bc8861ed02bfe21a',[(b'uniform samplerCUBE sky_s1;\n',b'uniform samplerCUBE sky_s1;\n\n'+condition+b'\nuniform float4 L_soc_legacy_environment; // exact envclr RGB; W = authored legacy layout\n#endif\n'),(b'\n    // diffuse color\n',b'\n'+condition+b'\n    if (L_soc_legacy_environment.w > 0.5f)\n        weather_color.xyz = L_soc_legacy_environment.xyz;\n#endif\n\n    // diffuse color\n')])], 'R2 deferred combine only, explicit legacy options and actual legacy descriptor; preserve original shader branches for modern weather, BGRA custom override, forward render and all other renderers. No changes to gamma, weather, tonemap, sun options or ambient values. Requires corresponding native source pair.',False)
# Copy R2 tree only into a separately isolated stage for offline compiler proof. Never replace unexpected stage files.
shader_root=dev/'gamedata/shaders/r2'
for p in shader_root.rglob('*'):
 if p.is_file():
  rel=p.relative_to(shader_root);put(Path('shader-before')/rel,p.read_bytes());target=out/'after/gamedata/shaders/r2'/rel;put(Path('shader-after')/rel,target.read_bytes() if target.exists() else p.read_bytes())
# Native R2 includer checks renderer relative paths first and global shader root second.
# Merge only absent global-shared fallbacks into both isolated copies, never overwrite R2-specific files.
shared=dev/'gamedata/shaders/shared'
for p in shared.rglob('*'):
 if p.is_file():
  rel=p.relative_to(shared)
  if not (shader_root/'shared'/rel).exists():
   for state in ('shader-before','shader-after'):put(Path(state)/'shared'/rel,p.read_bytes())
print('REVIEW STAGE ONLY')
