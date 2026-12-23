#!/usr/bin/env python3
'''DEV only observations of existing charger load. No manual save, switch, gameplay edits. Temporary instrumentation + protected input save SHA. Requires sibling gbox_persistence_probe.py.''' 
from pathlib import Path
import argparse,json,re
from gbox_persistence_probe import require,sha,atomic,syntax_check,repo_root

COMMON=r'''local function __op22_chrdiag_mark(s)
    local f=io.open("@@LOG@@","a")
    if f then f:write(s.."\n");f:close() end
end
local function __op22_chrdiag_state(binder)
    local ok,err=pcall(function()
        local data=binder.binderDataTable
        local w=data and data.what
        local s="what="..tostring(w and w.section)..":"..tostring(w and w.state).." than="
        local found={};local count=0
        for _,v in pairs(data and data.than or {}) do
            count=count+1;found[v.section]=v.state;s=s..v.section..":"..tostring(v.state).."," 
        end
        local t=data and data.updi and data.updi:get_table()
        s=s.." updi="..(t and (t.year.."-"..t.month.."-"..t.day.." "..t.hour..":"..t.min..":"..t.sec.."."..t.msec) or "nil")
        __op22_chrdiag_mark("binder snapshot loaded="..tostring(binder.loaded).." saved="..tostring(binder.saved).." "..s)
        local p=net_packet();assert(binder.object:get_gbox()):get_user_data(p)
        local raw="raw bytes="..p:w_tell().." cursor="..p:r_tell()
        if p:w_tell()==64 then
            local sec=p:r_stringZ();local val=p:r_float();local n=p:r_u8();local src={}
            for i=1,n do local k=p:r_stringZ();src[k]=p:r_float() end
            local ct=p:r_CTime():get_table()
            local good=sec=="acumm" and val==1 and n==2 and src.af_electra_sparkler==0.25 and src.af_dummy_battery==0.75 and ct.year==2099 and ct.month==3 and ct.day==5 and ct.hour==6 and ct.min==7 and ct.sec==8 and ct.msec==901 and p:r_eof()
            raw=raw.." exact="..tostring(good)
            if good and w and w.section=="acumm" and w.state==1 and count==2 and found.af_electra_sparkler==0.25 and found.af_dummy_battery==0.75 and t and t.year==2099 and t.month==3 and t.day==5 and t.hour==6 and t.min==7 and t.sec==8 and t.msec==901 and binder.loaded then
                __op22_chrdiag_mark("PASS actual live PCharger binder plus authoritative GBOX payload restored exactly")
            end
        end
        __op22_chrdiag_mark(raw)
    end)
    if not ok then __op22_chrdiag_mark("diagnostic observation error: "..tostring(err)) end
end
'''
ACTOR=r'''local __op22_chrdiag_entry=0
local __op22_chrdiag_complete=0
local function __op22_chrdiag_inspect(label)
    local ok,err=pcall(function()
        local sim=alife();local server=sim and sim:object(@@ID@@)
        local client=level.object_by_id(@@ID@@);local binder=client and client:binded_object()
        local s=label.." server="..tostring(server~=nil).." online="..tostring(server and server.online).." client="..tostring(client~=nil).." binder="..tostring(binder~=nil).." loaded="..tostring(binder and binder.loaded)
        __op22_chrdiag_mark(s)
        if binder and binder.loaded then __op22_chrdiag_state(binder) end
    end)
    if not ok then __op22_chrdiag_mark("diagnostic observation error: "..tostring(err)) end
end
__op22_chrdiag_mark("actor binder module imported")
'''
CHARGER=r'''local function __op22_chrdiag_target(self)
    return self.object and self.object:id()==@@ID@@
end
__op22_chrdiag_mark("charger binder module imported")
'''

