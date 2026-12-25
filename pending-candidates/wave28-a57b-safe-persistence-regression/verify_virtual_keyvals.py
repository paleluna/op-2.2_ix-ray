#!/usr/bin/env python3
"""Read-only bounded source-matched A54 native MARSHAL virtual storage inspection. Never Lua decode/execute."""
from pathlib import Path
import argparse,collections,hashlib,json,math,re,struct,sys
R=Path(__file__).resolve().parents[2];sys.path.insert(0,str(R/'tests'))
from audit_save_envelope import decoder,decode,inspect,chunks
KNOWN='88b691d1b99f849283d31b03549ccd0803f154fef389a941bb109a08128081b9'
SECTION=b'energy_drink'
class Table:
    def __init__(self): self.values={}
class Parser:
    """lmarshal.c observed data-only types; refuse executable/unsupported tags, no Lua runtime."""
    def __init__(self,b): self.b=b;self.p=0;self.refs=[];self.count=collections.Counter();self.steps=0
    def take(self,n,end):
        assert 0<=n<=end-self.p and end<=len(self.b),('bounds',self.p,n,end)
        q=self.p;self.p+=n;return self.b[q:self.p]
    def u8(self,e):return self.take(1,e)[0]
    def u32(self,e):return struct.unpack('<I',self.take(4,e))[0]
    def value(self,e,depth=0):
        self.steps+=1;assert self.steps<=3_000_000 and depth<=150 and self.p<e
        typ=self.u8(e);self.count[typ]+=1
        if typ==0:return None
        if typ==1:
            v=self.u8(e);assert v in (0,1);return ('lua_boolean',bool(v))
        if typ==3:return struct.unpack('<d',self.take(8,e))[0]
        if typ==4:return self.take(self.u32(e),e)
        if typ==5:
            tag=self.u8(e);self.count[(5,tag)]+=1
            if tag==1:
                i=self.u32(e);assert 1<=i<=len(self.refs);return self.refs[i-1]
            assert tag==2,('unsupported persisted-table callback; never execute',tag)
            n=self.u32(e);f=self.p+n;assert f<=e;t=Table();self.refs.append(t)
            while self.p<f:
                k=self.value(f,depth+1);v=self.value(f,depth+1)
                assert k is not None and (not isinstance(k,float) or math.isfinite(k)) and k not in t.values
                t.values[k]=v
            assert self.p==f;return t
        raise AssertionError(('unsupported executable/userdata/unknown native marshal type; never decode with Lua',typ,self.p))
    def parse(self):
        assert len(self.b)<=64*1024*1024 and self.u8(len(self.b))==0x8e
        t=self.value(len(self.b));assert self.p==len(self.b) and isinstance(t,Table)
        return t

def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def get(t,key):
    assert isinstance(t,Table),('not table',key)
    assert key in t.values,('missing exact key',key)
    return t.values[key]
def table(t):assert isinstance(t,Table);return t.values

def read_op(path,expected,lzo):
    p=path.resolve(strict=True);raw=p.read_bytes();sha=hashlib.sha256(raw).hexdigest();assert sha==expected
    data=decode(raw,lzo);envelope=inspect(data);off,n=chunks(data)[10];b=data[off:off+n];assert len(b)==n and n>=5 and struct.unpack_from('<I',b)[0]==len(b)-4
    parser=Parser(b[4:]);root=parser.parse();op=root
    for k in (b'chunks',b'alife_storage_manager',b'pstor',b'var_value',b'op22_values'):op=get(op,k)
    assert isinstance(op,Table) and h(p)==sha
    return op,{'native_save_sha256':sha,'native_bytes':len(raw),'native_registry_objects':envelope['objects'],'marshal_chunk_bytes':n,'marshal_chunk_sha256':hashlib.sha256(b).hexdigest(),'parsed_values':parser.steps,'parsed_tables':len(parser.refs),'parse_mode':'pure data-only structure; any unsupported executable/persisted type fails closed'}

def registered(op):return table(get(get(op,b'OP2'),b'steal_manager'))
def seedcheck(op):
    d=table(op);assert b'storages' not in d and b'storages_config' not in d and registered(op)=={}
    return {'native_virtual_storages_absent':True,'native_storage_config_absent':True,'registered_original_storage_ids':[]}
