#!/usr/bin/env python3
"""Read-only IX-Ray v6/CSE v137 ALife NPC ownership comparison, scoped to early OP22 quest NPCs.
Pass explicit DEV saves and LZO DLL. No live memory, game launch, save writes, or inferred equip slots.
Same-world comparisons only. IDs are registry identifiers, not permanent cross-new-game identities.
"""
from pathlib import Path
from collections import defaultdict, Counter
from dataclasses import dataclass
import argparse, hashlib, json, math, re, struct
from audit_save_envelope import Invalid, need, decoder, decode, inspect, chunks

GROUP = re.compile(r'^esc_(?:blokpost_(?:soldier[1-9]|commander)|bridge_soldier[1-5](?:_\d+)?|(?:snp_kordon1))$')
HUMAN_SECTIONS = {'stalker', 'stalker_sniper', 'stalker_antisniper', 'snp_kordon1'}

@dataclass(frozen=True)
class Record:
    id: int
    parent: int
    section: str
    name: str
    spawn_id: int
    update: bytes

    def identity(self):
        return self.section, self.name, self.spawn_id

    def fields(self):
        return {'id': self.id, 'parent': self.parent, 'section': self.section, 'name': self.name, 'spawn_id': self.spawn_id}


def parse_spawn(pkt, upd):
    # CSE_Abstract::Spawn_Write, xrServer_Object_Base.cpp:194; STATE size includes own u16.
    need(len(pkt) >= 2 and struct.unpack_from('<H', pkt)[0] == 1, 'bad M_SPAWN')
    need(len(upd) >= 2 and struct.unpack_from('<H', upd)[0] == 0, 'bad M_UPDATE')
    a = pkt.find(b'\0', 2, min(len(pkt), 66))
    need(a > 2, 'invalid section Z-string')
    b = pkt.find(b'\0', a+1, min(len(pkt), a+257))
    need(b >= a+1, 'invalid name Z-string')
    sec = pkt[2:a].decode('ascii', 'backslashreplace')
    name = pkt[a+1:b].decode('cp1251', 'replace')
    off = b+1+2+24 # game id, RP, position vec3, angle vec3
    need(off+18 <= len(pkt), 'truncated fixed CSE header')
    respawn, oid, parent, phantom, flags, version, gt, script_version, client_size = struct.unpack_from('<9H', pkt, off)
    need(version == 137, f'unsupported CSE spawn version {version} for ID {oid}; only v137 verified')
    off += 18 + client_size
    need(off+4 <= len(pkt), f'truncated client data or tails for ID {oid}')
    spawn_id, state_size = struct.unpack_from('<2H', pkt, off)
    need(state_size >= 2 and off+2+state_size == len(pkt), f'CSE STATE size mismatch for ID {oid}')
    return Record(oid,parent,sec,name,spawn_id,upd)


def parse_data(data):
    envelope = inspect(data)
    off, size = chunks(data)[2]
    obj = data[off:off+size]; count = struct.unpack_from('<I',obj)[0]; pos=4; records={}
    for _ in range(count):
        n=struct.unpack_from('<H',obj,pos)[0]; pos+=2; pkt=obj[pos:pos+n]; pos+=n
        n=struct.unpack_from('<H',obj,pos)[0]; pos+=2; upd=obj[pos:pos+n]; pos+=n
        r=parse_spawn(pkt,upd)
        need(r.id not in records, f'duplicate object ID {r.id}')
        records[r.id]=r
    need(pos==len(obj) and len(records)==envelope['objects'], 'registry count mismatch')
    return records


def read_save(path, lzo):
    path=path.resolve(strict=True)
    need(path.suffix.lower()=='.scop' and any(x.name.casefold().endswith(' dev') for x in path.parents), 'explicit DEV .scop path required')
    blob=path.read_bytes(); digest=hashlib.sha256(blob).hexdigest()
    records=parse_data(decode(blob,lzo))
    need(hashlib.sha256(path.read_bytes()).hexdigest()==digest, 'save changed while reading')
    return {'path':str(path),'sha256':digest,'objects':len(records)}, records


def selected(r):
    # Dynamic sniper has a numbered replacement name but exact section; static NPCs use exact authored name patterns.
    return r.section=='snp_kordon1' or bool(GROUP.fullmatch(r.name))


def health(r):
    # CSE_ALifeHumanStalker::UPDATE_Write -> inherited1 -> creature's UPDATE_Write: fHealth is first float.
    # Guard the class/shape narrowly to avoid interpreting arbitrary entity bytes as health.
    need(r.section in HUMAN_SECTIONS and len(r.update)>=55 and r.update.find(b'\0',54)==len(r.update)-1, f'unsupported scoped human UPDATE layout: {r.section} ID {r.id}, {len(r.update)} bytes')
    value=struct.unpack_from('<f',r.update,2)[0]
    need(math.isfinite(value),f'nonfinite health ID {r.id}')
    return value


