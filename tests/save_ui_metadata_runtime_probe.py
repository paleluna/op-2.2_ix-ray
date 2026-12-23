#!/usr/bin/env python3
"""DEV only: existing old metadata unknown, normal new save true, reload+resave true.
Uses a newly created bread marker in an isolated test world to prove actual reload.
Never writes or deletes the old/new input save. No game launched by this helper.
"""
from pathlib import Path
import argparse,ctypes,hashlib,json,os,re,tempfile

def require(ok,msg):
    if not ok:raise ValueError(msg)

def sha(b): return hashlib.sha256(b).hexdigest()

def atomic(p,b):
    with tempfile.NamedTemporaryFile(dir=p.parent,prefix='op22-saveui-',suffix='.tmp',delete=False) as f:t=Path(f.name);f.write(b)
    try:os.replace(t,p)
    finally:
        if t.exists():t.unlink()

def repo_root():
    for p in Path(__file__).resolve().parents:
        if p.name=='op-2.2_ix-ray' and (p/'tests').is_dir() and (p/'.local').is_dir():return p
    raise ValueError('Run from staged or repo tests')

def compile_only(data,dll):
    lua=ctypes.CDLL(str(dll));lua.luaL_newstate.restype=ctypes.c_void_p
    lua.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];lua.luaL_loadbuffer.restype=ctypes.c_int
    lua.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.POINTER(ctypes.c_size_t)];lua.lua_tolstring.restype=ctypes.c_char_p
    lua.lua_close.argtypes=[ctypes.c_void_p];lua.lua_close.restype=None
    state=lua.luaL_newstate();require(state,'Cannot create Lua compiler state')
    try:
        result=lua.luaL_loadbuffer(state,data,len(data),b'@save_ui_metadata_probe');require(result==0,f'Lua syntax: {lua.lua_tolstring(state,-1,None)!r}' if result else '')
    finally:lua.lua_close(state)

HEAD=r"""local __op22_saveui_count=0
local __op22_saveui_state=0
local function __op22_saveui_mark(s)
    local f=assert(io.open("@@LOG@@","a"));f:write(s.."\n");f:close()
end
local function __op22_saveui_check(fname,expected)
    assert(save_extension()==".scop","engine save extension mismatch")
    assert(valid_saved_game(fname),"engine rejects test save "..fname)
    local sg=CSavedGameWrapper(fname)
    assert(sg:dev_mode()==expected,"save developer metadata mismatch for "..fname)
    local time=sg:game_time():get_table();assert(time.year and time.month and time.day,"save time metadata missing")
    assert(type(sg:actor_health())=="number","save health metadata missing")
    assert(type(sg:level_name())=="string" and #sg:level_name()>0,"save level metadata missing")
    local ui_text=ui_load_dialog.file_data(fname)
    assert(db.dev_mode==expected,"UI save developer metadata mismatch for "..fname)
    local label=expected==nil and "ui_save_dev_mode_unknown" or "ui_save_dev_mode"
    assert(string.find(ui_text,translate(label),1,true),"UI mode label missing for "..fname)
end
"""
CREATE=r"""
    __op22_saveui_count=__op22_saveui_count+1
    if __op22_saveui_count==300 then
        __op22_saveui_check("@@OLD@@",nil)
        __op22_saveui_mark("old actual .scop without metadata: wrapper nil and UI unknown verified")
        local a=db.actor;local sim=alife()
        local obj=assert(sim:create("bread",a:position(),a:level_vertex_id(),a:game_vertex_id(),a:id()))
        obj:set_ini_lua_string("[op22_saveui_probe]\nmarker=@@TAG@@\n")
        assert(obj:spawn_ini():r_string("op22_saveui_probe","marker")=="@@TAG@@")
        __op22_saveui_state=1
        __op22_saveui_mark("save request name=@@NEW@@ marker id="..obj.id)
        get_console():execute("save @@NEW@@")
    elseif __op22_saveui_state==1 and getFS():exist("$game_saves$","@@NEW@@"..save_extension()) then
        __op22_saveui_check("@@NEW@@",true)
        __op22_saveui_state=2
        __op22_saveui_mark("new DEV actual save metadata true and UI warning verified")
    end
    if __op22_saveui_count==10000 then assert(__op22_saveui_state==2,"save UI create test timed out") end
"""
RELOAD=r"""
    __op22_saveui_count=__op22_saveui_count+1
    if __op22_saveui_count==300 then
        local obj=assert(alife():object(@@ID@@),"saved world marker entity missing")
        assert(obj:spawn_ini():r_string("op22_saveui_probe","marker")=="@@TAG@@","not the actual marked saved world")
        __op22_saveui_check("@@OLD@@",nil)
        __op22_saveui_check("@@NEW@@",true)
        __op22_saveui_state=1
        __op22_saveui_mark("actual reload marker id=@@ID@@ verified; old nil and loaded save true")
        get_console():execute("save @@RESAVE@@")
    elseif __op22_saveui_state==1 and getFS():exist("$game_saves$","@@RESAVE@@"..save_extension()) then
        __op22_saveui_check("@@RESAVE@@",true)
        __op22_saveui_state=2
        __op22_saveui_mark("true persists after real reload and resave (DEV environment remains positive)")
    end
    if __op22_saveui_count==10000 then assert(__op22_saveui_state==2,"save UI reload test timed out") end
"""

