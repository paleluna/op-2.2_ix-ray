
#ifdef NDEBUG
#undef NDEBUG
#endif
#include <cassert>
#include <cstdio>
#include <cstring>
#include <cmath>
#include <string>
#include <map>
#include <vector>
#include <algorithm>
#include <set>
using u32=unsigned;
#define INV_GRID_WIDTH(x) (50.f*(x))
#define INV_GRID_HEIGHT(x) (50.f*(x))
#define CONFIG_PATH "configs"
#define UI_PATH "ui"
int xr_strcmp(const char*a,const char*b){return std::strcmp(a,b);}void Msg(const char*,...){}
template<class T>void xr_delete(T*&x){delete x;x=nullptr;}
struct Fvector2{float x=0,y=0;Fvector2&set(float a,float b){x=a;y=b;return *this;}void mul(Fvector2 o){x*=o.x;y*=o.y;}void add(Fvector2 a,Fvector2 b){x=a.x+b.x;y=a.y+b.y;}};
struct Frect{Fvector2 lt,rb;};struct Ivector2{int x=2,y=1;};
struct shared_str{std::string value;shared_str& operator=(const char*p){value=p?p:"";return *this;}size_t size()const{return value.size();}};
struct CUIWindow{static std::set<const CUIWindow*> live;CUIWindow(){live.insert(this);}virtual~CUIWindow(){live.erase(this);}static bool IsAliveWindow(const CUIWindow*w){return live.count(w)>0;}};std::set<const CUIWindow*>CUIWindow::live;
int children_destroyed=0;
struct CUIStatic:CUIWindow{bool autod=false,shown=true,heading=false,stretch=false,texture=false;float angle=0;u32 color=0xffffffff;Fvector2 size{100,50},pos;Frect rect;int shader=0;std::vector<CUIStatic*>children;
 virtual~CUIStatic(){for(auto*p:children){if(p->autod)delete p;}++children_destroyed;}void SetAutoDelete(bool x){autod=x;}void SetShader(int x){shader=x;}void TextureOn(){texture=true;}virtual void SetTextureColor(u32 c){color=c;}virtual u32 GetTextureColor() const{return color;}
 void AttachChild(CUIStatic*w){assert(w&&std::find(children.begin(),children.end(),w)==children.end());children.push_back(w);}void DetachChild(CUIStatic*w){auto i=std::find(children.begin(),children.end(),w);assert(i!=children.end());children.erase(i);if(w->autod)delete w;}
 void SetWndSize(Fvector2 s){size=s;}Fvector2 GetWndSize(){return size;}float GetWidth(){return size.x;}float GetHeight(){return size.y;}void SetWndPos(Fvector2 p){pos=p;}void SetTextureRect(Frect r){rect=r;}void SetStretchTexture(bool q){stretch=q;}void EnableHeading(bool q){heading=q;}bool Heading(){return heading;}void SetHeading(float a){angle=a;}float GetHeading(){return angle;}void SetHeadingPivot(Fvector2,Fvector2,bool){}void ResetHeadingPivot(){}void Show(bool q){shown=q;}bool IsShown(){return shown;}
};
struct CUICellItem:CUIStatic{void*m_pData=nullptr;Ivector2 m_grid_size{};virtual void Update(){};bool IsOwnerListValid(){return true;}};
struct CUIOp22SectionCell:CUICellItem{std::string section;float condition;CUIOp22SectionCell(const char*s,float v,bool):section(s),condition(v){};const char*Section(){return section.c_str();}void Update()override{}};
struct UIManager{float get_current_kx(){return 1.2f;}};UIManager UI(){return {};}
struct Settings{std::map<std::string,std::map<std::string,std::string>>values;bool section_exist(const char*s){return s&&values.count(s);}bool line_exist(const char*s,const char*k){return section_exist(s)&&values[s].count(k);}const char*r_string(const char*s,const char*k){return values[s][k].c_str();}int r_s32(const char*s,const char*k){return std::stoi(values[s][k]);}};
Settings settings,*pSettings=&settings;
namespace InventoryUtilities{struct InventoryIconParams{float scaleIcon=1.f,inv_grid_x=0,inv_grid_y=0,inv_grid_width=1,inv_grid_height=1;const char*icons_texture="test_sprite";};InventoryIconParams GetInventoryIconParams(const char*){return {};}int GetEquipmentIconsShader(const char*){return 17;}}
struct CUIXml{bool Load(const char*,const char*,const char*f){return !std::strcmp(f,"cell_item.xml");}bool NavigateToNode(const char*f,int){return !std::strcmp(f,"ci_exo_charge");}const char*ReadAttrib(const char*,int,const char*,const char*){return "left_top";}float ReadAttribFlt(const char*,int,const char*,float){return 3.f;}};
struct CUIXmlInit{static bool InitStatic(CUIXml&,const char*f,int,CUIStatic*w,bool){if(std::strcmp(f,"ci_exo_charge"))return false;w->SetWndSize(Fvector2().set(15.f,25.f));w->TextureOn();return true;}};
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



