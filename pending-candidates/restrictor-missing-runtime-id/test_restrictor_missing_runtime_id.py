"""Read-only exact native missing-restriction guard and actual extracted-function mock. No engine build/game launch."""
from pathlib import Path
import argparse,hashlib,json,re,struct,subprocess,sys,tempfile
R=Path(__file__).resolve().parent;p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo',type=Path);p.add_argument('--compile',action='store_true');p.add_argument('--original-dll',type=Path);p.add_argument('--vcvars',type=Path,default=Path(r'C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\VC\Auxiliary\Build\vcvars64.bat'));a=p.parse_args();repo=a.repo or next(x for x in R.parents if (x/'tools/verify_native_patch_chain.py').is_file());src=repo/'.local/ixray-source';sys.path.insert(0,str(repo/'tools'));from verify_native_patch_chain import apply_delta
m=json.loads((R/'NATIVE_RESTRICTOR_MISSING_RUNTIME_ID.json').read_text());rec=m['files'][0];sha=lambda b:hashlib.sha256(b).hexdigest();pd=(R/'op22-native-restrictor-missing-runtime-id.patch').read_bytes();assert sha(pd)==m['patch_sha256'];assert subprocess.check_output(['git','-C',str(src),'rev-parse','HEAD']).decode().strip()==m['source_commit'];raw=(src/rec['file']).read_bytes()
if sha(raw)==rec['after_sha256']:
 backup=repo/'.local/native-exact-backup'/m['patch_sha256']/rec['file'];assert backup.is_file();raw=backup.read_bytes()
assert sha(raw)==rec['before_sha256'];after=apply_delta(raw,pd.split(b'--- a/',1)[1]);assert sha(after)==rec['after_sha256']
def function(src,anchor):
 src=src.replace(b'\r\n',b'\n');start=src.index(anchor);i=src.index(b'{',start);d=1;j=i+1
 while d:
  if src[j]==123:d+=1
  if src[j]==125:d-=1
  j+=1
 return src[start:j].decode('ascii')
anchor=b'IC\tvoid construct_string';old=function(raw,anchor);new=function(after,anchor);spawn0=function(raw,b'bool CRestrictedObject::net_Spawn');spawn1=function(after,b'bool CRestrictedObject::net_Spawn')
# Exact original append and graph filtering preserved, new vector remains const and no mutation.
rest='\t\tif (ai().game_graph().vertex(object->m_tGraphID)->level_id()';assert old[old.index(rest):]==new[new.index(rest):];assert 'const xr_vector<ALife::_OBJECT_ID> &restrictions' in new;assert 'object(*I, true)' in new;assert 'missing_dynamic_id=%u' in new and 'continue;' in new
assert spawn1.replace(',monster->ID,monster->name_replace(),"out"','').replace(',monster->ID,monster->name_replace(),"in"','')==spawn0
print('PASS exact source commit/hashes/patch replay, valid/off-level path and net_Spawn body preserved, const persistent vectors')
if a.original_dll:
 b=a.original_dll.read_bytes();e=struct.unpack_from('<I',b,0x3c)[0];n=struct.unpack_from('<H',b,e+6)[0];sz=struct.unpack_from('<H',b,e+20)[0];base=struct.unpack_from('<Q',b,e+48)[0];secs=[]
 for i in range(n):off=e+24+sz+i*40;vs,va,rs,rp=struct.unpack_from('<IIII',b,off+8);secs.append((va,rs,rp))
 def offva(va):
  rv=va-base
  for v,rs,p in secs:
   if v<=rv<v+rs:return p+rv-v
  raise ValueError(hex(va))
 vt=0x180b94978;col=struct.unpack_from('<Q',b,offva(vt-8))[0];values=struct.unpack_from('<6I',b,offva(col));off=offva(base+values[3])+16;typ=b[off:b.index(b'\0',off)];target=struct.unpack_from('<Q',b,offva(vt+8))[0];assert typ==b'.?AVCRestrictedObject@@' and target==0x180611650
 print('PASS original read-only PE CRestrictedObject RTTI net_Spawn slot FUN_180611650 (decomp calls FUN_1800a2ec0)')
