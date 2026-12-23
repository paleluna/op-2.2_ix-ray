#!/usr/bin/env python3
"""Wave8 isolated two-phase native autosave archive proof.
Does not launch game, modify live scripts/config, read existing user saves, or
delete any files. Source phase creates two new disposable saves; external
check-source hashes them BEFORE archive phase. Archive phase reloads B, verifies
actual benign marker and archives A/B, Unicode collision, identical retry and
immediate FS index. External final check verifies source SHA unchanged and each
archive exact byte copy. Uses current tracked archive API fixture for shared Lua
index/verify checks.
"""
from pathlib import Path
import argparse,ctypes,hashlib,importlib.util,json,os,re,shutil,struct,subprocess
ROOT=Path(__file__).resolve().parent
def find_repo():
    for x in Path(__file__).resolve().parents:
        if x.name=='op-2.2_ix-ray' and (x/'tests/autosave_archive_runtime_probe.py').is_file():return x
    raise ValueError('Run from repo tests or repo staging')
REPO=find_repo()
spec=importlib.util.spec_from_file_location('base_archive_probe',REPO/'tests/autosave_archive_runtime_probe.py')
BASE=importlib.util.module_from_spec(spec);spec.loader.exec_module(BASE)
require=BASE.require;sha=BASE.sha;file_sha=BASE.file_sha;compile_only=BASE.compile_only
KNOWN_ACTOR='35899bb363462622fca8607acc449306bedd4a14bbddcf7d35483cbf29310c49'
KNOWN_XRSCRIPTS='e3808c8808050791a0fc09bdb50910f129dc798f1b994b2a4570d376c50fe05a'
def no_engine():
    result=subprocess.check_output(['tasklist','/FO','CSV','/NH'],encoding='utf-8',errors='replace')
    require(not re.search(r'"(?:xrengine|xr_3da)\.exe"',result,re.I),'Close game before preparing fixture')
def target(dev,name):
    x=(dev/name).resolve();require(x.parent==dev,'fixture path escapes DEV');return x
def require_plain_tree(root):
    root=root.resolve(strict=True)
    for p in (root,*root.rglob('*')):
        require(p.resolve(strict=True).is_relative_to(root),'script tree link escapes DEV')
        st=p.lstat()
        require(not p.is_symlink() and not getattr(st,'st_file_attributes',0)&0x400,'source script tree has reparse point')
def tree_hash(root,ignore=()):
    rows=[]
    for p in root.rglob('*'):
        if p.is_file():
            rel=p.relative_to(root).as_posix()
            if rel not in ignore:rows.append((rel,file_sha(p)))
    return sha(json.dumps(sorted(rows),ensure_ascii=True,separators=(',',':')).encode())
def clone_with_binder(source,dest,binder):
    require(not dest.exists(),'destination exists')
    shutil.copytree(source,dest)
    path=(dest/'binders/bind_actor.script').resolve(strict=True);require(path.is_relative_to(dest),'unsafe cloned binder')
    path.write_bytes(binder);require(path.read_bytes()==binder,'cloned binder write failed')
    require(tree_hash(dest,('binders/bind_actor.script',))==tree_hash(source,('binders/bind_actor.script',)),'other cloned scripts changed')
def cfg_bytes(orig,app,scripts):
    data=BASE.config_bytes(orig,app);out=[];n=0
    for line in data.splitlines(True):
        if line.startswith(b'$game_scripts$'):
            require(line.count(b'$game_data$')==1 and line.count(b'scripts\\')==1,'unexpected scripts alias')
            line=line.replace(b'$game_data$',b'$fs_root$').replace(b'scripts\\',scripts.encode()+b'\\');n+=1
        out.append(line)
    require(n==1,'ambiguous scripts alias')
    return b''.join(out)
