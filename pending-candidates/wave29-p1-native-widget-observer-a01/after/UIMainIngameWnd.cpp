#include "StdAfx.h"

#include "UIMainIngameWnd.h"
#include "UIMessagesWindow.h"
#include "UIZoneMap.h"
#include "UICompassBar.h"
#include "UINavigationOwnership.h"
#include "UINavigationHudController.h"
#include "../../xrCore/EngineExternal.h"


#include "../Actor.h"
#include "../ActorCondition.h"
#include "../EntityCondition.h"
#include "../CustomOutfit.h"
#include "../ExoOutfit.h"
#include "../Artefact.h"
#include "../ActorHelmet.h"
#include "../PDA.h"
#include "../xrServerEntities/character_info.h"
#include "../Inventory.h"
#include "../InventoryVolumeSystem.h"
#include "../InventoryWeaponSlotLayout.h"
#include "UIGameSP.h"
#include "../WeaponMagazined.h"
#include "../Missile.h"
#include "../Grenade.h"
#include "../xrServerEntities/xrServer_Objects_ALife.h"
#include "../alife_simulator.h"
#include "../alife_object_registry.h"
#include "../game_cl_base.h"
#include "../Level.h"
#include "../map_manager.h"
#include "../seniority_hierarchy_holder.h"
#include "UIArtefactPanel.h"
#include "../../xrUI/Widgets/UIProgressBar.h"
#include <cstdlib>
#include <cctype>

#include "../date_time.h"
#include "../xrServerEntities/xrServer_Objects_ALife_Monsters.h"
#include "../../xrEngine/LightAnimLibrary.h"

#include "UIInventoryUtilities.h"
#include "../../xrUI/UIHelper.h"
#include "../../xrUI/UITextureMaster.h"
#include "../../xrUI/Op22UIProfiles.h"
#include "../../xrUI/UIVectorBinding.h"
#include "../../xrUI/UIXmlInit.h"
#include "UIMotionIcon.h"

#include "UIPdaMsgListItem.h"
#include "UIPdaWnd.h"
#include "../alife_registry_wrappers.h"

#include "../../xrEngine/string_table.h"
#include "../../xrEngine/CustomHUD.h"
#include "../../xrEngine/xr_level_controller.h"
#include "../../xrUI/Widgets/UIFrameWindow.h"
#include <cmath>
#include <algorithm>

#ifdef DEBUG
#	include "../attachable_item.h"
#	include "../../xrEngine/xr_input.h"
#endif

#include "../../xrUI/Widgets/UIScrollView.h"
#include "../../xrUI/Widgets/UI3dStatic.h"
#include "../../xrUI/Widgets/UIProgressShape.h"
#include "map_hint.h"
#include "../game_news.h"

#include "game_cl_capture_the_artefact.h"
#include "UIHudStatesWnd.h"
#include "UIActorMenu.h"

// Exact original XR_3DA PE data defaults: psHUD_Flags 0x1fefd has both
// original quick panel and show-unassigned bits enabled (separate IX state).
Flags32 g_op22QuickHudFlags = {Op22QuickHudVisible | Op22QuickHudEmptyVisible};
// Original XR_3DA.exe data default, public console range 0..8000 milliseconds.
int g_op22QuickHudAnimTime = 2000;

void test_draw	();
void test_key	(int dik);

static CUIStatic* CreateBoosterIndicator(CUIXml& xml, const char* path, CUIWindow* parent)
{
	bool isRadial = xml.ReadAttribInt(path, 0, "sector_count", 0) > 0;
	if (isRadial)
	{
		return UIHelper::CreateProgressShape(xml, path, parent);
	}
	return UIHelper::CreateStatic(xml, path, parent);
}

static void UpdateBoosterProgress(CUIStatic* indicator, const SBooster& booster)
{
	if (!indicator)
	{
		return;
	}

	CUIProgressShape* shape = indicator->ui_cast_progress_shape();
	if (shape && booster.fBoostMaxTime > 0.0f)
	{
		float ratio = booster.fBoostTime / booster.fBoostMaxTime;
		clamp(ratio, 0.0f, 1.0f);
		shape->SetPos(ratio);
	}
}

#include "../Include/xrRender/Kinematics.h"

using namespace InventoryUtilities;
//bool		g_old_style_ui_hud			= false;
const u32	g_clWhite					= 0xffffffff;

#define		DEFAULT_MAP_SCALE			1.f

#define		C_SIZE						0.025f
#define		NEAR_LIM					0.5f

#define		SHOW_INFO_SPEED				0.5f
#define		HIDE_INFO_SPEED				10.f

constexpr auto C_ON_ENEMY = color_xrgb(0xff, 0, 0);
constexpr auto C_DEFAULT = color_xrgb(0xff, 0xff, 0xff);

#define				MAININGAME_XML				"maingame.xml"

CUIMainIngameWnd::CUIMainIngameWnd()
:/*m_pGrenade(nullptr),m_pItem(nullptr),*/m_pPickUpItem(nullptr),m_pMPChatWnd(nullptr),UIArtefactIcon(nullptr),m_pMPLogWnd(nullptr)
{
	UIStaticDiskIO				= nullptr;
	UIZoneMap = new CUIZoneMap();
	UICompassBar = nullptr;
	m_navigationHud = new CUINavigationHudController(*this);
	UIWeaponJammedIcon			= nullptr;
	UIInvincibleIcon			= nullptr;
	UIArtefactIcon				= nullptr;
	UIPsyHealthIcon				= nullptr;
	UIStarvationIcon			= nullptr;
	UIRadiaitionIcon			= nullptr;
	UIWoundIcon					= nullptr;
	UIPdaOnline					= nullptr;
	UIStackPanelBoosters		= nullptr;
	UIStackPanelIndicators		= nullptr;
	m_ind_bleeding_svg_inited = false;
	m_ind_weapon_broken_svg_inited = false;
	m_ind_helmet_broken_svg_inited = false;
	m_ind_outfit_broken_svg_inited = false;
	m_ind_overweight_svg_inited = false;
	m_ind_overvolume_svg_inited = false;
	m_ind_radiation_svg_inited = false;
	m_ind_starvation_svg_inited = false;

	m_ind_boost_psy_svg_inited = false;
	m_ind_boost_radia_svg_inited = false;
	m_ind_boost_chem_svg_inited = false;
	m_ind_boost_wound_svg_inited = false;
	m_ind_boost_weight_svg_inited = false;
	m_ind_boost_health_svg_inited = false;
	m_ind_boost_power_svg_inited = false;
	m_ind_boost_rad_svg_inited = false;
}

#include "../../xrUI/Widgets/UIProgressShape.h"
extern CUIProgressShape* g_MissileForceShape;

CUIMainIngameWnd::~CUIMainIngameWnd()
{
    DestroyOp22ProfileWarnings();
	DestroyFlashingIcons		();
	if (UIMotionIcon)
	{
		UINavigationOwnership::DetachForManualDelete(UIMotionIcon);
		xr_delete(UIMotionIcon);
	}
	xr_delete(UIZoneMap);
	if (UICompassBar && IsChild(UICompassBar))
	{
		UICompassBar->SetAutoDelete(false);
		DetachChild(UICompassBar);
	}
	xr_delete(UICompassBar);
	xr_delete(m_navigationHud);
	HUD_SOUND_ITEM::DestroySound(m_contactSnd);
	xr_delete					(g_MissileForceShape);
	xr_delete					(UIWeaponJammedIcon);
	xr_delete					(UIInvincibleIcon);
	xr_delete					(UIArtefactIcon);
	xr_delete					(UIPsyHealthIcon);
	xr_delete					(UIStarvationIcon);
	xr_delete					(UIRadiaitionIcon);
	xr_delete					(UIWoundIcon);
	xr_delete					(UIThirstIcon);
	xr_delete					(UISleepinessIcon);
	xr_delete					(UIIntoxicationIcon);
}

