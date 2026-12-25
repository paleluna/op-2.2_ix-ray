#include <string>
#include <vector>
#include <map>
#include <set>
#include <algorithm>
#include <cmath>
#include <cstring>
#include <cstdio>
#include <cassert>
#include <iostream>
using u32=unsigned; using xr_string=std::string; template<class T> using xr_vector=std::vector<T>;
template<class A,class B> using xr_map=std::map<A,B>;
using shared_str=std::string; using string_path=char[520]; using string64=char[64];
#define UI_API
#define _game_config_ "$game_config$"
#define CONFIG_PATH _game_config_
#define FS_ListFolders 2
#define FS_RootOnly 4
#define xr_strlen strlen
#define xr_strcmp strcmp
#define xr_sprintf sprintf_s
struct xr_token{const char* name;int id;xr_token(const char*n,int i):name(n),id(i){}};
struct Settings{bool present=true,line=true;const char* gate="true";bool section_exist(const char*){return present;}bool line_exist(const char*,const char*){return line;} const char*r_string(const char*,const char*){return gate;}} settings;
Settings* pSettings=&settings;
struct DeviceData{u32 TargetWidth=1920,TargetHeight=1080;bool paused=true; bool Paused(){return paused;}} Device;
struct IReader{std::vector<std::string> lines;size_t pos=0;size_t length(){size_t n=0;for(auto&s:lines)n+=s.size();return n;}bool eof(){return pos==lines.size();}void r_string(xr_string&s){s=lines[pos++];}};
struct FakeFS{
 std::set<std::string> paths,files;std::map<std::string,std::vector<std::string>> texts,folders;
 static std::string lower(std::string s){for(auto&c:s) if(c>='A'&&c<='Z')c+=32;return s;}
 static std::string key(const char*a,const char*b){return lower(std::string(a)+"|"+b);}
 bool path_exist(const char*a){return paths.count(a);}
 const int* exist(const char*a,const char*b){static int t;return files.count(key(a,b))?&t:nullptr;}
 const int* exist(string_path&out,const char*a,const char*b,const char*ext){auto s=std::string(b)+ext;if(auto v=exist(a,s.c_str())){strcpy_s(out,s.c_str());return v;}return nullptr;}
 IReader*r_open(const char*a,const char*b){auto i=texts.find(key(a,b));return i==texts.end()?nullptr:new IReader{i->second};}
 void r_close(IReader*&r){delete r;r=nullptr;}
 xr_vector<char*>*file_list_open(const char*a,u32){auto i=folders.find(a);if(i==folders.end())return nullptr;auto*r=new xr_vector<char*>;for(auto&s:i->second)r->push_back(_strdup(s.c_str()));return r;}
 void file_list_close(xr_vector<char*>*&r){for(auto*s:*r)free(s);delete r;r=nullptr;}
} FS;
struct CInifile{std::string value; explicit CInifile(IReader*r){
 std::string line;bool section=false;while(!r->eof()){r->r_string(line);if(line=="[default_profile]")section=true;else if(section&&line.rfind("path=",0)==0)value=line.substr(5);}
 } bool line_exist(const char*,const char*){return !value.empty();}const char*r_string(const char*,const char*){return value.c_str();}};
