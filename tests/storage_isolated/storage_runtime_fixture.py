#!/usr/bin/env python3
"""Disposable fresh IX anomaly-INI + actual actor timed-input save/reload fixture.
No live edits or game execution. Creates two isolated script aliases, one appdata.
Parent launches normal engine saves, verifies exact source SHA after reload.
"""
from pathlib import Path
import argparse, hashlib, importlib.util, json, re, shutil, struct
ROOT=Path(__file__).resolve().parent
HELPER=ROOT.parent.parent/'marshal-caller-audit'/'timer_pending_runtime_fixture_v2.py'
SPEC=importlib.util.spec_from_file_location('fixture_helpers',HELPER)
h=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(h)
require,sha,hashfile,put_new=h.require,h.sha,h.hashfile,h.put_new
KNOWN={
 'binders/bind_actor.script':'35899bb363462622fca8607acc449306bedd4a14bbddcf7d35483cbf29310c49',
 '_g.script':'82f703aaec32582441c11fa4d034e048ab9a13b6ed2891dd804f04a98777729d',
 'op22_compat.script':'56fb7fea88c131c7515458ca2730659650ba19391adb5b406d44e32385fbeff5',
 'amk/amk_anoms.script':'9216508411c361970e3988c10bc2cb53514d7e3e6f2c6e96d2bb3dd2d919f4e4',
 'timers.script':'2d18b4c7692100374cb24ef07d7c84b47a69fd8f8c75ff52bf99346c0d259591',
}
DURATION=120
# Keep established exact-alias guard from timer pending02, rename isolated state/token.
GUARD=h.HEAD[h.HEAD.index('local __op22_tp_alias_signature'):h.HEAD.index('local function __op22_tp_get()')].replace('__op22_tp','__op22_sr').replace('OP22 TIMER','OP22 STORAGE').replace('op22_timer_','op22_storage_')
HEAD=r"""-- OP22 isolated storage fixture @@TAG@@ @@MODE@@. Clone only.
local __op22_sr={ticks=0,done=false,armed=false,verified=false,spawned=false,save_wire=false,loaded=false}
local __op22_sr_mode="@@MODE@@"
local __op22_sr_duration=@@DURATION@@
@@GUARD@@
local function __op22_sr_store()
    return keyvals("op22_storage_fixture_@@TAG@@")
end
local function __op22_sr_now(t)
    local v=t:get_table()
    return string.format("%04d-%02d-%02d %02d:%02d:%02d.%03d",v.year,v.month,v.day,v.hour,v.min,v.sec,v.msec)
end
local function __op22_sr_state()
    local s=assert(__op22_sr_store():get("state"),"fixture state absent")
    assert(s.tag=="@@TAG@@" and s.duration==__op22_sr_duration and type(s.start)=="string","wrong fixture campaign/state")
    return s
end
local function __op22_sr_st_check(self)
    local s=__op22_sr_state()
    assert(self.st.disable_input_idle==s.duration and keyvals("op22_input_lock"):get("duration")==s.duration,"duration mismatch")
    assert(self.st.disable_input_time and __op22_sr_now(self.st.disable_input_time)==s.start,"CTime field mismatch")
    assert(xr_logic.pstor_retrieve(self.object,"op22_storage_@@TAG@@_n")==3.25,"following numeric pstor mismatch")
    assert(xr_logic.pstor_retrieve(self.object,"op22_storage_@@TAG@@_s")=="@@TAG@@","following string pstor mismatch")
    assert(xr_logic.pstor_retrieve(self.object,"op22_storage_@@TAG@@_b")==false,"following boolean false pstor mismatch")
    return s
end
local function __op22_sr_before_save(self,packet)
    if __op22_sr_mode~="create" or not __op22_sr.armed or __op22_sr.done then return nil end
    if not __op22_sr_guard() then return nil end
    __op22_sr_st_check(self)
    return packet:w_tell()
end
local function __op22_sr_after_save(packet,offset)
    if offset==nil then return end
    assert(packet:w_tell()-offset==9,"actual actor timed flag + CTime width must be 9")
    __op22_sr.save_wire=true
    __op22_sr_log("SAVE_WIRE actual actor bool+CTime=9")
end
local function __op22_sr_before_load(reader)
    if __op22_sr_mode~="verify" or not __op22_sr_guard() then return nil end
    return reader:r_tell()
end
local function __op22_sr_after_time_load(reader,offset)
    if offset==nil then return end
    assert(reader:r_tell()-offset==9,"actual actor IReader cursor lost bool/CTime width")
    __op22_sr_log("LOAD_WIRE actual IReader bool+CTime=9")
end
local function __op22_sr_after_load(self,offset)
    if offset==nil then return end
    local s=__op22_sr_st_check(self);__op22_sr.loaded=true
    __op22_sr_log("LOAD_CHECK CTime="..s.start.." duration="..s.duration.." following pstor number/string/false exact")
end
local function __op22_sr_spawn(self)
    if __op22_sr_mode~="verify" or not __op22_sr_guard() then return end
    assert(__op22_sr.loaded,"loaded actor state not checked before spawn")
    local s=__op22_sr_st_check(self)
    assert(game.get_game_time():diffSec(self.st.disable_input_time)<s.duration,"timed input already expired at spawn")
    __op22_sr.spawned=true
    __op22_sr_log("SPAWN_LOCK actual native level.disable_input executed with restored CTime/duration")
end
local function __op22_sr_expired(self)
    if __op22_sr_mode~="verify" or not __op22_sr.spawned or __op22_sr.done then return end
    if not __op22_sr_guard() then return end
    assert(self.st.disable_input_time==nil and self.st.disable_input_idle==nil and keyvals("op22_input_lock"):get("duration")==nil,"actual lock expiry failed to clear all state")
    __op22_sr.expired=true
    __op22_sr_log("EXPIRED actual native level.enable_input executed and all duration state removed")
end
local function __op22_sr_native_state()
    local packed=get_marshalized_data()
    assert(type(packed)=="string" and string.byte(packed)==0x8e,"actual native Marshal data missing")
    local root=marshal.decode(packed);local seen=0
    for _,cell in pairs(root.chunks or {}) do
        local v=type(cell)=="table" and cell.pstor
        local m=type(v)=="table" and v.var_value
        local named=type(m)=="table" and m.op22_values
        local fixture=type(named)=="table" and named["op22_storage_fixture_@@TAG@@"]
        if fixture and fixture.state then
            local s=fixture.state;local ours=__op22_sr_state()
            assert(s.tag==ours.tag and s.id==ours.id and s.other==ours.other and s.start==ours.start and s.duration==ours.duration)
            assert(named.op22_input_lock.duration==ours.duration,"native Marshal duration absent at save")
            assert(s.after_save==nil,"native snapshot not from inside actual save")
            seen=seen+1
        end
    end
    assert(seen==1,"native Marshal does not contain exactly one fixture marker")
    return #packed
end
local function __op22_sr_tick(self)
    if __op22_sr.done then return end
    __op22_sr.ticks=__op22_sr.ticks+1
    if not __op22_sr_guard() then return end
    if __op22_sr_mode=="create" then
        if __op22_sr.armed or __op22_sr.ticks<12 or not game_is_running() or level.main_input_receiver() or has_info("save_prohibited") or Timer:has("no_save") then return end
        if self.st.disable_input_time~=nil or self.st.disable_input_idle~=nil or keyvals("op22_input_lock"):get("duration")~=nil then return end
        assert(not getFS():exist("$game_saves$","@@SAVE@@.scop"),"fixture save already exists")
        local k=__op22_sr_store();assert(k:get("state")==nil,"fixture state collision")
        assert(op22_storage_fixture_helper.packet_contract(),"native NET_Packet primitive test failed")
        __op22_sr_log("PACKET_CONTRACT native NET_Packet true/false branches, CTime 999ms, typed following values, exact sentinel")
        local id,other=op22_storage_fixture_helper.create(self.object,"@@TAG@@")
        assert(id~=other and id>0 and other>0)
        __op22_sr_log("INI_CREATE ids="..id..","..other.." raw status on/off/del, exact other fields, invalid rejected, independent object")
        xr_logic.pstor_store(self.object,"op22_storage_@@TAG@@_n",3.25)
        xr_logic.pstor_store(self.object,"op22_storage_@@TAG@@_s","@@TAG@@")
        xr_logic.pstor_store(self.object,"op22_storage_@@TAG@@_b",false)
        -- Actual active API. No time mutation/cheat, no quest flags changed.
        set_inactivate_input_time(__op22_sr_duration)
        local s={tag="@@TAG@@",id=id,other=other,duration=__op22_sr_duration,start=__op22_sr_now(self.st.disable_input_time)}
        k:set("state",s);__op22_sr_st_check(self)
        __op22_sr.armed=true
        __op22_sr_log("LOCK_CREATE actual API CTime="..s.start.." duration="..s.duration)
        get_console():execute("save @@SAVE@@")
        assert(__op22_sr.save_wire and getFS():exist("$game_saves$","@@SAVE@@.scop"),"actual actor/save not completed synchronously")
        __op22_sr_log("SYNC_SAVE native Marshal bytes="..__op22_sr_native_state())
        s.after_save=true;__op22_sr.armed=false;__op22_sr.done=true
        __op22_sr_log("PASS create")
    elseif not __op22_sr.verified then
        assert(__op22_sr.loaded and __op22_sr.spawned,"actual load and native lock spawn not observed")
        local s=__op22_sr_st_check(self)
        assert(s.after_save==nil,"not actual captured snapshot")
        op22_storage_fixture_helper.verify(s.id,s.other,"@@TAG@@")
        __op22_sr.verified=true
        __op22_sr_log("INI_RELOAD ids="..s.id..","..s.other.." raw bytes exact, native typed table, independent object unchanged")
    elseif __op22_sr.expired then
        __op22_sr.done=true;__op22_sr_log("PASS verify native save/load + natural expiry")
    end
end
"""