void CUIMainIngameWnd::Init()
{
	CUIXml						uiXml;
	uiXml.Load(CONFIG_PATH, UI_PATH, MAININGAME_XML);

	CUIXmlInit					xml_init;
	
	if (uiXml.NavigateToNode("main"))
		xml_init.InitWindow(uiXml, "main", 0, this);

	Enable(false);

	//	AttachChild					(&UIStaticHealth);	xml_init.InitStatic			(uiXml, "static_health", 0, &UIStaticHealth);
	//	AttachChild					(&UIStaticArmor);	xml_init.InitStatic			(uiXml, "static_armor", 0, &UIStaticArmor);
	//	AttachChild					(&UIWeaponBack);
	//	xml_init.InitStatic			(uiXml, "static_weapon", 0, &UIWeaponBack);

	/*	UIWeaponBack.AttachChild	(&UIWeaponSignAmmo);
		xml_init.InitStatic			(uiXml, "static_ammo", 0, &UIWeaponSignAmmo);
		UIWeaponSignAmmo.SetEllipsis	(CUIStatic::eepEnd, 2);

		UIWeaponBack.AttachChild	(&UIWeaponIcon);
		xml_init.InitStatic			(uiXml, "static_wpn_icon", 0, &UIWeaponIcon);
		UIWeaponIcon.SetShader		(GetEquipmentIconsShader());
		UIWeaponIcon_rect			= UIWeaponIcon.GetWndRect();
	*/	//---------------------------------------------------------
	UIPickUpItemIcon = UIHelper::Create3dStatic(uiXml, "pick_up_item", this);
	UIPickUpItemIcon->SetShader(GetEquipmentIconsShader());

	m_iPickUpItemIconWidth = UIPickUpItemIcon->GetWidth();
	m_iPickUpItemIconHeight = UIPickUpItemIcon->GetHeight();
	m_iPickUpItemIconX = UIPickUpItemIcon->GetWndRect().left;
	m_iPickUpItemIconY = UIPickUpItemIcon->GetWndRect().top;
	//---------------------------------------------------------

	if (UIZoneMap)
		UIZoneMap->Init();
	UIStaticQuickHelp = UIHelper::CreateStatic(uiXml, "quick_info", this);

	uiXml.SetLocalRoot(uiXml.GetRoot());

	m_UIIcons = new CUIScrollView(); m_UIIcons->SetAutoDelete(true);
	xml_init.InitScrollView(uiXml, "icons_scroll_view", 0, m_UIIcons);
	AttachChild(m_UIIcons);

	if (!IsGameTypeSingle())
	{
		// Voice chat
		if (uiXml.NavigateToNode("icon_microphone"))
		{
			m_icon_microphone = UIHelper::CreateStatic(uiXml, "icon_microphone", this);
			m_icon_microphone->Show(true);
		}
		if (uiXml.NavigateToNode("voice_distance"))
		{
			m_voice_distance = UIHelper::CreateStatic(uiXml, "voice_distance", this);
		}

		SetActiveVoiceIcon(false);
	}

	if (uiXml.NavigateToNode("indicator_booster_stack_panel", 0))
		UIStackPanelBoosters = UIHelper::CreateStackPanel(uiXml, "indicator_booster_stack_panel", this);

	CUIWindow* boosterParent = this;
	if (UIStackPanelBoosters)
		boosterParent = UIStackPanelBoosters;

	if (uiXml.NavigateToNode("indicator_booster_psy", 0))
	{
		m_ind_boost_psy = CreateBoosterIndicator(uiXml, "indicator_booster_psy", boosterParent);
		m_ind_boost_psy->Show(false);
	}
	if (uiXml.NavigateToNode("indicator_booster_radia", 0))
	{
		m_ind_boost_radia = CreateBoosterIndicator(uiXml, "indicator_booster_radia", boosterParent);
		m_ind_boost_radia->Show(false);
	}
	if (uiXml.NavigateToNode("indicator_booster_chem", 0))
	{
		m_ind_boost_chem = CreateBoosterIndicator(uiXml, "indicator_booster_chem", boosterParent);
		m_ind_boost_chem->Show(false);
	}
	if (uiXml.NavigateToNode("indicator_booster_wound", 0))
	{
		m_ind_boost_wound = CreateBoosterIndicator(uiXml, "indicator_booster_wound", boosterParent);
		m_ind_boost_wound->Show(false);
	}
	if (uiXml.NavigateToNode("indicator_booster_weight", 0))
	{
		m_ind_boost_weight = CreateBoosterIndicator(uiXml, "indicator_booster_weight", boosterParent);
		m_ind_boost_weight->Show(false);
	}
	if (uiXml.NavigateToNode("indicator_booster_health", 0))
	{
		m_ind_boost_health = CreateBoosterIndicator(uiXml, "indicator_booster_health", boosterParent);
		m_ind_boost_health->Show(false);
	}
	if (uiXml.NavigateToNode("indicator_booster_power", 0))
	{
		m_ind_boost_power = CreateBoosterIndicator(uiXml, "indicator_booster_power", boosterParent);
		m_ind_boost_power->Show(false);
	}
	if (uiXml.NavigateToNode("indicator_booster_rad", 0))
	{
		m_ind_boost_rad = CreateBoosterIndicator(uiXml, "indicator_booster_rad", boosterParent);
		m_ind_boost_rad->Show(false);
	}
	
	useLegacyIndicators = !EngineExternal().ClearSkyMode();

	// Загружаем иконки 
	if ( IsGameTypeSingle() )
	{
		if (uiXml.NavigateToNode("starvation_static"))
		{
			UIStarvationIcon = UIHelper::CreateStatic(uiXml, "starvation_static", nullptr);
			UIStarvationIcon->Show(false);
		}
		if (uiXml.NavigateToNode("thirst_static"))
		{
			UIThirstIcon = UIHelper::CreateStatic(uiXml, "thirst_static", nullptr);
			UIThirstIcon->Show(false);
		}
		if (uiXml.NavigateToNode("sleepiness_static"))
		{
			UISleepinessIcon = UIHelper::CreateStatic(uiXml, "sleepiness_static", nullptr);
			UISleepinessIcon->Show(false);
		}
		if (uiXml.NavigateToNode("intoxication_static"))
		{
			UIIntoxicationIcon = UIHelper::CreateStatic(uiXml, "intoxication_static", nullptr);
			UIIntoxicationIcon->Show(false);
		}

		if (uiXml.NavigateToNode("psy_health_static"))
		{
			UIPsyHealthIcon = UIHelper::CreateStatic(uiXml, "psy_health_static", nullptr);
			UIPsyHealthIcon->Show(false);
		}
	}

	if (uiXml.NavigateToNode("weapon_jammed_static") && !m_ind_weapon_broken)
	{
		UIWeaponJammedIcon = UIHelper::CreateStatic(uiXml, "weapon_jammed_static", nullptr);
		UIWeaponJammedIcon->Show(false);
	}
	if (uiXml.NavigateToNode("radiation_static"))
	{
		UIRadiaitionIcon = UIHelper::CreateStatic(uiXml, "radiation_static", nullptr);
		UIRadiaitionIcon->Show(false);
	}

	if (uiXml.NavigateToNode("wound_static"))
	{
		UIWoundIcon = UIHelper::CreateStatic(uiXml, "wound_static", nullptr);
		UIWoundIcon->Show(false);
	}

	UIInvincibleIcon = UIHelper::CreateStatic(uiXml, "invincible_static", nullptr);
	UIInvincibleIcon->Show(false);


	if ((GameID() == eGameIDArtefactHunt) || (GameID() == eGameIDCaptureTheArtefact))
	{
		UIArtefactIcon = UIHelper::CreateStatic(uiXml, "artefact_static", nullptr);
		UIArtefactIcon->Show(false);
	}

	shared_str warningStrings[10] =
	{
		"jammed",
		"radiation",
		"wounds",
		"starvation",
		"fatigue",
		"invincible",
		"artefact",
		"thirst",
		"sleepiness",
		"intoxication"
	};

	// Загружаем пороговые значения для индикаторов
	EWarningIcons j = ewiWeaponJammed;
	while (j != ewiCount)
	{
		if (j == ewiArtefact || j == ewiInvincible)
		{
			j = static_cast<EWarningIcons>(j + 1);
			continue;
		}
		// Читаем данные порогов для каждого индикатора
		shared_str cfgRecord = READ_IF_EXISTS(pSettings, r_string, "main_ingame_indicators_thresholds", *warningStrings[static_cast<int>(j) - 1], "0.5,0.6,0.7,0.8,0.9");
		u32 count = _GetItemCount(*cfgRecord);

		char	singleThreshold[8];
		float	f = 0;
		for (u32 k = 0; k < count; ++k)
		{
			_GetItem(*cfgRecord, k, singleThreshold);
			sscanf(singleThreshold, "%f", &f);

			m_Thresholds[j].push_back(f);
		}

		j = static_cast<EWarningIcons>(j + 1);
	}


	// Flashing icons initialize
	uiXml.SetLocalRoot(uiXml.NavigateToNode("flashing_icons"));
	InitFlashingIcons(&uiXml);

	uiXml.SetLocalRoot(uiXml.GetRoot());

	// Car
	UICarPanel.Init();
	AttachChild(&UICarPanel);

	UIMotionIcon = new CUIMotionIcon(); UIMotionIcon->SetAutoDelete(true);
	bool independent = false;
	const bool useCompassBar = EngineExternal()[EEngineExternalUI::UseCompassBar];
	if (useCompassBar && EnsureCompassBar())
	{
		independent = UIMotionIcon->Init(Frect(), useCompassBar, true);
		CUIWindow* layoutFrame = UIMotionIcon->CompassLayoutFrame();
		if (layoutFrame)
		{
			UINavigationOwnership::ReparentOwned(UICompassBar, layoutFrame);
			UINavigationOwnership::ReparentOwned(layoutFrame, UIMotionIcon);
			UIMotionIcon->ApplyCompassLayout(UICompassBar);
		}
		else if (!independent)
		{
			UINavigationOwnership::ReparentOwned(UICompassBar, UIMotionIcon);
		}
		else
		{
			UINavigationOwnership::ReparentOwned(this, UIMotionIcon);
		}
	}
	else if (UIZoneMap)
	{
		independent = UIMotionIcon->Init(UIZoneMap->MapFrame().GetWndRect(), useCompassBar);
		if (!independent)
			UINavigationOwnership::ReparentOwned(&UIZoneMap->MapFrame(), UIMotionIcon);
		else
			UINavigationOwnership::ReparentOwned(this, UIMotionIcon);
	}
	else
		UINavigationOwnership::ReparentOwned(this, UIMotionIcon);

	if (uiXml.NavigateToNode("artefact_panel") && IsGameTypeSingle())
	{
		m_artefactPanel = new CUIArtefactPanel();
		m_artefactPanel->InitFromXML(uiXml, "artefact_panel", 0);
		m_artefactPanel->SetAutoDelete(true);
		this->AttachChild(m_artefactPanel);
	}

    InitOp22ProfileWidgets(uiXml);

	m_ui_hud_states = new CUIHudStatesWnd();
	m_ui_hud_states->SetAutoDelete(true);
	AttachChild(m_ui_hud_states);
	m_ui_hud_states->InitFromXml(uiXml, "hud_states");

	if (uiXml.NavigateToNode("static_pda_online") && IsGameTypeSingleCompatible())
	{
		UIPdaOnline = new CUIStatic();
		xml_init.InitStatic(uiXml, "static_pda_online", 0, UIPdaOnline);
	}

	if (uiXml.NavigateToNode("disk_io"))
	{
		UIStaticDiskIO = UIHelper::CreateStatic(uiXml, "disk_io", this);
	}
	else
	{
		UIStaticDiskIO = new CUIStatic();
		AttachChild(UIStaticDiskIO);
		UIStaticDiskIO->SetWndPos(Fvector2().set(1000, 750));
		UIStaticDiskIO->SetWndSize(Fvector2().set(16.f * UI().get_current_kx(), 16.f));
		UIStaticDiskIO->InitTexture("ui\\ui_disk_io");
		UIStaticDiskIO->SetStretchTexture(true);
	}

	
	if (uiXml.NavigateToNode("indicator_stack_panel", 0))
	{
		UIStackPanelIndicators = UIHelper::CreateStackPanel(uiXml, "indicator_stack_panel", this);
	}

	CUIWindow* indicatorParent = this;
	if (UIStackPanelIndicators)
	{
		indicatorParent = UIStackPanelIndicators;
	}

	if (uiXml.NavigateToNode("indicator_bleeding", 0))
	{
		m_ind_bleeding = UIHelper::CreateStatic(uiXml, "indicator_bleeding", indicatorParent);
	}
	if (uiXml.NavigateToNode("indicator_burning", 0))
	{
		m_ind_burning = UIHelper::CreateStatic(uiXml, "indicator_burning", indicatorParent);
		m_ind_burning->Show(false);
	}
	if (uiXml.NavigateToNode("indicator_radiation", 0))
	{
		m_ind_radiation = UIHelper::CreateStatic(uiXml, "indicator_radiation", indicatorParent);
	}
	if (uiXml.NavigateToNode("indicator_starvation", 0))
	{
		m_ind_starvation = UIHelper::CreateStatic(uiXml, "indicator_starvation", indicatorParent);
	}
	if (uiXml.NavigateToNode("indicator_psy", 0))
	{
		m_ind_psy = UIHelper::CreateStatic(uiXml, "indicator_psy", indicatorParent);
	}
	const static bool enableThirst = EngineExternal()[EEngineExternalGame::EnableThirst];
	if (enableThirst && uiXml.NavigateToNode("indicator_thirst"))
	{
		m_ind_thirst = UIHelper::CreateStatic(uiXml, "indicator_thirst", indicatorParent);
	}
	else if (enableThirst && m_ind_starvation &&
		EngineExternal()[EEngineExternalUI::DisableHudRenderingOnMaster] &&
		CUITextureMaster::ItemExist("ui_inGame2_circle_thirst_green") &&
		CUITextureMaster::ItemExist("ui_inGame2_circle_thirst_yellow") &&
		CUITextureMaster::ItemExist("ui_inGame2_circle_thirst_red"))
	{
		// Older layouts may provide the textures without a thirst widget.
		m_ind_thirst = new CUIStatic();
		m_ind_thirst->SetAutoDelete(true);
		m_ind_thirst->SetWndSize(m_ind_starvation->GetWndSize());
		Fvector2 Position = m_ind_starvation->GetWndPos();
		Position.y += m_ind_starvation->GetHeight() + 2.0f;
		m_ind_thirst->SetWndPos(Position);
		m_ind_thirst->SetStretchTexture(true);
		m_ind_thirst->Show(false);
		indicatorParent->AttachChild(m_ind_thirst);
	}

	const static bool enableSleepiness = EngineExternal()[EEngineExternalGame::EnableSleepiness];
	if (enableSleepiness && uiXml.NavigateToNode("indicator_sleepiness"))
	{
		m_ind_sleepiness = UIHelper::CreateStatic(uiXml, "indicator_sleepiness", indicatorParent);
	}

	const static bool enableMedIntoxication = EngineExternal()[EEngineExternalGame::EnableMedIntoxication];
	if (enableMedIntoxication && uiXml.NavigateToNode("indicator_intoxication", 0))
	{
		m_ind_intoxication = UIHelper::CreateStatic(uiXml, "indicator_intoxication", indicatorParent);
	}

	if (uiXml.NavigateToNode("indicator_weapon_broken", 0))
	{
		m_ind_weapon_broken = UIHelper::CreateStatic(uiXml, "indicator_weapon_broken", indicatorParent);
	}
	if (uiXml.NavigateToNode("indicator_helmet_broken", 0))
	{
		m_ind_helmet_broken = UIHelper::CreateStatic(uiXml, "indicator_helmet_broken", indicatorParent);
	}
	if (uiXml.NavigateToNode("indicator_outfit_broken", 0))
	{
		m_ind_outfit_broken = UIHelper::CreateStatic(uiXml, "indicator_outfit_broken", indicatorParent);
	}
	if (uiXml.NavigateToNode("indicator_overweight", 0))
	{
		m_ind_overweight = UIHelper::CreateStatic(uiXml, "indicator_overweight", indicatorParent);
	}
	if (uiXml.NavigateToNode("indicator_overvolume", 0))
	{
		m_ind_overvolume = UIHelper::CreateStatic(uiXml, "indicator_overvolume", indicatorParent);
	}

	auto initSvgForStaticLambda = [](CUIStatic* element, CUIXml& uiXml, bool& svgInited) -> void
	{
		if (!element || !element->isSVGPresented())
		{
			return;
		}
		R_ASSERT(element->WindowNodeName().size() > 0, "must be valid! otherwise you passed invalid or not initialized element");
		if (CUIVectorBinding::ApplyXmlStaticVectorToWindow(*element, uiXml))
		{
			svgInited = true;
		}
	};

	initSvgForStaticLambda(m_ind_bleeding, uiXml, m_ind_bleeding_svg_inited);

	initSvgForStaticLambda(m_ind_weapon_broken, uiXml, m_ind_weapon_broken_svg_inited);
	initSvgForStaticLambda(m_ind_helmet_broken, uiXml, m_ind_helmet_broken_svg_inited);
	initSvgForStaticLambda(m_ind_outfit_broken, uiXml, m_ind_outfit_broken_svg_inited);
	initSvgForStaticLambda(m_ind_overweight, uiXml, m_ind_overweight_svg_inited);
	initSvgForStaticLambda(m_ind_overvolume, uiXml, m_ind_overvolume_svg_inited);
	initSvgForStaticLambda(m_ind_radiation, uiXml, m_ind_radiation_svg_inited);
	initSvgForStaticLambda(m_ind_starvation, uiXml, m_ind_starvation_svg_inited);

	if (::Op22LegacyQuickSlotsEnabled())
    {
        InitOp22QuickHud(uiXml);
    }
    else
    {
	const bool isQuickSlotTemplate = uiXml.NavigateToNode("quick_slots", 0) != nullptr;
	const int quickSlotCount = isQuickSlotTemplate ? clampr(uiXml.ReadAttribInt("quick_slots", 0, "count", 4), 0, 4) : 4;
	const float quickSlotSpacing = isQuickSlotTemplate ? uiXml.ReadAttribFlt("quick_slots", 0, "spacing", 34.0f) : 0.0f;
	const bool isQuickSlotVertical = isQuickSlotTemplate && uiXml.ReadAttribInt("quick_slots", 0, "vertical", 0) != 0;
	QuickSlotFx.clear();
	QuickSlotFx.reserve(4);
	for (int i = 0; i < quickSlotCount; i++)
	{
		string32 path;
		if (isQuickSlotTemplate)
		{
			xr_strcpy(path, "quick_slots");
		}
		else
		{
			xr_sprintf(path, "quick_slot%d", i);
		}
		if (uiXml.NavigateToNode(path))
		{
			CUI3dStatic* slot = new CUI3dStatic();
			m_quick_slots_icons.push_back(slot);
			slot->SetAutoDelete(true);
			AttachChild(slot);
			CUIXmlInit::InitStatic(uiXml, path, 0, slot);
			if (isQuickSlotTemplate)
			{
				Fvector2 pos = slot->GetWndPos();
				const float offset = quickSlotSpacing * float(i);
				if (isQuickSlotVertical)
				{
					pos.y += offset;
				}
				else
				{
					pos.x += offset;
				}
				slot->SetWndPos(pos);
			}
			QuickSlotFx.emplace_back();
			QuickSlotFx.back().LoadBackFromXml(uiXml, path, slot);
			string64 counterPath;
			xr_sprintf(counterPath, "%s:counter", path);
			CUIStatic* counter = UIHelper::CreateStatic(uiXml, counterPath, slot);
			u32 counterColor = color_rgba(255, 255, 255, 255);
			if (counter && counter->TextItemControl())
			{
				counterColor = counter->TextItemControl()->GetTextColor();
			}
			m_quick_slots_counter_base_color.push_back(counterColor);
			QuickSlotFx.back().LoadFromXml(uiXml, path, i, slot, counter);
		}
	}
	if (uiXml.NavigateToNode("quick_slot0_text", 0))
		m_QuickSlotText1 = UIHelper::CreateStatic(uiXml, "quick_slot0_text", this);
	if (uiXml.NavigateToNode("quick_slot1_text", 0))
		m_QuickSlotText2 = UIHelper::CreateStatic(uiXml, "quick_slot1_text", this);
	if (uiXml.NavigateToNode("quick_slot2_text", 0))
		m_QuickSlotText3 = UIHelper::CreateStatic(uiXml, "quick_slot2_text", this);
	if (uiXml.NavigateToNode("quick_slot3_text", 0))
		m_QuickSlotText4 = UIHelper::CreateStatic(uiXml, "quick_slot3_text", this);
    } // preserve modern no-opt-in initialization unchanged

	HUD_SOUND_ITEM::LoadSound("maingame_ui", "snd_new_contact", m_contactSnd, SOUND_TYPE_IDLE);

	const bool isHideQuickSlotsEnabled = HUD_IsQuickSlotsAutoHide();
	if (isHideQuickSlotsEnabled)
	{
		if (uiXml.NavigateToNode("quick_slots_panel", 0))
		{
			m_quick_slots_show_speed = uiXml.ReadAttribFlt("quick_slots_panel", 0, "show_speed", 3.0f);
			m_quick_slots_hide_speed = uiXml.ReadAttribFlt("quick_slots_panel", 0, "hide_speed", 4.0f);
			m_quick_slots_hide_delay = uiXml.ReadAttribFlt("quick_slots_panel", 0, "hide_delay", 2.0f);
		}
	}
	
	if (uiXml.NavigateToNode("quick_slots_panel", 0))
	{
		m_quick_slots_empty_red_glow_counter = uiXml.ReadAttribInt("quick_slots_panel", 0, "empty_red_glow_counter", 1) != 0;
		m_quick_slots_empty_red_glow_icon = uiXml.ReadAttribInt("quick_slots_panel", 0, "empty_red_glow_icon", 1) != 0;
		m_quick_slots_empty_red_intensity = uiXml.ReadAttribFlt("quick_slots_panel", 0, "empty_red_intensity", 1.0f);
		m_quick_slots_empty_red_intensity = clampr(m_quick_slots_empty_red_intensity, 0.0f, 1.0f);
	}

	m_quick_slots_visible = !isHideQuickSlotsEnabled;                  // Visible by default if hide option is disabled
	m_quick_slots_force_visible = false;                               // Never force visibility on init to allow auto-hide
	m_quick_slots_force_visible_by_key = false;                        // Track if force visibility was set by key press
	m_quick_slots_alpha = isHideQuickSlotsEnabled ? 0.0f : 1.0f;       // Start visible if hide option is disabled
	m_quick_slots_last_interaction_time = 0.0f;                        // Initialize to 0 instead of negative value
	m_quick_slots_auto_hide_active = isHideQuickSlotsEnabled;

	if (isHideQuickSlotsEnabled && !m_quick_slots_visible)
	{
		for (const auto& slot : m_quick_slots_icons)
		{
			slot->Show(false);
			CUIWindow* counter = slot->FindChild("counter");
			if (counter)
				counter->Show(false);
		}
		if (m_QuickSlotText1) m_QuickSlotText1->Show(false);
		if (m_QuickSlotText2) m_QuickSlotText2->Show(false);
		if (m_QuickSlotText3) m_QuickSlotText3->Show(false);
		if (m_QuickSlotText4) m_QuickSlotText4->Show(false);
	}

	const ENavigationHudMode desiredMode =
		m_navigationHud->HasPersistedNavigationMode()
			? m_navigationHud->PersistedNavigationMode()
			: (EngineExternal()[EEngineExternalUI::UseCompassBar]
				? ENavigationHudMode::CompassBar
				: ENavigationHudMode::Minimap);

	if (desiredMode == ENavigationHudMode::CompassBar)
	{
		SetNavigationMode(ENavigationHudMode::CompassBar);
	}
	else
	{
		SettleNavigationState(ENavigationHudState::Minimap, ENavigationHudMode::Minimap);
		PersistNavigationMode(ENavigationHudMode::Minimap);
		SyncNavigationVisibility();
		RebindNavigationChildren();
	}
}

