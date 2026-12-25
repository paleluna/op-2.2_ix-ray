#include "stdafx.h"
#include "UIDialogHolder.h"
#include "UIDialogWnd.h"
#include "UICursor.h"
#include "../../xrEngine/IGame_Level.h"
#include "../../xrEngine/IGame_Actor.h"
#include "../../xrEngine/IGame_UICustom.h"
#include "../xrEngine/xr_level_controller.h"
#include "../xrEngine/CustomHUD.h"
#include "../xrEngine/xr_object.h"
#include "../../xrEngine/GamepadService.h"
#include "Widgets/UIStatic.h"
#include "../../xrScripts/script_engine.h"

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

dlgItem::dlgItem(CUIWindow* pWnd)
{
	wnd		= pWnd;
	enabled = true;
}

bool dlgItem::operator < (const dlgItem& itm) const
{
	return (int)enabled > (int)itm.enabled;
}

bool operator == (const dlgItem& i1, const dlgItem& i2)
{
	return (i1.wnd == i2.wnd) && (i1.enabled == i2.enabled);
}

recvItem::recvItem(CUIDialogWnd* r)
{
	m_item			= r;
	m_flags.zero	();
}
bool operator == (const recvItem& i1, const recvItem& i2)
{
	return i1.m_item == i2.m_item;
}

CDialogHolder::CDialogHolder()
{
	m_b_in_update			= false;
}

CDialogHolder::~CDialogHolder()
{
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


void CDialogHolder::DoRenderDialogs()
{
	xrCriticalSectionGuard Guard(DialogsLock);
	// Draw callbacks may add dialogs and reallocate the vector.
	const auto DialogCount = m_dialogsToRender.size();
	for (size_t Index = 0; Index < DialogCount && Index < m_dialogsToRender.size(); ++Index)
	{
		const dlgItem Item = m_dialogsToRender[Index];
		if (Item.enabled && Item.wnd != nullptr && Item.wnd->IsShown())
		{
			Item.wnd->Draw();
		}
	}
}

void  CDialogHolder::OnExternalHideIndicators()
{
	xrCriticalSectionGuard Guard(DialogsLock);
	xr_vector<recvItem>::iterator it = m_input_receivers.begin();
	xr_vector<recvItem>::iterator it_e = m_input_receivers.end();
	for(;it!=it_e;++it)
	{
		(*it).m_flags.set(recvItem::eIndicators, false);
		(*it).m_flags.set(recvItem::eCrosshair, false);
	}
}

CUIDialogWnd* CDialogHolder::TopInputReceiver()
{ 
	xrCriticalSectionGuard Guard(DialogsLock);
	if ( !m_input_receivers.empty() ) 
		return m_input_receivers.back().m_item; 
	return nullptr; 
};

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
};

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

void CDialogHolder::OnFrame()
{
	xrCriticalSectionGuard Guard(DialogsLock);
	m_b_in_update = true;
	CUIDialogWnd* wnd = TopInputReceiver();
	if ( wnd && wnd->IsEnabled() )
	{
		wnd->Update();
	}
	//else
	{
		const auto DialogCount = m_dialogsToRender.size();
		for (size_t Index = 0; Index < DialogCount && Index < m_dialogsToRender.size(); ++Index)
		{
			const dlgItem Item = m_dialogsToRender[Index];
			if (Item.enabled && Item.wnd != nullptr && Item.wnd->IsEnabled())
			{
				Item.wnd->Update();
			}
		}
	}

	m_b_in_update = false;
	if(!m_dialogsToRender_new.empty())
	{
		m_dialogsToRender.insert	(m_dialogsToRender.end(),m_dialogsToRender_new.begin(),m_dialogsToRender_new.end());
		m_dialogsToRender_new.clear	();
	}

	std::sort			(m_dialogsToRender.begin(), m_dialogsToRender.end());
	while (!m_dialogsToRender.empty() && (!m_dialogsToRender[m_dialogsToRender.size()-1].enabled)) 
		m_dialogsToRender.pop_back();
}

void CDialogHolder::CleanInternals()
{
	xrCriticalSectionGuard Guard(DialogsLock);
	while( !m_input_receivers.empty() )
		m_input_receivers.pop_back();

	m_dialogsToRender.clear	();
	m_dialogsToRender_new.clear();
	GetUICursor().Hide		();
}