SOURCE=r'''
    __op22_arch_count=__op22_arch_count+1
    if __op22_arch_count==1 or __op22_arch_count==20 or __op22_arch_count==100 or __op22_arch_count==500 then
        __op22_arch_log("actor completed updates="..__op22_arch_count.." state="..__op22_arch_state)
    end
    if __op22_arch_state==0 and __op22_arch_count>=100 then
        if not game_is_running() or level.main_input_receiver() or has_info("save_prohibited") or Timer:has("no_save") then return end
        if not __op22_arch_alias_guard() then return end
        local fs=getFS();assert(save_extension()==".scop" and type(fs.op22_archive_autosave)=="function","Wave8 native archive API unavailable")
        assert(not fs:exist("$game_saves$",__op22_arch_a..".scop") and not fs:exist("$game_saves$",__op22_arch_b..".scop"),"fixture name already exists")
        local actor=db.actor;local sim=alife()
        local item=assert(sim:create("bread",actor:position(),actor:level_vertex_id(),actor:game_vertex_id(),actor:id()))
        __op22_arch_marker=item.id
        item:set_ini_lua_string("[op22_archive_probe]\nvariant=a\ntag=@@TAG@@\n")
        assert(item:spawn_ini():r_string("op22_archive_probe","variant")=="a" and item:spawn_ini():r_string("op22_archive_probe","tag")=="@@TAG@@")
        __op22_arch_state=1
        __op22_arch_log("fixture marker id="..item.id)
        __op22_arch_log("normal fixture source A save requested")
        get_console():execute("save "..__op22_arch_a)
    elseif __op22_arch_state==1 and getFS():exist("$game_saves$",__op22_arch_a..".scop") then
        if not __op22_arch_alias_guard() then return end
        if not game_is_running() or level.main_input_receiver() or has_info("save_prohibited") or Timer:has("no_save") then return end
        assert(valid_saved_game(__op22_arch_a))
        local item=assert(alife():object(__op22_arch_marker))
        item:set_ini_lua_string("[op22_archive_probe]\nvariant=b\ntag=@@TAG@@\n")
        assert(item:spawn_ini():r_string("op22_archive_probe","variant")=="b" and item:spawn_ini():r_string("op22_archive_probe","tag")=="@@TAG@@")
        __op22_arch_state=2
        __op22_arch_log("normal fixture source B save requested")
        get_console():execute("save "..__op22_arch_b)
    elseif __op22_arch_state==2 and getFS():exist("$game_saves$",__op22_arch_b..".scop") then
        if not __op22_arch_alias_guard() then return end
        assert(valid_saved_game(__op22_arch_b))
        __op22_arch_index(0)
        __op22_arch_state=3
        __op22_arch_log("PASS source fixtures created; stop game and hash inputs before archive")
    end
'''
ARCHIVE=r'''
    __op22_arch_count=__op22_arch_count+1
    if __op22_arch_count==1 or __op22_arch_count==20 or __op22_arch_count==100 or __op22_arch_count==500 then
        __op22_arch_log("actor completed updates="..__op22_arch_count.." state="..__op22_arch_state)
    end
    if __op22_arch_state==0 and __op22_arch_count>=100 then
        if not __op22_arch_alias_guard() then return end
        local proof=assert(io.open("@@APP@@/op22_archive_source_proof.json","r"),"external pre-archive SHA proof missing");proof:close()
        local source_log=assert(io.open("@@APP@@/op22_archive_@@TAG@@_source.probe","r"))
        local evidence=source_log:read("*a");source_log:close()
        local id=tonumber(evidence:match("fixture marker id=(%d+)"))
        assert(id and evidence:find("PASS source fixtures created",1,true),"source marker proof missing")
        local item=assert(alife():object(id),"not actual reloaded fixture B, object missing")
        assert(item:section_name()=="bread" and item:spawn_ini():r_string("op22_archive_probe","variant")=="b" and item:spawn_ini():r_string("op22_archive_probe","tag")=="@@TAG@@","archive phase did not load exact source B")
        __op22_arch_log("ARCHIVE_RELOAD actual source B marker id="..id.." exact tag and variant")
        local fs=getFS();local ext=save_extension()
        assert(ext==".scop" and type(fs.op22_archive_autosave)=="function","Wave8 native archive API unavailable")
        assert(valid_saved_game(__op22_arch_a) and valid_saved_game(__op22_arch_b))
        __op22_arch_index(0)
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
'''
def edit(raw,tag,app,scripts,mode):
    nl=b'\r\n' if b'\r\n' in raw else b'\n'
    anchor=b'\tamk.oau_watchdog = 0'+nl+b'\tamk.oau_reason=""'+nl+b'end'
    if raw.count(anchor)!=1:
        nl=b'\n';anchor=b'\tamk.oau_watchdog = 0'+nl+b'\tamk.oau_reason=""'+nl+b'end'
    require(raw.count(anchor)==1 and b'__op22_arch_count' not in raw and b'__op22_suite_mark' not in raw,'restore pristine actor before preparing')
    head=BASE.HEAD
    start=head.index("local function __op22_arch_log(")
    end=head.index("local function __op22_arch_index(",start)
    guard=r'''local __op22_arch_alias_signature=nil
local function __op22_arch_path(p)
    if type(p)~="string" then return "" end
    p=(p:gsub("\\","/")):lower():gsub("/+$","")
    while p:sub(1,2)=="./" do p=p:sub(3) end
    return p
end
local function __op22_arch_exact(path,relative,root)
    local p=__op22_arch_path(path)
    return p==relative or (root~="" and p==root.."/"..relative)
end
local function __op22_arch_alias_guard()
    local fs=getFS()
    for _,name in ipairs({"$fs_root$","$app_data_root$","$game_saves$","$game_scripts$"}) do
        if not fs:path_exist(name) then
            __op22_arch_state=3
            SemiLog("OP22 ARCHIVE ALIAS REFUSED missing alias "..name)
            return false
        end
    end
    local root=fs:update_path("$fs_root$","")
    local app=fs:update_path("$app_data_root$","")
    local saves=fs:update_path("$game_saves$","")
    local scripts=fs:update_path("$game_scripts$","")
    local normalized_root=__op22_arch_path(root)
    local ok=__op22_arch_exact(app,"@@APP@@",normalized_root)
        and __op22_arch_exact(saves,"@@APP@@/savedgames",normalized_root)
        and __op22_arch_exact(scripts,"@@SCRIPTS@@",normalized_root)
        and save_extension()==".scop"
    local detail=string.format("root=%q app=%q saves=%q scripts=%q",tostring(root),tostring(app),tostring(saves),tostring(scripts))
    if detail~=__op22_arch_alias_signature or not ok then
        __op22_arch_alias_signature=detail
        SemiLog("OP22 ARCHIVE ALIAS "..(ok and "OK " or "REFUSED ")..detail)
    end
    if not ok then __op22_arch_state=3;return false end
    return true
end
local function __op22_arch_log(s)
    if not __op22_arch_alias_guard() then return end
    local f=assert(io.open("@@LOG@@","a"));f:write(s.."\n");f:close()
end
local function __op22_arch_hex(s)
    return (s:gsub(".",function(c)return string.format("%02x",string.byte(c))end))
end
if __op22_arch_alias_guard() then __op22_arch_log("isolated alias verified before actor update") end
'''
    head=head[:start]+guard+head[end:]
    log=f'{app}/op22_archive_{tag}'+('_source' if mode=='source' else '')+'.probe'
    def fmt(x):
        for k,v in [('PREFIX','op22_archprobe_'+tag+'_'),('APP',app),('SCRIPTS',scripts),('LOG',log),('TAG',tag)]:x=x.replace('@@'+k+'@@',v)
        require('@@' not in x,'unexpanded probe token')
        return x.encode('utf-8').replace(b'\n',nl)
    return fmt(head)+raw.replace(anchor,anchor[:-3]+fmt(SOURCE if mode=='source' else ARCHIVE)+b'end',1)
