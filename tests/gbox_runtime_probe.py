#!/usr/bin/env python3
"""Dev-only GBOX server data and real client binder round-trip, without substituting item classes."""
from pathlib import Path
import argparse,json
from ini_string_runtime_probe import atomic,sha,ROOT
BACKUP=ROOT/'.local/gbox-runtime-probe'
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',required=True,type=Path);g=p.add_mutually_exclusive_group(required=True);g.add_argument('--apply',action='store_true');g.add_argument('--restore',action='store_true');a=p.parse_args();dev=a.game_root.resolve(strict=True)
 if not dev.name.casefold().endswith(' dev') or not (dev/'bin_ixray_gbox').is_dir():raise ValueError('dev only')
 path=(dev/'gamedata/scripts/binders/bind_actor.script').resolve(strict=True);assert path.is_relative_to(dev/'gamedata');cur=path.read_bytes();old=BACKUP/path.name;meta=BACKUP/'hashes.json'
 if a.restore:
  m=json.loads(meta.read_text(encoding='utf-8'));b=old.read_bytes();assert sha(b)==m['before'] and sha(cur) in (m['after'],m['before']);atomic(path,b);assert path.read_bytes()==b;print('GBOX probe restored, hash verified');return
 assert not (dev/'_appdata_ixray_/op22_gbox_after_packetinit.log').exists();nl=b'\r\n' if b'\r\n' in cur else b'\n';anchor=b'\tamk.oau_watchdog = 0'+nl+b'\tamk.oau_reason=""'+nl+b'end';assert cur.count(anchor)==1
 head=br"""local __op22_gbox_count=0
local __op22_gbox_id=nil
local __op22_gbox_done=false
local function __op22_gbox_mark(s)
    local f=assert(io.open("_appdata_ixray_/op22_gbox_after_packetinit.log","a")); f:write(s.."\n"); f:close()
end
"""
 block=br"""
    __op22_gbox_count=__op22_gbox_count+1
    if __op22_gbox_count==1 or __op22_gbox_count==10 or __op22_gbox_count==100 or __op22_gbox_count==500 or __op22_gbox_count%1000==0 then
        __op22_gbox_mark("completed actor updates="..__op22_gbox_count.." time="..time_global())
    end
    if __op22_gbox_count==100 then
        local sim=alife()
        local actor=db.actor
        local live=assert(sim:create("arc_art_box_8basic",actor:position(),actor:level_vertex_id(),actor:game_vertex_id(),actor:id()))
        __op22_gbox_id=live.id
        __op22_gbox_mark("requested live container id="..live.id)
    elseif __op22_gbox_id and not __op22_gbox_done then
        local client=level.object_by_id(__op22_gbox_id)
        if client then
            local binder=client:binded_object()
            if binder and binder.loaded then
                local box=assert(client:get_gbox())
                local packet=net_packet();box:get_user_data(packet);assert(packet:r_eof())
                assert(binder:PushItem("af_medusa",0.5,0.03))
                local fresh_size=net_packet():w_tell(); local packed_size=binder:pack_user_data():w_tell()
                __op22_gbox_mark("before save: binder.saved="..tostring(binder.saved).." fresh packet size="..fresh_size.." binder payload bytes="..packed_size)
                assert(fresh_size==0 and packed_size==18,"GBOX fresh/packed packet size mismatch")
                for i=1,16 do assert(net_packet():w_tell()==0,"fresh net_packet is not empty") end
                binder:save(net_packet())
                local out=net_packet();box:get_user_data(out)
                __op22_gbox_mark("after save: binder.saved="..tostring(binder.saved).." size="..out:w_tell().." pos="..out:r_tell())
                if not out:r_eof() then
                    local sec=out:r_stringZ();local mass=out:r_float();local rad=out:r_float()
                    __op22_gbox_mark("read: section="..tostring(sec).." mass="..tostring(mass).." rad="..tostring(rad).." eof="..tostring(out:r_eof()))
                    assert(sec=="af_medusa" and math.abs(mass-0.5)<0.0001 and math.abs(rad-0.03)<0.0001 and out:r_eof(),"GBOX payload values mismatch")
                else
                    error("GBOX binder wrote an empty payload")
                end
                assert(binder:PopItem("af_medusa"));binder:save(net_packet());box:get_user_data(out);assert(out:r_eof())
                __op22_gbox_done=true;__op22_gbox_mark("actual client ACBinder PushItem/save/PopItem, packet round-trip and clear via authoritative server bridge verified")
            end
        end
    end
"""
 new=head.replace(b'\n',nl)+cur.replace(anchor,anchor[:-3]+block.replace(b'\n',nl)+b'end',1);BACKUP.mkdir(parents=True,exist_ok=True);assert not old.exists() or old.read_bytes()==cur;old.write_bytes(cur);meta.write_text(json.dumps({'before':sha(cur),'after':sha(new)},indent=2)+'\n',encoding='utf-8');atomic(path,new);print('GBOX probe installed')
if __name__=='__main__':main()