def edit(cur,mode,log,old,new,resave,tag,oid):
    nl=b'\r\n' if b'\r\n' in cur else b'\n';anchor=b'\tamk.oau_watchdog = 0'+nl+b'\tamk.oau_reason=""'+nl+b'end'
    require(cur.count(anchor)==1 and b'__op22_saveui_count' not in cur,'Restore any other probe before applying')
    def fmt(s):
        for k,v in (('LOG',log),('OLD',old),('NEW',new),('RESAVE',resave or ''),('TAG',tag),('ID',str(oid))):s=s.replace('@@'+k+'@@',v)
        return s.encode('ascii').replace(b'\n',nl)
    return fmt(HEAD)+cur.replace(anchor,anchor[:-3]+fmt(CREATE if mode=='create' else RELOAD)+b'end',1)

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',required=True,type=Path);p.add_argument('--mode',choices=('create','reload'),required=True);p.add_argument('--tag',required=True);p.add_argument('--old-save',required=True);p.add_argument('--save',required=True);p.add_argument('--resave');g=p.add_mutually_exclusive_group(required=True);g.add_argument('--apply',action='store_true');g.add_argument('--restore',action='store_true');g.add_argument('--dry-run',action='store_true');a=p.parse_args()
    dev=a.game_root.resolve(strict=True);require(dev.name.casefold().endswith(' dev'),'DEV only')
    require(re.fullmatch(r'[A-Za-z0-9_-]{1,60}',a.tag),'unsafe tag')
    names=[a.old_save,a.save]+([a.resave] if a.resave else []);require(len(names)==len(set(names)) and all(re.fullmatch(r'op22_[A-Za-z0-9_-]{1,70}',n) for n in names),'distinct unique op22_ save names required')
    require(a.mode!='reload' or a.resave,'reload requires distinct --resave')
    app=(dev/'_appdata_ixray_').resolve(strict=True);save_dir=(app/'savedgames').resolve(strict=True);require(app.is_relative_to(dev) and save_dir.is_relative_to(app),'unsafe save path')
    path=(dev/'gamedata/scripts/binders/bind_actor.script').resolve(strict=True);require(path.is_relative_to(dev/'gamedata'),'unsafe actor binder')
    inputs=[save_dir/(a.old_save+'.scop')]+([save_dir/(a.save+'.scop')] if a.mode=='reload' else [])
    for item in inputs:require(item.resolve().is_relative_to(save_dir),'unsafe input save')
    output=save_dir/((a.save if a.mode=='create' else a.resave)+'.scop');require(output.resolve().is_relative_to(save_dir),'unsafe output save')
    base=(repo_root()/'.local/save-ui-metadata-probe'/a.tag/a.mode).resolve();old=base/'bind_actor.script';meta=base/'hashes.json';cur=path.read_bytes()
    if a.restore:
        m=json.loads(meta.read_text(encoding='utf-8'));orig=old.read_bytes();require(m['path']==str(path),'wrong backup path');require(sha(orig)==m['before'] and sha(cur) in (m['before'],m['after']),'hash mismatch, refuse overwrite')
        if cur!=orig:atomic(path,orig)
        require(path.read_bytes()==orig,'restore failed')
        for f,digest in m['protected_saves'].items():require(sha(Path(f).read_bytes())==digest,'input save changed: '+f)
        print('restored actor binder and verified protected input saves');return
    logfile=f'_appdata_ixray_/op22_saveui_{a.tag}_{a.mode}.probe';require(not (dev/logfile).exists() and not output.exists(),'existing log/output: use new tags')
    oid=1;protected={}
    if not a.dry_run:
        for item in inputs:require(item.is_file() and item.stat().st_size>12,'missing test input save');protected[str(item)]=sha(item.read_bytes())
        if a.mode=='reload':
            previous=(app/f'op22_saveui_{a.tag}_create.probe').read_text(encoding='utf-8');ids=re.findall(r'^save request name='+re.escape(a.save)+r' marker id=(\d+)$',previous,re.M)
            require(len(ids)==1 and 'new DEV actual save metadata true and UI warning verified' in previous,'create marker/proof missing');oid=int(ids[0]);require(0<=oid<65535,'invalid object id')
    data=edit(cur,a.mode,logfile,a.old_save,a.save,a.resave,a.tag,oid);compile_only(data,dev/'bin/xrLua.dll')
    if a.dry_run:print('Lua syntax-only pass; no changes');return
    require(not old.exists() and not meta.exists(),'existing backup; use unique tag');base.mkdir(parents=True,exist_ok=True);old.write_bytes(cur);meta.write_text(json.dumps({'path':str(path),'before':sha(cur),'after':sha(data),'protected_saves':protected},indent=2)+'\n',encoding='utf-8');atomic(path,data);require(path.read_bytes()==data,'apply failed');print('temporary save UI probe installed; protected save SHA recorded')
if __name__=='__main__':main()
