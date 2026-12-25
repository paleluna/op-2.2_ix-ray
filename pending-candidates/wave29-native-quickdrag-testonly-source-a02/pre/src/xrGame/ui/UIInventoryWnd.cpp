#include "StdAfx.h"
#include "pch_script.h"
#include "UIInventoryWnd.h"

#include "../../xrUI/xrUIXmlParser.h"
#include "../../xrUI/UIXmlInit.h"
#include "../../xrEngine/string_table.h"

#include "../Actor.h"
#include "UIGameSP.h"
#include "../HUDManager.h"

#include "../CustomOutfit.h"

#include "../Weapon.h"

#include "../../xrScripts/script_process.h"

#include "../eatable_item.h"
#include "../Inventory.h"

#include "UIInventoryUtilities.h"
using namespace InventoryUtilities;

#include "UIHelperGame.h"
#include "../InfoPortion.h"
#include "../Level.h"
#include "../EntityCondition.h"
#include "../../xrUI/Widgets/UIGamepadLegend.h"
#include "../game_cl_base.h"
#include "../ActorCondition.h"
#include "UIDragDropListEx.h"
#include "UICellItem.h"
#include "../../xrUI/Widgets/UIItemStateDisplay.h"
#include "../../xrUI/UICursor.h"
#include <algorithm>
#include <cmath>
#include "UIOutfitSlot.h"
#include "../../xrUI/Widgets/UI3tButton.h"
#include "ui_drop_amount.h"
#include "../WeaponMagazined.h"

namespace
{
// Original FUN_180aaae10/180aaae60 builds a section-only icon. It enlarges
// 1x1 to the quick grid and otherwise clamps each axis, without taking an item.
// This native proxy deliberately has no PIItem and does not enter generic
// inventory selection, editor/debug hover, item use or ownership callbacks.
class CUIOp22QuickReferenceCell final : public CUICellItem
{
public:
    CUIOp22QuickReferenceCell(const char* section, const Frect& uv, const Ivector2& grid)
        : CUICellItem(nullptr)
    {
        m_grid_size = grid;
        SetShader(InventoryUtilities::GetEquipmentIconsShader(
            READ_IF_EXISTS(pSettings, r_string, section, "icons_texture", nullptr)));
        SetTextureRect(uv);
        SetStretchTexture(true);
        TextureOn();
        SetVisual(nullptr);
        if (m_pConditionState) m_pConditionState->Show(false);
    }
    void Update() override
    {
        if (IsOwnerListValid()) CUI3dStatic::Update();
    }
    bool OnKeyboardAction(int dik, EUIMessages action) override
    {
        return CUI3dStatic::OnKeyboardAction(dik, action);
    }
};

CUICellItem* Op22MakeQuickReference(const shared_str& section, const Ivector2& capacity)
{
    const char* name = section.c_str();
    if (!name || !*name || !pSettings || !pSettings->section_exist(name)) return nullptr;
    for (const char* key : {"inv_grid_x", "inv_grid_y", "inv_grid_width", "inv_grid_height"})
        if (!pSettings->line_exist(name, key)) return nullptr;
    const float x = pSettings->r_float(name, "inv_grid_x");
    const float y = pSettings->r_float(name, "inv_grid_y");
    const float width = pSettings->r_float(name, "inv_grid_width");
    const float height = pSettings->r_float(name, "inv_grid_height");
    const float scale = READ_IF_EXISTS(pSettings, r_float, name, "inv_scale", 1.f);
    if (!std::isfinite(x) || !std::isfinite(y) || !std::isfinite(width) ||
        !std::isfinite(height) || !std::isfinite(scale) || x < 0.f || y < 0.f ||
        width < 1.f || height < 1.f || scale <= 0.f || capacity.x < 1 || capacity.y < 1)
        return nullptr;
    Frect uv;
    uv.lt.set(x * INV_GRID_WIDTH(scale), y * INV_GRID_HEIGHT(scale));
    uv.rb.set(uv.lt.x + width * INV_GRID_WIDTH(scale), uv.lt.y + height * INV_GRID_HEIGHT(scale));
    if (!std::isfinite(uv.x1) || !std::isfinite(uv.x2) || !std::isfinite(uv.y1) || !std::isfinite(uv.y2))
        return nullptr;
    Ivector2 size;
    if (width == 1.f && height == 1.f) size = capacity;
    else size.set(iFloor(std::min(width, float(capacity.x))), iFloor(std::min(height, float(capacity.y))));
    return new CUIOp22QuickReferenceCell(name, uv, size);
}
}

