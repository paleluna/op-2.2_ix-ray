#!/usr/bin/env python3
"""Build test model with exact candidate methods and actual action/group/default files. Not engine runtime."""
from pathlib import Path
import argparse,hashlib,json,re
p=argparse.ArgumentParser();p.add_argument('--repo',required=True,type=Path);p.add_argument('--game-root',required=True,type=Path);p.add_argument('--candidate',required=True,type=Path);p.add_argument('--output',required=True,type=Path);a=p.parse_args()
root=a.repo/'.local/ixray-source';s=(root/'src/xrEngine/xr_level_controller.cpp').read_text(encoding='latin1');h=(root/'src/xrEngine/xr_level_controller.h').read_text(encoding='latin1')
m=json.loads((a.candidate/'NATIVE_DEFAULT_CONTROLS_TRANSACTION.json').read_text());recs={r['file']:r for r in m['files']};sha=lambda b:hashlib.sha256(b).hexdigest()
def get(f):
 b=(a.candidate/'candidate'/f).read_bytes();assert sha(b)==recs[f]['after_sha256'];return b.decode('latin1').replace('\r\n','\n')
def grab(text,sig):
 i=text.index(sig);j=text.index('{',i);d=1;j+=1
 while d:
  if text[j]=='{':d+=1
  elif text[j]=='}':d-=1
  j+=1
 return text[i:j]
