#!/usr/bin/env python3
'''Explicit DEV-only isolated appdata native archive probe. Does not launch game.
Prepare temporary fsgame alias and actor binder, create two fresh unique source
saves via actual engine when root runs specified launch command; archive with
Unicode name, collision suffix, idempotent retry, immediate FS index. Verify
bytes and source preservation read-only afterwards. Restore binder only.
No original _autosave.scop or existing saves are read, copied or deleted.
'''
from pathlib import Path
import argparse,ctypes,hashlib,json,os,re,struct,tempfile

def require(ok,msg):
    if not ok:raise ValueError(msg)

def sha(data):return hashlib.sha256(data).hexdigest()

def file_sha(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''):h.update(chunk)
    return h.hexdigest()

def atomic(path,data):
    with tempfile.NamedTemporaryFile(dir=path.parent,prefix='op22-archive-probe-',suffix='.tmp',delete=False) as f:t=Path(f.name);f.write(data)
    try:os.replace(t,path)
    finally:
        if t.exists():t.unlink()

def repo_root():
    for p in Path(__file__).resolve().parents:
        if p.name=='op-2.2_ix-ray' and (p/'tests').is_dir() and (p/'.local').is_dir():return p
    raise ValueError('Run from staged or repo tests')

def compile_only(script,dll):
    lua=ctypes.CDLL(str(dll));lua.luaL_newstate.restype=ctypes.c_void_p
    lua.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];lua.luaL_loadbuffer.restype=ctypes.c_int
    lua.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.POINTER(ctypes.c_size_t)];lua.lua_tolstring.restype=ctypes.c_char_p
    lua.lua_close.argtypes=[ctypes.c_void_p];lua.lua_close.restype=None
    state=lua.luaL_newstate();require(state,'Lua state allocation failed')
    try:
        result=lua.luaL_loadbuffer(state,script,len(script),b'@autosave_archive_probe');require(result==0,f'Lua syntax: {lua.lua_tolstring(state,-1,None)!r}' if result else '')
    finally:lua.lua_close(state)

HEAD=r'''local __op22_arch_count=0
local __op22_arch_state=0
local __op22_arch_marker=nil
local __op22_arch_prefix="@@PREFIX@@"
local __op22_arch_a=__op22_arch_prefix.."a"
local __op22_arch_b=__op22_arch_prefix.."b"
local __op22_arch_base=__op22_arch_prefix.."архив"
local function __op22_arch_log(s)
    local f=assert(io.open("@@LOG@@","a"));f:write(s.."\n");f:close()
end
local function __op22_arch_hex(s)
    return (s:gsub(".",function(c)return string.format("%02x",string.byte(c))end))
end
local function __op22_arch_alias_guard()
    local f=getFS()
    local app=f:update_path("$app_data_root$",""):gsub("\\","/"):lower()
    local saves=f:update_path("$game_saves$",""):gsub("\\","/"):lower()
    local app_suffix="@@APP@@/";local save_suffix="@@APP@@/savedgames/"
    assert(app:sub(-#app_suffix)==app_suffix and saves:sub(-#save_suffix)==save_suffix,"isolated test appdata alias not active; refuse any fixture save/archive")
end
__op22_arch_alias_guard()
__op22_arch_log("isolated alias verified before actor update")
local function __op22_arch_index(expected)
    local fs=getFS();local ext=save_extension()
    -- Non-ex listing: no forced rescan like file_list_open_ex. Tests current cache.
    local list=assert(fs:file_list_open("$game_saves$",bit_or(FS.FS_ListFiles,FS.FS_RootOnly)))
    local found={}
    for i=0,list:Size()-1 do
        local n=list:GetAt(i)
        if n:sub(1,#__op22_arch_prefix)==__op22_arch_prefix and n:sub(-#ext)==ext and n~=__op22_arch_a..ext and n~=__op22_arch_b..ext then
            found[#found+1]=n
        end
    end
    list:Free()
    assert(#found==expected,"unexpected archive count in existing FS index: "..#found)
    for _,n in ipairs(found) do
        assert(fs:exist("$game_saves$",n),"published indexed file missing by exact indexed name")
        local base=n:sub(1,-#ext-1)
        assert(valid_saved_game(base),"published archive not accepted by current header check")
        local size=fs:file_length(fs:update_path("$game_saves$",n));assert(size>12,"indexed archive size invalid")
        __op22_arch_log("archive indexed name_hex="..__op22_arch_hex(n).." size="..size)
    end
    assert(fs:exist("$game_saves$",__op22_arch_a..ext) and fs:exist("$game_saves$",__op22_arch_b..ext),"fixture source removed from FS index")
    __op22_arch_log("current index archive count="..#found.." source A/B both present")
end
'''
BODY=r'''
    __op22_arch_count=__op22_arch_count+1
    if __op22_arch_count==1 or __op22_arch_count==20 or __op22_arch_count==100 or __op22_arch_count==500 then
        __op22_arch_log("actor completed updates="..__op22_arch_count.." state="..__op22_arch_state)
    end
    if __op22_arch_state==0 and __op22_arch_count>=100 then
        __op22_arch_alias_guard()
        local fs=getFS();assert(save_extension()==".scop" and type(fs.op22_archive_autosave)=="function","native archive API unavailable")
        assert(not fs:exist("$game_saves$",__op22_arch_a..".scop") and not fs:exist("$game_saves$",__op22_arch_b..".scop"),"fixture name already exists")
        local actor=db.actor;local sim=alife()
        local item=assert(sim:create("bread",actor:position(),actor:level_vertex_id(),actor:game_vertex_id(),actor:id()))
        __op22_arch_marker=item.id
        item:set_ini_lua_string("[op22_archive_probe]\nvariant=a\n")
        assert(item:spawn_ini():r_string("op22_archive_probe","variant")=="a")
        __op22_arch_state=1
        __op22_arch_log("normal fixture source A save requested")
        get_console():execute("save "..__op22_arch_a)
    elseif __op22_arch_state==1 and getFS():exist("$game_saves$",__op22_arch_a..".scop") then
        assert(valid_saved_game(__op22_arch_a))
        local item=assert(alife():object(__op22_arch_marker))
        item:set_ini_lua_string("[op22_archive_probe]\nvariant=b\n")
        assert(item:spawn_ini():r_string("op22_archive_probe","variant")=="b")
        __op22_arch_state=2
        __op22_arch_log("normal fixture source B save requested")
        get_console():execute("save "..__op22_arch_b)
    elseif __op22_arch_state==2 and getFS():exist("$game_saves$",__op22_arch_b..".scop") then
        __op22_arch_alias_guard()
        assert(valid_saved_game(__op22_arch_b))
        __op22_arch_index(0)
        local fs=getFS();local ext=save_extension()
        -- Unique source names, never the real _autosave.scop.
        local a=fs:op22_archive_autosave(__op22_arch_a..ext,__op22_arch_base,ext)
        assert(a==__op22_arch_base..ext,"native first archive returned surprising name")
        __op22_arch_log("native A published return_hex="..__op22_arch_hex(a))
        __op22_arch_index(1)
        local b=fs:op22_archive_autosave(__op22_arch_b..ext,__op22_arch_base,ext)
        assert(b==__op22_arch_base.." (2)"..ext,"different source must not overwrite existing archive")
        __op22_arch_log("native B collision suffix returned_hex="..__op22_arch_hex(b))
        __op22_arch_index(2)
        local again=fs:op22_archive_autosave(__op22_arch_b..ext,__op22_arch_base,ext)
        assert(again==b,"byte-identical archive not reused")
        __op22_arch_index(2)
        __op22_arch_state=3
        __op22_arch_log("PASS native archive, immediate index, collision and identical retry; external byte hashes pending")
    end
    if __op22_arch_count==10000 then assert(__op22_arch_state==3,"archive probe timed out") end
'''