def put_new(path,data):
    with path.open('xb') as f:f.write(data)
def source_record(path):
    require(path.is_file() and not path.is_symlink(),'unsafe or missing source fixture')
    with path.open('rb') as f:header=f.read(12)
    require(len(header)==12 and path.stat().st_size>12,'truncated fixture')
    magic,version,size=struct.unpack('<III',header)
    require(magic==0xffffffff and version==6 and size>0,'not fresh native IX save')
    return {'sha256':file_sha(path),'bytes':path.stat().st_size,'header_version':version,'decoded_size':size}
def fixture_leaf(folder,name):
    p=folder/name
    require(p.parent==folder and p.is_file() and not p.is_symlink() and p.resolve(strict=True)==p,'unsafe fixture leaf '+name)
    require(not getattr(p.lstat(),'st_file_attributes',0)&0x400,'fixture leaf reparse point '+name)
    return p

def source_paths(app,tag):
    folder=(app/'savedgames').resolve(strict=True);require(folder.is_relative_to(app),'unsafe fixture save folder')
    prefix='op22_archprobe_'+tag+'_';paths=[fixture_leaf(folder,prefix+x+'.scop') for x in ('a','b')]
    return folder,prefix,paths

def preview_records(folder,prefix):
    # Normal engine saves may create same-stem DDS previews. These are the only
    # permitted optional prefix-matching sidecars, and are evidence themselves.
    result={}
    for suffix in ('a.dds','b.dds'):
        name=prefix+suffix;p=folder/name
        if p.exists() or p.is_symlink():
            p=fixture_leaf(folder,name)
            result[name]={'sha256':file_sha(p),'bytes':p.stat().st_size}
    return result

