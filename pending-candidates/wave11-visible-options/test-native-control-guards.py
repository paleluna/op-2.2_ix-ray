from pathlib import Path
import argparse,sys,json,re,hashlib
p=argparse.ArgumentParser();p.add_argument('--repo',required=True,type=Path);p.add_argument('--patch-dir',required=True,type=Path);p.add_argument('--output',required=True,type=Path);a=p.parse_args()
src=a.repo/'.local/ixray-source';sys.path.insert(0,str(a.repo/'tools'));from verify_native_patch_chain import apply_delta
sha=lambda b:hashlib.sha256(b).hexdigest()
after={}
for stem,ident in [('keybinding-null-guards','KEYBINDING_NULL_GUARDS'),('plain-checkbox-draw','PLAIN_CHECKBOX_DRAW')]:
 patch=(a.patch_dir/('op22-native-'+stem+'.patch')).read_bytes();m=json.loads((a.patch_dir/('NATIVE_'+ident+'.json')).read_text())
 assert sha(patch)==m['patch_sha256']
 sections={s.splitlines()[0].decode():s for s in re.split(rb'(?m)^--- a/',patch)[1:]}
 for row in m['files']:
  rel=row['file'];b=(src/rel).read_bytes()
  if sha(b)==row['before_sha256']:b=apply_delta(b,sections[rel])
  assert sha(b)==row['after_sha256'];after[rel]=b.decode('latin1')
def extract(text,signature):
 start=text.index(signature);i=text.index('{',start);depth=1;j=i+1
 while depth:
  if text[j]=='{':depth+=1
  elif text[j]=='}':depth-=1
  j+=1
 return text[start:j]