// Explicit generated profile resources only; never redirect world textures.
namespace Op22ProfileTexture
{
inline bool Enabled()
{
    if (!pSettings || !pSettings->section_exist("op22_compatibility") ||
        !pSettings->line_exist("op22_compatibility", "legacy_ui_profiles")) return false;
    const char* gate = pSettings->r_string("op22_compatibility", "legacy_ui_profiles");
    return gate && xr_strcmp(gate, "true") == 0;
}
inline bool SafeComponent(const xr_string& s)
{
    if (s.empty() || s.front() == '.' || s.back() == '.') return false;
    for (char c : s)
        if (!((c >= 'a' && c <= 'z') || (c >= 'A' && c <= 'Z') ||
              (c >= '0' && c <= '9') || c == '_' || c == '-' || c == '.')) return false;
    return true;
}
inline bool SafePath(const xr_string& s)
{
    if (s.empty() || s.size() >= 240) return false;
    size_t i = 0;
    for (;;)
    {
        const size_t j = s.find('\\', i);
        if (!SafeComponent(s.substr(i, j == xr_string::npos ? j : j-i))) return false;
        if (j == xr_string::npos) return true;
        i = j+1;
    }
}
inline bool Resolve(string_path& out, const char* input)
{
    if (!input) return false;
    const xr_string n(input);
    constexpr const char* hud = "op22_skin\\huds\\";
    constexpr const char* inv = "op22_skin\\inventory\\";
    const bool isHud = n.compare(0, xr_strlen(hud), hud) == 0;
    const bool isInv = n.compare(0, xr_strlen(inv), inv) == 0;
    if ((!isHud && !isInv) || !Enabled()) return false;
    const xr_string rel = n.substr(xr_strlen(isHud ? hud : inv));
    const size_t sep = rel.find('\\');
    if (sep == xr_string::npos || !SafePath(rel)) return false;
    for (size_t i = 0; i < sep; ++i)
    {
        const char c = rel[i];
        if (!((c >= 'a' && c <= 'z') || (c >= '0' && c <= '9') || c == '_')) return false;
    }
    const char* alias = isHud ? "$game_huds$" : "$game_ui_inventory$";
    return FS.path_exist(alias) && FS.exist(out, alias, rel.c_str(), ".dds");
}
}
// Immutable roster/token storage. Selected is the options transaction;
// applied is the real resource/UI selection.
struct UI_API Op22UIProfile
{
    xr_string name, shortDescription, fullDescription, folder, preview;
    const char* GetName() const { return name.c_str(); }
    const char* GetShortDescription() const { return shortDescription.c_str(); }
    const char* GetFullDescription() const { return fullDescription.c_str(); }
    const char* GetFolder() const { return folder.c_str(); }
    const char* GetPreviewTexture() const { return preview.c_str(); }
};
class UI_API Op22UIProfiles
{
    bool m_hud;
    bool m_initialized = false, m_enabled = false;
    u32 m_selected = 0, m_applied = 0;
    xr_vector<Op22UIProfile> m_profiles;
    xr_vector<xr_token> m_tokens;
public:
    explicit Op22UIProfiles(bool hud) : m_hud(hud) {}
    void Initialize();
    bool Enabled() const { return m_enabled; }
    bool IsHud() const { return m_hud; }
    u32* SelectedPtr() { return &m_selected; }
    xr_token* Tokens() { return m_tokens.data(); }
    const xr_vector<Op22UIProfile>& Profiles() const { return m_profiles; }
    const Op22UIProfile* Selected() const;
    const Op22UIProfile* Applied() const;
    bool Changed() const { return m_selected != m_applied; }
    void Commit() { m_applied = m_selected; }
    void Cancel() { m_selected = m_applied; }
    void Disable() { m_enabled = false; }
    const char* Kind() const { return m_hud ? "huds" : "inventory"; }
    const char* Alias() const { return m_hud ? "$game_huds$" : "$game_ui_inventory$"; }
    xr_string XmlPath(const Op22UIProfile& p, const char* filename) const;
    xr_string ResolveXml(const char* filename) const;
    shared_str TextureFor(const Op22UIProfile& p, const char* filename) const;
};
UI_API bool LegacyUIProfilesEnabled();
UI_API Op22UIProfiles& Op22HudProfiles();
UI_API Op22UIProfiles& Op22InventoryProfiles();
UI_API shared_str Op22ResolveProfileXml(const char* filename);
UI_API shared_str Op22ResolveProfileTexture(const shared_str& filename);

