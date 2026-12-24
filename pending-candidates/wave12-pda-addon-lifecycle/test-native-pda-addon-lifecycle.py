#!/usr/bin/env python3
"""Model exact staged PDA owner/cover methods; preserve distinction from native engine runtime."""
from pathlib import Path
import argparse,hashlib,json
p=argparse.ArgumentParser();p.add_argument('--candidate',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
m=json.loads((a.candidate/'NATIVE_PDA_ADDON_LIFECYCLE.json').read_text());pins={r['file']:r['after_sha256'] for r in m['files']}
def read(f):
 b=(a.candidate/'candidate-native'/f).read_bytes();assert hashlib.sha256(b).hexdigest()==pins[f];return b.decode('latin1').replace('\r\n','\n')
def grab(text,sig):
 i=text.index(sig);j=text.index('{',i);d=1;j+=1
 while d:
  if text[j]=='{':d+=1
  elif text[j]=='}':d-=1
  j+=1
 return text[i:j]
s=read('src/xrGame/ui/UIPdaWnd.cpp');holder=read('src/xrUI/Widgets/UIDialogHolder.cpp')
start=grab(holder,'void CDialogHolder::StartMenu(');stop=grab(holder,'void CDialogHolder::StopMenu(')
assert start.index('SetMainInputReceiver')<start.index('m_input_receivers.back().m_flags')<start.index('pDialog->OnMenuStarted()')
assert stop.index('pDialog->BeforeMenuStopped()')<stop.index('TopInputReceiver()==pDialog')<stop.index('SetMainInputReceiver')
methods='\n'.join(grab(s,x) for x in ('void CUIPdaWnd::BeforeMenuStopped()','bool CUIPdaWnd::RequestLegacyClose()','bool CUIPdaWnd::CoverLegacyOverlay(CUIDialogWnd* overlay)','void CUIPdaWnd::Update()','void CUIPdaWnd::Draw()'))
base=r'''
#ifdef NDEBUG
#undef NDEBUG
#endif
#include <cassert>
#include <cstdio>
#include <string>
#include <vector>
#include <algorithm>
struct CDialogHolder;
struct CUIDialogWnd{CDialogHolder*h=nullptr;bool shown=false;int updates=0,draws=0;virtual ~CUIDialogWnd()=default;bool IsShown()const{return shown;}CDialogHolder*GetHolder(){return h;}virtual void Update(){++updates;}virtual void Draw(){++draws;}virtual void OnMenuStarted(){}virtual void BeforeMenuStopped(){}};
struct CDialogHolder{
 struct item{CUIDialogWnd*p;bool indicators;};std::vector<item> stack;bool indicators=true;
 CUIDialogWnd*TopInputReceiver(){return stack.empty()?nullptr:stack.back().p;}
 void StartDialog(CUIDialogWnd*p){assert(!p->shown);p->h=this;p->shown=true;stack.push_back({p,indicators});indicators=false;START_HOOK}
 void StopDialog(CUIDialogWnd*p){assert(p->shown);STOP_HOOK if(TopInputReceiver()==p){indicators=stack.back().indicators;stack.pop_back();}else{stack.erase(std::find_if(stack.begin(),stack.end(),[&](const item&i){return i.p==p;}));}p->shown=false;p->h=nullptr;}
};
struct DateString{std::string value="time";const char*c_str(){return value.c_str();}};
struct Clock{void SetText(const char*){}};
struct Logs{void PerformWork(){}};
struct LevelStub{int GetPdaTime(){return 1;}};LevelStub Level(){return {};}
namespace InventoryUtilities{enum {etpTimeToMinutes};DateString GetTimeAsString(int,int){return {};}}
int g_pdaRenderFrame=-1;struct DeviceType{int dwFrame=1;}Device;
struct Noise{void Draw(){}};
struct CUIPdaWnd:CUIDialogWnd{
 using inherited=CUIDialogWnd;bool m_op22_close_requested=false;CUIDialogWnd*m_op22_cover=nullptr;CUIDialogWnd*m_pActiveDialog=nullptr;Clock*m_clock=nullptr;Logs*pUILogsWnd=nullptr;Noise*UINoice=nullptr;int dateUpdates=0,closes=0,postStarts=0;
 void HideDialog(){++closes;GetHolder()->StopDialog(this);}void UpdateDateTime(){++dateUpdates;}void DrawUpdatedSections(){}void DrawHint(){}
 void OnMenuStarted() override {assert(GetHolder()&&GetHolder()->TopInputReceiver()==this&&!GetHolder()->indicators);++postStarts;}
 void BeforeMenuStopped()override;bool RequestLegacyClose();bool CoverLegacyOverlay(CUIDialogWnd*);void Update()override;void Draw()override;
};
'''
start_hook=start[start.index('if (pDialog->IsShown() && pDialog->GetHolder() == this && TopInputReceiver() == pDialog)'):start.rfind('}')]
base=base.replace('START_HOOK',start_hook).replace('STOP_HOOK','p->BeforeMenuStopped();').replace('pDialog->','p->').replace('== pDialog)', '== p)')
case=r'''
int main(){
 CDialogHolder h;CUIPdaWnd p;CUIDialogWnd cover,other;
 assert(!p.RequestLegacyClose()&&!p.CoverLegacyOverlay(&cover));
 h.StartDialog(&p);assert(p.postStarts==1);assert(p.RequestLegacyClose());assert(p.shown&&p.closes==0);p.Update();assert(!p.shown&&p.closes==1&&h.indicators);
 h.StartDialog(&p);h.StartDialog(&cover);assert(!p.RequestLegacyClose());assert(p.CoverLegacyOverlay(&cover));p.Draw();assert(p.draws==0);h.StopDialog(&p);assert(!cover.shown&&!p.shown&&h.indicators&&h.stack.empty());
 h.StartDialog(&p);h.StartDialog(&cover);assert(p.CoverLegacyOverlay(&cover));h.StopDialog(&cover);assert(p.shown);p.Update();assert(!p.shown&&h.indicators&&h.stack.empty());
 h.StartDialog(&p);h.StartDialog(&other);assert(!p.RequestLegacyClose()&&!p.CoverLegacyOverlay(&cover));p.Update();assert(p.shown&&other.shown);h.StopDialog(&other);assert(p.RequestLegacyClose());p.Update();assert(!p.shown&&h.stack.empty());
 h.StartDialog(&p);++Device.dwFrame;p.Draw();assert(p.draws==1);p.Draw();assert(p.draws==1);h.StopDialog(&p);
 std::puts("PASS exact native PDA methods model: post-receiver hook, deferred owned close, cover draw suppression, close owner/cover order and indicator restoration, generic top overlay stop, unrelated receiver rejection. MODEL ONLY.");
}
'''
a.output.mkdir(parents=True,exist_ok=False);(a.output/'main.cpp').write_text(base+methods+'\n'+case,encoding='utf-8');(a.output/'CMakeLists.txt').write_text('cmake_minimum_required(VERSION 3.20)\nproject(op22_pda_model LANGUAGES CXX)\nadd_executable(op22_pda_model main.cpp)\nset_property(TARGET op22_pda_model PROPERTY CXX_STANDARD 17)\n',encoding='ascii')
print('Exact native source ordering: SetMainInputReceiver and indicators precede post-start; pre-stop precedes native flag restoration.')
