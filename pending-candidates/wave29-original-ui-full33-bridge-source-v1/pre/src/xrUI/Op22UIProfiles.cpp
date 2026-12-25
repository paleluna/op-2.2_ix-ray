#include "stdafx.h"
#include "Op22UIProfiles.h"
#include "../xrCore/Op22ProfileTexturePath.h"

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