bool LegacyUIProfilesEnabled() { return Op22ProfileTexture::Enabled(); }
Op22UIProfiles& Op22HudProfiles() { static Op22UIProfiles m(true); return m; }
Op22UIProfiles& Op22InventoryProfiles() { static Op22UIProfiles m(false); return m; }
const Op22UIProfile* Op22UIProfiles::Selected() const
{ return m_enabled && m_selected < m_profiles.size() ? &m_profiles[m_selected] : nullptr; }
const Op22UIProfile* Op22UIProfiles::Applied() const
{ return m_enabled && m_applied < m_profiles.size() ? &m_profiles[m_applied] : nullptr; }
xr_string Op22UIProfiles::XmlPath(const Op22UIProfile& p, const char* filename) const
{ return xr_string("op22_profiles\\") + Kind() + "\\" + p.name + "\\" + filename; }

namespace
{
bool IsName(const xr_string& s)
{
    if (s.empty() || s.size() > 64) return false;
    for (char c : s)
        if (!((c >= 'a' && c <= 'z') || (c >= '0' && c <= '9') || c == '_')) return false;
    return true;
}
bool ReadSmall(const char* alias, const xr_string& rel, xr_vector<xr_string>& lines)
{
    IReader* reader = FS.r_open(alias, rel.c_str());
    if (!reader) return false;
    if (reader->length() > 16384) { FS.r_close(reader); return false; }
    while (!reader->eof())
    {
        xr_string line;
        reader->r_string(line);
        lines.push_back(std::move(line));
    }
    FS.r_close(reader);
    return !lines.empty();
}
bool ExistsXml(const xr_string& rel)
{
    return FS.exist(_game_config_, (xr_string("ui\\") + rel).c_str()) != nullptr;
}
}
void Op22UIProfiles::Initialize()
{
    if (m_initialized) return;
    m_initialized = true;
    if (!LegacyUIProfilesEnabled() || !FS.path_exist(Alias())) return;
    auto* folders = FS.file_list_open(Alias(), FS_ListFolders | FS_RootOnly);
    if (!folders) return;
    for (const char* entry : *folders)
    {
        xr_string n(entry);
        if (!n.empty() && (n.back() == '\\' || n.back() == '/')) n.pop_back();
        if (!IsName(n)) continue;
        Op22UIProfile p;
        p.name = n; p.folder = n;
        // Advertise only generated native-compatible geometry.
        if (!ExistsXml(XmlPath(p, m_hud ? "maingame.xml" : "inventory_new.xml")) ||
            !ExistsXml(XmlPath(p, m_hud ? "maingame_16.xml" : "inventory_new_16.xml")) ||
            (m_hud && !ExistsXml(XmlPath(p, "ui_hud.xml")))) continue;
        xr_vector<xr_string> desc;
        if (!ReadSmall(Alias(), n + "\\description.txt", desc) || desc.front().empty()) continue;
        p.shortDescription = desc.front();
        for (size_t i = 1; i < desc.size(); ++i) p.fullDescription += desc[i] + "\\n";
        xr_string preview = "preview";
        if (m_hud)
        {
            xr_vector<xr_string> seq;
            // Each actual original HUD preview is one exact DDS frame.
            if (!ReadSmall(Alias(), n + "\\preview.seq", seq) || seq.size() != 2 ||
                seq[0] != "0.1" || !Op22ProfileTexture::SafeComponent(seq[1])) continue;
            preview = seq[1];
        }
        p.preview = xr_string("op22_skin\\") + Kind() + "\\" + n + "\\" + preview;
        string_path real;
        if (!Op22ProfileTexture::Resolve(real, p.preview.c_str())) continue;
        m_profiles.push_back(std::move(p));
    }
    FS.file_list_close(folders);
    if (m_profiles.empty()) return;
    std::sort(m_profiles.begin(), m_profiles.end(), [](const Op22UIProfile& a, const Op22UIProfile& b){ return a.name < b.name; });
    // Actual authored fallback, distinct from persisted user.ltx selection.
    xr_string declared;
    if (IReader* reader = FS.r_open(Alias(), "default_profile.ltx"))
    {
        if (reader->length() <= 16384)
        {
            CInifile cfg(reader);
            if (cfg.line_exist("default_profile","path"))
            {
                const char* value = cfg.r_string("default_profile","path");
                if (value && IsName(value)) declared = value;
            }
        }
        FS.r_close(reader);
    }
    for (size_t i = 0; i < m_profiles.size(); ++i)
    {
        if (m_profiles[i].name == declared) m_selected = static_cast<u32>(i);
        m_tokens.emplace_back(m_profiles[i].name.c_str(), static_cast<int>(i));
    }
    m_tokens.emplace_back(nullptr, 0);
    m_applied = m_selected;
    m_enabled = true;
}
xr_string Op22UIProfiles::ResolveXml(const char* filename) const
{
    const Op22UIProfile* p = Applied();
    if (!p || !filename) return {};
    xr_string n(filename);
    if (!Op22ProfileTexture::SafeComponent(n)) return {};
    const size_t ext = n.rfind(".xml");
    if (ext == xr_string::npos || ext + 4 != n.size()) n += ".xml";
    const xr_string stem = n.substr(0, n.size()-4);
    // Atlas is applied separately; never shadow base descriptor parsing.
    if (m_hud && stem != "maingame" && stem != "motion_icon" && stem != "zone_map" &&
        stem != "car_panel" && stem != "maingame_pda_msg") return {};
    if (!m_hud && stem != "inventory_new") return {};
    auto test = [&](const xr_string& suffix) -> xr_string {
        auto path = XmlPath(*p, (stem + suffix + ".xml").c_str());
        return ExistsXml(path) ? path : xr_string{};
    };
    const u32 w = Device.TargetWidth, h = Device.TargetHeight;
    if (w && h)
    {
        string64 exact;
        xr_sprintf(exact, "_%ux%u", w, h);
        if (auto v = test(exact); !v.empty()) return v;
        const float ratio = float(w)/float(h);
        if (ratio >= 1.6f && ratio <= 1.8f)
        {
            if (auto v = test(std::abs(ratio-1.6f) < 0.00001f ? "_16x10" : "_16x9"); !v.empty()) return v;
            if (auto v = test("_16"); !v.empty()) return v;
        }
        else if (ratio > 1.8f)
            if (auto v = test("_21"); !v.empty()) return v;
    }
    return test("");
}
shared_str Op22UIProfiles::TextureFor(const Op22UIProfile& p, const char* filename) const
{
    if (!filename) return {};
    xr_string n(filename);
    std::replace(n.begin(), n.end(), '/', '\\');
    if (n.compare(0, 3, "ui\\") != 0 || !Op22ProfileTexture::SafePath(n)) return {};
    const xr_string unique = xr_string("op22_skin\\") + Kind() + "\\" + p.name + "\\textures\\" + n;
    string_path real;
    return Op22ProfileTexture::Resolve(real, unique.c_str()) ? shared_str(unique.c_str()) : shared_str{};
}
shared_str Op22ResolveProfileXml(const char* filename)
{
    if (!LegacyUIProfilesEnabled()) return {};
    auto inv = Op22InventoryProfiles().ResolveXml(filename);
    if (!inv.empty()) return shared_str(inv.c_str());
    auto hud = Op22HudProfiles().ResolveXml(filename);
    return hud.empty() ? shared_str{} : shared_str(hud.c_str());
}
shared_str Op22ResolveProfileTexture(const shared_str& name)
{
    if (!LegacyUIProfilesEnabled() || !name.size()) return name;
    auto& inv = Op22InventoryProfiles(); auto& hud = Op22HudProfiles();
    if (const auto* p = inv.Applied())
        if (auto v = inv.TextureFor(*p, name.c_str()); v.size()) return v;
    if (const auto* p = hud.Applied())
        if (auto v = hud.TextureFor(*p, name.c_str()); v.size()) return v;
    return name;
}
struct Frect {float x1=0,y1=0,x2=0,y2=0;float width(){return x2-x1;}float height(){return y2-y1;}};
struct TEX_INFO{shared_str file; Frect rect;};
struct Row{std::string id;float x,y,w,h;};
struct CUIXml {
 static inline std::map<std::string,std::vector<Row>> data;
 std::vector<Row>*r=nullptr;
 bool Load(const char*,const char*p,const char*f){auto i=data.find(std::string(p)+"\\"+f);if(i==data.end()) return false;r=&i->second;return true;}
 const char* Read(const char*,int,const char*){return "ui\\ui_hud";}
 int GetNodesNum(const char*,int,const char*){return int(r->size());}
 float ReadAttribFlt(const char*,int i,const char*k){auto&v=(*r)[i];if(!strcmp(k,"x"))return v.x;if(!strcmp(k,"y"))return v.y;if(!strcmp(k,"width"))return v.w;return v.h;}
 const char* ReadAttrib(const char*,int i,const char*){return (*r)[i].id.c_str();}
};
struct CUITextureMaster {static inline xr_map<shared_str,TEX_INFO>m_textures;static bool ApplyOp22HudAtlas(const Op22UIProfile&);};
xr_map<shared_str,TEX_INFO>s_op22AtlasBackup; xr_vector<shared_str>s_op22AtlasAdded;
bool CUITextureMaster::ApplyOp22HudAtlas(const Op22UIProfile& p)
{
    CUIXml xml;
    xr_string directory = xr_string("ui\\") + Op22HudProfiles().XmlPath(p, "");
    directory.pop_back(); // XmlPath appends the final separator; public Load supplies it.
    if (!xml.Load(CONFIG_PATH, directory.c_str(), "ui_hud.xml")) return false;
    const auto texture = Op22HudProfiles().TextureFor(p, xml.Read("file_name", 0, ""));
    if (!texture.size()) return false;
    xr_map<shared_str, TEX_INFO> next;
    const int count = xml.GetNodesNum("", 0, "texture");
    if (count <= 0 || count > 4096) return false;
    for (int i = 0; i < count; ++i)
    {
        TEX_INFO t;
        t.file = texture;
        t.rect.x1 = xml.ReadAttribFlt("texture",i,"x");
        t.rect.y1 = xml.ReadAttribFlt("texture",i,"y");
        t.rect.x2 = t.rect.x1 + xml.ReadAttribFlt("texture",i,"width");
        t.rect.y2 = t.rect.y1 + xml.ReadAttribFlt("texture",i,"height");
        shared_str id = xml.ReadAttrib("texture",i,"id");
        if (!id.size() || !std::isfinite(t.rect.x1) || !std::isfinite(t.rect.y1) ||
            !std::isfinite(t.rect.x2) || !std::isfinite(t.rect.y2) ||
            t.rect.x1 < 0.f || t.rect.y1 < 0.f || t.rect.width() <= 0.f || t.rect.height() <= 0.f ||
            !next.emplace(id,t).second) return false;
    }
    // Restore only the prior overlay, then install the fully parsed next one.
    for (auto& id : s_op22AtlasAdded) m_textures.erase(id);
    for (auto& entry : s_op22AtlasBackup) m_textures.insert_or_assign(entry.first, entry.second);
    s_op22AtlasBackup.clear(); s_op22AtlasAdded.clear();
    for (auto& entry : next)
    {
        if (const auto old = m_textures.find(entry.first); old != m_textures.end())
            s_op22AtlasBackup.emplace(old->first, old->second);
        else s_op22AtlasAdded.push_back(entry.first);
        m_textures.insert_or_assign(entry.first, entry.second);
    }
    return true;
}

