
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstring>
#include <functional>
#include <iostream>
#include <new>
#include <set>
#include <string>
#include <vector>
#include <utility>
#include "postimages/src/xrUI/Widgets/UIMessages.h"
#define R_ASSERT assert
#define VERIFY assert
using u32=unsigned;using s16=short;
template<class T> using xr_vector=std::vector<T>;
struct xrCriticalSection{};struct xrCriticalSectionGuard{xrCriticalSectionGuard(xrCriticalSection&){}};
struct Flags { unsigned flags=0;void zero(){flags=0;}bool test(int b){return flags&b;}void set(int b,bool v){if(v)flags|=b;else flags&=~b;} };
constexpr int HUD_CROSSHAIR_RT=1;Flags psHUD_Flags;
struct Custom {bool shown=true;bool GameIndicatorsShown(){return shown;}void ShowGameIndicators(bool b){shown=b;} } custom;
auto* g_pGameCustom=&custom;
struct Fvector2 {Fvector2 set(float,float){return *this;}};
struct Text{void SetText(const char*){}} text;
struct Cursor{Text* m_static_text=&text;bool shown=false;void Show(){shown=true;}void Hide(){shown=false;}void SetUICursorPosition(Fvector2){}} cursor;
Cursor& GetUICursor(){return cursor;}
void* g_pGameLevel=nullptr;enum{kWPN_ZOOM,kWPN_FIRE};int get_action_dik(int x){return x;}
struct Actor {void StopAnyMove(){}void IR_OnKeyboardRelease(int){}};Actor* GActorInterface=nullptr;
struct ScriptEngine {void* lua(){return nullptr;}void print_stack(){}};ScriptEngine* g_pScriptEngine=nullptr;void Msg(const char*){}
u32 psCurrentVidMode[2]={1920,1080};enum class ECoreParams {autotest};
struct {struct{bool test(ECoreParams){return true;}} ParamsData;}Core;
struct {void* Window=nullptr;}g_AppInfo;
void SDL_WarpMouseInWindow(void*,int,int){}
struct Settings {bool section=true,line=true;std::string value="true";bool section_exist(const char*){return section;}bool line_exist(const char*,const char*){return line;}const char* r_string(const char*,const char*){return value.empty()?nullptr:value.c_str();}} settings;
Settings* pSettings=&settings;
int xr_strcmp(const char* a,const char* b){return std::strcmp(a,b);}
class CDialogHolder;
struct CUIWindow {
 static std::set<const CUIWindow*> live;bool shown=false,enabled=false;std::string name="window";int plainMessages=0;
 CUIWindow(){live.insert(this);}virtual ~CUIWindow(){live.erase(this);}
 static bool IsAliveWindow(const CUIWindow* w){return live.contains(w);}
 virtual void Show(bool v){assert(IsAliveWindow(this));shown=v;enabled=v;}
 void Enable(bool v){assert(IsAliveWindow(this));enabled=v;}
 bool IsShown(){assert(IsAliveWindow(this));return shown;}
 const std::string& WindowName(){return name;}
 virtual void SendMessage(CUIWindow*,s16,void*){++plainMessages;}
};
std::set<const CUIWindow*> CUIWindow::live;
struct CUIDialogWnd: CUIWindow {
 CDialogHolder* holder=nullptr;int menuStarts=0,baseStops=0;bool cursor=true;
 ~CUIDialogWnd() override;
 CDialogHolder* GetHolder(){assert(IsAliveWindow(this));return holder;}
 void SetHolder(CDialogHolder* h){assert(IsAliveWindow(this));holder=h;}
 bool NeedCursor(){return cursor;}bool StopAnyMove(){return true;}bool NeedCenterCursor(){return true;}
 virtual void OnMenuStarted(){++menuStarts;}virtual void BeforeMenuStopped(){++baseStops;}
};
struct dlgItem{CUIWindow* wnd;bool enabled=true;dlgItem(CUIWindow* w):wnd(w){}bool operator==(const dlgItem& b)const{return wnd==b.wnd&&enabled==b.enabled;}};
struct recvItem{enum{eCrosshair=1,eIndicators=2};CUIDialogWnd* m_item;Flags m_flags;recvItem(CUIDialogWnd* r):m_item(r){}};
class CDialogHolder {
public:
 xr_vector<recvItem> m_input_receivers;xr_vector<dlgItem> m_dialogsToRender,m_dialogsToRender_new;bool m_b_in_update=false;xrCriticalSection DialogsLock;
 static void NotifyDialogDestroyed(const CUIDialogWnd*);
 bool IsStoppingMenu(const CUIDialogWnd*)const;
 void StartMenu(CUIDialogWnd*,bool);void StopMenu(CUIDialogWnd*);void StartStopMenu(CUIDialogWnd*,bool);
 void AddDialogToRender(CUIWindow*);void RemoveDialogToRender(CUIWindow*);CUIDialogWnd* TopInputReceiver();
 void SetMainInputReceiver(CUIDialogWnd*,bool);void StartDialog(CUIDialogWnd*,bool);void StopDialog(CUIDialogWnd*);
 bool UseIndicators(){return true;}
 bool HasRender(CUIWindow* w){for(auto* v:{&m_dialogsToRender,&m_dialogsToRender_new})for(auto& it:*v)if(it.wnd==w&&it.enabled)return true;return false;}
};
CUIDialogWnd::~CUIDialogWnd(){CDialogHolder::NotifyDialogDestroyed(this);}
struct SCallbackInfo {std::function<void()> m_callback;std::string m_control_name; s16 m_event;};
struct event_comparer {CUIWindow* w;s16 e;event_comparer(CUIWindow* w,s16 e):w(w),e(e){} bool operator()(SCallbackInfo* c){return c->m_event==e&&c->m_control_name==w->WindowName();}};
class CUIDialogWndEx:public CUIDialogWnd {
public:
 using inherited=CUIDialogWnd;using CALLBACK_IT=std::vector<SCallbackInfo*>::iterator;std::vector<SCallbackInfo*> m_callbacks;
 ~CUIDialogWndEx()override{for(auto* c:m_callbacks)delete c;}
 void Add(std::string n,s16 evt,std::function<void()> f){m_callbacks.push_back(new SCallbackInfo{std::move(f),std::move(n),evt});}
 void SendMessage(CUIWindow*,s16,void*)override;
 void BeforeMenuStopped()override;
};