def exact_matches(folder,prefix,expected):
    actual={p.name for p in folder.iterdir() if p.name.casefold().startswith(prefix)}
    require(actual==set(expected),'missing or unexpected fixture files/temps: '+repr(sorted(actual ^ set(expected))))

def check_source(app,tag):
    folder,prefix,paths=source_paths(app,tag)
    previews=preview_records(folder,prefix)
    exact_matches(folder,prefix,{p.name for p in paths}|set(previews))
    log=app/f'op22_archive_{tag}_source.probe';text=log.read_text(encoding='ascii')
    markers=('normal fixture source A save requested','normal fixture source B save requested','PASS source fixtures created')
    require(all(text.count(x)==1 for x in markers),'source phase proof missing or repeated')
    require(text.index(markers[0])<text.index(markers[1])<text.index(markers[2]),'source save order invalid')
    ids=re.findall(r'^fixture marker id=(\d+)$',text,re.M);require(len(ids)==1,'source marker ID missing/repeated')
    records={p.name:source_record(p) for p in paths};require(len({x['sha256'] for x in records.values()})==2,'source A/B not distinct')
    proof={'tag':tag,'marker_id':int(ids[0]),'input_sources':records,'input_previews':previews,'source_log_sha256':file_sha(log)}
    put_new(app/'op22_archive_source_proof.json',json.dumps(proof,indent=2).encode('ascii'))
    print(json.dumps(proof,indent=2));print('PASS source SHA and exact optional DDS preview SHA/size captured BEFORE archive; load source B in archive clone')