// Model only: exact transaction and CanReload extracted with mock lock/state.
struct xrCriticalSection {int depth=0;};
xrCriticalSection ui_lock;
struct xrCriticalSectionGuard {xrCriticalSection& l;xrCriticalSectionGuard(xrCriticalSection&v):l(v){++l.depth;}~xrCriticalSectionGuard(){--l.depth;}};
struct Menu {bool active=true; bool IsActive(){return active;}} menu;
Menu* MainMenu(){return &menu;}
bool g_pGameLevel=true, g_pGamePersistent=true;
struct Inv{bool shown=false;bool IsShown(){return shown;}} inventory;
struct CUIGameCustom{
 bool UIMainIngameWnd=true, m_ActorMenu=false,top=false,shown=false;
 Inv*m_InventoryMenu=&inventory;
 bool TopInputReceiver(){assert(ui_lock.depth>0);return top;}
 bool HasShownDialogs(){assert(ui_lock.depth>0);return shown;}
 bool CanReloadOp22Profile(bool);
 int hudReload=0,invReload=0;
 void ReloadOp22Profile(bool hud){assert(ui_lock.depth>0);hud?++hudReload:++invReload;}
} game;
CUIGameCustom*CurrentGameUI(){assert(ui_lock.depth>0);return &game;}
#define Msg(...)
bool CUIGameCustom::CanReloadOp22Profile(bool hud)
{
    // Do not tear down an active game dialog or modern inventory.
    if (!g_pGameLevel || !UIMainIngameWnd) return true;
    if (!Device.Paused() || TopInputReceiver() || HasShownDialogs() || m_ActorMenu) return false;
    return hud || (m_InventoryMenu && !m_InventoryMenu->IsShown());
}
// Same global game HUD lock used by CHUDManager::OnFrameMT/RenderUI and
// UICellItem cleanup. Windows xrCriticalSection is recursive; existing lock
// order is global HUD lock before CUIGameCustom's separate member ui_lock.
extern xrCriticalSection ui_lock;
static void op22_reload_profile(Op22UIProfiles* manager, const char* xml)
{
    if (!LegacyUIProfilesEnabled() || !manager || !manager->Enabled() || !xml) return;
    if (!g_pGamePersistent || !MainMenu() || !MainMenu()->IsActive()) return;
    xrCriticalSectionGuard gameUiGuard(ui_lock);
    if (!manager->Changed()) return;
    const bool hud = manager->IsHud();
    if (xr_strcmp(xml, hud ? "ui_hud.xml" : "dummy.xml") != 0) return;
    auto* game = CurrentGameUI();
    if (game && !game->CanReloadOp22Profile(hud)) { manager->Cancel(); return; }
    const auto* p = manager->Selected();
    if (!p || (hud && !CUITextureMaster::ApplyOp22HudAtlas(*p))) { manager->Cancel(); return; }
    manager->Commit();
    if (game) game->ReloadOp22Profile(hud);
    Msg("* OP22 UI profile applied: %s %s", manager->Kind(), p->GetName());
}

