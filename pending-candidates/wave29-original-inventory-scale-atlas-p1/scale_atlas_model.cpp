#include <string>
#include <vector>
#include <map>
#include <algorithm>
#include <iterator>
#include <cassert>
#include <cstring>
#include <iostream>
using shared_str=std::string; template<class A,class B>using xr_map=std::map<A,B>;using string_path=char[520];
#define xr_strcmp strcmp
#define CONFIG_PATH "$game_config$"
#define _game_textures_ "$game_textures$"
struct PSettings{bool present=true;const char*gate="true";bool line_exist(const char*,const char*){return present;}const char*r_string(const char*,const char*){return gate;}} settings;
PSettings*pSettings=&settings;
bool profileGate=true,profileEnabled=true;
bool LegacyUIProfilesEnabled(){return profileGate;}
struct Profiles{bool Enabled(){return profileEnabled;}} m;
Profiles&Op22InventoryProfiles(){return m;}
struct FS_t{bool asset=true;bool exist(string_path&out,const char*a,const char*b,const char*c){assert(std::string(a)=="$game_textures$"&&std::string(b)=="ui\\ui_inventory2"&&std::string(c)==".dds");strcpy_s(out,b);return asset;}} FS;
struct Frect{float x1=0,y1=0,x2=0,y2=0;void set(float a,float b,float c,float d){x1=a;y1=b;x2=c;y2=d;}};
struct TEX_INFO{shared_str file; Frect rect;};
struct Row{std::string id;float x,y,w,h;};
struct CUIXml{
 static inline bool present=true;
 static inline std::string file="ui\\ui_inventory2";
 static inline std::vector<Row>rows;
 bool Load(const char*a,const char*b,const char*c){assert(std::string(a)=="$game_config$"&&std::string(b)=="ui\\op22_profiles\\inventory"&&std::string(c)=="op22_scale_atlas.xml");return present;}
 const char*Read(const char*,int,const char*){return file.c_str();}
 int GetNodesNum(const char*,int,const char*){return int(rows.size());}
 const char*ReadAttrib(const char*,int i,const char*,const char*){return rows[i].id.c_str();}
 float ReadAttribFlt(const char*,int i,const char*k,float d){auto&r=rows[i];if(!strcmp(k,"x"))return r.x;if(!strcmp(k,"y"))return r.y;if(!strcmp(k,"width"))return r.w;if(!strcmp(k,"height"))return r.h;return d;}
};
class CUITextureMaster{public:static inline xr_map<shared_str,TEX_INFO>m_textures;static bool ApplyOp22InventoryScaleAtlas();};

bool CUITextureMaster::ApplyOp22InventoryScaleAtlas()
{
    if (!LegacyUIProfilesEnabled() || !Op22InventoryProfiles().Enabled() || !pSettings ||
        !pSettings->line_exist("op22_compatibility","legacy_ui_profile_scale_atlas")) return true;
    const char* gate = pSettings->r_string("op22_compatibility","legacy_ui_profile_scale_atlas");
    if (!gate || xr_strcmp(gate,"true") != 0) return true;
    // Original common (not per-skin) inventory atlas. These nine regions
    // are absent from the current base registry; never replace the whole atlas.
    CUIXml xml;
    if (!xml.Load(CONFIG_PATH,"ui\\op22_profiles\\inventory","op22_scale_atlas.xml")) return false;
    const shared_str file = xml.Read("file_name",0,"");
    if (!file.size() || xr_strcmp(file.c_str(),"ui\\ui_inventory2") != 0) return false;
    string_path dds;
    if (!FS.exist(dds,_game_textures_,file.c_str(),".dds")) return false;
    struct Region { const char* id; int x,y,w,h; };
    static constexpr Region authored[] = {
        {"ui_scale_red_2",1035,965,197,14},
        {"ui_scale_green_2",1035,986,197,14},
        {"ui_scale_yellow_2",1035,1007,197,14},
        {"ui_scale_red_3",1119,697,14,197},
        {"ui_scale_green_3",1140,697,14,197},
        {"ui_scale_yellow_3",1161,697,14,197},
        {"ui_scale_red_21",1035,902,189,13},
        {"ui_scale_green_21",1035,923,189,13},
        {"ui_scale_yellow_21",1035,944,189,13},
    };
    const int count=xml.GetNodesNum("",0,"texture");
    if (count != int(std::size(authored))) return false;
    xr_map<shared_str,TEX_INFO> next;
    for (int i=0;i<count;++i)
    {
        const shared_str id = xml.ReadAttrib("texture",i,"id","");
        if (!id.size()) return false;
        const auto* region=std::find_if(std::begin(authored),std::end(authored),
            [&](const Region& r){ return xr_strcmp(id.c_str(),r.id)==0; });
        if (region==std::end(authored)) return false;
        if (xml.ReadAttribFlt("texture",i,"x",-1.f)!=region->x ||
            xml.ReadAttribFlt("texture",i,"y",-1.f)!=region->y ||
            xml.ReadAttribFlt("texture",i,"width",-1.f)!=region->w ||
            xml.ReadAttribFlt("texture",i,"height",-1.f)!=region->h) return false;
        TEX_INFO t;
        t.file=file;
        t.rect.set(float(region->x),float(region->y),float(region->x+region->w),float(region->y+region->h));
        if (!next.emplace(id,t).second) return false;
        // Fail closed on a conflicting pre-existing region. Exact existing
        // registrations are idempotent, unrelated IDs never touched.
        if (const auto old=m_textures.find(id); old!=m_textures.end())
        {
            const auto& a=old->second;
            if (a.file!=t.file || a.rect.x1!=t.rect.x1 || a.rect.y1!=t.rect.y1 ||
                a.rect.x2!=t.rect.x2 || a.rect.y2!=t.rect.y2) return false;
        }
    }
    for (auto& entry : next) m_textures.emplace(entry.first,entry.second);
    return true;
}


