#!/usr/bin/env python3
"""Dev-only real loose GBOX dirty offline->online and cleared offline->online cycles."""
from pathlib import Path
import argparse,json,re
from ini_string_runtime_probe import atomic,sha,ROOT
BACKUP=ROOT/'.local/gbox-offline-runtime-probe'
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',required=True,type=Path);p.add_argument('--tag',required=True);g=p.add_mutually_exclusive_group(required=True);g.add_argument('--apply',action='store_true');g.add_argument('--restore',action='store_true');a=p.parse_args();dev=a.game_root.resolve(strict=True)
 if not dev.name.casefold().endswith(' dev') or not re.fullmatch(r'[A-Za-z0-9_-]+',a.tag):raise ValueError('dev and safe tag only')
 path=(dev/'gamedata/scripts/binders/bind_actor.script').resolve(strict=True);assert path.is_relative_to(dev/'gamedata');cur=path.read_bytes();base=BACKUP/a.tag;old=base/path.name;meta=base/'hashes.json'
 if a.restore:
  m=json.loads(meta.read_text(encoding='utf-8'));b=old.read_bytes();assert sha(b)==m['before'] and sha(cur) in (m['after'],m['before']);atomic(path,b);assert path.read_bytes()==b;print('GBOX offline probe restored, hash verified');return
 logfile=f'_appdata_ixray_/op22_{a.tag}.probe';assert not (dev/logfile).exists();nl=b'\r\n' if b'\r\n' in cur else b'\n';anchor=b'\tamk.oau_watchdog = 0'+nl+b'\tamk.oau_reason=""'+nl+b'end';assert cur.count(anchor)==1
 head=br"""local __op22_off_n=0
local __op22_off_state=0
local __op22_off_id=nil
local function __op22_off_mark(s)
    local f=assert(io.open("LOGFILE","a")); f:write(s.."\n"); f:close()
end
"""
 block=br"""
    __op22_off_n=__op22_off_n+1
    if __op22_off_n==100 then
        local actor=db.actor;local sim=alife()
        local obj=assert(sim:create("arc_art_box_8basic",actor:position(),actor:level_vertex_id(),actor:game_vertex_id()))
        __op22_off_id=obj.id; __op22_off_state=1
        sim:set_switch_online(__op22_off_id,true);sim:set_switch_offline(__op22_off_id,false)
        __op22_off_mark("requested loose GBOX id="..__op22_off_id)
    elseif __op22_off_id and __op22_off_state<5 then
        local sim=alife();local client=level.object_by_id(__op22_off_id)
        local server=assert(sim:object(__op22_off_id),"loose GBOX lost from ALife registry")
        if __op22_off_state==1 and client then
            local binder=client:binded_object()
            if binder and binder.loaded then
                local p=net_packet();assert(client:get_gbox()):get_user_data(p);assert(p:r_eof())
                assert(binder:PushItem("af_medusa",0.5,0.03));assert(not binder.saved,"expected dirty binder")
                -- Do not call binder:save; net_destroy must persist dirty data.
                sim:set_switch_offline(__op22_off_id,true);sim:set_switch_online(__op22_off_id,false)
                __op22_off_state=2;__op22_off_mark("dirty payload; requested offline")
            end
        elseif __op22_off_state==2 and not client and not server.online then
            assert(server.id==__op22_off_id);sim:set_switch_online(__op22_off_id,true);sim:set_switch_offline(__op22_off_id,false)
            __op22_off_state=3;__op22_off_mark("offline same server id; requested online")
        elseif __op22_off_state==3 and client then
            local binder=client:binded_object()
            if binder and binder.loaded then
                local p=net_packet();assert(client:get_gbox()):get_user_data(p)
                assert(p:r_stringZ()=="af_medusa" and math.abs(p:r_float()-0.5)<0.0001 and math.abs(p:r_float()-0.03)<0.0001 and p:r_eof(),"dirty offline payload mismatch")
                local item=assert(binder:PopItem("af_medusa"),"actual binder item missing");assert(not binder:PopItem("af_medusa"),"unexpected duplicate item")
                assert(not binder.saved);sim:set_switch_offline(__op22_off_id,true);sim:set_switch_online(__op22_off_id,false)
                __op22_off_state=4;__op22_off_mark("dirty content restored and popped; requested empty offline")
            end
        elseif __op22_off_state==4 and not client and not server.online then
            assert(server.id==__op22_off_id);sim:set_switch_online(__op22_off_id,true);sim:set_switch_offline(__op22_off_id,false);__op22_off_state=5
        end
    elseif __op22_off_id and __op22_off_state==5 then
        local client=level.object_by_id(__op22_off_id)
        if client then
            local binder=client:binded_object()
            if binder and binder.loaded then
                local p=net_packet();assert(client:get_gbox()):get_user_data(p);assert(p:r_eof(),"cleared payload resurrected");assert(not binder:PopItem("af_medusa"))
                __op22_off_state=6;__op22_off_mark("empty offline->online verified, same ID and no stale contents")
            end
        end
    end
"""
 new=head.replace(b'LOGFILE',logfile.encode()).replace(b'\n',nl)+cur.replace(anchor,anchor[:-3]+block.replace(b'LOGFILE',logfile.encode()).replace(b'\n',nl)+b'end',1);base.mkdir(parents=True,exist_ok=True);assert not old.exists();old.write_bytes(cur);meta.write_text(json.dumps({'before':sha(cur),'after':sha(new)},indent=2)+'\n',encoding='utf-8');atomic(path,new);print('GBOX offline probe installed')
if __name__=='__main__':main()
