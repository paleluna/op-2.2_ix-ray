#include <string>
#include <cctype>
#include <cassert>
using xr_string=std::string;
xr_string Op22MessagesProbeNormalize(const char* raw)
{
    xr_string result = raw ? raw : "";
    for (char& ch : result)
        ch = ch == '\\' ? '/' : static_cast<char>(std::tolower(static_cast<unsigned char>(ch)));
    while (result.size() > 2 && result.compare(0, 2, "./") == 0) result.erase(0, 2);
    while (!result.empty() && result.back() == '/') result.pop_back();
    return result;
}
bool Op22MessagesProbeAliases(const xr_string& root, const xr_string& app,
    const xr_string& saves, const xr_string& screenshots, const xr_string& scripts, const xr_string& config)
{
    const auto exact = [&](const xr_string& actual,const xr_string& expected)
    {
        return actual == expected || (!root.empty() && actual == root + "/" + expected);
    };
    const auto caseMatch = [&](const char* suffix)
    {
        const xr_string prefix = xr_string("_appdata_ixray_wave29_uiprofile_") + suffix;
        return exact(app,prefix) && exact(saves,prefix + "/savedgames") &&
            exact(screenshots,prefix + "/screenshots") &&
            exact(scripts,xr_string("_op22_wave29_uiprofile_scripts_") + suffix) &&
            exact(config,xr_string("_op22_wave29_uiprofile_configs_") + suffix);
    };
    return caseMatch("f3308v4msg01") || caseMatch("f3315v4msg01");
}
int main(){const std::string root="c:/project/op22", a8="_appdata_ixray_wave29_uiprofile_f3308v4msg01", s8="_op22_wave29_uiprofile_scripts_f3308v4msg01", c8="_op22_wave29_uiprofile_configs_f3308v4msg01",a15="_appdata_ixray_wave29_uiprofile_f3315v4msg01",s15="_op22_wave29_uiprofile_scripts_f3315v4msg01",c15="_op22_wave29_uiprofile_configs_f3315v4msg01";
assert(Op22MessagesProbeAliases(root,a8,a8+"/savedgames",a8+"/screenshots",s8,c8));
assert(Op22MessagesProbeAliases(root,root+"/"+a15,root+"/"+a15+"/savedgames",root+"/"+a15+"/screenshots",root+"/"+s15,root+"/"+c15));
assert(!Op22MessagesProbeAliases(root,a8,a8+"/savedgames",a8+"/screenshots",s15,c8));
assert(!Op22MessagesProbeAliases(root,a8,a8+"/savedgames",a8+"/screenshots",s8,c15));
assert(!Op22MessagesProbeAliases(root,"evil/"+a8,a8+"/savedgames",a8+"/screenshots",s8,c8));
assert(!Op22MessagesProbeAliases(root,a8,"",a8+"/screenshots",s8,c8));
assert(!Op22MessagesProbeAliases(root,a8,a8+"/savedgames",a8+"/screenshots",s8,"../"+c8));
assert(Op22MessagesProbeNormalize(".\\C:\\PROJECT\\Foo\\")=="c:/project/foo");

const std::string old8="_appdata_ixray_wave29_uiprofile_f3308v3a01",old15="_appdata_ixray_wave29_uiprofile_f3315v3a01";
assert(!Op22MessagesProbeAliases(root,old8,old8+"/savedgames",old8+"/screenshots","_op22_wave29_uiprofile_scripts_f3308v3a01","_op22_wave29_uiprofile_configs_f3308v3a01"));
assert(!Op22MessagesProbeAliases(root,old15,old15+"/savedgames",old15+"/screenshots","_op22_wave29_uiprofile_scripts_f3315v3a01","_op22_wave29_uiprofile_configs_f3315v3a01"));
assert(!Op22MessagesProbeAliases(root,a8,a8+"/savedgames",a8+"/screenshots","_op22_wave29_uiprofile_scripts_f3308v3a01",c8));

const std::string stale8="_appdata_ixray_wave29_uiprofile_f3308v3msg01",stale15="_appdata_ixray_wave29_uiprofile_f3315v3msg01";
assert(!Op22MessagesProbeAliases(root,stale8,stale8+"/savedgames",stale8+"/screenshots","_op22_wave29_uiprofile_scripts_f3308v3msg01","_op22_wave29_uiprofile_configs_f3308v3msg01"));
assert(!Op22MessagesProbeAliases(root,stale15,stale15+"/savedgames",stale15+"/screenshots","_op22_wave29_uiprofile_scripts_f3315v3msg01","_op22_wave29_uiprofile_configs_f3315v3msg01"));
assert(!Op22MessagesProbeAliases(root,a8,a8+"/savedgames",a8+"/screenshots","_op22_wave29_uiprofile_scripts_f3308v3msg01",c8));
assert(!Op22MessagesProbeAliases(root,a15,a15+"/savedgames",a15+"/screenshots",s15,"_op22_wave29_uiprofile_configs_f3315v3msg01"));
}