namespace
{
// Only the opt-in holder stop creates a scope. A linked thread-local stack
// permits closing distinct covering dialogs, but suppresses same receiver
// recursion. No holder/window object layout changes are needed.
struct ClosingDialogScope;
thread_local ClosingDialogScope* ClosingDialogs = nullptr;

struct ClosingDialogScope
{
    const CDialogHolder* Holder;
    CUIDialogWnd* Dialog;
    const CUIWindow* Window;
    ClosingDialogScope* Previous;
    const bool Armed;
    bool Destroyed = false;

    ClosingDialogScope(const CDialogHolder* holder, CUIDialogWnd* dialog, bool armed)
        : Holder(holder), Dialog(dialog), Window(dialog), Previous(ClosingDialogs), Armed(armed)
    {
        if (Armed)
            ClosingDialogs = this;
    }
    ~ClosingDialogScope()
    {
        if (Armed)
            ClosingDialogs = Previous;
    }
    bool Alive() const
    {
        return !Armed || (!Destroyed && CUIWindow::IsAliveWindow(Window));
    }
};

ClosingDialogScope* FindClosingDialog(const CUIDialogWnd* dialog)
{
    for (auto* entry = ClosingDialogs; entry; entry = entry->Previous)
        if (entry->Dialog == dialog)
            return entry;
    return nullptr;
}

ClosingDialogScope* FindClosingWindow(const CUIWindow* window)
{
    for (auto* entry = ClosingDialogs; entry; entry = entry->Previous)
        if (entry->Window == window)
            return entry;
    return nullptr;
}
}

bool CDialogHolder::IsStoppingMenu(const CUIDialogWnd* dialog) const
{
    const auto* entry = FindClosingDialog(dialog);
    return entry && entry->Holder == this && entry->Alive();
}

void CDialogHolder::NotifyDialogDestroyed(const CUIDialogWnd* dialog)
{
    // The existing live-window registry catches a deleted pointer; this
    // additionally distinguishes a new object allocated at the same address.
    if (auto* entry = FindClosingDialog(dialog))
        entry->Destroyed = true;
}