#define				INVENTORY_ITEM_XML		"inventory_item.xml"
#define				INVENTORY_XML			"inventory_new.xml"


CUIInventoryWnd::CUIInventoryWnd()
{
	m_iCurrentActiveSlot				= NO_ACTIVE_SLOT;
	UIRank								= nullptr;
	m_pInvOwner							= nullptr;
	Init								();
	SetCurrentItem						(nullptr);

	Show								(false);	
	m_currMenuMode						= mmInventory;
}

CUIInventoryWnd::~CUIInventoryWnd()
{
    Op22ClearQuickVisuals();
}

CActor* CUIInventoryWnd::Op22QuickSlotActor()
{
    CObject* current = Level().CurrentEntity();
    CActor* actor = current ? current->cast_actor() : nullptr;
    if (!actor || actor->cast_inventory_owner() != m_pInvOwner || !actor->Local() || !actor->g_Alive() ||
        !actor->Op22LegacyQuickSlotsEnabled()) return nullptr;
    return actor;
}

int CUIInventoryWnd::Op22QuickSlotIndex(const CUIDragDropListEx* list) const
{
    if (!list) return -1;
    for (int i = 0; i < Op22QuickUiCount; ++i)
        if (m_op22QuickLists[i] == list) return i;
    return -1;
}

void CUIInventoryWnd::Op22InitQuickSlots(CUIXml& uiXml)
{
    if (!::Op22LegacyQuickSlotsEnabled()) return;
    // All five actual UI lists (original dragdrop_quick0..4) or none. Unknown
    // legacy skins are not silently partially wired and never trigger XML fatal.
    for (int i = 0; i < Op22QuickUiCount; ++i)
    {
        string64 path;
        xr_sprintf(path, "dragdrop_quick%d", i);
        if (!uiXml.NavigateToNode(path, 0) || uiXml.ReadAttribInt(path, 0, "rows_num", 0) != 2 ||
            uiXml.ReadAttribInt(path, 0, "cols_num", 0) != 2 ||
            uiXml.ReadAttribInt(path, 0, "cell_width", 0) <= 0 ||
            uiXml.ReadAttribInt(path, 0, "cell_height", 0) <= 0)
        {
            Msg("! OP22 quick slots: this inventory layout lacks all five valid grids");
            return;
        }
    }
    for (int i = 0; i < Op22QuickUiCount; ++i)
    {
        string64 path;
        xr_sprintf(path, "dragdrop_quick%d", i);
        auto* list = new CUIDragDropListEx();
        m_op22QuickLists[i] = list;
        AttachChild(list);
        list->SetAutoDelete(true);
        CUIXmlInitGame::InitDragDropListEx(uiXml, path, 0, list);
        list->SetGrouping(false);
        list->SetAutoGrow(false);
        list->SetCustomPlacement(false);
        list->SetConditionProgBarVisibility(false);
        // Unlike physical bag/slot lists, do NOT BindDragDropListEvents: section
        // references have no PIItem and never go through normal item operations.
        list->m_f_item_drop = CUIDragDropListEx::DRAG_CELL_EVENT(this, &CUIInventoryWnd::Op22OnQuickSourceDrop);
        list->m_f_item_db_click = CUIDragDropListEx::DRAG_CELL_EVENT(this, &CUIInventoryWnd::Op22OnQuickSourceDblClick);
    }
}

void CUIInventoryWnd::Op22ClearQuickVisuals()
{
    for (int i = 0; i < Op22QuickUiCount; ++i)
    {
        if (m_op22QuickLists[i]) m_op22QuickLists[i]->ClearAll(true);
        m_op22QuickShownSections[i] = shared_str();
    }
    m_op22QuickDirty = true;
}