bool CDialogHolder::IR_UIOnKeyboardPress(int dik)
{
	xrCriticalSectionGuard Guard(DialogsLock);
	CUIDialogWnd*	TIR = TopInputReceiver();
	if(!TIR)				return false;
	if(!TIR->IR_process())	return false;
	//mouse click
	if(dik==MOUSE_1 || dik==MOUSE_2 || dik==MOUSE_3)
	{
		Fvector2 cp = GetUICursor().GetCursorPosition();
		EUIMessages action = (dik==MOUSE_1)?WINDOW_LBUTTON_DOWN :(dik==MOUSE_2)?WINDOW_RBUTTON_DOWN:WINDOW_CBUTTON_DOWN;
		if (TIR->OnMouseAction(cp.x,cp.y, action))
            return true;
	}

	if (TIR->OnKeyboardAction(dik,	WINDOW_KEY_PRESSED))
		return true;

	if (!TIR->StopAnyMove() && g_pGameLevel)
	{
		CObject* O = g_pGameLevel->CurrentEntity();
		if (O)
		{
			IInputReceiver* IR = O->GetIIR();
			if (IR)
			{
				EGameActions action = get_binded_action(dik);
				if (action != kQUICK_USE_1 && action != kQUICK_USE_2 && action != kQUICK_USE_3 && action != kQUICK_USE_4
					&& action != kUP && action != kDOWN && action != kLEFT && action != kRIGHT && action != kUSE_MEDKIT && action != kUSE_BANDAGE)
					IR->IR_OnKeyboardPress(dik);
			}
			return false;
		}
	}
	return true;
}

bool CDialogHolder::IR_UIOnGamepadKeyPress(int id)
{
	xrCriticalSectionGuard Guard(DialogsLock);
	CUIDialogWnd*	TIR = TopInputReceiver();
	if(!TIR)				
		return false;

	if(!TIR->IR_process())	
		return false;

	if (TIR->OnGamepadKeyAction(id, WINDOW_KEY_PRESSED))
	{
		return true;
	}
	return true;
};

bool CDialogHolder::IR_UIOnGamepadUpdateStick(int id, Fvector2 value)
{
	xrCriticalSectionGuard Guard(DialogsLock);
	CUIDialogWnd*	TIR = TopInputReceiver();
	if(!TIR)				
		return false;

	if(!TIR->IR_process())	
		return false;

	if (TIR->OnGamepadStickAction(id, value, WINDOW_KEY_PRESSED))
		return true;

	if (!TIR->StopAnyMove() && g_pGameLevel)
	{
		CObject* O = g_pGameLevel->CurrentEntity();
		if (O)
		{
			IInputReceiver* IR = O->GetIIR();
			if (IR)
			{
				IR->IR_GamepadUpdateStick(id, value);
			}
			return false;
		}
	}
	return true;
};

bool CDialogHolder::IR_UIOnGamepadKeyHold(int id)
{
	xrCriticalSectionGuard Guard(DialogsLock);
	CUIDialogWnd* TIR = TopInputReceiver();
	if (!TIR)				
		return false;

	if (!TIR->IR_process())	
		return false;

	if (TIR->OnGamepadKeyHold(id))
		return true;

	// TODO: add customizable bindings for gamepad
	return true;
}

bool CDialogHolder::IR_UIOnKeyboardRelease(int dik)
{
	xrCriticalSectionGuard Guard(DialogsLock);
	CUIDialogWnd* TIR		= TopInputReceiver();
	if(!TIR)				return false;
	if(!TIR->IR_process())	return false;
	
	//mouse click
	if(dik==MOUSE_1 || dik==MOUSE_2 || dik==MOUSE_3)
	{
		Fvector2 cp = GetUICursor().GetCursorPosition();
		EUIMessages action = (dik==MOUSE_1)?WINDOW_LBUTTON_UP :(dik==MOUSE_2)?WINDOW_RBUTTON_UP:WINDOW_CBUTTON_UP;
		if (TIR->OnMouseAction(cp.x, cp.y, action))
            return true;
	}

	if (TIR->OnKeyboardAction(dik,	WINDOW_KEY_RELEASED))
		return true;

	if( !TIR->StopAnyMove() && g_pGameLevel )
	{
		CObject* O = g_pGameLevel->CurrentEntity();
		if( O )
		{
			IInputReceiver* IR = O->GetIIR();
			if (IR)
				IR->IR_OnKeyboardRelease(dik);
			return			(false);
		}
	}
	return true;
}

