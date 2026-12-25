#!/usr/bin/env python3
"""Read-only fail-closed exact aliases for isolated Lua fixtures with APP/SCRIPTS/CONFIG guards."""
import argparse,hashlib,json,pathlib,re,sys

def require(ok,msg):
    if not ok: raise ValueError(msg)
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return s.replace('\\','/').rstrip('/').lower()
def safe_file(root,rel):
    path=(root/rel).resolve(strict=True)
    require(path.is_relative_to(root.resolve(strict=True)) and path.is_file(),f'unsafe/missing file {rel}')
    return path

def verify(p,stage_root=None):
    raw=p.read_bytes();m=json.loads(raw);base=p.parent
    aliases=m['target_aliases']
    expected={'APP':aliases['app'],'SCRIPTS':aliases['scripts'],'CONFIG':aliases.get('config',aliases.get('configs'))}
    require(all(expected.values()),'missing target alias')
    for role,name in expected.items():
        require(re.fullmatch(r'_[a-zA-Z0-9_]+',name) is not None,f'not a safe isolated alias {role}={name}')
    f=safe_file(base,aliases['fsgame']); b=f.read_bytes()
    require(sha(b)==aliases['fsgame_sha256'],'fsgame hash differs')
    mapping={}
    for line in b.decode('ascii').splitlines():
        if line.lstrip().startswith(';') or '=' not in line: continue
        key,value=line.split('=',1); key=key.strip().lower()
        require(key not in mapping,f'duplicate fsgame key {key}')
        mapping[key]=[part.strip() for part in value.split('|')]
    require(norm(mapping['$app_data_root$'][2])==norm(expected['APP']),'fsgame APP mismatch')
    for key,role in [('$game_scripts$','SCRIPTS'),('$game_config$','CONFIG')]:
        v=mapping[key];require(v[2].lower()=='$fs_root$' and norm(v[3])==norm(expected[role]),f'fsgame {role} mismatch')
    for key,rel in [('$game_saves$','savedgames'),('$screenshots$','screenshots'),('$logs$','logs')]:
        v=mapping[key];require(v[2].lower()=='$app_data_root$' and norm(v[3])==rel,f'fsgame derived {key} mismatch')
    declarations={}; errors=[]
    for f in m['files']:
        target=f['target'];path=safe_file(base,f['postimage']);b=path.read_bytes()
        require(sha(b)==f['after'],f'payload hash mismatch {target}')
        if stage_root:
            staged=safe_file(stage_root/expected['SCRIPTS'],target)
            require(staged.read_bytes()==b,f'actual staged payload differs {target}')
        if not target.lower().endswith('.script'): continue
        # These are actual guard declarations, not manifest history/source-alias references.
        for match in re.finditer(rb'(?m)\b(?:local\s+)?(APP|SCRIPTS|CONFIG)\s*=\s*(["\'])([^"\'\r\n]+)\2',b):
            role=match[1].decode();value=match[3].decode('ascii');line=b[:match.start()].count(b'\n')+1
            if not value.startswith('_'): continue
            declarations.setdefault(role,[]).append({'script':target,'line':line,'literal':value})
            if value!=expected[role]:errors.append(f'{target}:{line} {role}={value}, expected {expected[role]}')
    for role in expected:
        if role not in declarations:errors.append(f'missing actual literal declaration {role}')
    if stage_root:
        require(safe_file(stage_root,aliases['fsgame']).read_bytes()==safe_file(base,aliases['fsgame']).read_bytes(),'actual stage fsgame differs')
    require(not errors,'; '.join(errors))
    return {'status':'PASS_EXACT_EXECUTABLE_GUARD_AND_FSGAME_ALIASES','manifest_sha256':sha(raw),'expected':expected,'declarations':declarations,'fsgame_sha256':aliases['fsgame_sha256'],'actual_stage_checked':stage_root is not None}

def main():
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('manifest',type=pathlib.Path);a.add_argument('--stage-root',type=pathlib.Path);x=a.parse_args()
    print(json.dumps(verify(x.manifest.resolve(strict=True),x.stage_root.resolve(strict=True) if x.stage_root else None),indent=2))
if __name__=='__main__': main()
