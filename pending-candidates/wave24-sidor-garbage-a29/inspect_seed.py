#!/usr/bin/env python3
"""Read-only preflight for a genuine post-Miner Cordon save, no launch/no writes.
Requires explicit DEV .scop and existing verified LZO DLL; actual level and prior natural route still require runtime receipt.
"""
from pathlib import Path
import argparse,hashlib,json,math,struct,sys
R=Path(__file__).resolve().parents[2];sys.path.insert(0,str(R/'tests'))
from audit_save_envelope import decoder,decode,chunks,inspect,need
from audit_npc_weapon_ownership import parse_spawn
GATES=('x_first_run','zvezdochet_talk_start','kordon_doctor_dialog_start','arhara_shaxter_start','open_door_sidor','esc_kill_bandits_quest_kill','tutorial_wounded_give_info','escape_trader_sidor','esc_serious_talk','escape_blockpost_case_done','agroprom_military_case','esc_find_railroad_passage_start')
def snapshot(path,lzo):
    path=path.resolve(strict=True)
    need(path.suffix.lower()=='.scop' and path.parent.name=='savedgames' and any(x.name.casefold().endswith(' dev') for x in path.parents),'explicit DEV save required')
    raw=path.read_bytes();sha=hashlib.sha256(raw).hexdigest();data=decode(raw,lzo);inspect(data);top=chunks(data)
    # CALifeRegistryContainer::save first m_info_portions map in REGISTRY_CHUNK_DATA 0x9.
    # object_saver.h writes u32 count, pair key u16, vector u32 count, INFO_DATA Zstr/u64 time.
    off,n=top[9];reg=data[off:off+n];count=struct.unpack_from('<I',reg)[0];need(count<=100000,'info registry count');pos=4;actorset=set();owners=set()
    for _ in range(count):
        need(pos+6<=len(reg),'truncated info registry')
        owner,k=struct.unpack_from('<HI',reg,pos);pos+=6;need(owner not in owners and k<=100000,'duplicate/oversized info owner');owners.add(owner)
        entries=[]
        for _ in range(k):
            end=reg.find(b'\0',pos,min(pos+512,len(reg)));need(end>=pos and end+9<=len(reg),'unterminated info or timestamp');entries.append(reg[pos:end]);pos=end+9
        if owner==0:actorset=set(entries)
    off,n=top[2];obj=data[off:off+n];count=struct.unpack_from('<I',obj)[0];pos=4;actor=None;sidor=[];changers=[];items=[];targets=[]
    for _ in range(count):
        n=struct.unpack_from('<H',obj,pos)[0];pos+=2;pkt=obj[pos:pos+n];pos+=n;n=struct.unpack_from('<H',obj,pos)[0];pos+=2;upd=obj[pos:pos+n];pos+=n
        record=parse_spawn(pkt,upd);a=pkt.find(b'\0',2);b=pkt.find(b'\0',a+1)
        if record.parent==0 and record.section=='esc_wounded_flash':items.append(record.id)
        if record.section not in ('actor','level_changer','space_restrictor','smart_terrain','m_trader'):continue
        if record.section=='space_restrictor' and record.name not in ('gar_seryi_factory_0000','gar_seryi_factory_tips','agr_krot_combat_trigger'):continue
        if record.section=='smart_terrain' and record.name not in ('gar_seryi_bandits','gar_hellcar_group','agr_factory_hold'):continue
        if record.section=='m_trader' and record.name!='escape_trader':continue
        xyz=struct.unpack_from('<3f',pkt,b+3);need(all(math.isfinite(x) for x in xyz),'nonfinite position');o=b+1+2+24;fields=struct.unpack_from('<9H',pkt,o);o+=18+fields[-1]+4;state=pkt[o:]
        graph,dist,control,node,flags=struct.unpack_from('<HfIII',state);end=state.find(b'\0',18);need(end>=18 and end+9<=len(state),'bad ALife base state');sid,ss=struct.unpack_from('<II',state,end+1)
        row={'id':record.id,'name':record.name,'section':record.section,'spawn_id':record.spawn_id,'story_id':sid,'spawn_story_id':ss,'graph':graph,'node':node,'position':[round(x,3) for x in xyz]}
        if record.id==0 and record.section=='actor':
            hp=struct.unpack_from('<f',upd,2)[0];need(math.isfinite(hp),'bad actor health');actor={**row,'health':hp}
        if record.section=='level_changer' and sid in (91,191,192,193,11504,11505):changers.append(row)
        if record.section=='m_trader':sidor.append(row)
        if record.section in ('space_restrictor','smart_terrain'):targets.append(row)
    need(pos==len(obj) and actor and len(sidor)==1,'invalid actor/Sidor registry')
    need(hashlib.sha256(path.read_bytes()).hexdigest()==sha,'source changed while reading')
    flags={x:x.encode() in actorset for x in GATES}
    sid91=[x for x in changers if x['story_id']==91]
    if not flags['x_first_run']:verdict='INITIAL_SAVE_NOT_GATE'
    elif not flags['arhara_shaxter_start']:verdict='MINER_PREREQUISITE_NOT_PROVEN'
    elif not flags['open_door_sidor']:verdict='SIDOR_DOOR_PREREQUISITE_PENDING'
    elif not flags['esc_serious_talk']:verdict='SIDOR_WOUNDED_FLASH_HANDIN_REQUIRED'
    elif flags['escape_blockpost_case_done']:verdict='ORIGINAL_DIALOG_OUTER_GATE_FALSE'
    elif flags['agroprom_military_case']:verdict='ALREADY_GRANTED_TRANSITION_ONLY_IF_VALID'
    elif sid91:verdict='SID91_ALREADY_PRESENT_INVESTIGATE_NOT_CREATE'
    else:verdict='STATIC_GATES_READY_VERIFY_REAL_A28_RETURN_AND_NATIVE_LEVEL'
    return {'path':str(path),'sha256':sha,'registry_objects':count,'actor_info_count':len(actorset),'actor':actor,'sidor':sidor[0],'flags':flags,'esc_wounded_flash_actor_ids':items,'changers':changers,'targets':targets,'verdict':verdict,'limitations':'Graph ID and info portions alone do not prove genuine a28 progression or current native level; check actual receipt, original effects, client and HUD.'}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--save',required=True,type=Path,action='append');p.add_argument('--lzo-dll',required=True,type=Path);a=p.parse_args()
    f=decoder(a.lzo_dll.resolve(strict=True));print(json.dumps([snapshot(x,f) for x in a.save],ensure_ascii=True,indent=2))
if __name__=='__main__':main()
