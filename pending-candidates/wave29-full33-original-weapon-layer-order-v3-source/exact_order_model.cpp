#include <cassert>
#include <cstring>
#include <string>
#include <vector>
using std::string;using std::vector;int xr_strcmp(const char*a,const char*b){return std::strcmp(a,b);}
struct Settings{bool exists=true;const char* value="true";bool line_exist(const char*,const char*){return exists;}const char* r_string(const char*,const char*){return value;}} settings;Settings* pSettings=&settings;bool enabled=true;bool LegacyUIProfilesEnabled(){return enabled;}
struct Profile{const char* name;const char* GetName()const{return name;}} profile{"cop"};struct Manager{Profile* applied=&profile;const Profile* Applied()const{return applied;}} manager;Manager& Op22HudProfiles(){return manager;}
struct CUIXml{const char* health="ui_hud_frame_patron";const char* weapon=nullptr;bool hasHealth=true,hasWeapon=true,hasNode=true;int stretch=1;
 void* NavigateToNode(const char*s,int){if(!strcmp(s,"static_health"))return hasHealth?this:nullptr;if(!strcmp(s,"static_weapon"))return hasWeapon?this:nullptr;if(!strcmp(s,"static_weapon:texture"))return hasNode?this:nullptr;return nullptr;}
 const char* Read(const char*s,int,const char*){return !strcmp(s,"static_health:texture")?health:weapon;}
 int ReadAttribInt(const char*,int,const char*,int){return stretch;} const char* ReadAttrib(const char*,int,const char*,const char*){return nullptr;}};
struct CUIWindow{bool IsExpressionSystem=false;void SetEllipsis(int,int){}void Show(bool){}};CUIWindow dummy;vector<string> events;
struct UIHelper{static CUIWindow* CreateStatic(CUIXml&,const char*n,CUIWindow*,bool){events.push_back(n);return &dummy;}static CUIWindow* CreateProgressBar(CUIXml&,const char*,CUIWindow*,bool){return &dummy;}};
struct Loader{void Load(CUIXml&,const char*,CUIWindow* =nullptr){}};
// OP22 old main HUD attached health, armor, then weapon. Only exact affected authored profiles use this order.
bool Op22OriginalWeaponLayerContract(const char* profile, const char* healthTexture,
    const char* weaponTexture, bool healthStretch, bool weaponTextureNode)
{
    if (!profile || !healthTexture || !healthStretch || !weaponTextureNode ||
        (weaponTexture && weaponTexture[0])) return false;
    if (xr_strcmp(profile, "oracle_new") == 0)
        return xr_strcmp(healthTexture, "ui_hud_map2") == 0;
    if (xr_strcmp(profile, "advancer") == 0 || xr_strcmp(profile, "cop") == 0 ||
        xr_strcmp(profile, "cop_v2") == 0 || xr_strcmp(profile, "cop_v3") == 0)
        return xr_strcmp(healthTexture, "ui_hud_frame_patron") == 0;
    return false;
}
bool Op22OriginalWeaponLayerOrder(CUIXml& xml)
{
    if (!pSettings || !LegacyUIProfilesEnabled() ||
        !pSettings->line_exist("op22_compatibility", "legacy_ui_profile_weapon_layer_order")) return false;
    const char* gate = pSettings->r_string("op22_compatibility", "legacy_ui_profile_weapon_layer_order");
    if (!gate || xr_strcmp(gate, "true") != 0) return false;
    const auto* profile = Op22HudProfiles().Applied();
    if (!profile || !xml.NavigateToNode("static_health", 0) || !xml.NavigateToNode("static_weapon", 0))
        return false;
    const bool weaponTextureNode = xml.NavigateToNode("static_weapon:texture", 0) != nullptr;
    const char* healthTexture = xml.Read("static_health:texture", 0, nullptr);
    const char* weaponTexture = xml.Read("static_weapon:texture", 0, nullptr);
    const bool healthStretch = xml.ReadAttribInt("static_health", 0, "stretch", 0) == 1;
    return Op22OriginalWeaponLayerContract(profile->GetName(), healthTexture,
        weaponTexture, healthStretch, weaponTextureNode);
}

