"""Read-only actual Wave11 map authority runtime log checker.
A real fresh-game log must contain all seven exact fallback selections, no stale
map textures, completed sync and no fatal. This does not claim visual proof.
"""
from pathlib import Path
import argparse,collections,hashlib,json,re
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--engine-log',required=True,type=Path);p.add_argument('--baseline-log',type=Path);p.add_argument('--runtime-json',type=Path);p.add_argument('--expected-bin');a=p.parse_args();rows=json.loads((Path(__file__).with_name('MAP_AUTHORITY_EVIDENCE.json')).read_bytes())['levels'];expected={x['name']:(x['stale_texture'],x['global_texture'] or 'ui/ui_nomap2') for x in rows};no_map={name for name,(src,dst) in expected.items() if dst=='ui/ui_nomap2'}
def read(f):return f.read_bytes()
def normalized(s):return s.replace('\\','/').lower()
def missing(b):return collections.Counter(normalized(x.decode('ascii')) for x in re.findall(rb"Can.t find texture '([^'\r\n]+)'",b,re.I) if normalized(x.decode('ascii',errors='replace')).startswith('map/'))
b=read(a.engine_log);sha=lambda x:hashlib.sha256(x).hexdigest();found=collections.Counter();details=[]
for m in re.finditer(rb'OP22 map authority fallback \[([^\]]+)\]: (\S+) -> (\S+)',b):
    n,source,target=(x.decode('ascii') for x in m.groups());pair=(normalized(source),normalized(target));assert n in expected and pair==expected[n],(n,pair);found[n]+=1;details.append((n,*pair))
assert set(found)==set(expected),(found,expected)
missing_map=missing(b);assert not (set(missing_map)&{src for src,t in expected.values()}),missing_map
# A missing canonical map or no-map file would also make this evidence inadequate.
assert not (set(missing_map)&{t for src,t in expected.values()}),missing_map
for name in no_map:assert re.search(rb'default LevelMap used for level\['+name.encode('ascii')+rb'\]',b),name
sync=len(re.findall(rb'\* End of synchronization A\[1\] R\[1\]',b));assert sync>=2,sync;assert b'* Creating new game' in b and not re.search(rb'(?m)^FATAL ERROR\s*$',b), 'fresh game incomplete or fatal'
result={'status':'PASS actual native map authority selection, not visual validation','log_sha256':sha(b),'fallback_counts':dict(found),'positive_selections':len(expected),'fallback_targets':{n:t for n,(s,t) in expected.items()},'intentional_no_map_levels':sorted(no_map),'remaining_missing_map_textures':dict(missing_map),'sync_count':sync,'visual_verified':False}
if a.baseline_log:
    old=a.baseline_log.read_bytes();old_missing=missing(old);assert {s for s,t in expected.values()}<=set(old_missing),'baseline did not reproduce all seven original warnings';assert not (set(missing_map)-set(old_missing)),'new missing map texture warning';result['baseline_log_sha256']=sha(old);result['baseline_stale_map_warnings']={s:old_missing[s] for s,t in expected.values()}
if a.runtime_json:
    report=json.loads(a.runtime_json.read_text(encoding='utf-8-sig'));assert report['log_sha256'].lower()==sha(b) and report['exit_code']==0 and report['reached_new_game'];assert not report.get('fatal_fields');
    if a.expected_bin:assert report['bin']==a.expected_bin
    result['engine_sha256']=report['engine_sha256'];result['bin']=report['bin'];result['exit_code']=report['exit_code']
elif a.expected_bin:raise ValueError('--expected-bin requires --runtime-json')
print(json.dumps(result,indent=2))
