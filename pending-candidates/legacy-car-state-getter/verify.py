from pathlib import Path
import hashlib,difflib,json,argparse,re
P=Path(__file__).resolve().parent
H=lambda b:hashlib.sha256(b).hexdigest()
FILES={
 'src/xrGame/Car.h': ('87f3398b9ca6b5d5e7cc103bea399ade96ae60b6d5d55d271768ea5c34d5ef71',b'\t\t\tu32\t\t\t\tExplodeTime\t\t\t\t\t()\t\t\t;\r\n',b'\tbool IsLegacyExploded() const { return b_exploded; }\r\n'),
 'src/xrGame/CarScript.cpp': ('35d9addee7b1272643a7454d2f3a58dc2a51b80c690a273078cf895d5e1bd8c5',b'\t\t.def("CarExplode",\t\t&CCar::CarExplode)\r\n',b'\t\t.def("IsExploded",\t\t&CCar::IsLegacyExploded)\r\n'),
}
# Match complete exact anchor. Car.h alignment is deliberately derived only from exact verified header.
def generate(src):
 manifest=[];patch=[]
 for name,(expected,a,added) in FILES.items():
  raw=(src/name).read_bytes();assert H(raw)==expected,(name,'preimage differs')
  if name.endswith('Car.h'):
   matches=[l for l in raw.splitlines(keepends=True) if re.fullmatch(rb'\s*u32\s+ExplodeTime\s*\(\)\s*;\r\n',l)]
   assert len(matches)==1; a=matches[0]
   assert raw.count(b'bool\tb_exploded;')==1 and b'IsLegacyExploded' not in raw
  else:assert b'"IsExploded"' not in raw
  assert raw.count(a)==1,(name,'anchor not unique');b=raw.replace(a,a+added,1);assert b.count(added)==1 and b.replace(added,b'',1)==raw
  diff=list(difflib.diff_bytes(difflib.unified_diff,raw.splitlines(keepends=True),b.splitlines(keepends=True),fromfile=('a/'+name).encode(),tofile=('b/'+name).encode(),n=3));patch.extend(diff)
  manifest.append({'file':name,'before_sha256':expected,'after_sha256':H(b),'added_ascii':added.decode('ascii').strip(),'bytes_before':len(raw),'bytes_after':len(b)})
 return b''.join(patch),manifest

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--native-root',required=True,type=Path);ap.add_argument('--write',action='store_true');a=ap.parse_args();d,m=generate(a.native_root);q=P/'op22-native-car-legacy-exploded-getter.patch';out={'status':'OFFLINE_EXACT_SOURCE_REPLAY_ONLY_RUNTIME_UNTESTED','old_original_contract':'Lua CCar.IsExploded -> FUN_180372740 returns byte this+0x6e8. Original registered CarExplode FUN_180939960 checks/sets same byte. Current native CCar stores analogous b_exploded. Read-only getter uses this state rather than CExplosive completion flag.','separate_gap':'original P2 vis_script_objects/vis_script_valid/vis_script_color callback dispatch absent current IX, one active authored UI section. Do not equate state getter with whole visual feature.','scope':'two additions only, no mutation or new gameplay logic, distinct native method name avoids hiding inherited CExplosive::IsExploded','patch_sha256':H(d),'files':m}
 if a.write:
  assert not q.exists();q.write_bytes(d);(P/'CAR_LEGACY_EXPLODED_GETTER.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
 else:
  assert q.read_bytes()==d;assert json.loads((P/'CAR_LEGACY_EXPLODED_GETTER.json').read_text(encoding='utf-8'))==out
 print(json.dumps(out,indent=2))
if __name__=='__main__':main()
