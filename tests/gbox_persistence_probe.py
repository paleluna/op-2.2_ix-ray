#!/usr/bin/env python3
"""Temporary receptor probe; actual dirty save/load and portable charger lifecycle.

Use a new DEV test world or isolated DEV save. No engine/source edits and no
manual binder:save call. Save/load share --tag and --save; offline only supports
--case charger. Apply and restore each mode separately. --dry-run compiles but
never executes Lua, and writes nothing. Existing log/save names are not reused.
"""
from pathlib import Path
import argparse, ctypes, hashlib, json, os, re, tempfile


def require(ok, text):
    if not ok:
        raise ValueError(text)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def atomic(path, data):
    with tempfile.NamedTemporaryFile(dir=path.parent, prefix='op22-gbox-', suffix='.tmp', delete=False) as f:
        tmp = Path(f.name)
        f.write(data)
    try:
        os.replace(tmp, path)
    finally:
        if tmp.exists():
            tmp.unlink()


def repo_root():
    for p in Path(__file__).resolve().parents:
        if p.name == 'op-2.2_ix-ray' and (p / 'tests').is_dir() and (p / '.local').is_dir():
            return p
    raise ValueError('Run from staged or repo tests directory')


def syntax_check(source, dll_path):
    """Use the already present Lua compiler without opening libs or executing a chunk."""
    dll = ctypes.CDLL(str(dll_path))
    dll.luaL_newstate.argtypes = []
    dll.luaL_newstate.restype = ctypes.c_void_p
    dll.luaL_loadbuffer.argtypes = [ctypes.c_void_p, ctypes.c_char_p, ctypes.c_size_t, ctypes.c_char_p]
    dll.luaL_loadbuffer.restype = ctypes.c_int
    dll.lua_tolstring.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.POINTER(ctypes.c_size_t)]
    dll.lua_tolstring.restype = ctypes.c_char_p
    dll.lua_close.argtypes = [ctypes.c_void_p]
    state = dll.luaL_newstate()
    require(state, 'luaL_newstate failed')
    try:
        result = dll.luaL_loadbuffer(state, source, len(source), b'@gbox_persistence_probe.script')
        if result:
            raise ValueError(f'Lua syntax error: {dll.lua_tolstring(state, -1, None)!r}')
    finally:
        dll.lua_close(state)


