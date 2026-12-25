// File:		UIMessagesWindow.h
// Description:	Window with MP chat and Game Log ( with PDA messages in single and Kill Messages in MP)
// Created:		22.04.2005
// Author:		Serge Vynnychenko
// Mail:		narrator@gsc-game.kiev.ua
//
// Copyright 2005 GSC Game World

#include "StdAfx.h"
#include "../../xrEngine/string_table.h"
#include "../Level.h"
#include "UIMessagesWindow.h"
#include "UIGameLog.h"
#include "UIChatWnd.h"
#include "../../xrUI/xrUIXmlParser.h"
#include "../../xrUI/UIXmlInit.h"
#include "../../xrUI/Op22UIProfiles.h"
#include <cctype>
#include "UIInventoryUtilities.h"
#include "../game_news.h"
#include "UIPdaMsgListItem.h"

// OP22 TEST-ONLY Full33 cold messages readback. Do not ship this isolated diagnostic.
namespace
{
xr_string Op22MessagesProbeNormalize(const char* raw)
{
    xr_string result = raw ? raw : "";
    for (char& ch : result)
        ch = ch == '\\' ? '/' : static_cast<char>(std::tolower(static_cast<unsigned char>(ch)));
    while (result.size() > 2 && result.compare(0, 2, "./") == 0) result.erase(0, 2);
    while (!result.empty() && result.back() == '/') result.pop_back();
    return result;
}
bool Op22MessagesProbeAliases(const xr_string& root, const xr_string& app,
    const xr_string& saves, const xr_string& screenshots, const xr_string& scripts, const xr_string& config)
{
    const auto exact = [&](const xr_string& actual,const xr_string& expected)
    {
        return actual == expected || (!root.empty() && actual == root + "/" + expected);
    };
    const auto caseMatch = [&](const char* suffix)
    {
        const xr_string prefix = xr_string("_appdata_ixray_wave29_uiprofile_") + suffix;
        return exact(app,prefix) && exact(saves,prefix + "/savedgames") &&
            exact(screenshots,prefix + "/screenshots") &&
            exact(scripts,xr_string("_op22_wave29_uiprofile_scripts_") + suffix) &&
            exact(config,xr_string("_op22_wave29_uiprofile_configs_") + suffix);
    };
    return caseMatch("f3308v3msg01") || caseMatch("f3315v3msg01");
}
bool Op22MessagesProbeGate()
{
    if (!pSettings || !LegacyUIFullRosterEnabled() ||
        !pSettings->line_exist("op22_compatibility","legacy_ui_profile_messages_probe")) return false;
    const char* gate = pSettings->r_string("op22_compatibility","legacy_ui_profile_messages_probe");
    if (!gate || xr_strcmp(gate,"true") != 0) return false;
    const char* paths[] = {"$fs_root$","$app_data_root$","$game_saves$","$screenshots$","$game_scripts$","$game_config$"};
    xr_string actual[6];
    for (unsigned i=0;i<6;++i)
    {
        if (!FS.path_exist(paths[i])) return false;
        string_path real;
        FS.update_path(real,paths[i],"");
        actual[i]=Op22MessagesProbeNormalize(real);
    }
    return Op22MessagesProbeAliases(actual[0],actual[1],actual[2],actual[3],actual[4],actual[5]);
}
void Op22MessagesProbeReadback(CUIWindow* owner, CUIGameLog* log, const CUIXml& xml)
{
    // This is reached only from the original SP InitScrollView call, after actual initialization.
    if (!Op22MessagesProbeGate() || !owner || !log) return;
    static unsigned count=0;
    if (count>=4) return;
    ++count;
    const auto* profile=Op22HudProfiles().Applied();
    const Frect local=log->GetWndRect();
    Frect absolute;
    log->GetAbsoluteRect(absolute);
    Msg("~ OP22_FULL33_MESSAGES_NATIVE_COLD_INIT seq=%u frame=%u hud=%s xml=%s parent=%d shown=%d pad=%d local=%.3f,%.3f,%.3f,%.3f absolute=%.3f,%.3f,%.3f,%.3f",
        count,Device.dwFrame,profile ? profile->GetName() : "<none>",xml.m_xml_file_name,
        log->GetParent()==owner,log->IsShown(),log->HasPad(),
        local.x1,local.y1,local.x2,local.y2,absolute.x1,absolute.y1,absolute.x2,absolute.y2);
}
}

CUIMessagesWindow::CUIMessagesWindow()
:m_pChatLog(nullptr),m_pChatWnd(nullptr),m_pGameLog(nullptr)
{
	Init(0, 0, UI_BASE_WIDTH, UI_BASE_HEIGHT);
}

CUIMessagesWindow::~CUIMessagesWindow()
{}

void CUIMessagesWindow::AddLogMessage(KillMessageStruct& msg)
{
	m_pGameLog->AddLogMessage(msg);
}

void CUIMessagesWindow::AddLogMessage(const shared_str& msg)
{
	m_pGameLog->AddLogMessage(*msg);
}

void CUIMessagesWindow::PendingMode(bool const is_pending_mode)
{
	if (is_pending_mode)
	{
		if (m_in_pending_mode)
			return;
		
		m_pChatWnd->PendingMode	(is_pending_mode);
		m_pChatLog->SetWndRect	(m_pending_chat_log_rect);
		m_in_pending_mode		= true;
		return;
	}
	if (!m_in_pending_mode)
		return;
	
	m_pChatWnd->PendingMode		(is_pending_mode);
	m_pChatLog->SetWndRect		(m_inprogress_chat_log_rect);
	m_in_pending_mode			= false;
}

