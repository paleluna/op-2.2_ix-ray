#!/usr/bin/env python3
"""Verify native game_object:is_artefact predicate against real item and actor in dev."""
from pathlib import Path
import argparse,json
from ini_string_runtime_probe import atomic,sha,ROOT
BACKUP=ROOT/'.local/is-artefact-runtime-probe'
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',required=True,type=Path);g=p.add_mutually_exclusive_group(required=True);g.add_argument('--apply',action='store_true');g.add_argument('--restore',action='store_true');a=p.parse_args();dev=a.game_root.resolve(strict=True)
 if not dev.name.casefold().endswith(' dev') or not (dev/'bin_ixray_isartefact').is_dir():raise ValueError('dev only')
 path=(dev/'gamedata/scripts/binders/bind_actor.script').resolve(strict=True);assert path.is_relative_to(dev/'gamedata');cur=path.read_bytes();old=BACKUP/path.name;meta=BACKUP/'hashes.json'
 if a.restore:
  m=json.loads(meta.read_text(encoding='utf-8'));b=old.read_bytes();assert sha(b)==m['before'] and sha(cur) in (m['after'],m['before']);atomic(path,b);assert path.read_bytes()==b;print('Is artefact probe restored, hash verified');return
 assert not (dev/'_appdata_ixray_/op22_is_artefact_probe.log').exists();nl=b'\r\n' if b'\r\n' in cur else b'\n';anchor=b'\tamk.oau_watchdog = 0'+nl+b'\tamk.oau_reason=""'+nl+b'end';assert cur.count(anchor)==1
 head=br"""local __op22_art_n=0
local __op22_art_id=nil
local __op22_art_done=false
local function __op22_art_mark(s)
    local f=assert(io.open("_appdata_ixray_/op22_is_artefact_probe.log","a")); f:write(s.."\n"); f:close()
end
"""
 block=br"""
    __op22_art_n=__op22_art_n+1
    if __op22_art_n==1 or __op22_art_n==10 or __op22_art_n==100 or __op22_art_n==500 or __op22_art_n%1000==0 then
        __op22_art_mark("completed actor updates="..__op22_art_n.." time="..time_global())
    end
    if __op22_art_n==100 then
        local actor=db.actor
        assert(actor:is_artefact()==false,"actor should not classify as artefact")
        local obj=assert(alife():create("af_medusa",actor:position(),actor:level_vertex_id(),actor:game_vertex_id(),actor:id()))
        __op22_art_id=obj.id
    elseif __op22_art_id and not __op22_art_done then
        local item=level.object_by_id(__op22_art_id)
        if item then
            assert(item:is_artefact()==true,"actual artefact not classified")
            __op22_art_done=true
            __op22_art_mark("actual af_medusa=true, actor=false; exact bool")
            local obj=alife():object(__op22_art_id)
            if obj then alife():release(obj) end
        end
    end
"""
 new=head.replace(b'\n',nl)+cur.replace(anchor,anchor[:-3]+block.replace(b'\n',nl)+b'end',1);BACKUP.mkdir(parents=True,exist_ok=True);assert not old.exists() or old.read_bytes()==cur;old.write_bytes(cur);meta.write_text(json.dumps({'before':sha(cur),'after':sha(new)},indent=2)+'\n',encoding='utf-8');atomic(path,new);print('Is artefact probe installed')
if __name__=='__main__':main()
