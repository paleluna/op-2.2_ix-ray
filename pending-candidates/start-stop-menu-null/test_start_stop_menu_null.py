"""Verify exact native null-menu delta and optionally compile actual extracted functions in tiny isolated mock. No engine build/game launch."""
from pathlib import Path
import argparse,hashlib,json,re,struct,subprocess,sys,tempfile
R=Path(__file__).resolve().parent;p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo',type=Path);p.add_argument('--compile',action='store_true');p.add_argument('--original-dll',type=Path);p.add_argument('--vcvars',type=Path,default=Path(r'C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\VC\Auxiliary\Build\vcvars64.bat'));a=p.parse_args()
repo=a.repo or next(x for x in R.parents if (x/'tools/verify_native_patch_chain.py').is_file());src=repo/'.local/ixray-source';sys.path.insert(0,str(repo/'tools'));from verify_native_patch_chain import apply_delta
m=json.loads((R/'NATIVE_START_STOP_MENU_NULL.json').read_text());sha=lambda b:hashlib.sha256(b).hexdigest();pd=(R/'op22-native-start-stop-menu-null.patch').read_bytes();assert sha(pd)==m['patch_sha256'];assert subprocess.check_output(['git','-C',str(src),'rev-parse','HEAD']).decode().strip()==m['source_commit'];secs={x.splitlines()[0].decode():x for x in re.split(rb'(?m)^--- a/',pd)[1:]};assert set(secs)=={x['file'] for x in m['files']};old={};new={}
for rec in m['files']:
 rel=rec['file'];raw=(src/rel).read_bytes();assert sha(raw)==rec['before_sha256'];after=apply_delta(raw,secs[rel]);assert sha(after)==rec['after_sha256'];old[Path(rel).name]=raw;new[Path(rel).name]=after

def function(src,anchor):
 src=src.replace(b'\r\n',b'\n');start=src.index(anchor);i=src.index(b'{',start);d=1;j=i+1
 while d:
  if src[j]==123:d+=1
  if src[j]==125:d-=1
  j+=1
 return src[start:j].decode('ascii')
level=b'void start_stop_menu(CUIDialogWnd* pDialog, bool bDoHideIndicators)';holder=b'void CDialogHolder::StartStopMenu(CUIDialogWnd* pDialog, bool bDoHideIndicators)';fl0=function(old['level_script.cpp'],level);fl1=function(new['level_script.cpp'],level);fh0=function(old['UIDialogHolder.cpp'],holder);fh1=function(new['UIDialogHolder.cpp'],holder)
for before,after in ((fl0,fl1),(fh0,fh1)):
 g=re.search(r'\n\t// Original OP intentionally accepts nil.*?\n\t\}',after,re.S);assert g and 'if (!pDialog)' in g[0] and 'g_pScriptEngine->print_stack();' in g[0] and 'return;' in g[0];assert after[:g.start()]+after[g.end():]==before
print('PASS exact source commit/hashes/patch replay for 2 exports; actual nonnil bodies unchanged byte-for-byte')
if a.original_dll:
 b=a.original_dll.read_bytes();e=struct.unpack_from('<I',b,0x3c)[0];n=struct.unpack_from('<H',b,e+6)[0];sz=struct.unpack_from('<H',b,e+20)[0];base=struct.unpack_from('<Q',b,e+48)[0];secs=[]
 for i in range(n):off=e+24+sz+i*40;vs,va,rs,rp=struct.unpack_from('<IIII',b,off+8);secs.append((va,rs,rp))
 def offva(va):
  rv=va-base
  for v,rs,p in secs:
   if v<=rv<v+rs:return p+rv-v
  raise ValueError(hex(va))
 for addr,expect in ((0x180c3d300,b'.?AVCUI@@'),(0x180c3d4b8,b'.?AVCDialogHolder@@')):
  col=struct.unpack_from('<Q',b,offva(addr-8))[0];values=struct.unpack_from('<6I',b,offva(col));off=offva(base+values[3])+16;typ=b[off:b.index(b'\0',off)];target=struct.unpack_from('<Q',b,offva(addr+0x28))[0];assert typ==expect and target==0x180aa5d10
 print('PASS original read-only PE RTTI CUI/CDialogHolder slot +0x28 both exact FUN_180aa5d10')
