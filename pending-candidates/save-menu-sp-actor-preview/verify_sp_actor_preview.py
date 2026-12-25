#!/usr/bin/env python3
"""Exact patch replay + actual v137 save + compiled narrow routing/shape model; no active writes."""
from pathlib import Path
import hashlib, json, struct, tempfile, subprocess, sys
D=Path(__file__).resolve().parent; R=D.parent.parent; SRC=R/'.local/ixray-source'; M=json.loads((D/'NATIVE_SAVE_MENU_SP_ACTOR_PREVIEW.json').read_text()); rows=json.loads((D/'VERIFY_EXACT_CHANGES.json').read_text()); H=lambda b:hashlib.sha256(b).hexdigest(); GIT=Path(r'C:\Program Files\Git\cmd\git.exe')
def real_packet():
    sys.path.insert(0,str(R/'tests'));from audit_npc_weapon_ownership import decoder,read_save
    p=Path(r'C:\project')/(chr(0x041e)+chr(0x041f)+'-2.2. dev'); folder=p/'_appdata_ixray_wave20_globalwnd_a04/savedgames'; expected='b87201bc93a21386109e525d2ee365c5f40676b21af4b07ae16f3be3fb890634'; f=next(x for x in folder.glob('*.scop') if H(x.read_bytes())==expected)
    from audit_save_envelope import decode,chunks
    lzo=decoder(R/'.local/build/Engine-x64-Windows/bin/RelWithDebInfo/lzo2.dll'); raw=f.read_bytes(); data=decode(raw,lzo); off,size=chunks(data)[0]; assert struct.unpack_from('<I',raw,4)[0]==6 and size==4 and struct.unpack_from('<I',data,off)[0]==6
    m,r=read_save(f,lzo); a=r[0]; b=a.update
    assert list(r)[0]==0 and a.section=='actor' and a.parent==65535 and len(b)==63 and b[61:63]==bytes(2)
    assert struct.unpack_from('<f',b,2)[0]==0.6027538776397705; assert ((struct.unpack_from('<I',b,34)[0]>>19)&255)==0 and H(f.read_bytes())==expected
    print('PASS actual immutable v137 Cave actor SP f32 .6027538776397705, MP packed HP 0')
    return b

