-- Read-only native string-table verification after normal UI initialization.
-- No language setting changes, no ReloadLanguage, no save or UI/gameplay side effects.
-- Function verifies actual active lang; expected ENG fallback values are exact stock.
local function verify_sort_localization(log)
    log = log or function(_) end
    -- current_language() currently returns c_str() of a temporary xr_string.
    -- The API may be empty even while the actual tables are loaded correctly.
    local raw_lang = game.current_language()
    log("OP22_SORT_LOCALIZATION_LANGUAGE_RAW "..string.format("%q", tostring(raw_lang)))
    local expected = {
        { "st_inv_sort_order_general", "Gen", "\206\225\249", "\208\158\208\177\209\137" },
        { "st_inv_sort_order_general_hint", "Sort by inventory grid size", "\209\238\240\242\232\240\238\226\234\224 \239\238 \240\224\231\236\229\240\243 \226 \241\229\242\234\229 \232\237\226\229\237\242\224\240\255", "\208\161\208\190\209\128\209\130\208\184\209\128\208\190\208\178\208\186\208\176 \208\191\208\190 \209\128\208\176\208\183\208\188\208\181\209\128\209\131 \208\178 \209\129\208\181\209\130\208\186\208\181 \208\184\208\189\208\178\208\181\208\189\209\130\208\176\209\128\209\143" },
        { "st_inv_sort_order_by_type", "Type", "\210\232\239", "\208\162\208\184\208\191" },
        { "st_inv_sort_order_by_type_hint", "Sort by type. Click again or press Alt (kINV_SORT_CYCLE) to cycle type focus", "\209\238\240\242\232\240\238\226\234\224 \239\238 \242\232\239\243. \207\238\226\242\238\240\237\251\233 \234\235\232\234 \232\235\232 Alt (kINV_SORT_CYCLE) \239\229\240\229\234\235\254\247\224\229\242 \244\238\234\243\241 \242\232\239\224", "\208\161\208\190\209\128\209\130\208\184\209\128\208\190\208\178\208\186\208\176 \208\191\208\190 \209\130\208\184\208\191\209\131. \208\159\208\190\208\178\209\130\208\190\209\128\208\189\209\139\208\185 \208\186\208\187\208\184\208\186 \208\184\208\187\208\184 Alt (kINV_SORT_CYCLE) \208\191\208\181\209\128\208\181\208\186\208\187\209\142\209\135\208\176\208\181\209\130 \209\132\208\190\208\186\209\131\209\129 \209\130\208\184\208\191\208\176" },
        { "st_inv_sort_order_by_weight", "Wgt", "\194\229\241", "\208\146\208\181\209\129" },
        { "st_inv_sort_order_by_weight_hint", "Sort by weight. Click again or press Alt (kINV_SORT_CYCLE) to invert direction", "\209\238\240\242\232\240\238\226\234\224 \239\238 \226\229\241\243. \207\238\226\242\238\240\237\251\233 \234\235\232\234 \232\235\232 Alt (kINV_SORT_CYCLE) \236\229\237\255\229\242 \237\224\239\240\224\226\235\229\237\232\229", "\208\161\208\190\209\128\209\130\208\184\209\128\208\190\208\178\208\186\208\176 \208\191\208\190 \208\178\208\181\209\129\209\131. \208\159\208\190\208\178\209\130\208\190\209\128\208\189\209\139\208\185 \208\186\208\187\208\184\208\186 \208\184\208\187\208\184 Alt (kINV_SORT_CYCLE) \208\188\208\181\208\189\209\143\208\181\209\130 \208\189\208\176\208\191\209\128\208\176\208\178\208\187\208\181\208\189\208\184\208\181" },
        { "st_inv_sort_order_by_condition", "Cond", "\209\238\241\242", "\208\161\208\190\209\129\209\130" },
        { "st_inv_sort_order_by_condition_hint", "Sort by condition. Click again or press Alt (kINV_SORT_CYCLE) to invert direction", "\209\238\240\242\232\240\238\226\234\224 \239\238 \241\238\241\242\238\255\237\232\254. \207\238\226\242\238\240\237\251\233 \234\235\232\234 \232\235\232 Alt (kINV_SORT_CYCLE) \236\229\237\255\229\242 \237\224\239\240\224\226\235\229\237\232\229", "\208\161\208\190\209\128\209\130\208\184\209\128\208\190\208\178\208\186\208\176 \208\191\208\190 \209\129\208\190\209\129\209\130\208\190\209\143\208\189\208\184\209\142. \208\159\208\190\208\178\209\130\208\190\209\128\208\189\209\139\208\185 \208\186\208\187\208\184\208\186 \208\184\208\187\208\184 Alt (kINV_SORT_CYCLE) \208\188\208\181\208\189\209\143\208\181\209\130 \208\189\208\176\208\191\209\128\208\176\208\178\208\187\208\181\208\189\208\184\208\181" },
        { "st_inv_sort_order_by_cost", "Cost", "\214\229\237\224", "\208\166\208\181\208\189\208\176" },
        { "st_inv_sort_order_by_cost_hint", "Sort by cost. Click again or press Alt (kINV_SORT_CYCLE) to invert direction (expensive / cheap)", "\209\238\240\242\232\240\238\226\234\224 \239\238 \246\229\237\229. \207\238\226\242\238\240\237\251\233 \234\235\232\234 \232\235\232 Alt (kINV_SORT_CYCLE) \236\229\237\255\229\242 \237\224\239\240\224\226\235\229\237\232\229 (\228\238\240\238\227\238\233 / \228\229\248\229\226\251\233)", "\208\161\208\190\209\128\209\130\208\184\209\128\208\190\208\178\208\186\208\176 \208\191\208\190 \209\134\208\181\208\189\208\181. \208\159\208\190\208\178\209\130\208\190\209\128\208\189\209\139\208\185 \208\186\208\187\208\184\208\186 \208\184\208\187\208\184 Alt (kINV_SORT_CYCLE) \208\188\208\181\208\189\209\143\208\181\209\130 \208\189\208\176\208\191\209\128\208\176\208\178\208\187\208\181\208\189\208\184\208\181 (\208\180\208\190\209\128\208\190\208\179\208\190\208\185 / \208\180\208\181\209\136\208\181\208\178\209\139\208\185)" },
        { "st_inv_sort_order_by_importance", "Quest", "\194\224\230\237", "\208\146\208\176\208\182\208\189" },
        { "st_inv_sort_order_by_importance_hint", "Quest items first, others by inventory grid size", "\202\226\229\241\242\238\226\251\229 \239\240\229\228\236\229\242\251 \241\226\229\240\245\243, \238\241\242\224\235\252\237\251\229 \239\238 \240\224\231\236\229\240\243 \226 \241\229\242\234\229", "\208\154\208\178\208\181\209\129\209\130\208\190\208\178\209\139\208\181 \208\191\209\128\208\181\208\180\208\188\208\181\209\130\209\139 \209\129\208\178\208\181\209\128\209\133\209\131, \208\190\209\129\209\130\208\176\208\187\209\140\208\189\209\139\208\181 \208\191\208\190 \209\128\208\176\208\183\208\188\208\181\209\128\209\131 \208\178 \209\129\208\181\209\130\208\186\208\181" },
        { "st_inv_sort_order_by_novelty", "New", "\205\238\226", "\208\157\208\190\208\178" },
        { "st_inv_sort_order_by_novelty_hint", "Sort by inventory take time. Click again or press Alt (kINV_SORT_CYCLE) to invert direction (newest / oldest)", "\209\238\240\242\232\240\238\226\234\224 \239\238 \226\240\229\236\229\237\232 \226\231\255\242\232\255 \226 \232\237\226\229\237\242\224\240\252. \207\238\226\242\238\240\237\251\233 \234\235\232\234 \232\235\232 Alt (kINV_SORT_CYCLE) \236\229\237\255\229\242 \237\224\239\240\224\226\235\229\237\232\229 (\237\238\226\251\233 / \241\242\224\240\251\233)", "\208\161\208\190\209\128\209\130\208\184\209\128\208\190\208\178\208\186\208\176 \208\191\208\190 \208\178\209\128\208\181\208\188\208\181\208\189\208\184 \208\178\208\183\209\143\209\130\208\184\209\143 \208\178 \208\184\208\189\208\178\208\181\208\189\209\130\208\176\209\128\209\140. \208\159\208\190\208\178\209\130\208\190\209\128\208\189\209\139\208\185 \208\186\208\187\208\184\208\186 \208\184\208\187\208\184 Alt (kINV_SORT_CYCLE) \208\188\208\181\208\189\209\143\208\181\209\130 \208\189\208\176\208\191\209\128\208\176\208\178\208\187\208\181\208\189\208\184\208\181 (\208\189\208\190\208\178\209\139\208\185 / \209\129\209\130\208\176\209\128\209\139\208\185)" },
        { "st_inv_sort_all", "All", nil, nil },
        { "st_inv_sort_all_hint", "Show all items", nil, nil },
        { "st_inv_sort_weapons", "Weapons", nil, nil },
        { "st_inv_sort_weapons_hint", "Show weapons only", nil, nil },
        { "st_inv_sort_ammo", "Ammo", nil, nil },
        { "st_inv_sort_ammo_hint", "Show ammo only", nil, nil },
        { "st_inv_sort_armor", "Armor", nil, nil },
        { "st_inv_sort_armor_hint", "Show armor only", nil, nil },
        { "st_inv_sort_devices", "Devices", nil, nil },
        { "st_inv_sort_devices_hint", "Show devices only", nil, nil },
        { "st_inv_sort_consumables", "Consumables", nil, nil },
        { "st_inv_sort_consumables_hint", "Show consumables only", nil, nil },
        { "st_inv_sort_artefacts", "Trophies", nil, nil },
        { "st_inv_sort_artefacts_hint", "Show only artifacts", nil, nil },
        { "st_inv_sort_attachments", "Attachments", nil, nil },
        { "st_inv_sort_attachments_hint", "Show attachments only", nil, nil },
    }
    local ru_count, en_count = 0, 0
    local ru_missing, en_missing = {}, {}
    for _,v in ipairs(expected) do
        local actual = game.translate_string(v[1])
        local ru_ok = (v[3]~=nil and (actual==v[3] or actual==v[4])) or (v[3]==nil and actual==v[2])
        local en_ok = actual==v[2]
        if ru_ok then ru_count=ru_count+1 else ru_missing[#ru_missing+1]=v[1] end
        if en_ok then en_count=en_count+1 else en_missing[#en_missing+1]=v[1] end
        log("OP22_SORT_LOCALIZATION_OBSERVED "..v[1].." ru="..tostring(ru_ok).." eng="..tostring(en_ok).." raw="..string.format("%q", tostring(actual)))
    end
    log("OP22_SORT_LOCALIZATION_PROFILE_COUNTS ru="..ru_count.." eng="..en_count.." total="..#expected)
    local lang = raw_lang
    local origin = "api"
    if raw_lang==nil or raw_lang=="" then
        origin="translations_inferred"
        if ru_count==#expected and en_count~=#expected then
            lang="rus"
        elseif en_count==#expected and ru_count~=#expected then
            lang="eng"
        else
            error("empty language API, no unique complete translation profile; RU missing: "..table.concat(ru_missing,",").."; EN missing: "..table.concat(en_missing,","))
        end
    else
        assert(raw_lang=="rus" or raw_lang=="eng", "unsupported nonempty language API "..tostring(raw_lang))
    end
    local selected_count = (lang=="rus") and ru_count or en_count
    local missing = (lang=="rus") and ru_missing or en_missing
    assert(selected_count==#expected, "native sorter string profile incomplete lang="..lang.."; missing/mismatched IDs: "..table.concat(missing,","))
    for _,v in ipairs(expected) do
        log("OP22_SORT_LOCALIZATION_PASS "..v[1].." lang="..lang..(lang=="rus" and v[3]==nil and " fallback=eng" or ""))
    end
    log("OP22_SORT_LOCALIZATION_NATIVE_PASS "..#expected.." "..lang.." source="..origin)
    return true
end
return verify_sort_localization
