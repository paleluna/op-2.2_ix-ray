
from pathlib import Path
import hashlib,json,re,subprocess,sys,tempfile,os
D=Path(__file__).resolve().parent
ROOT=D.parents[1]
sys.path.insert(0,str(ROOT/'tools'))
from verify_native_patch_chain import SRC,apply_delta
m=json.loads((D/'NATIVE_LEGACY_WINDOW_FOCUS.json').read_text())
patch=(D/'op22-native-legacy-window-focus.patch').read_bytes()
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(patch)==m['patch_sha256']
sections={s.splitlines()[0].decode():s for s in re.split(rb'(?m)^--- a/',patch)[1:]}
posts={}
kd=ROOT/'pending-candidates/legacy-buffered-keyboard-wave22'
km=json.loads((kd/'NATIVE_LEGACY_BUFFERED_KEYBOARD.json').read_text())
kr=(kd/'op22-native-legacy-buffered-keyboard.patch').read_bytes();assert sha(kr)==km['patch_sha256']
ks={x.splitlines()[0].decode():x for x in re.split(rb'(?m)^--- a/',kr)[1:]}
for f in m['files']:
 old=(SRC/f['file']).read_bytes()
 if f['file']=='src/xrEngine/Xr_input.cpp':
  rec=next(x for x in km['files'] if x['file']==f['file']);assert sha(old)==rec['before_sha256'];old=apply_delta(old,ks[f['file']]);assert sha(old)==rec['after_sha256']
 assert sha(old)==f['before_sha256'];post=apply_delta(old,sections[f['file']]);assert sha(post)==f['after_sha256'];posts[f['file']]=post.decode('latin1').replace('\r\n','\n')
c=posts['src/xrEngine/device.cpp'];w=posts['src/xrEngine/Device_wndproc.cpp']
methods=[]
for n in ('LegacyWindowFocusEnabled','OnWM_Activate'):
 matches=re.findall(r'(?ms)^(?:bool|void) CRenderDevice::'+n+r'[^\n]*\n\{.*?^\}',c);assert len(matches)==1,n
 methods.extend(matches)