float UIStaticDiskIO_start_time = 0.0f;

bool CUIMainIngameWnd::IsCompassBarMode() const
{
	return m_navigationHud->IsCompassBarMode();
}

ENavigationHudState CUIMainIngameWnd::NavigationState() const
{
	return m_navigationHud->State();
}

void CUIMainIngameWnd::SetNavigationModeBool(bool compassBar)
{
	m_navigationHud->SetNavigationModeBool(compassBar);
}

void CUIMainIngameWnd::SetNavigationMode(ENavigationHudMode mode)
{
	m_navigationHud->SetNavigationMode(mode);
}

bool CUIMainIngameWnd::ValidateNavigationOwnership(shared_str& outError) const
{
	return m_navigationHud->ValidateNavigationOwnership(outError);
}

bool CUIMainIngameWnd::RunNavigationOwnershipSmoke(u32 toggleCount)
{
	return m_navigationHud->RunNavigationOwnershipSmoke(toggleCount);
}

bool CUIMainIngameWnd::EnsureCompassBar()
{
	return m_navigationHud->EnsureCompassBar();
}

bool CUIMainIngameWnd::IsCompassBarInitialized() const
{
	return m_navigationHud->IsCompassBarInitialized();
}

bool CUIMainIngameWnd::IsCompassBarActive() const
{
	return m_navigationHud->IsCompassBarActive();
}

void CUIMainIngameWnd::RebindNavigationChildren()
{
	m_navigationHud->RebindNavigationChildren();
}

void CUIMainIngameWnd::PersistNavigationMode(ENavigationHudMode mode)
{
	m_navigationHud->PersistNavigationMode(mode);
}

void CUIMainIngameWnd::SettleNavigationState(ENavigationHudState state, ENavigationHudMode mode)
{
	m_navigationHud->SettleNavigationState(state, mode);
}

void CUIMainIngameWnd::SyncNavigationVisibility()
{
	m_navigationHud->SyncNavigationVisibility();
}

void CUIMainIngameWnd::UpdateNavigationHud()
{
	m_navigationHud->UpdateNavigationHud();
}

void CUIMainIngameWnd::DrawNavigationHud()
{
	m_navigationHud->DrawNavigationHud();
}

// OP22 P1 TEST-ONLY widget observation. Never ship this isolated diagnostic postimage.
namespace
{
struct Op22P1ProbeState
{
    u32 count = 0, lastTime = 0, frame = u32(-1);
    CUIMainIngameWnd* owner = nullptr;
    bool pendingDraw = false;
};
Op22P1ProbeState g_op22P1Probe;

xr_string Op22P1ProbeNormalize(const char* raw)
{
    xr_string result = raw ? raw : "";
    for (char& ch : result)
        ch = ch == '\\' ? '/' : static_cast<char>(std::tolower(static_cast<unsigned char>(ch)));
    while (result.size() > 2 && result.compare(0, 2, "./") == 0) result.erase(0, 2);
    while (!result.empty() && result.back() == '/') result.pop_back();
    return result;
}
bool Op22P1ProbeGate()
{
    // One-time initialization in the isolated native diagnostic build; unknown/blank gate fails closed.
    static const bool enabled = []()
    {
        if (!pSettings || !LegacyUIProfilesEnabled() || !pSettings->line_exist("op22_compatibility","legacy_ui_profile_widgets_probe"))
            return false;
        const char* gate = pSettings->r_string("op22_compatibility","legacy_ui_profile_widgets_probe");
        if (!gate || xr_strcmp(gate,"true") != 0 || !FS.path_exist("$fs_root$")) return false;
        string_path rootPath;
        FS.update_path(rootPath,"$fs_root$","");
        const xr_string root = Op22P1ProbeNormalize(rootPath);
        const auto exact = [&](const char* alias,const char* expected)
        {
            if (!FS.path_exist(alias)) return false;
            string_path full;
            FS.update_path(full,alias,"");
            const xr_string actual = Op22P1ProbeNormalize(full);
            return actual == expected || (!root.empty() && actual == root + "/" + expected);
        };
        return exact("$app_data_root$","_appdata_ixray_wave29_p1_widgetprobe_a01") &&
            exact("$game_saves$","_appdata_ixray_wave29_p1_widgetprobe_a01/savedgames") &&
            exact("$screenshots$","_appdata_ixray_wave29_p1_widgetprobe_a01/screenshots") &&
            exact("$game_scripts$","_op22_wave29_p1_widgetprobe_scripts_a01") &&
            exact("$game_config$","_op22_wave29_p1_widgetprobe_configs_a01");
    }();
    return enabled;
}
bool Op22P1ProbeBegin(CUIMainIngameWnd* owner,CActor* actor,bool widgets)
{
    if (!widgets || !Op22P1ProbeGate() || g_op22P1Probe.count >= 8 ||
        Device.dwFrame % 5 || Device.dwPrecacheFrame || Device.Paused() ||
        !IsGameTypeSingle() || !owner || !owner->IsShown() || !actor ||
        actor->ID() != 0 || !actor->g_Alive() || Level().CurrentViewEntity() != actor ||
        !CurrentGameUI() || CurrentGameUI()->TopInputReceiver() ||
        !Op22HudProfiles().Applied()) return false;
    const u32 now = Device.dwTimeContinual;
    if (g_op22P1Probe.count && (now - g_op22P1Probe.lastTime < 1500 ||
        g_op22P1Probe.frame == Device.dwFrame)) return false;
    ++g_op22P1Probe.count;
    g_op22P1Probe.lastTime = now;
    g_op22P1Probe.frame = Device.dwFrame;
    g_op22P1Probe.owner = owner;
    g_op22P1Probe.pendingDraw = true;
    return true;
}
bool Op22P1ProbeAncestor(CUIWindow* w,const CUIWindow* expected)
{
    if (!w || !expected) return false;
    for (unsigned depth=0; w && depth<32; ++depth,w=w->GetParent())
        if (w == expected) return true;
    return false;
}
bool Op22P1ProbeEffectivelyShown(CUIWindow* w)
{
    if (!w) return false;
    for (unsigned depth=0; w && depth<32; ++depth,w=w->GetParent())
        if (!w->IsShown()) return false;
    return !w;
}
unsigned Op22P1ProbeWarningCount(CUIScrollView* list,CUIWindow* item)
{
    if (!list || !list->HasPad() || !item || !list->HasWindow(item)) return 0;
    const auto& children = list->Items();
    return static_cast<unsigned>(std::count(children.begin(),children.end(),item));
}
void Op22P1ProbeWidget(const char* label,CUIWindow* w,CUIWindow* expectedParent,
    CUIStatic* colorWidget,CUIScrollView* iconList = nullptr)
{
    if (!w)
    {
        Msg("~ P1_WIDGET_FIELD seq=%u frame=%u name=%s exists=0",g_op22P1Probe.count,Device.dwFrame,label);
        return;
    }
    Frect rect; w->GetAbsoluteRect(rect);
    const bool shown = w->IsShown();
    // Hidden warning color is stale by original contract. Read only meaningful shown color.
    const u32 color = shown && colorWidget ? colorWidget->GetTextureColor() : 0;
    Msg("~ P1_WIDGET_FIELD seq=%u frame=%u name=%s exists=1 shown=%d effective=%d parent=%d direct=%d ancestor=%d member_count=%u color_valid=%d color=%08x rect=%.3f,%.3f,%.3f,%.3f",
        g_op22P1Probe.count,Device.dwFrame,label,shown,Op22P1ProbeEffectivelyShown(w),
        w->GetParent()!=nullptr,expectedParent && w->GetParent()==expectedParent,
        Op22P1ProbeAncestor(w,expectedParent),Op22P1ProbeWarningCount(iconList,w),
        shown && colorWidget,color,rect.x1,rect.y1,rect.x2,rect.y2);
}
void Op22P1ProbeInput(const CActor& actor)
{
    const CInventory& inventory = actor.inventory();
    const PIItem detector = inventory.ItemFromSlot(HELMET_SLOT);
    const PIItem physicalOutfit = inventory.ItemFromSlot(OUTFIT_SLOT);
    const auto* outfit = actor.GetOutfit();
    const auto* exo = dynamic_cast<const CExoOutfit*>(outfit);
    const float modifier = actor.GetArtefactInventoryWeightModifier();
    float readSum = 0.f, beltAdd = 0.f;
    unsigned counted = 0, beltCount = 0, beltArtefactCount = 0, skipped = 0;
    // Additional bounded diagnostic sum only, never CalcTotalWeight() or any inventory/cache writer.
    for (const PIItem item : inventory.m_all)
    {
        if (counted >= 128) break;
        if (!item || item->m_pInventory != &inventory || item->object().H_Parent() != &actor ||
            item->object().getDestroy())
        { ++skipped; continue; }
        readSum += item->Weight() * modifier; ++counted;
    }
    for (const PIItem item : inventory.m_belt)
    {
        if (beltCount >= 32) break;
        ++beltCount;
        const auto* artefact = item ? item->cast_artefact() : nullptr;
        if (!artefact) continue;
        const char* section = artefact->cNameSect().c_str();
        const float additional = READ_IF_EXISTS(pSettings,r_float,section,"additional_weight",0.f);
        beltAdd += additional; ++beltArtefactCount;
        Msg("~ P1_WIDGET_BELT seq=%u frame=%u id=%u section=%s condition=%.9g additional_weight=%.9g",
            g_op22P1Probe.count,Device.dwFrame,item->object_id(),section,item->GetCondition(),additional);
    }
    u32 y=0,mon=0,d=0,h=0,min=0,sec=0,ms=0;
    split_time(Level().GetGameTime(),y,mon,d,h,min,sec,ms);
    const auto* profile = Op22HudProfiles().Applied();
    Msg("~ P1_WIDGET_UPDATE seq=%u frame=%u game=%02u:%02u:%02u.%03u actor=%u hp=%.9g radiation=%.9g profile=%s target=%ux%u detector=%u detector_section=%s detector_owned=%d outfit_slot=%u outfit_present=%d outfit_condition=%.9g outfit_add2=%.9g exo=%d installed=%d battery_section=%s charge=%.9g inventory_base=%.9g total_weight=%.9g read_sum=%.9g modifier=%.9g items=%u counted=%u skipped=%u belt_items=%u belt_counted=%u belt_artefacts=%u belt_add=%.9g",
        g_op22P1Probe.count,Device.dwFrame,h,min,sec,ms,actor.ID(),actor.conditions().GetHealth(),actor.conditions().GetRadiation(),
        profile ? profile->GetName() : "",Device.TargetWidth,Device.TargetHeight,
        detector ? detector->object_id() : 65535,detector ? detector->object().cNameSect().c_str() : "",
        detector && detector->m_pInventory == &inventory && detector->object().H_Parent() == &actor,
        physicalOutfit ? physicalOutfit->object_id() : 65535,outfit!=nullptr,outfit ? outfit->GetCondition() : 0.f,
        outfit ? outfit->m_additional_weight2 : 0.f,exo!=nullptr,exo && exo->HasInstalledBattery(),
        exo && exo->HasInstalledBattery() ? exo->BatterySection().c_str() : "",exo ? exo->BatteryCharge() : 0.f,
        inventory.GetMaxWeight(),inventory.TotalWeight(),readSum,modifier,
        static_cast<unsigned>(inventory.m_all.size()),counted,skipped,static_cast<unsigned>(inventory.m_belt.size()),beltCount,beltArtefactCount,beltAdd);
}
}

void CUIMainIngameWnd::Draw()
{
	CActor* pActor = Level().CurrentViewEntity() ? Level().CurrentViewEntity()->cast_actor() : nullptr;

	// show IO icon
	bool IOActive	= (FS.dwOpenCounter>0);
	if	(IOActive)	UIStaticDiskIO_start_time = Device.fTimeGlobal;

	if ((UIStaticDiskIO_start_time+1.0f) < Device.fTimeGlobal)	UIStaticDiskIO->Show(false); 
	else {
		u32		alpha			= clampr(iFloor(255.f*(1.f-(Device.fTimeGlobal-UIStaticDiskIO_start_time)/1.f)),0,255);
		UIStaticDiskIO->Show		( true  ); 
		UIStaticDiskIO->SetTextureColor(color_rgba(255,255,255,alpha));
	}
	FS.dwOpenCounter = 0;

	if (!IsGameTypeSingle())
	{
		float luminocity = Level().CurrentEntity()->cast_game_object()->ROS()->get_luminocity();
		float power = log(luminocity > .001f ? luminocity : .001f) * (1.f);
		luminocity = exp(power);

		static float cur_lum = luminocity;
		cur_lum = luminocity*0.01f + cur_lum*0.99f;
		UIMotionIcon->SetLuminosity((s16)iFloor(cur_lum*100.0f));
	}
	if (!pActor || !pActor->g_Alive())
	{
		return;
	}

	UIMotionIcon->SetNoise((s16)(0xffff&iFloor(pActor->m_snd_noise*100)));
	UIMotionIcon->Draw();

	DrawNavigationHud();

	bool tmp = UIMotionIcon->IsShown();
	UIMotionIcon->Show(false);
	CUIWindow::Draw();
	UIMotionIcon->Show(tmp);

	RenderQuickInfos();		
    if (g_op22P1Probe.pendingDraw && g_op22P1Probe.owner == this &&
        g_op22P1Probe.frame == Device.dwFrame)
    {
        g_op22P1Probe.pendingDraw = false;
        const auto* profile = Op22HudProfiles().Applied();
        Msg("~ P1_WIDGET_DRAW seq=%u frame=%u actor=%u profile=%s normal_draw_completed=1",
            g_op22P1Probe.count,Device.dwFrame,pActor->ID(),profile ? profile->GetName() : "");
    }
}

void CUIMainIngameWnd::SetActiveVoiceIcon(bool active)
{
	u32 a = active ? 255 : 100;
	if (m_icon_microphone)
	{
		u32 color = m_icon_microphone->GetTextureColor();
		m_icon_microphone->SetTextureColor(subst_alpha(color, a));
	}
	if (m_voice_distance)
	{
		u32 color = m_voice_distance->GetTextColor();
		m_voice_distance->SetTextColor(subst_alpha(color, a));
	}
}

void CUIMainIngameWnd::SetVoiceDistance(u8 distance)
{
	if (!m_voice_distance)
		return;

	string16 text;
	xr_sprintf(text, sizeof(text), "%u", distance);
	m_voice_distance->SetText(text);
}

void CUIMainIngameWnd::SetMPChatLog(CUIWindow* pChat, CUIWindow* pLog){
	m_pMPChatWnd = pChat;
	m_pMPLogWnd  = pLog;
}

