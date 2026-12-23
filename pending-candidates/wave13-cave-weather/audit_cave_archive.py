from pathlib import Path
import sys,zlib,hashlib,json
repo,orig,dev=map(Path,sys.argv[1:]);sys.path.insert(0,str(repo/'.local/agent-staging/detail-resource'));from archive_index_probe import index
sha=lambda x:hashlib.sha256(x).hexdigest()
files=['scripts/level_weathers.script','scripts/amk/amk_mod.script','scripts/amk/amk_hideouts.script','scripts/horrortime.script','scripts/inventory.script','scripts/xr_effects.script','configs/game_maps_single.ltx','configs/weathers/environment.ltx','configs/weathers/weather_indoor.ltx','configs/weathers/weather_blowout.ltx','configs/weathers/weather_horror.ltx','configs/weathers/weather_surge.ltx','configs/weathers/weather_dynamic.ltx']
p=orig/'gamedata.db_bdata_0';mode,records=index(p);out={}
for rel in files:
 possible=[rel,rel.replace('configs/','config/'),'gamedata/'+rel,'gamedata/'+rel.replace('configs/','config/')];ks=sorted({k for k in possible if k in records});assert len(ks)==1,(rel,ks);n,m,crc,ptr=records[ks[0]];assert n==m,(rel,n,m);withbytes=None
 with p.open('rb') as f:f.seek(ptr);b=f.read(m)
 assert len(b)==n and zlib.crc32(b)==crc;d=(dev/'gamedata'/rel).read_bytes();out[rel]={'archive_record':ks[0],'offset':ptr,'bytes':n,'crc32':f'{crc:08x}','original_sha':sha(b),'dev_sha':sha(d),'exact':b==d}
 if rel.endswith('amk_hideouts.script'):
  import re
  pattern=rb'(?ms)^blowout_types\s*=\s*\{.*?^\}'
  orig_type=re.search(pattern,b);dev_type=re.search(pattern,d);assert orig_type and dev_type and orig_type[0]==dev_type[0] and re.search(rb'(?m)^\s*peshera=1,',orig_type[0]);out[rel]['exact_blowout_types_block']=True
 if rel.endswith('weather_indoor.ltx'):assert b.replace(b'ambient_env_NPP',b'ambient_env_npp')==d
 if rel.endswith('level_weathers.script'):assert sha(b)=='27c0c0496090615e1a9028a94106d7f739c29f1a257fd51b92707f7daef07f44' and sha(d)=='c71a501f8cb343b2c36f4f7b4fc2b00dde72b1998d64a5ce752f3dd8f481455e'
print(json.dumps({'archive':p.name,'mode':mode,'rows':out},indent=2))


