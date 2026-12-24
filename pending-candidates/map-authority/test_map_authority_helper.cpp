// Standalone decision test compiling the exact staged helper, not the actual engine.
// This models CInifile/FS/UI atlas only; full build + game runtime remain mandatory.
#include <cassert>
#include <cmath>
#include <cstdio>
#include <cstring>
#include <iostream>
#include <map>
#include <set>
#include <string>
#include <utility>
using shared_str = std::string;
using string_path = char[1024];
static const char* _game_textures_ = "$game_textures$";
struct Fvector4 { float x=0,y=0,z=0,w=0; };
struct CInifile {
    std::map<std::string,std::map<std::string,std::string>> values;
    bool section_exist(const std::string& s) const { return values.count(s)!=0; }
    bool line_exist(const std::string& s,const std::string& k) const { auto it=values.find(s);return it!=values.end()&&it->second.count(k)!=0; }
    const char* r_string(const std::string& s,const std::string& k) const { return values.at(s).at(k).c_str(); }
    Fvector4 r_fvector4(const std::string& s,const std::string& k) const { Fvector4 b;std::sscanf(r_string(s,k),"%f,%f,%f,%f",&b.x,&b.y,&b.z,&b.w);return b; }
};
static bool single=true;
static bool IsGameTypeSingle(){return single;}
static int xr_strcmp(const char* x,const char* y){return std::strcmp(x,y);}
template<class... A>void Msg(const char*,A...){ }
struct FileSystem {
    std::set<std::pair<std::string,std::string>> files;
    bool path_exist(const char* alias) const {return std::strcmp(alias,"$level$")==0||std::strcmp(alias,"$game_saves$")==0||std::strcmp(alias,_game_textures_)==0;}
    bool exist(string_path&,const char* alias,const char* texture,const char* ext) const {return files.count({alias,std::string(texture)+ext})!=0;}
} FS;
struct CUITextureMaster {
    static std::set<std::string> ids;
    static bool ItemExist(const shared_str& id){return ids.count(id)!=0;}
};
std::set<std::string> CUITextureMaster::ids;
#include "map-authority-helper.inc"

int main(){
    unsigned positives=0,negatives=0;
    for (const auto& entry:op22_map_fallbacks){
        FS.files.clear();CUITextureMaster::ids.clear();single=true;
        CInifile local,global;
        local.values["level_map"]={{"texture",entry.stale_texture},{"bound_rect","0,0,1,1"}};
        global.values[entry.level]={{"global_rect","0,0,0,0"}};
        if(entry.global_texture){global.values[entry.level]["texture"]=entry.global_texture;global.values[entry.level]["bound_rect"]="0,0,1,1";FS.files.insert({_game_textures_,std::string(entry.global_texture)+".dds"});}
        else FS.files.insert({_game_textures_,"ui\\ui_nomap2.dds"});
        auto pristine=local.values;assert(Op22UseGlobalMap(entry.level,local,global));++positives;assert(local.values==pristine);
        auto no=[&](const shared_str& level,const CInifile& l,const CInifile& g){assert(!Op22UseGlobalMap(level,l,g));++negatives;};
        no("unknown_map",local,global);
        single=false;no(entry.level,local,global);single=true;
        for(const char* alias:{"$level$","$game_saves$",_game_textures_}){auto f=std::make_pair(std::string(alias),std::string(entry.stale_texture)+".dds");FS.files.insert(f);no(entry.level,local,global);FS.files.erase(f);}
        CUITextureMaster::ids.insert(entry.stale_texture);no(entry.level,local,global);CUITextureMaster::ids.clear();
        auto badlocal=local;badlocal.values["level_map"]["texture"]="map\\custom";no(entry.level,badlocal,global);
        badlocal.values["level_map"].erase("texture");no(entry.level,badlocal,global);
        auto g=global;g.values.erase(entry.level);no(entry.level,local,g);
        g=global;g.values[entry.level].erase("global_rect");no(entry.level,local,g);
        if(entry.global_texture){
            auto f=std::make_pair(std::string(_game_textures_),std::string(entry.global_texture)+".dds");FS.files.erase(f);no(entry.level,local,global);FS.files.insert(f);
            g=global;g.values[entry.level]["texture"]="map\\changed";no(entry.level,local,g);
            g=global;g.values[entry.level].erase("bound_rect");no(entry.level,local,g);
            for(const char* s:{"0,0,0,0","nan,0,1,1","1,1,0,0"}){g=global;g.values[entry.level]["bound_rect"]=s;no(entry.level,local,g);}
        }else{
            FS.files.clear();no(entry.level,local,global);FS.files.insert({_game_textures_,"ui\\ui_nomap2.dds"});
            g=global;g.values[entry.level]["texture"]="map\\changed";no(entry.level,local,g);
        }
        assert(local.values==pristine);
    }
    assert(positives==7);std::cout<<"EXACT HELPER MODEL PASS positives="<<positives<<" negatives="<<negatives<<"; not actual engine runtime\n";
}
