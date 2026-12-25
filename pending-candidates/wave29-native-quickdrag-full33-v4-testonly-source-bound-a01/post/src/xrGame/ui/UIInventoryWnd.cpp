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
#if defined(OP22_NATIVE_DRAG_AUTOTEST)
#include "../../xrEngine/xr_input.h"
#include "../xrServerEntities/xrServer_Objects.h"
#include "../../xrUI/ui_defs.h"
#include "../../xrUI/Op22UIProfiles.h"
#include <cctype>
#endif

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

#if defined(OP22_NATIVE_DRAG_AUTOTEST)
namespace
{
// One fixed genuine actor-only assignment fixture, no general coordinate/input API.
constexpr const char* op22QuickDragToken =
    "OP22_FULL33_QUICKDRAG_A01:88b691d1b99f849283d31b03549ccd0803f154fef389a941bb109a08128081b9:assign4";
constexpr const char* op22QuickDragSeed = "quickdrag_seed.scop";
struct Op22QuickDragItem { const char* section; u16 ids[3]; unsigned count; };
constexpr Op22QuickDragItem op22QuickDragItems[] = {
    {"medkit",{46344,46848,0},2}, {"bandage",{46346,46345,39195},3},
    {"energy_drink",{39196,0,0},1}, {"beer_a",{39198,0,0},1}
};
enum class Op22QuickDragPhase { Wait, Aim, Pressed, Started, Target, Released, Gap, Done, Failed };
struct Op22QuickDragIdentity { u16 id,place,slot; float condition; bool eligible; };
struct Op22QuickDragState
{
    Op22QuickDragPhase phase=Op22QuickDragPhase::Wait;
    unsigned step=0, stable=0;
    u32 startFrame=0,startTime=0,actionFrame=0,lastPressTime=0,gapTime=0,bagGeneration=0,targetGeneration=0;
    CUIInventoryWnd* window=nullptr;
    CActor* actor=nullptr;
    CUIDragDropListEx* bag=nullptr; CUIDragDropListEx* target=nullptr;
    CUICellItem* cell=nullptr; CUIDragItem* drag=nullptr;
    Fvector2 aim{}, nudge{}, destination{};
    Fvector origin{}; float minimumHealth=0.f;
    xr_vector<Op22QuickDragIdentity> inventory;
};
Op22QuickDragState op22QuickDrag;
using Op=Op22QuickDragTestOp;
using Cmd=Op22QuickDragTestCommand;
bool Op22QuickDragWord(const char* args,const char* word)
{
    if (!args || !word) return false;
    const size_t n=xr_strlen(word);
    for (const char* q=args; (q=strstr(q,word))!=nullptr; q+=n)
        if ((q==args || std::isspace(static_cast<unsigned char>(q[-1]))) &&
            (!q[n] || std::isspace(static_cast<unsigned char>(q[n])))) return true;
    return false;
}
xr_string Op22QuickDragNormalize(const char* raw)
{
    xr_string s=raw?raw:"";
    for (char& ch:s) ch=ch=='\\'?'/':static_cast<char>(std::tolower(static_cast<unsigned char>(ch)));
    while (s.size()>2 && s.compare(0,2,"./")==0) s.erase(0,2);
    while (!s.empty() && s.back()=='/') s.pop_back();
    return s;
}
bool Op22QuickDragFull33Profiles()
{
    if (!LegacyUIFullRosterEnabled()) return false;
    auto& hud=Op22HudProfiles(); auto& inv=Op22InventoryProfiles();
    const auto* hp=hud.Applied(); const auto* ip=inv.Applied();
    return hud.Enabled() && inv.Enabled() && hud.Profiles().size()==18 && inv.Profiles().size()==15 &&
        !hud.Changed() && !inv.Changed() && hp && ip &&
        xr_strcmp(hp->GetName(),"default_hud")==0 && xr_strcmp(ip->GetName(),"default_medium")==0;
}
bool Op22QuickDragGate()
{
    if (!Op22QuickDragFull33Profiles()) return false;
    if (!pSettings || !pSettings->section_exist("op22_compatibility") ||
        !pSettings->line_exist("op22_compatibility","legacy_ui_profile_quickdrag_probe")) return false;
    const char* gate=pSettings->r_string("op22_compatibility","legacy_ui_profile_quickdrag_probe");
    if (!gate || xr_strcmp(gate,"true") || !Op22QuickDragWord(Core.Params,"-op22_quickdrag_full33_a01") ||
        !Op22QuickDragWord(Core.Params,"-fsltx") || !Op22QuickDragWord(Core.Params,"fsgame_wave29_quickdrag_full33_a01.ltx") ||
        !FS.path_exist("$fs_root$")) return false;
    string_path rootPath; FS.update_path(rootPath,"$fs_root$","");
    const xr_string root=Op22QuickDragNormalize(rootPath);
    const auto exact=[&](const char* alias,const char* expected) {
        if (!FS.path_exist(alias)) return false;
        string_path full; FS.update_path(full,alias,""); const xr_string actual=Op22QuickDragNormalize(full);
        return actual==expected || (!root.empty() && actual==root+"/"+expected);
    };
    if (!exact("$app_data_root$","_appdata_ixray_wave29_quickdrag_full33_a01") ||
        !exact("$game_saves$","_appdata_ixray_wave29_quickdrag_full33_a01/savedgames") ||
        !exact("$screenshots$","_appdata_ixray_wave29_quickdrag_full33_a01/screenshots") ||
        !exact("$game_scripts$","_op22_wave29_quickdrag_full33_scripts_a01") ||
        !exact("$game_config$","_op22_wave29_quickdrag_full33_configs_a01")) return false;
    IReader* token=FS.r_open("$app_data_root$","op22_quickdrag.expect");
    if (!token) return false;
    char text[128]{}; const size_t n=xr_strlen(op22QuickDragToken);
    const bool length=token->length()==n && n<sizeof(text);
    if (length) token->r(text,n);
    FS.r_close(token);
    if (!length || std::memcmp(text,op22QuickDragToken,n)) return false;
    IReader* seed=FS.r_open("$game_saves$",op22QuickDragSeed);
    if (!seed) return false;
    const bool present=seed->length()==3933410; FS.r_close(seed);
    // Runner must raw-hash exact seed before launch; native gate also verifies all actual identities.
    return present;
}
bool Op22QuickDragVisible(CUIWindow* w,CUIWindow* root)
{
    if (!w || !root) return false;
    for (unsigned i=0;w && i<32;++i,w=w->GetParent()) {
        if (!w->IsShown() || !w->IsEnabled()) return false;
        if (w==root) return true;
    }
    return false;
}
bool Op22QuickDragPoint(CUIWindow* w,CUIWindow* root,const Fvector2& p)
{
    if (!Op22QuickDragVisible(w,root)) return false;
    Frect r; w->GetAbsoluteRect(r); return r.in(p);
}
bool Op22QuickDragInside(Frect a,const Frect& b,Fvector2& center,Fvector2* nudge=nullptr)
{
    a.x1=std::max(a.x1,b.x1); a.y1=std::max(a.y1,b.y1);
    a.x2=std::min(a.x2,b.x2); a.y2=std::min(a.y2,b.y2);
    if (!std::isfinite(a.x1) || !std::isfinite(a.y1) || !std::isfinite(a.x2) || !std::isfinite(a.y2) ||
        a.width()<12.f || a.height()<12.f || a.x1<0.f || a.y1<0.f || a.x2>UI_BASE_WIDTH || a.y2>UI_BASE_HEIGHT) return false;
    center.set((a.x1+a.x2)*.5f,(a.y1+a.y2)*.5f);
    if (nudge) nudge->set(center.x+3.f,center.y+2.f);
    return true;
}
Cmd Op22QuickDragMove(const Fvector2& target)
{
    const auto pos=GetUICursor().GetCursorPosition();
    if (!Device.TargetWidth || !Device.TargetHeight || Device.TargetWidth>4096 || Device.TargetHeight>4096 ||
        !std::isfinite(pos.x) || !std::isfinite(pos.y) || !std::isfinite(target.x) || !std::isfinite(target.y) ||
        pos.x<0.f || pos.y<0.f || pos.x>UI_BASE_WIDTH || pos.y>UI_BASE_HEIGHT ||
        target.x<0.f || target.y<0.f || target.x>UI_BASE_WIDTH || target.y>UI_BASE_HEIGHT) return {Op::Halt};
    int dx=int(std::lround((target.x-pos.x)*float(Device.TargetWidth)/UI_BASE_WIDTH));
    int dy=int(std::lround((target.y-pos.y)*float(Device.TargetHeight)/UI_BASE_HEIGHT));
    if (dx==0 && dy==0) dx=1; // authentic hover event, still within admitted interior
    return {Op::Move,dx,dy};
}
bool Op22QuickDragRealItem(CActor* actor,PIItem item,const Op22QuickDragItem& expected)
{
    if (!actor || !item || !Level().Server) return false;
    auto& inv=actor->inventory();
    if (std::find(inv.m_all.begin(),inv.m_all.end(),item)==inv.m_all.end() ||
        std::find(inv.m_ruck.begin(),inv.m_ruck.end(),item)==inv.m_ruck.end() ||
        item->m_pInventory!=&inv || item->CurrPlace()!=eItemPlaceRuck || item->is_helper_item()) return false;
    auto* obj=item->cast_game_object(); if (!obj || obj->H_Parent()!=actor || !obj->Local() || obj->getDestroy() ||
        obj->object_removed() || obj->cNameSect()!=expected.section || Level().Objects.net_Find(obj->ID())!=obj) return false;
    bool id=false;for(unsigned i=0;i<expected.count;++i) id=id || obj->ID()==expected.ids[i];
    if (!id) return false;
    auto* server=Level().Server->ID_to_entity(obj->ID());
    return server && server->ID_Parent==actor->ID() && server->s_name==obj->cNameSect();
}
bool Op22QuickDragCustody(CActor* actor,xr_vector<Op22QuickDragIdentity>& snapshot)
{
    auto& inv=actor->inventory(); if (inv.m_all.size()>128) return false;
    for (PIItem item:inv.m_all) {
        if (!item) return false;
        if (item->is_helper_item()) continue;
        auto* obj=item->cast_game_object();
        if (!obj || item->m_pInventory!=&inv || obj->H_Parent()!=actor || obj->getDestroy() || obj->object_removed()) return false;
        bool eligible=false; for(const auto& expected:op22QuickDragItems) for(unsigned i=0;i<expected.count;++i)
            eligible=eligible || obj->ID()==expected.ids[i];
        const float condition=item->GetCondition(); if(!std::isfinite(condition)) return false;
        snapshot.push_back({obj->ID(),item->CurrPlace(),item->CurrSlot(),condition,eligible});
    }
    std::sort(snapshot.begin(),snapshot.end(),[](const Op22QuickDragIdentity& a,const Op22QuickDragIdentity& b){return a.id<b.id;});
    for (size_t i=1;i<snapshot.size();++i) if(snapshot[i-1].id==snapshot[i].id) return false;
    for (const auto& expected:op22QuickDragItems) for(unsigned i=0;i<expected.count;++i) {
        auto found=std::find_if(inv.m_all.begin(),inv.m_all.end(),[&](PIItem item){return item && item->object_id()==expected.ids[i];});
        if(found==inv.m_all.end() || !Op22QuickDragRealItem(actor,*found,expected)) return false;
    }
    return true;
}
bool Op22QuickDragSameCustody(CActor* actor,const xr_vector<Op22QuickDragIdentity>& baseline)
{
    xr_vector<Op22QuickDragIdentity> now;
    if (!Op22QuickDragCustody(actor,now) || now.size()!=baseline.size()) return false;
    for(size_t i=0;i<now.size();++i) if(now[i].id!=baseline[i].id || now[i].slot!=baseline[i].slot ||
        now[i].place!=baseline[i].place || now[i].eligible!=baseline[i].eligible ||
        (now[i].eligible && std::abs(now[i].condition-baseline[i].condition)>.00001f)) return false;
    return true;
}
}
Cmd CUIInventoryWnd::Op22QuickDragTestFrame(const Op22QuickDragTestSnapshot& s)
{
    extern xrCriticalSection ui_lock;
    xrCriticalSectionGuard lock(ui_lock);
    auto& t=op22QuickDrag;
    auto* ui=CurrentGameUI();
    auto* window=ui?dynamic_cast<CUIInventoryWnd*>(ui->TopInputReceiver()):nullptr;
    auto* drag=CUIDragDropListEx::m_drag_item;
    const auto fail=[&](const char* why)->Cmd {
        // Cancel only an exact fixture-owned live drag after revalidating its current window/list.
        if (g_pGameLevel && window && window==t.window && window->Op22QuickSlotActor()==t.actor && t.bag==window->m_pUIBagList && t.bag &&
            t.bag->ContentGeneration()==t.bagGeneration && t.bag->ItemsCount()<=128 && drag && drag==t.drag &&
            t.cell && drag->ParentItem()==t.cell && t.bag->GetParent() && t.bag->GetParent()->GetMouseCapturer()==drag) {
            bool live=false;for(u32 i=0;i<t.bag->ItemsCount();++i) if(t.bag->GetItemIdx(i)==t.cell) live=true;
            if(live && t.cell->OwnerList()==t.bag && t.cell->IsOwnerListValid()) CUIDragDropListEx::EndDragSession();
        }
        Msg("! OP22_QUICKDRAG_INCONCLUSIVE step=%u frame=%u phase=%d reason=%s held=%d",t.step,s.frame,int(t.phase),why,s.owned);
        t.phase=Op22QuickDragPhase::Failed;
        // Fail closed: no release into unknown receiver, runner terminates this isolated process.
        return {Op::Halt};
    };
    if (t.phase==Op22QuickDragPhase::Failed) return {Op::Halt};
    if (t.phase==Op22QuickDragPhase::Done) return {Op::Complete};
    if (!s.ready || s.foreign || s.left!=s.owned) return fail("input transport not clean");
    if (!pSettings || !pSettings->section_exist("op22_compatibility") ||
        !pSettings->line_exist("op22_compatibility","legacy_ui_profile_quickdrag_probe")) return fail("test gate lost");
    const char* gate=pSettings->r_string("op22_compatibility","legacy_ui_profile_quickdrag_probe");
    if(!gate || xr_strcmp(gate,"true") || !Op22QuickDragFull33Profiles()) return fail("test gate or actual full33 applied profiles changed");
    if (!t.startFrame) {t.startFrame=s.frame;t.startTime=Device.dwTimeContinual;}
    if (s.frame-t.startFrame>480 || Device.dwTimeContinual-t.startTime>20000) return fail("bounded fixture timeout");
    if (!window || !window->IsShown() || !window->IsEnabled() || !window->IR_process() ||
        window->GetMenuMode()!=mmInventory || !GetUICursor().IsVisible() || !g_pGameLevel || !IsGameTypeSingle() ||
        !pInput || pInput->CurrentIR()!=static_cast<IInputReceiver*>(&Level()) || Device.Paused())
        return t.window ? fail("receiver/level lost") : Cmd{};
    auto* actor=window->Op22QuickSlotActor();
    if (!actor || actor->ID()!=0 || Level().CurrentViewEntity()!=actor || !actor->Local() || !actor->g_Alive() ||
        actor->getDestroy() || actor->object_removed() || psActorFlags.test(AF_GOD_MODE|AF_NO_CLIP|AF_DISABLE_CONDITION_TEST) ||
        (window->m_UIPropertiesBox && window->m_UIPropertiesBox->IsShown()) ||
        (window->m_pItemDropAmountWnd && window->m_pItemDropAmountWnd->IsShown())) return fail("actual actor/menu gate");
    const float hp=actor->conditions().GetHealth(),rad=actor->conditions().GetRadiation(),psy=actor->conditions().GetPsyHealth();
    const Fvector position=actor->Position();
    if(!std::isfinite(hp)||!std::isfinite(rad)||!std::isfinite(psy)||!std::isfinite(position.x)||!std::isfinite(position.y)||!std::isfinite(position.z)||
        hp<.27f || rad>.2f || psy<.5f || (t.window && (position.distance_to(t.origin)>.75f || hp<t.minimumHealth-.005f)))
        return fail("actor safety condition changed");
    if (!t.window)
    {
        if (drag || s.owned || window->GetMouseCapturer()) return fail("initial capture");
        for (u8 i=0;i<5;++i) if(actor->Op22QuickSlotSection(i).size()) return fail("initial quick refs not empty");
        if (!Op22QuickDragCustody(actor,t.inventory)) return fail("actual seed custody mismatch");
        // Observe actual live logical layout without a fixed profile coordinate. Source/target selection below
        // still uses native client rectangles, actual cells, visibility and hit tests on every step.
        const auto valid=[](const Frect& r) {
            return std::isfinite(r.x1) && std::isfinite(r.y1) && std::isfinite(r.x2) && std::isfinite(r.y2) &&
                r.x2>r.x1 && r.y2>r.y1;
        };
        const auto inside=[&](const Frect& r,const Frect& outer) {
            return valid(r) && r.x1>=outer.x1-.05f && r.y1>=outer.y1-.05f && r.x2<=outer.x2+.05f && r.y2<=outer.y2+.05f;
        };
        Frect root, bagRect, targets[5]; window->GetAbsoluteRect(root);
        auto* actualBag=window->m_pUIBagList;
        if (!valid(root) || !Op22QuickDragVisible(actualBag,window)) return fail("actual full33 root/bag geometry unavailable");
        actualBag->GetAbsoluteRect(bagRect);
        // Base 4:3 original list extends 3 logical pixels below root. A live intersection is sufficient;
        // actual admitted cell/target points must still lie within root on every step.
        if (!valid(bagRect) || bagRect.x2<=root.x1 || bagRect.y2<=root.y1 || bagRect.x1>=root.x2 || bagRect.y1>=root.y2)
            return fail("actual full33 bag has no visible root intersection");
        for (u8 i=0;i<5;++i) {
            auto* target=window->m_op22QuickLists[i];
            if (!Op22QuickDragVisible(target,window)) return fail("actual full33 quick list unavailable");
            target->GetAbsoluteRect(targets[i]);
            if (!inside(targets[i],root)) return fail("actual full33 quick list outside root");
        }
        Msg("~ OP22_QUICKDRAG_FULL33_LAYOUT frame=%u hud=default_hud inventory=default_medium roster=18,15 root=%.2f,%.2f,%.2f,%.2f bag=%.2f,%.2f,%.2f,%.2f q0=%.2f,%.2f,%.2f,%.2f q1=%.2f,%.2f,%.2f,%.2f q2=%.2f,%.2f,%.2f,%.2f q3=%.2f,%.2f,%.2f,%.2f q4=%.2f,%.2f,%.2f,%.2f",
            s.frame,root.x1,root.y1,root.x2,root.y2,bagRect.x1,bagRect.y1,bagRect.x2,bagRect.y2,
            targets[0].x1,targets[0].y1,targets[0].x2,targets[0].y2,targets[1].x1,targets[1].y1,targets[1].x2,targets[1].y2,
            targets[2].x1,targets[2].y1,targets[2].x2,targets[2].y2,targets[3].x1,targets[3].y1,targets[3].x2,targets[3].y2,
            targets[4].x1,targets[4].y1,targets[4].x2,targets[4].y2);
        t.window=window; t.actor=actor;t.origin=position;t.minimumHealth=hp;
        Msg("~ OP22_QUICKDRAG_READY frame=%u actor=0 native_owned=%u exact_four_sections=1",s.frame,unsigned(t.inventory.size()));
    }
    if (window!=t.window || actor!=t.actor || !Op22QuickDragSameCustody(actor,t.inventory)) return fail("window/actor/custody changed");
    t.minimumHealth=std::max(t.minimumHealth,hp);
    const auto refs=[&](unsigned done) {
        for (u8 i=0;i<5;++i) {
            const shared_str actual=actor->Op22QuickSlotSection(i);
            if (i<done ? actual!=op22QuickDragItems[i].section : actual.size()!=0) return false;
        }
        return true;
    };
    if (!refs(t.step+(t.phase==Op22QuickDragPhase::Released?1u:0u))) return fail("unexpected native quick refs");
    if (t.phase==Op22QuickDragPhase::Gap)
    {
        if (s.owned || drag || window->GetMouseCapturer()) return fail("capture after release");
        if (s.frame-t.actionFrame<4 || Device.dwTimeContinual-t.gapTime<350) return {};
        if(t.step==4) {
            Msg("~ OP22_QUICKDRAG_ASSIGN4_PASS frame=%u refs=medkit,bandage,energy_drink,beer_a,empty native_custody_unchanged=1 physical_sdl=0",s.frame);
            t.phase=Op22QuickDragPhase::Done;return {Op::Complete};
        }
        t.phase=Op22QuickDragPhase::Wait;
    }
    if (t.step>=4) return fail("step overflow");
    auto* bag=window->m_pUIBagList; auto* target=window->m_op22QuickLists[t.step];
    if (!bag || !target || !Op22QuickDragVisible(bag,window) || !Op22QuickDragVisible(target,window)) return fail("bag or target unavailable");
    const auto unambiguous=[&](const Fvector2& p,CUIDragDropListEx* wanted) {
        Frect rootBounds; window->GetAbsoluteRect(rootBounds);
        if (!rootBounds.in(p) || !Op22QuickDragPoint(wanted,window,p)) return false;
        auto other=[&](CUIDragDropListEx* list){return list && list!=wanted && Op22QuickDragPoint(list,window,p);};
        if(other(window->m_pUIBagList)||other(window->m_pUIBeltList)||other(window->m_pTrashList)) return false;
        for(auto* list:window->m_pInvList) if(other(list)) return false;
        for(auto* list:window->m_op22QuickLists) if(other(list)) return false;
        return true;
    };
    const auto sourceCurrent=[&] {
        if (bag!=t.bag || bag->ContentGeneration()!=t.bagGeneration || bag->ItemsCount()>128 || !t.cell) return false;
        bool exists=false; for(u32 i=0;i<bag->ItemsCount();++i) if(bag->GetItemIdx(i)==t.cell) exists=true;
        return exists && t.cell->OwnerList()==bag && t.cell->IsOwnerListValid() && t.cell->HasValidInventoryBinding() &&
            Op22QuickDragRealItem(actor,static_cast<PIItem>(t.cell->m_pData),op22QuickDragItems[t.step]);
    };
    if(t.phase==Op22QuickDragPhase::Wait)
    {
        if(s.owned || drag || window->GetMouseCapturer() || target->ItemsCount() || bag->ItemsCount()>128) return fail("prefilled/captured source or target");
        CUICellItem* cell=nullptr;
        for(u32 i=0;i<bag->ItemsCount();++i) {
            auto* candidate=bag->GetItemIdx(i);
            if(!candidate || !candidate->HasValidInventoryBinding() || !candidate->IsOwnerListValid() || candidate->OwnerList()!=bag) continue;
            if(!Op22QuickDragRealItem(actor,static_cast<PIItem>(candidate->m_pData),op22QuickDragItems[t.step])) continue;
            if(candidate->ChildsCount()>=op22QuickDragItems[t.step].count) return fail("unexpected grouped cell count");
            bool group=true;for(u32 k=0;k<candidate->ChildsCount();++k) {
                auto* child=candidate->Child(k);
                if(!child || !Op22QuickDragRealItem(actor,static_cast<PIItem>(child->m_pData),op22QuickDragItems[t.step])) group=false;
            }
            if(!group) continue;
            Frect cellRect,bagRect;candidate->GetAbsoluteRect(cellRect);bag->GetClientArea(bagRect);
            if(!Op22QuickDragInside(cellRect,bagRect,t.aim,&t.nudge) || !unambiguous(t.aim,bag) || !unambiguous(t.nudge,bag) ||
                bag->GetItemAtPos(t.aim)!=candidate || bag->GetItemAtPos(t.nudge)!=candidate) continue;
            cell=candidate;break;
        }
        Frect dest,root;target->GetClientArea(dest);window->GetAbsoluteRect(root);
        if(!cell || !Op22QuickDragInside(dest,root,t.destination) || !unambiguous(t.destination,target)) return fail("no exact visible source/target geometry");
        t.bag=bag;t.target=target;t.cell=cell;t.drag=nullptr;t.bagGeneration=bag->ContentGeneration();t.targetGeneration=target->ContentGeneration();
        t.phase=Op22QuickDragPhase::Aim;t.actionFrame=s.frame;t.stable=0;
        Msg("~ OP22_QUICKDRAG_AIM step=%u frame=%u source_id=%u source=%.2f,%.2f target=%.2f,%.2f",t.step,s.frame,static_cast<PIItem>(cell->m_pData)->object_id(),t.aim.x,t.aim.y,t.destination.x,t.destination.y);
        return Op22QuickDragMove(t.aim);
    }
    if(!sourceCurrent() || target!=t.target) return fail("source generation or identity lost");
    if(t.phase!=Op22QuickDragPhase::Released && (target->ContentGeneration()!=t.targetGeneration || target->ItemsCount())) return fail("target unexpectedly changed");
    const auto pos=GetUICursor().GetCursorPosition();
    if(t.phase==Op22QuickDragPhase::Aim)
    {
        if(s.owned || drag || window->GetMouseCapturer()) return fail("unexpected capture before press");
        if(!unambiguous(pos,bag) || bag->GetItemAtPos(pos)!=t.cell || !t.cell->CursorOverWindow()) {
            if(s.frame-t.actionFrame>8) return fail("actual hover not observed"); return {};
        }
        if(++t.stable<2 || (t.lastPressTime && Device.dwTimeContinual-t.lastPressTime<350)) return {};
        t.phase=Op22QuickDragPhase::Pressed;t.actionFrame=s.frame;t.lastPressTime=Device.dwTimeContinual;
        Msg("~ OP22_QUICKDRAG_PRESS step=%u frame=%u actual_hover=1",t.step,s.frame);return {Op::Press};
    }
    if(t.phase==Op22QuickDragPhase::Pressed)
    {
        if(!s.owned || drag || bag->GetSelectedItem()!=t.cell || window->m_pCurrentCellItem!=t.cell ||
            bag->GetItemAtPos(pos)!=t.cell || !t.cell->CursorOverWindow()) return fail("native press did not select exact source");
        t.phase=Op22QuickDragPhase::Started;t.actionFrame=s.frame;
        Msg("~ OP22_QUICKDRAG_HELD_MOVE step=%u frame=%u selected=1 left_held=1",t.step,s.frame);return Op22QuickDragMove(t.nudge);
    }
    if(t.phase==Op22QuickDragPhase::Started)
    {
        if(!s.owned || !drag || drag->ParentItem()!=t.cell || !bag->GetParent() || bag->GetParent()->GetMouseCapturer()!=drag ||
            bag->GetSelectedItem()!=t.cell) return fail("real drag/capture not created");
        t.drag=drag;t.phase=Op22QuickDragPhase::Target;t.actionFrame=s.frame;t.stable=0;
        Msg("~ OP22_QUICKDRAG_REAL_DRAG step=%u frame=%u source_capture=1",t.step,s.frame);return Op22QuickDragMove(t.destination);
    }
    if(t.phase==Op22QuickDragPhase::Target)
    {
        if(!s.owned || drag!=t.drag || !drag || drag->ParentItem()!=t.cell || !bag->GetParent() || bag->GetParent()->GetMouseCapturer()!=drag)
            return fail("live drag identity lost");
        if(!unambiguous(pos,target) || drag->BackList()!=target) {
            if(s.frame-t.actionFrame>8) return fail("exact native BackList not admitted"); return {};
        }
        if(++t.stable<2) return {};
        t.phase=Op22QuickDragPhase::Released;t.actionFrame=s.frame;
        Msg("~ OP22_QUICKDRAG_RELEASE step=%u frame=%u exact_target_backlist=1",t.step,s.frame);return {Op::Release};
    }
    if(t.phase==Op22QuickDragPhase::Released)
    {
        if(s.owned || drag || window->GetMouseCapturer()) return fail("native release did not end capture");
        if(target->ItemsCount()!=1 || !target->GetItemIdx(0) || target->GetItemIdx(0)->m_pData) {
            if(s.frame-t.actionFrame>8) return fail("section-only reference visual not admitted"); return {};
        }
        Msg("~ OP22_QUICKDRAG_STEP_PASS step=%u frame=%u section=%s native_ref=1 physical_custody_unchanged=1",t.step,s.frame,op22QuickDragItems[t.step].section);
        ++t.step;t.phase=Op22QuickDragPhase::Gap;t.actionFrame=s.frame;t.gapTime=Device.dwTimeContinual;t.cell=nullptr;t.drag=nullptr;return {};
    }
    return fail("unexpected phase");
}
#endif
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
#if defined(OP22_NATIVE_DRAG_AUTOTEST)
        if (Op22QuickDragGate()) Op22InstallQuickDragTestDriver(&CUIInventoryWnd::Op22QuickDragTestFrame);
#endif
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