HEAD = r"""local __op22_p_count=0
local __op22_p_state=0
local __op22_p_id=nil
local function __op22_p_mark(s)
    local f=assert(io.open("@@LOG@@","a")); f:write(s.."\n"); f:close()
end
local function __op22_p_near(a,b)
    return math.abs(a-b)<0.0001
end
"""
ART_HELPERS = r"""local function __op22_p_fixture(binder)
    assert(binder:PushItem("af_medusa",0.5,0.03),"cannot fill actual ACBinder")
    assert(not binder.saved,"expected dirty ACBinder")
    assert(binder:pack_user_data():w_tell()==18,"ACBinder pack size mismatch")
end
local function __op22_p_check_packet(client)
    local p=net_packet();assert(client:get_gbox()):get_user_data(p)
    assert(p:w_tell()==18 and p:r_tell()==0,"ACBinder server payload size/cursor mismatch")
    assert(p:r_stringZ()=="af_medusa" and __op22_p_near(p:r_float(),0.5)
        and __op22_p_near(p:r_float(),0.03) and p:r_eof(),"ACBinder server payload mismatch")
end
local function __op22_p_check_live(binder)
    local item=assert(binder:PopItem("af_medusa"),"actual ACBinder item missing on reload")
    assert(item.section=="af_medusa" and __op22_p_near(item.weight,0.5)
        and __op22_p_near(item.irradiation,0.03),"restored ACBinder item data mismatch")
    assert(not binder:PopItem("af_medusa"),"duplicate ACBinder item")
end
"""
CHARGER_HELPERS = r"""local function __op22_p_time()
    local t=game.CTime();t:set(2099,3,5,6,7,8,901)
    assert(game.get_game_time():diffSec(t)<0,"fixture must be future game time")
    return t
end
local function __op22_p_check_time(t)
    local q=t:get_table()
    assert(q.year==2099 and q.month==3 and q.day==5 and q.hour==6 and q.min==7
        and q.sec==8 and q.msec==901,"portable_charger CTime mismatch")
end
local function __op22_p_fixture(binder)
    -- Real supported charger battery/sources from misc/dialog_exo_charge.ltx.
    assert(binder.batteries.acumm and binder.batteries.acumm.af_electra_sparkler
        and binder.batteries.acumm.af_dummy_battery,"charger config/sections missing")
    binder.binderDataTable.what={section="acumm",state=1}
    binder.binderDataTable.than={{section="af_electra_sparkler",state=0.25},
        {section="af_dummy_battery",state=0.75}}
    binder.timer_update=__op22_p_time()
    binder.binderDataTable.updi=binder.timer_update
    binder.saved=false
    -- Full battery and future timestamp prevent scheduler changing fixture data.
end
local function __op22_p_check_sources(than)
    local seen={}
    for _,v in pairs(than) do
        assert(not seen[v.section],"duplicate charger source")
        seen[v.section]=v.state
    end
    assert(seen.af_electra_sparkler==0.25 and seen.af_dummy_battery==0.75
        and table.size(seen)==2,"portable charger source data mismatch")
end
local function __op22_p_check_packet(client)
    local p=net_packet();assert(client:get_gbox()):get_user_data(p)
    local expected=(#"acumm"+1+4)+1+(#"af_electra_sparkler"+1+4)+(#"af_dummy_battery"+1+4)+8
    assert(p:w_tell()==expected and p:r_tell()==0,"charger payload bytes/cursor mismatch")
    assert(p:r_stringZ()=="acumm" and p:r_float()==1,"charger battery mismatch")
    local count=p:r_u8();assert(count==2,"charger source count mismatch")
    local sources={}
    for i=1,count do
        local section=p:r_stringZ();local state=p:r_float()
        sources[i]={section=section,state=state}
    end
    __op22_p_check_sources(sources)
    local pos=p:r_tell();local t=p:r_CTime()
    assert(p:r_tell()-pos==8 and p:r_eof(),"charger CTime packet size/tail mismatch")
    __op22_p_check_time(t)
end
local function __op22_p_check_live(binder)
    local data=binder.binderDataTable
    assert(data.what and data.what.section=="acumm" and data.what.state==1,"live charger battery mismatch")
    __op22_p_check_sources(data.than);__op22_p_check_time(data.updi)
end
local function __op22_p_clear(binder)
    binder.binderDataTable.what=nil; binder.binderDataTable.than={}
    binder.timer_update=__op22_p_time();binder.binderDataTable.updi=binder.timer_update
    binder.saved=false
end
local function __op22_p_check_clear(binder,client)
    local p=net_packet();assert(client:get_gbox()):get_user_data(p)
    -- Empty charger semantic state is nonempty packet: empty stringZ, float0, u8 count0, CTime.
    assert(p:w_tell()==14 and p:r_stringZ()=="" and p:r_float()==0 and p:r_u8()==0,
        "cleared charger payload mismatch")
    __op22_p_check_time(p:r_CTime());assert(p:r_eof(),"cleared charger trailing bytes")
    assert(not binder.binderDataTable.what and table.size(binder.binderDataTable.than)==0,
        "cleared charger content resurrected")
end
"""
SAVE = r"""
    __op22_p_count=__op22_p_count+1
    if __op22_p_count==500 then
        local actor=db.actor;local sim=alife()
        local obj=assert(sim:create("@@SECTION@@",actor:position(),actor:level_vertex_id(),actor:game_vertex_id(),actor:id()))
        __op22_p_id=obj.id;__op22_p_state=1
        __op22_p_mark("spawn requested id="..obj.id)
    elseif __op22_p_state==1 and __op22_p_id then
        local client=level.object_by_id(__op22_p_id)
        if client then
            local binder=client:binded_object()
            if binder and binder.loaded then
                local p=net_packet();assert(client:get_gbox()):get_user_data(p);assert(p:r_eof(),"new GBOX already has payload")
                __op22_p_fixture(binder);assert(not binder.saved,"fixture must be dirty")
                assert(binder:pack_user_data():w_tell()>0,"empty local fixture")
                -- Read again before normal save: no manual binder save has occurred.
                assert(client:get_gbox()):get_user_data(p);assert(p:r_eof(),"fixture unexpectedly flushed before save")
                __op22_p_state=2
                __op22_p_mark("dirty save requested name=@@SAVE@@ object id="..__op22_p_id)
                get_console():execute("save @@SAVE@@")
            end
        end
    elseif __op22_p_state==2 then
        local client=assert(level.object_by_id(__op22_p_id),"test item gone during save")
        local binder=assert(client:binded_object(),"test binder gone during save")
        if binder.saved then
            __op22_p_check_packet(client)
            __op22_p_state=3
            __op22_p_mark("postsave flush complete; dirty binder persisted via real save path")
        end
    end
    if __op22_p_count==10000 then assert(__op22_p_state==3,"dirty save test timed out") end
"""
LOAD = r"""
    __op22_p_count=__op22_p_count+1
    if __op22_p_count>=100 and __op22_p_state==0 then
        local obj=assert(alife():object(@@ID@@),"saved probe entity missing")
        assert(obj.id==@@ID@@ and obj:section_name()=="@@SECTION@@","saved probe entity/section mismatch")
        local client=level.object_by_id(@@ID@@)
        if client then
            local binder=client:binded_object()
            if binder and binder.loaded then
                __op22_p_check_packet(client)
                __op22_p_check_live(binder)
                __op22_p_state=1
                __op22_p_mark("dirty actual save/load verified id=@@ID@@; packet and real Lua binder restored")
            end
        end
    end
    if __op22_p_count==10000 then assert(__op22_p_state==1,"dirty load test timed out") end
"""
OFFLINE = r"""
    __op22_p_count=__op22_p_count+1
    if __op22_p_count==100 then
        local a=db.actor;local sim=alife()
        local obj=assert(sim:create("portable_charger",a:position(),a:level_vertex_id(),a:game_vertex_id()))
        __op22_p_id=obj.id;__op22_p_state=1
        sim:set_switch_online(obj.id,true);sim:set_switch_offline(obj.id,false)
        __op22_p_mark("loose portable_charger requested id="..obj.id)
    elseif __op22_p_id and __op22_p_state<6 then
        local sim=alife();local client=level.object_by_id(__op22_p_id)
        local server=assert(sim:object(__op22_p_id),"charger missing from ALife registry")
        assert(server.id==__op22_p_id,"charger changed server ID")
        if __op22_p_state==1 and client then
            local binder=client:binded_object()
            if binder and binder.loaded then
                local p=net_packet();assert(client:get_gbox()):get_user_data(p);assert(p:r_eof())
                __op22_p_fixture(binder);assert(not binder.saved)
                sim:set_switch_offline(server.id,true);sim:set_switch_online(server.id,false)
                __op22_p_state=2;__op22_p_mark("dirty charger requested offline without manual save")
            end
        elseif __op22_p_state==2 and not client and not server.online then
            sim:set_switch_online(server.id,true);sim:set_switch_offline(server.id,false)
            __op22_p_state=3;__op22_p_mark("charger offline confirmed; requested online")
        elseif __op22_p_state==3 and client then
            local binder=client:binded_object()
            if binder and binder.loaded then
                __op22_p_check_packet(client);__op22_p_check_live(binder)
                __op22_p_clear(binder);assert(not binder.saved)
                sim:set_switch_offline(server.id,true);sim:set_switch_online(server.id,false)
                __op22_p_state=4;__op22_p_mark("dirty charger payload restored; cleared state requested offline")
            end
        elseif __op22_p_state==4 and not client and not server.online then
            sim:set_switch_online(server.id,true);sim:set_switch_offline(server.id,false)
            __op22_p_state=5
        elseif __op22_p_state==5 and client then
            local binder=client:binded_object()
            if binder and binder.loaded then
                __op22_p_check_clear(binder,client)
                __op22_p_state=6;__op22_p_mark("portable_charger offline cycles verified (filled+cleared), exact CTime and same server ID")
            end
        end
    end
    if __op22_p_count==10000 then assert(__op22_p_state==6,"charger offline test timed out") end
"""