namespace
{
bool Op22ProfileWidgetsEnabled()
{
    if (!LegacyUIProfilesEnabled() || !Op22HudProfiles().Enabled() || !pSettings ||
        !pSettings->line_exist("op22_compatibility", "legacy_ui_profile_widgets")) return false;
    const char* gate = pSettings->r_string("op22_compatibility","legacy_ui_profile_widgets");
    return gate && xr_strcmp(gate,"true") == 0;
}
// OP 1.0 detector-anomaly physical slot 11, IX OP layout +1 = 12.
// The stock enum calls 12 a helmet slot; do not use modern DEVICE_SLOT 9.
constexpr u16 Op22RadiationDetectorSlot = HELMET_SLOT;
static_assert(Op22RadiationDetectorSlot == 12);
bool Op22HasRadiationDetector(const CActor& actor)
{
    return actor.inventory().ItemFromSlot(Op22RadiationDetectorSlot) != nullptr;
}
bool Op22ReadHudThresholds(const char* key, xr_vector<float>& out)
{
    out.clear();
    constexpr const char* section = "main_ingame_indicators_thresholds";
    if (!pSettings || !pSettings->line_exist(section,key)) return false;
    const char* text = pSettings->r_string(section,key);
    if (!text || !*text) return false;
    const int count = _GetItemCount(text);
    if (count < 2 || count > 32) return false;
    xr_vector<float> tmp;
    for (int i=0; i<count; ++i)
    {
        string32 item;
        _GetItem(text,i,item);
        char* end = nullptr;
        const float v = std::strtof(item,&end);
        if (end == item || !std::isfinite(v)) return false;
        while (*end && std::isspace(static_cast<unsigned char>(*end))) ++end;
        if (*end || (!tmp.empty() && v <= tmp.back())) return false;
        tmp.push_back(v);
    }
    out = std::move(tmp); return true;
}
u32 Op22HudWarningColor(const xr_vector<float>& thresholds,float value)
{
    if (thresholds.size()<2 || !std::isfinite(value) || value<thresholds.front() ||
        !(thresholds.back()>thresholds.front())) return 0x00ffffff;
    // Original highest threshold <= value; color uses that threshold, not raw value.
    const auto it = std::upper_bound(thresholds.begin(),thresholds.end(),value);
    const float t = *(it-1);
    const float f = 2.f*(t-thresholds.front())/(thresholds.back()-thresholds.front());
    return color_argb(0xff,static_cast<u32>(std::clamp(255.f*f,0.f,255.f)),
        static_cast<u32>(std::clamp(255.f*(2.f-f),0.f,255.f)),0);
}
bool Op22HudDangerNext(bool shown,float radiation,bool detector,const xr_vector<float>& thresholds)
{
    if (!std::isfinite(radiation) || thresholds.empty() || radiation < thresholds.front()) return false;
    // Original hysteresis: >= .7 resolves detector state, middle band retains previous visibility.
    if (static_cast<double>(radiation) >= .7) return detector; // original compares promoted f32 to double .7
    return shown;
}
float Op22HudWeightCapacity(const CActor& actor)
{
    const CInventory& inventory = actor.inventory();
    float v = inventory.GetMaxWeight();
    if (const auto* outfit = actor.GetOutfit())
        v += outfit->m_additional_weight2 * outfit->GetCondition();
    // Display-only parity of old CActor capacity: authored belt artifact
    // additional_weight, unscaled; NOT modern additional_inventory_weight,
    // condition-scaling, backpack contribution, or gameplay carry changes.
    for (const PIItem item : inventory.m_belt)
    {
        const auto* artefact = item ? item->cast_artefact() : nullptr;
        if (artefact)
        {
            const char* sect = artefact->cNameSect().c_str();
            if (sect && *sect) v += READ_IF_EXISTS(pSettings,r_float,sect,"additional_weight",0.f);
        }
    }
    return v;
}
}
void CUIMainIngameWnd::InitOp22ProfileWidgets(CUIXml& xml)
{
    m_op22LegacyProfileWidgets = Op22ProfileWidgetsEnabled() && IsGameTypeSingle();
    if (!m_op22LegacyProfileWidgets) return;
    if (UIZoneMap && !IsCompassBarMode())
        m_op22HudClock = UIHelper::CreateStatic(xml,"static_hud_time",&UIZoneMap->Background(),false);
    m_op22RadiationRoot = UIHelper::CreateStatic(xml,"static_radiation",this,false);
    if (m_op22RadiationRoot)
        m_op22RadiationBar = UIHelper::CreateProgressBar(xml,"progress_bar_radiation",m_op22RadiationRoot,false);
    m_op22RadiationDanger = UIHelper::CreateStatic(xml,"static_radiation_danger",this,false);
    if (m_op22RadiationDanger)
    {
        m_op22RadiationDanger->SetTextST("st_radiation_danger");
        m_op22RadiationDanger->Show(false);
    }
    if (m_UIIcons)
    {
        m_op22WeightWarning = UIHelper::CreateStatic(xml,"weight_current_static",nullptr,false);
        if (m_op22WeightWarning) m_op22WeightWarning->Show(false);
        m_op22ExoWarning = UIHelper::CreateStatic(xml,"exo_charge_static",nullptr,false);
        if (m_op22ExoWarning) m_op22ExoWarning->Show(false);
    }
    Op22ReadHudThresholds("radiation",m_op22RadiationThresholds);
    Op22ReadHudThresholds("weight",m_op22WeightThresholds);
    Op22ReadHudThresholds("exo_charge",m_op22ExoThresholds);
}
void CUIMainIngameWnd::UpdateOp22ProfileWidgets(CActor* actor)
{
    if (!m_op22LegacyProfileWidgets) return;
    if (!actor)
    {
        ResetOp22ProfileWidgets(); return;
    }
    if (m_op22HudClock)
        m_op22HudClock->SetText(InventoryUtilities::GetGameTimeAsString(InventoryUtilities::etpTimeToMinutes).c_str());
    const float radiation = actor->conditions().GetRadiation();
    const bool detector = Op22HasRadiationDetector(*actor);
    if (m_op22RadiationBar)
        m_op22RadiationBar->SetProgressPos(detector && std::isfinite(radiation) ? 100.f*radiation : 0.f);
    if (Device.dwFrame % 5) return;
    const auto& radThresholds = m_op22RadiationThresholds;
    if (UIRadiaitionIcon)
        SetWarningIconColorUI(UIRadiaitionIcon,detector ? Op22HudWarningColor(radThresholds,radiation) : 0x00ffffff);
    if (m_op22RadiationDanger)
        m_op22RadiationDanger->Show(Op22HudDangerNext(m_op22RadiationDanger->IsShown(),radiation,detector,radThresholds));
    if (m_op22WeightWarning)
    {
        const float capacity=Op22HudWeightCapacity(*actor);
        const float total=actor->inventory().TotalWeight();
        const u32 color = std::isfinite(capacity) && capacity>0.f && std::isfinite(total) ?
            Op22HudWarningColor(m_op22WeightThresholds,total*100.f/capacity) : 0x00ffffff;
        SetWarningIconColorUI(m_op22WeightWarning,color);
    }
    if (m_op22ExoWarning)
    {
        // Original checks equipped typed exoskeleton only, including zero/absent battery.
        const auto* exo=dynamic_cast<const CExoOutfit*>(actor->GetOutfit());
        const u32 color=exo ? Op22HudWarningColor(m_op22ExoThresholds,1.f-exo->BatteryCharge()) : 0x00ffffff;
        SetWarningIconColorUI(m_op22ExoWarning,color);
    }
}
void CUIMainIngameWnd::ResetOp22ProfileWidgets()
{
    if (!m_op22LegacyProfileWidgets) return;
    if (m_op22RadiationBar) m_op22RadiationBar->SetProgressPos(0.f);
    if (m_op22RadiationDanger) m_op22RadiationDanger->Show(false);
    if (UIRadiaitionIcon) SetWarningIconColorUI(UIRadiaitionIcon,0x00ffffff);
    if (m_op22WeightWarning) SetWarningIconColorUI(m_op22WeightWarning,0x00ffffff);
    if (m_op22ExoWarning) SetWarningIconColorUI(m_op22ExoWarning,0x00ffffff);
}
void CUIMainIngameWnd::DestroyOp22ProfileWarnings()
{
    for (CUIStatic** ptr : {&m_op22WeightWarning,&m_op22ExoWarning})
    {
        if (!*ptr) continue;
        if ((*ptr)->GetParent() && m_UIIcons) m_UIIcons->RemoveWindow(*ptr);
        xr_delete(*ptr);
    }
}
void CUIMainIngameWnd::Update()
{
	CActor* pActor = Level().CurrentViewEntity() ? Level().CurrentViewEntity()->cast_actor() : nullptr;

	// NavigationHud owns the compass tick (SetActiveTarget + Update) before the generic child walk.
	if (pActor)
	{
		UpdateNavigationHud();
		UpdateBoosterIndicators(pActor->conditions().GetCurBoosterInfluences());
	}

	CUIWindow::Update();

	if (m_pMPChatWnd)
	{
		m_pMPChatWnd->Update();
	}

	if (m_pMPLogWnd)
	{
		m_pMPLogWnd->Update();
	}

    const bool op22P1Observe = Op22P1ProbeBegin(this,pActor,m_op22LegacyProfileWidgets);
    const bool op22P1DangerBefore = op22P1Observe && m_op22RadiationDanger && m_op22RadiationDanger->IsShown();
    UpdateOp22ProfileWidgets(pActor);
    if (op22P1Observe)
    {
        Op22P1ProbeInput(*pActor);
        CUIWindow* clockParent = UIZoneMap ? &UIZoneMap->Background() : nullptr;
        Op22P1ProbeWidget("clock",m_op22HudClock,clockParent,nullptr);
        Op22P1ProbeWidget("radiation_root",m_op22RadiationRoot,this,nullptr);
        Op22P1ProbeWidget("radiation_bar",m_op22RadiationBar,m_op22RadiationRoot,nullptr);
        Op22P1ProbeWidget("radiation_danger",m_op22RadiationDanger,this,nullptr);
        Op22P1ProbeWidget("radiation_icon",UIRadiaitionIcon,m_UIIcons,UIRadiaitionIcon,m_UIIcons);
        Op22P1ProbeWidget("weight",m_op22WeightWarning,m_UIIcons,m_op22WeightWarning,m_UIIcons);
        Op22P1ProbeWidget("exo",m_op22ExoWarning,m_UIIcons,m_op22ExoWarning,m_UIIcons);
        const char* clockText = m_op22HudClock ? m_op22HudClock->GetText() : nullptr;
        const char* dangerText = m_op22RadiationDanger ? m_op22RadiationDanger->GetText() : nullptr;
        Msg("~ P1_WIDGET_CONTENT seq=%u frame=%u compass=%d clock_text=%s bar_target=%.9g range_min=%.9g range_max=%.9g danger_before=%d danger_after=%d danger_text=%s",
            g_op22P1Probe.count,Device.dwFrame,IsCompassBarMode(),clockText ? clockText : "",
            m_op22RadiationBar ? m_op22RadiationBar->GetProgressPos() : 0.f,
            m_op22RadiationBar ? m_op22RadiationBar->GetRange_min() : 0.f,
            m_op22RadiationBar ? m_op22RadiationBar->GetRange_max() : 0.f,
            op22P1DangerBefore,m_op22RadiationDanger && m_op22RadiationDanger->IsShown(),dangerText ? dangerText : "");
    }
	if (!pActor)
	{
		return;
	}

	UIMotionIcon->SetPower		(pActor->conditions().GetPower()*100.0f);
	
	UpdatePickUpItem			();

	TickQuickSlotsPanelFade();
	TickQuickSlotsFx();
    if (::Op22LegacyQuickSlotsEnabled()) TickOp22QuickHudAnimations();
	
	if( Device.dwFrame % 10 )
		return;

	game_PlayerState* lookat_player = Game().local_player;
	if (Level().IsDemoPlayStarted())
	{
		lookat_player = Game().lookat_player();
	}

	if (UIPdaOnline && !(Device.dwFrame % 20) && IsGameTypeSingleCompatible())
	{
		string256				text_str;
		CPda* _pda = pActor->GetPDA();
		u32 _cn = 0;
		if (_pda && 0 != (_cn = _pda->ActiveContactsNum()))
		{
			xr_sprintf(text_str, "%d", _cn);
			UIPdaOnline->SetText(text_str);
		}
		else
		{
			UIPdaOnline->SetText("");
		}
	};

	bool b_God = ( ( IsGameTypeSingle() && psActorFlags.test(AF_GOD_MODE) ) || ( !lookat_player ) )? true : lookat_player->testFlag(GAME_PLAYER_FLAG_INVINCIBLE);
	if ( b_God )
	{
		SetWarningIconColor( ewiInvincible, 0xffffffff );
	}
	else
	{
		SetWarningIconColor( ewiInvincible, 0x00ffffff );
	}
	
	UpdateMainIndicators();

	// ewiArtefact
	if ( GameID() == eGameIDArtefactHunt )
	{
		bool b_Artefact = !!( pActor->inventory().ItemFromSlot(ARTEFACT_SLOT) );
		if ( b_Artefact )
		{
			SetWarningIconColor( ewiArtefact, 0xffffff00 );
		}
		else
		{
			SetWarningIconColor( ewiArtefact, 0x00ffffff );
		}
	}
	else if ( GameID() == eGameIDCaptureTheArtefact )
	{
		//this is a bad style... It left for backward compatibility
		//need to move this logic into UIGameCTA class
		//bool b_Artefact = (nullptr != m_pActor->inventory().ItemFromSlot(ARTEFACT_SLOT));
		game_cl_CaptureTheArtefact* cta_game = static_cast<game_cl_CaptureTheArtefact*>(&Game());
		R_ASSERT(cta_game);
		R_ASSERT(lookat_player);
		
		if ( ( pActor->ID() == cta_game->GetGreenArtefactOwnerID() ) ||
			 ( pActor->ID() == cta_game->GetBlueArtefactOwnerID()  ) )
		{
			SetWarningIconColor( ewiArtefact, 0xffff0000 );
		}
		else if ( pActor->inventory().ItemFromSlot(ARTEFACT_SLOT) ) //own artefact
		{
			SetWarningIconColor( ewiArtefact, 0xff00ff00 );
		}
		else
		{
			SetWarningIconColor(ewiArtefact, 0x00ffffff );
		}
	}

	if (!useLegacyIndicators)
		return;

	EWarningIcons i = ewiWeaponJammed;

	while (i != ewiCount)
	{
		if (i == ewiArtefact || i == ewiInvincible || (m_op22LegacyProfileWidgets && i == ewiRadiation))
		{
			i = (EWarningIcons)(i + 1);
			continue;
		}
		float value = 0;
		switch (i)
		{
			//radiation
		case ewiRadiation:
			value = pActor->conditions().GetRadiation();
			break;
		case ewiWound:
			value = pActor->conditions().BleedingSpeed();
			break;
		case ewiWeaponJammed:
		{
			u16 slot = pActor->inventory().GetActiveSlot();

			PIItem ActiveItem = pActor->inventory().ItemFromSlot(slot);
			if (CWeapon* weapon = ActiveItem ? ActiveItem->cast_weapon() : nullptr)
			{
				value = 1 - weapon->GetConditionToShow();
			}
			break;
		}
		case ewiStarvation:
			value = 1 - pActor->conditions().GetSatiety();
			break;
		case ewiPsyHealth:
			value = 1 - pActor->conditions().GetPsyHealth();
			break;
		case ewiThirst:
			value = 1 - pActor->conditions().GetThirst();
			break;
		case ewiSleepiness:
			value = 1 - pActor->conditions().GetSleepiness();
			break;
		case ewiIntoxication:
			value = 1 - pActor->conditions().GetIntoxication();
			break;
		default:
			R_ASSERT(!"Unknown type of warning icon");
		}

		xr_vector<float>::reverse_iterator	rit;

		// Сначала проверяем на точное соответсвие
		rit = std::find(m_Thresholds[i].rbegin(), m_Thresholds[i].rend(), value);

		// Если его нет, то берем последнее меньшее значение ()
		if (rit == m_Thresholds[i].rend()) {
			rit = std::find_if(m_Thresholds[i].rbegin(), m_Thresholds[i].rend(),
				[value](float threshold) { return threshold < value; });
		}
		// Минимальное и максимальное значения границы
		float min = m_Thresholds[i].front();
		float max = m_Thresholds[i].back();

		if (rit != m_Thresholds[i].rend()) {
			float v = *rit;
			SetWarningIconColor(i, color_argb(0xFF, clampr<u32>(static_cast<u32>(255 * ((v - min) / (max - min) * 2)), 0, 255),
				clampr<u32>(static_cast<u32>(255 * (2.0f - (v - min) / (max - min) * 2)), 0, 255),
				0));
		}
		else
			TurnOffWarningIcon(i);

		i = (EWarningIcons)(i + 1);
	}
}//update


