#!/usr/bin/env python3
"""Read-only actual native localization verification through cloned binder/appdata.
No live binder/config/save writes. --prepare requires exact installed manifest XMLs.
--dry-run checks the original binder and Lua syntax only. Parent runs engine.
Each native value is compared directly to CP1251 or UTF8 source bytes, eight known
runtime binding placeholders are validated separately; logs stay bounded.
"""
from pathlib import Path
import argparse,ctypes,hashlib,json,re,shutil,struct,subprocess,xml.etree.ElementTree as ET
ACTOR='35899bb363462622fca8607acc449306bedd4a14bbddcf7d35483cbf29310c49'
LANGS=('rus','eng'); PDA={'zvezdochet_name','chimaera_name','sniper'}; EARLY={f'zvezdochet_talk_{i}' for i in range(7)}|{f'zvezdochet_talk1_{i}' for i in range(3)}; EXO={'st_charge_exo','st_discharge_exo','cant_exo_jump','cant_exo_sprint'}
sha=lambda b:hashlib.sha256(b).hexdigest()
def require(ok,message):
    if not ok:raise ValueError(message)
def put_new(p,b):
    with p.open('xb') as f:f.write(b)
    require(sha(p.read_bytes())==sha(b),'write hash mismatch '+str(p))
def tree_hash(root,ignore=()):
    rows=sorted((p.relative_to(root).as_posix(),sha(p.read_bytes())) for p in root.rglob('*') if p.is_file() and p.relative_to(root).as_posix() not in ignore)
    return sha(json.dumps(rows,ensure_ascii=True,separators=(',',':')).encode('ascii'))
def no_engine():
    result=subprocess.check_output(['tasklist','/FO','CSV','/NH'],encoding='utf-8',errors='replace')
    require(not re.search(r'"(?:xrengine|xr_3da)\.exe"',result,re.I),'game running; wait until root runtime slot is free')
def require_plain_tree(root):
    for p in (root,*root.rglob('*')):
        require(p.resolve(strict=True).is_relative_to(root) and not p.is_symlink() and not getattr(p.lstat(),'st_file_attributes',0)&0x400,'script tree has link/reparse point')
def compile_only(b,dll):
    l=ctypes.CDLL(str(dll));l.luaL_newstate.restype=ctypes.c_void_p;l.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];l.luaL_loadbuffer.restype=ctypes.c_int;l.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];l.lua_tolstring.restype=ctypes.c_char_p;l.lua_close.argtypes=[ctypes.c_void_p];s=l.luaL_newstate()
    try:
        rc=l.luaL_loadbuffer(s,b,len(b),b'@op22_loc_probe');require(rc==0,f'Lua syntax error: {l.lua_tolstring(s,-1,None)!r}' if rc else '')
    finally:l.lua_close(s)
def config_bytes(orig,app,scripts):
    lines=orig.splitlines(True);ann=sn=0;out=[]
    for line in lines:
        if line.startswith(b'$app_data_root$'):
            require(line.count(b'_appdata_ixray_\\')==1,'unexpected appdata alias');line=line.replace(b'_appdata_ixray_\\',app.encode()+b'\\');ann+=1
        elif line.startswith(b'$game_scripts$'):
            require(line.count(b'$game_data$')==1 and line.count(b'scripts\\')==1,'unexpected scripts alias');line=line.replace(b'$game_data$',b'$fs_root$').replace(b'scripts\\',scripts.encode()+b'\\');sn+=1
        out.append(line)
    require(ann==sn==1,'ambiguous fsgame aliases');return b''.join(out)
