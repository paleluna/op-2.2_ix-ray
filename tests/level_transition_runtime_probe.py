#!/usr/bin/env python3
"""Dev-only real Cordon level changer veto and visibility probe. No transition packet,
menu confirmation, save, game launch, or source edits. Use only a NEW test game.
--dry-run is syntax + spawn evidence only, without writing any files. --fixture
permits a temporary real dog_weak in the disposable test game if no natural enemy
visibility is observed. No artificial setter or mocked engine callback is used.
"""
from pathlib import Path
import argparse, ctypes, hashlib, json, os, re, struct, subprocess, tempfile

SPAWN_SHA='6e6d87ebb7ec252f484a779dac6cbf4a953fa64fd57f3321280149a635eca5ae'
TARGET=b'level_changer\x00exit_to_garbage_01\x00'
DEST=b'L02_Garbage\x00start_actor_01\x00'

def require(c, m):
    if not c: raise ValueError(m)
def sha(b): return hashlib.sha256(b).hexdigest()
def atomic(path, data):
    with tempfile.NamedTemporaryFile(dir=path.parent,prefix='op22-level-probe-',suffix='.tmp',delete=False) as f:
        tmp=Path(f.name); f.write(data)
    try: os.replace(tmp,path)
    finally:
        if tmp.exists(): tmp.unlink()
def no_engine():
    result=subprocess.check_output(['tasklist','/FO','CSV','/NH'],encoding='utf-8',errors='replace')
    require(not re.search(r'"(?:xrengine|xr_3da)\.exe"',result,re.I),'An engine is running; close it first')
def syntax_check(blob,dll_path):
    dll=ctypes.CDLL(str(dll_path))
    dll.luaL_newstate.argtypes=[];dll.luaL_newstate.restype=ctypes.c_void_p
    dll.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];dll.luaL_loadbuffer.restype=ctypes.c_int
    dll.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.POINTER(ctypes.c_size_t)];dll.lua_tolstring.restype=ctypes.c_char_p
    dll.lua_close.argtypes=[ctypes.c_void_p];dll.lua_close.restype=None
    state=dll.luaL_newstate();require(state,'luaL_newstate failed')
    try:
        if dll.luaL_loadbuffer(state,blob,len(blob),b'@level_transition_runtime_probe.script'):
            raise ValueError(f'Lua syntax error: {dll.lua_tolstring(state,-1,None)!r}')
    finally: dll.lua_close(state)
def spawn_evidence(blob):
    require(sha(blob)==SPAWN_SHA,'all.spawn has changed; do not enter a possible silent transition')
    # The same replacement name is used by a Bar exit; disambiguate by its exact
    # Cordon record offset and reject-path marker, then by live level + center.
    offsets=[m.start() for m in re.finditer(re.escape(TARGET),blob)]
    require(offsets==[0xd2f54,0x1ac0c5],'Unexpected duplicate transition records')
    i=offsets[0]; j=blob.index(DEST,i,i+300); silent=blob[j+len(DEST)]
    require(b'path = esc_way_if_reject\x00' in blob[i:j],'Not the verified Cordon transition')
    center=struct.unpack_from('<3f',blob,i+len(TARGET)+2); dest=struct.unpack_from('<HI6f',blob,j-30)
    require(i==0xd2f54 and j==0xd303b and silent==0 and dest[:2]==(253,209876),'Unexpected destination or silent flag')
    return {'spawn_sha256':sha(blob),'record_offset':hex(i),'center':center,'destination':dest,'silent':silent}