int main(){
 settings.values["display"]={{"scope_name","sprite_a"},{"scope_x","10"},{"scope_y","5"},{"silencer_name","sprite_b"},{"silencer_x","20"},{"silencer_y","10"},{"grenade_launcher_name","sprite_c"},{"grenade_launcher_x","30"},{"grenade_launcher_y","15"}};
 for(const char*s:{"sprite_a","sprite_b","sprite_c","battery_record","outfit_record"})settings.values[s]={};
 assert(!CreateWeaponSectionCondition("unknown",.5f)&&!CreateOutfitSectionCondition("unknown",.5f));
 {
  auto* base=CreateWeaponSectionCondition("display",.61f);assert(base&&base->m_pData==nullptr);auto*cell=ScriptWeaponSection(base);assert(cell&&!ScriptOutfitSection(base)&&cell->condition==.61f);
  AttachDisplayScope(cell);AttachDisplayScope(cell);assert(cell->children.size()==1);auto*first=cell->children[0];assert(first->texture&&first->shader==17&&first->pos.x==10.f&&first->pos.y==5.f&&first->size.x==50.f&&first->size.y==50.f);
  AttachDisplaySilencer(cell);AttachDisplayLauncher(cell);assert(cell->children.size()==3);auto*third=cell->children[2];cell->SetTextureColor(0xff00ff00);assert(first->color==0xff00ff00&&third->color==0xff00ff00);
  cell->SetWndSize({50,100});cell->EnableHeading(true);cell->SetHeading(1.5708f);cell->Update();assert(first->Heading()&&std::abs(first->pos.x-6.f)<.001f&&first->pos.y==40.f&&first->size.x==50.f&&first->size.y==50.f);
  int before=children_destroyed;DetachDisplaySilencer(cell);DetachDisplaySilencer(cell);assert(children_destroyed==before+1&&cell->children.size()==2&&CUIWindow::IsAliveWindow(first)&&CUIWindow::IsAliveWindow(third));
  DetachDisplayScope(cell);assert(cell->children.size()==1&&CUIWindow::IsAliveWindow(third));delete cell;assert(!CUIWindow::IsAliveWindow(third));
 }
 {
  auto*base=CreateOutfitSectionCondition("outfit_record",.4f);assert(base&&base->m_pData==nullptr);auto*cell=ScriptOutfitSection(base);assert(cell&&!ScriptWeaponSection(base)&&cell->condition==.4f&&cell->children.size()==1);auto*mark=cell->children[0];assert(!mark->IsShown()&&mark->size.x==15.f&&mark->size.y==25.f&&mark->texture);
  AttachDisplayScope(cell);assert(cell->children.size()==1&&!mark->IsShown());AttachDisplayAccum(cell,"battery_record",.37f);assert(mark->IsShown()&&mark->pos.x==3.f&&mark->pos.y==3.f);cell->Update();assert(mark->IsShown()&&cell->m_pData==nullptr);
  AttachDisplayAccum(cell,"battery_record",.81f);assert(cell->children.size()==1);DetachDisplayAccum(cell);cell->Update();assert(!mark->IsShown());DetachDisplayAccum(cell);delete cell;assert(!CUIWindow::IsAliveWindow(mark));
 }
 assert(CUIWindow::live.empty());std::puts("PASS exact synthetic storage display class model: real section factory type, no live inventory pointer, idempotent overlay attach/detach, configured sprite offsets and rotated layout, color propagation, original 15x25 left-top charge marker from actual XML, attach/detach/lifetime. MODEL ONLY.");
}