if not a.compile:raise SystemExit(0)
code=r'''
#include <cassert>
#include <cstdint>
#include <cstring>
#include <cstdio>
#include <cstdarg>
#include <iostream>
#include <map>
#include <string>
#include <vector>
using u32=std::uint32_t;using LPSTR=char*;template<class T>using xr_vector=std::vector<T>;namespace ALife{using _OBJECT_ID=std::uint16_t;}
#define IC inline
u32 xr_strlen(const char* x){return (u32)std::strlen(x);}u32 _GetItemCount(const char* x){u32 count=1;for(;*x;++x)if(*x==',')++count;return count;}
void xr_strcat(char* dst,u32 cap,const char* x){assert(std::strlen(dst)+std::strlen(x)<cap);std::strcat(dst,x);}
std::vector<std::string> logrows;void Msg(const char* fmt,...){char b[512];va_list a;va_start(a,fmt);std::vsnprintf(b,sizeof(b),fmt,a);va_end(a);logrows.emplace_back(b);}
struct CSE_ALifeDynamicObject{u32 m_tGraphID;const char* n;const char* name_replace(){return n;}};
struct Reg{std::map<ALife::_OBJECT_ID,CSE_ALifeDynamicObject*> data;int normal=0,safe=0;CSE_ALifeDynamicObject* object(ALife::_OBJECT_ID id,bool no_assert=false){if(no_assert)++safe;else ++normal;auto it=data.find(id);return it==data.end()?nullptr:it->second;}};
struct Sim{Reg reg;Reg& objects(){return reg;}};
struct Vertex{u32 level;u32 level_id(){return level;}};struct Graph{std::map<u32,Vertex> data;Vertex* vertex(u32 id){return &data.at(id);}};
struct LevelGraph{u32 level_id(){return 1;}};struct AI{Sim sim;Graph graph;LevelGraph lg;Sim& alife(){return sim;}Graph& game_graph(){return graph;}LevelGraph& level_graph(){return lg;}};AI& ai(){static AI a;return a;}
OLD
NEW
int main(){CSE_ALifeDynamicObject a{101,"actual_a"},b{202,"offlevel"},c{303,"actual_c"};ai().sim.reg.data={{1,&a},{2,&b},{3,&c}};ai().graph.data={{101,{1}},{202,{2}},{303,{1}}};
 for(const auto& v:std::vector<xr_vector<ALife::_OBJECT_ID>>{{},{1},{2},{1,2,3,1}}){for(const char* initial:{"","static","a,b"}){char x[4096],y[4096];std::strcpy(x,initial);std::strcpy(y,initial);auto copy=v;old_construct_string(x,sizeof(x),v);new_construct_string(y,sizeof(y),v,770,"monster","out");assert(std::strcmp(x,y)==0&&v==copy&&logrows.empty());}}
 xr_vector<ALife::_OBJECT_ID> refs={99,1,98,2,3,97};auto original=refs;char x[4096]="static";new_construct_string(x,sizeof(x),refs,770,"actual_monster","in");assert(std::string(x)=="static,actual_a,actual_c"&&refs==original&&logrows.size()==3);
 for(size_t i=0;i<logrows.size();++i){assert(logrows[i].find("creature=770 name=actual_monster direction=in missing_dynamic_id="+std::to_string((int[]){99,98,97}[i]))!=std::string::npos);assert(logrows[i].find("persistent ID retained")!=std::string::npos);}
 char y[4096]="";new_construct_string(y,sizeof(y),xr_vector<ALife::_OBJECT_ID>{95},771,nullptr,"out");assert(std::string(y)==""&&logrows.back().find("creature=771 name=<unnamed> direction=out missing_dynamic_id=95")!=std::string::npos);assert(ai().sim.reg.safe>ai().sim.reg.normal);
 std::cout<<"PASS actual extracted old/new restriction-name construction: 12 valid/static/off-level/duplicate comparisons byte-identical; missing 99/98/97 skipped individually with precise owner+direction diagnostics, valid names preserved, original persistent vectors unchanged; unnamed owner safe\n";
}
'''.replace('OLD',old.replace('construct_string','old_construct_string',1),1).replace('NEW',new.replace('construct_string','new_construct_string',1),1).replace('((int[]){99,98,97}[i])','(i==0?99:i==1?98:97)')
assert a.vcvars.is_file()
with tempfile.TemporaryDirectory(prefix='op22_restrictor_missing_') as td:
 t=Path(td);cpp=t/'fixture.cpp';exe=t/'fixture.exe';obj=t/'fixture.obj';cpp.write_text(code,encoding='utf-8');bat=t/'compile_fixture.cmd';bat.write_text(f'@echo off\ncall "{a.vcvars}" >nul\nif errorlevel 1 exit /b 1\ncl /nologo /std:c++17 /EHsc /O2 /Fe:"{exe}" /Fo:"{obj}" "{cpp}"\nexit /b %errorlevel%\n',encoding='ascii');subprocess.run(['cmd.exe','/d','/c',str(bat)],cwd=t,check=True);subprocess.run([str(exe)],cwd=t,check=True)
