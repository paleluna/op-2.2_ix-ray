#pragma once
#include "UIGameLog.h"

#include "../HudSound.h"
#include "../../xrEngine/AI/alife_space.h"
#include "../EntityCondition.h"
#include "UICarPanel.h"
#include "../../xrUI/Widgets/UI3dStatic.h"

#include "UINavigationHudTypes.h"
#include "UIHudQuickSlotFx.h"
#include <array>

// Original OP flags 0x8000/0x10000 collide with IX modern HUD options. Keep
// independent state under original console command names, not shared bit masks.
inline constexpr u32 Op22QuickHudVisible = 1u << 0;
inline constexpr u32 Op22QuickHudEmptyVisible = 1u << 1;
extern Flags32 g_op22QuickHudFlags;
extern int g_op22QuickHudAnimTime;

class	CUIPdaMsgListItem;
class	CLAItem;
class CUIZoneMap;
class CUICompassBar;
class CUIProgressBar;
class CActor;
class	CUIScrollView;
struct	GAME_NEWS_DATA;
class	CMissile;
class	CInventoryItem;
class	CUIHudStatesWnd;
class	CUIMotionIcon;
class	CUIArtefactPanel;
class	CUIStackPanel;
class	CUI3dStatic;
class	CUINavigationHudController;

