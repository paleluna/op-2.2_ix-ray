-- Read-only native parser fixture. This module never writes game assets or changes state.
-- For run_synthetic(), root must explicitly install ONLY the staged fixture folder in disposable $game_config$.
local M={}
local function eq(got,expected,label) assert(got==expected,label..": "..tostring(got).." != "..tostring(expected)) end
local function inspect_every(ini, check_native_iterate)
    local seen,n,last={},0,nil
    ini:section_for_each(function(name)
        assert(not seen[name],"duplicate sections: "..name)
        if last then assert(last<name,"section ordering differs") end
        seen[name]=true; n=n+1; last=name
        return false -- explicit, no early stop
    end)
    eq(n,ini:section_count(),"every section exactly once")
    if check_native_iterate then
        local n2,s2=0,{}
        ini:iterate_sections(function(owner,name)
            assert(owner and owner:section_exist(name),"callback owner/section")
            eq(owner:section_count(),n,"same ini receiver")
            assert(not s2[name],"duplicate native iterate")
            s2[name]=true; n2=n2+1
            return true -- original ignores callback return, must still iterate all
        end)
        eq(n2,n,"original iteration ignores true")
        for name in pairs(seen) do assert(s2[name],"native iterate omitted "..name) end
    end
    return n,seen
end
function M.run_synthetic(check_native_iterate)
    local ini=create_ini_file([[
#include "__op22_armor_ini_fixture\base.ltx"
#include "__op22_armor_ini_fixture\misc\outfit.ltx"
]])
    local n,seen=inspect_every(ini,check_native_iterate)
    eq(n,4,"merged sections after deletion")
    assert(not seen.op22_fixture_deleted,"DLTX section deletion")
    assert(seen.op22_fixture_root and seen.op22_fixture_child and seen.op22_fixture_grandchild and seen.op22_fixture_nested,"all merged and nested sections")
    eq(ini:r_string("op22_fixture_root","base_marker"),"base_override","automatic mod_base override")
    eq(ini:r_string("op22_fixture_child","class"),"E_STLK","cross-file inheritance")
    eq(ini:r_string("op22_fixture_grandchild","base_marker"),"base_override","nested inherited base override")
    eq(ini:r_string("op22_fixture_child","npc_visual"),"mesh_override","automatic mod_outfit override")
    eq(ini:r_string("op22_fixture_grandchild","npc_visual"),"mesh_override","inherited override")
    eq(ini:r_string("op22_fixture_nested","actor_visual"),"nested_mesh","nested relative include")
    assert(not ini:line_exist("op22_fixture_child","child_only"),"DLTX own-key deletion")
    eq(ini:r_string("op22_fixture_child","legacy_key"),"inherited","DLTX own override deletion reveals parent value")
    eq(ini:r_string("op22_fixture_child","list"),"b,c","DLTX inherited list add/remove")
    eq(ini:r_string("op22_fixture_grandchild","list"),"b,c","inherited modified list")
    if type(log)=="function" then log("[OP22_ARMOR_INI] SYNTHETIC_PASS 4 unique sections; inheritance, relative include, overrides, key/section/list ops") end
    return true
end
function M.run_actual(strict_baseline,check_native_iterate)
    local ini=create_ini_file([[
#include "defines.ltx"
#include "misc\outfit.ltx"
]])
    local n=inspect_every(ini,check_native_iterate)
    local cls={E_STLK=true,EQU_STLK=true,EQU_MLTR=true,EQU_EXO=true}
    local outfits,visuals=0,0
    ini:section_for_each(function(name)
        if ini:line_exist(name,"class") and cls[ini:r_string(name,"class")] then
            outfits=outfits+1
            if ini:line_exist(name,"npc_visual") or ini:line_exist(name,"actor_visual") then visuals=visuals+1 end
        end
        return false
    end)
    if strict_baseline then
        eq(n,227,"current dev baseline section count")
        eq(outfits,84,"current dev recognized classes")
        eq(visuals,82,"current dev visual-bearing classes")
        eq(ini:r_string("scientist_suit_white","class"),"E_STLK","actual inherited class")
        eq(ini:r_string("scientist_suit_white","npc_visual"),[[actors\ucheniy\nauchniy_white.ogf]],"actual scientist mesh")
        eq(ini:r_string("stalker_outfit","npc_visual"),[[actors\neytral\stalker_neytral_hood_uzor]],"actual stalker mesh")
    end
    if type(log)=="function" then log("[OP22_ARMOR_INI] ACTUAL_PASS sections="..n.." outfits="..outfits.." visuals="..visuals) end
    return n,outfits,visuals
end
return M
