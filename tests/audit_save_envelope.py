#!/usr/bin/env python3
'''Read-only structural audit of current IX-Ray v6 envelope + malformed in-memory cases.
This is not a full native deserialization safety proof. No game/build, no files written.
'''
from pathlib import Path
import argparse,ctypes,hashlib,json,re,struct
MAX_INSPECTION=512*1024*1024
NET_LIMIT=16*1024

class Invalid(ValueError): pass
class Unverified(ValueError): pass

def need(ok,msg):
    if not ok: raise Invalid(msg)

def decoder(lzo):
    f=ctypes.CDLL(str(lzo)).lzo1x_decompress_safe
    f.argtypes=[ctypes.c_void_p,ctypes.c_size_t,ctypes.c_void_p,ctypes.POINTER(ctypes.c_size_t),ctypes.c_void_p];f.restype=ctypes.c_int
    return f

def decode(blob,f):
    need(len(blob)>12,'incomplete outer header/compressed payload')
    magic,version,size=struct.unpack_from('<III',blob)
    need(magic==0xffffffff,'bad magic')
    need(version==6,'outer version is not current IX-Ray v6 (no claim of compatible renamed OP .sav)')
    need(size>0,'zero decoded size')
    if size>MAX_INSPECTION: raise Unverified('inspection resource limit; not a claim of corruption')
    b=ctypes.create_string_buffer(size);out=ctypes.c_size_t(size)
    ret=f(blob[12:],len(blob)-12,b,ctypes.byref(out),None)
    need(ret==0 and out.value==size,'invalid/truncated compressed payload or wrong decoded size')
    return b.raw

def chunks(data):
    pos=0;result={}
    while pos<len(data):
        need(len(data)-pos>=8,'truncated chunk header')
        cid,size=struct.unpack_from('<II',data,pos);pos+=8
        need(size<=len(data)-pos,'declared chunk exceeds remaining payload')
        need(cid not in result,'duplicate chunk')
        result[cid]=(pos,size);pos+=size
    return result

def section_name(packet):
    end=packet.find(b'\0',2,min(len(packet),66))
    need(end>2,'missing/empty/overlong section stringZ before string64 read')
    return packet[2:end]

def name_safe(name):
    return bool(name) and not any(x in name for x in b'/\\:*?"<>|^%') and name not in (b'.',b'..') and all(x>=32 for x in name)

