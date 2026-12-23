"""Build/run actual extracted old/candidate setter and actual vector math in an isolated MSVC stub.
No engine build or game launch; source tree read-only. Source before/after hashes and patch replay guarded.
Usage: python -B test_npc_direction.py [--source-root PATH] [--vcvars PATH]
"""
from pathlib import Path
import argparse,hashlib,json,re,subprocess,sys,tempfile
R=Path(__file__).resolve().parent
repo=next(x for x in R.parents if (x/'tools/verify_native_patch_chain.py').is_file()); sys.path.insert(0,str(repo/'tools'));from verify_native_patch_chain import apply_delta
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--source-root',type=Path,default=repo/'.local/ixray-source');p.add_argument('--vcvars',type=Path,default=Path(r'C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\VC\Auxiliary\Build\vcvars64.bat'));a=p.parse_args()
m=json.loads((R/'NATIVE_NPC_DIRECTION_COMPAT.json').read_text()); rec=m['files'][0];sha=lambda b:hashlib.sha256(b).hexdigest()
raw=(a.source_root/rec['file']).read_bytes();patch=(R/'op22-native-npc-direction-compat.patch').read_bytes();assert sha(raw)==rec['before_sha256'] and sha(patch)==m['patch_sha256']
new=apply_delta(raw,patch.split(b'--- a/',1)[1]);assert sha(new)==rec['after_sha256'];assert subprocess.check_output(['git','-C',str(a.source_root),'rev-parse','HEAD']).decode().strip()==m['source_commit']
def function(src,anchor):
 src=src.replace(b'\r\n',b'\n');start=src.index(anchor);i=src.index(b'{',start);d=1;j=i+1
 while d:
  if src[j]==123:d+=1
  if src[j]==125:d-=1
  j+=1
 return src[start:j].decode('ascii')