HEAD=r'''-- OP22 native localization runtime probe, isolated game+scripts+appdata only.
local __op22_loc={done=false,ticks=0,rows=0,exact=0,dynamic=0,bad=0,pda=0,early=0,exo=0,exo_dialog=0}
local function __op22_loc_path(p)
    if type(p)~="string" then return "" end
    p=(p:gsub("\\","/")):lower():gsub("/+$","")
    while p:sub(1,2)=="./" do p=p:sub(3) end
    return p
end
local function __op22_loc_guard()
    local fs=getFS();local root=__op22_loc_path(fs:update_path("$fs_root$",""))
    local function agrees(alias,rel)
        if not fs:path_exist(alias) then return false end
        local p=__op22_loc_path(fs:update_path(alias,""))
        return p==rel or (root~="" and p==root.."/"..rel)
    end
    local ok=agrees("$app_data_root$","@@APP@@") and agrees("$game_saves$","@@APP@@/savedgames") and agrees("$game_scripts$","@@SCRIPTS@@") and save_extension()==".scop"
    if not ok then __op22_loc.done=true;SemiLog("OP22 LOC REFUSED alias guard failed") end
    return ok
end
local function __op22_loc_log(s)
    if not __op22_loc_guard() then return end
    local f=assert(io.open("@@APP@@/op22_loc_@@TAG@@.probe","a"));f:write(s.."\n");f:close()
end
local function __op22_loc_u32(f)
    local b=assert(f:read(4),"expected u32 length");assert(#b==4,"truncated u32")
    local a,b,c,d=b:byte(1,4);return a+b*256+c*65536+d*16777216
end
local function __op22_loc_blob(f)
    local n=__op22_loc_u32(f);assert(n>0 and n<=262144,"unsafe blob length");local v=assert(f:read(n),"truncated expected blob");assert(#v==n,"truncated expected field");return v
end
local function __op22_loc_resolved(actual,expected)
    local start,stop=expected:find("$$ACTION_USE$$",1,true)
    if not start or expected:find("$$ACTION_USE$$",stop+1,true) then return nil end
    local pre,suf=expected:sub(1,start-1),expected:sub(stop+1)
    if #actual<#pre+#suf or actual:sub(1,#pre)~=pre or (#suf>0 and actual:sub(-#suf)~=suf) or actual:find("$$ACTION_",1,true) then return nil end
    local replacement=actual:sub(#pre+1,#actual-#suf)
    -- All eight refer to USE, so actual runtime substitution must agree.
    return replacement
end
local function __op22_loc_selected(k)
    if k=="zvezdochet_name" or k=="chimaera_name" or k=="sniper" then return "pda" end
    if k:match("^zvezdochet_talk_[0-6]$") or k:match("^zvezdochet_talk1_[0-2]$") then return "early" end
    if k=="st_charge_exo" or k=="st_discharge_exo" or k=="cant_exo_jump" or k=="cant_exo_sprint" then return "exo" end
    if k:match("^ec_") then return "exo_dialog" end
end
local function __op22_loc_step()
    local s=__op22_loc
    if not s.f then
        local lang=game.current_language();assert(lang=="rus" or lang=="eng","unexpected native current_language "..tostring(lang))
        local f=assert(io.open("@@APP@@/expected_"..lang..".bin","rb"));assert(f:read(8)=="OP22LOC1","wrong expected file")
        s.f=f;s.lang=lang;s.total=__op22_loc_u32(f);s.dynamic_total=__op22_loc_u32(f)
        assert(s.total==(lang=="rus" and @@RU@@ or @@EN@@) and s.dynamic_total==8,"wrong fixture record count")
        __op22_loc_log("LANG "..lang.." total="..s.total.." dynamic="..s.dynamic_total)
    end
    for _=1,1500 do
        if s.rows>=s.total then break end
        local k,cp,utf=__op22_loc_blob(s.f),__op22_loc_blob(s.f),__op22_loc_blob(s.f)
        local actual=game.translate_string(k);s.rows=s.rows+1
        local passed=false
        if type(actual)=="string" and cp:find("$$ACTION_USE$$",1,true) then
            local binding=__op22_loc_resolved(actual,cp)
            if binding==nil then binding=__op22_loc_resolved(actual,utf) end
            if binding~=nil and (s.binding==nil or s.binding==binding) then
                s.binding=binding;s.dynamic=s.dynamic+1;passed=true
                __op22_loc_log("DYNAMIC_PASS "..k.." binding_bytes="..#binding)
            end
        elseif actual==cp or actual==utf then s.exact=s.exact+1;passed=true end
        if passed then
            local group=__op22_loc_selected(k)
            if group then s[group]=s[group]+1;__op22_loc_log("SELECTED_PASS "..group.." "..k) end
        else
            s.bad=s.bad+1
            if s.bad<=16 then __op22_loc_log("MISMATCH "..k.." actual_type="..type(actual).." actual_bytes="..(type(actual)=="string" and #actual or -1).." cp_bytes="..#cp.." utf_bytes="..#utf) end
        end
    end
    if s.rows==s.total then
        assert(s.f:read(1)==nil,"extra expected records");s.f:close();s.f=nil;s.done=true
        local expected_ec=(s.lang=="rus" and @@EC_RU@@ or @@EC_EN@@)
        local ok=s.bad==0 and s.exact==s.total-s.dynamic_total and s.dynamic==s.dynamic_total and s.pda==3 and s.early==10 and s.exo==4 and s.exo_dialog==expected_ec
        __op22_loc_log(string.format("%s lang=%s rows=%d exact=%d dynamic=%d bad=%d pda=%d early=%d exo=%d exo_dialog=%d",ok and "PASS" or "FAIL",s.lang,s.rows,s.exact,s.dynamic,s.bad,s.pda,s.early,s.exo,s.exo_dialog))
        SemiLog("OP22 LOC "..(ok and "PASS" or "FAIL").." native string comparisons="..s.rows)
    end
end
local function __op22_loc_tick(self)
    if __op22_loc.done then return end
    __op22_loc.ticks=__op22_loc.ticks+1
    if __op22_loc.ticks<12 or not game_is_running() then return end
    if not __op22_loc_guard() then return end
    local ok,err=pcall(__op22_loc_step)
    if not ok then
        __op22_loc.done=true;if __op22_loc.f then __op22_loc.f:close();__op22_loc.f=nil end
        __op22_loc_log("ERROR "..tostring(err));SemiLog("OP22 LOC ERROR "..tostring(err))
    end
end
'''
def expected_data(stages,dev,require_installed):
    vals={lang:{} for lang in LANGS};manifest_hashes=[]
    for stage in stages:
        stage=stage.resolve(strict=True);require(not stage.is_relative_to(dev),'stage must be outside DEV')
        mb=(stage/'manifest.json').read_bytes();m=json.loads(mb);manifest_hashes.append(sha(mb))
        for lang in LANGS:
            for e in m['summary']['language'][lang]['chunks']:
                src=(stage/e['payload']).resolve(strict=True);dst=(dev/e['target_relative']).resolve();require(src.is_relative_to(stage) and dst.is_relative_to(dev),'manifest path escape')
                b=src.read_bytes();require(sha(b)==e['sha256'],'stage hash mismatch')
                if require_installed:require(dst.is_file() and sha(dst.read_bytes())==sha(b),'exact installed payload absent/changed '+str(dst))
                ns=ET.fromstring(b.decode('cp1251')).findall('string');require(len(ns)==e['rows'],'wrong row count')
                for n in ns:
                    k=n.attrib['id'];v=n.findtext('text');require(k not in vals[lang] and '#' not in k and '\n' not in k and '\r' not in k,'duplicate/unsafe ID '+k);require(v and v.strip(),'empty value');vals[lang][k]=v
    result={}; summaries={}
    for lang in LANGS:
        x=vals[lang];require(PDA|EARLY|EXO<=set(x),'mandatory selected key missing')
        dynamic=[k for k,v in x.items() if '$$ACTION_' in v];require(len(dynamic)==8 and all(x[k].count('$$ACTION_USE$$')==1 for k in dynamic),'unexpected dynamic templates')
        def field(s):return struct.pack('<I',len(s))+s
        # Put named high-priority proofs first even if session ends early.
        keys=sorted(x,key=lambda k:(0 if k in PDA else 1 if k in EARLY else 2 if k in EXO or k.startswith('ec_') else 3,k));data=b'OP22LOC1'+struct.pack('<II',len(keys),len(dynamic))+b''.join(field(k.encode('cp1251'))+field(x[k].encode('cp1251'))+field(x[k].encode('utf-8')) for k in keys)
        summaries[lang]={'rows':len(keys),'dynamic':len(dynamic),'exact':len(keys)-len(dynamic),'exo_dialog':sum(k.startswith('ec_') for k in keys),'sha256':sha(data),'bytes':len(data)};result[lang]=data
    return result,summaries,manifest_hashes