class CUIMainIngameWnd final :
	public CUIWindow
{
public:
	CUIMainIngameWnd();
	virtual ~CUIMainIngameWnd();

	virtual void Init();
    void Op22NotifyQuickSlotUse(u8 index, const shared_str& section);
	virtual void Draw();
	virtual void Update();
	CUIScrollView* GetIconsView() const { return m_UIIcons; }

	virtual CUIWindow* ui_cast_window() { return this; }

protected:

	CUIStatic* m_ind_sleepiness = nullptr;
	CUIStatic* m_ind_thirst = nullptr;
	CUIStatic* m_ind_intoxication = nullptr;
	CUIStatic* m_ind_burning = nullptr;

	CUIStatic* m_icon_microphone = nullptr;
	CUIStatic*			m_voice_distance = nullptr;
public:
	CUIStatic* m_ind_boost_psy = nullptr;
	CUIStatic* m_ind_boost_radia = nullptr;
	CUIStatic* m_ind_boost_chem = nullptr;
	CUIStatic* m_ind_boost_wound = nullptr;
	CUIStatic* m_ind_boost_weight = nullptr;
	CUIStatic* m_ind_boost_health = nullptr;
	CUIStatic* m_ind_boost_power = nullptr;
	CUIStatic* m_ind_boost_rad = nullptr;

	CUIStatic* m_ind_weapon_broken = nullptr;
	CUIStatic* m_ind_helmet_broken = nullptr;
	CUIStatic* m_ind_outfit_broken = nullptr;
	CUIStatic* m_ind_overweight = nullptr;
	CUIStatic* m_ind_overvolume = nullptr;

	CUIStatic* m_ind_bleeding = nullptr;
	CUIStatic* m_ind_radiation = nullptr;
	CUIStatic* m_ind_starvation = nullptr;
	CUIStatic* m_ind_psy = nullptr;

	CUIStatic* UIStaticDiskIO;
	CUIStatic*			UIStaticQuickHelp;
	CUIMotionIcon* UIMotionIcon;
	CUIZoneMap* UIZoneMap;
	CUICompassBar* UICompassBar;

	CUIStackPanel* UIStackPanelBoosters;
	CUIStackPanel* UIStackPanelIndicators;

	//иконка, показывающая количество активных PDA
	CUIStatic*			UIPdaOnline;

	CUIHudStatesWnd* m_ui_hud_states;

public:
	void			ShowZoneMap(bool status);
	void			DrawZoneMap();
	void			UpdateZoneMap();

	void			SetNavigationMode(ENavigationHudMode mode);
	void			SetNavigationModeBool(bool compassBar);
	bool			IsCompassBarMode() const;
	ENavigationHudState NavigationState() const;

	bool			ValidateNavigationOwnership(shared_str& outError) const;
	bool			RunNavigationOwnershipSmoke(u32 toggleCount = 20);

	void			DrawMainIndicatorsForInventory();
	void			DrawInventoryNeeds();

	// Quick slots panel visibility / fade control
	void			ShowQuickSlotsPanel();
	void			HideQuickSlotsPanelImmediate();
	void			TickQuickSlotsPanelFade();
	void			TickQuickSlotsFx();
	void			SetQuickSlotsPanelVisible(bool visible);

	CUIHudStatesWnd* get_hud_states() { return m_ui_hud_states; } //temp
	void				OnSectorChanged(int sector);

	xr_vector<CUI3dStatic* > m_quick_slots_icons;
	xr_vector<u32> m_quick_slots_counter_base_color;
	xr_vector<CUIHudQuickSlotFx> QuickSlotFx;
	CUIStatic* m_QuickSlotText1 = nullptr;
	CUIStatic* m_QuickSlotText2 = nullptr;
	CUIStatic* m_QuickSlotText3 = nullptr;
	CUIStatic* m_QuickSlotText4 = nullptr;

private:
    bool m_op22LegacyProfileWidgets = false;
    CUIStatic* m_op22HudClock = nullptr;             // map background owns
    CUIStatic* m_op22RadiationRoot = nullptr;        // HUD owns
    CUIProgressBar* m_op22RadiationBar = nullptr;    // radiation root owns
    CUIStatic* m_op22RadiationDanger = nullptr;      // HUD owns
    CUIStatic* m_op22WeightWarning = nullptr;        // manual ownership, scroll borrowed
    CUIStatic* m_op22ExoWarning = nullptr;           // manual ownership, scroll borrowed
    xr_vector<float> m_op22RadiationThresholds;
    xr_vector<float> m_op22WeightThresholds;
    xr_vector<float> m_op22ExoThresholds;
    void InitOp22ProfileWidgets(CUIXml& uiXml);
    void UpdateOp22ProfileWidgets(CActor* actor);
    void ResetOp22ProfileWidgets();
    void DestroyOp22ProfileWarnings();
    static constexpr int Op22QuickHudCount = 5;
    struct Op22QuickHudSlot
    {
        CUIWindow* frame = nullptr;
        CUIStatic* icon = nullptr;
        CUIStatic* key = nullptr;
        CUIStatic* count = nullptr;
        shared_str section;
        bool iconReady = false;
        shared_str blinkSection;
        u32 blinkStart = 0;
        u32 blinkDuration = 0;
        bool blinkActive = false;
        u32 baseTint = 0xffffffffu;
    };
    std::array<Op22QuickHudSlot, Op22QuickHudCount> m_op22QuickHudSlots{};
    CUIWindow* m_op22QuickHudPanel = nullptr;
    bool m_op22QuickHudReady = false;
    float m_op22QuickHudCellWidth = 0.f;
    float m_op22QuickHudCellHeight = 0.f;
    float m_op22QuickHudIndent = 0.f;
    void InitOp22QuickHud(CUIXml& uiXml);
    void UpdateOp22QuickHud();
    void TickOp22QuickHudAnimations();
protected:
// Panel fade state
	bool				m_quick_slots_visible = false;                 // Temporary visibility (auto-hides after delay)
	bool				m_quick_slots_force_visible = false;           // Forced visibility (manual toggle, blocks auto-hide)
	bool				m_quick_slots_force_visible_by_key = false;    // Track if force visibility was set by key press
	float				m_quick_slots_alpha = 0.0f;                    // Alpha value for fade effect (0.0 = transparent, 1.0 = opaque)
	float				m_quick_slots_last_interaction_time = 0.0f;    // Timestamp of last interaction for auto-hide timer
	float				m_quick_slots_show_speed = 3.0f;               // Speed of panel appearance
	float				m_quick_slots_hide_speed = 4.0f;               // Speed of panel disappearance
	float				m_quick_slots_hide_delay = 2.0f;               // Delay before auto-hide in seconds
	bool				m_quick_slots_auto_hide_active = false;        // Tracks auto-hide mode for runtime toggles
	bool				m_quick_slots_empty_red_glow_counter = true;   // Enable red glow for empty slot counter
	bool				m_quick_slots_empty_red_glow_icon = true;      // Enable red glow for empty slot icon
	float				m_quick_slots_empty_red_intensity = 1.0f;      // Red color intensity for empty slots (0.0 - 1.0)

protected:

	// 5 статиков для отображения иконок:
	// - сломанного оружия(only mp)
	// - радиации
	// - ранения
	// - голода
	// - усталости
	CUIStatic* 			UIWeaponJammedIcon;
	CUIStatic*			UIRadiaitionIcon;
	CUIStatic*			UIWoundIcon;
	CUIStatic*			UIStarvationIcon;
	CUIStatic*			UIPsyHealthIcon;
	CUIStatic* 			UIInvincibleIcon;
//	CUIStatic			UISleepIcon;
	CUIStatic* 			UIArtefactIcon;
	CUIStatic* 			UIThirstIcon = nullptr;
	CUIStatic* 			UISleepinessIcon = nullptr;
	CUIStatic* 			UIIntoxicationIcon = nullptr;

	CUIScrollView* m_UIIcons = nullptr;
	CUIWindow* m_pMPChatWnd;
	CUIWindow* m_pMPLogWnd;
	bool				useLegacyIndicators;
	CUINavigationHudController* m_navigationHud = nullptr;

protected:
	bool				EnsureCompassBar();
	bool				IsCompassBarInitialized() const;
	bool				IsCompassBarActive() const;
	void				SyncNavigationVisibility();
	void				UpdateNavigationHud();
	void				DrawNavigationHud();
	void				RebindNavigationChildren();
	void				PersistNavigationMode(ENavigationHudMode mode);
	void				SettleNavigationState(ENavigationHudState state, ENavigationHudMode mode);

	// Car
	CUICarPanel UICarPanel;


	bool m_ind_bleeding_svg_inited;
	bool m_ind_weapon_broken_svg_inited;
	bool m_ind_helmet_broken_svg_inited;
	bool m_ind_outfit_broken_svg_inited;
	bool m_ind_overweight_svg_inited;
	bool m_ind_overvolume_svg_inited;
	bool m_ind_radiation_svg_inited;
	bool m_ind_starvation_svg_inited;

	bool m_ind_boost_psy_svg_inited;
	bool m_ind_boost_radia_svg_inited;
	bool m_ind_boost_chem_svg_inited;
	bool m_ind_boost_wound_svg_inited;
	bool m_ind_boost_weight_svg_inited;
	bool m_ind_boost_health_svg_inited;
	bool m_ind_boost_power_svg_inited;
	bool m_ind_boost_rad_svg_inited;
public:
	CUIArtefactPanel* m_artefactPanel = nullptr;

	// Енумы соответсвующие предупреждающим иконкам 
	enum EWarningIcons
	{
		ewiAll = 0,
		ewiWeaponJammed,
		ewiRadiation,
		ewiWound,
		ewiStarvation,
		ewiPsyHealth,
//		ewiSleep,
		ewiInvincible,
		ewiArtefact,
		ewiThirst,
		ewiSleepiness,
		ewiIntoxication,
		ewiCount
	};

	void				SetMPChatLog(CUIWindow* pChat, CUIWindow* pLog);

	// Задаем цвет соответствующей иконке
	void				SetWarningIconColor(EWarningIcons icon, const u32 cl);
	void				TurnOffWarningIcon(EWarningIcons icon);

	// Пороги изменения цвета индикаторов, загружаемые из system.ltx
	typedef				xr_map<EWarningIcons, xr_vector<float> >	Thresholds;
	typedef				Thresholds::iterator						Thresholds_it;
	Thresholds			m_Thresholds;

	// Енум перечисления возможных мигающих иконок
	enum EFlashingIcons
	{
		efiPdaTask = 0,
		efiMail
	};

	void				SetFlashIconState_(EFlashingIcons type, bool enable);

	void				AnimateContacts(bool b_snd);
	HUD_SOUND_ITEM		m_contactSnd;

	void				ReceiveNews(GAME_NEWS_DATA* news);
	void				UpdateMainIndicators();

	void				SetActiveVoiceIcon(bool active);
	void				SetVoiceDistance(u8 distance);

protected:
	void				UpdateBoosterIndicators(const CEntityCondition::BOOSTER_MAP& influences);
	void				UpdateQuickSlots();
	void				SetWarningIconColorUI(CUIStatic* s, const u32 cl);
	void				InitFlashingIcons(CUIXml* node);
	void				DestroyFlashingIcons();
	void				UpdateFlashingIcons();
	//	void				UpdateActiveItemInfo			();

	//	void				SetAmmoIcon						(const shared_str& seсt_name);

		// first - иконка, second - анимация
	using FlashingIcons = xr_map<EFlashingIcons, CUIStatic*>;
	using FlashingIcons_it = FlashingIcons::iterator;

	FlashingIcons		m_FlashingIcons;

	//	CMissile*			m_pGrenade;
	//	CInventoryItem*		m_pItem;

		// Отображение подсказок при наведении прицела на объект
	void				RenderQuickInfos();

public:
	CUICarPanel& CarPanel() { return UICarPanel; };
	CUIMotionIcon* MotionIcon() { return UIMotionIcon; }
	void				OnConnected();
	void				reset_ui();

protected:
	CInventoryItem* m_pPickUpItem;
    CUI3dStatic* UIPickUpItemIcon;

	float				m_iPickUpItemIconX;
	float				m_iPickUpItemIconY;
	float				m_iPickUpItemIconWidth;
	float				m_iPickUpItemIconHeight;

	void				UpdatePickUpItem();
public:
	void				SetPickUpItem(CInventoryItem* PickUpItem);
#ifdef DEBUG
	void				draw_adjust_mode();
#endif
};
