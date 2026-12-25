#!/usr/bin/env python3
"""Read-only IX v6 registry-chunk parser for native safe map hint. No gameplay, no save edits."""
from pathlib import Path
import argparse,hashlib,json,re,struct,sys
R=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(R/'tests'))
from audit_save_envelope import decoder,decode,inspect,chunks,need
H=lambda b:hashlib.sha256(b).hexdigest()
SEED_SHA='88b691d1b99f849283d31b03549ccd0803f154fef389a941bb109a08128081b9'
LZO_SHA='98d9c51e17402c8b0c04b91d0879915f92fc4f15bb6f9dade1c666f8153eec8b'
SPOT=b'habar_location_safe'
ALIAS='_appdata_ixray_wave28_safestorage_a59'
FLAG_SERIALIZABLE=1
FLAG_HINT_ENABLED=1<<7
FLAG_USER=1<<8
MAX_COUNT=65536
MAX_STRING=1024*1024

class Cursor:
    def __init__(self,data):
        self.data=data;self.pos=0
    def take(self,n):
        need(0<=n<=len(self.data)-self.pos,f'truncated registry cursor {self.pos}, need {n}')
        raw=self.data[self.pos:self.pos+n];self.pos+=n;return raw
    def u(self,n):
        return int.from_bytes(self.take(n),'little')
    def count(self,minbytes=1):
        n=self.u(4);need(n<=MAX_COUNT and n*minbytes<=len(self.data)-self.pos,
            f'implausible registry count {n} at {self.pos-4}')
        return n
    def z(self):
        stop=self.data.find(b'\0',self.pos,min(len(self.data),self.pos+MAX_STRING+1))
        need(stop>=self.pos,f'missing/bounded stringZ at {self.pos}')
        value=self.data[self.pos:stop];self.pos=stop+1;return value

def unique(key,seen,label):
    need(key not in seen,f'duplicate {label} registry key');seen.add(key)

def parse_map_registry(d):
    # CALifeRegistryContainer::save/load, alife_registry_container.cpp:143-169:
    # info -> relations -> game news -> specific character -> map locations.
    # Generic sequential u32 count + serialized map pair:
    # object_saver.h:49-68, 87-115; INFO_DATA::save InfoPortion.cpp:21-24;
    # RELATION_DATA::save relation_registry.cpp:42-45;
    # GAME_NEWS_DATA::save game_news.cpp:28-37; _TIME_ID u64, alife_space.h:46.
    c=Cursor(d);boundaries={};seen=set();n=c.count(6)
    for _ in range(n):
        unique(c.u(2),seen,'info')
        for _ in range(c.count(9)):c.z();c.take(8)
    boundaries['info']={'groups':n,'end':c.pos}
    seen=set();n=c.count(10)
    for _ in range(n):
        unique(c.u(2),seen,'relations')
        keys=set()
        for _ in range(c.count(6)):unique(c.u(2),keys,'personal relation');c.take(4)
        keys=set()
        for _ in range(c.count(8)):unique(c.u(4),keys,'community relation');c.take(4)
    boundaries['relations']={'groups':n,'end':c.pos}
    seen=set();n=c.count(6)
    for _ in range(n):
        unique(c.u(2),seen,'news')
        for _ in range(c.count(28)):
            need(c.u(1) in (0,1),'invalid news kind');c.z();c.z();c.take(8);c.z();c.take(16)
    boundaries['news']={'groups':n,'end':c.pos}
    seen=set();n=c.count(5)
    for _ in range(n):
        unique(c.z(),seen,'specific character');c.take(4)
    boundaries['specific']={'groups':n,'end':c.pos}
    start=c.pos
    # CMapLocationRegistry::save map_manager.cpp:85-106; each actual serialized
    # record: SLocationKey::save:46-54, CMapLocation::save map_location.cpp:859-871.
    group_keys=set();entries=[];n=c.count(6)
    for _ in range(n):
        group=c.u(2);unique(group,group_keys,'map group')
        for _ in range(c.count(11)):
            before=c.pos;oid=c.u(2);spot=c.z();ud=c.u(1);reserved=c.u(1)
            need(spot and ud in (0,1) and reserved==0,'invalid map spot key')
            hint=c.z();flags=c.u(4);task=c.z()
            need(bool(flags&FLAG_SERIALIZABLE),'nonserializable map record saved')
            need(bool(flags&FLAG_USER)==bool(ud),'map user-defined flag disagreement')
            # IsUserDefined extra tail in CMapLocation::save:
            # shared_str level name, Fvector2 x/y (8), GameGraph::_GRAPH_ID u16.
            if ud:c.z();c.take(8);c.take(2)
            entries.append(dict(group=group,id=oid,spot=spot,user=ud,reserved=reserved,
              hint=hint,flags=flags,owner_task=task,start=before,end=c.pos))
    end=c.pos
    # Next serialized registry is game tasks; inspect exact count boundary without
    # making a full task/remaining registry claim.
    task_count=c.count(6)
    boundaries['map']={'groups':n,'records':len(entries),'start':start,'end':end,'next_task_groups':task_count}
    return entries,boundaries