def item_kind(section):
    # Section-name classifier only. No inference of physical slots or actual loaded ammo rounds.
    if section.startswith('ammo_'): return 'ammo_object'
    if section.startswith('wpn_addon_'): return 'weapon_addon'
    if section.startswith('wpn_knife'): return 'knife'
    if section.startswith('wpn_binoc'): return 'binocular'
    if section.startswith('wpn_'): return 'firearm_section'
    return None


def report(before, after):
    def children(records):
        d=defaultdict(list)
        for r in records.values():
            if item_kind(r.section): d[r.parent].append(r)
        return d
    bch,ach=children(before),children(after)
    def snapshot(r,ch):
        return {**r.fields(),'health_update':health(r),'owned_items':[{**x.fields(),'kind':item_kind(x.section)} for x in sorted(ch[r.id],key=lambda x:x.id)]}
    def destination(item):
        new=after.get(item.id)
        if new is None: return 'absent_from_post_registry',None
        if new.identity()!=item.identity(): return 'id_reused_or_identity_changed',new.fields()
        return ('same_parent' if new.parent==item.parent else 'moved_to_other_parent'),new.fields()
    rows=[]
    ids=sorted({r.id for r in before.values() if selected(r)} | {r.id for r in after.values() if selected(r)})
    for oid in ids:
        pre,post=before.get(oid),after.get(oid)
        identity_ok=bool(pre and post and pre.identity()==post.identity())
        p=snapshot(pre,bch) if pre and selected(pre) else None
        q=snapshot(post,ach) if post and selected(post) else None
        moved=[]
        if p:
            for item in sorted(bch[oid],key=lambda x:x.id):
                state,dest=destination(item)
                moved.append({'item':{**item.fields(),'kind':item_kind(item.section)},'state':state,'post':dest})
        incoming=[]
        if q:
            for item in sorted(ach[oid],key=lambda x:x.id):
                prev=before.get(item.id)
                if prev and prev.identity()==item.identity() and prev.parent==item.parent: continue
                state='new_id_in_post' if prev is None else ('id_reused_or_identity_changed' if prev.identity()!=item.identity() else 'moved_in_from_other_parent')
                incoming.append({'item':{**item.fields(),'kind':item_kind(item.section)},'state':state,'pre':prev.fields() if prev else None})
        rows.append({'id':oid,'same_identity':identity_ok,'pre':p,'post':q,'pre_item_outcomes':moved,'post_item_incoming':incoming})
    def summary(rows):
        counts=Counter()
        for row in rows:
            if row['same_identity'] and row['pre'] and row['post'] and row['pre']['health_update']>0 and row['post']['health_update']>0:
                counts['alive_same_identity_npcs']+=1
                firearms=[x for x in row['pre_item_outcomes'] if x['item']['kind']=='firearm_section']
                if firearms:
                    counts['alive_npcs_initially_armed']+=1
                    if not any(x['kind']=='firearm_section' for x in row['post']['owned_items']): counts['alive_npcs_no_firearm_section_post']+=1
                for item in firearms: counts['alive_npc_firearm_'+item['state']]+=1
        return dict(counts)
    return {'scope':'authored checkpoint/bridge/quest-sniper only; wpn_/ammo_ section-name ownership, not equipment or ammo rounds','limitations':'absence from post registry is observed, not independent proof of deletion; ID reuse/identity changes reported separately; same-world saves only; ordinary gameplay may legitimately alter inventories','summary':summary(rows),'npcs':rows}


def model_check():
    # Tiny synthetic version/length-only model; actual LZO saves are required for acceptance.
    header=b'\x01\x00stalker\x00esc_bridge_soldier1\x00'+bytes(26)
    def packet(v):return header+struct.pack('<9H',0,1,65535,65535,0,v,0,0,0)+struct.pack('<2H',65535,2)
    upd=b'\0\0'+struct.pack('<f',1.0)+bytes(49)
    r=parse_spawn(packet(137),upd); need(r.id==1 and health(r)==1.0,'v137 model mismatch')
    for bad in (packet(136),packet(138),packet(137)[:-1]):
        try: parse_spawn(bad,upd)
        except Invalid: pass
        else: raise AssertionError('unsupported/truncated model accepted')


def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--pre',type=Path,required=True); p.add_argument('--post',type=Path,required=True); p.add_argument('--lzo-dll',type=Path,required=True);p.add_argument('--expect-retained',action='store_true',help='fail 2 if alive matched NPC loses all firearm sections or pre firearm is absent/identity changed; use only controlled same-world route')
    a=p.parse_args(); model_check(); lzo=decoder(a.lzo_dll.resolve(strict=True)); prem,before=read_save(a.pre,lzo); postm,after=read_save(a.post,lzo); result=report(before,after); result.update(pre_save=prem,post_save=postm,model='v137 accepted, v136/v138/truncated rejected'); print(json.dumps(result,indent=2,ensure_ascii=True))
    s=result['summary']; failures=sum(s.get(k,0) for k in ('alive_npcs_no_firearm_section_post','alive_npc_firearm_absent_from_post_registry','alive_npc_firearm_id_reused_or_identity_changed'))
    if a.expect_retained and (failures or not s.get('alive_npcs_initially_armed',0)): return 2
    return 0

if __name__=='__main__': raise SystemExit(main())