def edit(raw,tag,app,scripts,mode,save):
    nl=b'\r\n' if b'\r\n' in raw else b'\n'
    head=HEAD.replace('@@GUARD@@',GUARD)
    for k,v in [('TAG',tag),('APP',app),('SCRIPTS',scripts),('MODE',mode),('SAVE',save),('DURATION',str(DURATION))]: head=head.replace('@@'+k+'@@',v)
    require('@@' not in head,'unexpanded probe token')
    def rep(a,b):
        nonlocal raw
        a=a.encode('ascii').replace(b'\n',nl);b=b.encode('ascii').replace(b'\n',nl)
        require(raw.count(a)==1,'ambiguous actor anchor '+repr(a));raw=raw.replace(a,b,1)
    rep('\tlocal input_storage = keyvals("op22_input_lock")','\tlocal __op22_sr_offset = __op22_sr_before_save(self,packet)\n\tlocal input_storage = keyvals("op22_input_lock")')
    rep('\trx_ai.actor_save()','\t__op22_sr_after_save(packet,__op22_sr_offset)\n\trx_ai.actor_save()')
    rep('\tself.st.disable_input_time = nil\n\tself.st.disable_input_idle = nil\n\tif reader:r_bool() then','\tlocal __op22_sr_offset=__op22_sr_before_load(reader)\n\tself.st.disable_input_time = nil\n\tself.st.disable_input_idle = nil\n\tif reader:r_bool() then')
    rep('\txr_logic.load_all(self.object, reader)','\t__op22_sr_after_time_load(reader,__op22_sr_offset)\n\txr_logic.load_all(self.object, reader)')
    rep('\ttreasure.load(reader)\nend','\ttreasure.load(reader)\n\t__op22_sr_after_load(self,__op22_sr_offset)\nend')
    rep('\t\tlevel.disable_input()\n\telse\n\t\tself.st.disable_input_time = nil','\t\tlevel.disable_input()\n\t\t__op22_sr_spawn(self)\n\telse\n\t\tself.st.disable_input_time = nil')
    rep('\t\tlevel.enable_input()\n\t\tself.st.disable_input_time = nil\n\t\tself.st.disable_input_idle = nil\n\t\tkeyvals("op22_input_lock"):remove("duration")\n\tend','\t\tlevel.enable_input()\n\t\tself.st.disable_input_time = nil\n\t\tself.st.disable_input_idle = nil\n\t\tkeyvals("op22_input_lock"):remove("duration")\n\t\t__op22_sr_expired(self)\n\tend')
    rep('function actor_binder:update250(delta)\n\tTimer:update()','function actor_binder:update250(delta)\n\tTimer:update()\n\t__op22_sr_tick(self)')
    return head.encode('ascii').replace(b'\n',nl)+raw