void CUIInventoryWnd::Op22UpdateQuickVisuals()
{
    // Never delete a selected/dragged proxy synchronously from its callback.
    if (!m_op22QuickLists[0] || CUIDragDropListEx::m_drag_item || !IsShown()) return;
    if (!m_op22QuickDirty && Device.dwFrame - m_op22QuickLastFrame < 15u) return;
    CActor* actor = Op22QuickSlotActor();
    if (!actor) return;
    m_op22QuickLastFrame = Device.dwFrame;
    m_op22QuickDirty = false;
    for (int i = 0; i < Op22QuickUiCount; ++i)
    {
        auto* list = m_op22QuickLists[i];
        const shared_str section = actor->Op22QuickSlotSection(u8(i));
        if (section != m_op22QuickShownSections[i])
        {
            list->ClearAll(true);
            m_op22QuickShownSections[i] = section;
            if (section.size())
            {
                if (auto* cell = Op22MakeQuickReference(section, list->CellsCapacity()))
                    list->SetItem(cell, Ivector2().set(0, 0));
                else
                    Msg("! OP22 quick slots: missing section icon [%s]", section.c_str());
            }
        }
        if (list->ItemsCount() == 1)
        {
            // Persistent section reference remains visible when no actual
            // eligible owned item exists. Dimmed: stock adapted UI convention.
            const bool available = actor->Op22QuickSlotItem(u8(i)) != nullptr;
            list->GetItemIdx(0)->SetTextureColor(color_rgba(255, 255, 255, available ? 255 : 100));
        }
    }
}

bool CUIInventoryWnd::Op22DropIntoQuickSlot(CUICellItem* cell, CUIDragDropListEx* source, CUIDragDropListEx* target)
{
    const int index = Op22QuickSlotIndex(target);
    if (index < 0) return false; // ordinary inventory drop: unchanged original path
    // Recognized target must consume the drop even if assignment fails. Never
    // let the generic drag fallback move/remove a real owned inventory widget.
    CActor* actor = Op22QuickSlotActor();
    Frect targetRect;
    target->GetAbsoluteRect(targetRect);
    if (!actor || !IsShown() || !source || !cell || !cell->IsOwnerListValid() ||
        cell->OwnerList() != source) return true;
    Fvector2 cursorPos = GetUICursor().GetCursorPosition();
    if (!targetRect.in(cursorPos)) return true;
    bool physicalSource = source == GetActorList() || source == GetBeltList();
    for (u8 i = 1; i <= LAST_SLOT; ++i)
        physicalSource = physicalSource || source == m_pInvList[i];
    if (!physicalSource || !cell->HasValidInventoryBinding()) return true;
    PIItem item = static_cast<PIItem>(cell->m_pData);
    auto& inventory = actor->inventory();
    // Pointer identity in authoritative native ownership before dereferencing.
    if (std::find(inventory.m_all.begin(), inventory.m_all.end(), item) == inventory.m_all.end()) return true;
    auto* object = item->cast_game_object();
    if (!object || item->m_pInventory != &inventory || object->H_Parent() != actor ||
        !object->Local() || object->getDestroy() || object->object_removed() || item->is_helper_item()) return true;
    if (actor->Op22SetQuickSlot(u8(index), object->cNameSect())) Op22RefreshQuickSlots();
    return true;
}

bool CUIInventoryWnd::Op22OnQuickSourceDrop(CUICellItem* reference)
{
    const int sourceIndex = reference ? Op22QuickSlotIndex(reference->OwnerList()) : -1;
    CActor* actor = Op22QuickSlotActor();
    if (!actor || sourceIndex < 0 || !reference->IsOwnerListValid() || !CUIDragDropListEx::m_drag_item ||
        m_op22QuickLists[sourceIndex]->ItemsCount() != 1 ||
        m_op22QuickLists[sourceIndex]->GetItemIdx(0) != reference || reference->m_pData) return true;
    const int targetIndex = Op22QuickSlotIndex(CUIDragDropListEx::m_drag_item->BackList());
    if (targetIndex >= 0)
    {
        Frect targetRect;
        m_op22QuickLists[targetIndex]->GetAbsoluteRect(targetRect);
        Fvector2 cursorPos = GetUICursor().GetCursorPosition();
        if (targetRect.in(cursorPos))
            actor->Op22MoveQuickSlot(u8(sourceIndex), u8(targetIndex));
    }
    else actor->Op22ClearQuickSlot(u8(sourceIndex)); // original drag outside quick area removes reference only
    Op22RefreshQuickSlots();
    return true;
}