def edit(original,tag,alias,log):
    nl=b'\r\n' if b'\r\n' in original else b'\n'
    anchor=b'\tamk.oau_watchdog = 0'+nl+b'\tamk.oau_reason=""'+nl+b'end'
    require(original.count(anchor)==1 and b'__op22_arch_count' not in original and b'__op22_p_count' not in original,'restore other actor probes before preparing')
    def fmt(s):return s.replace('@@PREFIX@@','op22_archprobe_'+tag+'_').replace('@@APP@@',alias).replace('@@LOG@@',log).encode('utf-8').replace(b'\n',nl)
    return fmt(HEAD)+original.replace(anchor,anchor[:-3]+fmt(BODY)+b'end',1)

def config_bytes(original,alias):
    needle=b'_appdata_ixray_\\';require(original.count(needle)==1,'unexpected fsgame appdata preimage')
    require(re.search(rb'^\$app_data_root\$\s*=.*_appdata_ixray_\\[\r]?$',original,re.M),'unexpected alias line')
    return original.replace(needle,(alias+'\\').encode('ascii'),1)

def seed_settings(dev,app):
    normal=(dev/'_appdata_ixray_').resolve(strict=True);require(normal.is_relative_to(dev),'unsafe config source')
    for name in ('user.ltx','ixr_options.ixr'):
        src=normal/name
        if src.is_file():
            require(src.resolve().is_relative_to(normal) and not src.is_symlink(),'unsafe config input')
            (app/name).write_bytes(src.read_bytes())
    settings=normal/'settings'
    if settings.is_dir():
        for src in settings.glob('*.ltx'):
            require(src.is_file() and src.resolve().is_relative_to(settings.resolve()) and not src.is_symlink(),'unsafe settings input')
            (app/'settings'/src.name).write_bytes(src.read_bytes())

