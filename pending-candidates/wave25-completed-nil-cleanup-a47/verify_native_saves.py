#!/usr/bin/env python3
"""Read-only validation of actual A47 native saves. Never writes or reconstructs packets."""
from pathlib import Path
import argparse,struct,math,hashlib,json,sys
R=Path(__file__).resolve().parents[2];sys.path.insert(0,str(R/'tests'))
from audit_save_envelope import decoder,decode,inspect,chunks,need
from audit_npc_weapon_ownership import parse_spawn
SID=32025047
INI=b"[logic]\nactive = sr_idle\n[sr_idle]\non_actor_inside = sr_idle@wait_outside %=op22_restrictorprobe_a47.on_enter%\n[sr_idle@wait_outside]\non_actor_outside = nil %=op22_restrictorprobe_a47.on_exit%"
def snapshot(path,lzo):
    raw=path.read_bytes();sha=hashlib.sha256(raw).hexdigest();data=decode(raw,lzo);inspect(data);top=chunks(data)
    off,n=top[2];obj=data[off:off+n];count=struct.unpack_from('<I',obj)[0];pos=4;found=[];records={};inventory=[];actor=None
    for _ in range(count):
        n=struct.unpack_from('<H',obj,pos)[0];pos+=2;pkt=obj[pos:pos+n];pos+=n;n=struct.unpack_from('<H',obj,pos)[0];pos+=2;upd=obj[pos:pos+n];pos+=n
        record=parse_spawn(pkt,upd);need(record.id not in records,'duplicate registry ID');records[record.id]=record.section
        if record.parent==0:inventory.append((record.id,record.section))
        if record.section not in ('actor','space_restrictor'):continue
        a=pkt.find(b'\0',2);b=pkt.find(b'\0',a+1);xyz=struct.unpack_from('<3f',pkt,b+3)
        need(all(math.isfinite(x) for x in xyz),'invalid position')
        o=b+1+2+24;fields=struct.unpack_from('<9H',pkt,o);o+=18+fields[-1]+4;state=pkt[o:]
        if record.id==0 and record.section=='actor':
            hp=struct.unpack_from('<f',upd,2)[0];need(math.isfinite(hp),'invalid health');actor={'position':xyz,'health':hp}
        if record.section!='space_restrictor':continue
        graph,dist,control,node,flags=struct.unpack_from('<HfIII',state);end=state.find(b'\0',18)
        need(end>=18 and end+9<=len(state),'invalid restrictor base');story,spawn_story=struct.unpack_from('<II',state,end+1)
        ini=state[18:end]
        if story!=SID and b'op22_restrictorprobe_a47' not in ini:continue
        need(story==SID and ini==INI,'story or INI mismatch')
        tail=state[end+9:];need(len(tail)==19,'restrictor tail size')
        c,typ,x,y,z,rad,rt=struct.unpack('<BBffffB',tail)
        need(c==1 and typ==0 and abs(x)<.0001 and abs(y)<.0001 and abs(z)<.0001 and abs(rad-.22)<.0001,'restrictor shape mismatch')
        found.append(dict(id=record.id,story=story,spawn_story=spawn_story,graph=graph,node=node,position=xyz,radius=rad,restrictor_type=rt,exact_ini=True))
    need(pos==len(obj) and actor,'object registry count/actor')
    need(hashlib.sha256(path.read_bytes()).hexdigest()==sha,'source changed while reading')
    return {'sha256':sha,'count':count,'actor':actor,'inventory':sorted(inventory),'test_objects':found},records
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',required=True,type=Path);p.add_argument('--lzo-dll',required=True,type=Path);a=p.parse_args()
    dev=a.game_root.resolve(strict=True);need(dev.name.casefold().endswith(' dev'),'DEV root only')
    saves=(dev/'_appdata_ixray_wave25_restrictorprobe_a47/savedgames').resolve(strict=True);need(saves.is_relative_to(dev),'isolated A47 only')
    f=decoder(a.lzo_dll.resolve(strict=True));before,breg=snapshot(saves/'op22_a47_pending.scop',f);after,areg=snapshot(saves/'op22_a47_released.scop',f)
    need(len(before['test_objects'])==1 and len(after['test_objects'])==0,'test object must exist exactly once before and absent after')
    oid=before['test_objects'][0]['id'];need(oid not in areg,'postrelease native ID still present or reused; investigate')
    need(before['inventory']==after['inventory'],'actor actual ownership changed')
    need(math.dist(before['actor']['position'],after['actor']['position'])<=1.35,'actor movement exceeds authorized bound')
    print(json.dumps({'status':'PASS actual native before/after saves object/shape/INI/story present then absent, actor ownership stable','before':before,'after':after,'limitations':'Runtime probe independently required for actual native sr_idle entry/exit callback, release once, client online lifecycle. No cold reload proof.'},indent=2))
if __name__=='__main__':main()
