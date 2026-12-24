"""Pure exact original OP load-menu setting adaptation in isolated config clones only."""
import hashlib,re
sha=lambda b:hashlib.sha256(b).hexdigest()
REL='op22_params.ltx'
BEFORE='5eb4276bab0d05bd508cb7851f6cb917e66a0b0a260e1993e8afb730774dc7fe'
ANCHOR=b'        pause_on_load                    = on'
AFTER_ANCHOR=b'        pause_on_load                    = off'
def require(ok,msg):
    if not ok:raise ValueError(msg)
def pause_off(raw):
    require(sha(raw)==BEFORE,'exact live original OP params hash required')
    require(raw.count(ANCHOR)==1 and raw.count(b'[params]')==1,'ambiguous original pause_on_load parameter')
    out=raw.replace(ANCHOR,AFTER_ANCHOR,1)
    require(out.replace(AFTER_ANCHOR,ANCHOR,1)==raw,'pause edit changed unrelated bytes')
    require(len(out)==len(raw)+1,'unexpected pause edit size')
    return out

def config_alias(raw,configs):
    """Change only $game_config$ root/path to exact isolated clone name."""
    require(re.fullmatch(r'_op22_[a-z0-9_]+',configs) is not None,'unsafe config alias')
    n=0;out=[]
    for line in raw.splitlines(True):
        if line.startswith(b'$game_config$'):
            require(line.count(b'$game_data$')==1 and line.count(b'configs\\')==1,'unexpected game config alias')
            line=line.replace(b'$game_data$',b'$fs_root$').replace(b'configs\\',configs.encode()+b'\\');n+=1
        out.append(line)
    require(n==1,'ambiguous game config alias');return b''.join(out)
