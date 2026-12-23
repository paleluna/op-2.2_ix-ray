#!/usr/bin/env python3
"""Temporary dev-only CTime get_table verification; restore original timers.script exactly."""
from pathlib import Path
import argparse,hashlib,json,os,tempfile
ROOT=Path(__file__).resolve().parents[1]
BACKUP=ROOT/'.local/time-table-probe';REL=Path('gamedata/scripts/timers.script')

def sha(b):return hashlib.sha256(b).hexdigest()
def atomic(path,data):
    with tempfile.NamedTemporaryFile(dir=path.parent,prefix='op22-time-probe-',suffix='.tmp',delete=False) as f:
        temp=Path(f.name);f.write(data)
    try:os.replace(temp,path)
    finally:
        if temp.exists():temp.unlink()

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--game-root',required=True,type=Path);group=ap.add_mutually_exclusive_group(required=True);group.add_argument('--apply',action='store_true');group.add_argument('--restore',action='store_true');a=ap.parse_args()
    dev=a.game_root.resolve(strict=True)
    if not dev.name.casefold().endswith(' dev') or not (dev/'bin_ixray_time').is_dir():raise ValueError('Specify dedicated dev game with time table test bin')
    p=(dev/REL).resolve(strict=True)
    if not p.is_relative_to(dev/'gamedata'):raise ValueError('Unsafe path')
    old=BACKUP/'timers.script';note=BACKUP/'hashes.json';current=p.read_bytes()
    if a.restore:
        m=json.loads(note.read_text(encoding='utf-8'));original=old.read_bytes()
        if sha(original)!=m['before_sha256'] or sha(current)!=m['probe_sha256']:raise ValueError('Probe or original changed; will not overwrite')
        atomic(p,original);assert sha(p.read_bytes())==m['before_sha256'];print('Probe restored; original SHA256 verified');return
    if b'OP22 TIME_TABLE_PROBE' in current or (dev/'_appdata_ixray_/op22_time_table_probe.log').exists():raise ValueError('Existing probe or result; do not overwrite')
    nl=b'\r\n' if b'\r\n' in current else b'\n';func=b'game.milliseconds = function(ctime_var)'+nl;anchor=b'\tlocal time_table = ctime_var:get_table()'+nl
    assert current.count(func)==1 and current.count(anchor)==1
    block=nl.join([b'\tif not __op22_time_probe_done then',b'\t\t__op22_time_probe_done = true',b'\t\tlocal keys = {"year", "month", "day", "hour", "min", "sec", "msec"}',b'\t\tlocal function check_table(tab, expected)',b'\t\t\tassert(type(tab) == "table", "OP22 TIME_TABLE_PROBE not table")',b'\t\t\tlocal count = 0',b'\t\t\tfor k,v in pairs(tab) do count = count + 1 end',b'\t\t\tassert(count == 14, "OP22 TIME_TABLE_PROBE unexpected key count")',b'\t\t\tfor i=1,7 do',b'\t\t\t\tassert(type(tab[i]) == "number" and tab[i] == tab[keys[i]], "OP22 TIME_TABLE_PROBE named/index mismatch")',b'\t\t\t\tif expected then assert(tab[i] == expected[i], "OP22 TIME_TABLE_PROBE value mismatch "..keys[i]) end',b'\t\t\tend',b'\t\tend',b'\t\tcheck_table(time_table)',b'\t\tlocal t = game.CTime()',b'\t\tt:set(2012,2,29,23,59,59,999)',b'\t\tlocal a = t:get_table()',b'\t\tlocal b = t:get_table()',b'\t\tcheck_table(a, {2012,2,29,23,59,59,999})',b'\t\ta.msec = 17',b'\t\tassert(b.msec == 999 and t:get_table().msec == 999, "OP22 TIME_TABLE_PROBE table not independent")',b'\t\tt:set(2012,3,1,0,0,0,0)',b'\t\tcheck_table(t:get_table(), {2012,3,1,0,0,0,0})',b'\t\tlocal f = assert(io.open("_appdata_ixray_/op22_time_table_probe.log", "w"))',b'\t\tf:write("PASS 14 aliases; leap day 2012-02-29 23:59:59.999; midnight rollover; independent table; live msec="..tostring(time_table.msec).."\\n")',b'\t\tf:close()',b'\tend'])+nl
    new=current.replace(func,b'local __op22_time_probe_done = false'+nl+func,1).replace(anchor,anchor+block,1)
    BACKUP.mkdir(parents=True,exist_ok=True)
    if old.exists() and sha(old.read_bytes())!=sha(current):raise ValueError('Existing original backup differs')
    old.write_bytes(current);note.write_text(json.dumps({'file':REL.as_posix(),'before_sha256':sha(current),'probe_sha256':sha(new)},indent=2)+'\n',encoding='utf-8');atomic(p,new);assert p.read_bytes()==new;print('Probe installed temporarily, exact original saved')
if __name__=='__main__':main()
