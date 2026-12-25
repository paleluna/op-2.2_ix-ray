from pathlib import Path
import hashlib,sys,re,subprocess,tempfile
D=Path(__file__).resolve().parent; ROOT=D.parents[1]; sys.path.insert(0,str(ROOT/'tools'))
from verify_native_patch_chain import SRC,apply_delta
raw=(SRC/'src/xrUI/Widgets/UIFrameWindow.cpp').read_bytes(); patch=(D/'op22-native-legacy-frame-window-logical-tiles.patch').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='23cb972d2829382afb81037228c53651f0db567612c04ae36135554fdfada46d'
post=apply_delta(raw,patch); assert hashlib.sha256(post).hexdigest()=='aed31e3c34b69a8c53c6d14ccb2bce69ad4c58df632e648d3b29b468367c8896'
s=post.decode().replace('\r\n','\n'); helper=s[s.index('namespace\n'):s.index('void draw_rect(')]; method=lambda n: re.search(r'(?ms)^(?:void|bool) CUIFrameWindow::'+n+r'\([^\n]*\)\n\{.*?^\}',s).group()
code=r"""
#include <cassert>
#include <cmath>
#include <algorithm>
#include <vector>
#include <string>
#include <cstdio>
#include <limits>
using u32=unsigned int;
struct Fvector2{float x,y;};struct Frect{Fvector2 lt,rb;float width()const{return rb.x-lt.x;}float height()const{return rb.y-lt.y;}};
bool _valid(Fvector2 x){return std::isfinite(x.x)&&std::isfinite(x.y);} bool _valid(Frect x){return _valid(x.lt)&&_valid(x.rb);}
constexpr float EPS_L=0.00001f; int iCeil(float x){return (int)std::ceil(x);} void Msg(const char*,...){};
#define R_ASSERT assert
struct Settings{bool present=true,line=true,value=false;bool section_exist(const char*){return present;}bool line_exist(const char*,const char*){return line;}bool r_bool(const char*,const char*){return value;}} setting,*pSettings=&setting;
struct UIType{float x=1,y=1;int m_currentPointType=0;void ClientToScreenScaled(Fvector2& p){p.x*=x;p.y*=y;}void ClientToScreenScaledWidth(float& p){p*=x;}void ClientToScreenScaledHeight(float& p){p*=y;}} ui;UIType& UI(){return ui;}
struct IUIRender{enum{ptTriList};};struct Render{u32 bytes=4194304,reserved=0,used=0;std::vector<u32> calls;int flushes=0;void SetShader(int){}void GetActiveTextureResolution(Fvector2& p){p={1024,1024};}u32 VBuffMaxSize(){return bytes;}void StartPrimitive(u32 n,int,int){assert(!reserved&&n*28ull<=bytes);reserved=n;used=0;calls.push_back(n);}void FlushPrimitive(){assert(reserved&&used<=reserved);reserved=0;++flushes;}} render,*UIRender=&render;
struct Quad{Fvector2 a,b,ta,tb;};std::vector<Quad> quads;
void draw_rect(Fvector2 a,Fvector2 b,Fvector2 ta,Fvector2 tb,u32,Fvector2 const&){assert(render.reserved);render.used+=6;assert(render.used<=render.reserved);quads.push_back({a,b,ta,tb});}
struct CUIWindow{Fvector2 size{};void SetWndSize(const Fvector2&s){size=s;}};
struct CUIFrameWindow:CUIWindow{using inherited=CUIWindow;enum{fmBK,fmL,fmR,fmT,fmB,fmLT,fmRB,fmRT,fmLB,fmMax};bool m_bTextureVisible=true;int sh=1,*m_shader=&sh;std::string dbg_tex_name="test";Frect m_tex_rect[fmMax];u32 m_texture_color=0;Frect bounds;void GetAbsoluteRect(Frect& o){o=bounds;}void SetWndSize(const Fvector2&);void DrawElements();bool get_points(Frect const&,int,Fvector2&,Fvector2&,Fvector2&,Fvector2&);void draw_tile_line(Frect,int,bool,Fvector2 const&);void draw_tile_rect(Frect,int,Fvector2 const&);CUIFrameWindow(float w,float h){bounds={{11,17},{11+w,17+h}};for(int i=0;i<fmMax;++i)m_tex_rect[i]={{float(i*10),0},{float(i*10+4),4}};}};
"""+helper+'\n'.join(method(n) for n in ('SetWndSize','DrawElements','get_points','draw_tile_line','draw_tile_rect'))+r"""
void reset(float sx,float sy,bool flag,u32 bytes=4194304){ui.x=sx;ui.y=sy;setting={true,true,flag};pSettings=&setting;render=Render{};render.bytes=bytes;quads.clear();}
bool near(float a,float b){return std::abs(a-b)<0.001f;}
int main(){
 for(auto scale:{Fvector2{1,1},Fvector2{1.875f,1.40625f},Fvector2{3.75f,2.8125f}}){reset(scale.x,scale.y,true);CUIFrameWindow f(327,690);f.DrawElements();assert(f.m_bTextureVisible&&quads.size()==14186&&render.calls.size()==1&&render.calls[0]==14186*6&&render.flushes==1);assert(near(quads[0].a.x,11*scale.x)&&near(quads[0].b.x,15*scale.x)&&near(quads[0].b.y,21*scale.y));auto q=quads.back();assert(near(q.b.x,334*scale.x)&&near(q.b.y,703*scale.y));assert(near(q.tb.x-q.ta.x,3)&&near(q.tb.y-q.ta.y,2));}
 reset(1,1,false);CUIFrameWindow f(327,690);f.DrawElements();assert(quads.size()==14186);reset(1.875f,1.40625f,false,10000000);f.DrawElements();assert(quads.size()==37422);
 reset(1.875f,1.40625f,true,6*32*1000);f.DrawElements();assert(quads.size()==14186&&render.calls.size()==15&&render.flushes==15&&render.calls.back()==186*6);
 reset(1,1,true);CUIFrameWindow large(800,800);large.DrawElements();assert(quads.size()==40000&&render.calls.size()==2);
 reset(1.875f,1.40625f,true);f.SetWndSize({1,1});assert(f.size.x==8&&f.size.y==8);reset(1.875f,1.40625f,false);f.SetWndSize({1,1});assert(f.size.x==15&&f.size.y==11.25f);
 reset(1,1,true);pSettings=nullptr;f.DrawElements();assert(quads.size()==14186);reset(1,1,true);setting.line=false;f.DrawElements();assert(quads.size()==14186);
 reset(1,1,true);CUIFrameWindow z(327,690);z.m_tex_rect[0].rb.x=z.m_tex_rect[0].lt.x;z.DrawElements();assert(!z.m_bTextureVisible&&render.calls.empty());reset(1,1,true);CUIFrameWindow bad(3,3);bad.DrawElements();assert(!bad.m_bTextureVisible&&render.calls.empty());reset(1,1,true);CUIFrameWindow huge(100000,100000);huge.DrawElements();assert(!huge.m_bTextureVisible&&render.calls.empty());
 reset(1,1,true,1);CUIFrameWindow cap(327,690);cap.DrawElements();assert(!cap.m_bTextureVisible&&render.calls.empty());
 puts("PASS 15 focused logical frame geometry/UV/order/default/batch/rejection cases");}
"""
with tempfile.TemporaryDirectory(prefix='op22-frame-model-') as name:
 t=Path(name); (t/'model.cpp').write_text(code); bat=t/'build.bat'; bat.write_text('call "C:\\Program Files (x86)\\Microsoft Visual Studio\\2022\\BuildTools\\VC\\Auxiliary\\Build\\vcvars64.bat" >nul\ncl.exe /nologo /EHsc /std:c++20 /MD model.cpp /Fe:model.exe\nif errorlevel 1 exit /b 1\nmodel.exe\n'); subprocess.run(['cmd.exe','/d','/c',str(bat)],cwd=t,check=True)
