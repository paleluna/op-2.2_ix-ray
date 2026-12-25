#pragma once
#include "../../xrUI/Widgets/UIWindow.h"
#include "../../xrUI/Widgets/UI3dStatic.h"
class CUIXml;
class CArtefact;

class CUIArtefactPanel : public CUIWindow
{
public:
	CUIArtefactPanel			();
	~CUIArtefactPanel			();

	virtual void InitIcons		(const xr_vector<const CArtefact*>& artefacts);
	virtual void Draw			();
			void InitFromXML	(CUIXml& xml, const char* path, int index);

protected:
    bool m_op22Center = false;
	float						m_fScale;
	Fvector2					m_cell_size;
	xr_vector<CUI3dStatic*> m_statics;
};