def edit(path,cur,oid,log):
    nl=b'\r\n' if b'\r\n' in cur else b'\n'
    def fmt(s):return s.replace('@@ID@@',str(oid)).replace('@@LOG@@',log).encode('ascii').replace(b'\n',nl)
    def replace(src,a,b):
        a=fmt(a);b=fmt(b);require(src.count(a)==1,'Anchor count mismatch: '+a[:120].decode('ascii','replace'));return src.replace(a,b,1)
    require(b'__op22_chrdiag_mark' not in cur,'Diagnostic already installed')
    if path.name=='bind_actor.script':
        require(b'__op22_p_count' not in cur,'Restore other actor probe first')
        data=fmt(COMMON+ACTOR)+cur
        data=replace(data,'function actor_binder:net_spawn(data)\n','function actor_binder:net_spawn(data)\n\t__op22_chrdiag_mark("actor net_spawn entry")\n')
        data=replace(data,'\tself.give_rad_info=false\n\treturn true\nend','\tself.give_rad_info=false\n\t__op22_chrdiag_mark("actor net_spawn exit")\n\treturn true\nend')
        data=replace(data,'function actor_binder:load(reader)\n','function actor_binder:load(reader)\n\t__op22_chrdiag_mark("actor load entry")\n')
        data=replace(data,'function actor_binder:update(delta)\n','''function actor_binder:update(delta)
    __op22_chrdiag_entry=__op22_chrdiag_entry+1
    if __op22_chrdiag_entry==1 or __op22_chrdiag_entry==5 or __op22_chrdiag_entry==20 or __op22_chrdiag_entry==100 then
        __op22_chrdiag_mark("actor update entry="..__op22_chrdiag_entry.." started="..tostring(self.started))
    end
''')
        data=replace(data,'\tamk.oau_watchdog = 0\n\tamk.oau_reason=""\nend','''	amk.oau_watchdog = 0
	amk.oau_reason=""
    __op22_chrdiag_complete=__op22_chrdiag_complete+1
    if __op22_chrdiag_complete==1 or __op22_chrdiag_complete==5 or __op22_chrdiag_complete==20 or __op22_chrdiag_complete==100 or __op22_chrdiag_complete==500 then
        __op22_chrdiag_inspect("actor update completed="..__op22_chrdiag_complete)
    end
end''')
    else:
        data=fmt(COMMON+CHARGER)+cur
        data=replace(data,'function PCharger:net_spawn(server_entity)\n','function PCharger:net_spawn(server_entity)\n\tif __op22_chrdiag_target(self) then __op22_chrdiag_mark("target charger net_spawn entry loaded="..tostring(self.loaded)) end\n')
        data=replace(data,'\t\tself.loaded=true\n\tend\n\treturn true\nend','\t\tself.loaded=true\n\tend\n\tif __op22_chrdiag_target(self) then __op22_chrdiag_mark("target charger net_spawn exit");__op22_chrdiag_state(self) end\n\treturn true\nend')
        data=replace(data,'function PCharger:load(reader) \n\tself:load_internal()\n\tself.loaded=true\nend','function PCharger:load(reader) \n\tif __op22_chrdiag_target(self) then __op22_chrdiag_mark("target charger load entry loaded="..tostring(self.loaded)) end\n\tself:load_internal()\n\tself.loaded=true\n\tif __op22_chrdiag_target(self) then __op22_chrdiag_mark("target charger load exit");__op22_chrdiag_state(self) end\nend')
        data=replace(data,'\tgbox:get_user_data(packet)\n\tself:unpack_user_data(packet)','\tgbox:get_user_data(packet)\n\tif __op22_chrdiag_target(self) then __op22_chrdiag_mark("target charger load_internal raw bytes="..packet:w_tell().." cursor="..packet:r_tell()) end\n\tself:unpack_user_data(packet)')
    return data

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',required=True,type=Path);p.add_argument('--save',required=True);p.add_argument('--object-id',required=True,type=int);p.add_argument('--tag',required=True);g=p.add_mutually_exclusive_group(required=True);g.add_argument('--apply',action='store_true');g.add_argument('--restore',action='store_true');g.add_argument('--dry-run',action='store_true');a=p.parse_args()
    dev=a.game_root.resolve(strict=True);require(dev.name.casefold().endswith(' dev') and re.fullmatch(r'op22_[A-Za-z0-9_-]+',a.save) and re.fullmatch(r'[A-Za-z0-9_-]+',a.tag) and 0<=a.object_id<65535,'DEV safe name/tag/id only')
    save_dir=(dev/'_appdata_ixray_/savedgames').resolve(strict=True);save=(save_dir/(a.save+'.scop')).resolve(strict=True);require(save_dir.is_relative_to(dev) and save.is_relative_to(save_dir),'unsafe save path')
    paths=[(dev/'gamedata/scripts/binders'/n).resolve(strict=True) for n in ('bind_actor.script','binder_charger.script')];require(all(x.is_relative_to(dev/'gamedata') for x in paths),'unsafe binder path')
    base=repo_root()/'.local/charger-load-diagnostic'/a.tag;meta=base/'hashes.json'
    if a.restore:
        m=json.loads(meta.read_text(encoding='utf-8'));require(m['save']==str(save) and sha(save.read_bytes())==m['save_sha'],'protected input save changed')
        changes=[]
        for path,row in zip(paths,m['records']):
            original=(base/path.name).read_bytes();require(row['path']==str(path) and sha(original)==row['before'] and sha(path.read_bytes()) in (row['before'],row['after']),'hash mismatch, refuse overwrite');changes.append((path,original))
        for path,original in changes:
            if path.read_bytes()!=original:atomic(path,original)
            require(path.read_bytes()==original,'restore failed')
        print('both binders restored and input save SHA unchanged');return
    log=f'_appdata_ixray_/op22_chargerdiag_{a.tag}.probe';require(not (dev/log).exists(),'choose unique log tag')
    changes=[]
    for path in paths:
        cur=path.read_bytes();new=edit(path,cur,a.object_id,log);syntax_check(new,dev/'bin/xrLua.dll');changes.append((path,cur,new))
    if a.dry_run:print('both Lua scripts compile only, no modifications');return
    require(not meta.exists() and all(not (base/p.name).exists() for p in paths),'backup already exists');base.mkdir(parents=True,exist_ok=True)
    rows=[]
    for path,cur,new in changes:
        (base/path.name).write_bytes(cur);rows.append({'path':str(path),'before':sha(cur),'after':sha(new)})
    meta.write_text(json.dumps({'save':str(save),'save_sha':sha(save.read_bytes()),'records':rows},indent=2)+'\n',encoding='utf-8')
    for path,cur,new in changes:atomic(path,new);require(path.read_bytes()==new,'apply failed')
    print('minimal charger load diagnostic installed (2 binders)')
if __name__=='__main__':main()