def check_final(app,tag):
    folder,prefix,paths=source_paths(app,tag)
    proof_path=(app/'op22_archive_source_proof.json').resolve(strict=True);require(proof_path.parent==app,'unsafe fixture proof')
    proof=json.loads(proof_path.read_text(encoding='ascii'))
    require(proof['tag']==tag,'wrong proof tag')
    require(file_sha(app/f'op22_archive_{tag}_source.probe')==proof['source_log_sha256'],'source log changed')
    require(set(proof['input_sources'])=={p.name for p in paths},'unexpected proof source set')
    for p in paths:
        require(source_record(p)==proof['input_sources'][p.name],'source content changed during archive: '+p.name)
    previews=preview_records(folder,prefix);require(previews==proof['input_previews'],'source preview set, size or content changed during archive')
    names=[prefix+'a.scop',prefix+'b.scop',prefix+'\u0430\u0440\u0445\u0438\u0432.scop',prefix+'\u0430\u0440\u0445\u0438\u0432 (2).scop']
    exact_matches(folder,prefix,set(names)|set(previews))
    result={name:source_record(fixture_leaf(folder,name)) for name in names}
    require(result[names[0]]==result[names[2]],'archive A differs from source A');require(result[names[1]]==result[names[3]],'archive B differs from source B');require(result[names[0]]['sha256']!=result[names[1]]['sha256'],'source A/B not distinct')
    logfile=app/f'op22_archive_{tag}.probe';log=logfile.read_text(encoding='ascii')
    require(log.count('ARCHIVE_RELOAD actual source B marker id='+str(proof['marker_id'])+' exact tag and variant')==1,'archive reload world proof missing/repeated')
    require(log.count('native A published')==1 and log.count('native B collision')==1,'duplicate archive callbacks')
    require('PASS native archive, immediate index, collision and identical retry; external byte hashes pending' in log,'runtime proof marker missing');require(log.count('current index archive count=2 source A/B both present')>=2,'index collision/retry markers missing')
    print(json.dumps({'status':'PASS native archive runtime + read-only hashes','isolated_appdata':app.name,'fixtures':result,'unchanged_source_previews':previews,'source_a_and_b_retained':True,'exact_pairs_distinct':True,'unexpected_fixture_count':0,'probe_log_sha256':file_sha(logfile)},indent=2,ensure_ascii=True))
    print('PASS exact pre-archive SHA preserved for both source saves and optional source DDS sidecars; actual loaded B marker verified')

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',type=Path,required=True);p.add_argument('--tag',required=True)
    p.add_argument('--wave8-bin',type=Path);p.add_argument('--lua-dll',type=Path)
    p.add_argument('--actor-sha',default=KNOWN_ACTOR);p.add_argument('--xrscript-sha',default=KNOWN_XRSCRIPTS)
    p.add_argument('--baseline-file',type=Path,help='verified pristine previously backed-up actor, dry-run only')
    p.add_argument('--seed-settings',action='store_true')
    g=p.add_mutually_exclusive_group(required=True);g.add_argument('--prepare',action='store_true');g.add_argument('--dry-run',action='store_true');g.add_argument('--check-source',action='store_true');g.add_argument('--verify',action='store_true');a=p.parse_args()
    require(re.fullmatch(r'[a-z0-9_]{1,24}',a.tag),'unique safe lowercase ASCII tag required')
    require(not a.baseline_file or a.dry_run,'alternate baseline is dry-run only')
    dev=a.game_root.resolve(strict=True);require(dev.name.casefold().endswith(' dev'),'DEV only')
    tag=a.tag;appname='_appdata_ixray_archive_'+tag;app=target(dev,appname)
    if a.check_source or a.verify:
        require((app/'op22_archive_isolated_manifest.json').is_file(),'fixture not prepared')
        manifest=json.loads((app/'op22_archive_isolated_manifest.json').read_text(encoding='ascii'));require(manifest['tag']==tag,'wrong fixture manifest')
        (check_source if a.check_source else check_final)(app,tag);return
    binpath=(a.wave8_bin or dev/'bin_ixray_wave8').resolve(strict=True);require(binpath.is_relative_to(dev),'Wave8 bin must be within DEV')
    xrs=binpath/'xrScripts.dll';require(file_sha(xrs)==a.xrscript_sha.lower() and b'op22_archive_autosave\x00' in xrs.read_bytes(),'Wave8 xrScripts fingerprint/native archive registration mismatch')
    dll=(a.lua_dll or binpath/'lua51.dll').resolve(strict=True)
    modes=('source','archive');script_names={m:'_op22_archive_scripts_'+tag+'_'+m for m in modes};cfg_names={m:'fsgame_archive_'+tag+'_'+m+'.ltx' for m in modes}
    scripts={m:target(dev,script_names[m]) for m in modes};configs={m:target(dev,cfg_names[m]) for m in modes}
    require(all(not x.exists() for x in [app,*scripts.values(),*configs.values()]),'use fresh isolated tag; destination exists')
    src=(dev/'gamedata/scripts').resolve(strict=True);require(src.is_relative_to(dev),'unsafe source scripts')
    actor=src/'binders/bind_actor.script';raw=(a.baseline_file.resolve(strict=True) if a.baseline_file else actor).read_bytes()
    require(sha(raw)==a.actor_sha.lower(),'actor does not match verified pristine SHA')
    cfg=(dev/'fsgame.ltx').resolve(strict=True);raw_cfg=cfg.read_bytes()
    binders={m:edit(raw,tag,appname,script_names[m],m) for m in modes}
    conf={m:cfg_bytes(raw_cfg,appname,script_names[m]) for m in modes}
    for b in binders.values():compile_only(b,dll)
    if a.dry_run:
        print('PASS Wave8 native export SHA + two cloned fixture compile-only and exact aliases, no files written')
        print('actor '+sha(raw)+' xrScripts '+file_sha(xrs));return
    no_engine();require_plain_tree(src);others=tree_hash(src,('binders/bind_actor.script',))
    app.mkdir()
    for x in ('savedgames','logs','screenshots','settings'):(app/x).mkdir()
    if a.seed_settings:BASE.seed_settings(dev,app)
    for mode in modes:
        clone_with_binder(src,scripts[mode],binders[mode]);put_new(configs[mode],conf[mode])
    require(actor.read_bytes()==raw and cfg.read_bytes()==raw_cfg and tree_hash(src,('binders/bind_actor.script',))==others,'live source changed during cloning (no live writes made)')
    data={'tag':tag,'script_source_sha':sha(raw),'main_fsgame_sha':sha(raw_cfg),'source_tree_other_sha':others,'wave8_xrscripts_sha':file_sha(xrs),'modes':{m:{'config':cfg_names[m],'scripts':script_names[m],'config_sha':sha(conf[m]),'clone_actor_sha':sha(binders[m])} for m in modes}}
    put_new(app/'op22_archive_isolated_manifest.json',json.dumps(data,indent=2,ensure_ascii=True).encode('ascii'))
    print(json.dumps(data,indent=2));print('No live files modified. Launch source new game config '+cfg_names['source']+' then --check-source; archive actual B reload config '+cfg_names['archive']+' then --verify')
if __name__=='__main__':main()