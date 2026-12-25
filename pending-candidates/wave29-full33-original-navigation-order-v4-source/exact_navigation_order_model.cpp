#include <cassert>
#include <cstring>
#include <string>
#include <vector>
using std::string;
static bool legacy=true, full=true;
bool LegacyUIProfilesEnabled(){return legacy;}
bool LegacyUIFullRosterEnabled(){return full;}
int xr_strcmp(const char* a,const char* b){assert(a&&b);return std::strcmp(a,b);}
struct Settings{bool line=true;const char* value="true";bool line_exist(const char* s,const char* k){assert(std::strcmp(s,"op22_compatibility")==0&&std::strcmp(k,"legacy_ui_profile_navigation_draw_order")==0);return line;}const char* r_string(const char* s,const char* k){assert(line_exists());return value;}bool line_exists(){return line;}} settings;
Settings* pSettings=&settings;
struct Profile{const char* name="oracle_new";const char* GetName()const{return name;}} profile;
struct Profiles{const Profile* applied=&profile;const Profile* Applied()const{return applied;}} profiles;
Profiles& Op22HudProfiles(){return profiles;}
static std::vector<string> events;
struct CUIWindow{static void Draw(){events.push_back("root");}};
struct Motion{bool shown=true;bool IsShown()const{return shown;}void Show(bool b){shown=b;events.push_back(b?"show":"hide");}} motion;
struct Test: CUIWindow{Motion* UIMotionIcon=&motion;bool m_op22LegacyProfileWidgets=true;void* m_op22HudClock=this;void* UIZoneMap=this;bool compass=false;bool IsCompassBarMode() const{return compass;}void DrawNavigationHud(){events.push_back("nav");}void RenderQuickInfos(){events.push_back("quick");}void Draw();};
namespace
{
bool Op22OracleNavigationAfterRoot()
{
    // Original OP HUD draws its ordinary root children before the zone map.
    // Only the verified Oracle composite hides the original map clock in IX.
    if (!pSettings || !LegacyUIProfilesEnabled() || !LegacyUIFullRosterEnabled() ||
        !pSettings->line_exist("op22_compatibility", "legacy_ui_profile_navigation_draw_order")) return false;
    const char* gate = pSettings->r_string("op22_compatibility", "legacy_ui_profile_navigation_draw_order");
    if (!gate || xr_strcmp(gate, "true") != 0) return false;
    const auto* profile = Op22HudProfiles().Applied();
    const char* name = profile ? profile->GetName() : nullptr;
    return name && xr_strcmp(name, "oracle_new") == 0;
}
}

void Test::Draw(){
    const bool op22NavigationAfterRoot = Op22OracleNavigationAfterRoot() &&
        m_op22LegacyProfileWidgets && m_op22HudClock && UIZoneMap && !IsCompassBarMode();
    if (!op22NavigationAfterRoot)
        DrawNavigationHud();

	bool tmp = UIMotionIcon->IsShown();
	UIMotionIcon->Show(false);
	CUIWindow::Draw();
	UIMotionIcon->Show(tmp);

    if (op22NavigationAfterRoot)
        DrawNavigationHud();

	RenderQuickInfos();		
}

void verify(bool expectAfter, Test& x, bool initialShown=true){events.clear();motion.shown=initialShown;x.Draw();std::vector<string> expected=expectAfter?std::vector<string>{"hide","root",initialShown?"show":"hide","nav","quick"}:std::vector<string>{"nav","hide","root",initialShown?"show":"hide","quick"};assert(events==expected&&motion.shown==initialShown);}
int main(){Test x;verify(true,x);verify(true,x,false);legacy=false;verify(false,x);legacy=true;full=false;verify(false,x);full=true;pSettings=nullptr;verify(false,x);pSettings=&settings;settings.line=false;verify(false,x);settings.line=true;settings.value=nullptr;verify(false,x);settings.value="";verify(false,x);settings.value="false";verify(false,x);settings.value="TRUE";verify(false,x);settings.value="true";profiles.applied=nullptr;verify(false,x);profiles.applied=&profile;profile.name=nullptr;verify(false,x);profile.name="";verify(false,x);profile.name="serafim";verify(false,x);profile.name="cop_v3";verify(false,x);profile.name="oracle_new";x.m_op22LegacyProfileWidgets=false;verify(false,x);x.m_op22LegacyProfileWidgets=true;x.m_op22HudClock=nullptr;verify(false,x);x.m_op22HudClock=&x;x.UIZoneMap=nullptr;verify(false,x);x.UIZoneMap=&x;x.compass=true;verify(false,x);x.compass=false;verify(true,x);}