HEAD=r"""local __op22_ltp = {count=0,mode="waiting",before=0,failed=0,last_sample=0,positive=false,bad=false,fixture=@@FIXTURE@@}
local function __op22_ltp_mark(s)
    local f=assert(io.open("@@LOG@@","a")); f:write(s.."\n"); f:close()
end
local function __op22_ltp_vec(v)
    return vector():set(v.x,v.y,v.z)
end
local function __op22_ltp_vsig(v)
    return string.format("%.9g,%.9g,%.9g",v.x,v.y,v.z)
end
local function __op22_ltp_sig(...)
    assert(select("#",...)==6,"wrong callback arity")
    local gv,lv,p,a,cp,ca=...
    assert(type(gv)=="number" and type(lv)=="number","invalid callback vertices")
    return string.format("%u/%u/%s/%s/%s/%s",gv,lv,__op22_ltp_vsig(p),__op22_ltp_vsig(a),__op22_ltp_vsig(cp),__op22_ltp_vsig(ca))
end
local function __op22_ltp_level()
    return string.lower(level.name())
end
local function __op22_ltp_near(v,x,y,z,tol)
    return math.abs(v.x-x)<tol and math.abs(v.y-y)<tol and math.abs(v.z-z)<tol
end
local function __op22_ltp_visibility(actor)
    local s=__op22_ltp
    local ids=actor:enemys_see_actor();assert(type(ids)=="table","visibility must be Lua table")
    local seen={};local n=0
    for k,id in pairs(ids) do
        assert(type(k)=="number" and k==math.floor(k) and k>=1 and k<=#ids,"bad visibility table index")
        assert(type(id)=="number" and id==math.floor(id) and id>=0 and id<=65535 and not seen[id],"bad/duplicate visibility ID")
        seen[id]=true;n=n+1
        local obj=level.object_by_id(id)
        if obj and obj:id()==id then
            if not s.positive then __op22_ltp_mark("VISIBILITY_POSITIVE natural/live id="..id.." section="..obj:section());s.positive=true end
            if id==s.dog and not s.dog_seen then __op22_ltp_mark("VISIBILITY_FIXTURE_POSITIVE id="..id);s.dog_seen=true end
        elseif not s.stale then
            s.stale=true;__op22_ltp_mark("VISIBILITY_STALE_ID id="..id)
        end
    end
    assert(n==#ids,"noncontiguous visibility table")
    if not s.table_seen then __op22_ltp_mark("VISIBILITY_TABLE_REAL count="..n);s.table_seen=true end
    return seen
end
local function __op22_ltp_before(binder,...)
    local s=__op22_ltp; s.before=s.before+1
    assert(binder==s.binder,"wrong bound self")
    local gv,lv,p,a,cp,ca=...
    local sig=__op22_ltp_sig(...)
    __op22_ltp_mark("BEFORE n="..s.before.." args="..sig)
    if s.before~=1 or s.mode~="armed" or gv~=253 or lv~=209876 or __op22_ltp_level()~="l01_escape"
        or not __op22_ltp_near(p,36.411743,0.481237,-305.824524,0.01)
        or not __op22_ltp_near(a,0.011156,-0.000250,0.022439,0.001)
        or cp:distance_to(s.reject)>0.05 or level.main_input_receiver() then
        s.bad=true;__op22_ltp_mark("FAIL_EVIDENCE unexpected before args/UI/count")
    end
    s.sig=sig
    -- Deliberate mutation of the 4 temporary vector copies; the fail callback
    -- must still receive the original signature. No call to level.change_level.
    p.x=p.x+123; a.x=a.x+123; cp.x=cp.x+123; ca.x=ca.x+123
    s.mutated=true
    return false
end
local function __op22_ltp_fail(binder,...)
    local s=__op22_ltp;s.failed=s.failed+1
    assert(binder==s.binder,"wrong fail bound self")
    local sig=__op22_ltp_sig(...)
    __op22_ltp_mark("AFTER_FAIL n="..s.failed.." args="..sig)
    if s.before~=1 or s.failed~=1 or sig~=s.sig or not s.mutated or level.main_input_receiver() or __op22_ltp_level()~="l01_escape" then
        s.bad=true;__op22_ltp_mark("FAIL_EVIDENCE mismatched failure/UI/count")
    end
    s.mode="vetoed"
end
local function __op22_ltp_home(actor,detail)
    local s=__op22_ltp
    if s.dog and not s.release_requested then
        local srv=alife():object(s.dog)
        if srv then assert(srv:section_name()=="dog_weak","fixture ID reused");alife():release(srv,true) end
        s.release_requested=true;__op22_ltp_mark("FIXTURE_RELEASE_REQUESTED id="..s.dog)
    end
    actor:set_actor_position(s.home);s.mode="returning";s.t=time_global();s.detail=detail
end
local function __op22_ltp_tick(binder)
    local s=__op22_ltp
    if s.mode=="done" then return end
    s.count=s.count+1
    local actor=binder.object
    if s.mode=="waiting" then
        if s.count<500 then return end
        if level.main_input_receiver() or not actor:alive() then
            if s.count>3000 then __op22_ltp_mark("INCONCLUSIVE no idle alive actor");s.mode="done" end
            return
        end
        if __op22_ltp_level()~="l01_escape" then __op22_ltp_mark("INCONCLUSIVE wrong starting level "..level.name());s.mode="done";return end
        assert(callback.on_before_actor_change_level and callback.on_after_fail_actor_change_level,"callback enum missing")
        __op22_ltp_visibility(actor)
        local target;local others={};local n=0
        level.iterate_level_objects(function(obj)
            if obj and obj:section()=="level_changer" then
                if obj:name()=="exit_to_garbage_01" then target=obj;n=n+1
                else table.insert(others,__op22_ltp_vec(obj:position())) end
            end
        end)
        -- OP intentionally removes story object 91 in amk_mod.first_run().
        -- It is restored only by the actual trader quest; never synthesize it.
        local quest=actor:has_info("agroprom_military_case")
        local first_run=actor:has_info("x_first_run")
        local story=story_object(91)
        __op22_ltp_mark("GATE_STATUS x_first_run="..tostring(first_run).." agroprom_military_case="..tostring(quest).." story91="..tostring(story~=nil).." online_name_count="..n)
        if not quest then
            if first_run and not story and n==0 then
                __op22_ltp_mark("RESULT SKIP_LEVEL_CHANGER_QUEST_GATE")
            else
                __op22_ltp_mark("RESULT SKIP_UNEXPECTED_PREQUEST_GATE_STATE")
            end
            s.mode="done";return
        end
        if n~=1 or not story or story.id~=target:id() then
            __op22_ltp_mark("RESULT SKIP_NO_VERIFIED_LIVE_LEVEL_CHANGER")
            s.mode="done";return
        end
        local pos=target:position()
        assert(__op22_ltp_near(pos,29.346415,16.556196,686.241638,0.10),"target center differs from verified spawn")
        for _,q in pairs(others) do assert(q:distance_to(pos)>30,"another level changer nearby; abort before move") end
        local reject=patrol("esc_way_if_reject"):point(0)
        assert(reject:distance_to(pos)>8,"reject point too close to trigger")
        for _,q in pairs(others) do assert(q:distance_to(reject)>30,"another level changer near reject point") end
        s.reject=__op22_ltp_vec(reject);s.home=__op22_ltp_vec(actor:position());s.center=__op22_ltp_vec(pos);s.binder=binder;s.health=actor.health
        __op22_ltp_mark("TARGET id="..target:id().." name="..target:name().." enabled="..tostring(target:is_level_changer_enabled()).." real_center="..__op22_ltp_vsig(pos).." reject="..__op22_ltp_vsig(reject))
        actor:set_callback_ex(callback.on_before_actor_change_level,__op22_ltp_before,binder)
        actor:set_callback(callback.on_after_fail_actor_change_level,__op22_ltp_fail,binder)
        s.mode="armed";s.t=time_global()
        -- Enter the real CLevelChanger shape. Only local actor position is moved.
        actor:set_actor_position(s.center);__op22_ltp_mark("CONTACT_REQUESTED")
        return
    end
    if __op22_ltp_level()~="l01_escape" then
        __op22_ltp_mark("FAIL_EVIDENCE LEVEL_CHANGED "..level.name());s.mode="done";return
    end
    if not actor:alive() then __op22_ltp_mark("FAIL_EVIDENCE actor died");s.mode="done";return end
    local now=time_global()
    if now-s.last_sample>=250 then s.last_sample=now; s.last_ids=__op22_ltp_visibility(actor) end
    if s.mode=="armed" then
        if now-s.t>12000 then
            __op22_ltp_mark("INCONCLUSIVE real contact produced no verified callback")
            __op22_ltp_home(actor,"timeout")
        end
    elseif s.mode=="vetoed" then
        if s.bad or s.before~=1 or s.failed~=1 or level.main_input_receiver() then
            __op22_ltp_home(actor,"invalid veto")
        else
            __op22_ltp_mark("VETO_PAIR_MATCHED exact six args fresh copies no dialog")
            actor:set_actor_position(s.reject);s.mode="settle";s.t=now
        end
    elseif s.mode=="settle" and now-s.t>=6000 then
        if s.bad or s.before~=1 or s.failed~=1 or level.main_input_receiver() or actor:position():distance_to(s.center)<7 then
            s.bad=true;__op22_ltp_home(actor,"failed post-veto settle");return
        end
        __op22_ltp_mark("VETO_PASS no UI, Cordon unchanged after 6s, no repeat while outside trigger")
        s.veto_ok=true
        if s.positive or not s.fixture then __op22_ltp_home(actor,"veto done");return end
        if actor.health<s.health-0.10 then
            __op22_ltp_mark("INCONCLUSIVE fixture skipped due to health guard");__op22_ltp_home(actor,"visibility not observed");return
        end
        -- Optional actual AI fixture. Choose a valid navigation vertex nearby;
        -- no fake visibility entry is injected. Only this owned fixture is released.
        local base=actor:level_vertex_id();local vp,vid
        if level.valid_vertex_id(base) then
            for _,dir in ipairs({vector():set(1,0,0),vector():set(-1,0,0),vector():set(0,0,1),vector():set(0,0,-1)}) do
                local v=level.vertex_in_direction(base,dir,10)
                if level.valid_vertex_id(v) then
                    local q=level.vertex_position(v);local dist=q:distance_to(actor:position())
                    if dist>=6 and dist<=13 and q:distance_to(s.center)>15 then vp=q;vid=v;break end
                end
            end
        end
        if not vid then __op22_ltp_mark("INCONCLUSIVE no safe nearby fixture vertex");__op22_ltp_home(actor,"visibility not observed");return end
        local dog=alife():create("dog_weak",vp,vid,actor:game_vertex_id())
        if not dog then __op22_ltp_mark("INCONCLUSIVE fixture spawn unavailable");__op22_ltp_home(actor,"visibility not observed");return end
        s.dog=dog.id;s.dog_health=actor.health;s.mode="observe";s.t=now
        __op22_ltp_mark("FIXTURE_SPAWNED actual dog_weak id="..s.dog.." pos="..__op22_ltp_vsig(vp))
    elseif s.mode=="observe" then
        if s.dog_seen or now-s.t>=8000 or actor.health<s.dog_health-0.10 then
            if not s.dog_seen then __op22_ltp_mark("VISIBILITY_FIXTURE_NOT_SEEN (timeout or health guard)") end
            __op22_ltp_home(actor,"fixture observation ended")
        end
    elseif s.mode=="returning" and now-s.t>=2000 then
        if s.dog and (alife():object(s.dog) or (s.last_ids and s.last_ids[s.dog])) then
            if now-s.t<8000 then return end
            s.bad=true;__op22_ltp_mark("FAIL_EVIDENCE fixture removal not verified")
        elseif s.dog then __op22_ltp_mark("FIXTURE_REMOVED id="..s.dog.." absent from ALife and visibility list") end
        if actor:position():distance_to(s.home)>5 then
            s.bad=true;__op22_ltp_mark("FAIL_EVIDENCE original local position not restored")
        end
        if s.bad or s.before~=1 or s.failed~=1 or level.main_input_receiver() then s.veto_ok=false end
        actor:set_callback_ex(callback.on_before_actor_change_level,binder.on_before_actor_change_level,binder)
        actor:set_callback(callback.on_after_fail_actor_change_level,binder.on_after_fail_actor_change_level,binder)
        __op22_ltp_mark("RESTORED_CALLBACKS original binder, current level="..level.name())
        if s.veto_ok and s.positive and not s.stale then __op22_ltp_mark("RESULT PASS_AUTOMATED_VETO_AND_REAL_VISIBILITY")
        elseif s.veto_ok then __op22_ltp_mark("RESULT PARTIAL_VETO_PASS_VISIBILITY_INCOMPLETE")
        else __op22_ltp_mark("RESULT INCONCLUSIVE_OR_FAIL "..s.detail) end
        s.mode="done"
    end
end
"""
def edit(original, logfile, fixture):
    nl=b'\r\n' if b'\r\n' in original else b'\n'
    anchor=b'\tamk.oau_watchdog = 0'+nl+b'\tamk.oau_reason=""'+nl+b'end'
    require(original.count(anchor)==1,'Exactly one known actor update anchor required')
    require(b'__op22_ltp' not in original,'Existing level transition probe installed')
    head=HEAD.replace('@@LOG@@',logfile).replace('@@FIXTURE@@','true' if fixture else 'false').encode('ascii').replace(b'\n',nl)
    return head+nl+original.replace(anchor,anchor[:-3]+b'\t__op22_ltp_tick(self)'+nl+b'end',1)

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',required=True,type=Path);p.add_argument('--tag',required=True);p.add_argument('--fixture',action='store_true')
    g=p.add_mutually_exclusive_group(required=True);g.add_argument('--dry-run',action='store_true');g.add_argument('--apply',action='store_true');g.add_argument('--restore',action='store_true');g.add_argument('--report',action='store_true');a=p.parse_args()
    dev=a.game_root.resolve(strict=True);require(dev.is_dir() and dev.name.casefold().endswith(' dev'),'DEV copy required')
    require(re.fullmatch(r'[A-Za-z0-9_-]{1,48}',a.tag),'Unique safe tag required')
    gamedata=(dev/'gamedata').resolve(strict=True);app=(dev/'_appdata_ixray_').resolve(strict=True)
    require(gamedata.is_relative_to(dev) and app.is_relative_to(dev),'Unsafe DEV paths')
    path=(gamedata/'scripts/binders/bind_actor.script').resolve(strict=True);require(path.is_relative_to(gamedata),'Unsafe binder path')
    repo=next(x for x in Path(__file__).resolve().parents if x.name=='op-2.2_ix-ray' and (x/'.local').is_dir())
    base=(repo/'.local/level-transition-runtime-probe'/a.tag).resolve();require(base.is_relative_to(repo/'.local'),'Unsafe backup path')
    old=base/path.name;meta=base/'hashes.json'
    log=app/f'op22_level_{a.tag}.probe'; relative_log=log.relative_to(dev).as_posix()
    current=path.read_bytes()
    if a.report:
        require(log.is_file(),'No runtime evidence yet');text=log.read_text(encoding='ascii',errors='replace');print(text)
        markers=[l for l in text.splitlines() if l.startswith('RESULT ')]
        require(len(markers)==1,'No unique completed RESULT; investigate engine log/timeouts')
        if markers[0].startswith('RESULT SKIP_'):
            require('GATE_STATUS ' in text and 'CONTACT_REQUESTED' not in text,'Skip with inconsistent contact evidence')
            print('PARTIAL/SKIP: no verified legitimately unlocked live target; no callback claim.');raise SystemExit(2)
        require('TARGET id=' in text and 'CONTACT_REQUESTED' in text and 'VETO_PAIR_MATCHED' in text and 'VETO_PASS' in text and 'RESTORED_CALLBACKS' in text and 'FAIL_EVIDENCE' not in text,'Veto evidence missing or invalid')
        before=[l.split(' args=',1)[1] for l in text.splitlines() if l.startswith('BEFORE ')];failed=[l.split(' args=',1)[1] for l in text.splitlines() if l.startswith('AFTER_FAIL ')]
        require(len(before)==len(failed)==1 and before==failed,'before/fail pair mismatch')
        if 'PASS_AUTOMATED_VETO_AND_REAL_VISIBILITY' in markers[0]:
            require('VISIBILITY_POSITIVE' in text and 'VISIBILITY_STALE_ID' not in text,'No verified live visibility ID')
            if 'FIXTURE_SPAWNED' in text: require('FIXTURE_REMOVED' in text,'Fixture cleanup not verified')
            print('PASS: controlled real callback/visibility evidence (check separate engine log for errors)');return
        require('PARTIAL_VETO_PASS_VISIBILITY_INCOMPLETE' in markers[0],'Runtime callback test failed/inconclusive');raise SystemExit(2)
    if a.restore:
        no_engine();m=json.loads(meta.read_text(encoding='utf-8'));orig=old.read_bytes()
        require(m['path']==str(path) and sha(orig)==m['before'] and sha(current) in (m['before'],m['after']),'Restore hash/path mismatch: refuse overwrite')
        if current!=orig:atomic(path,orig)
        require(sha(path.read_bytes())==m['before'],'Restore check failed');print('Restored original binder SHA256',m['before']);return
    require(not log.exists(),'Existing runtime probe log; choose a fresh tag')
    spawn=(gamedata/'spawns/all.spawn').resolve(strict=True);require(spawn.is_relative_to(gamedata),'Unsafe spawn path')
    evidence=spawn_evidence(spawn.read_bytes())
    generated=edit(current,relative_log,a.fixture);syntax_check(generated,dev/'bin/xrLua.dll')
    print('Spawn proof:',json.dumps(evidence));print('Lua syntax OK; before',sha(current),'after',sha(generated))
    if a.dry_run:
        print('DRY_RUN_OK (no files changed, game not launched)');return
    no_engine();require(not old.exists() and not meta.exists(),'Existing backup; fresh tag needed')
    base.mkdir(parents=True,exist_ok=True);old.write_bytes(current)
    m={'path':str(path),'before':sha(current),'after':sha(generated),'tag':a.tag,'fixture':a.fixture,'log':str(log),'spawn_evidence':evidence}
    meta.write_text(json.dumps(m,indent=2)+'\n',encoding='utf-8')
    require(sha(path.read_bytes())==m['before'],'Binder concurrently changed before apply')
    atomic(path,generated);require(sha(path.read_bytes())==m['after'],'Apply check failed')
    print('Temporary DEV probe applied. Use controlled NEW GAME runner; restore after game stops.')

if __name__=='__main__': main()
