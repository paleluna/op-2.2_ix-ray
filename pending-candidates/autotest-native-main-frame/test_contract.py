from pathlib import Path
import hashlib,json,sys,subprocess,tempfile
D=Path(__file__).resolve().parent;ROOT=D.parents[1]
sys.path.insert(0,str(ROOT/'tools'))
from verify_native_patch_chain import apply_delta
sha=lambda b:hashlib.sha256(b).hexdigest()
M=json.loads((D/'NATIVE_AUTOTEST_MAIN_FRAME.json').read_text())
src=(ROOT/'.local/ixray-source'/M['files'][0]['file']).read_bytes()
assert sha(src)==M['files'][0]['before_sha256']
patch=(D/'op22-native-autotest-main-frame.patch').read_bytes();assert sha(patch)==M['patch_sha256']
post=apply_delta(src,patch.split(b'--- a/',1)[1]);assert sha(post)==M['files'][0]['after_sha256']
s=post.decode('latin1').replace("\r\n","\n")
a=s.index("static void OP22AutotestNativeMainFrame()")
z=s.index("void CLevel::OnFrame()",a)
helper=s[a:z]
assert s.count("OP22AutotestNativeMainFrame();")==1
assert s.index("OP22AutotestNativeMainFrame();",z)<s.index("inherited::OnFrame();",z)
assert "if (bReady && game_configured && game && !g_dedicated_server && IsGameTypeSingle() && !IsDemoPlay())" in s[z:]
pre=r"""
#include <cassert>
#include <cstring>
#include <stdexcept>
using u32=unsigned;
static bool auto_test=true,primary=true,section=true,line=true,flag=true,exists=true,valid=true,terminal=false,throws=false,reenter=false;
static unsigned invocations=0,lookups=0,logs=0,stops=0;
struct Settings { bool section_exist(const char*){return section;}bool line_exist(const char*,const char*){return line;}bool r_bool(const char*,const char*){return flag;} } settings,*pSettings=&settings;
namespace Autotest { bool Active(){return auto_test;} }
struct App { bool IsPrimaryThread(){return primary;} } g_AppInfo;
struct Dev { u32 dwFrame=1; } Device;
void Msg(const char*){++logs;}
static void OP22AutotestNativeMainFrame();
namespace luabind { template<class T> struct functor { bool is_valid(){return valid;}bool operator()(bool stop){++invocations;if(stop)++stops;if(reenter)OP22AutotestNativeMainFrame();if(throws)throw std::runtime_error("mock");return terminal||stop;} }; }
struct Engine { bool functor(const char* name,luabind::functor<bool>&){assert(!std::strcmp(name,"op22_native_main_frame.tick"));++lookups;return exists;} };
struct Ai { Engine& script_engine(){static Engine e;return e;} }; Ai& ai(){static Ai a;return a;}
"""
postlude=r"""
int main(int argc,char**argv){
 assert(argc==2);auto c=argv[1];
 if(!strcmp(c,"off")){ auto_test=false;OP22AutotestNativeMainFrame();auto_test=true;primary=false;OP22AutotestNativeMainFrame();primary=true;pSettings=nullptr;OP22AutotestNativeMainFrame();pSettings=&settings;section=false;OP22AutotestNativeMainFrame();section=true;line=false;OP22AutotestNativeMainFrame();line=true;flag=false;OP22AutotestNativeMainFrame();assert(!lookups&&!invocations&&!logs); }
 else if(!strcmp(c,"dedup")){reenter=true;OP22AutotestNativeMainFrame();OP22AutotestNativeMainFrame();++Device.dwFrame;OP22AutotestNativeMainFrame();assert(invocations==2&&lookups==2&&!logs);}
 else if(!strcmp(c,"terminal")){terminal=true;OP22AutotestNativeMainFrame();++Device.dwFrame;OP22AutotestNativeMainFrame();assert(invocations==1&&lookups==1&&!logs);}
 else if(!strcmp(c,"missing")){exists=false;OP22AutotestNativeMainFrame();++Device.dwFrame;OP22AutotestNativeMainFrame();assert(!invocations&&lookups==1&&logs==1);}
 else if(!strcmp(c,"invalid")){valid=false;OP22AutotestNativeMainFrame();++Device.dwFrame;OP22AutotestNativeMainFrame();assert(!invocations&&lookups==1&&logs==1);}
 else if(!strcmp(c,"throw")){throws=true;OP22AutotestNativeMainFrame();++Device.dwFrame;OP22AutotestNativeMainFrame();assert(invocations==1&&lookups==1&&logs==1);}
 else if(!strcmp(c,"limit")){for(unsigned i=0;i<3610;++i){Device.dwFrame=i;OP22AutotestNativeMainFrame();}assert(invocations==3600&&stops==1&&lookups==3600&&!logs);}
 else return 2;
}
"""
with tempfile.TemporaryDirectory(prefix='op22-mainframe-') as tmp:
 t=Path(tmp);(t/'test.cpp').write_text(pre+helper+postlude)
 subprocess.run(['cl.exe','/nologo','/EHsc','/std:c++20','/W4','/WX','test.cpp'],cwd=t,check=True)
 for case in ('off','dedup','terminal','missing','invalid','throw','limit'):
  subprocess.run([str(t/'test.exe'),case],cwd=t,check=True);print('PASS',case)
print('EXACT SOURCE MODEL PASS; no game run')