enums=';\n'.join(grab(h,x) for x in ('enum EGameActions','enum _key_group','enum _action_group','struct _action','struct _binding'))+';\n'
enums=enums.replace('ENGINE_API ','')
acts=grab(s,'ENGINE_API _action  actions[]').replace('ENGINE_API ','')+';\n'
keys=grab(s,'_keyboard keyboards[]')+'\n'+grab(s,'_keyboard gamepads[]');names=list(dict.fromkeys(re.findall(r'\{\s*"([^"\n]+)"',keys)))
key_rows=',\n'.join('{'+json.dumps(k)+'}' for k in names)
manager=get('src/xrUI/Widgets/UIOptionsManager.cpp');row=get('src/xrUI/Widgets/UIEditKeyBind.cpp')
methods=manager[manager.index('namespace\n{\n// Only pending UI preview state;'):manager.index('void CUIOptionsManager::OptionsPostAccept()')]
row_method=grab(row,'void CUIEditKeyBind::StageDefaultKeyboard(')
groups='\n'.join(grab(s,x).replace('ENGINE_API ','') for x in ('ENGINE_API bool is_group_not_conflicted','ENGINE_API bool is_action_group_matching'))
base=r'''
#ifdef NDEBUG
#undef NDEBUG
#endif
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <string>
#include <vector>
#include <map>
#include <fstream>
#include <iostream>
using u32=uint32_t;
using xr_string=std::string; template<class T>using xr_vector=std::vector<T>;
struct _keyboard { const char* key_name; };
'''
body=r'''
#define bindings_count kLASTACTION
_binding g_key_bindings[bindings_count];
_keyboard keys[]={KEYS};
_action* action_name_to_ptr(const char*s){for(auto&a:actions){if(!a.action_name)break;if(!_stricmp(a.action_name,s))return &a;}return nullptr;}
_keyboard* keyname_to_ptr(const char*s){for(auto&k:keys)if(!_stricmp(k.key_name,s))return &k;return nullptr;}
int xr_strcmp(const char*a,const char*b){return strcmp(a,b);}
using string1024=char[1024];using string256=char[256];using string_path=char[512];
const char* _game_config_="test";
struct IReader{std::vector<std::string> rows;size_t idx=0;bool eof(){return idx==rows.size();}void r_string(char*d,size_t n){assert(idx<rows.size()&&rows[idx].size()<n);strcpy(d,rows[idx++].c_str());}};
struct FileSystem{std::map<std::string,std::vector<std::string>> files;bool exist(const char*,const char*rel){return files.count(rel)>0;}IReader*r_open(const char*,const char*rel){if(!files.count(rel))return nullptr;return new IReader{files[rel]};}void r_close(IReader*&r){delete r;r=nullptr;}}FS;
template<class...A>void xr_strconcat(char*d,A...v){std::string s;((s+=v),...);strcpy(d,s.c_str());}
struct Ext{const char* GetCurrentPlatformName(){return "soc";}};Ext EngineExternal(){return {};}
void Msg(const char*,...){ }
struct ConsoleImpl{int effects=0;std::string executed;void Execute(const char*s){++effects;executed=s;}}console_impl;auto*Console=&console_impl;
struct CUIOptionsItem{virtual ~CUIOptionsItem()=default;};
struct CUIEditKeyBind:CUIOptionsItem{_action*m_action=nullptr;_keyboard*m_keyboard=nullptr,*m_opt_backup_value=nullptr;bool m_bPrimary=true,m_bIsEditMode=false;int updates=0;void SetEditMode(bool b){m_bIsEditMode=b;}void SetValue(){++updates;}void StageDefaultKeyboard(const _binding*);};
struct CUIOptionsManager{std::map<std::string,std::vector<CUIOptionsItem*>>m_groups;bool StageDefaultControls();bool CommitDefaultControls();void CancelDefaultControls();};
'''.replace('KEYS',key_rows)
case=r'''
std::vector<std::string> load(const char*name){std::ifstream f(name);assert(f.good());std::vector<std::string> out;for(std::string s;std::getline(f,s);){if(!s.empty()&&s.back()=='\r')s.pop_back();out.push_back(s);}return out;}
int main(){
 const std::string base="ixray_settings\\default_controls.ltx",overlay="ixray_settings\\default_controls_soc.ltx";
 FS.files[base]=load("stock-base.ltx");FS.files[overlay]=load("stock-overlay.ltx");
 for (int i=0;i<bindings_count;++i){assert(actions[i].id==i);g_key_bindings[i].m_action=&actions[i];g_key_bindings[i].m_keyboard[0]=keyname_to_ptr("kZ");g_key_bindings[i].m_keyboard[1]=keyname_to_ptr("kM");g_key_bindings[i].m_gamepad[0]=keyname_to_ptr("cSTART");g_key_bindings[i].m_gamepad[1]=keyname_to_ptr("cA");assert(g_key_bindings[i].m_keyboard[0]&&g_key_bindings[i].m_keyboard[1]&&g_key_bindings[i].m_gamepad[0]&&g_key_bindings[i].m_gamepad[1]);}
 _binding before[bindings_count];memcpy(before,g_key_bindings,sizeof(before));
 xr_vector<xr_string> rows;assert(op22_read_default_controls(rows));_binding expected[bindings_count]={};assert(op22_preview_keyboard_defaults(rows,expected));
 for(int i=0;i<bindings_count;++i)std::cout<<"PREVIEW "<<expected[i].m_action->action_name<<" "<<(expected[i].m_keyboard[0]?expected[i].m_keyboard[0]->key_name:"null")<<" "<<(expected[i].m_keyboard[1]?expected[i].m_keyboard[1]->key_name:"null")<<"\n";
 CUIEditKeyBind primary,secondary;primary.m_action=action_name_to_ptr("ui_accept");secondary.m_action=primary.m_action;secondary.m_bPrimary=false;primary.m_bIsEditMode=true;
 CUIOptionsManager m;m.m_groups["key_binding"]={&primary,&secondary};assert(m.StageDefaultControls());assert(!primary.m_bIsEditMode&&primary.m_keyboard==keyname_to_ptr("kRETURN")&&secondary.m_keyboard==keyname_to_ptr("kNUMPADENTER"));
 assert(primary.m_keyboard==primary.m_opt_backup_value&&secondary.m_keyboard==secondary.m_opt_backup_value);assert(!memcmp(before,g_key_bindings,sizeof(before))&&Console->effects==0);
 m.CancelDefaultControls();assert(!m.CommitDefaultControls()&&Console->effects==0&&!memcmp(before,g_key_bindings,sizeof(before)));
 assert(m.StageDefaultControls());FS.files[overlay].push_back("bind forward kJ");assert(!m.CommitDefaultControls()&&Console->effects==0&&!memcmp(before,g_key_bindings,sizeof(before)));FS.files[overlay].pop_back();
 assert(m.StageDefaultControls());assert(m.CommitDefaultControls()&&Console->effects==1&&Console->executed=="default_controls");assert(!m.CommitDefaultControls()&&Console->effects==1);
 FS.files[overlay].push_back("cfg_load recursive");assert(!m.StageDefaultControls());FS.files[overlay].pop_back();FS.files[overlay].push_back("unbind does_not_exist");assert(!m.StageDefaultControls());FS.files[overlay].pop_back();
 CUIOptionsItem invalid;m.m_groups["key_binding"].push_back(&invalid);int calls=primary.updates;assert(!m.StageDefaultControls()&&primary.updates==calls);m.m_groups["key_binding"].pop_back();
 assert(!memcmp(before,g_key_bindings,sizeof(before)));std::puts("PASS exact extracted methods: actual stock default preview, keyboard/gamepad unchanged on preview/cancel, stale file refusal, one explicit native default_controls commit, invalid command/group refusal. MODEL ONLY.");
}
'''
a.output.mkdir(parents=True,exist_ok=False)
(a.output/'main.cpp').write_text(base+enums+acts+body+groups+'\n'+methods+row_method+'\n'+case,encoding='utf-8')
(a.output/'CMakeLists.txt').write_text('cmake_minimum_required(VERSION 3.20)\nproject(op22_defaults_model LANGUAGES CXX)\nadd_executable(op22_defaults_model main.cpp)\nset_property(TARGET op22_defaults_model PROPERTY CXX_STANDARD 17)\n',encoding='ascii')
for origin,name in [('default_controls.ltx','stock-base.ltx'),('default_controls_soc.ltx','stock-overlay.ltx')]:
 b=(a.game_root/'gamedata/configs/ixray_settings'/origin).read_bytes();(a.output/name).write_bytes(b);print(name,sha(b),len(b))
# Independent Python stock keyboard simulator: actual action names/groups and native command order.
rows=re.findall(r'\{\s*"([^"]+)"\s*,\s*(\w+)\s*,\s*(\w+)\s*,\s*(\w+)\s*\}',acts);assert len(rows)>100
expected={r[0]:[None,None] for r in rows};act={r[0].lower():r for r in rows};key={k.lower():k for k in names}
for f in ('stock-base.ltx','stock-overlay.ltx'):
 for line in (a.output/f).read_text().splitlines():
  sp=line.split()
  if len(sp)!=3 or sp[0] not in ('bind','bind_sec'):continue
  cmd,ac,k=sp;ar=act.get(ac.lower());kr=key.get(k.lower())
  if not ar or not kr:continue
  ac,_,kg,ag=ar;expected[ac][cmd=='bind_sec']=kr
  for oa,_,okg,oag in rows:
   if oa==ac or {kg,okg}=={'_sp','_mp'} or ag!=oag:continue
   expected[oa]=[None if v==kr else v for v in expected[oa]]
(a.output/'expected-preview.json').write_text(json.dumps(expected,indent=2),encoding='ascii')
print('actual native actions',len(rows),'known keyboard names',len(names),'nonempty native rows',sum(any(v) for v in expected.values()))
