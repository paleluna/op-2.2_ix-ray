#!/usr/bin/env python3
"""Actual pending quest timer persistence probe, entirely isolated script copies.
No live script/config/save writes. Prepare aliases; parent launches game.
The actual create run schedules benign timers, one invokes synchronous IX save
inside CTimer:update, old pending and a new same-name timer must persist and
run in correct order after reload. Never imports an original OP save.
"""
from pathlib import Path
import argparse,ctypes,hashlib,json,os,re,shutil,struct,subprocess
ROOT=Path(__file__).resolve().parent
KNOWN_ACTOR='35899bb363462622fca8607acc449306bedd4a14bbddcf7d35483cbf29310c49'
def require(x,m):
    if not x:raise ValueError(m)
def sha(b):return hashlib.sha256(b).hexdigest()
def hashfile(p):return sha(p.read_bytes())
def no_engine():
    result=subprocess.check_output(['tasklist','/FO','CSV','/NH'],encoding='utf-8',errors='replace')
    require(not re.search(r'"(?:xrengine|xr_3da)\.exe"',result,re.I),'Close game before preparing fixture')
def compile_only(b,dll):
    l=ctypes.CDLL(str(dll));l.luaL_newstate.restype=ctypes.c_void_p
    l.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];l.luaL_loadbuffer.restype=ctypes.c_int
    l.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];l.lua_tolstring.restype=ctypes.c_char_p
    l.lua_close.argtypes=[ctypes.c_void_p];s=l.luaL_newstate()
    try:
        rc=l.luaL_loadbuffer(s,b,len(b),b'@timer_pending_runtime_fixture');require(rc==0,f'Lua syntax error: {l.lua_tolstring(s,-1,None)!r}' if rc else '')
    finally:l.lua_close(s)
def replay(before,patch):
    lines=patch.splitlines(True);i=0;after=before
    while i<len(lines):
        if not lines[i].startswith(b'@@ '):i+=1;continue
        i+=1;a=[];b=[]
        while i<len(lines) and lines[i][:1] in (b' ',b'+',b'-'):
            tag,line=lines[i][:1],lines[i][1:]
            if tag in (b' ',b'-'):a.append(line)
            if tag in (b' ',b'+'):b.append(line)
            i+=1
        a,b=b''.join(a),b''.join(b)
        require(after.count(a)==1,'timer candidate hunk no longer matches exact source')
        after=after.replace(a,b,1)
    return after
def target(dev,name):
    p=(dev/name).resolve();require(p.parent==dev,'fixture path escapes DEV');return p
def require_plain_tree(root):
    root=root.resolve(strict=True)
    for p in (root,*root.rglob('*')):
        require(p.resolve(strict=True).is_relative_to(root),'script tree link escapes DEV source')
        st=p.lstat()
        require(not p.is_symlink() and not getattr(st,'st_file_attributes',0)&0x400,'script tree has reparse point; refuse clone')
def tree_hash(root,ignore=()):
    rows=[]
    for p in root.rglob('*'):
        if p.is_file():
            rel=p.relative_to(root).as_posix()
            if rel not in ignore:rows.append((rel,hashfile(p)))
    return sha(json.dumps(sorted(rows),ensure_ascii=True,separators=(',',':')).encode())
def clone_with_candidate(source,dest,binder,timer):
    require(not dest.exists(),'destination already exists')
    shutil.copytree(source,dest)
    for rel,blob in [('binders/bind_actor.script',binder),('timers.script',timer)]:
        path=(dest/rel).resolve(strict=True);require(path.is_relative_to(dest),'unsafe cloned script path')
        path.write_bytes(blob);require(path.read_bytes()==blob,'cloned candidate write failed')
    require(tree_hash(dest,('binders/bind_actor.script','timers.script'))==tree_hash(source,('binders/bind_actor.script','timers.script')),'other cloned scripts changed')
