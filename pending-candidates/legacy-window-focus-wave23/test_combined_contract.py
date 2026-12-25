
from pathlib import Path
import ast,hashlib,json,re,subprocess,sys,tempfile,os
D=Path(__file__).resolve().parent;ROOT=D.parents[1];K=ROOT/'pending-candidates/legacy-buffered-keyboard-wave22'
sys.path.insert(0,str(ROOT/'tools'))
from verify_native_patch_chain import SRC,apply_delta
sha=lambda b:hashlib.sha256(b).hexdigest()
def load(d,ident,name,prior=None):
 m=json.loads((d/f'NATIVE_{ident}.json').read_text());raw=(d/f'op22-native-{name}.patch').read_bytes();assert sha(raw)==m['patch_sha256']
 sections={s.splitlines()[0].decode():s for s in re.split(rb'(?m)^--- a/',raw)[1:]}
 out={}
 for f in m['files']:
  o=(SRC/f['file']).read_bytes();o=prior[f['file']].replace('\n','\r\n').encode('latin1') if prior and f['file'] in prior else o;assert sha(o)==f['before_sha256'];a=apply_delta(o,sections[f['file']]);assert sha(a)==f['after_sha256'];out[f['file']]=a.decode('latin1').replace('\r\n','\n')
 return out
k=load(K,'LEGACY_BUFFERED_KEYBOARD','legacy-buffered-keyboard');f=load(D,'LEGACY_WINDOW_FOCUS','legacy-window-focus',k)
def extract(text,cls,names):
 out=[]
 for n in names:
  q=re.findall(r'(?ms)^(?:bool|void) '+cls+r'::'+n+r'[^\n]*\n\{.*?^\}',text);assert len(q)==1,n;out+=q
 return '\n'.join(out)
fc=f['src/xrEngine/device.cpp'];fw=f['src/xrEngine/Device_wndproc.cpp']
kc=f['src/xrEngine/Xr_input.cpp'];kh=k['src/xrEngine/Xr_input.h']
events=fw[fw.index('case SDL_EVENT_WINDOW_MOUSE_ENTER:'):fw.index('case SDL_EVENT_QUIT:')]
decl=kh[kh.index('\tstruct LegacyKeyboardEdge'):kh.index('\n\tFvector2 LeftAxis')]
def literal(p,name):
 tr=ast.parse(p.read_text(encoding='utf-8-sig'))
 return next(ast.literal_eval(n.value) for n in tr.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id==name for t in n.targets))