def exact_virtual(op,safe,group,filled):
    key=f'storage_{safe}'.encode('ascii');stores=table(get(op,b'storages'));cfgs=table(get(op,b'storages_config'))
    assert set(stores)=={key} and set(cfgs)=={key},('unexpected storage key set',list(stores),list(cfgs))
    assert get(cfgs[key],b'ui_tool')==b'string_ui'
    regs=registered(op);assert 3 in regs and list(table(regs[3]).values())==[float(safe)]
    for k,v in regs.items():
        if k!=3: assert table(v)=={},('unexpected other original storage registration',k)
    items=[]
    for g,entries in table(stores[key]).items():
        assert isinstance(g,float) and math.isfinite(g) and g==int(g)
        for uid,row in table(entries).items():
            assert isinstance(uid,bytes) and len(uid)>0
            assert set(table(row))=={b'section',b'params'}
            assert get(row,b'section')==SECTION
            params=table(get(row,b'params'));assert set(params)=={b'itype',b'condition',b'count'}
            assert g==group and params[b'itype']==group and params[b'condition']==100 and params[b'count']==1
            items.append({'section':SECTION.decode('ascii'),'group':int(g),'itype':int(params[b'itype']),'condition_quantized':int(params[b'condition']),'count':int(params[b'count']),'virtual_uuid_sha256':hashlib.sha256(uid).hexdigest(),'original_native_item_ids_absent':True})
    assert len(items)==(1 if filled else 0)
    return {'physical_safe_id_expected_from_native_packet':safe,'storage_key':key.decode('ascii'),'registered_original_afar_id':safe,'registered_afar_count':1,'original_ui_tool':'string_ui','virtual_items':items,'virtual_tuple_count':len(items),'computed_original_capacity_bytes':len(items)*(len(SECTION)+12)}

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--game-root',required=True,type=Path);ap.add_argument('--lzo-dll',required=True,type=Path);ap.add_argument('--seed-only',action='store_true');ap.add_argument('--deposit-only',action='store_true');ap.add_argument('--expected-post-sha');ap.add_argument('--expected-final-sha');a=ap.parse_args()
    dev=a.game_root.resolve(strict=True);assert dev.name.casefold().endswith(' dev');lzo=decoder(a.lzo_dll.resolve(strict=True));seed=dev/'_appdata_ixray_wave20_globalwnd_a04/savedgames/12334.scop';op,b=read_op(seed,KNOWN,lzo);b.update(seedcheck(op));result={'seed':b}
    if a.seed_only:result['status']='ACTUAL_NATIVE_RAW_VIRTUAL_STORAGE_SEED_EMPTY_PASS';print(json.dumps(result,indent=2));return
    assert a.expected_post_sha and re.fullmatch('[a-f0-9]{64}',a.expected_post_sha);app=dev/'_appdata_ixray_wave28_safestorage_a57b';assert h(app/'savedgames/safe_probe_seed.scop')==KNOWN
    tok=(app/'op22_a34_storage.expect').read_text(encoding='ascii');q=re.fullmatch(r'A34 (\d+) (\d+) (\d+) (\d+)\s*',tok);assert q
    safe,old,wallet,group=map(int,q.groups());assert 0<safe<65535 and old==39196 and group in (6,9)
    p=app/'savedgames/safe_probe_post.scop';op,after=read_op(p,a.expected_post_sha,lzo);after.update(exact_virtual(op,safe,group,True));result['deposit']=after
    if a.deposit_only:result['status']='ACTUAL_NATIVE_RAW_MARSHAL_DEPOSIT_TUPLE_PASS';print(json.dumps(result,indent=2));return
    assert a.expected_final_sha and re.fullmatch('[a-f0-9]{64}',a.expected_final_sha) and a.expected_post_sha!=a.expected_final_sha
    f=app/'savedgames/safe_probe_withdrawn.scop';op,final=read_op(f,a.expected_final_sha,lzo);final.update(exact_virtual(op,safe,group,False));result['withdrawal']=final
    assert h(seed)==KNOWN and h(p)==a.expected_post_sha and h(f)==a.expected_final_sha
    result['status']='ACTUAL_NATIVE_RAW_MARSHAL_DEPOSIT_AND_COLD_WITHDRAW_TUPLE_PASS';print(json.dumps(result,indent=2))
if __name__=='__main__':main()