def inspect(data):
    top=chunks(data)
    for id in (0,1,2,5,9):need(id in top,f'missing required chunk {id}')
    def get(id):pos,n=top[id];return data[pos:pos+n]
    h=get(0);need(len(h)>=4 and struct.unpack_from('<I',h)[0]==6,'inner version mismatch')
    time=get(5);need(len(time)>=16,'time chunk shorter than u64+2 float')
    if 0xb in top:need(len(get(0xb))==8,'PDA time size mismatch')
    if 0xa in top:
        m=get(0xa);need(len(m)>=4 and struct.unpack_from('<I',m)[0]==len(m)-4,'marshal byte count mismatch')
    spawn=get(1);sub=chunks(spawn);need(0 in sub,'spawn metadata subchunk missing')
    start,n=sub[0];info=spawn[start:start+n];z=info.find(b'\0')
    need(0<z<260 and name_safe(info[:z]),'unsafe or unterminated spawn name')
    obj=get(2);need(len(obj)>=4,'missing object count');count=struct.unpack_from('<I',obj)[0]
    need(0<count<=(len(obj)-4)//8,'impossible object count')
    pos=4;first_section=None;max_spawn=max_update=0
    for i in range(count):
        need(pos+2<=len(obj),'truncated spawn length');n=struct.unpack_from('<H',obj,pos)[0];pos+=2
        need(3<=n<NET_LIMIT and n<=len(obj)-pos,'invalid/oversize/truncated spawn packet length')
        pkt=obj[pos:pos+n];pos+=n;need(struct.unpack_from('<H',pkt)[0]==1,'bad M_SPAWN message');sec=section_name(pkt)
        if i==0:first_section=sec.decode('ascii','replace')
        max_spawn=max(max_spawn,n)
        need(pos+2<=len(obj),'truncated update length');n=struct.unpack_from('<H',obj,pos)[0];pos+=2
        need(2<=n<NET_LIMIT and n<=len(obj)-pos,'invalid/oversize/truncated update packet length')
        pkt=obj[pos:pos+n];pos+=n;need(struct.unpack_from('<H',pkt)[0]==0,'bad M_UPDATE message');max_update=max(max_update,n)
    need(pos==len(obj),'unexpected object chunk trailing bytes')
    return {'top_chunks':{hex(k):v[1] for k,v in top.items()},'objects':count,'first_section':first_section,'max_spawn_packet':max_spawn,'max_update_packet':max_update,'spawn_name':info[:z].decode('ascii','replace'),'status':'structural envelope validated, nested entity/script formats not verified'}

def malformed_cases(blob,data,f):
    tests=[]
    def fail(name,fn,kind=Invalid):
        try:fn()
        except kind as e:tests.append({'case':name,'result':'rejected' if kind is Invalid else 'unverified','reason':str(e)})
        else:raise AssertionError(name+' unexpectedly accepted')
    for length in (0,7,8,11,12):fail('truncated_outer_'+str(length),lambda length=length:decode(blob[:length],f))
    fail('renamed_op_version16',lambda:decode(blob[:4]+struct.pack('<I',16)+blob[8:],f))
    fail('source_size_zero',lambda:decode(blob[:8]+struct.pack('<I',0)+blob[12:],f))
    fail('source_size_resource_limit',lambda:decode(blob[:8]+struct.pack('<I',MAX_INSPECTION+1)+blob[12:],f),Unverified)
    size=len(data)
    fail('declared_size_minus_one',lambda:decode(blob[:8]+struct.pack('<I',size-1)+blob[12:],f))
    fail('declared_size_plus_one',lambda:decode(blob[:8]+struct.pack('<I',size+1)+blob[12:],f))
    fail('compressed_truncated_1',lambda:decode(blob[:-1],f))
    fail('compressed_truncated_half',lambda:decode(blob[:len(blob)//2],f))
    fail('decoded_end_truncated',lambda:inspect(data[:-1]))
    top=chunks(data)
    def mutate(offset,payload):return data[:offset]+payload+data[offset+len(payload):]
    def replace_chunk(cid,contents):off,n=top[cid];return data[:off-4]+struct.pack('<I',len(contents))+contents+data[off+n:]
    def drop(cid):off,n=top[cid];return data[:off-8]+data[off+n:]
    fail('oversize_top_chunk',lambda:inspect(mutate(4,struct.pack('<I',0xffffffff))))
    fail('duplicate_header_chunk',lambda:inspect(data+struct.pack('<II',0,4)+struct.pack('<I',6)))
    fail('missing_time_chunk',lambda:inspect(drop(5)))
    fail('short_time_chunk',lambda:inspect(replace_chunk(5,b'\0'*8)))
    fail('inner_version_mismatch',lambda:inspect(mutate(top[0][0],struct.pack('<I',16))))
    fail('marshal_size_overrun',lambda:inspect(mutate(top[0xa][0],struct.pack('<I',0xffffffff))))
    off,n=top[2];fail('object_count_impossible',lambda:inspect(mutate(off,struct.pack('<I',0xffffffff))))
    fail('spawn_packet_ffff',lambda:inspect(mutate(off+4,struct.pack('<H',0xffff))))
    fail('spawn_packet_zero',lambda:inspect(mutate(off+4,struct.pack('<H',0))))
    fail('wrong_spawn_message',lambda:inspect(mutate(off+6,struct.pack('<H',0))))
    first_length=struct.unpack_from('<H',data,off+4)[0];update_pos=off+6+first_length
    fail('update_packet_ffff',lambda:inspect(mutate(update_pos,struct.pack('<H',0xffff))))
    fail('wrong_update_message',lambda:inspect(mutate(update_pos+2,struct.pack('<H',1))))
    off,_=top[1];fail('spawn_path_traversal',lambda:inspect(mutate(off+8,b'../\0')))
    return tests

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',required=True,type=Path);p.add_argument('--save',required=True);p.add_argument('--lzo-dll',required=True,type=Path);p.add_argument('--malformed-model-test',action='store_true');a=p.parse_args();dev=a.game_root.resolve(strict=True)
    need(dev.name.casefold().endswith(' dev') and re.fullmatch(r'op22_[A-Za-z0-9_-]+',a.save),'DEV test saves only')
    d=(dev/'_appdata_ixray_/savedgames').resolve(strict=True);path=(d/(a.save+'.scop')).resolve(strict=True);need(d.is_relative_to(dev) and path.is_relative_to(d),'save path outside DEV')
    blob=path.read_bytes();digest=hashlib.sha256(blob).hexdigest();f=decoder(a.lzo_dll.resolve(strict=True));data=decode(blob,f);report=inspect(data)
    report.update({'save':path.name,'sha256':digest,'decoded_bytes':len(data)})
    if a.malformed_model_test:report['malformed_in_memory_cases']=malformed_cases(blob,data,f)
    need(hashlib.sha256(path.read_bytes()).hexdigest()==digest,'input save changed during read');print(json.dumps(report,indent=2))
if __name__=='__main__':main()
