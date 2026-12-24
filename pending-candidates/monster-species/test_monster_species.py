"""Verify exact species delta; optional isolated C++ extracted-getter mock (no engine build/launch)."""
from pathlib import Path
import argparse,hashlib,json,re,subprocess,sys,tempfile
R=Path(__file__).resolve().parent;p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo',type=Path);p.add_argument('--compile',action='store_true');p.add_argument('--vcvars',type=Path,default=Path(r'C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\VC\Auxiliary\Build\vcvars64.bat'));a=p.parse_args()
repo=a.repo or next(x for x in R.parents if (x/'tools/verify_native_patch_chain.py').is_file());src=repo/'.local/ixray-source';sys.path.insert(0,str(repo/'tools'));from verify_native_patch_chain import apply_delta
m=json.loads((R/'NATIVE_MONSTER_SPECIES.json').read_text());sha=lambda b:hashlib.sha256(b).hexdigest();patch=(R/'op22-native-monster-species.patch').read_bytes();assert sha(patch)==m['patch_sha256'];assert subprocess.check_output(['git','-C',str(src),'rev-parse','HEAD']).decode().strip()==m['source_commit']
sections={}
for sec in re.split(rb'(?m)^--- a/',patch)[1:]:name=sec.splitlines()[0].decode();assert name not in sections;sections[name]=sec
assert set(sections)=={x['file'] for x in m['files']};new={}
for rec in m['files']:
 rel=rec['file'];raw=(src/rel).read_bytes();assert sha(raw)==rec['before_sha256'],rel;new[Path(rel).name]=apply_delta(raw,sections[rel]);assert sha(new[Path(rel).name])==rec['after_sha256'],rel

def function(src,anchor):
 src=src.replace(b'\r\n',b'\n');start=src.index(anchor);i=src.index(b'{',start);d=1;j=i+1
 while d:
  if src[j]==123:d+=1
  if src[j]==125:d-=1
  j+=1
 return src[start:j].decode('ascii')