def edit(original, case, mode, relative_log, save_name='', object_id=1):
    nl = b'\r\n' if b'\r\n' in original else b'\n'
    anchor = b'\tamk.oau_watchdog = 0' + nl + b'\tamk.oau_reason=""' + nl + b'end'
    require(original.count(anchor) == 1, 'Expected exactly one actor update anchor; restore any previous probe first')
    require(b'__op22_p_count' not in original, 'Probe already installed')
    section = 'arc_art_box_8basic' if case == 'dirty' else 'portable_charger'
    head = HEAD + (ART_HELPERS if case == 'dirty' else CHARGER_HELPERS)
    body = {'save': SAVE, 'load': LOAD, 'offline': OFFLINE}[mode]
    def fmt(s):
        return (s.replace('@@LOG@@', relative_log).replace('@@SAVE@@', save_name)
                .replace('@@SECTION@@',section).replace('@@ID@@',str(object_id))).encode('ascii').replace(b'\n', nl)
    return fmt(head) + original.replace(anchor, anchor[:-3] + fmt(body) + b'end', 1)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--game-root', required=True, type=Path)
    parser.add_argument('--case', choices=('dirty','charger'), required=True)
    parser.add_argument('--mode', choices=('save','load','offline'), required=True)
    parser.add_argument('--tag', required=True)
    parser.add_argument('--save')
    group=parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--apply', action='store_true');group.add_argument('--restore', action='store_true')
    group.add_argument('--dry-run', action='store_true')
    a=parser.parse_args()
    dev=a.game_root.resolve(strict=True)
    require(dev.is_dir() and dev.name.casefold().endswith(' dev'), 'Only a DEV copy is allowed')
    require(re.fullmatch(r'[A-Za-z0-9_-]{1,60}',a.tag), 'Unsafe or overlong tag')
    require(a.mode!='offline' or a.case=='charger', 'Offline mode is for charger only')
    require(a.mode=='offline' or (a.save and re.fullmatch(r'op22_[A-Za-z0-9_-]{1,75}',a.save)), 'Unique safe op22_ save name required')
    path=(dev/'gamedata/scripts/binders/bind_actor.script').resolve(strict=True)
    require(path.is_relative_to(dev/'gamedata') and path.is_file(),'actor binder must stay in DEV gamedata')
    app=(dev/'_appdata_ixray_').resolve(strict=True)
    require(app.is_relative_to(dev) and app.is_dir(), 'IX-Ray appdata must remain inside DEV copy')
    save_dir=app/'savedgames'; require(save_dir.resolve().is_relative_to(app),'savedgames outside DEV')
    repo=repo_root(); base=(repo/'.local/gbox-persistence-probe'/a.case/a.tag/a.mode).resolve()
    require(base.is_relative_to(repo/'.local'),'backup location is unsafe')
    old=base/path.name; meta=base/'hashes.json'; current=path.read_bytes()
    if a.restore:
        m=json.loads(meta.read_text(encoding='utf-8')); original=old.read_bytes()
        require(m['path']==str(path),'Backup belongs to another game')
        require(sha(original)==m['before'] and sha(current) in (m['before'],m['after']),'Hash mismatch; refuse overwrite')
        if current!=original: atomic(path,original)
        require(path.read_bytes()==original,'Restore verification failed')
        print('Probe restored; original file SHA256 verified:',m['before']);return
    logfile=f'_appdata_ixray_/op22_{a.case}_{a.tag}_{a.mode}.probe'
    require(not (dev/logfile).exists(),'Existing log; choose unique tag')
    object_id=1
    if a.mode in ('save','load'):
        save=save_dir/(a.save+'.scop')
        if a.mode=='save':
            require(not save.exists(),'Existing save; choose new unique op22_ name')
        elif not a.dry_run:
            require(save.is_file() and save.stat().st_size>0,'Missing/empty test save')
            save_log=app/f'op22_{a.case}_{a.tag}_save.probe'
            require(save_log.is_file(),'Missing matching save-phase log')
            s=save_log.read_text(encoding='utf-8')
            ids=re.findall(r'^dirty save requested name='+re.escape(a.save)+r' object id=(\d+)$',s,re.M)
            require(len(ids)==1 and 'postsave flush complete;' in s,'Save-phase proof incomplete or wrong save name')
            object_id=int(ids[0]);require(0<=object_id<65535,'Invalid saved object ID')
    generated=edit(current,a.case,a.mode,logfile,a.save or '',object_id)
    syntax_check(generated,dev/'bin/xrLua.dll')
    if a.dry_run:
        print('Syntax-only OK:',a.case,a.mode,sha(generated),'no files altered');return
    require(not old.exists() and not meta.exists(),'Existing backup; choose new tag')
    base.mkdir(parents=True,exist_ok=True)
    old.write_bytes(current)
    m={'case':a.case,'mode':a.mode,'tag':a.tag,'save':a.save,'path':str(path),'before':sha(current),'after':sha(generated)}
    meta.write_text(json.dumps(m,indent=2)+'\n',encoding='utf-8')
    atomic(path,generated);require(sha(path.read_bytes())==m['after'],'Apply verification failed')
    print('Probe installed; Lua syntax OK, hashes recorded:',base)


if __name__ == '__main__':
    main()