def native_model(helper,branch,version_outer,version_inner,packet,t):
    p=t/'native_model';p.mkdir();cpp=p/'fixture.cpp'
    head=b"""#include <cassert>
#include <cstring>
#include <cmath>
#include <cstdint>
using u8=uint8_t;using u16=uint16_t;using u32=uint32_t;
struct Fvector {float x,y,z;};
struct NET_Packet { struct {u32 count;u8 data[2048];} B{}; unsigned cursor=2; };
struct CSE_ALifeDynamicObject{u16 ID=0,ID_Parent=65535,m_wVersion=137;virtual ~CSE_ALifeDynamicObject()=default;virtual void UPDATE_Read(NET_Packet&){};};
int sp_calls=0,mp_calls=0;float hp=0;
struct CSE_ALifeCreatureActor : CSE_ALifeDynamicObject {char m_DeadBodyData[1024];void UPDATE_Read(NET_Packet& p) override {++sp_calls;std::memcpy(&hp,p.B.data+2,4);}};
struct CSE_ActorMP : CSE_ALifeCreatureActor {void UPDATE_Read(NET_Packet& p) override {++mp_calls;u32 packed=0;if(p.B.count>=38)std::memcpy(&packed,p.B.data+34,4);hp=float((packed>>19)&255)/(255.f+.0001f);}};
enum {eGameIDNoGame=0,eGameIDSingle=1,eGameIDDeathmatch=2};struct Persistent {int mode;int GameType(){return mode;}};Persistent* g_pGamePersistent=nullptr; int xr_strcmp(const char*a,const char*b){return std::strcmp(a,b);}
constexpr u32 ALIFE_CHUNK_DATA=0;
struct IReader {u32 version=6, size=4, cursor=8, reads=0, closes=0, opens=0;IReader* child=nullptr;void seek(u32 p){cursor=p;}u32 r_u32(){++reads;u32 ret=cursor==4?version:123;cursor+=4;return ret;}u32 length(){return size;}IReader* open_chunk(u32 id){assert(id==ALIFE_CHUNK_DATA);++opens;return child;}void close(){++closes;}};
bool read_dev_mode(IReader&){return false;}

"""
    middle=b"""
void route(bool single_actor_preview, CSE_ALifeDynamicObject* tpALifeDynamicObject,const char* s_name,NET_Packet& tNetPacket){
"""
    tail=b"""
}
void reset(){sp_calls=mp_calls=0;hp=-123.f;}
void check(bool expected, CSE_ActorMP& actor, NET_Packet& p, bool preview=true, const char* name="actor") {reset();route(preview,&actor,name,p);assert(p.cursor==2);assert(sp_calls==(expected?1:0)&&mp_calls==(expected?0:1));}
int main(){Persistent cold{eGameIDNoGame},single{eGameIDSingle},mp{eGameIDDeathmatch};g_pGamePersistent=&cold;CSE_ActorMP actor;NET_Packet p;p.B.count=63;const u8 actual[]={"""+b','.join(str(x).encode() for x in packet)+b"""};std::memcpy(p.B.data,actual,sizeof(actual));
assert(is_sp_actor_preview_update(p));check(true,actor,p);assert(hp==0.6027538776397705f);check(false,actor,p,false);assert(hp==0.f);g_pGamePersistent=&mp;check(false,actor,p);g_pGamePersistent=nullptr;check(false,actor,p);g_pGamePersistent=&cold;
actor.ID=1;check(false,actor,p);actor.ID=0;actor.ID_Parent=5;check(false,actor,p);actor.ID_Parent=65535;actor.m_wVersion=136;check(false,actor,p);actor.m_wVersion=137;check(false,actor,p,true,"other");
CSE_ALifeCreatureActor sp;reset();g_pGamePersistent=&single;route(true,&sp,"actor",p);assert(sp_calls==1&&mp_calls==0&&hp==0.6027538776397705f);g_pGamePersistent=&cold;
NET_Packet q=p;q.B.count=38;assert(!is_sp_actor_preview_update(q));check(false,actor,q);q=p;q.B.count=62;check(false,actor,q);q=p;q.B.count=64;check(false,actor,q);
q=p;q.B.data[61]=1;q.B.count=140;check(true,actor,q);q.B.count=139;check(false,actor,q);q.B.count=141;check(false,actor,q);q=p;q.B.data[61]=2;q.B.data[63]=7;q.B.count=102;check(true,actor,q);q.B.count=101;check(false,actor,q);q.B.count=63;check(false,actor,q);
q=p;q.B.data[61]=255;q.B.data[62]=255;q.B.data[63]=255;q.B.count=2000;check(false,actor,q);q=p;u32 nan=0x7fc00000;std::memcpy(q.B.data+2,&nan,4);check(false,actor,q);float zero=0.f;std::memcpy(q.B.data+2,&zero,4);check(true,actor,q);assert(hp==0.f);
}
"""
    # Test the exact outer cursor reset and inner gate in the same compiled fixture.
    v_outer=version_outer
    v_inner=version_inner
    # Stand-in inner reader starts its local chunk at offset 0; read returns its version.
    head=head.replace(b'u32 ret=cursor==4?version:123;',b'u32 ret=(cursor==4 || cursor==0)?version:123;')
    header_probe=b"""bool format(IReader* stream,IReader& reader) {bool m_dev_mode=false;"""+v_outer+b"""
assert(stream->cursor==12 && source_count==123);
"""+v_inner+b"""
return current_sp_preview_format;}
void check_formats(){IReader stream;IReader reader;IReader inner;inner.cursor=0;reader.child=&inner;assert(format(&stream,reader)&&reader.opens==1&&inner.reads==1&&inner.closes==1);stream.cursor=8;stream.version=7;reader.opens=0;assert(!format(&stream,reader)&&reader.opens==0);stream.version=6;reader.child=nullptr;assert(!format(&stream,reader));reader.child=&inner;inner.cursor=0;inner.size=3;inner.reads=0;inner.closes=0;assert(!format(&stream,reader)&&inner.reads==0&&inner.closes==1);inner.size=4;inner.cursor=0;inner.version=7;assert(!format(&stream,reader));}
"""
    tail=tail.replace(b'int main(){',b'int main(){check_formats();')
    cpp.write_bytes(head+header_probe+helper+middle+branch+tail)
    vs=Path(r'C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\Common7\Tools\VsDevCmd.bat');assert vs.is_file();(p/'compile.cmd').write_text(f'@echo off\ncall "{vs}" -arch=x64 -host_arch=x64 >nul && cl /nologo /EHsc fixture.cpp /Fe:fixture.exe\n',encoding='ascii')
    subprocess.run(['cmd.exe','/d','/c','compile.cmd'],cwd=p,check=True);subprocess.run([str(p/'fixture.exe')],cwd=p,check=True)
    print('PASS actual-63, MP38 unchanged, cold/normal mode gates, SP140 and bounded dead synthetic, malformed/unknown excluded from new path, v6 outer/inner exact cursor/size/version guard')
def main():
    packet=real_packet(); patch=D/'op22-native-save-menu-sp-actor-preview.patch';assert H(patch.read_bytes())==M['patch_sha256']
    with tempfile.TemporaryDirectory(prefix='op22-sp-preview-') as name:
        t=Path(name); orig={};expected={}
        for row in rows:
            src=SRC/row['file']; b=src.read_bytes();assert H(b)==row['before_sha256'];orig[row['file']]=b;p=t/row['file'];p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
            for change in row['exact_changes']:
                a,c=bytes.fromhex(change['before_hex']),bytes.fromhex(change['after_hex']);assert b.count(a)==1;b=b.replace(a,c,1)
            expected[row['file']]=b;assert H(b)==row['after_sha256']
            if row['file'].endswith('alife_object_registry.cpp'):
                helper=bytes.fromhex(row['exact_changes'][1]['after_hex']).split(b'CSE_ALifeDynamicObject *CALifeObjectRegistry::get_object')[0];branch=bytes.fromhex(row['exact_changes'][-1]['after_hex'])
            elif row['file'].endswith('saved_game_wrapper.cpp'):
                version_outer=bytes.fromhex(row['exact_changes'][0]['after_hex']);version_inner=bytes.fromhex(row['exact_changes'][1]['after_hex'])
        def apply(*args):subprocess.run([str(GIT),'apply','--whitespace=nowarn',*args,str(patch)],cwd=t,check=True)
        apply('--check');apply()
        for f,b in expected.items():assert (t/f).read_bytes()==b
        native_model(helper,branch,version_outer,version_inner,packet,t)
        apply('--reverse','--check');apply('--reverse')
        for f,b in orig.items():assert (t/f).read_bytes()==b and (SRC/f).read_bytes()==b
    print('PASS exact 3 source deltas and reverse; untouched active source / save; no game launch or production promotion')
if __name__=='__main__':main()
