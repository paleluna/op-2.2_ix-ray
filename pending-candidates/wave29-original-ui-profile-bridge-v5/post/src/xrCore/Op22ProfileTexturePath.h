#pragma once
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
