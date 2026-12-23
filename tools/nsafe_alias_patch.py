#!/usr/bin/env python3
"""Install lazy aliases only for the confirmed five case-mismatched nsafe Lua namespaces."""
from pathlib import Path
import argparse,difflib,hashlib,json,os,tempfile
ROOT=Path(__file__).resolve().parents[1];LOCAL=ROOT/'.local/nsafe-aliases';REL=Path('gamedata/scripts/_g.script');MANIFEST=ROOT/'patches/NSAFE_ALIASES.json';PATCH=ROOT/'patches/op22-nsafe-aliases.patch'
ALIASES={'safe_ArtefactInformer':'safe_artefactinformer','safe_ItemElector':'safe_itemelector','safe_StealManager':'safe_stealmanager','safe_StorageViewer':'safe_storageviewer','safe_StealLogic':'safe_steallogic'}
BLOCK='''-- OP22 nsafe names were mixed-case; IX-Ray lazy script map uses exact filenames.
-- Preserve old references (including stored timer strings) without eager loading.
do
    local aliases = {
        safe_ArtefactInformer = "safe_artefactinformer",
        safe_ItemElector = "safe_itemelector",
        safe_StealManager = "safe_stealmanager",
        safe_StorageViewer = "safe_storageviewer",
        safe_StealLogic = "safe_steallogic"
    }
    local mt = getmetatable(_G)
    if type(mt) == "table" and not rawget(mt, "__op22_nsafe_aliases") then
        local original_index = rawget(mt, "__index")
        if type(original_index) == "function" then
            rawset(mt, "__index", function(t, key)
                local canonical = aliases[key]
                if canonical ~= nil then
                    local value = rawget(t, canonical)
                    if value ~= nil then return value end
                    return original_index(t, canonical)
                end
                return original_index(t, key)
            end)
            rawset(mt, "__op22_nsafe_aliases", true)
        end
    end
end

'''
def sha(b):return hashlib.sha256(b).hexdigest()
def atomic(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent,prefix='op22-nsafe-',suffix='.tmp',delete=False) as f:tmp=Path(f.name);f.write(data)
    try:os.replace(tmp,path)
    finally:
        if tmp.exists():tmp.unlink()
def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--game-root',required=True,type=Path);g=ap.add_mutually_exclusive_group(required=True);g.add_argument('--prepare',action='store_true');g.add_argument('--apply',action='store_true');g.add_argument('--restore',action='store_true');g.add_argument('--verify',action='store_true');a=ap.parse_args();dev=a.game_root.resolve(strict=True)
    if not dev.name.casefold().endswith(' dev') or not (dev/'bin_ixray_shape').is_dir():raise ValueError('dev only')
    p=(dev/REL).resolve(strict=True);assert p.is_relative_to(dev/'gamedata');cur=p.read_bytes();old=LOCAL/'before'/REL;new=LOCAL/'after'/REL
    if a.prepare:
        if b'__op22_nsafe_aliases' in cur:raise ValueError('Alias already present')
        scripts=dev/'gamedata/scripts/nsafe'
        for k,v in ALIASES.items():
            names=[f.name for f in scripts.iterdir() if f.name.casefold()==(v+'.script').casefold()];assert names==[v+'.script'],(k,names)
        nl=b'\r\n' if b'\r\n' in cur else b'\n';anchor=b'prefetch("lua_ext")'+nl;assert cur.count(anchor)==1;data=cur.replace(anchor,BLOCK.encode('ascii').replace(b'\n',nl)+anchor,1);atomic(old,cur);atomic(new,data);diff=b''.join(difflib.diff_bytes(difflib.unified_diff,cur.splitlines(keepends=True),data.splitlines(keepends=True),fromfile=('a/'+REL.as_posix()).encode(),tofile=('b/'+REL.as_posix()).encode()));PATCH.write_bytes(diff);MANIFEST.write_text(json.dumps({'file':REL.as_posix(),'before_sha256':sha(cur),'after_sha256':sha(data),'patch_sha256':sha(diff),'aliases':ALIASES,'scope':'Exact five nsafe lazy names; same canonical module table, no eager loading, other lookups routed to original engine loader.'},indent=2)+'\n',encoding='utf-8',newline='\n');print('Prepared lazy alias patch, dev unchanged');return
    m=json.loads(MANIFEST.read_text(encoding='utf-8'));b=old.read_bytes();n=new.read_bytes();assert sha(b)==m['before_sha256'] and sha(n)==m['after_sha256'] and sha(PATCH.read_bytes())==m['patch_sha256'];assert cur in (b,n),'Unknown file state';target=n if a.apply else b if a.restore else cur
    if cur!=target:atomic(p,target);assert p.read_bytes()==target
    print(json.dumps({'operation':'apply' if a.apply else 'restore' if a.restore else 'verify','sha256':sha(target),'changed':int(cur!=target)},indent=2))
if __name__=='__main__':main()
