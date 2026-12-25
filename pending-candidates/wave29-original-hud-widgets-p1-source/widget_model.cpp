#include <string>
#include <vector>
#include <map>
#include <algorithm>
#include <cmath>
#include <cstring>
#include <cassert>
#include <cctype>
#include <cstdlib>
#include <iostream>
using u32=unsigned;using u16=unsigned short;template<class T>using xr_vector=std::vector<T>;using string32=char[32];
#define xr_strcmp strcmp
unsigned color_argb(unsigned a,unsigned r,unsigned g,unsigned b){return(a<<24)|(r<<16)|(g<<8)|b;}
struct Settings {
 std::map<std::string,std::string> values;bool nullGate=false;
 bool line_exist(const char*sect,const char*key){return values.count(std::string(sect)+"/"+key);}
 const char*r_string(const char*sect,const char*key){if(nullGate&&std::string(key)=="legacy_ui_profile_widgets")return nullptr;return values.at(std::string(sect)+"/"+key).c_str();}
 float r_float(const char*s,const char*k){return std::stof(values.at(std::string(s)+"/"+k));}
} settings;
Settings*pSettings=&settings;
#define READ_IF_EXISTS(settings,method,sect,key,def) ((settings)->line_exist(sect,key)?(settings)->method(sect,key):(def))
int _GetItemCount(const char*s){return 1+int(std::count(s,s+std::strlen(s),','));}
void _GetItem(const char*s,int i,char(&buf)[32]){std::string a(s);size_t start=0;while(i--){start=a.find(',',start)+1;}auto end=a.find(',',start);strcpy_s(buf,a.substr(start,end-start).c_str());}
bool profiles=true,profileGate=true,single=true;
bool LegacyUIProfilesEnabled(){return profileGate;}
struct Profiles{bool Enabled(){return profiles;}} profileMgr;
Profiles&Op22HudProfiles(){return profileMgr;}
bool IsGameTypeSingle(){return single;}
constexpr u16 HELMET_SLOT=12;
struct CArtefact {std::string section;const std::string&cNameSect()const{return section;}};
struct Item{CArtefact*art=nullptr;CArtefact*cast_artefact(){return art;}};using PIItem=Item*;
struct CCustomOutfit{virtual ~CCustomOutfit()=default;float m_additional_weight2=0,condition=1;float GetCondition()const{return condition;}};
struct CExoOutfit:CCustomOutfit{float charge=1;float BatteryCharge()const{return charge;}};
struct CInventory{float base=50,total=50;PIItem detector=nullptr;std::vector<PIItem>m_belt;float GetMaxWeight()const{return base;}float TotalWeight()const{return total;}PIItem ItemFromSlot(u16 s)const{assert(s==12);return detector;}};
struct Conditions{float rad=0;float GetRadiation()const{return rad;}};
struct CActor{CInventory inv;Conditions cond;CCustomOutfit*outfit=nullptr;const CInventory&inventory()const{return inv;}CInventory&inventory(){return inv;}CCustomOutfit*GetOutfit()const{return outfit;}Conditions&conditions(){return cond;}};
struct CUIWindow {CUIWindow*parent=nullptr;virtual ~CUIWindow()=default;CUIWindow*GetParent(){return parent;}};
struct CUIStatic:CUIWindow{bool shown=true;unsigned color=0;std::string text;void Show(bool b){shown=b;}bool IsShown()const{return shown;}void SetText(const char*s){text=s;}void SetTextST(const char*s){text=s;}void SetTextureColor(unsigned c){color=c;}};
struct CUIProgressBar:CUIWindow{float value=0;void SetProgressPos(float v){value=v;}};
struct CUIZoneMap{CUIStatic background;CUIStatic&Background(){return background;}};
struct CUIXml{};
struct CUIScrollView:CUIWindow{int attached=0;void AddWindow(CUIStatic*w,bool own){assert(!own&&!w->parent);w->parent=this;++attached;}void RemoveWindow(CUIStatic*w){assert(w->parent==this&&attached>0);w->parent=nullptr;--attached;}};
struct UIHelper{static CUIStatic*CreateStatic(CUIXml&,const char*,CUIWindow*p,bool){auto*w=new CUIStatic;w->parent=p;return w;}static CUIProgressBar*CreateProgressBar(CUIXml&,const char*,CUIWindow*p,bool){auto*w=new CUIProgressBar;w->parent=p;return w;}};
template<class T>void xr_delete(T*&p){delete p;p=nullptr;}
struct DeviceMock{unsigned dwFrame=1;}Device;
namespace InventoryUtilities {constexpr int etpTimeToMinutes=1;std::string GetGameTimeAsString(int i){assert(i==1);return "07:03";}}
struct CUIMainIngameWnd:CUIWindow{
 bool m_op22LegacyProfileWidgets=false;
 CUIStatic*m_op22HudClock=nullptr,*m_op22RadiationRoot=nullptr,*m_op22RadiationDanger=nullptr,*m_op22WeightWarning=nullptr,*m_op22ExoWarning=nullptr;
 CUIProgressBar*m_op22RadiationBar=nullptr;
 xr_vector<float>m_op22RadiationThresholds,m_op22WeightThresholds,m_op22ExoThresholds;
 CUIZoneMap map;CUIZoneMap*UIZoneMap=&map;CUIScrollView icons;CUIScrollView*m_UIIcons=&icons;
 CUIStatic radIcon;CUIStatic*UIRadiaitionIcon=&radIcon;
 bool IsCompassBarMode(){return false;}
 void InitOp22ProfileWidgets(CUIXml&);void UpdateOp22ProfileWidgets(CActor*);void ResetOp22ProfileWidgets();void DestroyOp22ProfileWarnings();void SetWarningIconColorUI(CUIStatic*,u32);
 CUIMainIngameWnd(){radIcon.Show(false);}
};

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