cse=function(new['xrServer_Objects_ALife_Monsters_script4.cpp'],b'static const char* op22_cse_monster_species(');live=function(new['script_game_object_inventory_owner.cpp'],b'const char* CScriptGameObject::MonsterSpecies()');assert 'GetById' in cse and 's_name' in cse and 'GetByIndex' in live and 'monster_community->index()' in live and 'cast_base_monster()' in live
assert new['xrServer_Objects_ALife_Monsters_script4.cpp'].count(b'.def("monster_species", &op22_cse_monster_species)')==1
assert new['script_game_object_script3.cpp'].count(b'.def("monster_species", &CScriptGameObject::MonsterSpecies)')==1
assert new['script_game_object.h'].count(b'const char* MonsterSpecies();')==1
print('PASS exact source commit/hashes/patch replay for 4 files; distinct CSE config registry and live community-index lookup, one export each')
if not a.compile:raise SystemExit(0)
code=r'''
#include <cassert>
#include <iostream>
#include <map>
#include <string>
#include <vector>
using std::string;
struct MONSTER_COMMUNITY_ID {string v;MONSTER_COMMUNITY_ID(const char* x):v(x){}const char* operator*()const{return v.c_str();}};
struct MONSTER_COMMUNITY_DATA{MONSTER_COMMUNITY_ID id;int index;};
constexpr int NO_MONSTER_COMMUNITY_INDEX=-1;
struct MONSTER_COMMUNITY{
 int n;int index()const{return n;}
 static std::vector<MONSTER_COMMUNITY_DATA> data;
 static const MONSTER_COMMUNITY_DATA* GetById(const MONSTER_COMMUNITY_ID& id,bool safe){assert(safe);for(auto& x:data)if(x.id.v==id.v)return &x;return nullptr;}
 static const MONSTER_COMMUNITY_DATA* GetByIndex(int i,bool safe){assert(safe);for(auto& x:data)if(x.index==i)return &x;return nullptr;}
};
std::vector<MONSTER_COMMUNITY_DATA> MONSTER_COMMUNITY::data={{"bloodsucker",0},{"arena_monstr",1},{"deathclaw",2},{"zombi",3},{"dogfrend",4}};
struct Ini{std::map<string,string> values;bool section_exist(const string& s){return values.count(s);}bool line_exist(const string& s,const char* key){assert(string(key)=="species");return section_exist(s)&&values[s]!="NO_SPECIES";}const char* r_string(const string& s,const char* key){assert(line_exist(s,key));return values.at(s).c_str();}} fixture;
Ini* pSettings=&fixture;
struct CSE_ALifeMonsterAbstract{string s_name;};
struct CBaseMonster{MONSTER_COMMUNITY* monster_community;};
struct Object{CBaseMonster* monster;CBaseMonster* cast_base_monster(){return monster;}};
struct CScriptGameObject{Object obj;Object& object(){return obj;}const char* MonsterSpecies();};
namespace ScriptStorage{enum{eLuaMessageTypeError};}struct ScriptEngine{int wrong=0;void script_log(int level,const char*){assert(level==ScriptStorage::eLuaMessageTypeError);++wrong;}};
struct AI{ScriptEngine engine;ScriptEngine& script_engine(){return engine;}};AI& ai(){static AI a;return a;}
CSE_GETTER
LIVE_GETTER
int main(){
 const std::vector<std::pair<string,string>> species={{"m_bloodsucker_e","bloodsucker"},{"bloodsucker_arena","arena_monstr"},{"new_hell","deathclaw"},{"zombie_hell15","zombi"},{"quest_venom","dogfrend"}};
 int i=0;for(auto& p:species){fixture.values[p.first]=p.second;CSE_ALifeMonsterAbstract cse{p.first};MONSTER_COMMUNITY community{i++};CBaseMonster mon{&community};CScriptGameObject live{{&mon}};assert(string(op22_cse_monster_species(&cse))==p.second);assert(string(live.MonsterSpecies())==p.second);community.n=4;assert(string(live.MonsterSpecies())=="dogfrend");assert(string(op22_cse_monster_species(&cse))==p.second);}
 assert(!op22_cse_monster_species(nullptr));CSE_ALifeMonsterAbstract unknown{"unknown"};assert(!op22_cse_monster_species(&unknown));fixture.values["no"]="NO_SPECIES";CSE_ALifeMonsterAbstract no{"no"};assert(!op22_cse_monster_species(&no));fixture.values["empty"]="";CSE_ALifeMonsterAbstract empty{"empty"};assert(!op22_cse_monster_species(&empty));fixture.values["bad"]="unregistered";CSE_ALifeMonsterAbstract bad{"bad"};assert(!op22_cse_monster_species(&bad));pSettings=nullptr;assert(!op22_cse_monster_species(&bad));
 CScriptGameObject wrong{{nullptr}};assert(!wrong.MonsterSpecies()&&ai().engine.wrong==1);CBaseMonster noCommunity{nullptr};CScriptGameObject missing{{&noCommunity}};assert(!missing.MonsterSpecies()&&ai().engine.wrong==2);MONSTER_COMMUNITY invalid{-1};CBaseMonster mon{&invalid};CScriptGameObject live{{&mon}};assert(!live.MonsterSpecies());invalid.n=999;assert(!live.MonsterSpecies());
 std::cout<<"PASS actual extracted lookup wrappers: 5 real inherited species, runtime community change, CSE configured species remains independent, nil and wrong-type handling\n";
}
'''.replace('CSE_GETTER',cse,1).replace('LIVE_GETTER',live,1)
assert a.vcvars.is_file()
with tempfile.TemporaryDirectory(prefix='op22_species_') as td:
 t=Path(td);cpp=t/'fixture.cpp';exe=t/'fixture.exe';obj=t/'fixture.obj';cpp.write_text(code,encoding='utf-8');bat=t/'compile_fixture.cmd';bat.write_text(f'@echo off\ncall "{a.vcvars}" >nul\nif errorlevel 1 exit /b 1\ncl /nologo /std:c++17 /EHsc /fp:precise /O2 /Fe:"{exe}" /Fo:"{obj}" "{cpp}"\nexit /b %errorlevel%\n',encoding='ascii');subprocess.run(['cmd.exe','/d','/c',str(bat)],cwd=t,check=True);subprocess.run([str(exe)],cwd=t,check=True)
