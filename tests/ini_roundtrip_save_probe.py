#!/usr/bin/env python3
"""Dev-only save/reload of dedicated live GBOX and actual custom_data."""
from pathlib import Path
import argparse,json,re
from ini_string_runtime_probe import atomic,sha,ROOT
BACKUP=ROOT/'.local/ini-roundtrip-save-probe'
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',required=True,type=Path);p.add_argument('--mode',choices=('save','load'),required=True);p.add_argument('--tag',required=True);p.add_argument('--save',required=True);g=p.add_mutually_exclusive_group(required=True);g.add_argument('--apply',action='store_true');g.add_argument('--restore',action='store_true');a=p.parse_args();dev=a.game_root.resolve(strict=True)
 if not dev.name.casefold().endswith(' dev') or not all(re.fullmatch(r'[A-Za-z0-9_-]+',v) for v in (a.tag,a.save)):raise ValueError('dev and safe names only')
 path=(dev/'gamedata/scripts/binders/bind_actor.script').resolve(strict=True);assert path.is_relative_to(dev/'gamedata');cur=path.read_bytes();base=BACKUP/a.tag;old=base/path.name;meta=base/'hashes.json'
 if a.restore:
  m=json.loads(meta.read_text(encoding='utf-8'));b=old.read_bytes();assert sha(b)==m['before'] and sha(cur) in (m['after'],m['before']);atomic(path,b);assert path.read_bytes()==b;print('Save/load probe restored, hash verified');return
 logfile=f'_appdata_ixray_/op22_{a.tag}.probe';save=dev/'_appdata_ixray_/savedgames'/(a.save+'.scop');assert not (dev/logfile).exists();nl=b'\r\n' if b'\r\n' in cur else b'\n';anchor=b'\tamk.oau_watchdog = 0'+nl+b'\tamk.oau_reason=""'+nl+b'end';assert cur.count(anchor)==1
 if a.mode=='save':
  assert not save.exists(), 'Choose unique test save'
  body=r"""
        if __op22_save_count==500 then
            local sim=alife(); local actor=db.actor
            local obj=assert(sim:create("arc_art_box_8basic",actor:position(),actor:level_vertex_id(),actor:game_vertex_id(),actor:id()))
            __op22_save_id=obj.id
        elseif __op22_save_id and not __op22_save_done then
            local client=level.object_by_id(__op22_save_id)
            if client then
                local binder=client:binded_object()
                if binder and binder.loaded then
                    local obj=assert(alife():object(__op22_save_id))
                    obj:set_ini_lua_string("[op22_save_probe]\nvalue=before\n")
                    local data=obj:get_ini_lua_table();data.op22_save_probe.value="persisted";data.op22_save_probe.number=12.25;obj:set_ini_lua_table(data)
                    assert(obj:get_ini_lua_table().op22_save_probe.value=="persisted")
                    assert(binder:PushItem("af_medusa",0.5,0.03));binder:save(net_packet())
                    local packet=net_packet();assert(client:get_gbox()):get_user_data(packet)
                    assert(packet:r_stringZ()=="af_medusa" and math.abs(packet:r_float()-0.5)<0.0001 and math.abs(packet:r_float()-0.03)<0.0001 and packet:r_eof())
                    local f=assert(io.open("LOGFILE","a")); f:write("save object id="..obj.id.."\n"); f:close()
                    __op22_save_done=true
                    get_console():execute("save SAVENAME")
                    local f=assert(io.open("LOGFILE","a")); f:write("save requested\n"); f:close()
                end
            end
        end
"""
 else:
  assert save.exists();save_log=dev/'_appdata_ixray_'/f'op22_{a.save}_save.probe';assert save_log.exists();oid=re.search(r'save object id=(\d+)',save_log.read_text(encoding='utf-8')).group(1)
  body=r"""
        if __op22_save_count>=100 and not __op22_save_done then
            local sim=alife(); local obj=assert(sim:object(OBJECTID),"missing saved probe entity")
            local client=level.object_by_id(OBJECTID)
            if client then
                local binder=client:binded_object()
                if binder and binder.loaded then
                    local data=obj:get_ini_lua_table();assert(data.op22_save_probe.value=="persisted" and data.op22_save_probe.number=="12.250000","INI table persistence mismatch")
                    assert(obj:spawn_ini():r_string("op22_save_probe","value")=="persisted")
                    local packet=net_packet();assert(client:get_gbox()):get_user_data(packet)
                    assert(packet:r_stringZ()=="af_medusa" and math.abs(packet:r_float()-0.5)<0.0001 and math.abs(packet:r_float()-0.03)<0.0001 and packet:r_eof(),"GBOX payload persistence mismatch")
                    assert(binder:PopItem("af_medusa"));binder:save(net_packet())
                    __op22_save_done=true
                    local f=assert(io.open("LOGFILE","a")); f:write("saved object id=OBJECTID INI custom data and real client GBOX payload persisted and parsed correctly\n"); f:close()
                end
            end
        end
""".replace('OBJECTID',oid)
 # Test only a unique dedicated dev save; do not skip any original update code.
 block=('\n    __op22_save_count=__op22_save_count+1\n'+body+'\n').replace('LOGFILE',logfile).replace('SAVENAME',a.save).encode().replace(b'\n',nl)
 new=b'local __op22_save_count=0; local __op22_save_id=nil; local __op22_save_done=false'+nl+cur.replace(anchor,anchor[:-3]+block+b'end',1);base.mkdir(parents=True,exist_ok=True);assert not old.exists();old.write_bytes(cur);meta.write_text(json.dumps({'before':sha(cur),'after':sha(new)},indent=2)+'\n',encoding='utf-8');atomic(path,new);print('Save/load probe installed')
if __name__=='__main__':main()
