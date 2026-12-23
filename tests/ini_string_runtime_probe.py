#!/usr/bin/env python3
"""Temporary OP spawn INI string and completed actor update probe, dev only."""
from pathlib import Path
import argparse,hashlib,json,os,tempfile
ROOT=Path(__file__).resolve().parents[1]; BACKUP=ROOT/'.local/ini-string-probe'
def sha(b):return hashlib.sha256(b).hexdigest()
def atomic(p,b):
    with tempfile.NamedTemporaryFile(dir=p.parent,prefix='op22-spawn-probe-',suffix='.tmp',delete=False) as f:t=Path(f.name);f.write(b)
    try:os.replace(t,p)
    finally:
        if t.exists():t.unlink()
def edit(name,b):
    nl=b'\r\n' if b'\r\n' in b else b'\n'
    def rep(anchor,body):
        nonlocal b
        a=anchor.encode()+nl;assert b.count(a)==1
        b=b.replace(a,body.encode().replace(b'\n',nl)+nl,1)
    if name=='amk_mod.script':
        anchor=b'\t\t\tobj:set_ini_lua_string(cfg_name)'+nl;assert b.count(anchor)==1
        probe="""\t\t\tif not __op22_ini_live_seen then
\t\t\t\tlocal updated=obj:spawn_ini()
\t\t\t\tassert(updated:section_exist("smart_terrains") and updated:line_exist("smart_terrains","none"), "OP22 real spawned logic not applied")
\t\t\t\tlocal f=assert(io.open("_appdata_ixray_/op22_ini_string_probe.log","a")); f:write("real respawn object custom_data applied: "..obj:section_name().."\\n"); f:close()
\t\t\t\t__op22_ini_live_seen=true
\t\t\tend
"""
        b=b'local __op22_ini_live_seen=false'+nl+b.replace(anchor,anchor+probe.encode().replace(b'\n',nl),1)
    else:
        b=b'local __op22_update_count = 0'+nl+b
        rep('\t\tself:first_update(delta)', '''		self:first_update(delta)
		local f = assert(io.open("_appdata_ixray_/op22_ini_string_probe.log", "a"))
		f:write("actor first_update completed\\n"); f:close()
        local sim=alife()
        local pos=vector():set(164.18,0,68.96)
        local obj=assert(sim:create("bread",pos,42568,1179))
        obj=assert(sim:object(obj.id))
        assert(not obj.online, "OP22 probe requires offline entity")
        assert(not obj:spawn_ini():section_exist("op22_probe"))
        obj:set_ini_lua_string("[op22_probe]\\nvalue=first\\n")
        assert(obj:spawn_ini():r_string("op22_probe","value")=="first")
        local text="[op22_probe]\\nvalue=second\\n"
        local pad=";12345678901234567890123456789012345678901234567890\\n"
        local count=math.floor((4096-#text)/#pad)
        text=text..string.rep(pad,count)
        local missing=4096-#text
        if missing>0 then text=text..";"..string.rep("x",missing-1) end
        assert(#text==4096)
        obj:set_ini_lua_string(text)
        assert(obj:spawn_ini():r_string("op22_probe","value")=="second")
        obj:set_ini_lua_string(text.."x")
        assert(obj:spawn_ini():r_string("op22_probe","value")=="second")
        obj:set_ini_lua_string("")
        assert(not obj:spawn_ini():section_exist("op22_probe"))
        sim:release(obj)
        local f=assert(io.open("_appdata_ixray_/op22_ini_string_probe.log","a"));f:write("offline entity: first/second, 4096 accepted, 4097 rejected, clear and cache rebuild verified\\n");f:close()
''')
        rep('function actor_binder:update(delta)', '''function actor_binder:update(delta)
	__op22_update_count = __op22_update_count + 1
	if __op22_update_count == 100 then
		local f = assert(io.open("_appdata_ixray_/op22_ini_string_probe.log", "a"))
		f:write("actor update entered 100 times\\n"); f:close()
	end''')
    return b
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',required=True,type=Path);g=p.add_mutually_exclusive_group(required=True);g.add_argument('--apply',action='store_true');g.add_argument('--restore',action='store_true');a=p.parse_args();dev=a.game_root.resolve(strict=True)
    if not dev.name.casefold().endswith(' dev') or not (dev/'bin_ixray_inistring').is_dir():raise ValueError('dev only')
    meta=BACKUP/'hashes.json'
    if a.restore:
        records=json.loads(meta.read_text(encoding='utf-8'))
        for rec in records:
            path=(dev/rec['file']).resolve(strict=True);assert path.is_relative_to(dev/'gamedata');old=(BACKUP/path.name).read_bytes();assert sha(old)==rec['before'];cur=sha(path.read_bytes());assert cur in (rec['after'],rec['before']);atomic(path,old);assert path.read_bytes()==old
        print('Probe files restored; original hashes verified');return
    if (dev/'_appdata_ixray_/op22_ini_string_probe.log').exists():raise FileExistsError('Existing runtime probe')
    records=[];changes=[];BACKUP.mkdir(parents=True,exist_ok=True)
    for name in ('amk_mod.script','bind_actor.script'):
        paths=list((dev/'gamedata/scripts').rglob(name));assert len(paths)==1;path=paths[0].resolve(strict=True);assert path.is_relative_to(dev/'gamedata');old=path.read_bytes();new=edit(name,old);backup=BACKUP/name
        if backup.exists():assert backup.read_bytes()==old
        backup.write_bytes(old);records.append({'file':path.relative_to(dev).as_posix(),'before':sha(old),'after':sha(new)});changes.append((path,new))
    meta.write_text(json.dumps(records,indent=2)+'\n',encoding='utf-8')
    for path,b in changes:atomic(path,b)
    print('Temporary spawn INI string probe installed')
if __name__=='__main__':main()