bool LegacyScriptDialogStopEnabled()
{
	if (!pSettings || !pSettings->section_exist("op22_compatibility") ||
		!pSettings->line_exist("op22_compatibility", "legacy_script_dialog_stop"))
		return false;
	const char* gate = pSettings->r_string("op22_compatibility", "legacy_script_dialog_stop");
	return gate && xr_strcmp(gate, "true") == 0;
}
void CDialogHolder::StartMenu(CUIDialogWnd* pDialog, bool bDoHideIndicators)
{
	xrCriticalSectionGuard Guard(DialogsLock);
	if (FindClosingDialog(pDialog))
		return;
	R_ASSERT						( !pDialog->IsShown() );

	// Show(true) may close the dialog right away (e.g. talk window without a partner), so it needs a holder
	pDialog->SetHolder				(this);
	AddDialogToRender				(pDialog);
	if (!pDialog->IsShown() || pDialog->GetHolder() != this)
	{
		return;
	}

	SetMainInputReceiver			(pDialog, false);

	if(UseIndicators())
	{
		bool b = !!psHUD_Flags.test(HUD_CROSSHAIR_RT);
		m_input_receivers.back().m_flags.set(recvItem::eCrosshair, b);

		b = g_pGameCustom->GameIndicatorsShown();
		m_input_receivers.back().m_flags.set(recvItem::eIndicators, b);
		
		if(bDoHideIndicators){
			psHUD_Flags.set				(HUD_CROSSHAIR_RT, false);
			g_pGameCustom->ShowGameIndicators(false);
		}
	}

	if( pDialog->NeedCursor() )
		GetUICursor().Show();

	if (g_pGameLevel && GActorInterface)
	{	
		if (pDialog->StopAnyMove())
		{
			GActorInterface->StopAnyMove();
		}

		GActorInterface->IR_OnKeyboardRelease(get_action_dik(kWPN_ZOOM));
		GActorInterface->IR_OnKeyboardRelease(get_action_dik(kWPN_FIRE));
	}

	// Call last: a legacy PDA callback can open another dialog or close itself.
	// The existing early Show and talk-dialog short-close handling stay unchanged.
	if (pDialog->IsShown() && pDialog->GetHolder() == this && TopInputReceiver() == pDialog)
		pDialog->OnMenuStarted();
}
void CDialogHolder::StartStopMenu(CUIDialogWnd* pDialog, bool bDoHideIndicators)
{
	// Original OP intentionally accepts nil (traceback then no-op).
	if (!pDialog)
	{
		Msg("~ [OP22 UI] CDialogHolder::start_stop_menu received nil dialog; no-op");
		if (g_pScriptEngine && g_pScriptEngine->lua())
			g_pScriptEngine->print_stack();
		return;
	}
	xrCriticalSectionGuard Guard(DialogsLock);
	if (FindClosingDialog(pDialog))
		return;
	if (pDialog->IsShown())
		StopMenu(pDialog);
	else
	{
		if (pDialog && pDialog->NeedCenterCursor())
		{
			GetUICursor().SetUICursorPosition(Fvector2().set(512.0f, 384.0f));
		}
		StartMenu(pDialog, bDoHideIndicators);
	}

}
void CDialogHolder::StopMenu(CUIDialogWnd* pDialog)
{
	xrCriticalSectionGuard Guard(DialogsLock);
	if (FindClosingDialog(pDialog))
		return;
	const bool legacyStop = LegacyScriptDialogStopEnabled();
	if (legacyStop && !CUIWindow::IsAliveWindow(pDialog))
		return;
	R_ASSERT( pDialog->IsShown() );
	ClosingDialogScope closing(this, pDialog, legacyStop && pDialog->GetHolder() == this);
	// Exact owner may close its covering child first; preserves the existing
	// indicator stack and leaves unrelated dialogs untouched.
	pDialog->BeforeMenuStopped();

	if( TopInputReceiver()==pDialog )
	{
		if(UseIndicators())
		{
			bool b					= !!m_input_receivers.back().m_flags.test(recvItem::eCrosshair);
			psHUD_Flags.set			(HUD_CROSSHAIR_RT, b);
			b						= !!m_input_receivers.back().m_flags.test(recvItem::eIndicators);
			g_pGameCustom->ShowGameIndicators(b);
		}
		
		SetMainInputReceiver	(nullptr, false);
	}else
		SetMainInputReceiver	(pDialog, true);

	// The native callback may have destroyed its dialog. Pointer-only
	// receiver cleanup above remains valid; never call a dead/reused window.
	if (closing.Alive())
	{
		RemoveDialogToRender(pDialog);
		if (closing.Alive())
			pDialog->SetHolder(nullptr);
	}
	else
	{
		for (auto* Dialogs : {&m_dialogsToRender, &m_dialogsToRender_new})
			for (auto& Item : *Dialogs)
				if (Item.wnd == pDialog)
				{
					Item.enabled = false;
					Item.wnd = nullptr;
				}
	}

	GetUICursor().m_static_text->SetText("");
	if(!TopInputReceiver() || !TopInputReceiver()->NeedCursor() )
		GetUICursor().Hide();
}
void CDialogHolder::AddDialogToRender(CUIWindow* pDialog)
{
	xrCriticalSectionGuard Guard(DialogsLock);
	if (FindClosingWindow(pDialog))
		return;
	dlgItem itm		(pDialog);
	itm.enabled		= true;

	bool bAdd		= (m_dialogsToRender_new.end() == std::find(m_dialogsToRender_new.begin(),m_dialogsToRender_new.end(),itm));
	if(!bAdd)		return;
	
	bAdd			= (m_dialogsToRender.end() == std::find(m_dialogsToRender.begin(),m_dialogsToRender.end(),itm));
	if(!bAdd)		return;

	if(m_b_in_update)
		m_dialogsToRender_new.push_back(itm);
	else
		m_dialogsToRender.push_back(itm);

	pDialog->Show(true);
}
void CDialogHolder::RemoveDialogToRender(CUIWindow* pDialog)
{
	xrCriticalSectionGuard Guard(DialogsLock);
	bool WasRemoved = false;
	for (auto* Dialogs : {&m_dialogsToRender, &m_dialogsToRender_new})
	{
		for (auto& Item : *Dialogs)
		{
			if (Item.wnd == pDialog && Item.enabled)
			{
				Item.enabled = false;
				Item.wnd = nullptr;
				WasRemoved = true;
			}
		}
	}
	const auto* closing = FindClosingWindow(pDialog);
	if (WasRemoved && (!closing || closing->Alive()))
	{
		pDialog->Show(false);
		if (!closing || closing->Alive())
			pDialog->Enable(false);
	}
}
CUIDialogWnd* CDialogHolder::TopInputReceiver()
{ 
	xrCriticalSectionGuard Guard(DialogsLock);
	if ( !m_input_receivers.empty() ) 
		return m_input_receivers.back().m_item; 
	return nullptr; 
}
void CDialogHolder::SetMainInputReceiver	(CUIDialogWnd* ir, bool _find_remove)	
{ 
	xrCriticalSectionGuard Guard(DialogsLock);
	if (ir && !_find_remove && FindClosingDialog(ir))
		return;
	if( TopInputReceiver() == ir ) return;

	if(!ir || _find_remove){
		if(m_input_receivers.empty())	return;

		if(!ir)
			m_input_receivers.pop_back();
		else{
			VERIFY(ir && _find_remove);

			u32 cnt = (u32)m_input_receivers.size();
			for(;cnt>0;--cnt)
				if( m_input_receivers[cnt-1].m_item == ir ){
					m_input_receivers[cnt].m_flags.set(recvItem::eCrosshair, m_input_receivers[cnt-1].m_flags.test(recvItem::eCrosshair) );
					m_input_receivers[cnt].m_flags.set(recvItem::eIndicators, m_input_receivers[cnt-1].m_flags.test(recvItem::eIndicators) );
					xr_vector<recvItem>::iterator it = m_input_receivers.begin();
					std::advance			(it,cnt-1);
					m_input_receivers.erase	(it);
					break;
				}
			
		}

	}else{
		m_input_receivers.push_back(recvItem(ir));
	}
}
void CDialogHolder::StartDialog(CUIDialogWnd* pDialog, bool bDoHideIndicators)
{
	if (FindClosingDialog(pDialog))
		return;
	u32 screenWidth = psCurrentVidMode[0];
	u32 screenHeight = psCurrentVidMode[1];

	if (pDialog && pDialog->NeedCenterCursor())
	{
		GetUICursor().SetUICursorPosition	(Fvector2().set(512.0f,384.0f));
		if (!Core.ParamsData.test(ECoreParams::autotest))
		{
			SDL_WarpMouseInWindow(g_AppInfo.Window, screenWidth / 2, screenHeight / 2);
		}
	}
	StartMenu(pDialog, bDoHideIndicators);
}
void CDialogHolder::StopDialog(CUIDialogWnd* pDialog)
{
	StopMenu(pDialog);
}
void CUIDialogWndEx::SendMessage(CUIWindow* pWnd, s16 msg, void* pData)
{
	event_comparer ec(pWnd,msg);

	CALLBACK_IT it = std::find_if(m_callbacks.begin(),m_callbacks.end(),ec);
	const bool legacyStop = msg == WINDOW_STOP_DIALOG && pWnd == this && LegacyScriptDialogStopEnabled();
	if(it==m_callbacks.end())
	{
		if (!legacyStop)
			return inherited::SendMessage(pWnd, msg, pData);
		return;
	}

	if (legacyStop)
	{
		// A STOP callback may release its own dialog/callback storage. Keep
		// the bound functor and object alive locally; dispatch exactly once.
		auto callback = (*it)->m_callback;
		callback();
		return;
	}
	((*it)->m_callback)();

//	if ( (*it)->m_cpp_callback )	
//		(*it)->m_cpp_callback(pData);
}
void CUIDialogWndEx::BeforeMenuStopped()
{
	inherited::BeforeMenuStopped();
	if (LegacyScriptDialogStopEnabled() && IsShown() && GetHolder() &&
		GetHolder()->IsStoppingMenu(this))
	{
		// Original OP sends the actual dialog as sender before holder removal.
		SendMessage(this, WINDOW_STOP_DIALOG, nullptr);
	}
}