struct Fixture:CUIWindow{CUIWindow *m_static_weapon=nullptr,*GadgetText=nullptr,*m_static_health=nullptr,*m_ui_health_bar=nullptr,*m_back_v=nullptr,*m_static_armor=nullptr;Loader HealthTrail,HealthSteps;void Init(CUIXml& xml){
    const bool originalWeaponLayer = Op22OriginalWeaponLayerOrder(xml);
    const auto initWeaponPanel = [&]()
    {
        m_static_weapon = UIHelper::CreateStatic(xml, "static_weapon", this, false);
    	if (m_static_weapon)
    	{
    		GadgetText = UIHelper::CreateStatic(xml, "static_weapon:gadget_text", m_static_weapon, false);
    		if (GadgetText)
    		{
    			GadgetText->SetEllipsis(1, 0);
    			GadgetText->Show(false);
    		}
    	}
    };
    if (!originalWeaponLayer) initWeaponPanel();

    CUIWindow* healthBarParent = this;
    m_static_health = UIHelper::CreateStatic(xml, "static_health", this, false);
	if (m_static_health)
	{
		healthBarParent = m_static_health;
	}

    HealthTrail.Load(xml, "progress_bar_health_trail", healthBarParent);
    m_ui_health_bar   = UIHelper::CreateProgressBar( xml, "progress_bar_health", healthBarParent, false);
	if (m_ui_health_bar)
	{
		m_ui_health_bar->IsExpressionSystem = xml.ReadAttrib("progress_bar_health", 0, "expression", nullptr) != nullptr;
	}
    HealthSteps.Load(xml, "progress_bar_health");

    m_back_v = UIHelper::CreateStatic(xml, "back_v", this, false);
    m_static_armor = UIHelper::CreateStatic(xml, "static_armor", this, false);
    if (originalWeaponLayer) initWeaponPanel();

}};
static void order(CUIXml& xml,bool want){events.clear();Fixture f;f.Init(xml);vector<string> v;for(auto& x:events)if(x=="static_health"||x=="static_armor"||x=="static_weapon")v.push_back(x);assert(v==(want?vector<string>{"static_health","static_armor","static_weapon"}:vector<string>{"static_weapon","static_health","static_armor"}));}
int main(){CUIXml xml;const char* all[]={"advancer","asket","asket_v2","cop","cop_v2","cop_v3","default_hud","heroin_zero","heroin_zero_v2","modern","neoclassic","oracle_new","overhaul","overhaul_2","overhaul_light","pda","serafim","stalker_shoc"};for(auto p:all){profile.name=p;bool yes=!strcmp(p,"advancer")||!strcmp(p,"cop")||!strcmp(p,"cop_v2")||!strcmp(p,"cop_v3")||!strcmp(p,"oracle_new");xml.health=!strcmp(p,"oracle_new")?"ui_hud_map2":"ui_hud_frame_patron";order(xml,yes);}profile.name="cop";xml.health="ui_hud_frame_patron";settings.exists=false;order(xml,false);settings.exists=true;settings.value=nullptr;order(xml,false);settings.value="";order(xml,false);settings.value="false";order(xml,false);settings.value="true";enabled=false;order(xml,false);enabled=true;pSettings=nullptr;order(xml,false);pSettings=&settings;manager.applied=nullptr;order(xml,false);manager.applied=&profile;xml.weapon="other";order(xml,false);xml.weapon=nullptr;xml.health="other";order(xml,false);xml.health="ui_hud_frame_patron";xml.hasNode=false;order(xml,false);xml.hasNode=true;xml.stretch=0;order(xml,false);xml.stretch=1;xml.hasHealth=false;order(xml,false);xml.hasHealth=true;xml.hasWeapon=false;order(xml,false);xml.hasWeapon=true;order(xml,true);}