void CUIMainIngameWnd::RenderQuickInfos()
{
	CActor* pActor = Level().CurrentViewEntity() ? Level().CurrentViewEntity()->cast_actor() : nullptr;
	if (!pActor)
	{
		return;
	}

	static CGameObject* LastObject = nullptr;
	const shared_str& Action = pActor->GetDefaultActionForObject();
	UIStaticQuickHelp->Show(Action);

	if (Action)
	{
		const shared_str Hint = g_pStringTable->FormatObjectHint(Action);
		// Both texts are interned as shared_str.
		if (UIStaticQuickHelp->GetText() != Hint.c_str())
		{
			UIStaticQuickHelp->SetText(Hint.c_str());
		}
	}

	if (LastObject != pActor->ObjectWeLookingAt())
	{
		UIStaticQuickHelp->ResetColorAnimation();
		LastObject = pActor->ObjectWeLookingAt();
	}
}

void CUIMainIngameWnd::ShowQuickSlotsPanel()
{
	m_quick_slots_visible = true;
	m_quick_slots_force_visible = false; // Reset force visibility to allow auto-hide
	m_quick_slots_last_interaction_time = Device.fTimeGlobal;
}

void CUIMainIngameWnd::HideQuickSlotsPanelImmediate()
{
	m_quick_slots_visible = false;
	m_quick_slots_force_visible = false;
	m_quick_slots_force_visible_by_key = false;
	m_quick_slots_alpha = 0.0f;
}

void CUIMainIngameWnd::SetQuickSlotsPanelVisible(bool visible)
{
	// Only update force_visible_by_key flag when setting to true
	// This allows us to track if panel was shown by key press
	if (visible)
	{
		m_quick_slots_force_visible = true;
		m_quick_slots_force_visible_by_key = true; // Track that visibility was set by key
		m_quick_slots_last_interaction_time = Device.fTimeGlobal;
	}
	else
	{
		// Only hide if panel was actually shown by key press
		// This prevents hiding when key binding is changed and old key is released
		if (m_quick_slots_force_visible_by_key)
		{
			m_quick_slots_force_visible = false;
			m_quick_slots_force_visible_by_key = false;
		}
	}
}

void CUIMainIngameWnd::TickQuickSlotsPanelFade()
{
	const float dt = Device.fTimeDelta;
	if (dt <= 0.0f)
	{
		return; // Protection against invalid delta time
	}

	// If auto-hide is disabled, panel is always visible
	const bool isHideQuickSlotsEnabled = HUD_IsQuickSlotsAutoHide();
	if (!isHideQuickSlotsEnabled)
	{
		m_quick_slots_alpha = 1.0f;
		m_quick_slots_visible = true;
		m_quick_slots_auto_hide_active = false;
		return;
	}

	if (!m_quick_slots_auto_hide_active && !m_quick_slots_force_visible)
	{
		m_quick_slots_visible = false;
	}
	m_quick_slots_auto_hide_active = true;

	bool should_be_visible = m_quick_slots_force_visible || m_quick_slots_visible;

	if (should_be_visible)
	{
		m_quick_slots_alpha += m_quick_slots_show_speed * dt;
		if (m_quick_slots_alpha > 1.0f)
			m_quick_slots_alpha = 1.0f;

		if (!m_quick_slots_force_visible && m_quick_slots_visible)
		{
			if ((Device.fTimeGlobal - m_quick_slots_last_interaction_time) >= m_quick_slots_hide_delay)
			{
				m_quick_slots_visible = false;
			}
		}
	}
	else
	{
		if (m_quick_slots_alpha > 0.0f)
		{
			m_quick_slots_alpha -= m_quick_slots_hide_speed * dt;
			if (m_quick_slots_alpha < 0.0f)
				m_quick_slots_alpha = 0.0f;
		}
	}
}

void CUIMainIngameWnd::ReceiveNews(GAME_NEWS_DATA* news)
{
	VERIFY(news->texture_name.size());

	CurrentGameUI()->m_pMessagesWnd->AddIconedPdaMessage(news);
	CurrentGameUI()->UpdatePda();
}

void CUIMainIngameWnd::SetWarningIconColorUI(CUIStatic* s, const u32 cl)
{
	int bOn = ( cl >> 24 );
	bool bIsShown = s->IsShown();

	if ( bOn )
	{
		s->SetTextureColor( cl );
	}

	if ( bOn && !bIsShown )
	{
		m_UIIcons->AddWindow	(s, false);
		s->Show					(true);
	}

	if ( !bOn && bIsShown )
	{
		m_UIIcons->RemoveWindow	(s);
		s->Show					(false);
	}
}

void CUIMainIngameWnd::SetWarningIconColor(EWarningIcons icon, const u32 cl)
{
	bool bMagicFlag = true;

	// Задаем цвет требуемой иконки
	switch(icon)
	{
	case ewiAll:
		bMagicFlag = false;
	case ewiWeaponJammed:
		if (UIWeaponJammedIcon && !m_ind_weapon_broken)
			SetWarningIconColorUI	(UIWeaponJammedIcon, cl);
		if (bMagicFlag) break;
	case ewiRadiation:
	{
		if (UIRadiaitionIcon)
			SetWarningIconColorUI(UIRadiaitionIcon, cl);
		if (bMagicFlag) break;
	}
	case ewiWound:
	{
		if (UIWoundIcon)
			SetWarningIconColorUI(UIWoundIcon, cl);
		if (bMagicFlag) break;
	}
	case ewiStarvation:
	{
		if (UIStarvationIcon)
			SetWarningIconColorUI(UIStarvationIcon, cl);
		if (bMagicFlag) break;	
	}
	case ewiPsyHealth:
	{
		if (UIPsyHealthIcon)
			SetWarningIconColorUI(UIPsyHealthIcon, cl);
		if (bMagicFlag) break;
	}
	case ewiInvincible:
		SetWarningIconColorUI	(UIInvincibleIcon, cl);
		if (bMagicFlag) break;
		break;
	case ewiArtefact:
	{
		SetWarningIconColorUI(UIArtefactIcon, cl);
		break;
	}
	case ewiThirst:
	{
		if (UIThirstIcon)
		{
			SetWarningIconColorUI(UIThirstIcon, cl);
		}
		if (bMagicFlag)
		{
			break;
		}
	}
	case ewiSleepiness:
	{
		if (UISleepinessIcon)
		{
			SetWarningIconColorUI(UISleepinessIcon, cl);
		}
		if (bMagicFlag)
		{
			break;
		}
	}
	case ewiIntoxication:
	{
		if (UIIntoxicationIcon)
		{
			SetWarningIconColorUI(UIIntoxicationIcon, cl);
		}
		if (bMagicFlag)
		{
			break;
		}
	}

	default:
		R_ASSERT(!"Unknown warning icon type");
	}
}

void CUIMainIngameWnd::TurnOffWarningIcon(EWarningIcons icon)
{
	SetWarningIconColor(icon, 0x00ffffff);
}

void CUIMainIngameWnd::SetFlashIconState_(EFlashingIcons type, bool enable)
{
	// Включаем анимацию требуемой иконки
	FlashingIcons_it icon = m_FlashingIcons.find(type);
	R_ASSERT2(icon != m_FlashingIcons.end(), "Flashing icon with this type not existed");
	icon->second->Show(enable);
}

void CUIMainIngameWnd::InitFlashingIcons(CUIXml* node)
{
	const char * const flashingIconNodeName = "flashing_icon";
	int staticsCount = node->GetNodesNum("", 0, flashingIconNodeName);

	CUIXmlInit xml_init;
	CUIStatic *pIcon = nullptr;
	// Пробегаемся по всем нодам и инициализируем из них статики
	for (int i = 0; i < staticsCount; ++i)
	{
		pIcon = new CUIStatic();
		xml_init.InitStatic(*node, flashingIconNodeName, i, pIcon);
		shared_str iconType = node->ReadAttrib(flashingIconNodeName, i, "type", "none");

		// Теперь запоминаем иконку и ее тип
		EFlashingIcons type = efiPdaTask;

		if		(iconType == "pda")		type = efiPdaTask;
		else if (iconType == "mail")	type = efiMail;
		else	R_ASSERT(!"Unknown type of mainingame flashing icon");

		R_ASSERT2(m_FlashingIcons.find(type) == m_FlashingIcons.end(), "Flashing icon with this type already exists");

		CUIStatic* &val	= m_FlashingIcons[type];
		val			= pIcon;

		AttachChild(pIcon);
		pIcon->Show(false);
	}
}

void CUIMainIngameWnd::DestroyFlashingIcons()
{
	for (FlashingIcons_it it = m_FlashingIcons.begin(); it != m_FlashingIcons.end(); ++it)
	{
		DetachChild(it->second);
		xr_delete(it->second);
	}

	m_FlashingIcons.clear();
}

void CUIMainIngameWnd::UpdateFlashingIcons()
{
	for (FlashingIcons_it it = m_FlashingIcons.begin(); it != m_FlashingIcons.end(); ++it)
	{
		it->second->Update();
	}
}

void CUIMainIngameWnd::AnimateContacts(bool b_snd)
{
	if (UIZoneMap && !IsCompassBarMode())
		UIZoneMap->Counter_ResetClrAnimation();

	if (!psHUD_Flags.test(HUD_MINIMAP))
		b_snd = false;
	if (b_snd)
		HUD_SOUND_ITEM::PlaySound(m_contactSnd, Fvector().set(0,0,0), 0, true);
}


void CUIMainIngameWnd::SetPickUpItem	(CInventoryItem* PickUpItem)
{
	m_pPickUpItem = PickUpItem;
}

void CUIMainIngameWnd::UpdatePickUpItem	()
{
	if (!m_pPickUpItem || !Level().CurrentViewEntity() || !Level().CurrentViewEntity()->cast_actor()) 
	{
		UIPickUpItemIcon->Show(false);
		return;
	};

	shared_str sect_name = m_pPickUpItem->object().cNameSect();
	InventoryIconParams icons_struct = GetInventoryIconParams(sect_name.c_str());
	const bool enable3DIcons = EngineExternal()[EEngineExternalGame::Enable3DIcons];
	if (enable3DIcons)
	{
		UIPickUpItemIcon->SetIconVisual(m_pPickUpItem->GetIconVisualName());
		UIPickUpItemIcon->SetXYZ(icons_struct._3d_static_rotate);
		UIPickUpItemIcon->SetScaleFactor(icons_struct._3d_static_scale);
		UIPickUpItemIcon->SetIconOffset(icons_struct.IconOffset);
		CopyItemIconBones(*UIPickUpItemIcon, *m_pPickUpItem);
	}
	else
		UIPickUpItemIcon->SetVisual(nullptr);

	bool isRaster = !(pSettings->line_exist(sect_name, kUIConfigField_InventoryVectorIcon));

	int m_iGridWidth = icons_struct.inv_grid_width;
	int m_iGridHeight = icons_struct.inv_grid_height;
	int m_iXPos = icons_struct.inv_grid_x;
	int m_iYPos = icons_struct.inv_grid_y;

	float scaleIcon = m_pPickUpItem->ScaleIcon;

	UIPickUpItemIcon->SetShader(GetEquipmentIconsShader(m_pPickUpItem->IconsTexture.c_str()));

	float scale_x = m_iPickUpItemIconWidth /
		float(m_iGridWidth * INV_GRID_WIDTH(scaleIcon));
	float scale_y = m_iPickUpItemIconHeight /
		float(m_iGridHeight * INV_GRID_HEIGHT(scaleIcon));

	scale_x = (scale_x > 1) ? 1.0f : scale_x;
	scale_y = (scale_y > 1) ? 1.0f : scale_y;

	if (scaleIcon > 1.0f)
	{
		scale_x = m_iPickUpItemIconWidth /
			(m_iGridWidth * INV_GRID_WIDTH(scaleIcon) / 2);
		scale_y = m_iPickUpItemIconHeight /
			(m_iGridHeight * INV_GRID_HEIGHT(scaleIcon) / 2);

		scale_x = (scale_x > 1) ? 0.5f : scale_x / 2;
		scale_y = (scale_y > 1) ? 0.5f : scale_y / 2;
	}

	float scale = scale_x < scale_y ? scale_x : scale_y;
	Frect texture_rect = {};

	//properties used by inventory menu
	if (isRaster)
	{
		const ui_shader& ui_shader = GetEquipmentIconsShader(icons_struct.icons_texture);
		UIPickUpItemIcon->SetShader(ui_shader);

		texture_rect.lt.set(m_iXPos * INV_GRID_WIDTH(scaleIcon), m_iYPos * INV_GRID_HEIGHT(scaleIcon));
		texture_rect.rb.set(m_iGridWidth * INV_GRID_WIDTH(scaleIcon), m_iGridHeight * INV_GRID_HEIGHT(scaleIcon));
		texture_rect.rb.add(texture_rect.lt);
	}
	else
	{
		float fRequestedWidth = m_iGridWidth * INV_GRID_WIDTH(scaleIcon) * scale * UI().get_current_kx();
		float fRequestedHeight = m_iGridHeight * INV_GRID_HEIGHT(scaleIcon) * scale;

		Fvector2 vRealWH;
		UI().ClientToScreenScaled(vRealWH, fRequestedWidth, fRequestedHeight);

		xr_string_view iconSubpath{};
		if (pSettings->line_exist(sect_name, kUIConfigField_InventoryVectorIcon))
			iconSubpath = pSettings->r_string(sect_name, kUIConfigField_InventoryVectorIcon);

		CUIVectorBinding::ApplyVectorPathToStatic(*UIPickUpItemIcon, iconSubpath, vRealWH.x, vRealWH.y, {});
		texture_rect = UIPickUpItemIcon->GetTextureRect();
	}

	UIPickUpItemIcon->GetStaticItem()->SetTextureRect(texture_rect);
	UIPickUpItemIcon->SetWidth(m_iGridWidth * INV_GRID_WIDTH(scaleIcon) * scale * UI().get_current_kx());
	UIPickUpItemIcon->SetHeight(m_iGridHeight * INV_GRID_HEIGHT(scaleIcon) * scale);
	UIPickUpItemIcon->SetWndPos(Fvector2().set(m_iPickUpItemIconX + (m_iPickUpItemIconWidth - UIPickUpItemIcon->GetWidth()) / 2.0f,
		m_iPickUpItemIconY + (m_iPickUpItemIconHeight - UIPickUpItemIcon->GetHeight()) / 2.0f));
	UIPickUpItemIcon->SetTextureColor(color_rgba(255, 255, 255, 192));

	UIPickUpItemIcon->SetStretchTexture(true);
	UIPickUpItemIcon->Show(true);
};

void CUIMainIngameWnd::OnConnected()
{
	if (UIZoneMap && !IsCompassBarMode())
		UIZoneMap->SetupCurrentMap();
	if ( m_ui_hud_states )
	{
		m_ui_hud_states->on_connected();
	}
}

void CUIMainIngameWnd::OnSectorChanged(int sector)
{
	if (UIZoneMap && !IsCompassBarMode())
		UIZoneMap->OnSectorChanged(sector);
}

