"""Exact optional Wave13 CSE permanent restrictor release cleanup proof; tiny extracted mock only, no game/engine build."""
from pathlib import Path
import argparse,hashlib,json,re,subprocess,sys,tempfile
R=Path(__file__).resolve().parent;p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo',type=Path);p.add_argument('--compile',action='store_true');p.add_argument('--vcvars',type=Path,default=Path(r'C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\VC\Auxiliary\Build\vcvars64.bat'));a=p.parse_args();repo=a.repo or next(x for x in R.parents if (x/'tools/verify_native_patch_chain.py').is_file());src=repo/'.local/ixray-source';sys.path.insert(0,str(repo/'tools'));from verify_native_patch_chain import apply_delta
m=json.loads((R/'NATIVE_RESTRICTOR_RELEASE_CLEANUP.json').read_text());rec=m['files'][0];sha=lambda b:hashlib.sha256(b).hexdigest();pd=(R/'op22-native-restrictor-release-cleanup.patch').read_bytes();assert sha(pd)==m['patch_sha256'];assert subprocess.check_output(['git','-C',str(src),'rev-parse','HEAD']).decode().strip()==m['source_commit'];raw=(src/rec['file']).read_bytes();assert sha(raw)==rec['before_sha256'];after=apply_delta(raw,pd.split(b'--- a/',1)[1]);assert sha(after)==rec['after_sha256']
def function(src,anchor):
 src=src.replace(b'\r\n',b'\n');start=src.index(anchor);i=src.index(b'{',start);d=1;j=i+1
 while d:
  if src[j]==123:d+=1
  if src[j]==125:d-=1
  j+=1
 return src[start:j].decode('ascii')
