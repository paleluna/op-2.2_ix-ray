
from pathlib import Path
import hashlib,json,re,subprocess,sys,tempfile,os
D=Path(__file__).resolve().parent
ROOT=D.parents[1]
sys.path.insert(0,str(ROOT/'tools'))
from verify_native_patch_chain import SRC,apply_delta
m=json.loads((D/'NATIVE_LEGACY_BUFFERED_KEYBOARD.json').read_text())
patch=(D/'op22-native-legacy-buffered-keyboard.patch').read_bytes()
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(patch)==m['patch_sha256']
sections={s.splitlines()[0].decode():s for s in re.split(rb'(?m)^--- a/',patch)[1:]}
posts={}
for f in m['files']:
 old=(SRC/f['file']).read_bytes();assert sha(old)==f['before_sha256']
 post=apply_delta(old,sections[f['file']]);assert sha(post)==f['after_sha256'];posts[f['file']]=post
print('exact pre/post replay PASS')
h=posts['src/xrEngine/Xr_input.h'].decode('latin1').replace('\r\n','\n')
c=posts['src/xrEngine/Xr_input.cpp'].decode('latin1').replace('\r\n','\n')
decl=h[h.index('\tstruct LegacyKeyboardEdge'):h.index('\n\tFvector2 LeftAxis')]
names=['KeyboardButtonUpdate','LegacyKeyboardDiscard','LegacyKeyboardNoInput','LegacyKeyboardUpdate','KeyboardUpdate','iGetAsyncKeyState','NoInputUpdate','OnAppActivate','OnAppDeactivate']
methods=[]
for n in names:
 matches=re.findall(r'(?ms)^(?:bool|void) CInput::'+n+r'[^\n]*\n\{.*?^\}',c);assert len(matches)==1,n
 methods.extend(matches)
