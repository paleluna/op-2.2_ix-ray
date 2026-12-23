-- Read-only native string-table probe, no settings or NPC identity updates.
local function probe(log)
    log=log or function(_) end
    local expected={
    { "zvezdochet_name", "\199\226\229\231\228\238\247\184\242", "\208\151\208\178\208\181\208\183\208\180\208\190\209\135\209\145\209\130", "Skygazer" },
    { "chimaera_name", "\213\232\236\229\240\224", "\208\165\208\184\208\188\208\181\209\128\208\176", "Chimera" },
    { "sniper", "\204\241\242\232\242\229\235\232", "\208\156\209\129\209\130\208\184\209\130\208\181\208\187\208\184", "Avengers" },
    }
    local raw_lang=game.current_language()
    local ru,en=0,0
    log("OP22_PDA_LOCALIZATION_RAW_LANG "..string.format("%q",tostring(raw_lang)))
    for _,v in ipairs(expected) do
        local actual=game.translate_string(v[1])
        local ru_ok=actual==v[2] or actual==v[3]
        local en_ok=actual==v[4]
        if ru_ok then ru=ru+1 end
        if en_ok then en=en+1 end
        log("OP22_PDA_LOCALIZATION_OBSERVED "..v[1].." ru="..tostring(ru_ok).." eng="..tostring(en_ok).." raw="..string.format("%q",tostring(actual)))
    end
    local lang=raw_lang
    if lang==nil or lang=="" then
        if ru==#expected and en~=#expected then lang="rus"
        elseif en==#expected and ru~=#expected then lang="eng"
        else error("no unique complete PDA localization profile") end
    end
    assert((lang=="rus" and ru==#expected) or (lang=="eng" and en==#expected),"PDA localization profile mismatch")
    log("OP22_PDA_LOCALIZATION_NATIVE_PASS "..#expected.." "..lang)
    return true
end
return probe