int main(){
 CUIXml::rows={{"ui_scale_red_2",1035,965,197,14},{"ui_scale_green_2",1035,986,197,14},{"ui_scale_yellow_2",1035,1007,197,14},{"ui_scale_red_3",1119,697,14,197},{"ui_scale_green_3",1140,697,14,197},{"ui_scale_yellow_3",1161,697,14,197},{"ui_scale_red_21",1035,902,189,13},{"ui_scale_green_21",1035,923,189,13},{"ui_scale_yellow_21",1035,944,189,13}};
 auto&map=CUITextureMaster::m_textures;map["ui_scale_one"].file="ui\\ui_inventory2";map["unrelated"].file="stock";
 auto expected=CUIXml::rows;
 profileGate=false;assert(CUITextureMaster::ApplyOp22InventoryScaleAtlas()&&map.size()==2);profileGate=true;
 profileEnabled=false;assert(CUITextureMaster::ApplyOp22InventoryScaleAtlas()&&map.size()==2);profileEnabled=true;
 pSettings=nullptr;assert(CUITextureMaster::ApplyOp22InventoryScaleAtlas()&&map.size()==2);pSettings=&settings;
 settings.present=false;assert(CUITextureMaster::ApplyOp22InventoryScaleAtlas()&&map.size()==2);settings.present=true;
 settings.gate=nullptr;assert(CUITextureMaster::ApplyOp22InventoryScaleAtlas()&&map.size()==2);
 settings.gate="";assert(CUITextureMaster::ApplyOp22InventoryScaleAtlas()&&map.size()==2);
 settings.gate="false";assert(CUITextureMaster::ApplyOp22InventoryScaleAtlas()&&map.size()==2);settings.gate="true";
 CUIXml::present=false;assert(!CUITextureMaster::ApplyOp22InventoryScaleAtlas()&&map.size()==2);CUIXml::present=true;
 CUIXml::file="ui\\wrong";assert(!CUITextureMaster::ApplyOp22InventoryScaleAtlas()&&map.size()==2);CUIXml::file="ui\\ui_inventory2";
 FS.asset=false;assert(!CUITextureMaster::ApplyOp22InventoryScaleAtlas()&&map.size()==2);FS.asset=true;
 CUIXml::rows[3].w+=1;assert(!CUITextureMaster::ApplyOp22InventoryScaleAtlas()&&map.size()==2);CUIXml::rows=expected;
 CUIXml::rows[8]=CUIXml::rows[0];assert(!CUITextureMaster::ApplyOp22InventoryScaleAtlas()&&map.size()==2);CUIXml::rows=expected;
 CUIXml::rows.pop_back();assert(!CUITextureMaster::ApplyOp22InventoryScaleAtlas()&&map.size()==2);CUIXml::rows=expected;
 map["ui_scale_green_21"].file="other";assert(!CUITextureMaster::ApplyOp22InventoryScaleAtlas()&&map.size()==3&&!map.count("ui_scale_red_2"));map.erase("ui_scale_green_21");
 assert(CUITextureMaster::ApplyOp22InventoryScaleAtlas()&&map.size()==11&&map["unrelated"].file=="stock");
 for(auto&r:expected){auto&t=map.at(r.id);assert(t.file=="ui\\ui_inventory2"&&t.rect.x1==r.x&&t.rect.y1==r.y&&t.rect.x2==r.x+r.w&&t.rect.y2==r.y+r.h);}
 assert(CUITextureMaster::ApplyOp22InventoryScaleAtlas()&&map.size()==11);
 assert(map["ui_scale_one"].file=="ui\\ui_inventory2");
 std::cout<<"PASS exact extracted common scale atlas gate, public XML load, all nine actual rects, no partial/conflict/duplicate/unrelated changes\n";
}
