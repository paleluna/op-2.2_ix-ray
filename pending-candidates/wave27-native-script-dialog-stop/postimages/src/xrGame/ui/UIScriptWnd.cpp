#include "StdAfx.h"
#include "pch_script.h"
#include "UIScriptWnd.h"
#include "object_broker.h"
#include "../callback_info.h"


CUIDialogWndEx::CUIDialogWndEx()
{}

CUIDialogWndEx::~CUIDialogWndEx()
{
	delete_data(m_callbacks);
}

void CUIDialogWndEx::Register			(CUIWindow* pChild)
{
	pChild->SetMessageTarget(this);
}

void CUIDialogWndEx::Register(CUIWindow* pChild, const char* name)
{
	pChild->SetWindowName(name);
	pChild->SetMessageTarget(this);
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

bool CUIDialogWndEx::Load(const char* xml_name)
{
	return true;
}

SCallbackInfo*	CUIDialogWndEx::NewCallback ()
{
	m_callbacks.push_back( new SCallbackInfo() );
	return m_callbacks.back();
}

void CUIDialogWndEx::AddCallback (const char* control_id, s16 evt, const luabind::functor<void> &functor, const luabind::object &object)
{
	SCallbackInfo* c	= NewCallback ();
	c->m_callback.set	(functor,object);
	c->m_control_name	= control_id;
	c->m_event			= evt;
}



bool CUIDialogWndEx::OnKeyboardAction(int dik, EUIMessages keyboard_action)
{
	return inherited::OnKeyboardAction(dik,keyboard_action);
}
void CUIDialogWndEx::Update()
{
	inherited::Update();
}
