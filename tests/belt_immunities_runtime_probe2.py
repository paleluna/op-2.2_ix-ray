#!/usr/bin/env python3
"""Temporary OP belt immunities and completed actor update probe, dev only."""
from pathlib import Path
import argparse,hashlib,json,os,tempfile
ROOT=Path(__file__).resolve().parents[1]; BACKUP=ROOT/'.local/belt-immunities-probe2'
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
    if name=='inventory.script':
        rep('function CInventory:bad_immunity_index()', """local __op22_imm_probe_done = false
function CInventory:bad_immunity_index()
    if not __op22_imm_probe_done then
        local ini = system_ini()
        local names = {[0]="burn", "shock", "strike", "wound", "radiation", "telepatic", "chemical_burn", "explosion", "fire_wound", "wound_2", "physic_strike_wound"}
        local visited, nonneutral, positive, negative = 0, 0, 0, 0
        local function validate(item)
            if item and bind_det_arts.art_cls[item:clsid()] then
                local actual = item:get_immunities()
                local section = ini:r_string(item:section(),"hit_absorbation_sect")
                for i = 0,10 do
                    local key = names[i].."_immunity"
                    local value = 1
                    if i ~= 9 and ini:section_exist(section) and ini:line_exist(section,key) then value=ini:r_float(section,key) end
                    if value == 1 then assert(actual[i] == nil, "OP22 neutral coefficient must be absent")
                    else
                        assert(type(actual[i])=="number" and math.abs(actual[i]-(1-value)) < 0.0001, "OP22 immunity mapping mismatch "..item:section().." "..key)
                        nonneutral=nonneutral+1; if actual[i]>0 then positive=positive+1 elseif actual[i]<0 then negative=negative+1 end
                    end
                end
                visited=visited+1
            end
        end
        for id=0,65534 do local item=level.object_by_id(id); if item then validate(item) end end
        local expected = {}; local belt_count=0
        db.actor:iterate_belt(function(item)
            if bind_det_arts.art_cls[item:clsid()] then
                belt_count=belt_count+1
                for i,v in pairs(item:get_immunities()) do expected[i]=(expected[i] or 0)+v end
            end
        end)
        local actual = db.actor:get_immunities_from_belt(); assert(type(actual)=="table")
        for k,v in pairs(expected) do assert(type(actual[k])=="number" and math.abs(actual[k]-v)<0.0001,"OP22 belt aggregate mismatch") end
        for k,v in pairs(actual) do assert(expected[k]~=nil,"OP22 unexpected belt key") end
        local f = assert(io.open("_appdata_ixray_/op22_belt_immunities_probe2.log","a"))
        f:write("artefacts="..visited.." nonneutral="..nonneutral.." positive="..positive.." negative="..negative.." belt_artefacts="..belt_count.." expected aggregate matched\\n"); f:close()
        __op22_imm_probe_done = true
    end""")
    else:
        b=b'local __op22_update_count = 0'+nl+b
        rep('\t\tself:first_update(delta)', '''		self:first_update(delta)
		local f = assert(io.open("_appdata_ixray_/op22_belt_immunities_probe2.log", "a"))
		f:write("actor first_update completed\\n"); f:close()''')
        rep('function actor_binder:update(delta)', '''function actor_binder:update(delta)
	__op22_update_count = __op22_update_count + 1
	if __op22_update_count == 100 then
		local f = assert(io.open("_appdata_ixray_/op22_belt_immunities_probe2.log", "a"))
		f:write("actor update entered 100 times\\n"); f:close()
	end''')
    return b
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',required=True,type=Path);g=p.add_mutually_exclusive_group(required=True);g.add_argument('--apply',action='store_true');g.add_argument('--restore',action='store_true');a=p.parse_args();dev=a.game_root.resolve(strict=True)
    if not dev.name.casefold().endswith(' dev') or not (dev/'bin_ixray_beltimm').is_dir():raise ValueError('dev only')
    meta=BACKUP/'hashes.json'
    if a.restore:
        records=json.loads(meta.read_text(encoding='utf-8'))
        for rec in records:
            path=(dev/rec['file']).resolve(strict=True);assert path.is_relative_to(dev/'gamedata');old=(BACKUP/path.name).read_bytes();assert sha(old)==rec['before'];cur=sha(path.read_bytes());assert cur in (rec['after'],rec['before']);atomic(path,old);assert path.read_bytes()==old
        print('Both probe files restored; original hashes verified');return
    if (dev/'_appdata_ixray_/op22_belt_immunities_probe2.log').exists():raise FileExistsError('Existing runtime probe')
    records=[];changes=[];BACKUP.mkdir(parents=True,exist_ok=True)
    for name in ('inventory.script','bind_actor.script'):
        paths=list((dev/'gamedata/scripts').rglob(name));assert len(paths)==1;path=paths[0].resolve(strict=True);assert path.is_relative_to(dev/'gamedata');old=path.read_bytes();new=edit(name,old);backup=BACKUP/name
        if backup.exists():assert backup.read_bytes()==old
        backup.write_bytes(old);records.append({'file':path.relative_to(dev).as_posix(),'before':sha(old),'after':sha(new)});changes.append((path,new))
    meta.write_text(json.dumps(records,indent=2)+'\n',encoding='utf-8')
    for path,b in changes:atomic(path,b)
    print('Temporary belt immunities probe installed')
if __name__=='__main__':main()