method=b'void CScriptGameObject::set_desired_direction(const Fvector* desired_direction)'
clr=b'void CScriptGameObject::set_desired_direction()'
assert function(raw,clr)==function(new,clr)
old_func=function(raw,method).replace('CScriptGameObject::','OldScriptGameObject::')
new_func=function(new,method).replace('CScriptGameObject::','NewScriptGameObject::')
old_clear=function(raw,clr).replace('CScriptGameObject::','OldScriptGameObject::')
new_clear=function(new,clr).replace('CScriptGameObject::','NewScriptGameObject::')
vec=(a.source_root/'src/xrCore/_vector3d.h').read_bytes();v=(a.source_root/'src/xrCore/vector.h').read_bytes();normalize=function(vec,b'ICF\tSelfRef\tnormalize_safe(void)');sq=function(vec,b'ICF T square_magnitude()');mag=function(vec,b'ICF T magnitude()');similar=function(v,b'IC bool  fsimilar');assert re.search(rb'EPS\s*=\s*0\.0000100f',v)
# Actual engine methods and vector math are text-extracted; merge into a stub of the receiver and logger.
# Exactly identical Fvector bytes and exact same call count/input are required; errors preserved on invalid input.
code=r'''
#include <cassert>
#include <cmath>
#include <cstring>
#include <iostream>
#include <limits>
#include <random>
#include <string>
#include <vector>
#define ICF inline
#define IC inline
static constexpr float EPS=0.0000100f;
static inline float _sqrt(float x){return std::sqrt(x);}
SIMILAR
struct Fvector {
 using T=float;using SelfRef=Fvector&;float x,y,z;
 SQUARE
 MAG
 NORMALIZE
};
namespace ScriptStorage { enum {eLuaMessageTypeError}; }
struct Engine {std::vector<std::string> errors; void script_log(int level,const char* fmt,const char* name=""){assert(level==ScriptStorage::eLuaMessageTypeError);errors.emplace_back(fmt);}};
struct AISpace {Engine e; Engine& script_engine(){return e;}}; AISpace& ai(){static AISpace a;return a;}
struct Movement {Fvector got{0,0,0};int calls=0;bool cleared=false;void set_desired_direction(const Fvector* p){++calls;cleared=(p==nullptr);if(p)got=*p;}};
struct CAI_Stalker {Movement mv;Movement& movement(){return mv;}std::string cName(){return "npc_fixture";}};
struct Object {CAI_Stalker* stalker;CAI_Stalker* cast_stalker(){return stalker;}};
struct OldScriptGameObject {Object o;Object& object(){return o;}void set_desired_direction(const Fvector*);void set_desired_direction();};
struct NewScriptGameObject {Object o;Object& object(){return o;}void set_desired_direction(const Fvector*);void set_desired_direction();};
OLD_FUNCTION
NEW_FUNCTION
OLD_CLEAR
NEW_CLEAR
int main(){
 int recovered=0,invalid=0,zero=0,unit=0,cases=0;
 std::vector<Fvector> inputs={{0,0,0},{1,0,0},{-1,0,0},{0.6f,0.8f,0},{3,0,4},{-7,1,2},{.01f,0,0},{1e-8f,1e-8f,0},{1e-18f,0,0},{1e20f,0,0},{std::numeric_limits<float>::infinity(),1,0},{std::numeric_limits<float>::quiet_NaN(),0,1},{-0.f,0.f,0.f}};
 std::mt19937 gen(7613); std::uniform_real_distribution<float> d(-50.f,50.f);for(int i=0;i<4096;++i)inputs.push_back({d(gen),d(gen),d(gen)});
 for(Fvector x:inputs){
  ++cases;const Fvector before=x;CAI_Stalker s1,s2;OldScriptGameObject a{{&s1}};NewScriptGameObject b{{&s2}};
  ai().e.errors.clear();a.set_desired_direction(&x);auto olderr=ai().e.errors;assert(std::memcmp(&before,&x,sizeof(x))==0);
  ai().e.errors.clear();b.set_desired_direction(&x);auto newerr=ai().e.errors;assert(std::memcmp(&before,&x,sizeof(x))==0);
  assert(std::memcmp(&s1.mv.got,&s2.mv.got,sizeof(Fvector))==0);assert(s1.mv.calls==1&&s2.mv.calls==1&&!s1.mv.cleared&&!s2.mv.cleared);
  if(fsimilar(x.magnitude(),0.f)){++zero;assert(olderr==newerr&&newerr.size()==1&&newerr[0].find("zero direction")!=std::string::npos);}
  else if(!fsimilar(s2.mv.got.magnitude(),1.f)){++invalid;assert(olderr.size()==1&&newerr.size()==1&&newerr[0].find("could not be normalized")!=std::string::npos);}
  else if(!fsimilar(x.magnitude(),1.f)){++recovered;assert(olderr.size()==1&&newerr.empty());}
  else{++unit;assert(olderr.empty()&&newerr.empty());}
 }
 assert(recovered>=4096&&invalid==3&&zero==4&&unit==3);
 CAI_Stalker a,b;OldScriptGameObject old{{&a}};NewScriptGameObject now{{&b}};ai().e.errors.clear();old.set_desired_direction();now.set_desired_direction();assert(a.mv.calls==1&&b.mv.calls==1&&a.mv.cleared&&b.mv.cleared&&ai().e.errors.empty());
 OldScriptGameObject oa{{nullptr}};NewScriptGameObject nb{{nullptr}};Fvector valid{3,0,4};oa.set_desired_direction(&valid);auto first=ai().e.errors;ai().e.errors.clear();nb.set_desired_direction(&valid);assert(first==ai().e.errors&&first.size()==1&&first[0].find("cannot access class member movement")!=std::string::npos);
 std::cout<<"PASS actual extracted old/new setter + vector math; "<<cases<<" vectors byte-exact unchanged passed direction + same inputs; "<<recovered<<" recoverable nonunit correctly quiet, "<<zero<<" zero/near-zero errors and "<<invalid<<" unnormalizable errors retained; unit/clear/wrong-type unchanged\n";
}
'''
for key,val in {'SIMILAR':similar,'SQUARE':sq,'MAG':mag,'NORMALIZE':normalize,'OLD_FUNCTION':old_func,'NEW_FUNCTION':new_func,'OLD_CLEAR':old_clear,'NEW_CLEAR':new_clear}.items():code=code.replace(key,val,1)
assert a.vcvars.is_file()
with tempfile.TemporaryDirectory(prefix='op22_npc_direction_') as td:
 t=Path(td);cpp=t/'fixture.cpp';exe=t/'fixture.exe';obj=t/'fixture.obj';cpp.write_text(code,encoding='utf-8')
 batch=t/'compile_fixture.cmd';batch.write_text(f'@echo off\ncall "{a.vcvars}" >nul\nif errorlevel 1 exit /b 1\ncl /nologo /std:c++17 /EHsc /fp:precise /O2 /Fe:"{exe}" /Fo:"{obj}" "{cpp}"\nexit /b %errorlevel%\n',encoding='ascii')
 subprocess.run(['cmd.exe','/d','/c',str(batch)],cwd=t,check=True)
 subprocess.run([str(exe)],cwd=t,check=True)