helper=function(after,b'static void op22_remove_released_restrictor_refs');old=function(raw,b'void CALifeSimulatorBase::unregister_object');new=function(after,b'void CALifeSimulatorBase::unregister_object');assert new.replace('\top22_remove_released_restrictor_refs(objects(), object);\n','')==old;assert new.index('object->on_unregister')<new.index('op22_remove_released_restrictor_refs')<new.index('objects().remove');assert helper.index('!smart_cast<CSE_ALifeSpaceRestrictor*>(released)')<helper.index('registry.objects()');assert 'std::erase(creature->m_dynamic_out_restrictions, id)' in helper and 'std::erase(creature->m_dynamic_in_restrictions, id)' in helper and '.clear(' not in helper
print('PASS exact source commit/hashes/patch replay, actual before-registry-removal placement, type guard before any registry scan, only exact id erase')
if not a.compile:raise SystemExit(0)
code=r'''
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdarg>
#include <iostream>
#include <algorithm>
#include <map>
#include <string>
#include <vector>
using u32=std::uint32_t;namespace ALife{using _OBJECT_ID=std::uint16_t;}
std::vector<std::string> logs;void Msg(const char* fmt,...){char b[512];va_list a;va_start(a,fmt);std::vsnprintf(b,sizeof(b),fmt,a);va_end(a);logs.emplace_back(b);}
struct CSE_ALifeCreatureAbstract;
struct CSE_ALifeDynamicObject{ALife::_OBJECT_ID ID;const char* n;CSE_ALifeDynamicObject(ALife::_OBJECT_ID i,const char* s):ID(i),n(s){}virtual ~CSE_ALifeDynamicObject()=default;virtual CSE_ALifeCreatureAbstract* cast_creature_abstract(){return nullptr;}const char* name_replace(){return n;}};
struct CSE_ALifeSpaceRestrictor:CSE_ALifeDynamicObject{using CSE_ALifeDynamicObject::CSE_ALifeDynamicObject;};
struct CSE_ALifeCreatureAbstract:CSE_ALifeDynamicObject{using CSE_ALifeDynamicObject::CSE_ALifeDynamicObject;std::vector<ALife::_OBJECT_ID> m_dynamic_out_restrictions,m_dynamic_in_restrictions;CSE_ALifeCreatureAbstract* cast_creature_abstract()override{return this;}};
template<class T,class U>T smart_cast(U* p){return dynamic_cast<T>(p);}
struct CALifeObjectRegistry{std::map<ALife::_OBJECT_ID,CSE_ALifeDynamicObject*> data;int access=0;auto& objects(){++access;return data;}};
HELPER
int main(){CALifeObjectRegistry r;CSE_ALifeSpaceRestrictor rain{778,"amk_zone_smallrain_average0778"},rad{6090,"esc_zone_radioactive_weak"};CSE_ALifeDynamicObject ordinary{123,"bread"};CSE_ALifeCreatureAbstract dogs[4]={{38145,"dog_weak38145"},{38147,"dog_weak38147"},{38148,"dog_weak38148"},{38150,"dog_weak38150"}};CSE_ALifeCreatureAbstract rats[3]={{38943,"rat_strong"},{38944,"rat_normal"},{38945,"rat_weak"}};r.data={{778,&rain},{6090,&rad},{123,&ordinary},{777,nullptr}};for(auto& x:dogs){x.m_dynamic_in_restrictions={778};r.data[x.ID]=&x;}for(auto& x:rats){x.m_dynamic_in_restrictions={6090};r.data[x.ID]=&x;}
 // Generic item and creature release: NO registry scan and NO mutation.
 op22_remove_released_restrictor_refs(r,&ordinary);op22_remove_released_restrictor_refs(r,&dogs[0]);op22_remove_released_restrictor_refs(r,nullptr);assert(r.access==0&&logs.empty());for(auto& x:dogs)assert(x.m_dynamic_in_restrictions==std::vector<ALife::_OBJECT_ID>{778});
 // Actual exos04 saved owner population: exact four in refs removed, retained other zone unchanged.
 op22_remove_released_restrictor_refs(r,&rain);assert(r.access==1&&logs.size()==1&&logs[0].find("release id=778 name=amk_zone_smallrain_average0778 removed dynamic refs owners=4 out=0 in=4")!=std::string::npos);for(auto& x:dogs)assert(x.m_dynamic_in_restrictions.empty());for(auto& x:rats)assert(x.m_dynamic_in_restrictions==std::vector<ALife::_OBJECT_ID>{6090});assert(r.data.count(778)==1);r.data.erase(778);CSE_ALifeDynamicObject reused{778,"new_other"};r.data[778]=&reused;for(auto& x:dogs)assert(x.m_dynamic_in_restrictions.empty());
 // Other case: duplicates removed in both directions, valid IDs and relative order preserved; repeat no extra log.
 CSE_ALifeSpaceRestrictor zone{921,nullptr};r.data[921]=&zone;dogs[0].m_dynamic_in_restrictions={4,921,8,921,6090};dogs[0].m_dynamic_out_restrictions={921,9,921};dogs[1].m_dynamic_out_restrictions={921,10};op22_remove_released_restrictor_refs(r,&zone);assert(r.access==2&&logs.size()==2&&logs.back().find("release id=921 name=<unnamed> removed dynamic refs owners=2 out=3 in=2")!=std::string::npos);assert((dogs[0].m_dynamic_in_restrictions==std::vector<ALife::_OBJECT_ID>{4,8,6090}));assert((dogs[0].m_dynamic_out_restrictions==std::vector<ALife::_OBJECT_ID>{9}));assert((dogs[1].m_dynamic_out_restrictions==std::vector<ALife::_OBJECT_ID>{10}));op22_remove_released_restrictor_refs(r,&zone);assert(logs.size()==2);for(auto& x:rats)assert(x.m_dynamic_in_restrictions==std::vector<ALife::_OBJECT_ID>{6090});
 std::cout<<"PASS actual extracted cleanup helper: generic release zero registry scans; exact 4 suspect dog IN IDs removed before reuse, 3 radioactive refs retained; duplicates in/out removed by id only, valid order and unnamed diagnostic preserved, repeat no extra log\n";
}
'''.replace('HELPER',helper,1)
assert a.vcvars.is_file()
with tempfile.TemporaryDirectory(prefix='op22_release_restrictor_') as td:
 t=Path(td);cpp=t/'fixture.cpp';exe=t/'fixture.exe';obj=t/'fixture.obj';cpp.write_text(code,encoding='utf-8');bat=t/'compile_fixture.cmd';bat.write_text(f'@echo off\ncall "{a.vcvars}" >nul\nif errorlevel 1 exit /b 1\ncl /nologo /std:c++20 /EHsc /O2 /Fe:"{exe}" /Fo:"{obj}" "{cpp}"\nexit /b %errorlevel%\n',encoding='ascii');subprocess.run(['cmd.exe','/d','/c',str(bat)],cwd=t,check=True);subprocess.run([str(exe)],cwd=t,check=True)