def cfg_bytes(orig,app,scripts):
    lines=orig.splitlines(True);appn=scriptn=0;out=[]
    for line in lines:
        if line.startswith(b'$app_data_root$'):
            require(line.count(b'_appdata_ixray_\\')==1,'unexpected appdata alias')
            line=line.replace(b'_appdata_ixray_\\',app.encode()+b'\\');appn+=1
        elif line.startswith(b'$game_scripts$'):
            require(line.count(b'$game_data$')==1 and line.count(b'scripts\\')==1,'unexpected scripts alias')
            line=line.replace(b'$game_data$',b'$fs_root$').replace(b'scripts\\',scripts.encode()+b'\\');scriptn+=1
        out.append(line)
    require(appn==1 and scriptn==1,'ambiguous fsgame aliases')
    return b''.join(out)

HEAD=r"""-- OP22 isolated timer pending fixture @@TAG@@ @@MODE@@ (clone only).
local __op22_tp={ticks=0,armed=false,checked=false,done=false}
local __op22_tp_mode="@@MODE@@"
local __op22_tp_a="op22_tp_@@TAG@@_save"
local __op22_tp_b="op22_tp_@@TAG@@_later"
local __op22_tp_bcode="bind_actor.op22_timerprobe_later()"
local __op22_tp_ccode="bind_actor.op22_timerprobe_new()"
local __op22_tp_alias_signature=nil
local function __op22_tp_path(p)
    if type(p)~="string" then return "" end
    p=(p:gsub("\\","/")):lower():gsub("/+$","")
    while p:sub(1,2)=="./" do p=p:sub(3) end
    return p
end
local function __op22_tp_exact(path,relative,root)
    local p=__op22_tp_path(path)
    return p==relative or (root~="" and p==root.."/"..relative)
end
local function __op22_tp_guard()
    local fs=getFS()
    local names={"$fs_root$","$app_data_root$","$game_saves$","$game_scripts$"}
    for _,name in ipairs(names) do
        if not fs:path_exist(name) then
            __op22_tp.done=true
            SemiLog("OP22 TIMER ALIAS REFUSED missing alias "..name)
            return false
        end
    end
    local root=fs:update_path("$fs_root$","")
    local app=fs:update_path("$app_data_root$","")
    local saves=fs:update_path("$game_saves$","")
    local scripts=fs:update_path("$game_scripts$","")
    local normalized_root=__op22_tp_path(root)
    local ok=__op22_tp_exact(app,"@@APP@@",normalized_root)
        and __op22_tp_exact(saves,"@@APP@@/savedgames",normalized_root)
        and __op22_tp_exact(scripts,"@@SCRIPTS@@",normalized_root)
        and save_extension()==".scop"
    local detail=string.format("root=%q app=%q saves=%q scripts=%q",tostring(root),tostring(app),tostring(saves),tostring(scripts))
    if detail~=__op22_tp_alias_signature or not ok then
        __op22_tp_alias_signature=detail
        SemiLog("OP22 TIMER ALIAS "..(ok and "OK " or "REFUSED ")..detail)
    end
    if not ok then __op22_tp.done=true;return false end
    return true
end
local function __op22_tp_log(s)
    if not __op22_tp_guard() then return end
    local f=assert(io.open("@@APP@@/op22_timer_@@TAG@@_@@MODE@@.probe","a"))
    f:write(s.."\n");f:close()
end
local function __op22_tp_get()
    return keyvals("op22_timer_fixture_@@TAG@@")
end
local function __op22_tp_state()
    return assert(__op22_tp_get():get("state"),"fixture state missing")
end
local function __op22_tp_count(rows,name,code)
    local n=0
    for _,row in ipairs(rows or {}) do
        if row[1]==name and (code==nil or row[3]==code) then n=n+1 end
    end
    return n
end
local function __op22_tp_check_graph(s,op)
    assert(type(s)=="table" and s.tag=="@@TAG@@","wrong stored timer fixture")
    assert(s.a==1 and s.b==0 and s.c==0 and s.save_returned==nil,"snapshot is not inside first callback")
    assert(type(op)=="table","OP2 timer store missing")
    local pending=op.op22_pending_due_timers
    assert(type(pending)=="table","saved pending batch missing")
    assert(__op22_tp_count(pending,__op22_tp_a)==0,"current save callback still durable")
    assert(__op22_tp_count(pending,__op22_tp_b,__op22_tp_bcode)==1,"old due callback not exactly one durable row")
    assert(__op22_tp_count(op.timers,__op22_tp_b,__op22_tp_ccode)==1,"new same-name callback missing from durable normal list")
end
local function __op22_tp_read_native()
    local packed=get_marshalized_data()
    assert(type(packed)=="string" and string.byte(packed)==0x8e,"native Marshal bytes missing")
    local root=marshal.decode(packed);local seen=0
    for _,cell in pairs(root.chunks or {}) do
        local v=type(cell)=="table" and cell.pstor
        local m=type(v)=="table" and v.var_value
        local named=type(m)=="table" and m.op22_values
        local fixture=type(named)=="table" and named["op22_timer_fixture_@@TAG@@"]
        if fixture and fixture.state then
            __op22_tp_check_graph(fixture.state,named.OP2);seen=seen+1
        end
    end
    assert(seen==1,"native .scop Marshal data lacks exactly one timer fixture")
    return #packed
end
function op22_timerprobe_save()
    if not __op22_tp_guard() then return end
    assert(__op22_tp_mode=="create","first save callback repeated on reload")
    local s=__op22_tp_state();assert(s.a==0 and s.b==0 and s.c==0 and s.save_returned==nil)
    local pending=keyvals("OP2"):get("op22_pending_due_timers")
    assert(__op22_tp_count(pending,__op22_tp_a)==0 and __op22_tp_count(pending,__op22_tp_b,__op22_tp_bcode)==1,"pending old callback not durable before save")
    assert(not Timer:has(__op22_tp_b),"original hidden due batch visibility changed")
    -- Same-name new timer explicitly scheduled during current callback, must
    -- remain separate from the already-snapshotted old callback.
    Timer:start_game_ms(__op22_tp_b,-50,__op22_tp_ccode)
    assert(Timer:has(__op22_tp_b))
    s.a=1
    assert(not getFS():exist("$game_saves$","@@SAVE@@.scop"),"fixture output exists")
    __op22_tp_log("SAVE_CALLBACK_ENTER old due pending=1 new same-name normal=1")
    get_console():execute("save @@SAVE@@")
    assert(getFS():exist("$game_saves$","@@SAVE@@.scop"),"save did not publish synchronously inside callback")
    __op22_tp_log("SYNC_SAVE_RETURN native Marshal bytes="..__op22_tp_read_native())
    -- This marker is intentionally written AFTER save; it MUST be absent on reload.
    s.save_returned=true
end
function op22_timerprobe_later()
    if not __op22_tp_guard() then return end
    local s=__op22_tp_state();assert(s.a==1 and s.b==0 and s.c==0,"old due callback repeated/out of order")
    if __op22_tp_mode=="create" then assert(s.save_returned==true,"save not complete before old callback")
    else assert(s.save_returned==nil and __op22_tp.checked,"not the save from inside callback") end
    assert(__op22_tp_count(keyvals("OP2"):get("op22_pending_due_timers"),__op22_tp_b)==0,"old callback not popped before invocation")
    assert(__op22_tp_count(Timer:dump_timers(),__op22_tp_b,__op22_tp_ccode)==1,"new same-name record was lost or ran too soon")
    s.b=1
    __op22_tp_log("OLD_DUE_EXECUTED exactly once mode="..__op22_tp_mode)
end
function op22_timerprobe_new()
    if not __op22_tp_guard() then return end
    local s=__op22_tp_state();assert(s.a==1 and s.b==1 and s.c==0 and __op22_tp.old_completed,"new callback ran before previous update completed")
    s.c=1
    __op22_tp_log("NEW_SAME_NAME_EXECUTED next update mode="..__op22_tp_mode)
end
local function __op22_tp_before()
    if __op22_tp.done then return end
    __op22_tp.ticks=__op22_tp.ticks+1
    if __op22_tp_mode=="create" then
        if __op22_tp.armed or __op22_tp.ticks<4 then return end
        if not game_is_running() or level.main_input_receiver() or has_info("save_prohibited") or Timer:has("no_save") then
            if __op22_tp.ticks==200 then __op22_tp_log("INCONCLUSIVE normal save gate blocked fixture") end
            return
        end
        if not __op22_tp_guard() then return end
        assert(not Timer:has(__op22_tp_a) and not Timer:has(__op22_tp_b),"fixture timer name collision")
        local k=__op22_tp_get();assert(k:get("state")==nil,"fixture state already exists")
        k:set("state",{tag="@@TAG@@",a=0,b=0,c=0})
        -- Actual Timer API, already overdue; A strictly earlier than B even with
        -- subsecond time rounding. No other timer or quest flag touched.
        Timer:start_game_ms(__op22_tp_a,-4000,"bind_actor.op22_timerprobe_save()")
        Timer:start_game_ms(__op22_tp_b,-2000,__op22_tp_bcode)
        __op22_tp.armed=true;__op22_tp_log("ARMED two actual overdue fixture timers")
    elseif not __op22_tp.checked then
        if not __op22_tp_guard() then return end
        local s=__op22_tp_state()
        __op22_tp_check_graph(s,{timers=Timer:dump_timers(),op22_pending_due_timers=keyvals("OP2"):get("op22_pending_due_timers")})
        __op22_tp_log("RELOAD_PRECHECK pending old + normal new and before-return state verified; native bytes="..__op22_tp_read_native())
        __op22_tp.checked=true
    end
end
local function __op22_tp_after()
    if __op22_tp.done or (__op22_tp_mode=="create" and not __op22_tp.armed) or (__op22_tp_mode=="verify" and not __op22_tp.checked) then return end
    local s=__op22_tp_state()
    if s.b==1 and s.c==0 then
        __op22_tp.old_completed=true
    elseif s.c==1 then
        assert(s.a==1 and s.b==1 and __op22_tp_count(Timer:dump_timers(),__op22_tp_b)==0)
        assert(__op22_tp_count(keyvals("OP2"):get("op22_pending_due_timers"),__op22_tp_b)==0)
        __op22_tp.done=true
        __op22_tp_log("PASS @@MODE@@ old due then new same-name next update, no duplicate fixture records")
    end
end
"""
def edit(b,tag,app,scripts,mode,save):
    # Both variants are compiled and run only in newly cloned alias trees.
    nl=b'\r\n' if b'\r\n' in b else b'\n'
    anchor=b'function actor_binder:update250(delta)'+nl+b'\tTimer:update()'+nl+b'end'
    if b.count(anchor)!=1:
        nl=b'\n';anchor=b'function actor_binder:update250(delta)'+nl+b'\tTimer:update()'+nl+b'end'
    require(b.count(anchor)==1 and b'__op22_tp_before' not in b,'actor timer update anchor changed')
    head=HEAD
    for k,v in [('TAG',tag),('APP',app),('SCRIPTS',scripts),('MODE',mode),('SAVE',save)]:head=head.replace('@@'+k+'@@',v)
    require('@@' not in head,'unexpanded probe token')
    body=anchor.replace(b'\tTimer:update()',b'\t__op22_tp_before()'+nl+b'\tTimer:update()'+nl+b'\t__op22_tp_after()')
    return head.encode('ascii').replace(b'\n',nl)+b.replace(anchor,body,1)