def helper():
    # Proven original native bread helper, add benign off transition and check before del.
    b=(ROOT.parent/'benign_native_fixture.lua').read_bytes()
    a=b'    local d=op22_compat.op22_anom_data(o)\n    d.dyn_anom={status="del"}'
    z=b'    local d=op22_compat.op22_anom_data(o)\n    d.dyn_anom={status="off"}\n    assert(op22_compat.op22_anom_save(o,d))\n    check(o,tag,"off")\n    d.dyn_anom={status="del"}'
    require(b.count(a)==1,'native helper changed')
    # X-Ray module namespace must export globals, not merely return M. Lua
    # autoloader resolves op22_storage_fixture_helper.create/verify directly.
    b=b.rstrip(b'\r\n')
    require(b.endswith(b'return M'),'unexpected helper format')
    return b.replace(a,z,1)[:-len(b'return M')]+b'create=M.create\nverify=M.verify\npacket_contract=M.packet_contract\n'

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--game-root',type=Path,required=True);p.add_argument('--tag',required=True);p.add_argument('--lua-dll',type=Path,required=True)
    p.add_argument('--baseline-file',type=Path,help='verified pristine actor backup, dry-run only');p.add_argument('--seed-settings',action='store_true')
    g=p.add_mutually_exclusive_group(required=True);g.add_argument('--dry-run',action='store_true');g.add_argument('--prepare',action='store_true');g.add_argument('--check-create',action='store_true');g.add_argument('--check-verify',action='store_true')
    a=p.parse_args();require(re.fullmatch(r'[a-z0-9_]{1,24}',a.tag),'unique safe ASCII tag required');require(not a.baseline_file or a.dry_run,'backup allowed only for read-only dry run')
    dev=a.game_root.resolve(strict=True);require(dev.name.casefold().endswith(' dev'),'DEV only')
    tag=a.tag;appname='_appdata_ixray_storage_fixture_'+tag;app=h.target(dev,appname)
    save='op22_storage_'+tag;savedir=app/'savedgames';outsave=savedir/(save+'.scop');modes=('create','verify')
    sn={mode:'_op22_storage_scripts_'+tag+'_'+mode for mode in modes};cn={mode:'fsgame_storage_'+tag+'_'+mode+'.ltx' for mode in modes}
    scripts={mode:h.target(dev,sn[mode]) for mode in modes};configs={mode:h.target(dev,cn[mode]) for mode in modes}
    manifest=app/'op22_storage_fixture_manifest.json';proof=app/'op22_storage_fixture_create_proof.json'
    if a.check_create or a.check_verify:
        m=json.loads(manifest.read_text(encoding='ascii'));require(m['tag']==tag and m['save_name']==save,'wrong fixture manifest')
        require(outsave.resolve(strict=True).is_relative_to(app) and outsave.stat().st_size>12,'fixture save missing/unsafe')
        b=outsave.read_bytes();magic,version,size=struct.unpack_from('<III',b);require(magic==0xffffffff and version==6 and size>0,'not a fresh native IX save')
        log=app/f'op22_storage_{tag}_create.probe';txt=log.read_text(encoding='ascii')
        def once(t,m):require(t.count(m)==1,'missing or repeated marker '+m)
        marks=('PACKET_CONTRACT ','INI_CREATE ','LOCK_CREATE ','SAVE_WIRE ','SYNC_SAVE ','PASS create')
        for mark in marks:once(txt,mark)
        require([txt.index(x) for x in marks]==sorted(txt.index(x) for x in marks),'create marker order invalid')
        ids=re.search(r'INI_CREATE ids=(\d+),(\d+) ',txt);require(ids and ids[1]!=ids[2],'distinct fixture receiver IDs absent')
        clock=re.search(r'LOCK_CREATE actual API CTime=(.+?) duration=(\d+)',txt);require(clock and clock[2]==str(DURATION),'timer marker absent')
        evidence={'save':save,'sha256':sha(b),'version':version,'decoded_size':size,'ids':[int(ids[1]),int(ids[2])],'start':clock[1],'duration':DURATION,'create_log_sha256':hashfile(log)}
        if a.check_create:
            put_new(proof,json.dumps(evidence,indent=2).encode('ascii'));print('PASS create '+json.dumps(evidence));return
        require(json.loads(proof.read_text(encoding='ascii'))==evidence,'source or create evidence changed during actual reload')
        v=app/f'op22_storage_{tag}_verify.probe';txt=v.read_text(encoding='ascii')
        marks=('LOAD_WIRE actual IReader bool+CTime=9','LOAD_CHECK CTime='+clock[1]+' duration='+clock[2]+' following pstor number/string/false exact','SPAWN_LOCK ','INI_RELOAD ids='+ids[1]+','+ids[2]+' ','EXPIRED ','PASS verify')
        for mark in marks:once(txt,mark)
        require([txt.index(x) for x in marks]==sorted(txt.index(x) for x in marks),'verify marker order invalid')
        print('PASS actual fresh IX reload/expiry and exact source unchanged '+json.dumps(evidence)+' verify log SHA '+hashfile(v));return
    src=(dev/'gamedata/scripts').resolve(strict=True);require(src.is_relative_to(dev),'unsafe source')
    for rel,want in KNOWN.items():
        path=a.baseline_file.resolve(strict=True) if rel=='binders/bind_actor.script' and a.baseline_file else src/rel
        require(hashfile(path)==want,'candidate not exact postimage: '+rel)
    actorpath=src/'binders/bind_actor.script';raw=(a.baseline_file.resolve(strict=True) if a.baseline_file else actorpath).read_bytes();cfg=dev/'fsgame.ltx';rawcfg=cfg.read_bytes();blob=helper()
    require(not (src/'op22_storage_fixture_helper.script').exists(),'helper name collision')
    cfgs={mode:h.cfg_bytes(rawcfg,appname,sn[mode]) for mode in modes};binders={mode:edit(raw,tag,appname,sn[mode],mode,save) for mode in modes}
    dll=a.lua_dll.resolve(strict=True);h.compile_only(blob,dll)
    for b in binders.values():h.compile_only(b,dll)
    require(all(not x.exists() for x in [app,*scripts.values(),*configs.values()]),'fixture paths already exist; use new tag')
    if a.dry_run:
        print('PASS exact five Wave8 postimages, helper and both actor clones compile, exact alias config rewrites; no writes');return
    h.no_engine();h.require_plain_tree(src);tree=h.tree_hash(src)
    app.mkdir();savedir.mkdir()
    for sub in ('logs','screenshots','settings'):(app/sub).mkdir()
    if a.seed_settings:
        base=(dev/'_appdata_ixray_').resolve(strict=True);require(base.is_relative_to(dev),'unsafe seed path')
        for name in ('user.ltx','ixr_options.ixr','ixr_options.ltx'):
            f=base/name
            if f.is_file():require(f.resolve().is_relative_to(base),'unsafe settings link');shutil.copy2(f,app/name)
        if (base/'settings').is_dir():
            for f in (base/'settings').glob('*.ltx'):
                require(f.resolve().is_relative_to(base/'settings'),'unsafe settings path');shutil.copy2(f,app/'settings'/f.name)
    for mode in modes:
        dest=scripts[mode];shutil.copytree(src,dest)
        rel='binders/bind_actor.script';(dest/rel).write_bytes(binders[mode]);put_new(dest/'op22_storage_fixture_helper.script',blob)
        require(h.tree_hash(dest,(rel,'op22_storage_fixture_helper.script'))==h.tree_hash(src,(rel,)),'unrelated clone changed')
        put_new(configs[mode],cfgs[mode])
    require(h.tree_hash(src)==tree and cfg.read_bytes()==rawcfg,'live source changed independently while preparing')
    data={'tag':tag,'save_name':save,'known_postimages':KNOWN,'source_tree_sha':tree,'source_cfg_sha':sha(rawcfg),'helper_sha':sha(blob),'modes':{mode:{'config':cn[mode],'scripts':sn[mode],'config_sha':sha(cfgs[mode]),'actor_sha':sha(binders[mode])} for mode in modes}}
    put_new(manifest,json.dumps(data,indent=2,ensure_ascii=True).encode('ascii'));print(json.dumps(data,indent=2));print('No live files modified. Parent launches isolated create and verify configs from DEV cwd.')
if __name__=='__main__':main()
