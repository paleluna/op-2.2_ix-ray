// Display-only synthetic storage cells. No actual game inventory objects are created.
// Original OP synthetic weapon/outfit types are distinct; UI overlays follow the
// original configured section/offset and charge marker, not actual weapon behavior.
class CUIOp22WeaponSectionCell final : public CUIOp22SectionCell
{
public:
    enum Part { Scope, Silencer, Launcher, Count };
private:
    struct Overlay
    {
        CUIStatic* icon = nullptr;
        InventoryUtilities::InventoryIconParams params{};
        Fvector2 offset{};
    };
    Overlay overlays[Count];
    void Layout(Overlay& overlay)
    {
        auto* icon=overlay.icon;
        if(!icon||GetWidth()<=0.f||GetHeight()<=0.f)return;
        const auto& p=overlay.params;
        const float iw=INV_GRID_WIDTH(p.scaleIcon),ih=INV_GRID_HEIGHT(p.scaleIcon);
        if(iw<=0.f||ih<=0.f||m_grid_size.x<1||m_grid_size.y<1)return;
        const bool rotate=Heading();
        // Same IX native 2D inventory icon layout as CUIWeaponCellItem::InitAddon;
        // all metadata is display-only, from the original synthetic record section.
        Fvector2 scale;scale.set((rotate?GetHeight():GetWidth())/(iw*m_grid_size.x),
                                 (rotate?GetWidth():GetHeight())/(ih*m_grid_size.y));
        Fvector2 sz;sz.set(p.inv_grid_width*iw,p.inv_grid_height*ih);
        Frect uv;uv.lt.set(p.inv_grid_x*iw,p.inv_grid_y*ih);uv.rb.add(uv.lt,sz);
        sz.mul(scale);
        Fvector2 pos=overlay.offset;
        if(rotate)
        {
            icon->SetWndSize(Fvector2().set(sz.y,sz.x));
            pos.set(overlay.offset.y*scale.y,GetHeight()-overlay.offset.x*scale.x-sz.x);
            pos.x*=UI().get_current_kx();
        }
        else
        {
            icon->SetWndSize(sz);pos.mul(scale);
        }
        icon->SetWndPos(pos);icon->SetTextureRect(uv);icon->SetStretchTexture(true);icon->EnableHeading(rotate);
        if(rotate){icon->SetHeading(GetHeading());icon->SetHeadingPivot(Fvector2().set(0.f,0.f),Fvector2().set(0.f,icon->GetWndSize().y),true);}
        else icon->ResetHeadingPivot();
    }
public:
    CUIOp22WeaponSectionCell(const char* name,float value):CUIOp22SectionCell(name,value,true){}
    void AttachPart(Part part)
    {
        auto& overlay=overlays[part];if(overlay.icon)return; // original attach is idempotent by category
        static const char* const sectionKeys[]={"scope_name","silencer_name","grenade_launcher_name"};
        static const char* const xKeys[]={"scope_x","silencer_x","grenade_launcher_x"};
        static const char* const yKeys[]={"scope_y","silencer_y","grenade_launcher_y"};
        const char* base=Section();
        if(!pSettings->line_exist(base,sectionKeys[part])||!pSettings->line_exist(base,xKeys[part])||!pSettings->line_exist(base,yKeys[part]))
        {Msg("! OP22 synthetic storage icon has missing configured overlay: %s (%s)",base,sectionKeys[part]);return;}
        const char* section=pSettings->r_string(base,sectionKeys[part]);
        if(!section||!*section||!pSettings->section_exist(section))
        {Msg("! OP22 synthetic storage icon has unknown configured overlay section: %s",base);return;}
        auto params=InventoryUtilities::GetInventoryIconParams(section);
        if(params.inv_grid_width<1.f||params.inv_grid_height<1.f||params.scaleIcon<=0.f)
        {Msg("! OP22 synthetic storage icon has invalid overlay metadata: %s",section);return;}
        overlay.params=params;
        overlay.offset.set(float(pSettings->r_s32(base,xKeys[part])),float(pSettings->r_s32(base,yKeys[part])));
        overlay.icon=new CUIStatic();overlay.icon->SetAutoDelete(true);overlay.icon->SetShader(InventoryUtilities::GetEquipmentIconsShader(params.icons_texture));
        overlay.icon->TextureOn();overlay.icon->SetTextureColor(GetTextureColor());AttachChild(overlay.icon);Layout(overlay);
    }
    void DetachPart(Part part)
    {
        auto& overlay=overlays[part];if(!overlay.icon)return;
        DetachChild(overlay.icon);overlay.icon=nullptr; // native child owns and releases exactly one overlay
    }
    void SetTextureColor(u32 color)override
    {
        CUIOp22SectionCell::SetTextureColor(color);
        for(auto& overlay:overlays)if(overlay.icon)overlay.icon->SetTextureColor(color);
    }
    void Update()override
    {
        CUIOp22SectionCell::Update();if(!IsOwnerListValid())return;
        for(auto& overlay:overlays)Layout(overlay);
    }
};
class CUIOp22OutfitSectionCell final : public CUIOp22SectionCell
{
    shared_str chargeSection;
    float charge=0.f;
    CUIStatic* chargeMarker=nullptr;
    float markerIndent=0.f;
    // Exact current OP cell_item.xml ci_exo_charge is left_top; all four
    // original corner choices have the same fixed size/inset semantics.
    bool right=false,bottom=false;
    void LayoutMarker()
    {
        if(!chargeMarker)return;
        const auto size=chargeMarker->GetWndSize();
        chargeMarker->SetWndPos(Fvector2().set(right?GetWidth()-markerIndent-size.x:markerIndent,
                                               bottom?GetHeight()-markerIndent-size.y:markerIndent));
    }
public:
    CUIOp22OutfitSectionCell(const char* name,float value):CUIOp22SectionCell(name,value,true)
    {
        CUIXml xml;
        if(!xml.Load(CONFIG_PATH,UI_PATH,"cell_item.xml")||!xml.NavigateToNode("ci_exo_charge",0))
        {Msg("! OP22 original synthetic outfit charge marker XML absent");return;}
        const char* position=xml.ReadAttrib("ci_exo_charge",0,"position","left_top");
        right=!xr_strcmp(position,"right_top")||!xr_strcmp(position,"right_bottom");
        bottom=!xr_strcmp(position,"left_bottom")||!xr_strcmp(position,"right_bottom");
        markerIndent=xml.ReadAttribFlt("ci_exo_charge",0,"indent",0.f);
        chargeMarker=new CUIStatic();
        if(!CUIXmlInit::InitStatic(xml,"ci_exo_charge",0,chargeMarker,false))
        {xr_delete(chargeMarker);Msg("! OP22 original synthetic outfit charge marker texture/layout absent");return;}
        chargeMarker->SetAutoDelete(true);chargeMarker->Show(false);AttachChild(chargeMarker);
    }
    void AttachAccum(const char* section,float value)
    {
        // Original RTTI-specific state stores the section and value as-is.
        // The small original UI marker signals *presence* of the battery;
        // detailed charge is already drawn by the storage info pane.
        if(!section||!*section||!std::isfinite(value)||!pSettings->section_exist(section))
        {Msg("! OP22 synthetic outfit charge marker received invalid stored display record");return;}
        chargeSection=section;charge=value;
        if(chargeMarker){chargeMarker->Show(true);LayoutMarker();}
    }
    void DetachAccum(){chargeSection=nullptr;charge=0.f;if(chargeMarker)chargeMarker->Show(false);}
    void Update()override
    {
        CUIOp22SectionCell::Update();if(!IsOwnerListValid())return;
        if(chargeMarker){chargeMarker->Show(chargeSection.size()!=0);if(chargeMarker->IsShown())LayoutMarker();}
    }
};