void reset(){pSettings=&settings;settings.section=true;settings.line=true;settings.value="true";custom.shown=true;psHUD_Flags.set(HUD_CROSSHAIR_RT,true);cursor.Hide();assert(ClosingDialogs==nullptr);}
int main()
{
 // Actual gate and unchanged numeric namespace.
 reset();assert(LegacyScriptDialogStopEnabled());settings.value="false";assert(!LegacyScriptDialogStopEnabled());settings.value="";assert(!LegacyScriptDialogStopEnabled());settings.value="TRUE";assert(!LegacyScriptDialogStopEnabled());settings.value="true";settings.line=false;assert(!LegacyScriptDialogStopEnabled());settings.line=true;settings.section=false;assert(!LegacyScriptDialogStopEnabled());pSettings=nullptr;assert(!LegacyScriptDialogStopEnabled());reset();
 {CDialogHolder h;CUIDialogWndEx d;int calls=0;d.Add("window",WINDOW_STOP_DIALOG,[&]{++calls;assert(d.IsShown()&&d.GetHolder()==&h&&h.TopInputReceiver()==&d);assert(!custom.shown&&!psHUD_Flags.test(HUD_CROSSHAIR_RT));assert(h.IsStoppingMenu(&d));});h.StartDialog(&d,true);h.StopDialog(&d);assert(calls==1&&d.baseStops==1&&d.menuStarts==1&&!d.shown&&!d.enabled&&d.holder==nullptr&&h.TopInputReceiver()==nullptr&&!h.HasRender(&d)&&custom.shown&&psHUD_Flags.test(HUD_CROSSHAIR_RT));}
 reset();
 {settings.line=false;CDialogHolder h;CUIDialogWndEx d;int calls=0;d.Add("window",WINDOW_STOP_DIALOG,[&]{++calls;});h.StartDialog(&d,true);h.StopDialog(&d);assert(!calls&&d.baseStops==1&&!d.shown&&custom.shown&&h.TopInputReceiver()==nullptr);}
 reset();
 {CDialogHolder h;CUIDialogWndEx d;int correct=0,other=0;d.Add("wrong",WINDOW_STOP_DIALOG,[&]{++other;});d.Add("window",MAP_SELECT_SPOT,[&]{++other;});d.Add("window",WINDOW_STOP_DIALOG,[&]{++correct;});d.Add("window",WINDOW_STOP_DIALOG,[&]{++other;});h.StartDialog(&d,true);d.SendMessage(&d,MAP_SELECT_SPOT,nullptr);assert(other==1);h.StopDialog(&d);assert(correct==1&&other==1);}
 reset();
 {CDialogHolder h;CUIDialogWndEx d;d.Add("wrong",WINDOW_STOP_DIALOG,[]{assert(false);});h.StartDialog(&d,false);h.StopDialog(&d);assert(d.plainMessages==0);d.SendMessage(&d,MAP_HIDE_HINT,nullptr);assert(d.plainMessages==1);}
 reset();
 {CDialogHolder h;CUIDialogWndEx d;int calls=0;d.Add("window",WINDOW_STOP_DIALOG,[&]{++calls;h.StartStopMenu(&d,true);h.StopDialog(&d);h.StartDialog(&d,true);h.AddDialogToRender(&d);h.SetMainInputReceiver(&d,false);assert(h.TopInputReceiver()==&d);});h.StartDialog(&d,true);h.StopDialog(&d);assert(calls==1&&d.baseStops==1&&!d.shown&&!h.HasRender(&d));}
 reset();
 {CDialogHolder h;CUIDialogWndEx outer,cover;int first=0,second=0;outer.Add("window",WINDOW_STOP_DIALOG,[&]{++first;assert(h.TopInputReceiver()==&cover);h.StopDialog(&cover);assert(h.TopInputReceiver()==&outer);});cover.Add("window",WINDOW_STOP_DIALOG,[&]{++second;h.StopDialog(&outer);assert(h.TopInputReceiver()==&cover);});h.StartDialog(&outer,true);h.StartDialog(&cover,true);h.StopDialog(&outer);assert(first==1&&second==1&&!outer.shown&&!cover.shown&&!h.TopInputReceiver()&&custom.shown);}
 reset();
 {CDialogHolder h;CUIDialogWndEx outer,cover;int count=0;outer.Add("window",WINDOW_STOP_DIALOG,[&]{++count;});h.StartDialog(&outer,true);h.StartDialog(&cover,true);h.StopDialog(&outer);assert(count==1&&h.TopInputReceiver()==&cover&&cover.shown&&!outer.shown&&!custom.shown);h.StopDialog(&cover);assert(!h.TopInputReceiver()&&custom.shown);}
 reset();
 {CDialogHolder h;CUIDialogWndEx* d=new CUIDialogWndEx;auto* old=d;int count=0;d->Add("window",WINDOW_STOP_DIALOG,[&]{++count;delete d;d=nullptr;});h.StartDialog(d,true);h.StopDialog(d);assert(!d&&count==1&&!CUIWindow::IsAliveWindow(old)&&!h.TopInputReceiver()&&!h.HasRender(old)&&custom.shown);}
 reset();
 {CDialogHolder h;alignas(CUIDialogWndEx) std::byte memory[sizeof(CUIDialogWndEx)];auto* d=new(memory) CUIDialogWndEx;CUIDialogWndEx* replacement=nullptr;int count=0;d->Add("window",WINDOW_STOP_DIALOG,[&]{++count;d->~CUIDialogWndEx();replacement=new(memory) CUIDialogWndEx;assert(replacement==d);assert(CUIWindow::IsAliveWindow(replacement));assert(!h.IsStoppingMenu(replacement));h.StartDialog(replacement,true);h.AddDialogToRender(replacement);h.SetMainInputReceiver(replacement,false);});h.StartDialog(d,true);h.StopDialog(d);assert(count==1&&replacement&&!replacement->shown&&!replacement->enabled&&!replacement->holder&&!h.TopInputReceiver()&&!h.HasRender(replacement));replacement->~CUIDialogWndEx();}
 reset();
 {CDialogHolder h;CUIDialogWndEx d,child;int count=0;d.Add("window",WINDOW_STOP_DIALOG,[&]{++count;h.StartDialog(&child,true);});h.StartDialog(&d,true);h.StopDialog(&d);assert(count==1&&!d.shown&&h.TopInputReceiver()==&child&&child.shown&&!custom.shown);h.StopDialog(&child);assert(!h.TopInputReceiver()&&custom.shown);}
 reset();
 {CDialogHolder h;CUIDialogWnd plain;h.StartDialog(&plain,true);h.StopDialog(&plain);assert(plain.baseStops==1&&plain.menuStarts==1&&!plain.shown&&custom.shown);}
 reset();
 {CDialogHolder h;CUIDialogWndEx d;int count=0;h.m_b_in_update=true;d.Add("window",WINDOW_STOP_DIALOG,[&]{++count;});h.StartDialog(&d,true);h.StopDialog(&d);assert(count==1&&!h.HasRender(&d)&&!h.TopInputReceiver());}
 reset();
 std::cout<<"NATIVE EXTRACTED MODEL PASS: gate absent/blank-null/off/true, numeric IDs, original ordering, match once, unmatched/map messages, same recursion, distinct nested/covered/open child, deletion, same-address reuse, plain hooks, pending render."<<std::endl;
}