input_cpp=posts['src/xrEngine/Xr_input.cpp']
acquire=re.findall(r'(?ms)^void CInput::acquire\(\)\n\{.*?^\}',input_cpp);assert len(acquire)==1
events=w[w.index('case SDL_EVENT_WINDOW_MOUSE_ENTER:'):w.index('case SDL_EVENT_QUIT:')]
grab=c[c.index('\tconst auto WindowFlags = SDL_GetWindowFlags'):c.index('\n\tg_bEnableStatGather')]
prefix=r'''
#include <cassert>
#include <iostream>
using u32=unsigned;
enum {SDL_EVENT_WINDOW_MOUSE_ENTER,SDL_EVENT_WINDOW_MOUSE_LEAVE,SDL_EVENT_WINDOW_FOCUS_GAINED,SDL_EVENT_WINDOW_FOCUS_LOST,SDL_EVENT_WINDOW_MINIMIZED,SDL_EVENT_WINDOW_RESTORED,SDL_EVENT_WINDOW_MAXIMIZED,SDL_EVENT_WINDOW_SHOWN,SDL_EVENT_WINDOW_HIDDEN};
enum {SDL_WINDOW_MINIMIZED=1,SDL_WINDOW_HIDDEN=2,SDL_WINDOW_INPUT_FOCUS=4};
enum {rsDeviceActive=1,rsFullscreen=2};
struct Flags {unsigned value=0;bool test(unsigned mask){return (value&mask)!=0;}} psDeviceFlags;
struct Settings {bool section=true,key=true,enabled=true;bool section_exist(const char*){return section;}bool line_exist(const char*,const char*){return key;}bool r_bool(const char*,const char*){return enabled;}} settings;
Settings* pSettings=&settings;
bool g_dedicated_server=false,grab_enabled=false,relative_enabled=false,cursor_visible=false,autotest=false;
unsigned flags=SDL_WINDOW_INPUT_FOCUS,logs=0;
struct AppInfo {int Window=0;} g_AppInfo;
unsigned SDL_GetWindowFlags(int){return flags;}
void SDL_SetWindowMouseGrab(int,bool on){grab_enabled=on;}
void SDL_SetWindowRelativeMouseMode(int,bool on){relative_enabled=on;}
void SDL_HideCursor(){cursor_visible=false;} void SDL_ShowCursor(){cursor_visible=true;}
void Msg(const char*,...){++logs;}
struct Autotest {static bool Active(){return autotest;}};
struct CImGuiManager { bool capture=false; static CImGuiManager& Instance(){static CImGuiManager x;return x;} bool IsCapturingInputs(){return capture;}};
struct pureAppActivate {void OnAppActivate(){}};
struct pureAppDeactivate {void OnAppDeactivate(){}};
struct Seq {unsigned count=0; template<auto> void Process(){++count;}};
struct Timer {unsigned now=100; unsigned GetElapsed_ms(){return now;}} TimerMM;
class CRenderDevice {public:
 bool b_is_Active=true,editor=false;
 unsigned app_inactive_time=0,app_inactive_time_start=0;
 Seq seqAppActivate,seqAppDeactivate;
 bool IsEditorMode(){return editor;}
 bool LegacyWindowFocusEnabled();
 void OnWM_Activate(bool,bool);
 void event(int);
 void idle(bool main_menu_active);
} Device;
class CInput { public: bool IsAcquire=false; void acquire(); };
'''
suffix=r'''
void reset(){
 Device=CRenderDevice{};settings=Settings{};pSettings=&settings;flags=SDL_WINDOW_INPUT_FOCUS;psDeviceFlags.value=0;g_dedicated_server=false;autotest=false;grab_enabled=false;relative_enabled=false;CImGuiManager::Instance().capture=false;
}
int main(){
 reset(); Device.event(SDL_EVENT_WINDOW_SHOWN); Device.event(SDL_EVENT_WINDOW_FOCUS_GAINED); Device.event(SDL_EVENT_WINDOW_MOUSE_ENTER); assert(Device.b_is_Active&&Device.seqAppDeactivate.count==0&&Device.seqAppActivate.count==0);
 reset(); Device.event(SDL_EVENT_WINDOW_MOUSE_LEAVE); Device.idle(false); assert(Device.b_is_Active&&Device.seqAppDeactivate.count==0&&relative_enabled);
 reset(); flags=0;Device.event(SDL_EVENT_WINDOW_FOCUS_LOST);Device.event(SDL_EVENT_WINDOW_MOUSE_LEAVE);Device.event(SDL_EVENT_WINDOW_FOCUS_LOST);Device.idle(false);assert(!Device.b_is_Active&&Device.seqAppDeactivate.count==1&&!relative_enabled&&!grab_enabled);flags=SDL_WINDOW_INPUT_FOCUS;Device.event(SDL_EVENT_WINDOW_FOCUS_GAINED);Device.event(SDL_EVENT_WINDOW_MOUSE_ENTER);Device.event(SDL_EVENT_WINDOW_FOCUS_GAINED);Device.idle(false);assert(Device.b_is_Active&&Device.seqAppActivate.count==1&&relative_enabled);
 reset();flags=SDL_WINDOW_MINIMIZED;Device.event(SDL_EVENT_WINDOW_MINIMIZED);Device.event(SDL_EVENT_WINDOW_FOCUS_LOST);Device.idle(false);assert(!Device.b_is_Active&&!relative_enabled&&Device.seqAppDeactivate.count==1);flags=0;Device.event(SDL_EVENT_WINDOW_RESTORED);assert(!Device.b_is_Active&&Device.seqAppDeactivate.count==1);flags=SDL_WINDOW_INPUT_FOCUS;Device.event(SDL_EVENT_WINDOW_FOCUS_GAINED);Device.event(SDL_EVENT_WINDOW_SHOWN);assert(Device.seqAppActivate.count==1&&Device.b_is_Active);
 reset();flags=SDL_WINDOW_HIDDEN;Device.event(SDL_EVENT_WINDOW_HIDDEN);Device.idle(false);assert(!Device.b_is_Active&&!relative_enabled);flags=0;Device.event(SDL_EVENT_WINDOW_SHOWN);assert(!Device.b_is_Active);flags=SDL_WINDOW_INPUT_FOCUS;Device.event(SDL_EVENT_WINDOW_FOCUS_GAINED);assert(Device.b_is_Active);
 reset();settings.enabled=false;Device.event(SDL_EVENT_WINDOW_MOUSE_ENTER);assert(Device.seqAppDeactivate.count==1);Device.event(SDL_EVENT_WINDOW_FOCUS_LOST);assert(Device.b_is_Active);flags=0;Device.idle(false);assert(relative_enabled); // stock behavior unchanged
 reset();settings.section=false;assert(!Device.LegacyWindowFocusEnabled());settings.section=true;settings.key=false;assert(!Device.LegacyWindowFocusEnabled());pSettings=nullptr;assert(!Device.LegacyWindowFocusEnabled());
 reset();Device.editor=true;assert(!Device.LegacyWindowFocusEnabled());Device.event(SDL_EVENT_WINDOW_MOUSE_ENTER);assert(Device.seqAppDeactivate.count==1);reset();g_dedicated_server=true;assert(!Device.LegacyWindowFocusEnabled());Device.idle(false);assert(!grab_enabled&&!relative_enabled);
 reset();autotest=true;psDeviceFlags.value=rsDeviceActive;flags=0;Device.event(SDL_EVENT_WINDOW_FOCUS_LOST);Device.idle(false);assert(Device.b_is_Active&&Device.seqAppDeactivate.count==0&&!relative_enabled);
 reset();psDeviceFlags.value=rsFullscreen;flags=0;Device.idle(false);assert(!relative_enabled);flags=SDL_WINDOW_INPUT_FOCUS|SDL_WINDOW_MINIMIZED;Device.idle(false);assert(!relative_enabled);flags=SDL_WINDOW_INPUT_FOCUS;Device.idle(false);assert(relative_enabled);
 reset();Device.idle(true);assert(!relative_enabled);CImGuiManager::Instance().capture=true;Device.idle(false);assert(!relative_enabled);CImGuiManager::Instance().capture=false;Device.idle(false);assert(relative_enabled);
 reset();for(int i=0;i<100;++i)Device.event(SDL_EVENT_WINDOW_FOCUS_GAINED);assert(logs==64);
 reset();cursor_visible=true;Device.event(SDL_EVENT_WINDOW_FOCUS_GAINED);assert(cursor_visible&&Device.seqAppDeactivate.count==0&&Device.seqAppActivate.count==0);
 reset();CInput in;in.acquire();assert(in.IsAcquire&&!relative_enabled);Device.idle(false);assert(relative_enabled);reset();settings.enabled=false;CInput stock;stock.acquire();assert(stock.IsAcquire&&relative_enabled);
 std::cout<<"PASS 14 extracted focus contracts (including existing stock behavior)\n";
}
'''
with tempfile.TemporaryDirectory(prefix='op22-focus-contract-') as tmp:
 t=Path(tmp);(t/'probe.cpp').write_text(prefix+'\n'.join(methods)+'\n'+acquire[0]+'\nvoid CRenderDevice::event(int type){switch(type){'+events+'default:break;}}\nvoid CRenderDevice::idle(bool main_menu_active){'+grab+'}\n'+suffix,encoding='utf8')
 bat=t/'build.bat';bat.write_text('@echo off\ncall "C:\\Program Files (x86)\\Microsoft Visual Studio\\2022\\BuildTools\\VC\\Auxiliary\\Build\\vcvars64.bat" >nul\nif errorlevel 1 exit /b %errorlevel%\ncl.exe /nologo /EHsc /std:c++20 probe.cpp /Fe:probe.exe\nif errorlevel 1 exit /b %errorlevel%\nprobe.exe\nexit /b %errorlevel%\n',encoding='ascii')
 subprocess.run([os.environ['ComSpec'],'/d','/c',str(bat)],cwd=t,check=True)
print('exact pre/post replay PASS')