if not a.compile:raise SystemExit(0)
code=r'''
#include <cassert>
#include <string>
#include <vector>
#include <iostream>
using V=std::vector<std::string>;V ev;int notes=0,traces=0;
void Msg(const char* x){assert(std::string(x).find("received nil dialog")!=std::string::npos);++notes;}
struct ScriptEngine{bool vm=true;void* lua(){return vm?this:nullptr;}void print_stack(){assert(vm);++traces;}} engine;
ScriptEngine* g_pScriptEngine=&engine;
struct Fvector2{float x,y;Fvector2 set(float a,float b){x=a;y=b;return *this;}};
struct Cursor{void SetUICursorPosition(Fvector2 x){assert(x.x==512&&x.y==384);ev.push_back("center");}};Cursor& GetUICursor(){static Cursor c;return c;}
struct CUIDialogWnd{bool shown,needCenter;bool IsShown(){ev.push_back("shown?");return shown;}bool NeedCenterCursor(){ev.push_back("center?");return needCenter;}void HideDialog(){ev.push_back("hide");shown=false;}void ShowDialog(bool f){ev.push_back(f?"show1":"show0");shown=true;}};
struct Lock{};struct xrCriticalSectionGuard{explicit xrCriticalSectionGuard(Lock&){ev.push_back("lock");}~xrCriticalSectionGuard(){ev.push_back("unlock");}};
struct OldHolder{Lock DialogsLock;void StartStopMenu(CUIDialogWnd*,bool);void StopMenu(CUIDialogWnd* d){ev.push_back("stop");d->shown=false;}void StartMenu(CUIDialogWnd* d,bool f){ev.push_back(f?"start1":"start0");d->shown=true;}};
struct NewHolder{Lock DialogsLock;void StartStopMenu(CUIDialogWnd*,bool);void StopMenu(CUIDialogWnd* d){ev.push_back("stop");d->shown=false;}void StartMenu(CUIDialogWnd* d,bool f){ev.push_back(f?"start1":"start0");d->shown=true;}};
LEVEL0
LEVEL1
HOLDER0
HOLDER1
int main(){
 int cases=0;OldHolder oh;NewHolder nh;
 for(bool shown:{false,true})for(bool center:{false,true})for(bool hide:{false,true}){
  CUIDialogWnd a{shown,center},b=a;ev.clear();old_level_start_stop_menu(&a,hide);V v=ev;ev.clear();new_level_start_stop_menu(&b,hide);assert(ev==v&&a.shown==b.shown&&!notes&&!traces);++cases;
  CUIDialogWnd c{shown,center},d=c;ev.clear();oh.StartStopMenu(&c,hide);v=ev;ev.clear();nh.StartStopMenu(&d,hide);assert(ev==v&&c.shown==d.shown&&!notes&&!traces);++cases;
 }
 ev.clear();new_level_start_stop_menu(nullptr,true);nh.StartStopMenu(nullptr,true);assert(ev.empty()&&notes==2&&traces==2);
 engine.vm=false;new_level_start_stop_menu(nullptr,false);nh.StartStopMenu(nullptr,false);assert(ev.empty()&&notes==4&&traces==2);
 g_pScriptEngine=nullptr;new_level_start_stop_menu(nullptr,true);nh.StartStopMenu(nullptr,true);assert(ev.empty()&&notes==6&&traces==2);
 std::cout<<"PASS actual extracted old/new level and holder methods: "<<cases<<" nonnil behavior/lock/cursor/event comparisons identical, nil both guards no UI actions and safe diagnostic with/without VM/engine\n";
}
'''.replace('LEVEL0',fl0.replace('void start_stop_menu','void old_level_start_stop_menu'),1).replace('LEVEL1',fl1.replace('void start_stop_menu','void new_level_start_stop_menu'),1).replace('HOLDER0',fh0.replace('CDialogHolder::','OldHolder::'),1).replace('HOLDER1',fh1.replace('CDialogHolder::','NewHolder::'),1)
assert a.vcvars.is_file()
with tempfile.TemporaryDirectory(prefix='op22_menu_null_') as td:
 t=Path(td);cpp=t/'fixture.cpp';exe=t/'fixture.exe';obj=t/'fixture.obj';cpp.write_text(code,encoding='utf-8');bat=t/'compile_fixture.cmd';bat.write_text(f'@echo off\ncall "{a.vcvars}" >nul\nif errorlevel 1 exit /b 1\ncl /nologo /std:c++17 /EHsc /O2 /Fe:"{exe}" /Fo:"{obj}" "{cpp}"\nexit /b %errorlevel%\n',encoding='ascii');subprocess.run(['cmd.exe','/d','/c',str(bat)],cwd=t,check=True);subprocess.run([str(exe)],cwd=t,check=True)
