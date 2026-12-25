#pragma once

class CInventory;
class CActor;
#include <array>

#include "../../xrUI/Widgets/UIDialogWnd.h"
#include "../../xrUI/Widgets/UIStatic.h"

#include "../../xrUI/Widgets/UIProgressBar.h"

#include "../../xrUI/Widgets/UIPropertiesBox.h"
#include "UIOutfitSlot.h"

#include "UIOutfitInfo.h"
#include "UIActorMenuBase.h"
#include "UIItemInfo.h"
#include "inventory_space.h"

class CArtefact;
class CUI3tButton;
class CUIDragDropListEx;
class CUICellItem;
class CUIItemDropAmountWnd;

// Original OP ui_windows_types registration (verified PE enum constants).
enum class EOp22UIWindowType : int { Unknown=-1, Inventory=0, Trade=1, CarBody=2 };

#if defined(OP22_NATIVE_DRAG_AUTOTEST)
struct Op22QuickDragTestSnapshot;
struct Op22QuickDragTestCommand;
#endif
class CUIInventoryWnd: public CUIActorMenuBase
{
private:
	typedef CUIActorMenuBase inherited;
public:
							CUIInventoryWnd					();
	virtual ~CUIInventoryWnd();
	// OP legacy quick entries are section references, never physical inventory slots.
	bool Op22DropIntoQuickSlot(CUICellItem* item, CUIDragDropListEx* source, CUIDragDropListEx* target);
	void Op22RefreshQuickSlots() { m_op22QuickDirty = true; }

	virtual void			Init							();

	void					InitInventory					();

	virtual void			SendMessage						(CUIWindow *pWnd, s16 msg, void *pData);

	virtual CInventoryOwner* GetInventoryOwner			() { return m_pInvOwner; }

	virtual void			Update							();

	virtual void			Show							(bool status);
	virtual void			HideDialog						() override;

	virtual CUIDragDropListEx*	GetActorList				() { return m_pUIBagList; }
	virtual CUIDragDropListEx*	GetBeltList					() { return m_pUIBeltList; }
	virtual void				UpdateActor					();

    int GetUIWindowType() const { return static_cast<int>(EOp22UIWindowType::Inventory); }
    bool Op22SelectionSuitabilityActive();
    void ClearAllSuitables();
    void SetSuitableBySection(const char* section);
private:
#if defined(OP22_NATIVE_DRAG_AUTOTEST)
    static Op22QuickDragTestCommand Op22QuickDragTestFrame(const Op22QuickDragTestSnapshot& snapshot);
#endif
	static constexpr int Op22QuickUiCount = 5;
	std::array<CUIDragDropListEx*, Op22QuickUiCount> m_op22QuickLists{};
	std::array<shared_str, Op22QuickUiCount> m_op22QuickShownSections{};
	bool m_op22QuickDirty = true;
	u32 m_op22QuickLastFrame = 0;
	CActor* Op22QuickSlotActor();
	int Op22QuickSlotIndex(const CUIDragDropListEx* list) const;
	void Op22InitQuickSlots(CUIXml& uiXml);
	void Op22ClearQuickVisuals();
	void Op22UpdateQuickVisuals();
	bool Op22OnQuickSourceDrop(CUICellItem* reference);
	bool Op22OnQuickSourceDblClick(CUICellItem* reference);
protected:
    std::array<CUIDragDropListEx*, 12> Op22SuitableLists();
    void InvalidateDerivedCellRefsForList(CUIDragDropListEx* list) override;
    void InvalidateDerivedCellRefsForCell(CUICellItem* cell) override;
	CUIStatic					UIBeltSlots;
	CUIStatic					UIBack;
	CUIStatic*					UIRankFrame;
	CUIStatic*					UIRank;

	CUIStatic					UIBagWnd;
	CUIStatic					UIMoneyWnd;
	CUIStatic					UIDescrWnd;
	CUIFrameWindow				UIPersonalWnd;

	CUI3tButton*				UIExitButton;

	CUIStatic					UIStaticBottom;
	CUIStatic					UIStaticTime;
	CUIStatic					UIStaticTimeString;

	CUIStatic					UIStaticPersonal;

	CUIDragDropListEx*			m_pUIBagList;
	CUIDragDropListEx*			m_pUIBeltList;
	
	CUIStatic					UIProgressBack;
	CUIStatic					UIProgressBack_rank;
	CUIProgressBar				UIProgressBarHealth;
	CUIProgressBar				UIProgressBarPsyHealth;
	CUIProgressBar				UIProgressBarRadiation;
	CUIProgressBar				UIProgressBarRank;

	//информация о персонаже
	CUIOutfitInfo				UIOutfitInfo;

	CInventoryOwner*			m_pInvOwner;
	
	virtual void				SetCurrentItem				(CUICellItem* itm);

	TIItemContainer				ruck_list;
	u32							m_iCurrentActiveSlot;
};