bool CanCreateSyntheticConditionSection(const char* section)
{
    if(!section||!*section||!pSettings->section_exist(section))return false;
    const auto icon=InventoryUtilities::GetInventoryIconParams(section);
    return icon.inv_grid_width>=1.f&&icon.inv_grid_height>=1.f;
}
CUICellItem* CreateWeaponSectionCondition(const char* section,float value)
{return CanCreateSyntheticConditionSection(section)?new CUIOp22WeaponSectionCell(section,value):nullptr;}
CUICellItem* CreateOutfitSectionCondition(const char* section,float value)
{return CanCreateSyntheticConditionSection(section)?new CUIOp22OutfitSectionCell(section,value):nullptr;}
CUIOp22WeaponSectionCell* ScriptWeaponSection(CUICellItem* cell)
{return cell&&CUIWindow::IsAliveWindow(cell)?dynamic_cast<CUIOp22WeaponSectionCell*>(cell):nullptr;}
CUIOp22OutfitSectionCell* ScriptOutfitSection(CUICellItem* cell)
{return cell&&CUIWindow::IsAliveWindow(cell)?dynamic_cast<CUIOp22OutfitSectionCell*>(cell):nullptr;}
void AttachDisplayScope(CUICellItem* cell){if(auto* s=ScriptWeaponSection(cell))s->AttachPart(CUIOp22WeaponSectionCell::Scope);else Msg("! AttachScope: invalid synthetic display cell");}
void DetachDisplayScope(CUICellItem* cell){if(auto* s=ScriptWeaponSection(cell))s->DetachPart(CUIOp22WeaponSectionCell::Scope);else Msg("! DetachScope: invalid synthetic display cell");}
void AttachDisplaySilencer(CUICellItem* cell){if(auto* s=ScriptWeaponSection(cell))s->AttachPart(CUIOp22WeaponSectionCell::Silencer);else Msg("! AttachSilencer: invalid synthetic display cell");}
void DetachDisplaySilencer(CUICellItem* cell){if(auto* s=ScriptWeaponSection(cell))s->DetachPart(CUIOp22WeaponSectionCell::Silencer);else Msg("! DetachSilencer: invalid synthetic display cell");}
void AttachDisplayLauncher(CUICellItem* cell){if(auto* s=ScriptWeaponSection(cell))s->AttachPart(CUIOp22WeaponSectionCell::Launcher);else Msg("! AttachGrenadeLauncher: invalid synthetic display cell");}
void DetachDisplayLauncher(CUICellItem* cell){if(auto* s=ScriptWeaponSection(cell))s->DetachPart(CUIOp22WeaponSectionCell::Launcher);else Msg("! DetachGrenadeLauncher: invalid synthetic display cell");}
void AttachDisplayAccum(CUICellItem* cell,const char* section,float value){if(auto* s=ScriptOutfitSection(cell))s->AttachAccum(section,value);else Msg("! AttachAccum: invalid synthetic display cell");}
void DetachDisplayAccum(CUICellItem* cell){if(auto* s=ScriptOutfitSection(cell))s->DetachAccum();else Msg("! DetachAccum: invalid synthetic display cell");}