def verify(app,tag):
    root=(app/'savedgames').resolve(strict=True);require(root.is_relative_to(app),'unsafe isolated save directory')
    prefix='op22_archprobe_'+tag+'_';names=[prefix+'a.scop',prefix+'b.scop',prefix+'архив.scop',prefix+'архив (2).scop']
    matches=[p for p in root.iterdir() if p.name.casefold().startswith(prefix)]
    require({p.name.casefold() for p in matches}=={n.casefold() for n in names},'missing or unexpected fixture files/temps: '+str([p.name for p in matches]))
    result={}
    for name in names:
        p=next(x for x in matches if x.name.casefold()==name.casefold());require(p.resolve().is_relative_to(root) and p.is_file(),'unsafe fixture path')
        with p.open('rb') as f:header=f.read(12)
        require(len(header)==12 and p.stat().st_size>12,'truncated fixture')
        magic,version,size=struct.unpack('<III',header);require(magic==0xffffffff and version==6 and size>0,'not current IX header')
        result[name]={'sha256':file_sha(p),'bytes':p.stat().st_size,'header_version':version,'decoded_size':size}
    require(result[names[0]]==result[names[2]],'archive A differs from source A');require(result[names[1]]==result[names[3]],'archive B differs from source B');require(result[names[0]]['sha256']!=result[names[1]]['sha256'],'source A/B not distinct')
    logfile=app/f'op22_archive_{tag}.probe';log=logfile.read_text(encoding='ascii');require('PASS native archive, immediate index, collision and identical retry; external byte hashes pending' in log,'runtime proof marker missing');require(log.count('current index archive count=2 source A/B both present')>=2,'index collision/retry markers missing')
    print(json.dumps({'status':'PASS native archive runtime + read-only hashes','isolated_appdata':app.name,'fixtures':result,'source_a_and_b_retained':True,'exact_pairs_distinct':True,'unexpected_fixture_count':0,'probe_log_sha256':file_sha(logfile)},indent=2,ensure_ascii=True))

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',required=True,type=Path);p.add_argument('--tag',required=True);p.add_argument('--lua-dll',required=True,type=Path);p.add_argument('--seed-settings',action='store_true',help='copy only current user.ltx, ixr_options and settings/*.ltx; never existing saves');g=p.add_mutually_exclusive_group(required=True);g.add_argument('--prepare',action='store_true');g.add_argument('--restore',action='store_true');g.add_argument('--dry-run',action='store_true');g.add_argument('--verify',action='store_true');a=p.parse_args()
    dev=a.game_root.resolve(strict=True);require(dev.name.casefold().endswith(' dev') and re.fullmatch(r'[a-z0-9_-]{1,30}',a.tag),'DEV and safe lowercase tag required')
    alias='_appdata_ixray_archive_'+a.tag;app=(dev/alias).resolve();cfg=(dev/('fsgame_archive_'+a.tag+'.ltx')).resolve();require(app.is_relative_to(dev) and cfg.is_relative_to(dev),'unsafe isolated paths')
    if a.verify:verify(app,a.tag);return
    actor=(dev/'gamedata/scripts/binders/bind_actor.script').resolve(strict=True);require(actor.is_relative_to(dev/'gamedata'),'unsafe actor binder')
    backup=repo_root()/'.local/autosave-archive-runtime-probe'/a.tag;old=backup/'bind_actor.script';meta=backup/'hashes.json';cur=actor.read_bytes()
    if a.restore:
        m=json.loads(meta.read_text(encoding='utf-8'));orig=old.read_bytes();require(m['path']==str(actor) and sha(orig)==m['before'] and sha(cur) in (m['before'],m['after']),'hash mismatch, refuse overwrite')
        if cur!=orig:atomic(actor,orig)
        require(actor.read_bytes()==orig,'restore failed');print('actor binder restored; isolated appdata/config and all saves retained');return
    require(not app.exists() and not cfg.exists() and not old.exists() and not meta.exists(),'use unique isolated tag; refuse overwrite')
    current_cfg=(dev/'fsgame.ltx').read_bytes();cfg_data=config_bytes(current_cfg,alias)
    log=f'{alias}/op22_archive_{a.tag}.probe';script=edit(cur,a.tag,alias,log);compile_only(script,a.lua_dll.resolve(strict=True))
    if a.dry_run:
        print('Lua compile-only and isolated fsgame mutation checked; no files written');return
    # Create only the explicitly new isolated directory/config. No existing save paths accessed.
    app.mkdir(exist_ok=False)
    for d in ('savedgames','logs','settings','screenshots'):(app/d).mkdir()
    if a.seed_settings:seed_settings(dev,app)
    with cfg.open('xb') as f:f.write(cfg_data)
    require((dev/'fsgame.ltx').read_bytes()==current_cfg,'main fsgame changed unexpectedly')
    backup.mkdir(parents=True,exist_ok=True);old.write_bytes(cur);meta.write_text(json.dumps({'path':str(actor),'before':sha(cur),'after':sha(script),'fsgame_before_sha256':sha(current_cfg),'isolated_cfg_sha256':sha(cfg_data),'alias':alias},indent=2)+'\n',encoding='utf-8');atomic(actor,script);require(actor.read_bytes()==script,'apply failed')
    print('Prepared isolated probe. LAUNCH FROM DEV with exact argument: -fsltx '+cfg.name+' -silent_error_mode -start server(all/single/alife/new) client(localhost)');print('Do not omit -fsltx; then --verify and --restore. No game launched by this helper.')
if __name__=='__main__':main()
