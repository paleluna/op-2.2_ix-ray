"""Verify exact Wave12 source delta; optionally compile isolated actual extracted setter with a mock CSE.
No live writes, game launch, or engine build. --compile runs a tiny temporary MSVC harness only.
"""
from pathlib import Path
import argparse,hashlib,json,re,subprocess,sys,tempfile
R=Path(__file__).resolve().parent
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo',type=Path);p.add_argument('--compile',action='store_true');p.add_argument('--vcvars',type=Path,default=Path(r'C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\VC\Auxiliary\Build\vcvars64.bat'));a=p.parse_args()
repo=a.repo or next(x for x in R.parents if (x/'tools/verify_native_patch_chain.py').is_file());src=repo/'.local/ixray-source';sys.path.insert(0,str(repo/'tools'));from verify_native_patch_chain import apply_delta
m=json.loads((R/'NATIVE_CSE_SET_HEALTH.json').read_text()); rec=m['files'][0];sha=lambda b:hashlib.sha256(b).hexdigest()
raw=(src/rec['file']).read_bytes();patch=(R/'op22-native-cse-set-health.patch').read_bytes();assert sha(patch)==m['patch_sha256']
assert subprocess.check_output(['git','-C',str(src),'rev-parse','HEAD']).decode().strip()==m['source_commit']
if sha(raw)==rec['after_sha256']:
 old=subprocess.check_output(['git','-C',str(src),'show',m['source_commit']+':'+rec['file']]);raw=next(b for b in (old,old.replace(b'\r\n',b'\n'),old.replace(b'\r\n',b'\n').replace(b'\n',b'\r\n')) if sha(b)==rec['before_sha256'])
assert sha(raw)==rec['before_sha256'];new=apply_delta(raw,patch.split(b'--- a/',1)[1]);assert sha(new)==rec['after_sha256']
def function(src,anchor):
 src=src.replace(b'\r\n',b'\n');start=src.index(anchor);i=src.index(b'{',start);d=1;j=i+1
 while d:
  if src[j]==123:d+=1
  if src[j]==125:d-=1
  j+=1
 return src[start:j].decode('ascii')
wrapper=function(new,b'static void op22_set_server_health(');native=function((src/'src/xrServerEntities/xrServer_Objects_ALife_Monsters.cpp').read_bytes(),b'void CSE_ALifeCreatureAbstract::set_health')
assert re.search(rb'\.def\("health",&CSE_ALifeCreatureAbstract::get_health\)\r?\n\s*\.def\("set_health",&op22_set_server_health\)',new)
assert new.count(b'.def("set_health",')==1 and raw.count(b'.def("set_health",')==0
assert 'creature->set_health(health);' in wrapper and 'get_killer_id() != u16(-1)' in wrapper and '!creature->g_Alive()' in wrapper
assert 'fHealth' not in wrapper and 'VERIFY' in native and 'fHealth = health_value;' in native
print('PASS exact source commit/hashes/patch replay, one bound CSE health setter, native call and dead guard intact')
if not a.compile:raise SystemExit(0)
code=r'''
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <limits>
#include <vector>
using u16=std::uint16_t;
#define VERIFY(e) assert(e)
int refused=0;void Msg(const char*){++refused;}
struct CSE_ALifeCreatureAbstract {
 float fHealth=1.f;u16 m_killer_id=u16(-1);
 float get_health() const { return fHealth; }
 bool g_Alive() const {return get_health()>0.f;}
 u16 get_killer_id() const {return m_killer_id;}
 void set_health(float const health_value);
};
NATIVE
WRAPPER
int main(){
 using L=std::numeric_limits<float>;
 const std::vector<std::pair<float,float>> cases={{.1f,.1f},{0.f,0.f},{-0.f,-0.f},{-0.1f,0.f},{1.f,1.f},{2.f,1.f},{L::max(),1.f},{L::lowest(),0.f},{L::infinity(),1.f},{-L::infinity(),0.f},{L::quiet_NaN(),0.f},{.0001f,.0001f}};
 for(const auto& c:cases){CSE_ALifeCreatureAbstract obj;op22_set_server_health(&obj,c.first);assert(obj.get_health()==c.second);assert(std::signbit(obj.get_health())==std::signbit(c.second));assert(obj.get_killer_id()==u16(-1));}
 assert(refused==0);
 CSE_ALifeCreatureAbstract grom,prigorshnya,leila;op22_set_server_health(&grom,.1f);op22_set_server_health(&prigorshnya,.1f);op22_set_server_health(&leila,0.f);assert(grom.g_Alive()&&prigorshnya.g_Alive()&&!leila.g_Alive());
 op22_set_server_health(&leila,1.f);assert(!leila.g_Alive()&&refused==1);
 CSE_ALifeCreatureAbstract dead_killer;dead_killer.fHealth=0.f;dead_killer.m_killer_id=123;op22_set_server_health(&dead_killer,.5f);assert(dead_killer.fHealth==0.f&&dead_killer.m_killer_id==123&&refused==2);
 op22_set_server_health(&dead_killer,0.f);assert(refused==2&&dead_killer.m_killer_id==123);
 CSE_ALifeCreatureAbstract inconsistent;inconsistent.m_killer_id=456;op22_set_server_health(&inconsistent,.5f);assert(inconsistent.fHealth==1.f&&inconsistent.m_killer_id==456&&refused==3);
 op22_set_server_health(nullptr,1.f);assert(refused==3);
 std::cout<<"PASS actual extracted wrapper/native setter: 12 clamp cases, three quest call shapes, no dead resurrection, killer preserved, null safe\n";
}
'''.replace('NATIVE',native,1).replace('WRAPPER',wrapper,1)
assert a.vcvars.is_file()
with tempfile.TemporaryDirectory(prefix='op22_cse_health_') as td:
 t=Path(td);cpp=t/'fixture.cpp';exe=t/'fixture.exe';obj=t/'fixture.obj';cpp.write_text(code,encoding='utf-8');bat=t/'compile_fixture.cmd';bat.write_text(f'@echo off\ncall "{a.vcvars}" >nul\nif errorlevel 1 exit /b 1\ncl /nologo /std:c++17 /EHsc /fp:precise /O2 /Fe:"{exe}" /Fo:"{obj}" "{cpp}"\nexit /b %errorlevel%\n',encoding='ascii');subprocess.run(['cmd.exe','/d','/c',str(bat)],cwd=t,check=True);subprocess.run([str(exe)],cwd=t,check=True)