#define CHAT_LOG_LIST_PENDING "chat_log_list_pending"
void CUIMessagesWindow::Init(float x, float y, float width, float height)
{

	CUIXml									xml;
	xml.Load								(CONFIG_PATH, UI_PATH, "messages_window.xml");
	m_pGameLog								= new CUIGameLog();
	m_pGameLog->SetAutoDelete				(true);
	m_pGameLog->Show						(true);
	AttachChild								(m_pGameLog);
	if ( IsGameTypeSingle() )
	{
		CUIXmlInit::InitScrollView			(xml, "sp_log_list", 0, m_pGameLog);
        Op22MessagesProbeReadback(this,m_pGameLog,xml);
	}
	else
	{
		u32									color;
		CGameFont*							pFont;

		m_pChatLog							= new CUIGameLog(); 
		m_pChatLog->SetAutoDelete			(true);
		m_pChatLog->Show					(true);
		AttachChild							(m_pChatLog);
		m_pChatWnd							= new CUIChatWnd(); 
		m_pChatWnd->SetAutoDelete			(true);
		AttachChild							(m_pChatWnd);

		CUIXmlInit::InitScrollView			(xml, "mp_log_list", 0, m_pGameLog);
		CUIXmlInit::InitFont				(xml, "mp_log_list:font", 0, color, pFont);
		m_pGameLog->SetTextAtrib			(pFont, color);

		CUIXmlInit::InitScrollView			(xml, "chat_log_list", 0, m_pChatLog);
		m_inprogress_chat_log_rect			= m_pChatLog->GetWndRect();

		m_in_pending_mode					= false;
		
		XML_NODE* pending_chat_list			= xml.NavigateToNode(CHAT_LOG_LIST_PENDING);

		if (pending_chat_list)
		{
			m_pending_chat_log_rect.x1		= xml.ReadAttribFlt(CHAT_LOG_LIST_PENDING, 0, "x");
			m_pending_chat_log_rect.y1		= xml.ReadAttribFlt(CHAT_LOG_LIST_PENDING, 0, "y");
			m_pending_chat_log_rect.x2		= xml.ReadAttribFlt(CHAT_LOG_LIST_PENDING, 0, "width");
			m_pending_chat_log_rect.y2		= xml.ReadAttribFlt(CHAT_LOG_LIST_PENDING, 0, "height");
			m_pending_chat_log_rect.rb.add	(m_pending_chat_log_rect.lt);

		}else
			m_pending_chat_log_rect			= m_inprogress_chat_log_rect;
		
		CUIXmlInit::InitFont				(xml, "chat_log_list:font", 0, color, pFont);
		m_pChatLog->SetTextAtrib			(pFont, color);
		
		m_pChatWnd->Init					(xml);
	}	

}

void CUIMessagesWindow::AddIconedPdaMessage(GAME_NEWS_DATA* news)
{
	CUIPdaMsgListItem *pItem			= m_pGameLog->AddPdaMessage();
	
	const char* time_str = InventoryUtilities::GetTimeAsString( news->receive_time, InventoryUtilities::etpTimeToMinutes ).c_str();
	pItem->UITimeText.SetText			(time_str);
	if (pItem->UICaptionText)
	{
		pItem->UITimeText.AdjustWidthToText	();

		Fvector2 p = pItem->UICaptionText->GetWndPos();
		p.x = pItem->UITimeText.GetWndPos().x + pItem->UITimeText.GetWidth() + 3.0f;
		pItem->UICaptionText->SetWndPos(p);
		pItem->UICaptionText->SetText(g_pStringTable->ParseStringFromScript(news->news_caption).c_str());
	}
	else
	{
		pItem->UIMsgText.SetWndPos(Fvector2().set(pItem->UIIcon.GetWidth(), pItem->UIMsgText.GetWndPos().y));
	}

	pItem->UIMsgText.SetTextST			(g_pStringTable->ParseStringFromScript(news->news_text).c_str());
	pItem->UIMsgText.AdjustHeightToText	();
	
    pItem->SetColorAnimation			("ui_main_msgs_short", LA_ONLYALPHA|LA_TEXTCOLOR|LA_TEXTURECOLOR, float(news->show_time));
	pItem->ResetColorAnimation			();

	pItem->UIIcon.InitTexture			(news->texture_name.c_str());
	
	Frect emptyRect = Frect().set(0.f, 0.f, 0.f, 0.f);
	if (!news->tex_rect.cmp(emptyRect))
	{
		Frect texture_rect;
		texture_rect.lt.set(news->tex_rect.x1, news->tex_rect.y1);
		texture_rect.rb.set(news->tex_rect.x2, news->tex_rect.y2);
		texture_rect.rb.add(texture_rect.lt);
		pItem->UIIcon.GetUIStaticItem().SetTextureRect(texture_rect);
	}

	float h1 = std::max( pItem->UIIcon.GetHeight(), pItem->UIMsgText.GetWndPos().y + pItem->UIMsgText.GetHeight() );
	pItem->SetHeight( h1 + 3.0f );

	m_pGameLog->SendMessage(pItem,CHILD_CHANGED_SIZE);
}

void CUIMessagesWindow::AddChatMessage(shared_str msg, shared_str author)
{
	 m_pChatLog->AddChatMessage(*msg, *author);
}
/*
void CUIMessagesWindow::SetChatOwner(game_cl_GameState* owner)
{
	if (m_pChatWnd)
		m_pChatWnd->SetOwner(owner);
}
*/
void CUIMessagesWindow::Show(bool show)
{
	if (m_pChatWnd)
		m_pChatWnd->Show(show);
	if (m_pGameLog)
		m_pGameLog->Show(show);
	if (m_pChatLog)
		m_pChatLog->Show(show);
}