def edit(raw,tag,app,scripts,spec):
    nl=b'\r\n' if b'\r\n' in raw else b'\n';anchor=b'function actor_binder:update250(delta)'+nl+b'\tTimer:update()'+nl+b'end';require(raw.count(anchor)==1,'exact actor anchor changed')
    head=HEAD
    for k,v in [('APP',app),('SCRIPTS',scripts),('TAG',tag),('RU',spec['rus']['rows']),('EN',spec['eng']['rows']),('EC_RU',spec['rus']['exo_dialog']),('EC_EN',spec['eng']['exo_dialog'])]:head=head.replace('@@'+k+'@@',str(v))
    require('@@' not in head,'unexpanded template');return head.encode('ascii').replace(b'\n',nl)+raw.replace(anchor,anchor.replace(b'\tTimer:update()',b'\tTimer:update()'+nl+b'\t__op22_loc_tick(self)'),1)
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',required=True,type=Path);p.add_argument('--stage',required=True,type=Path);p.add_argument('--fragment-stage',type=Path);p.add_argument('--lua-dll',required=True,type=Path);p.add_argument('--tag',required=True);p.add_argument('--actor-sha',default=ACTOR);p.add_argument('--baseline-file',type=Path);p.add_argument('--seed-settings',action='store_true');g=p.add_mutually_exclusive_group(required=True);g.add_argument('--dry-run',action='store_true');g.add_argument('--prepare',action='store_true');g.add_argument('--check',action='store_true');a=p.parse_args()
    require(re.fullmatch(r'[a-z0-9_]{1,16}',a.tag),'unsafe tag');require(not a.baseline_file or a.dry_run,'alternate binder only dry run');dev=a.game_root.resolve(strict=True);require(dev.name.lower().endswith(' dev'),'DEV only');app=dev/('_appdata_ixray_loc_'+a.tag);scripts=dev/('_op22_loc_scripts_'+a.tag);cfg=dev/('fsgame_loc_'+a.tag+'.ltx');source=(dev/'gamedata/scripts').resolve(strict=True);actor=source/'binders/bind_actor.script';fsgame=dev/'fsgame.ltx';rel='binders/bind_actor.script'
    for path in (app,scripts,cfg):require(path.resolve().parent==dev,'fixture path escapes DEV')
    stages=[a.stage]+([a.fragment_stage] if a.fragment_stage else [])
    if a.check:
        data=json.loads((app/'op22_loc_manifest.json').read_bytes());require(data['tag']==a.tag,'tag mismatch');require(sha(actor.read_bytes())==data['actor_source_sha'],'live actor source changed');require(sha((scripts/rel).read_bytes())==data['actor_clone_sha'] and sha(cfg.read_bytes())==data['config_sha'],'fixture changed')
        for lang in LANGS:require(sha((app/f'expected_{lang}.bin').read_bytes())==data['expected'][lang]['sha256'],'expected binary changed')
        proof=(app/f'op22_loc_{a.tag}.probe');log=proof.read_text(encoding='ascii');require(not re.search(r'^(?:ERROR|FAIL|MISMATCH) ',log,re.M),'native localization mismatch/error (see proof)');row=re.search(r'^PASS lang=(rus|eng) rows=(\d+) exact=(\d+) dynamic=(\d+) bad=(\d+) pda=(\d+) early=(\d+) exo=(\d+) exo_dialog=(\d+)$',log,re.M);require(row and len(re.findall(r'^PASS ',log,re.M))==1,'full runtime PASS marker missing');lang=row[1];s=data['expected'][lang];require(tuple(map(int,row.groups()[1:]))==(s['rows'],s['exact'],s['dynamic'],0,3,10,4,s['exo_dialog']),'runtime totals differ');require(len(re.findall(r'^DYNAMIC_PASS ',log,re.M))==s['dynamic'],'dynamic evidence missing');selected=collections_check(log);require(selected['pda']==PDA and selected['early']==EARLY and selected['exo']==EXO,'selected ID evidence incomplete')
        print(json.dumps({'status':'PASS actual native localization','tag':a.tag,'lang':lang,'counts':s,'proof_sha256':sha(proof.read_bytes()),'stage_manifests':data['stage_manifests']},indent=2));return
    expected,spec,mh=expected_data(stages,dev,a.prepare)
    raw=(a.baseline_file.resolve(strict=True) if a.baseline_file else actor).read_bytes();require(sha(raw)==a.actor_sha.lower(),'clean actor SHA mismatch');rawcfg=fsgame.read_bytes();binder=edit(raw,a.tag,app.name,scripts.name,spec);conf=config_bytes(rawcfg,app.name,scripts.name);compile_only(binder,a.lua_dll.resolve(strict=True))
    print(json.dumps({'tag':a.tag,'expected':spec,'stage_manifests':mh,'actor_clone_sha':sha(binder),'config_sha':sha(conf),'prepare':a.prepare},indent=2))
    if a.dry_run:print('FIXTURE DRY RUN PASS; no writes');return
    no_engine();require(all(not p.exists() for p in (app,scripts,cfg)),'fixture destination already exists');require(sha(actor.read_bytes())==sha(raw),'actor source changed before clone');require_plain_tree(source);tree=tree_hash(source)
    app.mkdir();[(app/k).mkdir() for k in ('savedgames','logs','screenshots','settings')]
    if a.seed_settings:
        base=(dev/'_appdata_ixray_').resolve(strict=True);require(base.is_relative_to(dev),'unsafe settings source')
        for k in ('user.ltx','ixr_options.ixr','ixr_options.ltx'):
            f=base/k
            if f.is_file():require(f.resolve().is_relative_to(base),'settings path escape');shutil.copy2(f,app/k)
        if (base/'settings').is_dir():
            for f in (base/'settings').glob('*.ltx'):require(f.resolve().is_relative_to(base/'settings'),'settings path escape');shutil.copy2(f,app/'settings'/f.name)
    shutil.copytree(source,scripts);(scripts/rel).write_bytes(binder);require(tree_hash(scripts,(rel,))==tree_hash(source,(rel,)),'non-binder script clone differs');require(sha((scripts/rel).read_bytes())==sha(binder),'clone binder write mismatch');put_new(cfg,conf)
    for lang,b in expected.items():put_new(app/f'expected_{lang}.bin',b)
    data={'tag':a.tag,'expected':spec,'stage_manifests':mh,'actor_clone_sha':sha(binder),'actor_source_sha':sha(raw),'source_tree_sha':tree,'config_sha':sha(conf),'source_cfg_sha':sha(rawcfg)};put_new(app/'op22_loc_manifest.json',json.dumps(data,indent=2).encode('ascii'));require(tree_hash(source)==tree and fsgame.read_bytes()==rawcfg,'live source changed independently while preparing')
    print('PREPARE PASS; no live writes; use',cfg.name,app.name)
def collections_check(log):
    out={k:set() for k in ('pda','early','exo','exo_dialog')}
    for group,key in re.findall(r'^SELECTED_PASS (\w+) (\S+)$',log,re.M):require(group in out and key not in out[group],'duplicate selected evidence');out[group].add(key)
    return out
if __name__=='__main__':main()