def snapshot(path,dll,expected_sha):
    path=path.resolve(strict=True)
    need(path.name.endswith('.scop') and path.parent.name=='savedgames' and
        any(x.name.casefold().endswith(' dev') for x in path.parents),'explicit DEV native save only')
    need(H(dll.read_bytes())==LZO_SHA,'exact actual LZO decoder mismatch')
    blob=path.read_bytes();sha=H(blob);need(sha==expected_sha,'exact native save SHA mismatch')
    data=decode(blob,decoder(dll));envelope=inspect(data);top=chunks(data)
    need(9 in top,'missing exact REGISTRY_CHUNK_DATA 0x9')
    off,size=top[9];entries,boundaries=parse_map_registry(data[off:off+size])
    need(H(path.read_bytes())==sha,'native save changed during read')
    return entries,{'path':str(path),'sha256':sha,'bytes':len(blob),'objects':envelope['objects'],
       'registry_chunk':9,'registry_offset':off,'registry_bytes':size,'boundaries':boundaries}

def target_record(entries,oid,raw):
    matches=[r for r in entries if r['id']==oid and r['spot']==SPOT]
    need(len(matches)==1,f'exact same safe ID/type map count {len(matches)}')
    r=matches[0]
    need(r['group']==1 and r['user']==0 and r['reserved']==0,'native safe must be original non-user spot in group1')
    need((r['flags']&(FLAG_SERIALIZABLE|FLAG_HINT_ENABLED|FLAG_USER))==(FLAG_SERIALIZABLE|FLAG_HINT_ENABLED),
       'native safe map flags not serializable+hint')
    need(r['hint']==raw and raw and b'\0' not in raw,'actual native m_hint bytes differ from original argument trace')
    return {'group':r['group'],'id':r['id'],'spot_type':r['spot'].decode('ascii'),
       'user_defined':r['user'],'reserved':r['reserved'],'flags':r['flags'],
       'serializable':True,'hint_enabled':True,'owner_task_hex':r['owner_task'].hex(),
       'raw_hint_hex':r['hint'].hex(),'raw_len':len(r['hint']),'raw_sha256':H(r['hint']),
       'registry_record_offset':r['start'],'registry_record_end':r['end']}