void CUIMainIngameWnd::reset_ui()
{
    ResetOp22ProfileWidgets();
    // Animation is transient acknowledgement, never imported from a save.
    for (auto& entry : m_op22QuickHudSlots)
    {
        entry.blinkActive = false;
        entry.blinkSection = nullptr;
        if (entry.icon) entry.icon->SetTextureColor(entry.baseTint);
        if (entry.frame)
            if (auto* frameTexture = entry.frame->ui_cast_texture_owner())
                frameTexture->SetTextureColor(0xffffffffu);
    }
	m_pPickUpItem					= nullptr;
	UIMotionIcon->ResetVisibility	();
	if (m_ui_hud_states)
	{
		m_ui_hud_states->reset_ui();
	}
	if (IsCompassBarActive())
	{
		UICompassBar->Reset();
	}
}

void CUIMainIngameWnd::ShowZoneMap(bool status)
{
	if (IsCompassBarActive())
	{
		UICompassBar->SetHudVisible(status);
	}
	else if (UIZoneMap)
	{
		UIZoneMap->visible = status;
	}
}

void CUIMainIngameWnd::DrawZoneMap()
{
	DrawNavigationHud();
}

void CUIMainIngameWnd::UpdateZoneMap()
{
	UpdateNavigationHud();
}

void CUIMainIngameWnd::UpdateMainIndicators()
{
	CActor* pActor = Level().CurrentViewEntity() ? Level().CurrentViewEntity()->cast_actor() : nullptr;
	if (!pActor)
	{
		return;
	}

	UpdateQuickSlots();
	if (IsGameTypeSingleCompatible())
		CurrentGameUI()->PdaMenu()->UpdateRankingWnd();

	u8 flags = 0;
	flags |= LA_CYCLIC;
	flags |= LA_ONLYALPHA;
	flags |= LA_TEXTURECOLOR;
	const bool isBurning = pActor->HudAnimator() && pActor->HudAnimator()->BurnAnimator() && pActor->IsActorBurning();
// Burning icon
	if (m_ind_burning)
	{
		if (!isBurning)
		{
			m_ind_burning->Show(false);
			m_ind_burning->ResetColorAnimation();
		}
		else
		{
			m_ind_burning->Show(true);
			const float burning = pActor->conditions().BurningSpeed();
			if (burning < 0.25f)
			{
				m_ind_burning->InitTexture("ui_inGame2_circle_burning_green");
				m_ind_burning->SetColorAnimation("ui_slow_blinking_alpha", flags);
			}
			else if (burning < 0.5f)
			{
				m_ind_burning->InitTexture("ui_inGame2_circle_burning_yellow");
				m_ind_burning->SetColorAnimation("ui_medium_blinking_alpha", flags);
			}
			else if (burning < 0.75f)
			{
				m_ind_burning->InitTexture("ui_inGame2_circle_burning_orange");
				m_ind_burning->SetColorAnimation("ui_fast_blinking_alpha", flags);
			}
			else
			{
				m_ind_burning->InitTexture("ui_inGame2_circle_burning_red");
				m_ind_burning->SetColorAnimation("ui_fast_blinking_alpha", flags);
			}
		}
	}
// Bleeding icon
	float bleeding = pActor->conditions().BleedingSpeed();
	if (m_ind_bleeding)
	{
		const bool showBurningAsBleeding = isBurning && !m_ind_burning;
		if (!showBurningAsBleeding && fis_zero(bleeding, EPS))
		{
			m_ind_bleeding->Show(false);
			m_ind_bleeding->ResetColorAnimation();
		}
		else
		{
			m_ind_bleeding->Show(true);

			u32 texColor = m_ind_bleeding->GetTextureColor();
			_color casted(texColor);

			if (showBurningAsBleeding)
			{
				m_ind_bleeding->InitTexture("ui_gunsl_inGame2_circle_fire");
				m_ind_bleeding->SetColorAnimation("ui_fast_blinking_alpha", flags);
			}
			else if (bleeding < 0.35f)
			{
				if (!m_ind_bleeding_svg_inited)
				{
					m_ind_bleeding->InitTexture("ui_inGame2_circle_bloodloose_green");
				}
				else
				{
					casted.r = 0.0f;
					casted.g = 100.0f / 255.0f;
					casted.b = 0.0f;
					
					m_ind_bleeding->SetTextureColor(casted.get());
				}

				m_ind_bleeding->SetColorAnimation("ui_slow_blinking_alpha", flags);
			}
			else if (bleeding < 0.7f)
			{
				if (!m_ind_bleeding_svg_inited)
				{
					m_ind_bleeding->InitTexture("ui_inGame2_circle_bloodloose_yellow");
				}
				else
				{
					casted.r = 180.0f / 255.0f;
					casted.g = 100.0f / 255.0f;
					casted.b = 0.0f;

					m_ind_bleeding->SetTextureColor(casted.get());
				}

				m_ind_bleeding->SetColorAnimation("ui_medium_blinking_alpha", flags);
			}
			else
			{
				if (!m_ind_bleeding_svg_inited)
				{
					m_ind_bleeding->InitTexture("ui_inGame2_circle_bloodloose_red");
				}
				else
				{
					casted.r = 200.0f / 255.0f;
					casted.g = 0.0f;
					casted.b = 0.0f;

					m_ind_bleeding->SetTextureColor(casted.get());
				}
				m_ind_bleeding->SetColorAnimation("ui_fast_blinking_alpha", flags);
			}
		}
	}
// Radiation icon
	float radiation = pActor->conditions().GetRadiation();
	if (m_ind_radiation)
	{
		if (fis_zero(radiation, EPS))
		{
			m_ind_radiation->Show(false);
			m_ind_radiation->ResetColorAnimation();
		}
		else
		{
			m_ind_radiation->Show(true);
			if (radiation < 0.35f)
			{
				m_ind_radiation->InitTexture("ui_inGame2_circle_radiation_green");
				m_ind_radiation->SetColorAnimation("ui_slow_blinking_alpha", flags);
			}
			else if (radiation < 0.7f)
			{
				m_ind_radiation->InitTexture("ui_inGame2_circle_radiation_yellow");
				m_ind_radiation->SetColorAnimation("ui_medium_blinking_alpha", flags);
			}
			else
			{
				m_ind_radiation->InitTexture("ui_inGame2_circle_radiation_red");
				m_ind_radiation->SetColorAnimation("ui_fast_blinking_alpha", flags);
			}
		}
	}
// Psy icon
	float psy = 1 - pActor->conditions().GetPsyHealth();
	if (m_ind_psy)
	{
		if (fis_zero(psy, EPS))
		{
			m_ind_psy->Show(false);
			m_ind_psy->ResetColorAnimation();
		}
		else
		{
			m_ind_psy->Show(true);
			if (psy < 0.35f)
			{
				m_ind_psy->InitTexture("ui_inGame2_circle_psy_green");
				m_ind_psy->SetColorAnimation("ui_slow_blinking_alpha", flags);
			}
			else if (psy < 0.7f)
			{
				m_ind_psy->InitTexture("ui_inGame2_circle_psy_yellow");
				m_ind_psy->SetColorAnimation("ui_medium_blinking_alpha", flags);
			}
			else
			{
				m_ind_psy->InitTexture("ui_inGame2_circle_psy_red");
				m_ind_psy->SetColorAnimation("ui_fast_blinking_alpha", flags);
			}
		}
	}

	auto UpdateAddictionIconLambda = [](CUIStatic* Icon, float Value, float Critical, std::array<const char*, 3> NameArray)
	{
		if (Icon == nullptr)
		{
			return;
		}

		const float AddictionKoef = (Value - Critical) / (Value >= Critical ? 1 - Critical : Critical);
		bool IsVisible = AddictionKoef < 0.5f;

		Icon->Show(IsVisible);
		
		if (IsVisible)
		{
			Icon->InitTexture(AddictionKoef > 0.0f ? NameArray[0] : (AddictionKoef > -0.5f ? NameArray[1] : NameArray[2]));
		}
	};

	// Satiety icon
	UpdateAddictionIconLambda
	(
		m_ind_starvation,
		pActor->conditions().GetSatiety(),
		pActor->conditions().SatietyCritical(),
		{ "ui_inGame2_circle_hunger_green", "ui_inGame2_circle_hunger_yellow", "ui_inGame2_circle_hunger_red" }
	);

	// Thirst icon
	const static bool EnableThirst = EngineExternal()[EEngineExternalGame::EnableThirst];
	if (EnableThirst)
	{
		UpdateAddictionIconLambda
		(
			m_ind_thirst,
			pActor->conditions().GetThirst(),
			pActor->conditions().ThirstCritical(),
			{ "ui_inGame2_circle_thirst_green", "ui_inGame2_circle_thirst_yellow", "ui_inGame2_circle_thirst_red" }
		);
	}

	// Sleepiness icon
	const static bool EnableSleepiness = EngineExternal()[EEngineExternalGame::EnableSleepiness];
	if (EnableSleepiness)
	{
		UpdateAddictionIconLambda
		(
			m_ind_sleepiness,
			pActor->conditions().GetSleepiness(),
			pActor->conditions().SleepinessCritical(),
			{ "ui_inGame2_circle_sleepiness_green", "ui_inGame2_circle_sleepiness_yellow", "ui_inGame2_circle_sleepiness_red" }
		);
	}

	// Intoxication icon (meter grows up, same visibility pattern as radiation)
	const static bool EnableMedIntoxication = EngineExternal()[EEngineExternalGame::EnableMedIntoxication];
	if (EnableMedIntoxication && m_ind_intoxication)
	{
		float intoxication = pActor->conditions().GetIntoxication();
		if (intoxication <= 0.05f)
		{
			m_ind_intoxication->Show(false);
			m_ind_intoxication->ResetColorAnimation();
		}
		else
		{
			m_ind_intoxication->Show(true);
			if (intoxication < 0.35f)
			{
				m_ind_intoxication->InitTexture("ui_inGame2_circle_toxic_green");
				m_ind_intoxication->SetColorAnimation("ui_slow_blinking_alpha", flags);
			}
			else if (intoxication < 0.7f)
			{
				m_ind_intoxication->InitTexture("ui_inGame2_circle_toxic_yellow");
				m_ind_intoxication->SetColorAnimation("ui_medium_blinking_alpha", flags);
			}
			else
			{
				m_ind_intoxication->InitTexture("ui_inGame2_circle_toxic_red");
				m_ind_intoxication->SetColorAnimation("ui_fast_blinking_alpha", flags);
			}
		}
	}

// Armor broken icon
	CCustomOutfit* outfit = pActor->GetOutfit();
	if (m_ind_outfit_broken)
	{
		m_ind_outfit_broken->Show(false);
		if (outfit)
		{
			float condition = outfit->GetCondition();
			if (condition < 0.75f)
			{
				m_ind_outfit_broken->Show(true);
				if (condition > 0.5f)
					m_ind_outfit_broken->InitTexture("ui_inGame2_circle_Armorbroken_green");
				else if (condition > 0.25f)
					m_ind_outfit_broken->InitTexture("ui_inGame2_circle_Armorbroken_yellow");
				else
					m_ind_outfit_broken->InitTexture("ui_inGame2_circle_Armorbroken_red");
			}
		}
	}
// Helmet broken icon
	if (m_ind_helmet_broken)
	{
		CHelmet* helmet = pActor->GetHelmet();
		m_ind_helmet_broken->Show(false);
		if (helmet)
		{
			float condition = helmet->GetCondition();
			if (condition < 0.75f)
			{
				m_ind_helmet_broken->Show(true);
				if (condition > 0.5f)
					m_ind_helmet_broken->InitTexture("ui_inGame2_circle_Helmetbroken_green");
				else if (condition > 0.25f)
					m_ind_helmet_broken->InitTexture("ui_inGame2_circle_Helmetbroken_yellow");
				else
					m_ind_helmet_broken->InitTexture("ui_inGame2_circle_Helmetbroken_red");
			}
		}
	}
// Weapon broken icon
	if (m_ind_weapon_broken)
	{
		u16 slot = pActor->inventory().GetActiveSlot();
		m_ind_weapon_broken->Show(false);
		if (IsSidearmOrPrimaryPhysicalSlot(slot))
		{
			PIItem item_from_slot = pActor->inventory().ItemFromSlot(slot);
			CWeapon* weapon = item_from_slot ? item_from_slot->cast_weapon() : nullptr;
			if (weapon)
			{
				float condition = weapon->GetCondition();
				float start_misf_cond = weapon->GetMisfireStartCondition();
				float end_misf_cond = weapon->GetMisfireEndCondition();
				if (condition < start_misf_cond)
				{
					m_ind_weapon_broken->Show(true);
					if (condition > (start_misf_cond + end_misf_cond) / 2)
						m_ind_weapon_broken->InitTexture("ui_inGame2_circle_Gunbroken_green");
					else if (condition > end_misf_cond)
						m_ind_weapon_broken->InitTexture("ui_inGame2_circle_Gunbroken_yellow");
					else
						m_ind_weapon_broken->InitTexture("ui_inGame2_circle_Gunbroken_red");
				}
			}
		}
	}
// Overweight icon
    // Authored scroll warning replaces only the matching modern overweight icon.
    if (m_ind_overweight && m_op22WeightWarning) m_ind_overweight->Show(false);
	if (m_ind_overweight && !m_op22WeightWarning)
	{
		float cur_weight = pActor->inventory().TotalWeight();
		float max_weight = pActor->MaxWalkWeight();
		m_ind_overweight->Show(false);
		if (cur_weight >= max_weight - 10.0f && IsGameTypeSingleCompatible())
		{
			m_ind_overweight->Show(true);
			if (cur_weight > max_weight)
				m_ind_overweight->InitTexture("ui_inGame2_circle_Overweight_red");
			//else if(cur_weight>max_weight-10.0f)
			//	m_ind_overweight->InitTexture("ui_inGame2_circle_Overweight_yellow");
			else
				m_ind_overweight->InitTexture("ui_inGame2_circle_Overweight_yellow");
		}
	}
// Overvolume icon
	if (m_ind_overvolume)
	{
		m_ind_overvolume->Show(false);
		const CInventoryVolumeSystem& volumeSystem = CInventoryVolumeSystem::Get();
		if (volumeSystem.IsEnabled() && IsGameTypeSingleCompatible())
		{
			const float overload = volumeSystem.GetOverloadFactor(*pActor);
			if (overload >= 0.9f)
			{
				m_ind_overvolume->Show(true);
				if (overload >= 1.25f)
					m_ind_overvolume->InitTexture("ui_inGame2_circle_overvolume_red");
				else if (overload >= 1.0f)
					m_ind_overvolume->InitTexture("ui_inGame2_circle_overvolume_orange");
				else
					m_ind_overvolume->InitTexture("ui_inGame2_circle_overvolume_yellow");
			}
		}
	}
}

