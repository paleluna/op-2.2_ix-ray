"""Stage exact original OP WeatherManager initialization repair outside game roots; no deploy."""
from pathlib import Path
import argparse,hashlib,zlib,difflib,json
p=argparse.ArgumentParser();p.add_argument('--dev',required=True,type=Path);p.add_argument('--original',required=True,type=Path);p.add_argument('--out',required=True,type=Path);a=p.parse_args();dev=a.dev.resolve(strict=True);orig=a.original.resolve(strict=True);out=a.out.resolve();assert dev.name.lower().endswith(' dev') and all(not out.is_relative_to(x) for x in (dev,orig));sha=lambda b:hashlib.sha256(b).hexdigest();rel='gamedata/scripts/level_weathers.script';before=(dev/rel).read_bytes();assert sha(before)=='27c0c0496090615e1a9028a94106d7f739c29f1a257fd51b92707f7daef07f44'
with (orig/'gamedata.db_bdata_0').open('rb') as f:f.seek(55984105);archive=f.read(16281)
assert archive==before and zlib.crc32(archive)==0x2ebc3056
nl=b'\r\n' if b'\r\n' in before else b'\n';after=before
edits=[(b'function WeatherManager:select_weather(force)',b'function WeatherManager:select_weather(force, initialize_native_weather)'),(b'\t\t\tlevel.set_weather(self.cur_weather,false)',b'\t\t\t-- On level/actor reset, discard the preloaded unrelated native cycle.\n\t\t\t-- Timed dynamic changes retain their original interpolation; active WFX is not cancelled.\n\t\t\tlocal initialize = initialize_native_weather == true and not level.is_wfx_playing()\n\t\t\tlevel.set_weather(self.cur_weather,initialize)'),(b'    self:select_weather(false)',b'    self:select_weather(false,true)')]
for x,y in edits:
 x=x.replace(b'\n',nl);y=y.replace(b'\n',nl);assert after.count(x)==1;after=after.replace(x,y,1)
patch=b''.join(difflib.diff_bytes(difflib.unified_diff,before.splitlines(keepends=True),after.splitlines(keepends=True),('a/'+rel).encode(),('b/'+rel).encode(),lineterm=b'\n'))
m={'status':'REVIEW_ONLY_NOT_RUNTIME_VERIFIED','patch_sha256':sha(patch),'files':[{'file':rel,'before_sha256':sha(before),'after_sha256':sha(after)}],'source_archive':{'name':'gamedata.db_bdata_0','offset':55984105,'bytes':16281,'crc32':'2ebc3056','sha256':sha(before)},'scope':'Only WeatherManager:reset (game begin/load/level transition) explicitly initializes actual authored native cycle, if original blowout/HT guard permits and no active native WFX. Preserve all timed dynamic transition selection/probability/state/save/load, active effect using existing nonforced underlying cycle selection, and idol default true behavior. No weather/time/color/settings/gamma alteration or native build.'}
out.mkdir(parents=True,exist_ok=True)
for name,v in [('op22-gamedata-weather-reset.patch',patch),('GAMEDATA_WEATHER_RESET.json',json.dumps(m,indent=2).encode()),('before.script',before),('after.script',after)]:
 f=out/name
 if f.exists():assert f.read_bytes()==v
 else:f.write_bytes(v)
print(json.dumps(m,indent=2))