def put_new(path,data):
    with path.open('xb') as f:f.write(data)
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--game-root',type=Path,required=True);p.add_argument('--tag',required=True)
    p.add_argument('--lua-dll',type=Path,required=True);p.add_argument('--actor-sha',default=KNOWN_ACTOR,help='verified pristine actor SHA, default known exact Wave8 timed postimage')
    p.add_argument('--baseline-file',type=Path,help='verified pristine binder backup, dry-run only')
    p.add_argument('--seed-settings',action='store_true',help='optional copy of settings only (never saves)')
    g=p.add_mutually_exclusive_group(required=True);g.add_argument('--dry-run',action='store_true');g.add_argument('--prepare',action='store_true');g.add_argument('--check-create',action='store_true');g.add_argument('--check-verify',action='store_true')
    a=p.parse_args()
    require(re.fullmatch(r'[a-z0-9_]{1,24}',a.tag),'unique safe lowercase ASCII tag required')
    require(re.fullmatch(r'[a-fA-F0-9]{64}',a.actor_sha),'invalid pristine actor SHA')
    dev=a.game_root.resolve(strict=True);require(dev.name.casefold().endswith(' dev'),'DEV only')
    tag=a.tag;appname='_appdata_ixray_timer_fixture_'+tag;app=target(dev,appname)
    save='op22_timer_pending_'+tag;save_dir=(app/'savedgames').resolve();require(save_dir.is_relative_to(app),'fixture save dir unsafe')
    outsave=(save_dir/(save+'.scop')).resolve();require(outsave.parent==save_dir,'unsafe fixture save path')
    manifest=app/'op22_timer_fixture_manifest.json';proof=app/'op22_timer_fixture_create_proof.json'
    modes=('create','verify')
    script_names={mode:'_op22_timer_scripts_'+tag+'_'+mode for mode in modes}
    cfg_names={mode:'fsgame_timer_'+tag+'_'+mode+'.ltx' for mode in modes}
    scripts={mode:target(dev,script_names[mode]) for mode in modes}
    configs={mode:target(dev,cfg_names[mode]) for mode in modes}
    if a.check_create or a.check_verify:
        require(manifest.is_file(),'fixture not prepared')
        m=json.loads(manifest.read_text(encoding='ascii'));require(m['tag']==tag and m['save_name']==save,'wrong fixture manifest')
        require(outsave.is_file() and outsave.stat().st_size>12,'fixture save missing')
        b=outsave.read_bytes();magic,version,size=struct.unpack_from('<III',b)
        require(magic==0xffffffff and version==6 and size>0,'not a valid fresh native IX save header')
        sha_now=sha(b);createlog=app/f'op22_timer_{tag}_create.probe'
        def once(log,marker):require(log.count(marker)==1,'missing or repeated marker '+marker)
        log=createlog.read_text(encoding='ascii');once(log,'ARMED two actual overdue fixture timers');once(log,'SAVE_CALLBACK_ENTER');once(log,'SYNC_SAVE_RETURN');once(log,'OLD_DUE_EXECUTED exactly once mode=create');once(log,'NEW_SAME_NAME_EXECUTED next update mode=create');once(log,'PASS create')
        require(log.index('SAVE_CALLBACK_ENTER')<log.index('SYNC_SAVE_RETURN')<log.index('OLD_DUE_EXECUTED')<log.index('NEW_SAME_NAME_EXECUTED'),'create order invalid')
        if a.check_create:
            put_new(proof,json.dumps({'save':save,'sha256':sha_now,'version':version,'decoded_size':size,'create_log_sha256':hashfile(createlog)},indent=2).encode('ascii'))
            print('PASS create and exact source SHA '+sha_now);return
        require(proof.is_file(),'run --check-create before reload')
        old=json.loads(proof.read_text(encoding='ascii'));require(old['save']==save and old['sha256']==sha_now and old['create_log_sha256']==hashfile(createlog),'source save or create evidence changed during verify')
        verifylog=app/f'op22_timer_{tag}_verify.probe';log=verifylog.read_text(encoding='ascii')
        once(log,'RELOAD_PRECHECK');once(log,'OLD_DUE_EXECUTED exactly once mode=verify');once(log,'NEW_SAME_NAME_EXECUTED next update mode=verify');once(log,'PASS verify')
        require('SAVE_CALLBACK_ENTER' not in log and log.index('RELOAD_PRECHECK')<log.index('OLD_DUE_EXECUTED')<log.index('NEW_SAME_NAME_EXECUTED'),'actual reload order/repeated save invalid')
        print('PASS actual reload exact order, unique source unchanged SHA '+sha_now+'; verify log SHA '+hashfile(verifylog));return
    src=(dev/'gamedata/scripts').resolve(strict=True);require(src.is_relative_to(dev),'unsafe source scripts')
    actor=src/'binders/bind_actor.script';timer=src/'timers.script';cfg=(dev/'fsgame.ltx').resolve(strict=True)
    raw_actor=(a.baseline_file.resolve(strict=True) if a.baseline_file else actor).read_bytes();raw_timer=timer.read_bytes();raw_cfg=cfg.read_bytes()
    require(sha(raw_actor)==a.actor_sha.lower(),'actor does not match verified pristine SHA (other probe or source changed)')
    meta=json.loads((ROOT/'TIMER_PENDING.json').read_text(encoding='utf-8'));patch=(ROOT/meta['patch']).read_bytes()
    require(sha(patch)==meta['patch_sha256'],'candidate patch hash mismatch')
    if sha(raw_timer)==meta['before_sha256']:candidate=replay(raw_timer,patch)
    else:candidate=raw_timer
    require(sha(candidate)==meta['after_sha256'],'timers do not match exact pre/postimage candidate')
    dll=a.lua_dll.resolve(strict=True);compile_only(candidate,dll)
    binders={mode:edit(raw_actor,tag,appname,script_names[mode],mode,save) for mode in modes}
    configbytes={mode:cfg_bytes(raw_cfg,appname,script_names[mode]) for mode in modes}
    for b in binders.values():compile_only(b,dll)
    require(all(not path.exists() for path in [app,*scripts.values(),*configs.values()]),'fixture paths already exist; use new tag')
    if a.dry_run:
        print('PASS dry-run actor/timer compile exact source and both isolated fsgame rewrites; no writes')
        print('timers candidate '+sha(candidate)+' Actor '+sha(raw_actor));return
    no_engine();require_plain_tree(src);source_other=tree_hash(src,('binders/bind_actor.script','timers.script'))
    app.mkdir();save_dir.mkdir()
    for sub in ('logs','screenshots','settings'): (app/sub).mkdir()
    if a.seed_settings:
        base=(dev/'_appdata_ixray_').resolve(strict=True);require(base.is_relative_to(dev),'unsafe settings source')
        for name in ('user.ltx','ixr_options.ixr','ixr_options.ltx'):
            s=base/name
            if s.is_file():
                require(s.resolve().is_relative_to(base),'unsafe settings link')
                shutil.copy2(s,app/name)
        if (base/'settings').is_dir():
            for s in (base/'settings').glob('*.ltx'):
                require(s.resolve().is_relative_to(base/'settings'),'unsafe settings path')
                shutil.copy2(s,app/'settings'/s.name)
    for mode in modes:
        clone_with_candidate(src,scripts[mode],binders[mode],candidate)
        put_new(configs[mode],configbytes[mode])
    require(actor.read_bytes()==raw_actor and timer.read_bytes()==raw_timer and cfg.read_bytes()==raw_cfg and source_other==tree_hash(src,('binders/bind_actor.script','timers.script')),'live source changed while preparing (no live writes done)')
    data={'tag':tag,'save_name':save,'actor_source_sha':sha(raw_actor),'timer_source_sha':sha(raw_timer),'timer_candidate_sha':sha(candidate),'fsgame_source_sha':sha(raw_cfg),'cloned_other_files_sha':source_other,'modes':{mode:{'config':cfg_names[mode],'scripts':script_names[mode],'config_sha':sha(configbytes[mode]),'actor_sha':sha(binders[mode])} for mode in modes}}
    put_new(manifest,json.dumps(data,indent=2,ensure_ascii=True).encode('ascii'))
    print(json.dumps(data,indent=2))
    print('No live files modified. Launch from DEV cwd, create config: '+cfg_names['create']+' verify config: '+cfg_names['verify'])
if __name__=='__main__':main()