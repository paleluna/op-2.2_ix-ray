#!/usr/bin/env python3
"""Temporary dev-only runtime probe for signed server story_id; restore exact bytes afterward."""
from pathlib import Path
import argparse,hashlib,json,os,tempfile
ROOT=Path(__file__).resolve().parents[1]
BACKUP=ROOT/'.local/story-id-probe'
REL=Path('gamedata/scripts/cse/smart_terrain.script')

def sha(b):return hashlib.sha256(b).hexdigest()
def atomic(path,data):
    with tempfile.NamedTemporaryFile(dir=path.parent,prefix='op22-probe-',suffix='.tmp',delete=False) as f:
        temp=Path(f.name);f.write(data)
    try:os.replace(temp,path)
    finally:
        if temp.exists():temp.unlink()

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--game-root',required=True,type=Path);g=ap.add_mutually_exclusive_group(required=True);g.add_argument('--apply',action='store_true');g.add_argument('--restore',action='store_true');a=ap.parse_args()
    dev=a.game_root.resolve(strict=True)
    if not dev.name.casefold().endswith(' dev') or not (dev/'bin_ixray_storyid').is_dir():raise ValueError('Specify dedicated dev game with story_id test bin')
    p=(dev/REL).resolve(strict=True)
    if not p.is_relative_to(dev/'gamedata'):raise ValueError('Unsafe path')
    original=BACKUP/'smart_terrain.script';note=BACKUP/'hashes.json';current=p.read_bytes()
    if a.restore:
        m=json.loads(note.read_text(encoding='utf-8'));old=original.read_bytes()
        if sha(old)!=m['before_sha256'] or sha(current)!=m['probe_sha256']:raise ValueError('Probe or original changed; will not overwrite')
        atomic(p,old);assert sha(p.read_bytes())==m['before_sha256'];print('Probe restored; original SHA256 verified');return
    if b'OP22 STORY_ID_PROBE' in current:raise ValueError('Probe already present; restore first')
    if (dev/'_appdata_ixray_/op22_story_id_probe_v2.log').exists():raise FileExistsError('Probe log already exists; preserve and inspect it before rerunning')
    nl=b'\r\n' if b'\r\n' in current else b'\n'
    func=b'function se_smart_terrain:fill_npc_info( obj, npc_info )'+nl
    anchor=b'\tnpc_info.story_id     = obj:story_id()'+nl
    assert current.count(func)==1 and current.count(anchor)==1
    block=nl.join([b'\t-- Temporary OP22 story_id verification; not a gameplay change.',b'\tlocal _raw_sid = obj.m_story_id',b'\tassert(type(_raw_sid) == "number", "OP22 STORY_ID_PROBE field not numeric")',b'\tlocal _expected_sid = _raw_sid >= 2147483648 and _raw_sid - 4294967296 or _raw_sid',b'\tassert(npc_info.story_id == _expected_sid, "OP22 STORY_ID_PROBE value mismatch")',b'\tif _expected_sid == -1 then',b'\t\tassert(story_ids.INVALID_STORY_ID == -1, "OP22 STORY_ID_PROBE sentinel enum mismatch")',b'\t\tif not __op22_probe_invalid then',b'\t\t\t__op22_probe_invalid = true',b'\t\t\tlocal _probe_file = assert(io.open("_appdata_ixray_/op22_story_id_probe_v2.log", "a"))',b'\t\t\t_probe_file:write("PASS invalid=" .. tostring(npc_info.story_id) .. " raw=" .. tostring(_raw_sid) .. "\\n")',b'\t\t\t_probe_file:close()',b'\t\tend',b'\telseif not __op22_probe_valid then',b'\t\t__op22_probe_valid = true',b'\t\tlocal _probe_file = assert(io.open("_appdata_ixray_/op22_story_id_probe_v2.log", "a"))',b'\t\t_probe_file:write("PASS valid=" .. tostring(npc_info.story_id) .. " raw=" .. tostring(_raw_sid) .. "\\n")',b'\t\t_probe_file:close()',b'\tend'])+nl
    new=current.replace(func,b'local __op22_probe_invalid, __op22_probe_valid'+nl+func,1).replace(anchor,anchor+block,1)
    BACKUP.mkdir(parents=True,exist_ok=True)
    if original.exists() and sha(original.read_bytes())!=sha(current):raise ValueError('Original source changed; preserve existing backup')
    original.write_bytes(current);note.write_text(json.dumps({'file':REL.as_posix(),'before_sha256':sha(current),'probe_sha256':sha(new)},indent=2)+'\n',encoding='utf-8')
    atomic(p,new);assert p.read_bytes()==new;print('Probe installed temporarily, exact original saved')
if __name__=='__main__':main()