int main(){
 settings.values["op22_compatibility/legacy_ui_profile_widgets"]="true";
 settings.values["main_ingame_indicators_thresholds/radiation"]="0.1,0.25,0.4,0.55,0.7";
 settings.values["main_ingame_indicators_thresholds/weight"]="100,103,105,107";
 settings.values["main_ingame_indicators_thresholds/exo_charge"]="0.8,0.84,0.88,0.92,0.96";
 pSettings=nullptr;assert(!Op22ProfileWidgetsEnabled());pSettings=&settings;
 settings.nullGate=true;assert(!Op22ProfileWidgetsEnabled());settings.nullGate=false;
 settings.values["op22_compatibility/legacy_ui_profile_widgets"]="";assert(!Op22ProfileWidgetsEnabled());
 settings.values["op22_compatibility/legacy_ui_profile_widgets"]="false";assert(!Op22ProfileWidgetsEnabled());
 settings.values.erase("op22_compatibility/legacy_ui_profile_widgets");assert(!Op22ProfileWidgetsEnabled());
 settings.values["op22_compatibility/legacy_ui_profile_widgets"]="true";profileGate=false;assert(!Op22ProfileWidgetsEnabled());profileGate=true;
 profiles=false;assert(!Op22ProfileWidgetsEnabled());profiles=true;assert(Op22ProfileWidgetsEnabled());
 xr_vector<float> rad,w,e;assert(Op22ReadHudThresholds("radiation",rad)&&rad.size()==5);
 assert(Op22ReadHudThresholds("weight",w)&&w.size()==4&&Op22ReadHudThresholds("exo_charge",e)&&e.size()==5);
 settings.values["main_ingame_indicators_thresholds/bad"]="1,NaN";xr_vector<float> bad;assert(!Op22ReadHudThresholds("bad",bad)&&bad.empty());
 settings.values["main_ingame_indicators_thresholds/bad"]="1,1";assert(!Op22ReadHudThresholds("bad",bad)&&bad.empty());
 settings.values["main_ingame_indicators_thresholds/bad"]="2,1";assert(!Op22ReadHudThresholds("bad",bad)&&bad.empty());
 assert(Op22HudWarningColor(rad,.09f)==0x00ffffff);assert(Op22HudWarningColor(rad,.1f)==0xff00ff00);
 assert(Op22HudWarningColor(rad,.24f)==Op22HudWarningColor(rad,.1f));assert(Op22HudWarningColor(rad,.7f)==0xffff0000);
 assert(Op22HudWarningColor(w,99.9f)==0x00ffffff&&Op22HudWarningColor(w,100.f)==0xff00ff00&&Op22HudWarningColor(w,108.f)==0xffff0000);
 assert(Op22HudWarningColor(e,.79f)==0x00ffffff&&Op22HudWarningColor(e,1.f)==0xffff0000);
 assert(!Op22HudDangerNext(false,.7f,true,rad));assert(Op22HudDangerNext(false,std::nextafter(.7f,1.f),true,rad));
 assert(Op22HudDangerNext(true,.3f,false,rad));assert(!Op22HudDangerNext(true,.09f,true,rad));assert(!Op22HudDangerNext(true,.8f,false,rad));
 CActor actor;CExoOutfit exo;exo.m_additional_weight2=30;exo.condition=.5f;exo.charge=0;actor.outfit=&exo;
 CArtefact a{"af_pero"},b{"af_prisoska"};Item ia{&a},ib{&b},det;
 actor.inv.m_belt={&ia,&ib};settings.values["af_pero/additional_weight"]="5";settings.values["af_prisoska/additional_weight"]="6";settings.values["af_pero/additional_inventory_weight"]="100";
 assert(Op22HudWeightCapacity(actor)==76.f);assert(!Op22HasRadiationDetector(actor));
 actor.inv.total=82;actor.cond.rad=.8f;
 CUIMainIngameWnd hud;CUIXml xml;hud.InitOp22ProfileWidgets(xml);
 assert(hud.m_op22LegacyProfileWidgets&&hud.m_op22HudClock->parent==&hud.map.background);
 assert(hud.m_op22RadiationBar->parent==hud.m_op22RadiationRoot&&!hud.m_op22WeightWarning->IsShown());
 Device.dwFrame=4;hud.UpdateOp22ProfileWidgets(&actor);assert(hud.m_op22HudClock->text=="07:03"&&hud.m_op22RadiationBar->value==0&&!hud.m_op22ExoWarning->IsShown());
 Device.dwFrame=5;hud.UpdateOp22ProfileWidgets(&actor);assert(!hud.m_op22RadiationDanger->IsShown()&&!hud.radIcon.IsShown()&&hud.m_op22WeightWarning->IsShown()&&hud.m_op22ExoWarning->color==0xffff0000);
 actor.inv.detector=&det;Device.dwFrame=6;hud.UpdateOp22ProfileWidgets(&actor);assert(hud.m_op22RadiationBar->value==80.f&&!hud.m_op22RadiationDanger->IsShown());
 Device.dwFrame=10;hud.UpdateOp22ProfileWidgets(&actor);assert(hud.m_op22RadiationDanger->IsShown()&&hud.radIcon.IsShown());
 actor.cond.rad=.3f;actor.inv.detector=nullptr;Device.dwFrame=15;hud.UpdateOp22ProfileWidgets(&actor);assert(hud.m_op22RadiationDanger->IsShown()&&!hud.radIcon.IsShown()&&hud.m_op22RadiationBar->value==0);
 actor.cond.rad=.05f;actor.outfit=nullptr;actor.inv.total=40.f;Device.dwFrame=20;hud.UpdateOp22ProfileWidgets(&actor);assert(!hud.m_op22RadiationDanger->IsShown()&&!hud.m_op22WeightWarning->IsShown()&&!hud.m_op22ExoWarning->IsShown());
 hud.DestroyOp22ProfileWarnings();assert(!hud.m_op22WeightWarning&&!hud.m_op22ExoWarning&&hud.icons.attached==0);
 hud.InitOp22ProfileWidgets(xml);actor.outfit=&exo;actor.inv.total=82;Device.dwFrame=25;hud.UpdateOp22ProfileWidgets(&actor);assert(hud.icons.attached==2);
 hud.DestroyOp22ProfileWarnings();assert(hud.icons.attached==0);hud.ResetOp22ProfileWidgets();
 std::cout<<"PASS exact extracted original HUD gate/threshold/color/double hysteresis/slot12/weight capacity/power/display lifecycle model\n";
}