def parse_trace(probe,direction,safe_id,expected_probe_sha,save_bytes):
    # Updated exact marker format must be sealed before accepting an actual run.
    # Only ASCII structured log lines; no decode/re-encode of original map payload.
    probe=probe.resolve(strict=True)
    data=probe.read_bytes();need(H(data)==expected_probe_sha,'exact terminal probe SHA mismatch')
    markers=[]
    for line in data.splitlines():
        if line.startswith(b'A58_NATIVE_ORIGINAL_MAP_HINT_ELIGIBILITY '):
            pairs=re.findall(rb'([a-zA-Z0-9_]+)=([^ \t\r\n]+)',line);fields=dict(pairs)
            need(len(fields)==len(pairs),'ambiguous repeated trace field')
            if fields.get(b'direction')==direction.encode():
                markers.append(fields)
    need(len(markers)==1,'exact direction-scoped original map hint marker missing or repeated')
    f=markers[0]
    need(f.get(b'storage')==str(safe_id).encode() and f.get(b'spot_type')==SPOT,
         'trace safe ID/type mismatch')
    h=f.get(b'raw_arg_hex',b'')
    need(h and len(h)%2==0 and re.fullmatch(rb'[a-f0-9]+',h),'invalid actual raw_arg_hex')
    raw=bytes.fromhex(h.decode('ascii'));need(0<len(raw)<=4096 and f.get(b'raw_arg_len')==str(len(raw)).encode(),'hint length/truncation mismatch')
    need(f.get(b'native_spot_count')==b'1' and f.get(b'raw_arg_expected')==b'true' and f.get(b'original_map_call_completed')==b'true' and f.get(b'raw_packet_verification_required')==b'true','actual original map eligibility/expected argument unconfirmed')
    # The named save must be authentic, completed and exact native bytes on disk.
    name=b'safe_probe_post' if direction=='deposit' else b'safe_probe_withdrawn'
    request=b'NATIVE_NAMED_SAVE_REQUEST '+name
    pub=(b'DEPOSIT_SAVE_PUBLISHED bytes=' if direction=='deposit' else b'COLD_WITHDRAW_SAVE_PUBLISHED bytes=')+str(save_bytes).encode()+b' '
    need(sum(l==request for l in data.splitlines())==1 and sum(l.startswith(pub) for l in data.splitlines())==1,'actual named save request/publication not unique')
    expected_name=bytes([221,237,229,240,227,229,242,232,247,229,241,234,232,233,32,237,224,239,232,242,238,234,32,34,78,111,110,32,83,116,111,112,34])
    if direction=='deposit':need(raw.count(expected_name)==1,'actual original full translated item not unique')
    need(H(probe.read_bytes())==H(data),'native trace changed during read')
    return raw,H(data)

def main():
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('--save',required=True,type=Path);a.add_argument('--lzo-dll',required=True,type=Path)
    a.add_argument('--expected-save-sha',required=True);a.add_argument('--probe',type=Path)
    a.add_argument('--safe-id',type=int);a.add_argument('--direction',choices=('deposit','withdraw'))
    a.add_argument('--expected-probe-sha')
    a.add_argument('--audit-only',action='store_true',help='bounded structural audit, not fixture PASS')
    v=a.parse_args();need(re.fullmatch('[a-f0-9]{64}',v.expected_save_sha),'exact SHA required')
    rows,result=snapshot(v.save,v.lzo_dll.resolve(strict=True),v.expected_save_sha)
    if v.audit_only:
        result.update(status='STRUCTURAL_MAP_REGISTRY_AUDIT_ONLY',records=len(rows),
            safe_records=sum(r['spot']==SPOT for r in rows))
    else:
        need(v.probe and v.safe_id and 0<v.safe_id<65535 and v.direction,'actual proof requires probe, safe ID, direction')
        need(v.expected_probe_sha and re.fullmatch('[a-f0-9]{64}',v.expected_probe_sha),'exact terminal probe SHA required')
        need(v.save.resolve().parent.parent==v.probe.resolve().parent and v.probe.parent.name==ALIAS and v.probe.name=='op22_a34_storage.probe','exact A58 save/probe aliases differ')
        need(v.save.name==('safe_probe_post.scop' if v.direction=='deposit' else 'safe_probe_withdrawn.scop'),'wrong named save')
        raw,trace_sha=parse_trace(v.probe,v.direction,v.safe_id,v.expected_probe_sha,result['bytes'])
        result.update(status='PASS_NATIVE_SERIALIZED_SAFE_MAP_HINT',direction=v.direction,
          probe_sha256=trace_sha,target=target_record(rows,v.safe_id,raw))
    print(json.dumps(result,ensure_ascii=True,indent=2))
if __name__=='__main__':main()