import sys,importlib.util,json
from pathlib import Path
r,d=map(Path,sys.argv[1:]);s=importlib.util.spec_from_file_location('f',r/'pending-candidates/wave13-v137-runtime/retry-a02/v137_runtime_fixture.py');f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
a,e,rows=f.records(r,d/'_appdata_ixray_v137_a02/savedgames/op22_v137_a02_output.scop',d/'bin_ixray_wave13/lzo2.dll',137);f.require(a=='8c865e8607f164b2ed5c9ae72d7efb786f4c21005b90097c32984d1eb3794c54','wrong immutable output')
proof={}
for id in (38947,38953,38955):
 q=rows[id];p=f.base_visual(q['state']);p.take('BBBf');n=p.take('I');f.require(n<=4096,'invalid out');out=[p.take('H') for _ in range(n)];n=p.take('I');f.require(n<=4096,'invalid in');inside=[p.take('H') for _ in range(n)];proof[str(id)]={'section':q['section'],'name':q['name'],'out':out,'in':inside};f.require(1779 in inside,'did not find exact actual reload stale ID in raw queued input')
zone=rows[1779];f.require(zone['name']=='amk_zone_sakbuzz_strong1779','exact target mismatch');print(json.dumps({'scope':'immutable actual v137 output reused as reload input; subsequent correct runtime release logged, no resave after reload. Raw queued source refs still present BEFORE release, not after.','sha':a,'zone1779':{'section':zone['section'],'name':zone['name']},'owners':proof},indent=2))
