from pathlib import Path
import hashlib,json,re,argparse
H=lambda b:hashlib.sha256(b).hexdigest()
a=argparse.ArgumentParser();a.add_argument('--game',type=Path,required=True);a.add_argument('--native-root',type=Path,required=True);x=a.parse_args();g=x.game;n=x.native_root/'src';o=g/'bin_decompiled/modules/xrGame.dll/pseudocode.c';b=o.read_bytes();assert H(b)=='5925245a354098fe92a3f2d4ee57c9bfec131a22bf96c402b940a3169f0b39cb';t=b.decode('utf-8',errors='replace');assert re.search(r'undefined1 FUN_180372740\(longlong param_1\)\s*\{\s*return \*\(undefined1 \*\)\(param_1 \+ 0x6e8\);\s*\}',t);m=re.search(r'/\* FUNCTION FUN_180939960 @ 180939960 \*/([\s\S]*?)/\* FUNCTION',t);assert m and "if (*(char *)(param_1 + 0x6e8) == '\\0')" in m[1] and '*(undefined1 *)(param_1 + 0x6e8) = 1;' in m[1];assert 'local_58 = FUN_180372740;' in t and '"IsExploded",&local_58,' in t and 'local_68 = FUN_180939960;' in t and '"CarExplode",&local_68,' in t
q=g/'gamedata/scripts/vis_script.script';v=q.read_bytes();assert H(v)=='6538dbfa3d585f6d5fd489384a6dd298d3321a182971ccf0ab94eeb48ad209ff' and b'check_object:get_car():IsExploded()' in v
q=g/'gamedata/configs/weapons/w_binoc.ltx';c=q.read_bytes();assert H(c)=='37730077eccc10832d8f5512e0b0b5e36d47c3dee45487b52d9a054dec926aca';keys=(b'vis_script_objects',b'vis_script_valid',b'vis_script_color');assert all(k in c and b'"'+k+b'"' in b for k in keys)
refs={k.decode():[] for k in keys};callers=[];getter=[];files=0
for p in n.rglob('*'):
 if p.is_file() and p.suffix.lower() in ('.cpp','.h','.hpp','.c','.inl'):
  files+=1;raw=p.read_bytes()
  for k in keys:
   if k in raw:refs[k.decode()].append(p.relative_to(n).as_posix())
  if b'"IsExploded"' in raw:getter.append(p.relative_to(n).as_posix())
for p in (g/'gamedata/scripts').rglob('*.script'):
 raw=p.read_bytes()
 if b'IsExploded' in raw:callers.append(p.relative_to(g).as_posix())
assert all(not x for x in refs.values()) and not getter and callers==['gamedata/scripts/vis_script.script']
car=(n/'xrGame/Car.cpp').read_bytes();assert H(car)=='bd38477ccaa22bf29b7c6255180027576fd97ee26057ed6832a78159f72dec94' and car.count(b'b_exploded = true;')>=2 and b'if (b_exploded)' in car
result={'status':'OFFLINE_ORIGINAL_BYTE_CONTRACT_AND_CURRENT_GAP_VERIFIED','original_pseudocode_sha':H(b),'original_wrapper':'FUN_180372740 return this+0x6e8 as one byte, registered IsExploded','original_retained_state':'same byte checked and written by separately registered FUN_180939960','original_live_caller_sha':H(v),'actual_current_lua_refs':callers,'original_config_sha':H(c),'current_native_source_files_searched':files,'current_native_literal_getter_refs':getter,'current_native_literal_visual_dispatch_refs':refs,'current_state_source_sha':H(car),'note':'literal source absence does not prove all equivalent behavior, but current native WeaponBinocularsVision lacks these explicit original original script keys. Getter alias independently correct, callback dispatch support is not restored by it.'};print(json.dumps(result,indent=2))