bool CUIInventoryWnd::Op22OnQuickSourceDblClick(CUICellItem* reference)
{
    const int index = reference ? Op22QuickSlotIndex(reference->OwnerList()) : -1;
    CActor* actor = Op22QuickSlotActor();
    if (actor && index >= 0 && reference->IsOwnerListValid() && !reference->m_pData &&
        m_op22QuickLists[index]->ItemsCount() == 1 && m_op22QuickLists[index]->GetItemIdx(0) == reference)
    {
        actor->Op22ClearQuickSlot(u8(index));
        Op22RefreshQuickSlots();
    }
    return true;
}

void CUIInventoryWnd::HideDialog()
{
	if (!IsShown())
	{
		return;
	}

	CActor* actor = m_pInvOwner ? m_pInvOwner->cast_actor() : nullptr;
	CBackpackAnimator* backpackAnimator = actor ? actor->HudAnimator()->BackpackAnimator() : nullptr;
	if (backpackAnimator && backpackAnimator->GetState() != CHudStateAnimator::eHidden && backpackAnimator->GetState() != CHudStateAnimator::eHiding)
	{
		backpackAnimator->SetState(CHudStateAnimator::eHiding);
	}

	inherited::HideDialog();
}

void CUIInventoryWnd::Init()
{
	CUIXml								uiXml;
	uiXml.Load(CONFIG_PATH, UI_PATH, INVENTORY_XML);

	inherited::InitBase					(uiXml);

	CUIXmlInit							xml_init;

	xml_init.InitWindow					(uiXml, "main", 0, this);

	AttachChild							(&UIBeltSlots);
	xml_init.InitStatic					(uiXml, "belt_slots", 0, &UIBeltSlots);

	AttachChild							(&UIBack);
	xml_init.InitStatic					(uiXml, "back", 0, &UIBack);

	AttachChild							(&UIStaticBottom);
	xml_init.InitStatic					(uiXml, "bottom_static", 0, &UIStaticBottom);

	AttachChild							(&UIBagWnd);
	xml_init.InitStatic					(uiXml, "bag_static", 0, &UIBagWnd);
	
	AttachChild							(&UIMoneyWnd);
	xml_init.InitStatic					(uiXml, "money_static", 0, &UIMoneyWnd);

	AttachChild							(&UIDescrWnd);
	xml_init.InitStatic					(uiXml, "descr_static", 0, &UIDescrWnd);

	m_ItemInfo							= new CUIItemInfo();
	UIDescrWnd.AttachChild				(m_ItemInfo);
	m_ItemInfo->InitItemInfo			(Fvector2().set(0, 0), Fvector2().set(UIDescrWnd.GetWidth(), UIDescrWnd.GetHeight()), INVENTORY_ITEM_XML);

	AttachChild							(&UIPersonalWnd);
	xml_init.InitFrameWindow			(uiXml, "character_frame_window", 0, &UIPersonalWnd);

	AttachChild							(&UIProgressBack);
	xml_init.InitStatic					(uiXml, "progress_background", 0, &UIProgressBack);

	if (!IsGameTypeSingle())
	{
		AttachChild						(&UIProgressBack_rank);
		xml_init.InitStatic				(uiXml, "progress_back_rank", 0, &UIProgressBack_rank);

		UIProgressBack_rank.AttachChild	(&UIProgressBarRank);
		xml_init.InitProgressBar		(uiXml, "progress_bar_rank", 0, &UIProgressBarRank);
		UIProgressBarRank.SetProgressPos(100);
	}

	UIProgressBack.AttachChild (&UIProgressBarHealth);
	xml_init.InitProgressBar (uiXml, "progress_bar_health", 0, &UIProgressBarHealth);
	
	UIProgressBack.AttachChild	(&UIProgressBarPsyHealth);
	xml_init.InitProgressBar (uiXml, "progress_bar_psy", 0, &UIProgressBarPsyHealth);

	UIProgressBack.AttachChild	(&UIProgressBarRadiation);
	xml_init.InitProgressBar (uiXml, "progress_bar_radiation", 0, &UIProgressBarRadiation);

	UIPersonalWnd.AttachChild			(&UIStaticPersonal);
	xml_init.InitStatic					(uiXml, "static_personal",0, &UIStaticPersonal);

	AttachChild							(&UIOutfitInfo);
	UIOutfitInfo.InitFromXml			(uiXml);

	if (!IsGameTypeSingle())
	{
		UIRankFrame = new CUIStatic (); 
		UIRankFrame->SetAutoDelete(true);
		UIRank = new CUIStatic (); 
		UIRank->SetAutoDelete(true);

		CUIXmlInit::InitStatic(uiXml, "rank", 0, UIRankFrame);
		CUIXmlInit::InitStatic(uiXml, "rank:pic", 0, UIRank);
		AttachChild(UIRankFrame);
		UIRankFrame->AttachChild(UIRank);
	}

	m_pUIBagList						= new CUIDragDropListEx(); UIBagWnd.AttachChild(m_pUIBagList); m_pUIBagList->SetAutoDelete(true);
	CUIXmlInitGame::InitDragDropListEx	(uiXml, "dragdrop_bag", 0, m_pUIBagList);
	BindDragDropListEvents				(m_pUIBagList);

	m_pUIBeltList						= new CUIDragDropListEx(); AttachChild(m_pUIBeltList); m_pUIBeltList->SetAutoDelete(true);
	CUIXmlInitGame::InitDragDropListEx	(uiXml, "dragdrop_belt", 0, m_pUIBeltList);
	BindDragDropListEvents				(m_pUIBeltList);

	inherited::InitSlots				(uiXml);
	Op22InitQuickSlots(uiXml);
	
	int cols = m_pUIBeltList->CellsCapacity().x;
	int rows = m_pUIBeltList->CellsCapacity().y;

	m_ArtefactSlotsCount = cols * rows;

	m_ArtefactSlotsHighlight.resize(m_ArtefactSlotsCount, nullptr);
	m_belt_list_over.resize(m_ArtefactSlotsCount, nullptr);

	inherited::InitGamepadSelectors		();

	AttachChild							(&UIStaticTime);
	xml_init.InitStatic					(uiXml, "time_static", 0, &UIStaticTime);

	UIStaticTime.AttachChild			(&UIStaticTimeString);
	xml_init.InitStatic					(uiXml, "time_static_str", 0, &UIStaticTimeString);

	UIExitButton						= new CUI3tButton();UIExitButton->SetAutoDelete(true);
	AttachChild							(UIExitButton);
	xml_init.Init3tButton				(uiXml, "exit_button", 0, UIExitButton);
	

	m_gamepad_legend					= UIHelper::CreateGamepadLegend(uiXml, "gamepad_legend", this, false);

	clear_highlight_lists();
		
	const char* pSelectorTextureName = "ui_inv_item_selector_sec";
	m_pUIBagList->InitSelector(pSelectorTextureName);
	m_pUIBeltList->InitSelector(pSelectorTextureName);

	// Controller mode
	xr_map<xr_string, CUIWindow*> wndPointers;
	wndPointers["BeltList"]				= m_pUIBeltList;
	wndPointers["PistolList"]			= GetSidearmDragDropList();
	wndPointers["AutomaticList"]		= GetPrimaryDragDropList();
	wndPointers["OutfitList"]			= m_pInvList[OUTFIT_SLOT];
	wndPointers["BagList"]				= m_pUIBagList;

	ReadWndSelectorsInfo(uiXml, "ui_c_navi_inventory", m_ui_navigation_lists[mmInventory], wndPointers);

	m_UIPropertiesBox = new CUIPropertiesBox();
	AttachChild(m_UIPropertiesBox);
	m_UIPropertiesBox->InitPropertiesBox(Fvector2().set(0, 0), Fvector2().set(300, 300));
	m_UIPropertiesBox->Hide();
}

