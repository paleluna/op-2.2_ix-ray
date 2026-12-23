#!/usr/bin/env python3
"""Temporary negative and live membership probes for item_in_belt overloads."""
from pathlib import Path
import argparse,hashlib,json,os,tempfile
ROOT=Path(__file__).resolve().parents[1];BACKUP=ROOT/'.local/item-belt-probe';REL=Path('gamedata/scripts/inventory.script')
def sha(b):return hashlib.sha256(b).hexdigest()
def atomic(path,data):
    with tempfile.NamedTemporaryFile(dir=path.parent,prefix='op22-belt-probe-',suffix='.tmp',delete=False) as f:tmp=Path(f.name);f.write(data)
    try:os.replace(tmp,path)
    finally:
        if tmp.exists():tmp.unlink()
def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--game-root',required=True,type=Path);g=ap.add_mutually_exclusive_group(required=True);g.add_argument('--apply',action='store_true');g.add_argument('--restore',action='store_true');a=ap.parse_args();dev=a.game_root.resolve(strict=True)
    if not dev.name.casefold().endswith(' dev') or not (dev/'bin_ixray_belt').is_dir():raise ValueError('dev only')
    p=(dev/REL).resolve(strict=True);assert p.is_relative_to(dev/'gamedata');cur=p.read_bytes();old=BACKUP/'inventory.script';meta=BACKUP/'hashes.json'
    if a.restore:
        m=json.loads(meta.read_text(encoding='utf-8'));b=old.read_bytes();assert sha(b)==m['before_sha256'] and sha(cur)==m['probe_sha256'];atomic(p,b);assert p.read_bytes()==b;print('Belt probe restored; original SHA256 verified');return
    if (dev/'_appdata_ixray_/op22_item_belt_probe.log').exists():raise FileExistsError('Existing probe output')
    nl=b'\r\n' if b'\r\n' in cur else b'\n';func=b'function CInventory:on_belt(sect)'+nl;anchor=b'\treturn db.actor:item_in_belt(sect)'+nl;assert cur.count(func)==1 and cur.count(anchor)==2
    block=nl.join([b'\tif not __op22_belt_probe_done then',b'\t\t__op22_belt_probe_done = true',b'\t\tlocal owner = db.actor',b'\t\tassert(owner:item_in_belt("__op22_test_absent_section__") == false, "OP22 BELT_PROBE absent string mismatch")',b'\t\tassert(owner:item_in_belt(65536) == false, "OP22 BELT_PROBE absent id mismatch")',b'\t\tlocal count = owner:belt_count()',b'\t\tlocal seen = 0',b'\t\tfor i=0,count-1 do',b'\t\t\tlocal item = owner:item_on_belt(i)',b'\t\t\tif item then',b'\t\t\t\tassert(owner:item_in_belt(item) and owner:item_in_belt(item:id()) and owner:item_in_belt(item:section()), "OP22 BELT_PROBE positive mismatch")',b'\t\t\t\tassert(owner:item_in_belt(string.sub(item:section(), 1, 1)), "OP22 BELT_PROBE substring mismatch")',b'\t\t\t\tseen = seen + 1',b'\t\t\tend',b'\t\tend',b'\t\tlocal example = nil',b'\t\towner:iterate_inventory(function(_,item) if not example then example = item end end, owner)',b'\t\tif example then assert(owner:item_in_belt(example) == owner:is_on_belt(example), "OP22 BELT_PROBE pointer membership mismatch") end',b'\t\tlocal f = assert(io.open("_appdata_ixray_/op22_item_belt_probe.log", "w"))',b'\t\tf:write("PASS negative string/id; live belt count="..tostring(count).." tested="..tostring(seen).." pointer_example="..tostring(example ~= nil).."\\n")',b'\t\tf:close()',b'\tend'])+nl
    start=cur.index(func);part=cur[start:];new=cur[:start]+b'local __op22_belt_probe_done = false'+nl+part.replace(anchor,block+anchor,1)
    BACKUP.mkdir(parents=True,exist_ok=True)
    if old.exists() and old.read_bytes()!=cur:raise ValueError('Original backup differs')
    old.write_bytes(cur);meta.write_text(json.dumps({'file':REL.as_posix(),'before_sha256':sha(cur),'probe_sha256':sha(new)},indent=2)+'\n',encoding='utf-8');atomic(p,new);print('Belt probe installed temporarily')
if __name__=='__main__':main()
