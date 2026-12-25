#pragma once
#include "ui_defs.h"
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
UI_API bool LegacyUIFullRosterEnabled();
UI_API Op22UIProfiles& Op22HudProfiles();
UI_API Op22UIProfiles& Op22InventoryProfiles();
UI_API shared_str Op22ResolveProfileXml(const char* filename);
UI_API shared_str Op22ResolveProfileTexture(const shared_str& filename);