void CUIInventoryWnd::Update()
{
	CObject* current_entity = Level().CurrentEntity();
	CEntityAlive *pEntityAlive			= current_entity != nullptr ? GetInventoryOwner()->cast_entity_alive() : nullptr;

	if (pEntityAlive) 
	{
		float v = pEntityAlive->conditions().GetHealth()*100.0f;
		UIProgressBarHealth.SetProgressPos		(v);

		v = pEntityAlive->conditions().GetPsyHealth()*100.0f;
		UIProgressBarPsyHealth.SetProgressPos	(v);

		v = pEntityAlive->conditions().GetRadiation()*100.0f;
		UIProgressBarRadiation.SetProgressPos	(v);

		CInventoryOwner* pOurInvOwner	= pEntityAlive != nullptr ? pEntityAlive->cast_inventory_owner() : nullptr;
		u32 _money						= pOurInvOwner->get_money();

		if (!IsGameTypeSingle())
		{
			game_PlayerState* ps = Game().GetPlayerByGameID(pEntityAlive->ID());
			if (ps)
			{
				_money							= ps->money_for_round;
			}
		}
		// update money
		string64						sMoney;
		xr_sprintf						(sMoney,"%u RU", _money);
		UIMoneyWnd.SetText				(sMoney);

		// update outfit parameters
		PIItem inv_item = pOurInvOwner->inventory().m_slots[OUTFIT_SLOT].m_pIItem;
		CCustomOutfit* outfit = inv_item != nullptr ? inv_item->cast_outfit() : nullptr;
		UIOutfitInfo.UpdateInfo			(outfit);		
	}

	UIStaticTimeString.SetText(*InventoryUtilities::GetGameTimeAsString(InventoryUtilities::etpTimeToMinutes));

	inherited::Update					();
	Op22UpdateQuickVisuals();
}

