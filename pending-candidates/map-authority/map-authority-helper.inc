namespace
{
// Original OP level-local map metadata predates its final SoC global map table.
// Limit fallback to the seven exact missing legacy references; do not alter the
// original level bounds used by other consumers (e.g. FDemoRecord).
struct Op22MapFallback
{
    const char* level;
    const char* stale_texture;
    const char* global_texture; // nullptr = intentional no-map in game.ltx
};

constexpr Op22MapFallback op22_map_fallbacks[] = {
    {"l37_kurchatov", "map\\map_level_city", "map\\map_l37_kurchatov"},
    {"l38u_labx5", "map\\map_level_labx5", nullptr},
    {"l39u_lab_x14", "map\\map_lab_x14", nullptr},
    {"l46_science_station", "map\\map_yantar_1935", "map\\map_l46_science_station"},
    {"l62u_collector", "map\\map_collector22", nullptr},
    {"l65_polesie", "map\\map_ncloka_maks", "map\\map_l65_polesie"},
    {"l66u_labx19", "map\\map_marsh_podzemka", "map\\map_l66u_labx19"},
};

bool Op22MapTextureExists(const char* texture)
{
    if (!texture || !*texture)
        return false;

    // Preserve a map installed by the player or provided through a UI atlas.
    if (CUITextureMaster::ItemExist(shared_str(texture)))
        return true;

    // The exact allowlisted map names are extensionless, as in the actual DX
    // texture loaders. The renderer looks in level/saves/textures in this order.
    string_path filename = {};
    const char* const aliases[] = {"$level$", "$game_saves$", _game_textures_};
    for (const char* alias : aliases)
    {
        if (FS.path_exist(alias) && FS.exist(filename, alias, texture, ".dds"))
            return true;
    }
    return false;
}

bool Op22UseGlobalMap(const shared_str& name, const CInifile& level, const CInifile& game)
{
    if (!IsGameTypeSingle() || !level.line_exist("level_map", "texture") ||
        !game.section_exist(name) || !game.line_exist(name, "global_rect"))
        return false;

    const char* local_texture = level.r_string("level_map", "texture");
    if (!local_texture || !*local_texture)
        return false;

    for (const Op22MapFallback& entry : op22_map_fallbacks)
    {
        if (xr_strcmp(name.c_str(), entry.level) != 0 || xr_strcmp(local_texture, entry.stale_texture) != 0)
            continue;
        if (Op22MapTextureExists(local_texture))
            return false;

        if (entry.global_texture)
        {
            if (!game.line_exist(name, "texture") || !game.line_exist(name, "bound_rect"))
                return false;
            const char* global_texture = game.r_string(name, "texture");
            if (!global_texture || xr_strcmp(global_texture, entry.global_texture) != 0 ||
                !Op22MapTextureExists(global_texture))
                return false;
            const Fvector4 bounds = game.r_fvector4(name, "bound_rect");
            if (!std::isfinite(bounds.x) || !std::isfinite(bounds.y) || !std::isfinite(bounds.z) ||
                !std::isfinite(bounds.w) || bounds.x >= bounds.z || bounds.y >= bounds.w)
                return false;
        }
        else if (game.line_exist(name, "texture") || !Op22MapTextureExists("ui\\ui_nomap2"))
        {
            return false;
        }

        Msg("* OP22 map authority fallback [%s]: %s -> %s", name.c_str(), local_texture,
            entry.global_texture ? entry.global_texture : "ui\\ui_nomap2");
        return true;
    }
    return false;
}
}