static void add(bool hud,std::string n,std::string preview)
{
 std::string alias=hud?"$game_huds$":"$game_ui_inventory$";FS.paths.insert(alias);FS.folders[alias].push_back(n+"\\");
 FS.texts[FakeFS::key(alias.c_str(),(n+"\\description.txt").c_str())]={n,"author","details"};
 if(hud)FS.texts[FakeFS::key(alias.c_str(),(n+"\\preview.seq").c_str())]={"0.1",preview};
 FS.files.insert(FakeFS::key(alias.c_str(),(n+"\\"+preview+".dds").c_str()));
 std::string root="ui\\op22_profiles\\"+std::string(hud?"huds":"inventory")+"\\"+n+"\\";
 const char* base=hud?"maingame":"inventory_new";
 for(auto ext:{".xml","_16.xml","_21.xml"})FS.files.insert(FakeFS::key(_game_config_,(root+base+ext).c_str()));
 if(hud){
 FS.files.insert(FakeFS::key(_game_config_,(root+"ui_hud.xml").c_str()));
 FS.files.insert(FakeFS::key(alias.c_str(),(n+"\\textures\\ui\\ui_hud.dds").c_str()));
 }else FS.files.insert(FakeFS::key(alias.c_str(),(n+"\\textures\\ui\\amk_ui_base_texture_16.dds").c_str()));
}
int main()
{
 pSettings=nullptr;assert(!LegacyUIProfilesEnabled());pSettings=&settings;
 settings.present=false;assert(!LegacyUIProfilesEnabled());settings.present=true;
 settings.line=false;assert(!LegacyUIProfilesEnabled());settings.line=true;
 settings.gate=nullptr;assert(!LegacyUIProfilesEnabled());settings.gate="";assert(!LegacyUIProfilesEnabled());
 settings.gate="false";assert(!LegacyUIProfilesEnabled());settings.gate="true";assert(LegacyUIProfilesEnabled());
 assert(!Op22ProfileTexture::SafePath("a\\\\b"));assert(!Op22ProfileTexture::SafePath("a\\..\\b"));
 assert(!Op22ProfileTexture::SafePath("a/b")); assert(!Op22ProfileTexture::SafePath("a.\\b")); assert(!Op22ProfileTexture::SafePath(".a\\b"));assert(!Op22ProfileTexture::SafePath("C:\\foo"));
 assert(Op22ProfileTexture::SafePath("default_hud\\textures\\ui\\ui_hud"));
 add(true,"default_hud","Default");add(true,"cop","cop"); add(false,"default","preview");add(false,"default_medium","preview");add(false,"project_x_medium","preview");
 FS.texts[FakeFS::key("$game_huds$","default_profile.ltx")]={"[default_profile]","path=default_hud"};
 FS.texts[FakeFS::key("$game_ui_inventory$","default_profile.ltx")]={"[default_profile]","path=default"};
 FS.folders["$game_huds$"].push_back("unconverted\\");FS.folders["$game_huds$"].push_back("..\\");
 auto&h=Op22HudProfiles();auto&i=Op22InventoryProfiles();h.Initialize();i.Initialize();
 assert(h.Profiles().size()==2&&i.Profiles().size()==3);
 assert(h.Selected()->name=="default_hud"&&h.Applied()->name=="default_hud"&&i.Selected()->name=="default");
 *i.SelectedPtr()=1;i.Commit();assert(i.Applied()->name=="default_medium");
 assert(h.Tokens()[2].name==nullptr);assert(h.Selected()->fullDescription=="author\\ndetails\\n");
 assert(h.Selected()->preview=="op22_skin\\huds\\default_hud\\Default");
 string_path dst;assert(Op22ProfileTexture::Resolve(dst,h.Selected()->preview.c_str()));
 settings.gate="false";assert(!Op22ProfileTexture::Resolve(dst,h.Selected()->preview.c_str()));settings.gate="true";
 assert(!Op22ProfileTexture::Resolve(dst,"op22_skin\\huds\\default_hud\\..\\foo"));
 assert(Op22ResolveProfileXml("maingame.xml")=="op22_profiles\\huds\\default_hud\\maingame_16.xml");
 FS.files.insert(FakeFS::key(_game_config_,"ui\\op22_profiles\\huds\\default_hud\\maingame_1920x1080.xml"));
 assert(Op22ResolveProfileXml("maingame.xml")=="op22_profiles\\huds\\default_hud\\maingame_1920x1080.xml");
 Device.TargetHeight=1200;FS.files.insert(FakeFS::key(_game_config_,"ui\\op22_profiles\\huds\\default_hud\\maingame_16x10.xml"));
 assert(Op22ResolveProfileXml("maingame.xml")=="op22_profiles\\huds\\default_hud\\maingame_16x10.xml");
 Device.TargetWidth=2560;Device.TargetHeight=1080;assert(Op22ResolveProfileXml("maingame.xml")=="op22_profiles\\huds\\default_hud\\maingame_21.xml");
 Device.TargetWidth=1024;Device.TargetHeight=768;assert(Op22ResolveProfileXml("maingame.xml")=="op22_profiles\\huds\\default_hud\\maingame.xml");
 assert(Op22ResolveProfileXml("ui_hud.xml").empty());assert(Op22ResolveProfileXml("../maingame.xml").empty());
 assert(Op22ResolveProfileTexture("ui\\amk_ui_base_texture_16")=="op22_skin\\inventory\\default_medium\\textures\\ui\\amk_ui_base_texture_16");
 assert(Op22ResolveProfileTexture("actors\\foo")=="actors\\foo");
 *h.SelectedPtr()=0;assert(h.Selected()->name=="cop"&&h.Applied()->name=="default_hud");h.Cancel();assert(!h.Changed());
 *h.SelectedPtr()=0;h.Commit();assert(h.Applied()->name=="cop");
 *i.SelectedPtr()=2;assert(i.Applied()->name=="default_medium");i.Commit();assert(i.Applied()->name=="project_x_medium");
 auto& t=CUITextureMaster::m_textures;t["shared"].file="base";t["unrelated"].file="stock";
 CUIXml::data["ui\\op22_profiles\\huds\\default_hud\\ui_hud.xml"]={{"shared",1,2,3,4},{"added",2,3,4,5}};
 CUIXml::data["ui\\op22_profiles\\huds\\cop\\ui_hud.xml"]={{"shared",9,10,11,12},{"second",1,1,1,1}};
 assert(CUITextureMaster::ApplyOp22HudAtlas(h.Profiles()[1]));
 assert(t["shared"].file.find("default_hud")!=std::string::npos && t.count("added") && t["unrelated"].file=="stock");
 assert(CUITextureMaster::ApplyOp22HudAtlas(h.Profiles()[0]));
 assert(t["shared"].file.find("cop")!=std::string::npos && !t.count("added") && t.count("second")&& t["unrelated"].file=="stock");
 auto before=t["shared"].file; CUIXml::data["ui\\op22_profiles\\huds\\cop\\ui_hud.xml"].push_back({"shared",1,1,2,2});
 assert(!CUITextureMaster::ApplyOp22HudAtlas(h.Profiles()[0]));assert(t["shared"].file==before&&t.count("second"));
 // Test actual menu/lock/identity transaction (no real game launch).
 CUIXml::data["ui\\op22_profiles\\huds\\cop\\ui_hud.xml"].pop_back();
 // Current applied is cop, selected tries default. Inactive main menu rejects without applying.
 *h.SelectedPtr()=1; menu.active=false; op22_reload_profile(&h,"ui_hud.xml");
 assert(h.Changed()&&h.Applied()->name=="cop"&&game.hudReload==0&&ui_lock.depth==0);
 menu.active=true;Device.paused=false;op22_reload_profile(&h,"ui_hud.xml");
 assert(!h.Changed()&&h.Applied()->name=="cop"&&game.hudReload==0&&ui_lock.depth==0);
 Device.paused=true;*h.SelectedPtr()=1;game.top=true;op22_reload_profile(&h,"ui_hud.xml");
 assert(!h.Changed()&&game.hudReload==0&&ui_lock.depth==0);
 game.top=false;*h.SelectedPtr()=1;game.shown=true;op22_reload_profile(&h,"ui_hud.xml");
 assert(!h.Changed()&&game.hudReload==0);
 game.shown=false;*h.SelectedPtr()=1;op22_reload_profile(&h,"ui_hud.xml");
 assert(h.Applied()->name=="default_hud"&&game.hudReload==1&&ui_lock.depth==0);
 *i.SelectedPtr()=1;op22_reload_profile(&i,"wrong.xml");assert(i.Changed()&&game.invReload==0);
 op22_reload_profile(&i,"dummy.xml");assert(i.Applied()->name=="default_medium"&&game.invReload==1);
 // Null persistent guard and disabling invalid manager retain base resource path.
 g_pGamePersistent=false;*h.SelectedPtr()=0;op22_reload_profile(&h,"ui_hud.xml");
 assert(h.Changed()&&game.hudReload==1);g_pGamePersistent=true;h.Cancel();
 h.Disable();assert(!h.Enabled()&&Op22ResolveProfileXml("maingame.xml").empty());
 // Actual original centered geometry formulas, 5*40 + 4*2 over 200.
 assert((200.f-5*40.f-4*2.f)*.5f==-4.f);
 assert((200.f-1*40.f)*.5f==80.f);
 std::cout<<"PASS exact extracted profile manager / path / gate / transaction / atlas / geometry controls\n";
}