bool CDialogHolder::IR_UIOnKeyboardHold(int dik)
{
	xrCriticalSectionGuard Guard(DialogsLock);
	CUIDialogWnd* TIR		= TopInputReceiver();
	if(!TIR)				return false;
	if(!TIR->IR_process())	return false;

	if(TIR->OnKeyboardHold(dik)) 
		return true;

	if(!TIR->StopAnyMove() && g_pGameLevel )
	{
		CObject* O = g_pGameLevel->CurrentEntity();
		if(O)
		{
			IInputReceiver* IR = O->GetIIR();
			if(IR)
				IR->IR_OnKeyboardHold(dik);
			return		false;
		}
	}
	return true;
}

bool CDialogHolder::IR_UIOnMouseWheel (int direction)
{
	xrCriticalSectionGuard Guard(DialogsLock);
	CUIDialogWnd* TIR		= TopInputReceiver();
	if(!TIR)				return false;
	if(!TIR->IR_process())	return false;

	Fvector2 pos			= GetUICursor().GetCursorPosition();

	TIR->OnMouseAction		(pos.x,pos.y,(direction>0)?WINDOW_MOUSE_WHEEL_UP:WINDOW_MOUSE_WHEEL_DOWN);
	return					true;
}

bool CDialogHolder::IR_UIOnMouseMove(int dx, int dy)
{
	xrCriticalSectionGuard Guard(DialogsLock);
	CUIDialogWnd* TIR		= TopInputReceiver();
	if(!TIR)				return false;
	if(!TIR->IR_process())	return false;
	if (GetUICursor().IsVisible() || TIR->ForceCursorInput())
	{ 
		GetUICursor().UpdateCursorPosition(dx, dy);
		Fvector2 cPos			= GetUICursor().GetCursorPosition();
		TIR->OnMouseAction		(cPos.x, cPos.y , WINDOW_MOUSE_MOVE);
	}else 
	if(!TIR->StopAnyMove() && g_pGameLevel )
	{
		CObject* O				= g_pGameLevel->CurrentEntity();
		if(O)
		{
			IInputReceiver* IR = O->GetIIR();
			if (IR)
				IR->IR_OnMouseMove	(dx,dy);
			return			false;
		}
	};
	return true;
}

bool CDialogHolder::IR_UIOnGyroscopeMove(Fvector3 value)
{
	xrCriticalSectionGuard Guard(DialogsLock);
	CUIDialogWnd* TIR = TopInputReceiver();
	if (!TIR)
	{
		return false;
	}
	if (!TIR->IR_process())
	{
		return false;
	}

	if (TIR->OnGyroscopeAction(value))
	{
		return true;
	}

	if (!TIR->StopAnyMove() && g_pGameLevel)
	{
		CObject* O = g_pGameLevel->CurrentEntity();
		if (O)
		{
			IInputReceiver* IR = O->GetIIR();
			if (IR)
			{
				IR->IR_OnGyroscopeMove(value);
			}
			return false;
		}
	};
	return true;
}

bool CDialogHolder::IR_UIOnTouchpadMove(Fvector2 value)
{
	xrCriticalSectionGuard Guard(DialogsLock);
	CUIDialogWnd* TIR = TopInputReceiver();
	if (!TIR)
	{
		return false;
	}
	if (!TIR->IR_process())
	{
		return false;
	}

	if (TIR->OnTouchpadAction(value))
	{
		return true;
	}

	if (!TIR->StopAnyMove() && g_pGameLevel)
	{
		CObject* O = g_pGameLevel->CurrentEntity();
		if (O)
		{
			IInputReceiver* IR = O->GetIIR();
			if (IR)
			{
				IR->IR_OnTouchpadMove(value);
			}
			return false;
		}
	};
	return true;
}