void CUIInventoryWnd::Show(bool status) 
{ 
	inherited::Show			(status);
	if (status)
	{
		InitInventory();
        Op22RefreshQuickSlots();

		if (!IsGameTypeSingle())
		{
			CObject* current_entity = Level().CurrentEntity();
			CActor* pActor = current_entity != nullptr ? current_entity->cast_actor() : nullptr;
			if (!pActor) return;

			pActor->SetWeaponHideState(INV_STATE_INV_WND, true);

			//rank icon		
			int team = Game().local_player->team;
			int rank = Game().local_player->rank;
			string256 _path;
			if (GameID() != eGameIDDeathmatch) 
			{
				if (1 == team)
					xr_sprintf(_path, "ui_hud_status_green_0%d", rank + 1);
				else
					xr_sprintf(_path, "ui_hud_status_blue_0%d", rank + 1);
			}
			else
			{
				xr_sprintf(_path, "ui_hud_status_green_0%d", rank + 1);
			}
			UIRank->InitTexture(_path);
		}

		SendInfoToActor("ui_inventory");

		Update();
		PlaySnd(eSndOpen);
	}
	else
	{
		PlaySnd(eSndClose);

		SendInfoToActor("ui_inventory_hide");
		ClearAllLists();
        Op22ClearQuickVisuals();

		//достать вещь в активный слот
		CObject* current_entity = Level().CurrentEntity();
		CActor* pActor = current_entity != nullptr ? current_entity->cast_actor() : nullptr;
		if (pActor && m_iCurrentActiveSlot != NO_ACTIVE_SLOT &&
			pActor->inventory().m_slots[m_iCurrentActiveSlot].m_pIItem)
		{
			pActor->inventory().Activate(m_iCurrentActiveSlot);
			m_iCurrentActiveSlot = NO_ACTIVE_SLOT;
		}

		if (!IsGameTypeSingle())
		{
			if (!pActor)			
				return;

			pActor->SetWeaponHideState(INV_STATE_INV_WND, false);
		}
	}
}

void CUIInventoryWnd::UpdateActor()
{	
	if (CActor* actor = GetInventoryOwner()->cast_actor())
	{
		if (CWeapon* wp = actor->inventory().ActiveItem() ? actor->inventory().ActiveItem()->cast_weapon() : nullptr)
		{
			wp->ForceUpdateAmmo();
		}
	}

	InventoryUtilities::UpdateWeight(UIBagWnd, true);
}