fp=literal(D/'test_contract.py','prefix').replace('#include <cassert>','#include <cassert>\n#include <functional>')
fp=fp.replace('class CInput { public: bool IsAcquire=false; void acquire(); };','')
fp=fp.replace('struct Seq {unsigned count=0; template<auto> void Process(){++count;}};', 'struct Seq {unsigned count=0; std::function<void()> handler; template<auto> void Process(){++count;if(handler)handler();}};')
kp=literal(K/'test_contract.py','prefix')
# Reuse exact standalone keyboard mock declarations, replace the shared focus/ImGui mock with actual focus harness.
kp=kp.replace('struct Dev { bool IsEditorMode(){return false;} } Device;','')
kp=re.sub(r'struct CImGuiManager \{[^\n]*\n','',kp,count=1)
assert 'struct CImGuiManager' not in kp
kp=kp.replace('void acquire(){}','bool IsAcquire=false; void acquire();').replace('void unacquire(){}','void unacquire();')
methods=extract(fc,'CRenderDevice',['LegacyWindowFocusEnabled','OnWM_Activate'])+'\nvoid CRenderDevice::event(int type){switch(type){'+events+'default:break;}}\n'
methods+=extract(kc,'CInput',['KeyboardButtonUpdate','LegacyKeyboardDiscard','LegacyKeyboardNoInput','LegacyKeyboardUpdate','KeyboardUpdate','iGetAsyncKeyState','NoInputUpdate','OnAppActivate','OnAppDeactivate','acquire','unacquire'])
cases=r'''
void equal(const Receiver&r,std::initializer_list<int> want){assert(r.events==std::vector<int>(want));}
void wire(CInput& x,Receiver& r){
 Device=CRenderDevice{};settings=Settings{};pSettings=&settings;flags=SDL_WINDOW_INPUT_FOCUS;
 x.legacyBufferedKeyboard=true;x.cbStack={&r};
 Device.seqAppActivate.handler=[&](){x.OnAppActivate();};
 Device.seqAppDeactivate.handler=[&](){x.OnAppDeactivate();};
 r.deactivate=[&](){for(int i=0;i<x.COUNT_KB_BUTTONS;++i)if(x.iGetAsyncKeyState(i))r.IR_OnKeyboardRelease(i);};
}
int main(){
 {CInput x;Receiver r;wire(x,r);x.KeyboardButtonUpdate(1,true);x.KeyboardButtonUpdate(1,false);Device.event(SDL_EVENT_WINDOW_MOUSE_LEAVE);Device.event(SDL_EVENT_WINDOW_FOCUS_GAINED);x.KeyboardUpdate();equal(r,{101,201});assert(Device.seqAppDeactivate.count==0);}
 {CInput x;Receiver r;wire(x,r);x.KeyboardButtonUpdate(1,true);x.KeyboardUpdate();r.events.clear();x.KeyboardButtonUpdate(1,false);flags=0;Device.event(SDL_EVENT_WINDOW_FOCUS_LOST);Device.event(SDL_EVENT_WINDOW_FOCUS_LOST);x.KeyboardUpdate();equal(r,{201});flags=SDL_WINDOW_INPUT_FOCUS;Device.event(SDL_EVENT_WINDOW_FOCUS_GAINED);x.KeyboardButtonUpdate(2,true);x.KeyboardButtonUpdate(2,false);x.KeyboardUpdate();equal(r,{201,102,202});}
 {CInput x;Receiver r;wire(x,r);x.KeyboardButtonUpdate(1,true);x.KeyboardButtonUpdate(1,false);Device.event(SDL_EVENT_WINDOW_FOCUS_LOST);Device.event(SDL_EVENT_WINDOW_FOCUS_GAINED);x.KeyboardUpdate();equal(r,{});}
 {CInput x;Receiver r;wire(x,r);r.press=[&](int i){if(i==1){Device.event(SDL_EVENT_WINDOW_FOCUS_LOST);Device.event(SDL_EVENT_WINDOW_FOCUS_GAINED);}};x.KeyboardButtonUpdate(1,true);x.KeyboardButtonUpdate(1,false);x.KeyboardButtonUpdate(2,true);x.KeyboardButtonUpdate(2,false);x.KeyboardUpdate();equal(r,{101,201});}
 {CInput x;Receiver r;wire(x,r);settings.enabled=false;x.KeyboardButtonUpdate(1,true);x.KeyboardButtonUpdate(1,false);Device.event(SDL_EVENT_WINDOW_MOUSE_ENTER);x.KeyboardUpdate();equal(r,{});assert(Device.seqAppDeactivate.count==1);}
 {CInput x;Receiver r;wire(x,r);x.legacyBufferedKeyboard=false;x.KeyboardButtonUpdate(1,true);x.KeyboardButtonUpdate(1,false);Device.event(SDL_EVENT_WINDOW_MOUSE_LEAVE);x.KeyboardUpdate();equal(r,{});assert(Device.seqAppDeactivate.count==0);}
 {CInput x;Receiver r;wire(x,r);x.KeyboardButtonUpdate(1,true);r.activate=[&](){assert(!x.iGetAsyncKeyState(1));};Device.event(SDL_EVENT_WINDOW_FOCUS_LOST);Device.event(SDL_EVENT_WINDOW_FOCUS_GAINED);x.KeyboardUpdate();equal(r,{});assert(x.IsAcquire&&!relative_enabled);}
 std::cout<<"PASS 7 combined extracted C++ focus-keyboard contracts\n";
}
'''
with tempfile.TemporaryDirectory(prefix='op22-combined-input-') as tmp:
 t=Path(tmp);(t/'probe.cpp').write_text(fp+'\n'+kp+decl+'\n};\n'+methods+'\n'+cases,encoding='utf8')
 bat=t/'build.bat';bat.write_text('@echo off\ncall "C:\\Program Files (x86)\\Microsoft Visual Studio\\2022\\BuildTools\\VC\\Auxiliary\\Build\\vcvars64.bat" >nul\nif errorlevel 1 exit /b %errorlevel%\ncl.exe /nologo /EHsc /std:c++20 probe.cpp /Fe:probe.exe\nif errorlevel 1 exit /b %errorlevel%\nprobe.exe\nexit /b %errorlevel%\n',encoding='ascii')
 subprocess.run([os.environ['ComSpec'],'/d','/c',str(bat)],cwd=t,check=True)

