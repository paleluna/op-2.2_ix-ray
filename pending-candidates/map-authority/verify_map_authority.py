"""Independent read-only original OP map authority verification.
Replays narrow patch against pinned current source, exact original archive records,
DEV unchanged level/global pair, existing asset DDS signatures. The independent
selection model tests positive/negative eligibility; it is not a native game run.
"""
from pathlib import Path
import argparse,copy,hashlib,importlib.util,json,math,re,struct,subprocess,zlib
P=Path(__file__).resolve().parent;ROOT=P.parents[1];m=json.loads((P/'MAP_AUTHORITY_EVIDENCE.json').read_bytes());native=json.loads((P/'NATIVE_MAP_AUTHORITY.json').read_bytes());sha=lambda b:hashlib.sha256(b).hexdigest()
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',required=True,type=Path);p.add_argument('--original-root',required=True,type=Path);p.add_argument('--source-root',required=True,type=Path);a=p.parse_args();dev=a.game_root.resolve(strict=True);orig=a.original_root.resolve(strict=True);src=a.source_root.resolve(strict=True);assert dev.name.lower().endswith(' dev') and dev!=orig

def record(e):
    af=(orig/e['archive']).resolve(strict=True);assert af.is_relative_to(orig)
    with af.open('rb') as f:f.seek(e['offset']);b=f.read(e['size'])
    assert len(b)==e['size'] and sha(b)==e['sha256'] and f'{zlib.crc32(b):08x}'==e['crc32'],e['path']
    local=(dev/'gamedata'/e['path']).resolve(strict=True);assert local.is_relative_to(dev) and local.read_bytes()==b,e['path']
    return b

def ini(b):
    out={};section=None
    for raw in b.decode('cp1251').splitlines():
        s=raw.split(';',1)[0].strip().rstrip('\0')
        if s.startswith('[') and ']' in s:section=s[1:s.index(']')].lower();out[section]={}
        elif section and '=' in s:
            k,v=s.split('=',1);out[section][k.strip().lower()]=v.strip().replace('\\','/')
    return out

def bounds(s):return [float(x.strip()) for x in s.split(',')]

def selects(name,local,glob,available,single=True):
    # Separate model of the exact native guard. Unknown names or changed paths fail closed.
    if not single or 'level_map' not in local or 'bound_rect' not in local['level_map'] or 'texture' not in local['level_map'] or name not in glob or 'global_rect' not in glob[name]:return False
    entry=next((x for x in m['levels'] if x['name']==name and x['stale_texture']==local['level_map']['texture']),None)
    if entry is None or entry['stale_texture'] in available:return False
    g=glob[name]
    if entry['global_texture'] is None:return 'texture' not in g and 'ui/ui_nomap2' in available
    if g.get('texture')!=entry['global_texture'] or g['texture'] not in available or 'bound_rect' not in g:return False
    try:x,y,z,w=bounds(g['bound_rect'])
    except (ValueError,TypeError):return False
    return all(map(math.isfinite,(x,y,z,w))) and x<z and y<w

patch=(P/'op22-native-map-authority.patch').read_bytes();assert sha(patch)==native['patch_sha256'];file=native['files'][0];raw=(src/file['file']).read_bytes();assert sha(raw) in (file['before_sha256'],file['after_sha256']);commit=subprocess.check_output(['git','-C',str(src),'rev-parse','HEAD']).decode().strip();assert commit==native['source_commit'];pristine=subprocess.check_output(['git','-C',str(src),'show',commit+':'+file['file']]);before=next(x for x in (pristine,pristine.replace(b'\r\n',b'\n'),pristine.replace(b'\r\n',b'\n').replace(b'\n',b'\r\n')) if sha(x)==file['before_sha256']);sp=importlib.util.spec_from_file_location('verifier',ROOT/'tools/verify_native_patch_chain.py');verifier=importlib.util.module_from_spec(sp);sp.loader.exec_module(verifier);after=verifier.apply_delta(before,re.split(rb'(?m)^--- a/',patch)[1]);assert sha(after)==file['after_sha256'];assert after.count((P/'map-authority-helper.inc').read_bytes())==1
assert b'game_maps_single.ltx' in record(m['game']);glob=ini(record(m['global']));available=set();asset_rows=[]
for e in m['assets']:
    b=record(e);assert b.startswith(b'DDS ');height,width=struct.unpack_from('<II',b,12);assert height>0 and width>0;available.add(e['path'].removeprefix('textures/').removesuffix('.dds'));asset_rows.append((e['path'],width,height))
positive=negative=0
for e in m['levels']:
    n=e['name'];local=ini(record(e['original_level_ltx']));g=glob[n];assert local['level_map']['texture']==e['stale_texture'] and not (dev/'gamedata/textures'/f"{e['stale_texture']}.dds").exists();assert g.get('texture')==e['global_texture']
    if e['global_texture']:assert bounds(g['bound_rect'])==e['global_bounds']
    # Preserve the original sector-map table: only base map (255), no genuine distinct floor maps in these seven.
    assert all(v=='255' for v in local.get('sub_level_map',{}).values())
    assert selects(n,local,glob,available);positive+=1
    variants=[]
    variants.append((n,local,glob,available|{e['stale_texture']},True))
    variants.append((n,local,glob,available,False))
    variants.append(('unknown_map',local,glob,available,True))
    changed=copy.deepcopy(local);changed['level_map']['texture']='map/custom';variants.append((n,changed,glob,available,True))
    changed=copy.deepcopy(local);changed['level_map'].pop('bound_rect');variants.append((n,changed,glob,available,True))
    changed=copy.deepcopy(glob);changed.pop(n);variants.append((n,local,changed,available,True))
    changed=copy.deepcopy(glob);changed[n].pop('global_rect');variants.append((n,local,changed,available,True))
    if e['global_texture']:
        variants.append((n,local,glob,available-{e['global_texture']},True))
        for k,v in [('texture','map/changed'),('bound_rect','0,0,0,0'),('bound_rect','nan,0,1,1')]:
            changed=copy.deepcopy(glob);changed[n][k]=v;variants.append((n,local,changed,available,True))
        changed=copy.deepcopy(glob);changed[n].pop('bound_rect');variants.append((n,local,changed,available,True))
    else:
        variants.append((n,local,glob,available-{'ui/ui_nomap2'},True))
        changed=copy.deepcopy(glob);changed[n]['texture']='map/changed';variants.append((n,local,changed,available,True))
    for variant in variants:assert not selects(*variant),(n,variant);negative+=1
for f in (dev/'gamedata/levels').glob('*/level.ltx'):
    n=f.parent.name
    if n not in {e['name'] for e in m['levels']}:assert not selects(n,ini(f.read_bytes()),glob,available);negative+=1
print(json.dumps({'status':'PASS static exact map provenance + independent selection model','patch_sha256':sha(patch),'source_after_sha256':sha(after),'positive':positive,'negative_controls':negative,'assets':asset_rows,'runtime_verified':False},indent=2))