namespace
{
// Original CUIQuickSlot FUN_1805f6660: first actual keyboard binding,
// secondary fallback, red N/B for unbound. Never use modern slot action IDs.
const _keyboard* Op22QuickHudKeyboard(int index)
{
    static constexpr EGameActions actions[] = {kOP22_USE_QUICK_SLOT0, kOP22_USE_QUICK_SLOT1,
        kOP22_USE_QUICK_SLOT2, kOP22_USE_QUICK_SLOT3, kOP22_USE_QUICK_SLOT4};
    if (index < 0 || index >= int(std::size(actions))) return nullptr;
    const auto& binding = g_key_bindings[actions[index]];
    return binding.m_keyboard[0] ? binding.m_keyboard[0] : binding.m_keyboard[1];
}

bool Op22QuickHudLoadIcon(CUIStatic& icon, const shared_str& section, float maxWidth, float maxHeight)
{
    const char* name = section.c_str();
    if (!name || !*name || !pSettings || !pSettings->section_exist(name)) return false;
    for (const char* key : {"inv_grid_x", "inv_grid_y", "inv_grid_width", "inv_grid_height"})
        if (!pSettings->line_exist(name, key)) return false;
    const float x = pSettings->r_float(name, "inv_grid_x");
    const float y = pSettings->r_float(name, "inv_grid_y");
    const float w = pSettings->r_float(name, "inv_grid_width");
    const float h = pSettings->r_float(name, "inv_grid_height");
    const float scale = READ_IF_EXISTS(pSettings, r_float, name, "inv_scale", 1.f);
    if (!std::isfinite(x) || !std::isfinite(y) || !std::isfinite(w) || !std::isfinite(h) ||
        !std::isfinite(scale) || x < 0.f || y < 0.f || w < 1.f || h < 1.f || scale <= 0.f ||
        maxWidth <= 0.f || maxHeight <= 0.f) return false;
    Frect uv;
    uv.lt.set(x * INV_GRID_WIDTH(scale), y * INV_GRID_HEIGHT(scale));
    uv.rb.set(uv.lt.x + w * INV_GRID_WIDTH(scale), uv.lt.y + h * INV_GRID_HEIGHT(scale));
    if (!std::isfinite(uv.x1) || !std::isfinite(uv.x2) || !std::isfinite(uv.y1) ||
        !std::isfinite(uv.y2) || uv.width() <= 0.f || uv.height() <= 0.f) return false;
    const float factor = std::min(maxWidth / uv.width(), maxHeight / uv.height());
    const Fvector2 size = Fvector2().set(uv.width() * factor, uv.height() * factor);
    icon.SetWndSize(size);
    icon.SetShader(GetEquipmentIconsShader(READ_IF_EXISTS(pSettings, r_string, name, "icons_texture", nullptr)));
    icon.SetTextureRect(uv);
    icon.SetStretchTexture(true);
    icon.TextureOn();
    return true;
}
}

void CUIMainIngameWnd::InitOp22QuickHud(CUIXml& uiXml)
{
    static_assert(Op22QuickHudCount == CActor::Op22QuickSlotCount);
    constexpr const char* panelPath = "op22_quickslots_panel";
    if (m_op22QuickHudPanel || !uiXml.NavigateToNode(panelPath, 0) ||
        !uiXml.NavigateToNode("op22_quickslots_panel:slot", 0) ||
        !uiXml.NavigateToNode("op22_quickslots_panel:slot:icon", 0) ||
        !uiXml.NavigateToNode("op22_quickslots_panel:slot:label_key", 0) ||
        !uiXml.NavigateToNode("op22_quickslots_panel:slot:label_count", 0)) return;
    m_op22QuickHudCellWidth = uiXml.ReadAttribFlt(panelPath, 0, "cell_width", 0.f);
    m_op22QuickHudCellHeight = uiXml.ReadAttribFlt(panelPath, 0, "cell_height", 0.f);
    m_op22QuickHudIndent = uiXml.ReadAttribFlt(panelPath, 0, "indent", 0.f);
    const float panelWidth = uiXml.ReadAttribFlt(panelPath, 0, "width", 0.f);
    const float fullWidth = m_op22QuickHudCellWidth * Op22QuickHudCount + m_op22QuickHudIndent * (Op22QuickHudCount - 1);
    // Original profiles deliberately allow 8 logical px of slot indentation
    // beyond nominal panel width (4 each side), keeping center alignment.
    const bool originalOverflow = LegacyUIProfilesEnabled() && Op22HudProfiles().Enabled() &&
        m_op22QuickHudIndent == 2.f && panelWidth == m_op22QuickHudCellWidth * Op22QuickHudCount;
    if (m_op22QuickHudCellWidth < 16.f || m_op22QuickHudCellHeight < 16.f || m_op22QuickHudIndent < 0.f ||
        !std::isfinite(fullWidth) || !std::isfinite(panelWidth) ||
        (fullWidth > panelWidth && !originalOverflow)) return;
    auto* panel = new CUIWindow();
    if (!CUIXmlInit::InitWindow(uiXml, panelPath, 0, panel, false)) { xr_delete(panel); return; }
    AttachChild(panel);
    panel->SetAutoDelete(true);
    panel->Show(false);
    m_op22QuickHudPanel = panel;
    // Original frame texture is registered in OP ui_common.xml. Missing skin
    // frame in another texture set must not prevent functional icons/labels.
    bool frameTextureAvailable = true;
    for (const char* suffix : {"back", "l", "r", "t", "b", "lt", "rt", "lb", "rb"})
    {
        string64 id;
        xr_sprintf(id, "ui_frame_qs_%s", suffix);
        frameTextureAvailable = frameTextureAvailable && CUITextureMaster::ItemExist(shared_str(id));
    }
    for (auto& entry : m_op22QuickHudSlots)
    {
        if (frameTextureAvailable)
            entry.frame = UIHelper::CreateFrameWindow(uiXml, "op22_quickslots_panel:slot", panel, false);
        if (!entry.frame)
        {
            auto* frame = new CUIWindow();
            if (!CUIXmlInit::InitWindow(uiXml, "op22_quickslots_panel:slot", 0, frame, false))
            { xr_delete(frame); return; }
            panel->AttachChild(frame);
            frame->SetAutoDelete(true);
            entry.frame = frame;
        }
        entry.icon = UIHelper::CreateStatic(uiXml, "op22_quickslots_panel:slot:icon", entry.frame, false);
        entry.key = UIHelper::CreateStatic(uiXml, "op22_quickslots_panel:slot:label_key", entry.frame, false);
        entry.count = UIHelper::CreateStatic(uiXml, "op22_quickslots_panel:slot:label_count", entry.frame, false);
        if (!entry.icon || !entry.key || !entry.count) return; // panel still hidden; no partial display
        entry.frame->SetWndSize(Fvector2().set(m_op22QuickHudCellWidth, m_op22QuickHudCellHeight));
        entry.icon->Show(false);
        entry.count->Show(false);
        entry.frame->Show(false);
    }
    m_op22QuickHudReady = true;
}

void CUIMainIngameWnd::Op22NotifyQuickSlotUse(u8 index, const shared_str& section)
{
    if (!m_op22QuickHudReady || !m_op22QuickHudPanel || index >= Op22QuickHudCount ||
        !section.size() || !g_pGameLevel) return;
    CObject* current = Level().CurrentViewEntity();
    CActor* actor = current ? current->cast_actor() : nullptr;
    if (!actor || !actor->g_Alive() || !actor->Op22LegacyQuickSlotsEnabled() ||
        actor->Op22QuickSlotSection(index) != section) return;
    // Original CUIQuickSlot FUN_1805f6c80: accept the exact successfully used
    // reference, snapshot current configured duration, restart on every use.
    auto& entry = m_op22QuickHudSlots[index];
    entry.blinkSection = section;
    entry.blinkStart = Device.dwTimeContinual;
    entry.blinkDuration = static_cast<u32>(std::clamp(g_op22QuickHudAnimTime, 0, 8000));
    entry.blinkActive = true;
}

void CUIMainIngameWnd::UpdateOp22QuickHud()
{
    if (!m_op22QuickHudReady || !m_op22QuickHudPanel) return;
    CObject* current = Level().CurrentViewEntity();
    CActor* actor = current ? current->cast_actor() : nullptr;
    if (!actor || !actor->g_Alive() || !actor->Op22LegacyQuickSlotsEnabled() ||
        !g_op22QuickHudFlags.test(Op22QuickHudVisible))
    { m_op22QuickHudPanel->Show(false); return; }
    std::array<shared_str, Op22QuickHudCount> sections{};
    std::array<u32, Op22QuickHudCount> counts{};
    const bool showUnassigned = g_op22QuickHudFlags.test(Op22QuickHudEmptyVisible);
    int visible = 0;
    for (int i = 0; i < Op22QuickHudCount; ++i)
    {
        sections[i] = actor->Op22QuickSlotSection(u8(i));
        if (sections[i].size() || showUnassigned) ++visible;
    }
    if (!visible) { m_op22QuickHudPanel->Show(false); return; }
    // Original FUN_1805f67e0 counts matching ruck objects regardless of
    // usefulness (distinct from the backend selecting a useful one for use).
    // Inspect only actual native owned items; never count section proxies.
    auto& inventory = actor->inventory();
    for (PIItem item : inventory.m_ruck)
    {
        if (!item || item->m_pInventory != &inventory || item->is_helper_item()) continue;
        auto* object = item->cast_game_object();
        if (!object || object->H_Parent() != actor || object->getDestroy() || object->object_removed()) continue;
        for (int i = 0; i < Op22QuickHudCount; ++i)
            if (sections[i].size() && object->cNameSect() == sections[i]) ++counts[i];
    }
    // Original panel rebuild reflows only shown references; root XML center
    // alignment, horizontal. Existing unrelated HUD controls stay fixed.
    float x = (m_op22QuickHudPanel->GetWidth() - visible * m_op22QuickHudCellWidth -
               (visible - 1) * m_op22QuickHudIndent) * .5f;
    for (int i = 0; i < Op22QuickHudCount; ++i)
    {
        auto& entry = m_op22QuickHudSlots[i];
        const bool assigned = sections[i].size() != 0;
        const bool show = assigned || showUnassigned;
        entry.frame->Show(show);
        if (!show) continue;
        entry.frame->SetWndPos(Fvector2().set(x, 0.f));
        x += m_op22QuickHudCellWidth + m_op22QuickHudIndent;
        if (entry.section != sections[i])
        {
            entry.section = sections[i];
            entry.iconReady = assigned && Op22QuickHudLoadIcon(*entry.icon, sections[i],
                m_op22QuickHudCellWidth - 8.f, m_op22QuickHudCellHeight - 14.f);
            if (entry.iconReady)
                entry.icon->SetWndPos(Fvector2().set((m_op22QuickHudCellWidth - entry.icon->GetWidth()) * .5f,
                    (m_op22QuickHudCellHeight - entry.icon->GetHeight()) * .5f));
        }
        const _keyboard* keyboard = Op22QuickHudKeyboard(i);
        const char* caption = keyboard ? keyboard->GetDisplayName() : nullptr;
        const bool bound = caption && *caption;
        entry.key->SetText(bound ? caption : "N/B");
        entry.key->SetTextColor(bound ? color_rgba(0,255,0,255) : color_rgba(255,0,0,255));
        entry.icon->Show(assigned && entry.iconReady);
        entry.baseTint = counts[i] ? color_rgba(255,255,255,255) : color_rgba(255,100,100,255);
        entry.count->Show(assigned);
        if (assigned)
        {
            string32 count;
            xr_sprintf(count, "%u", counts[i]);
            entry.count->SetText(count);
        }
    }
    m_op22QuickHudPanel->Show(true);
    // Count/section refresh is currently every ten frames. Apply the new
    // base tint now; the normal HUD tick handles smooth animation each frame.
    TickOp22QuickHudAnimations();
}

void CUIMainIngameWnd::TickOp22QuickHudAnimations()
{
    if (!m_op22QuickHudReady || !m_op22QuickHudPanel || !g_pGameLevel) return;
    CObject* current = Level().CurrentViewEntity();
    CActor* actor = current ? current->cast_actor() : nullptr;
    if (!actor || !actor->g_Alive() || !actor->Op22LegacyQuickSlotsEnabled()) return;
    const u32 now = Device.dwTimeContinual;
    CLAItem* curve = nullptr;
    bool lookedUpCurve = false;
    for (u8 i = 0; i < Op22QuickHudCount; ++i)
    {
        auto& entry = m_op22QuickHudSlots[i];
        // Unsigned elapsed comparison retains the original strict > deadline
        // rule across the 32-bit continual-clock wrap. A changed reference is
        // not an acknowledgement of the old one.
        if (entry.blinkActive && (actor->Op22QuickSlotSection(i) != entry.blinkSection ||
            u32(now - entry.blinkStart) > entry.blinkDuration))
        {
            entry.blinkActive = false;
            entry.blinkSection = nullptr;
        }
        if (!entry.frame || !entry.icon) continue;
        const bool ready = entry.iconReady && entry.section.size();
        u32 tint = entry.baseTint;
        bool animating = false;
        // Original ui_slow_blinking uses the continual clock's absolute phase
        // (not trigger-relative), assigning sampled alpha to icon and frame,
        // leaving keyboard and count labels alone. Use the actual asset.
        if (entry.blinkActive && ready && entry.section == entry.blinkSection)
        {
            if (!lookedUpCurve)
            {
                curve = LALib.FindItem("ui_slow_blinking");
                lookedUpCurve = true;
            }
            if (curve && std::isfinite(curve->fFPS) && curve->fFPS > 0.f &&
                curve->iFrameCount > 0 && !curve->Keys.empty() && curve->Keys.begin()->first == 0)
            {
                int animationFrame = 0;
                const u32 sample = curve->CalculateBGR(float(now) / 1000.f, animationFrame);
                tint = (tint & 0x00ffffffu) | (sample & 0xff000000u);
                animating = true;
            }
        }
        if (ready) entry.icon->SetTextureColor(tint);
        // Restore full normal frame alpha after the deadline rather than leave
        // the original final sampled frame tint stranded until a UI rebuild.
        if (auto* frameTexture = entry.frame->ui_cast_texture_owner())
            frameTexture->SetTextureColor(animating ? tint : 0xffffffffu);
    }
}

