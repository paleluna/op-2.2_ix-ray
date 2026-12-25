
#include <cassert>
#include <cstring>
#include <iostream>
#include <map>
#include <set>
#include <string>
using CLASS_ID=unsigned long long;
CLASS_ID TEXT2CLSID(const char* x) {CLASS_ID r=0;for(int n=0;n<8;++n){r=(r<<8)| (x[n]?static_cast<unsigned char>(x[n]):' ');if(!x[n]){for(++n;n<8;++n)r=(r<<8)|' ';break;}}return r;}
int xr_strcmp(const char* a,const char* b){return std::strcmp(a,b);}
struct Settings {
 std::map<std::string,std::map<std::string,std::string>> sections;
 bool section_exist(const char* s)const{return sections.contains(s);}
 bool line_exist(const char* s,const char* k)const{return section_exist(s)&&sections.at(s).contains(k);}
 const char* r_string(const char* s,const char* k)const{const auto& value=sections.at(s).at(k);return value.empty()?nullptr:value.c_str();}
};
Settings cfg; Settings* pSettings=&cfg;
struct SectionName {const char* name; const char* operator*()const{return name;}};
struct PhysicsHolder {bool scheduledFlag=false;bool register_schedule()const{return scheduledFlag;}};
struct CWeapon: PhysicsHolder {
 using inherited=PhysicsHolder;
 CLASS_ID CLS_ID=TEXT2CLSID("WP_SVD");
 SectionName sec{"wpn_fot"};
 bool binder=true,dead=false,active=false,parent=true;
 int registerCount=0,unregisterCount=0,binderTicks=0;
 const SectionName& cNameSect()const{return sec;}
 bool register_schedule()const;
};
std::set<CWeapon*> entries;
void spawn(CWeapon& w){assert(!w.scheduledFlag&&!entries.contains(&w));w.scheduledFlag=true;if(w.register_schedule()){assert(entries.insert(&w).second);++w.registerCount;}}
void tick(CWeapon& w){if(entries.contains(&w)&&!w.dead&&w.binder)++w.binderTicks;}
void destroy(CWeapon& w){if(w.register_schedule()){assert(entries.erase(&w)==1);++w.unregisterCount;}w.scheduledFlag=false;assert(!entries.contains(&w));}
void reset(){assert(entries.empty());pSettings=&cfg;cfg.sections={{"op22_compatibility",{{"legacy_bound_camera_schedule","true"}}},{"wpn_fot",{{"script_binding","bind_fot.init"}}}};}

bool CWeapon::register_schedule() const
{
    // IX intentionally does not schedule ordinary weapons. OP's authored
    // camera is a WP_SVD with a genuine Lua binder requiring native ticks.
    const auto section = *cNameSect();
    if (!section || xr_strcmp(section, "wpn_fot") != 0 || CLS_ID != TEXT2CLSID("WP_SVD"))
        return false;

    // The existing physics-holder flag is set before base net_Spawn and
    // clears only after inherited net_Destroy unregisters. Do not depend
    // on a mutable Lua binder pointer or current parent/active-item state.
    if (!inherited::register_schedule())
        return false;

    if (!pSettings || !pSettings->section_exist("op22_compatibility") ||
        !pSettings->line_exist("op22_compatibility", "legacy_bound_camera_schedule"))
        return false;
    const char* gate = pSettings->r_string("op22_compatibility", "legacy_bound_camera_schedule");
    if (!gate || xr_strcmp(gate, "true") != 0)
        return false;
    if (!pSettings->section_exist(section) || !pSettings->line_exist(section, "script_binding"))
        return false;
    const char* binding = pSettings->r_string(section, "script_binding");
    return binding && xr_strcmp(binding, "bind_fot.init") == 0;
}



int main(){
 reset(); {CWeapon w;assert(!w.register_schedule());spawn(w);assert(w.register_schedule()&&w.registerCount==1&&entries.contains(&w));for(int i=0;i<10;++i)assert(w.register_schedule());assert(w.registerCount==1);tick(w);w.active=true;tick(w);w.parent=false;w.active=false;tick(w);assert(w.binderTicks==3);w.dead=true;tick(w);assert(w.binderTicks==3);w.binder=false;assert(w.register_schedule());destroy(w);assert(w.unregisterCount==1&&w.registerCount==1&&!w.register_schedule());w.dead=false;w.binder=true;spawn(w);tick(w);destroy(w);assert(w.registerCount==2&&w.unregisterCount==2&&w.binderTicks==4);}
 reset(); {CWeapon w;cfg.sections.erase("op22_compatibility");spawn(w);assert(!w.register_schedule()&&!w.registerCount);destroy(w);assert(!w.unregisterCount);}
 reset(); {CWeapon w;cfg.sections["op22_compatibility"].clear();spawn(w);assert(!w.register_schedule());destroy(w);}
 reset(); {CWeapon w;cfg.sections["op22_compatibility"]["legacy_bound_camera_schedule"]="false";spawn(w);assert(!w.register_schedule());destroy(w);}
 reset(); {CWeapon w;cfg.sections["op22_compatibility"]["legacy_bound_camera_schedule"]="TRUE";spawn(w);assert(!w.register_schedule());destroy(w);}
 reset(); {CWeapon w;pSettings=nullptr;spawn(w);assert(!w.register_schedule());destroy(w);}
 reset(); {CWeapon w;w.sec.name=nullptr;spawn(w);assert(!w.register_schedule());destroy(w);}
 reset(); {CWeapon w;w.sec.name="wpn_svd";cfg.sections["wpn_svd"]["script_binding"]="bind_fot.init";spawn(w);assert(!w.register_schedule());destroy(w);}
 reset(); {CWeapon w;w.sec.name="wpn_fot_extra";cfg.sections["wpn_fot_extra"]["script_binding"]="bind_fot.init";spawn(w);assert(!w.register_schedule());destroy(w);}
 reset(); {CWeapon w;w.CLS_ID=TEXT2CLSID("W_SVD");spawn(w);assert(!w.register_schedule());destroy(w);}
 reset(); {CWeapon w;cfg.sections.erase("wpn_fot");spawn(w);assert(!w.register_schedule());destroy(w);}
 reset(); {CWeapon w;cfg.sections["wpn_fot"].clear();spawn(w);assert(!w.register_schedule());destroy(w);}
 reset(); {CWeapon w;cfg.sections["wpn_fot"]["script_binding"]="bind_other.init";spawn(w);assert(!w.register_schedule());destroy(w);}
 reset(); {CWeapon w;w.binder=false;spawn(w);assert(w.register_schedule()&&w.registerCount==1);tick(w);assert(w.binderTicks==0);destroy(w);assert(w.unregisterCount==1);}
 reset(); {CWeapon w,c; c.sec.name="wpn_svd";spawn(w);spawn(c);tick(w);tick(c);assert(entries.size()==1&&w.binderTicks==1&&c.binderTicks==0);destroy(c);destroy(w);}
 reset(); {CWeapon w;cfg.sections["op22_compatibility"]["legacy_bound_camera_schedule"]="";spawn(w);assert(!w.register_schedule()&&!w.registerCount);destroy(w);}
 reset(); {CWeapon w;cfg.sections["wpn_fot"]["script_binding"]="";spawn(w);assert(!w.register_schedule()&&!w.registerCount);destroy(w);}
 reset(); std::cout<<"NATIVE CAMERA SCHEDULER EXTRACTED MODEL PASS 17 cases including explicit blank-null LTX gate/binding: exact gate/class/section/binding, hidden/active/drop, no duplicate, destroy/binder error and new spawn; no ordinary weapon registration."<<std::endl;
}