s=after['src/xrUI/Widgets/UIEditKeyBind.cpp']
methods='\n\n'.join(extract(s,sig) for sig in ('bool CUIEditKeyBind::OnMouseDown(int mouse_btn)','bool CUIEditKeyBind::OnKeyboardAction(int dik, EUIMessages keyboard_action)','void CUIEditKeyBind::BindAction2Key()','void CUIEditKeyBind::OnMessage(const char* message)'))
row=extract(after['src/xrGame/ui/UIKeyBinding.cpp'],'if (kNOTBINDED == action_name_to_id(*exe))')
checkbox=extract(after['src/xrUI/Widgets/UICheckButton.cpp'],'void CUICheckButton::DrawTexture()')
base=r'''
// Regression of exact extracted candidate bodies with minimal stand-ins.
// This is NOT a native engine/UI runtime test.
#include <cassert>
#include <cstdio>
#include <cstring>
#include <string>
#include <algorithm>
using xr_string=std::string; using string64=char[64];
enum EUIMessages{WINDOW_KEY_PRESSED};
constexpr int MOUSE_1=1,MOUSE_2=2,MOUSE_3=3,kNOTBINDED=-1;
int native_effects=0, edit_mode_changes=0, log_calls=0;
struct _keyboard{const char* key_name;};struct _action{const char* action_name;int key_group;};
_keyboard key{"kQ"};_action valid{"valid",0}, other{"other",0};
int action_name_to_id(const char*s){return !strcmp(s,"missing")?kNOTBINDED:1;}
_action*action_name_to_ptr(const char*s){if(!strcmp(s,"valid"))return &valid;if(!strcmp(s,"other"))return &other;return nullptr;}
_keyboard*dik_to_ptr(int,bool){++native_effects;return &key;}
void Msg(const char*,const char*){++log_calls;}
template<size_t N>void xr_strcpy(char(&d)[N],const char*s){assert(strlen(s)<N);strcpy(d,s);}
template<size_t N>void xr_strcat(char(&d)[N],const char*s){assert(strlen(d)+strlen(s)<N);strcat(d,s);}
int xr_strcmp(const char*a,const char*b){return strcmp(a,b);}
bool is_group_not_conflicted(int a,int b){return a!=b;}
struct ConsoleTest{void Execute(const char*){++native_effects;}}console_impl;
ConsoleTest*Console=&console_impl;
struct CUIStatic{bool OnMouseDown(int){++native_effects;return true;}bool OnKeyboardAction(int,EUIMessages){++native_effects;return true;}};
struct CUIEditKeyBind:CUIStatic{
 _action*m_action=nullptr; _keyboard*m_keyboard=nullptr; bool m_bIsEditMode=false,m_bCursorOverWindow=true,m_bPrimary=true;
 void SetEditMode(bool b){m_bIsEditMode=b;++edit_mode_changes;}
 void SetValue(){++native_effects;} void OnFocusLost(){++native_effects;}
 void SendMessage2Group(const char*,const char*){++native_effects;}
 bool OnMouseDown(int); bool OnKeyboardAction(int,EUIMessages);void BindAction2Key();void OnMessage(const char*);
};
struct Shared{std::string s;const char*operator*()const{return s.c_str();}const char*c_str()const{return s.c_str();}};
struct Lines{std::string v="Native label";const char*GetText(){return v.c_str();}void SetText(const char*s){v=s;}};
struct Item{Lines l;bool enabled=true;Lines*TextItemControl(){return &l;}void Enable(bool v){enabled=v;}};
struct Bg{bool stretch=true;int draws=0;void SetStretchTexture(bool b){stretch=b;}void Draw(){++draws;}};
enum{Framemode_None,Framemode_Line,Framemode_Window};
struct CUI3tButton{int base_draws=0;virtual void DrawTexture(){++base_draws;}};
struct CUICheckButton:CUI3tButton{
 using inherited=CUI3tButton;int m_frameline_mode=Framemode_None;Bg*m_background=nullptr;bool m_bTextureEnable=true;void DrawTexture() override;
};
'''
test=r'''
int main(){
 CUIEditKeyBind e;e.m_bIsEditMode=true;
 assert(!e.OnMouseDown(MOUSE_1)&&!e.m_bIsEditMode&&native_effects==0);
 e.m_bIsEditMode=true;assert(!e.OnKeyboardAction(99,WINDOW_KEY_PRESSED)&&!e.m_bIsEditMode&&native_effects==0);
 e.BindAction2Key();e.OnMessage("valid=kQ");e.OnMessage(nullptr);assert(native_effects==0&&e.m_keyboard==nullptr);
 e.m_action=&valid;e.m_keyboard=&key;e.OnMessage("missing=kQ");assert(e.m_keyboard==&key&&native_effects==0);
 e.OnMessage("valid=kQ");assert(e.m_keyboard==&key&&native_effects==0);
 e.OnMessage("other=kQ");assert(e.m_keyboard==nullptr&&native_effects==1);
 e.BindAction2Key();assert(native_effects==2);
 int allocations=0;
 for(const char* name:{"missing","valid"}) {
   Shared exe{name},command_id{"label"};Item item;Item*pItem=&item;
   // Exactly extracted guard; continue must happen before any key edit child.
   ROW_GUARD
   assert(item.enabled&&item.l.v=="Native label");
   ++allocations;
 }
 assert(allocations==1&&log_calls==1);
 Bg b;CUICheckButton c;c.m_background=&b;c.DrawTexture();assert(!b.stretch&&b.draws==1&&c.base_draws==0);
 c.m_bTextureEnable=false;c.DrawTexture();assert(b.draws==1&&c.base_draws==0);
 c.m_frameline_mode=Framemode_Line;c.DrawTexture();assert(c.base_draws==1);
 std::puts("PASS exact extracted 4 keybind methods: null receiver mouse/keyboard/bind/message; unknown peer; valid conflict; invalid row cannot create edited child; checkbox natural draw and frame fallback. STUB DEPENDENCIES, NOT ENGINE RUNTIME.");
}
'''.replace('ROW_GUARD',row)
out=a.output;out.mkdir(parents=True,exist_ok=False)
(out/'main.cpp').write_text(base+methods+'\n'+checkbox+'\n'+test,encoding='utf-8')
(out/'CMakeLists.txt').write_text('cmake_minimum_required(VERSION 3.20)\nproject(op22_ui_guard_model LANGUAGES CXX)\nadd_executable(op22_ui_guard_model main.cpp)\nset_property(TARGET op22_ui_guard_model PROPERTY CXX_STANDARD 17)\n',encoding='ascii')
print('extracted exact candidate methods for native model')