void CUIMainIngameWnd::UpdateQuickSlots()
{
    if (::Op22LegacyQuickSlotsEnabled())
    {
        UpdateOp22QuickHud();
        return;
    }
    if (m_op22QuickHudPanel) m_op22QuickHudPanel->Show(false);
	string32 tmp{};
	const char* str = g_pStringTable->translate("quick_use_str_1").c_str();
	xr_strcpy(tmp, sizeof(tmp), str);
	if (tmp[2] == ',')
		tmp[1] = '\0';
	if (m_QuickSlotText1)
		m_QuickSlotText1->SetTextST(tmp);

	str = g_pStringTable->translate("quick_use_str_2").c_str();
	xr_strcpy(tmp, sizeof(tmp), str);
	if (tmp[2] == ',')
		tmp[1] = '\0';
	if (m_QuickSlotText2)
		m_QuickSlotText2->SetTextST(tmp);

	str = g_pStringTable->translate("quick_use_str_3").c_str();
	xr_strcpy(tmp, sizeof(tmp), str);
	if (tmp[2] == ',')
		tmp[1] = '\0';
	if (m_QuickSlotText3)
		m_QuickSlotText3->SetTextST(tmp);

	str = g_pStringTable->translate("quick_use_str_4").c_str();
	xr_strcpy(tmp, sizeof(tmp), str);
	if (tmp[2] == ',')
		tmp[1] = '\0';
	if (m_QuickSlotText4)
		m_QuickSlotText4->SetTextST(tmp);

	CActor* pActor = Level().CurrentViewEntity() ? Level().CurrentViewEntity()->cast_actor() : nullptr;
	if (!pActor)
	{
		return;
	}

	// If hide quick slots option is disabled, panel is always visible
	const bool isHideQuickSlotsEnabled = HUD_IsQuickSlotsAutoHide();
	bool should_show_panel = (!isHideQuickSlotsEnabled) || m_quick_slots_force_visible || m_quick_slots_visible;

	int i = -1;
	for (const auto& slot : m_quick_slots_icons)
	{
		++i;
		CUIWindow* finded_child = slot->FindChild("counter");
		if (CUIStatic* wnd = finded_child != nullptr ? finded_child->ui_cast_static() : nullptr)
		{
			shared_str item_name = g_quick_use_slots[i];
			CUIHudQuickSlotFx* fx = i < (int)QuickSlotFx.size() ? &QuickSlotFx[i] : nullptr;
			if (item_name.size())
			{
				const bool enable3DIcons = EngineExternal()[EEngineExternalGame::Enable3DIcons];
				if (!fx || !fx->IsIconCached(item_name, enable3DIcons))
				{
					InventoryIconParams icons_struct = GetInventoryIconParams(item_name.c_str());
					if (enable3DIcons)
					{
						slot->SetIconVisual(icons_struct._3d_static_visual);
						slot->SetXYZ(icons_struct._3d_static_rotate);
						slot->SetScaleFactor(icons_struct._3d_static_scale);
						slot->SetIconOffset(icons_struct.IconOffset);
					}
					else
					{
						slot->SetVisual(nullptr);
					}

					bool isRaster = !(pSettings->line_exist(item_name, kUIConfigField_InventoryVectorIcon));
				
					if (isRaster)
					{
						slot->SetShader(GetEquipmentIconsShader(icons_struct.icons_texture));
					}

					float scaleIcon = icons_struct.scaleIcon;

					Frect texture_rect;
					texture_rect.x1 = icons_struct.inv_grid_x * INV_GRID_WIDTH(scaleIcon);
					texture_rect.y1 = icons_struct.inv_grid_y * INV_GRID_HEIGHT(scaleIcon);
					texture_rect.x2 = icons_struct.inv_grid_width * INV_GRID_WIDTH(scaleIcon);
					texture_rect.y2 = icons_struct.inv_grid_height * INV_GRID_HEIGHT(scaleIcon);
					texture_rect.rb.add(texture_rect.lt);

					if (isRaster)
					{
						slot->SetTextureRect(texture_rect);
					}
					else
					{
						const float fWidth = texture_rect.width();
						const float fHeight = texture_rect.height();
						const xr_string_view svgIconName = pSettings->r_string(item_name, kUIConfigField_InventoryVectorIcon);
						CUIVectorBinding::ApplyVectorPathToStatic(*slot, svgIconName, fWidth, fHeight, {});
					}

					slot->TextureOn();
					slot->SetStretchTexture(true);
					if (fx)
					{
						fx->SetIconCached(item_name, enable3DIcons);
					}
				}

				const u32 count = pActor->inventory().dwfGetSameItemCount(item_name.c_str(), true);
				string64 str;
				if (fx)
				{
					fx->FormatCounter(count, str);
				}
				else
				{
					xr_sprintf(str, "%s%d", EngineExternal().GetInventoryItemCountPrefix().c_str(), count);
				}
				wnd->TextItemControl()->SetText(str);
				wnd->Show(should_show_panel && (!fx || fx->IsCounterVisible(count)));

				slot->Show(should_show_panel);

				if (should_show_panel)
				{
					const bool isEmpty = !count;
					const float alphaScale = isEmpty ? 128.0f : 255.0f;
					const u32 alpha = (u32)clampr(iFloor(m_quick_slots_alpha * alphaScale), 0, (int)alphaScale);

					u32 iconColor;
					if (isEmpty && m_quick_slots_empty_red_glow_icon)
					{
						const u32 redComponent = (u32)clampr(iFloor(255.0f * m_quick_slots_empty_red_intensity), 0, 255);
						const u32 greenBlueComponent = (u32)clampr(iFloor(255.0f * (1.0f - m_quick_slots_empty_red_intensity)), 0, 255);
						iconColor = subst_alpha(color_rgba(255, greenBlueComponent, greenBlueComponent, 255), alpha);
					}
					else
					{
						iconColor = subst_alpha(color_rgba(255, 255, 255, 255), alpha);
					}

					slot->SetTextureColor(iconColor);
					if (fx)
					{
						fx->Update(*pActor, item_name, count, iconColor);
					}

					if (isEmpty && m_quick_slots_empty_red_glow_counter)
					{
						const u32 redComponent = (u32)clampr(iFloor(255.0f * m_quick_slots_empty_red_intensity), 0, 255);
						const u32 greenBlueComponent = (u32)clampr(iFloor(255.0f * (1.0f - m_quick_slots_empty_red_intensity)), 0, 255);
						wnd->TextItemControl()->SetTextColor(subst_alpha(color_rgba(255, greenBlueComponent, greenBlueComponent, 255), 255));
					}
					else
					{
						const u32 baseColor = (i < (int)m_quick_slots_counter_base_color.size())
							? m_quick_slots_counter_base_color[i]
							: color_rgba(255, 255, 255, 255);
						wnd->TextItemControl()->SetTextColor(fx ? fx->PickCounterColor(count, baseColor) : baseColor);
					}
				}
			}
			else
			{
				wnd->Show(false);
				slot->Show(false);
				slot->SetTextureColor(color_rgba(255, 255, 255, 0));
				if (fx)
				{
					fx->Reset();
				}
			}
		}
	}

	if (m_QuickSlotText1) m_QuickSlotText1->Show(should_show_panel);
	if (m_QuickSlotText2) m_QuickSlotText2->Show(should_show_panel);
	if (m_QuickSlotText3) m_QuickSlotText3->Show(should_show_panel);
	if (m_QuickSlotText4) m_QuickSlotText4->Show(should_show_panel);
}

void CUIMainIngameWnd::DrawInventoryNeeds()
{
	auto* ViewEntity = Level().CurrentViewEntity();
	const CActor* Player = ViewEntity ? ViewEntity->cast_actor() : nullptr;
	if (!Player || !Player->g_Alive())
	{
		return;
	}

	const std::array Indicators = { m_ind_starvation, m_ind_thirst };
	constexpr float Spacing = 7.0f;
	float Width = 0.0f;
	for (CUIStatic* Indicator : Indicators)
	{
		if (Indicator && Indicator->IsShown())
		{
			Width += Indicator->GetWidth() + Spacing;
		}
	}

	Fvector2 PanelPos = {};
	if (UIStackPanelIndicators)
	{
		UIStackPanelIndicators->GetAbsolutePos(PanelPos);
	}

	float X = 0.0f;
	float Y = 0.0f;
	if (UIStackPanelIndicators && UIStackPanelBoosters)
	{
		Fvector2 BoostersPos = {};
		UIStackPanelBoosters->GetAbsolutePos(BoostersPos);
		X = BoostersPos.x - PanelPos.x;
		Y = BoostersPos.y - PanelPos.y;
	}
	else if (UIStackPanelIndicators)
	{
		X = (UIStackPanelIndicators->GetWidth() - Width + Spacing) * 0.5f;
	}

	for (CUIStatic* Indicator : Indicators)
	{
		if (!Indicator || !Indicator->IsShown())
		{
			continue;
		}

		if (UIStackPanelIndicators)
		{
			const Fvector2 Position = Indicator->GetWndPos();
			Indicator->SetWndPos(Fvector2().set(X, Y));
			Indicator->Draw();
			Indicator->SetWndPos(Position);
			X += Indicator->GetWidth() + Spacing;
		}
		else
		{
			Indicator->Draw();
		}
	}
}

void CUIMainIngameWnd::TickQuickSlotsFx()
{
	for (CUIHudQuickSlotFx& fx : QuickSlotFx)
	{
		fx.Tick(m_quick_slots_alpha);
	}
}

void CUIMainIngameWnd::DrawMainIndicatorsForInventory()
{
	CActor* pActor = Level().CurrentViewEntity() ? Level().CurrentViewEntity()->cast_actor() : nullptr;
	if (!pActor)
	{
		return;
	}

	UpdateQuickSlots();
	TickQuickSlotsFx();

	// Проверяем, должна ли панель быть видимой
	// If hide quick slots option is disabled, panel is always visible
	const bool isHideQuickSlotsEnabled = HUD_IsQuickSlotsAutoHide();
	bool should_show_panel = (!isHideQuickSlotsEnabled) || m_quick_slots_force_visible || m_quick_slots_visible;

	// Отрисовываем быстрые слоты только если панель должна быть видимой
	if (should_show_panel)
	{
		for (const auto& slot : m_quick_slots_icons)
			slot->Draw();

		if (m_QuickSlotText1)
			m_QuickSlotText1->Draw();
		if (m_QuickSlotText2)
			m_QuickSlotText2->Draw();
		if (m_QuickSlotText3)
			m_QuickSlotText3->Draw();
		if (m_QuickSlotText4)
			m_QuickSlotText4->Draw();
	}

	// Бустеры и другие индикаторы всегда отрисовываются (они не связаны с панелью быстрого доступа)
	if (m_ind_boost_psy && m_ind_boost_psy->IsShown())
	{
		m_ind_boost_psy->Update();
		m_ind_boost_psy->Draw();
	}

	if (m_ind_boost_radia && m_ind_boost_radia->IsShown())
	{
		m_ind_boost_radia->Update();
		m_ind_boost_radia->Draw();
	}

	if (m_ind_boost_chem && m_ind_boost_chem->IsShown())
	{
		m_ind_boost_chem->Update();
		m_ind_boost_chem->Draw();
	}

	if (m_ind_boost_wound && m_ind_boost_wound->IsShown())
	{
		m_ind_boost_wound->Update();
		m_ind_boost_wound->Draw();
	}

	if (m_ind_boost_weight && m_ind_boost_weight->IsShown())
	{
		m_ind_boost_weight->Update();
		m_ind_boost_weight->Draw();
	}

	if (m_ind_boost_health && m_ind_boost_health->IsShown())
	{
		m_ind_boost_health->Update();
		m_ind_boost_health->Draw();
	}

	if (m_ind_boost_power && m_ind_boost_power->IsShown())
	{
		m_ind_boost_power->Update();
		m_ind_boost_power->Draw();
	}

	if (m_ind_boost_rad && m_ind_boost_rad->IsShown())
	{
		m_ind_boost_rad->Update();
		m_ind_boost_rad->Draw();
	}
}

void CUIMainIngameWnd::UpdateBoosterIndicators(const CEntityCondition::BOOSTER_MAP& influences)
{
	if (m_ind_boost_psy)
		m_ind_boost_psy->Show(false);
	if (m_ind_boost_radia)
		m_ind_boost_radia->Show(false);
	if (m_ind_boost_chem)
		m_ind_boost_chem->Show(false);
	if (m_ind_boost_wound)
		m_ind_boost_wound->Show(false);
	if (m_ind_boost_weight)
		m_ind_boost_weight->Show(false);
	if (m_ind_boost_health)
		m_ind_boost_health->Show(false);
	if (m_ind_boost_power)
		m_ind_boost_power->Show(false);
	if (m_ind_boost_rad)
		m_ind_boost_rad->Show(false);

	const char* str_flag	= "ui_slow_blinking_alpha";
	u8 flags = 0;
	flags |= LA_CYCLIC;
	flags |= LA_ONLYALPHA;
	flags |= LA_TEXTURECOLOR;

	for (auto& booster : influences)
	{
		switch(booster.second.m_type)
		{
			case eBoostHpRestore: 
				{
				if (m_ind_boost_health && booster.second.fBoostTime > 0.0f)
				{
					m_ind_boost_health->Show(true);
					UpdateBoosterProgress(m_ind_boost_health, booster.second);
					string16 buf = {};
					xr_sprintf(buf, "%.0f", booster.second.fBoostTime);
					m_ind_boost_health->TextItemControl()->SetText(buf);
					if (booster.second.fBoostTime <= 3.0f)
					{
						m_ind_boost_health->SetColorAnimation(str_flag, flags);
					}
					else
					{
						m_ind_boost_health->ResetColorAnimation();
					}
				}
				}
				break;
			case eBoostPowerRestore: 
				{
				if (m_ind_boost_power && booster.second.fBoostTime > 0.0f)
				{
					m_ind_boost_power->Show(true);
					UpdateBoosterProgress(m_ind_boost_power, booster.second);
					string16 buf = {};
					xr_sprintf(buf, "%.0f", booster.second.fBoostTime);
					m_ind_boost_power->TextItemControl()->SetText(buf);
					if (booster.second.fBoostTime <= 3.0f)
					{
						m_ind_boost_power->SetColorAnimation(str_flag, flags);
					}
					else
					{
						m_ind_boost_power->ResetColorAnimation();
					}
				}
				}
				break;
			case eBoostRadiationRestore: 
				{
				if (m_ind_boost_rad && booster.second.fBoostTime > 0.0f)
				{
					m_ind_boost_rad->Show(true);
					UpdateBoosterProgress(m_ind_boost_rad, booster.second);
					string16 buf = {};
					xr_sprintf(buf, "%.0f", booster.second.fBoostTime);
					m_ind_boost_rad->TextItemControl()->SetText(buf);
					if (booster.second.fBoostTime <= 3.0f)
					{
						m_ind_boost_rad->SetColorAnimation(str_flag, flags);
					}
					else
					{
						m_ind_boost_rad->ResetColorAnimation();
					}
				}
				}
				break;
			case eBoostBleedingRestore: 
				{
				if (m_ind_boost_wound && booster.second.fBoostTime > 0.0f)
				{
					m_ind_boost_wound->Show(true);
					UpdateBoosterProgress(m_ind_boost_wound, booster.second);
					string16 buf = {};
					xr_sprintf(buf, "%.0f", booster.second.fBoostTime);
					m_ind_boost_wound->TextItemControl()->SetText(buf);
					if (booster.second.fBoostTime <= 3.0f)
					{
						m_ind_boost_wound->SetColorAnimation(str_flag, flags);
					}
					else
					{
						m_ind_boost_wound->ResetColorAnimation();
					}
				}
				}
				break;
			case eBoostMaxWeight: 
				{
				if (m_ind_boost_weight && booster.second.fBoostTime > 0.0f)
				{
					m_ind_boost_weight->Show(true);
					UpdateBoosterProgress(m_ind_boost_weight, booster.second);
					string16 buf = {};
					xr_sprintf(buf, "%.0f", booster.second.fBoostTime);
					m_ind_boost_weight->TextItemControl()->SetText(buf);
					if (booster.second.fBoostTime <= 3.0f)
					{
						m_ind_boost_weight->SetColorAnimation(str_flag, flags);
					}
					else
					{
						m_ind_boost_weight->ResetColorAnimation();
					}
				}
				}
				break;
			case eBoostRadiationImmunity: 
			case eBoostRadiationProtection: 
				{
				if (m_ind_boost_radia && booster.second.fBoostTime > 0.0f)
				{
					m_ind_boost_radia->Show(true);
					UpdateBoosterProgress(m_ind_boost_radia, booster.second);
					string16 buf = {};
					xr_sprintf(buf, "%.0f", booster.second.fBoostTime);
					m_ind_boost_radia->TextItemControl()->SetText(buf);
					if (booster.second.fBoostTime <= 3.0f)
					{
						m_ind_boost_radia->SetColorAnimation(str_flag, flags);
					}
					else
					{
						m_ind_boost_radia->ResetColorAnimation();
					}
				}
				}
				break;
			case eBoostTelepaticImmunity: 
			case eBoostTelepaticProtection: 
				{
				if (m_ind_boost_psy && booster.second.fBoostTime > 0.0f)
				{
					m_ind_boost_psy->Show(true);
					UpdateBoosterProgress(m_ind_boost_psy, booster.second);
					string16 buf = {};
					xr_sprintf(buf, "%.0f", booster.second.fBoostTime);
					m_ind_boost_psy->TextItemControl()->SetText(buf);
					if (booster.second.fBoostTime <= 3.0f)
					{
						m_ind_boost_psy->SetColorAnimation(str_flag, flags);
					}
					else
					{
						m_ind_boost_psy->ResetColorAnimation();
					}
				}
				}
				break;
			case eBoostChemicalBurnImmunity: 
			case eBoostChemicalBurnProtection: 
				{
				if (m_ind_boost_chem && booster.second.fBoostTime > 0.0f)
				{
					m_ind_boost_chem->Show(true);
					UpdateBoosterProgress(m_ind_boost_chem, booster.second);
					string16 buf = {};
					xr_sprintf(buf, "%.0f", booster.second.fBoostTime);
					m_ind_boost_chem->TextItemControl()->SetText(buf);
					if (booster.second.fBoostTime <= 3.0f)
					{
						m_ind_boost_chem->SetColorAnimation(str_flag, flags);
					}
					else
					{
						m_ind_boost_chem->ResetColorAnimation();
					}
				}
				}
				break;
		}
	}
}