prefix=r'''
#include <vector>
#include <functional>
#include <cstring>
#include <cassert>
#include <iostream>
using std::size_t;
using SDL_Scancode=int;
template<class T> using xr_vector=std::vector<T>;
constexpr int MOUSE_1=100,MOUSE_8=107;
#define ZeroMemory(p,n) std::memset(p,0,n)
int warnings=0;
void Log(const char*) {++warnings;}
struct Dev { bool IsEditorMode(){return false;} } Device;
struct CImGuiManager { bool capture=false; static CImGuiManager& Instance(){static CImGuiManager x;return x;} bool IsCapturingInputs(){return capture;} };
struct Receiver {
 std::vector<int> events;
 std::function<void(int)> press,release,hold;
 std::function<void()> deactivate,activate;
 void IR_OnKeyboardPress(int i){events.push_back(100+i);if(press)press(i);}
 void IR_OnKeyboardRelease(int i){events.push_back(200+i);if(release)release(i);}
 void IR_OnKeyboardHold(int i){events.push_back(300+i);if(hold)hold(i);}
 void IR_OnMouseRelease(int){}
 void IR_OnDeactivate(){if(deactivate)deactivate();}
 void IR_OnActivate(){if(activate)activate();}
};
class CInput {
public:
 static constexpr int COUNT_KB_BUTTONS=16,COUNT_MOUSE_BUTTONS=8;
 char KBState[COUNT_KB_BUTTONS]{},old_KBState[COUNT_KB_BUTTONS]{},mouseState[COUNT_MOUSE_BUTTONS]{},old_mouseState[COUNT_MOUSE_BUTTONS]{};
 float offs[3]{};bool mouseMoved=false,mouseScrolled=false;
 std::vector<Receiver*> cbStack;
 bool iGetAsyncBtnState(int i){return mouseState[i]!=0;}
 Receiver* CurrentIR(){return cbStack.empty()?nullptr:cbStack.back();}
 void acquire(){}
 void unacquire(){}
 void KeyboardButtonUpdate(SDL_Scancode,bool);
 void KeyboardUpdate();
 bool iGetAsyncKeyState(int);
 void NoInputUpdate();
 void OnAppActivate();
 void OnAppDeactivate();
'''
suffix=r'''
void equal(const Receiver&r,std::initializer_list<int> want){assert(r.events==std::vector<int>(want));}
int main(){
 CImGuiManager& img=CImGuiManager::Instance();
 {CInput x;Receiver r;x.cbStack={&r};x.KeyboardButtonUpdate(1,true);x.KeyboardButtonUpdate(1,false);x.KeyboardUpdate();equal(r,{});}
 {CInput x;Receiver r;x.cbStack={&r};x.legacyBufferedKeyboard=true;x.KeyboardButtonUpdate(1,true);x.KeyboardButtonUpdate(1,false);x.KeyboardButtonUpdate(1,true);x.KeyboardButtonUpdate(1,false);x.KeyboardUpdate();equal(r,{101,201,101,201});assert(!x.iGetAsyncKeyState(1));}
 {CInput x;Receiver r;x.cbStack={&r};x.legacyBufferedKeyboard=true;r.press=[&](int k){assert(x.iGetAsyncKeyState(k));if(k==2)assert(x.iGetAsyncKeyState(3));};
 x.KeyboardButtonUpdate(3,true);x.KeyboardButtonUpdate(2,true);x.KeyboardButtonUpdate(2,true);x.KeyboardButtonUpdate(3,false);x.KeyboardUpdate();equal(r,{103,102,203,302});x.KeyboardUpdate();equal(r,{103,102,203,302,302});}
 {CInput x;Receiver old,newr;x.cbStack={&old};x.legacyBufferedKeyboard=true;old.press=[&](int){x.KeyboardUpdate();x.cbStack.push_back(&newr);};x.KeyboardButtonUpdate(1,true);x.KeyboardButtonUpdate(1,false);x.KeyboardButtonUpdate(2,true);x.KeyboardUpdate();equal(old,{101});equal(newr,{201,102,302});}
 {CInput x;Receiver r;x.cbStack={&r};x.legacyBufferedKeyboard=true;x.KeyboardButtonUpdate(1,true);x.KeyboardUpdate();r.events.clear();x.KeyboardButtonUpdate(1,false);x.KeyboardButtonUpdate(2,true);x.KeyboardButtonUpdate(2,false);x.NoInputUpdate();x.KeyboardUpdate();equal(r,{201});}
 {CInput x;Receiver r;x.cbStack={&r};x.legacyBufferedKeyboard=true;r.press=[&](int){img.capture=true;};x.KeyboardButtonUpdate(1,true);x.KeyboardButtonUpdate(1,false);x.KeyboardButtonUpdate(2,true);x.KeyboardButtonUpdate(2,false);x.KeyboardUpdate();img.capture=false;equal(r,{101,201});}
 {CInput x;Receiver r;x.cbStack={&r};x.legacyBufferedKeyboard=true;r.deactivate=[&](){for(int i=0;i<x.COUNT_KB_BUTTONS;++i)if(x.iGetAsyncKeyState(i))r.IR_OnKeyboardRelease(i);};x.KeyboardButtonUpdate(1,true);x.KeyboardUpdate();r.events.clear();x.KeyboardButtonUpdate(2,true);x.OnAppDeactivate();x.OnAppActivate();x.KeyboardUpdate();equal(r,{201});assert(!x.iGetAsyncKeyState(2));}
 {CInput x;Receiver r;x.cbStack={&r};x.legacyBufferedKeyboard=true;x.KeyboardButtonUpdate(-1,true);x.KeyboardButtonUpdate(16,true);assert(!x.iGetAsyncKeyState(-1));x.KeyboardUpdate();equal(r,{});}
 {CInput x;Receiver r;x.cbStack={&r};x.legacyBufferedKeyboard=true;for(int i=0;i<1025;++i)x.KeyboardButtonUpdate(1,i%2==0);assert(warnings==1);x.KeyboardUpdate();equal(r,{101,301});}

 {CInput x;Receiver r;x.cbStack={&r};x.legacyBufferedKeyboard=true;r.deactivate=[&](){for(int i=0;i<x.COUNT_KB_BUTTONS;++i)if(x.iGetAsyncKeyState(i))r.IR_OnKeyboardRelease(i);};x.KeyboardButtonUpdate(1,true);x.KeyboardUpdate();r.events.clear();x.OnAppDeactivate();x.OnAppDeactivate();x.OnAppActivate();x.OnAppActivate();x.KeyboardButtonUpdate(2,true);x.KeyboardButtonUpdate(2,false);x.KeyboardUpdate();equal(r,{201,102,202});}
 {CInput x;Receiver r;x.cbStack={&r};x.legacyBufferedKeyboard=true;r.deactivate=[&](){for(int i=0;i<x.COUNT_KB_BUTTONS;++i)if(x.iGetAsyncKeyState(i))r.IR_OnKeyboardRelease(i);};r.press=[&](int k){if(k==1){x.OnAppDeactivate();x.OnAppActivate();}};x.KeyboardButtonUpdate(1,true);x.KeyboardButtonUpdate(1,false);x.KeyboardButtonUpdate(2,true);x.KeyboardButtonUpdate(2,false);x.KeyboardUpdate();equal(r,{101,201});x.KeyboardButtonUpdate(3,true);x.KeyboardButtonUpdate(3,false);x.KeyboardUpdate();equal(r,{101,201,103,203});}
 {CInput x;Receiver r;x.cbStack={&r};x.legacyBufferedKeyboard=true;x.KeyboardButtonUpdate(1,true);x.KeyboardUpdate();r.events.clear();x.KeyboardButtonUpdate(1,false);x.OnAppDeactivate();x.OnAppActivate();x.KeyboardUpdate();equal(r,{});assert(!x.iGetAsyncKeyState(1));} // receiver deactivation mock omits release callback intentionally
 {CInput x;Receiver r;x.cbStack={&r};x.legacyBufferedKeyboard=true;x.KeyboardButtonUpdate(1,true);r.activate=[&](){assert(!x.iGetAsyncKeyState(1));};x.OnAppActivate();x.KeyboardUpdate();equal(r,{});}
 std::cout<<"13 extracted C++ contract tests PASS\n";
}
'''
with tempfile.TemporaryDirectory(prefix='op22-keyboard-contract-') as tmp:
 t=Path(tmp);(t/'probe.cpp').write_text(prefix+decl+'\n};\n'+'\n'.join(methods)+'\n'+suffix,encoding='utf8')
 bat=t/'build.bat';bat.write_text('@echo off\ncall "C:\\Program Files (x86)\\Microsoft Visual Studio\\2022\\BuildTools\\VC\\Auxiliary\\Build\\vcvars64.bat" >nul\nif errorlevel 1 exit /b %errorlevel%\ncl.exe /nologo /EHsc /std:c++20 probe.cpp /Fe:probe.exe\nif errorlevel 1 exit /b %errorlevel%\nprobe.exe\nexit /b %errorlevel%\n',encoding='ascii')
 subprocess.run([os.environ['ComSpec'],'/d','/c',str(bat)],cwd=t,check=True)


